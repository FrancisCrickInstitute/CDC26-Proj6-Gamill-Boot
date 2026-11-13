"""Tests for the script scanner and the tool catalogue (scrna_eval.methods_scan). Inline strings only."""
import copy
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval.methods_scan import (  # noqa: E402
    DEFAULT_CATALOGUE, EVIDENCE_CAP, classify, evaluate_rules, load_catalogue, scan_scripts, validate_catalogue,
)

EXAMPLE = ROOT / "example_data" / "run1"       # old layout

PY_CLUSTER = '''\
import sys
import numpy as np
import scanpy as sc
import harmonypy as hm
import scanpy.external as sce
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats as Stats

adata = sc.read_h5ad(sys.argv[1])
sc.pp.scrublet(adata, batch_key="sampleID", random_state=0)
sc.pp.highly_variable_genes(adata, flavor="seurat_v3", n_top_genes=N, subset=False, **extra)
ho = hm.run_harmony(adata.obsm["X_pca"], adata.obs, "sampleID")
print(adata.obs.groupby("sampleID").size())
dds = DeseqDataSet(counts=cts, design="~path", quiet=True)
dds.deseq2()
Stats(dds, contrast=["path", "a", "b"], alpha=0.05)
sc.tl.rank_genes_groups(adata, "cell_type", method="wilcoxon", note="x" * 3)
'''

R_SCRIPT = '''\
library(Seurat)
suppressPackageStartupMessages(library("DESeq2"))
require(harmony)
# library(edgeR)
obj <- NormalizeData(obj)
obj <- RunHarmony(obj, "donor")
sce <- scDblFinder::scDblFinder(sce)
dds <- DESeq(dds)
'''

SH_SCRIPT = '''\
#!/usr/bin/env bash
#SBATCH --job-name=python-job
set -euo pipefail
ml purge
singularity exec --bind /x "$A/env.sif" "$A/venv/bin/python" "$A/code/scripts/01_cluster.py" in out
Rscript scripts/02_de.R
sbatch scripts/03_next.sh
echo done
'''


def calls_named(scan, name):
    return [c for c in scan["calls"] if c["name"] == name]


def tools_of(result, step):
    return {t["tool"]: t for t in result["steps"][step]["tools"]}


def mini_catalogue():
    return {
        "catalogue": "t", "version": 1,
        "steps": {
            "doublets": {"title": "Doublets", "tools": {
                "scrublet": {"match": ["scanpy.pp.scrublet", "scrublet.*"], "status": "accepted"},
                "scDblFinder": {"match": ["scDblFinder::*", "library:scDblFinder"], "status": "accepted"},
            }},
            "integration": {"title": "Integration", "tools": {
                "harmony": {"match": ["harmonypy.*", "import:harmonypy", "library:harmony"], "status": "accepted"},
            }},
            "clustering": {"title": "Clustering", "tools": {
                "louvain": {"match": ["scanpy.tl.louvain"], "status": "discouraged", "why": "Old.",
                            "level": "fail"},
            }},
            "de": {"title": "DE", "tools": {
                "pydeseq2": {"match": ["pydeseq2.*", "*.deseq2"], "status": "accepted"},
            }},
        },
        "ignore_packages": ["numpy"],
    }


class TestPythonScan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scan = scan_scripts({"scripts/01_cluster.py": PY_CLUSTER})

    def test_shape(self):
        self.assertEqual(set(self.scan), {"files", "imports", "calls", "unparsed"})
        self.assertEqual(self.scan["files"],
                         [{"file": "scripts/01_cluster.py", "language": "python", "parser": "ast"}])
        self.assertEqual(self.scan["unparsed"], {})
        json.dumps(self.scan, allow_nan=False)

    def test_alias_resolution(self):
        (c,) = calls_named(self.scan, "scanpy.pp.scrublet")
        self.assertEqual(c["raw"], "sc.pp.scrublet")
        self.assertEqual((c["file"], c["line"], c["n_args"]), ("scripts/01_cluster.py", 10, 1))
        self.assertNotIn("approx", c)
        (h,) = calls_named(self.scan, "harmonypy.run_harmony")
        self.assertEqual((h["raw"], h["n_args"]), ("hm.run_harmony", 3))
        self.assertTrue(calls_named(self.scan, "scanpy.read_h5ad"))

    def test_from_import(self):
        (c,) = calls_named(self.scan, "pydeseq2.dds.DeseqDataSet")
        self.assertEqual(c["raw"], "DeseqDataSet")
        (s,) = calls_named(self.scan, "pydeseq2.ds.DeseqStats")
        self.assertEqual(s["raw"], "Stats")
        imp = [i for i in self.scan["imports"] if i["module"] == "pydeseq2.ds"]
        self.assertEqual(imp, [{"file": "scripts/01_cluster.py", "line": 7, "kind": "import",
                                "module": "pydeseq2.ds", "name": "DeseqStats", "alias": "Stats"}])
        ext = [i for i in self.scan["imports"] if i["module"] == "scanpy.external"]
        self.assertEqual((ext[0]["name"], ext[0]["alias"]), (None, "sce"))

    def test_literal_and_non_literal_kwargs(self):
        (c,) = calls_named(self.scan, "scanpy.pp.scrublet")
        self.assertEqual(c["kwargs"], {"batch_key": "sampleID", "random_state": 0})
        (h,) = calls_named(self.scan, "scanpy.pp.highly_variable_genes")
        self.assertEqual(h["kwargs"], {"flavor": "seurat_v3", "n_top_genes": "<expr>", "subset": False,
                                       "**": "<expr>"})
        (s,) = calls_named(self.scan, "pydeseq2.ds.DeseqStats")
        self.assertEqual(s["kwargs"], {"contrast": ["path", "a", "b"], "alpha": 0.05})
        (r,) = calls_named(self.scan, "scanpy.tl.rank_genes_groups")
        self.assertEqual(r["kwargs"], {"method": "wilcoxon", "note": "<expr>"})

    def test_kwarg_values_are_json_safe_and_capped(self):
        scan = scan_scripts({"a.py": 'f(a="%s", b=1e999, c=(1, 2), d={"k": None}, e=b"x", g={1, 2})\n' % ("y" * 500)})
        kw = scan["calls"][0]["kwargs"]
        self.assertEqual(len(kw["a"]), 200)
        self.assertEqual(kw["b"], "<expr>")
        self.assertEqual(kw["c"], [1, 2])
        self.assertEqual(kw["d"], {"k": None})
        self.assertEqual((kw["e"], kw["g"]), ("<expr>", "<expr>"))
        json.dumps(scan, allow_nan=False)

    def test_method_calls_keep_raw_name(self):
        (d,) = calls_named(self.scan, "dds.deseq2")
        self.assertEqual(d["raw"], "dds.deseq2")
        self.assertTrue(calls_named(self.scan, "adata.obs.groupby"))
        (size,) = calls_named(self.scan, "<expr>.size")
        self.assertEqual(size["raw"], "<expr>.size")

    def test_relative_and_star_imports(self):
        scan = scan_scripts({"a.py": "from . import helpers\nfrom .util import load as ld\nfrom os.path import *\nld(1)\n"})
        self.assertEqual([(i["module"], i["name"], i["alias"]) for i in scan["imports"]],
                         [(".", "helpers", "helpers"), (".util", "load", "ld"), ("os.path", "*", None)])
        self.assertTrue(calls_named(scan, ".util.load"))


class TestFallbackAndOtherLanguages(unittest.TestCase):
    def test_syntax_error_falls_back_to_regex(self):
        text = ("import scanpy as sc\nfrom pydeseq2.dds import (\n    DeseqDataSet,\n    Other as O,\n)\n"
                "def broken(:\n    pass\nsc.pp.scrublet(adata)  # sc.tl.louvain(adata)\nd = DeseqDataSet(counts=c)\n")
        scan = scan_scripts({"scripts/bad.py": text})
        self.assertIn("scripts/bad.py", scan["unparsed"])
        self.assertIn("SyntaxError at line 6", scan["unparsed"]["scripts/bad.py"])
        self.assertEqual(scan["files"][0]["parser"], "regex")
        (c,) = calls_named(scan, "scanpy.pp.scrublet")
        self.assertEqual((c["raw"], c["line"], c["approx"], c["kwargs"], c["n_args"]),
                         ("sc.pp.scrublet", 8, True, {}, None))
        self.assertTrue(calls_named(scan, "pydeseq2.dds.DeseqDataSet"))
        self.assertFalse(calls_named(scan, "scanpy.tl.louvain"))
        self.assertFalse(calls_named(scan, "broken"))
        self.assertIn(("pydeseq2.dds", "Other", "O"),
                      [(i["module"], i["name"], i["alias"]) for i in scan["imports"]])
        self.assertTrue(all(i["approx"] for i in scan["imports"]))

    def test_never_raises(self):
        scan = scan_scripts({"a.py": "x = (\n", "b.py": "\x00", "c.py": None, "nb.ipynb": "{}",
                             "notes.txt": "library(x)", "d.R": "", "e.sh": "python 'unterminated\n"})
        self.assertEqual(len(scan["files"]), 7)
        self.assertEqual(set(scan["unparsed"]), {"a.py", "b.py", "c.py", "nb.ipynb"})
        self.assertEqual(scan["imports"], [])
        self.assertEqual(scan_scripts({}), {"files": [], "imports": [], "calls": [], "unparsed": {}})

    def test_r_scan(self):
        scan = scan_scripts({"scripts/02_de.R": R_SCRIPT})
        self.assertEqual(scan["files"], [{"file": "scripts/02_de.R", "language": "r", "parser": "regex"}])
        self.assertEqual([(i["module"], i["line"], i["kind"]) for i in scan["imports"]],
                         [("Seurat", 1, "library"), ("DESeq2", 2, "library"), ("harmony", 3, "library")])
        self.assertTrue(all(i["approx"] for i in scan["imports"]))
        (c,) = calls_named(scan, "scDblFinder::scDblFinder")
        self.assertEqual((c["line"], c["approx"], c["n_args"]), (7, True, None))
        self.assertEqual(len(calls_named(scan, "scDblFinder")), 0)
        self.assertEqual(calls_named(scan, "NormalizeData")[0]["line"], 5)
        self.assertFalse(calls_named(scan, "library"))

    def test_shell_scan(self):
        scan = scan_scripts({"scripts/01_cluster.sh": SH_SCRIPT})
        got = [(c["line"], c["name"], c["raw"], c["target"]) for c in scan["calls"]]
        self.assertEqual(got, [
            (5, "python", "$A/venv/bin/python", "$A/code/scripts/01_cluster.py"),
            (6, "Rscript", "Rscript", "scripts/02_de.R"),
            (7, "sbatch", "sbatch", "scripts/03_next.sh"),
        ])
        self.assertTrue(all(c["approx"] for c in scan["calls"]))
        self.assertEqual(scan["imports"], [])

    def test_ordering_across_files(self):
        scan = scan_scripts({
            "scripts/02_b.py": "import scanpy as sc\nsc.tl.leiden(a)\n",
            "scripts/00_a.py": "import scanpy as sc\n\n\nsc.pp.pca(a)\nsc.pp.neighbors(a)\n",
            "scripts/01_run.sh": "python scripts/00_a.py\n",
        })
        self.assertEqual([f["file"] for f in scan["files"]],
                         ["scripts/00_a.py", "scripts/01_run.sh", "scripts/02_b.py"])
        self.assertEqual([(c["file"], c["line"], c["name"]) for c in scan["calls"]], [
            ("scripts/00_a.py", 4, "scanpy.pp.pca"), ("scripts/00_a.py", 5, "scanpy.pp.neighbors"),
            ("scripts/01_run.sh", 1, "python"), ("scripts/02_b.py", 2, "scanpy.tl.leiden"),
        ])

    def test_same_line_calls_keep_source_order(self):
        scan = scan_scripts({"a.py": "outer(inner(1), other(2))\n"})
        self.assertEqual([c["name"] for c in scan["calls"]], ["outer", "inner", "other"])


class TestCatalogue(unittest.TestCase):
    def assert_invalid(self, mutate, fragment):
        cat = mini_catalogue()
        mutate(cat)
        with self.assertRaises(ValueError) as cm:
            validate_catalogue(cat, "cat.json")
        self.assertIn(fragment, str(cm.exception))
        self.assertTrue(str(cm.exception).startswith("cat.json: "))

    def test_valid_fills_defaults(self):
        cat = mini_catalogue()
        out = validate_catalogue(cat)
        self.assertEqual((out["order_rules"], out["arg_rules"], out["presence_rules"]), ([], [], []))
        self.assertNotIn("order_rules", cat)

    def test_validation_errors(self):
        self.assert_invalid(lambda c: c.pop("steps"), '"steps"')
        self.assert_invalid(lambda c: c.update(steps={}), '"steps"')
        self.assert_invalid(lambda c: c.update(version="1"), '"version"')
        self.assert_invalid(lambda c: c.pop("catalogue"), '"catalogue"')
        self.assert_invalid(lambda c: c["steps"]["de"].pop("title"), 'step "de"')
        self.assert_invalid(lambda c: c["steps"]["de"].update(tools=[]), '"tools"')
        self.assert_invalid(lambda c: c["steps"]["de"]["tools"]["pydeseq2"].update(match=[]), '"match"')
        self.assert_invalid(lambda c: c["steps"]["de"]["tools"]["pydeseq2"].update(match="x"), '"match"')
        self.assert_invalid(lambda c: c["steps"]["de"]["tools"]["pydeseq2"].update(status="good"), '"status"')
        self.assert_invalid(lambda c: c["steps"]["clustering"]["tools"]["louvain"].pop("why"), '"why"')
        self.assert_invalid(lambda c: c["steps"]["clustering"]["tools"]["louvain"].update(level="error"), '"level"')
        self.assert_invalid(lambda c: c.update(order_rules={}), '"order_rules"')
        self.assert_invalid(lambda c: c.update(ignore_packages=[1]), '"ignore_packages"')
        with self.assertRaises(ValueError):
            validate_catalogue([])

    def test_rule_validation_errors(self):
        order = {"id": "o", "before": "doublets", "after": "clustering", "description": "d"}
        arg = {"id": "a", "call": "scanpy.pp.scrublet", "kwarg": "batch_key", "missing": "violation",
               "description": "d"}
        presence = {"id": "p", "any_call": ["random.seed"], "or_kwarg": "seed", "description": "d"}
        validate_catalogue(dict(mini_catalogue(), order_rules=[order], arg_rules=[arg], presence_rules=[presence]))

        def with_rule(key, base, **change):
            rule = {k: v for k, v in {**base, **change}.items() if v is not ...}
            return lambda c: c.update({key: [rule]})

        self.assert_invalid(lambda c: c.update(presence_rules={}), '"presence_rules"')
        self.assert_invalid(lambda c: c.update(order_rules=["x"]), "order_rules[0]")
        self.assert_invalid(with_rule("order_rules", order, id=""), '"id"')
        self.assert_invalid(with_rule("order_rules", order, after=...), '"after"')
        self.assert_invalid(with_rule("order_rules", order, description=...), '"description"')
        self.assert_invalid(with_rule("order_rules", order, level="error"), '"level"')
        self.assert_invalid(lambda c: c.update(order_rules=[order], arg_rules=[dict(arg, id="o")]), "duplicate")
        self.assert_invalid(with_rule("arg_rules", arg, call=...), '"call"')
        self.assert_invalid(with_rule("arg_rules", arg, kwarg=3), '"kwarg"')
        self.assert_invalid(with_rule("arg_rules", arg, missing="warn"), '"missing"')
        self.assert_invalid(with_rule("arg_rules", arg, missing=...), '"missing"')
        self.assert_invalid(with_rule("arg_rules", arg, expect={"gt": 1}), '"expect"')
        self.assert_invalid(with_rule("arg_rules", arg, expect={"regex": "("}), "bad regex")
        self.assert_invalid(with_rule("arg_rules", arg, when=["flavor"]), '"when"')
        self.assert_invalid(with_rule("arg_rules", arg, when={"flavor": {"in": "x"}}), '"in"')
        self.assert_invalid(with_rule("arg_rules", arg, when_step="nope"), '"when_step"')
        self.assert_invalid(with_rule("presence_rules", presence, any_call="random.seed"), '"any_call"')
        self.assert_invalid(with_rule("presence_rules", presence, any_call=..., or_kwarg=...), "needs")

    def test_load_catalogue_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError) as cm:
                load_catalogue(Path(tmp) / "absent.json")
            self.assertIn("absent.json", str(cm.exception))
            bad = Path(tmp) / "bad.json"
            bad.write_text("{not json", encoding="utf-8")
            with self.assertRaises(ValueError) as cm:
                load_catalogue(bad)
            self.assertIn("not valid JSON", str(cm.exception))
            good = Path(tmp) / "good.json"
            good.write_text(json.dumps(mini_catalogue()), encoding="utf-8")
            self.assertEqual(load_catalogue(str(good))["catalogue"], "t")

    def test_shipped_catalogue(self):
        cat = load_catalogue()
        self.assertEqual(load_catalogue(DEFAULT_CATALOGUE), cat)
        self.assertEqual((cat["catalogue"], cat["version"]), ("scrna_default", 2))
        self.assertEqual(list(cat["steps"]), [
            "qc_metrics", "ambient_rna", "doublets", "normalisation", "hvg", "scaling_pca", "integration",
            "integration_evaluation", "neighbours", "clustering", "embedding", "marker_detection",
            "reference_annotation", "pseudobulk_aggregation", "de_condition", "composition",
        ])
        self.assertEqual([r["id"] for k in ("order_rules", "arg_rules", "presence_rules") for r in cat[k]], [
            "doublets_before_normalisation", "hvg_before_scaling_pca", "integration_before_neighbours",
            "neighbours_before_clustering", "seurat_v3_hvg_on_counts", "pseudobulk_on_counts",
            "pseudobulk_on_counts_decoupler", "doublets_per_sample", "hvg_batch_aware", "random_seed_set",
        ])
        self.assertFalse([r["id"] for k in ("order_rules", "arg_rules", "presence_rules") for r in cat[k]
                          if "level" in r], "every shipped rule is advisory")
        rgg = cat["steps"]["marker_detection"]["tools"]["rank_genes_groups"]
        self.assertEqual(rgg["status"], "accepted")
        for tool in cat["steps"]["de_condition"]["tools"].values():
            self.assertFalse(any("rank_genes_groups" in p for p in tool["match"]))

    def test_shipped_catalogue_covers_named_packages(self):
        cat = load_catalogue()
        patterns = {p for s in cat["steps"].values() for t in s["tools"].values() for p in t["match"]}
        for lib in ("harmony", "DESeq2", "edgeR", "limma", "scDblFinder", "SoupX", "DropletUtils",
                    "muscat", "MAST"):
            self.assertIn(f"library:{lib}", patterns)
        text = " ".join(patterns)
        for pkg in ("scanpy.", "harmonypy", "scvi.", "scanorama", "bbknn", "pydeseq2", "decoupler.",
                    "Seurat::"):
            self.assertIn(pkg, text)


class TestClassify(unittest.TestCase):
    def setUp(self):
        self.cat = validate_catalogue(mini_catalogue())

    def test_python_classification(self):
        result = classify(scan_scripts({"scripts/01_cluster.py": PY_CLUSTER}), self.cat)
        self.assertEqual(set(result), {"steps", "unclassified_packages"})
        self.assertEqual(list(result["steps"]), ["doublets", "integration", "clustering", "de"])
        d = result["steps"]["doublets"]
        self.assertEqual((d["title"], d["found"]), ("Doublets", True))
        self.assertEqual(d["tools"], [{
            "tool": "scrublet", "status": "accepted", "import_only": False, "n_evidence": 1,
            "evidence": [{"file": "scripts/01_cluster.py", "line": 10, "name": "scanpy.pp.scrublet",
                          "kind": "call"}],
        }])
        harmony = tools_of(result, "integration")["harmony"]
        self.assertEqual([(e["line"], e["name"], e["kind"]) for e in harmony["evidence"]],
                         [(4, "import:harmonypy", "import"), (12, "harmonypy.run_harmony", "call")])
        self.assertFalse(harmony["import_only"])
        self.assertEqual(result["steps"]["clustering"], {"title": "Clustering", "found": False, "tools": []})
        de = tools_of(result, "de")["pydeseq2"]
        self.assertEqual([e["name"] for e in de["evidence"]],
                         ["pydeseq2.dds.DeseqDataSet", "dds.deseq2", "pydeseq2.ds.DeseqStats"])
        json.dumps(result, allow_nan=False)

    def test_unclassified_packages(self):
        scripts = {
            "scripts/01.py": "import os, sys\nimport numpy as np\nimport scanpy as sc\nimport statsmodels.api as sm\n"
                             "import helpers\nfrom . import local\nimport harmonypy\n",
            "scripts/helpers.py": "import celltypist\n",
            "scripts/02.R": "library(Seurat)\nlibrary(harmony)\nx <- dreamlet::dreamlet(y)\n",
        }
        result = classify(scan_scripts(scripts), self.cat)
        # scanpy and harmony are named by catalogue patterns; numpy is ignored; os/sys are stdlib;
        # helpers is one of the run's own scripts.
        self.assertEqual(result["unclassified_packages"], ["Seurat", "celltypist", "dreamlet", "statsmodels"])

    def test_import_only_and_discouraged(self):
        scripts = {"a.py": "import harmonypy\nimport scanpy as sc\nsc.tl.louvain(adata)\n",
                   "b.R": "library(harmony)\nlibrary(scDblFinder)\n"}
        result = classify(scan_scripts(scripts), self.cat)
        harmony = tools_of(result, "integration")["harmony"]
        self.assertTrue(harmony["import_only"])
        self.assertEqual([(e["file"], e["name"]) for e in harmony["evidence"]],
                         [("a.py", "import:harmonypy"), ("b.R", "library:harmony")])
        self.assertTrue(harmony["evidence"][1]["approx"])
        louvain = tools_of(result, "clustering")["louvain"]
        self.assertEqual((louvain["status"], louvain["why"], louvain["level"]), ("discouraged", "Old.", "fail"))
        self.assertTrue(tools_of(result, "doublets")["scDblFinder"]["import_only"])

    def test_evidence_is_capped_and_deduplicated(self):
        text = "import scanpy as sc\n" + "sc.pp.scrublet(a)\n" * (EVIDENCE_CAP + 5)
        tool = tools_of(classify(scan_scripts({"a.py": text}), self.cat), "doublets")["scrublet"]
        self.assertEqual((tool["n_evidence"], len(tool["evidence"])), (EVIDENCE_CAP + 5, EVIDENCE_CAP))
        cat = copy.deepcopy(self.cat)
        cat["steps"]["doublets"]["tools"]["scrublet"]["match"] = ["scanpy.pp.scrublet", "scanpy.pp.*"]
        tool = tools_of(classify(scan_scripts({"a.py": "import scanpy as sc\nsc.pp.scrublet(a)\n"}), cat),
                        "doublets")["scrublet"]
        self.assertEqual(tool["n_evidence"], 1)

    def test_empty_scan(self):
        result = classify(scan_scripts({}), load_catalogue())
        self.assertFalse(any(s["found"] for s in result["steps"].values()))
        self.assertEqual(result["unclassified_packages"], [])

    def test_shipped_catalogue_on_inline_scripts(self):
        result = classify(scan_scripts({"scripts/01_cluster.py": PY_CLUSTER, "scripts/02_de.R": R_SCRIPT}),
                          load_catalogue())
        self.assertIn("scrublet", tools_of(result, "doublets"))
        self.assertIn("scDblFinder", tools_of(result, "doublets"))
        self.assertIn("harmony", tools_of(result, "integration"))
        self.assertEqual(set(tools_of(result, "marker_detection")), {"rank_genes_groups"})
        self.assertEqual(set(tools_of(result, "de_condition")), {"pydeseq2", "deseq2"})
        self.assertIn("seurat_lognormalize", tools_of(result, "normalisation"))
        self.assertEqual(result["unclassified_packages"], [])


def rule_catalogue(**rules):
    """A small catalogue with pipeline steps, plus the given order/arg/presence rules."""
    def tool(*match):
        return {"t": {"match": list(match), "status": "accepted"}}
    return validate_catalogue({
        "catalogue": "r", "version": 1,
        "steps": {
            "doublets": {"title": "Doublets", "tools": tool("scanpy.pp.scrublet", "import:scrublet")},
            "normalisation": {"title": "Normalisation", "tools": tool("scanpy.pp.normalize_total", "NormalizeData")},
            "hvg": {"title": "HVG", "tools": tool("scanpy.pp.highly_variable_genes")},
            "integration": {"title": "Integration", "tools": tool("harmonypy.*", "import:harmonypy")},
        },
        **rules,
    })


def run_rules(scripts, **rules):
    cat = rule_catalogue(**rules)
    if isinstance(scripts, str):
        scripts = {"scripts/01.py": "import scanpy as sc\n" + scripts}
    scan = scan_scripts(scripts)
    out = evaluate_rules(scan, classify(scan, cat), cat)
    json.dumps(out, allow_nan=False)
    return out


ORDER = {"id": "dbl_first", "before": "doublets", "after": "normalisation", "description": "Doublets first."}
HVG_COUNTS = {"id": "hvg_counts", "call": "scanpy.pp.highly_variable_genes", "kwarg": "layer",
              "when": {"flavor": ["seurat_v3", "seurat_v3_paper"]}, "missing": "violation",
              "description": "seurat_v3 needs counts."}
SEED = {"id": "seed", "any_call": ["numpy.random.seed", "random.seed"], "or_kwarg": ["random_state", "seed"],
        "description": "Set a seed."}


class TestOrderRules(unittest.TestCase):
    def one(self, scripts, rule=ORDER):
        (r,) = run_rules(scripts, order_rules=[rule])
        self.assertEqual((r["id"], r["type"], r["level"], r["description"]),
                         (rule["id"], "order", rule.get("level", "warn"), rule["description"]))
        return r

    def test_ok(self):
        r = self.one("sc.pp.scrublet(a)\nsc.pp.normalize_total(a)\n")
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["evidence"], [
            {"file": "scripts/01.py", "line": 2, "name": "scanpy.pp.scrublet", "role": "before"},
            {"file": "scripts/01.py", "line": 3, "name": "scanpy.pp.normalize_total", "role": "after"}])

    def test_violation_uses_first_occurrences(self):
        r = self.one("sc.pp.normalize_total(a)\nsc.pp.scrublet(a)\nsc.pp.normalize_total(a)\n")
        self.assertEqual(r["status"], "violation")
        self.assertEqual([(e["role"], e["line"]) for e in r["evidence"]], [("before", 3), ("after", 2)])
        self.assertIn("scripts/01.py:3", r["detail"])

    def test_not_applicable_when_a_side_is_absent(self):
        r = self.one("sc.pp.normalize_total(a)\n")
        self.assertEqual((r["status"], r["evidence"]), ("not_applicable", []))
        self.assertIn("step doublets", r["detail"])
        self.assertEqual(self.one("x = 1\n")["status"], "not_applicable")

    def test_order_across_two_files(self):
        scrublet = "import scanpy as sc\nsc.pp.scrublet(a)\n"
        norm = "import scanpy as sc\n\n\n\nsc.pp.normalize_total(a)\n"
        # Files sort lexically: the line number inside a later file does not matter.
        r = self.one({"scripts/01_qc.py": scrublet, "scripts/02_norm.py": norm})
        self.assertEqual(r["status"], "ok")
        r = self.one({"scripts/02_qc.py": scrublet, "scripts/01_norm.py": norm})
        self.assertEqual(r["status"], "violation")
        self.assertEqual([(e["file"], e["line"]) for e in r["evidence"]],
                         [("scripts/02_qc.py", 2), ("scripts/01_norm.py", 5)])

    def test_import_line_is_not_the_position_of_a_step(self):
        # scrublet is imported at the top but only normalisation is ever called.
        r = self.one("import scrublet\nsc.pp.normalize_total(a)\n")
        self.assertEqual(r["status"], "undetermined")
        self.assertIn("import", r["detail"])
        # An early import does not rescue a late call either.
        r = self.one("import scrublet\nsc.pp.normalize_total(a)\nsc.pp.scrublet(a)\n")
        self.assertEqual(r["status"], "violation")

    def test_regex_positions_never_give_a_violation(self):
        broken = "import scanpy as sc\nsc.pp.normalize_total(a)\nsc.pp.scrublet(a)\nx = (\n"
        r = self.one({"scripts/01.py": broken})
        self.assertEqual(r["status"], "undetermined")
        self.assertTrue(all(e["approx"] for e in r["evidence"]))
        r = self.one({"scripts/01.py": "import scanpy as sc\nsc.pp.scrublet(a)\nsc.pp.normalize_total(a)\nx = (\n"})
        self.assertEqual(r["status"], "ok")

    def test_call_glob_sides_and_level(self):
        rule = {"id": "g", "before": "scanpy.pp.log1p", "after": "scanpy.tl.*", "description": "d", "level": "fail"}
        self.assertEqual(self.one("sc.pp.log1p(a)\nsc.tl.leiden(a)\n", rule)["status"], "ok")
        r = self.one("sc.tl.leiden(a)\nsc.pp.log1p(a)\n", rule)
        self.assertEqual((r["status"], r["level"]), ("violation", "fail"))
        self.assertEqual(self.one("sc.tl.leiden(a)\n", rule)["status"], "not_applicable")
        same = dict(rule, after="scanpy.pp.*")
        self.assertEqual(self.one("sc.pp.log1p(a)\n", same)["status"], "undetermined")


class TestArgRules(unittest.TestCase):
    def one(self, scripts, rule=HVG_COUNTS):
        (r,) = run_rules(scripts, arg_rules=[rule])
        self.assertEqual(r["type"], "arg")
        return r

    def test_ok(self):
        r = self.one('sc.pp.highly_variable_genes(a, flavor="seurat_v3", layer="counts")\n')
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["evidence"], [{"file": "scripts/01.py", "line": 2, "status": "ok",
                                          "name": "scanpy.pp.highly_variable_genes", "note": 'layer="counts"'}])
        # A non-literal value still counts as passed when the rule has no "expect".
        self.assertEqual(self.one('sc.pp.highly_variable_genes(a, flavor="seurat_v3_paper", layer=L)\n')["status"], "ok")

    def test_violation_when_missing(self):
        r = self.one('sc.pp.highly_variable_genes(a, flavor="seurat_v3")\n')
        self.assertEqual(r["status"], "violation")
        self.assertEqual(r["evidence"][0]["note"], "layer not passed")
        # A literal None is the same as not passing it.
        self.assertEqual(self.one('sc.pp.highly_variable_genes(a, flavor="seurat_v3", layer=None)\n')["status"],
                         "violation")
        # One bad call is enough, and only the violating calls are the evidence.
        r = self.one('sc.pp.highly_variable_genes(a, flavor="seurat_v3", layer="counts")\n'
                     'sc.pp.highly_variable_genes(b, flavor="seurat_v3")\n')
        self.assertEqual((r["status"], [e["line"] for e in r["evidence"]]), ("violation", [3]))

    def test_missing_ok(self):
        rule = dict(HVG_COUNTS, missing="ok", expect="counts")
        self.assertEqual(self.one('sc.pp.highly_variable_genes(a, flavor="seurat_v3")\n', rule)["status"], "ok")

    def test_not_applicable(self):
        for body in ("x = 1\n", "sc.pp.highly_variable_genes(a)\n",
                     'sc.pp.highly_variable_genes(a, flavor="seurat")\n'):
            r = self.one(body)
            self.assertEqual((r["status"], r["evidence"]), ("not_applicable", []), body)

    def test_undetermined(self):
        for body in ('sc.pp.highly_variable_genes(a, flavor=FLAVOR)\n',               # when: not a literal
                     'sc.pp.highly_variable_genes(a, **kw)\n',                         # when: hidden in **kw
                     'sc.pp.highly_variable_genes(a, flavor="seurat_v3", **kw)\n'):    # kwarg: hidden in **kw
            self.assertEqual(self.one(body)["status"], "undetermined", body)
        # The keyword is visible next to **kw: decided.
        self.assertEqual(self.one('sc.pp.highly_variable_genes(a, flavor="seurat_v3", layer="c", **kw)\n')["status"], "ok")
        # A file that only the regex scanner could read: arguments unknown, never "kwarg missing".
        broken = 'import scanpy as sc\nsc.pp.highly_variable_genes(a, flavor="seurat_v3")\nx = (\n'
        r = self.one({"scripts/01.py": broken})
        self.assertEqual(r["status"], "undetermined")
        self.assertTrue(r["evidence"][0]["approx"])
        # R is always regex-derived.
        rule = {"id": "r", "call": "NormalizeData", "kwarg": "scale.factor", "missing": "violation", "description": "d"}
        self.assertEqual(self.one({"scripts/a.R": "library(Seurat)\nx <- NormalizeData(x)\n"}, rule)["status"],
                         "undetermined")

    def test_expect_filters(self):
        rule = {"id": "e", "call": "scanpy.get.aggregate", "kwarg": "layer", "when": {"func": "sum"},
                "expect": {"regex": "^(raw_)?counts$"}, "missing": "violation", "description": "d"}
        call = 'sc.get.aggregate(a, by="d", func={}, layer={})\n'
        self.assertEqual(self.one(call.format('"sum"', '"raw_counts"'), rule)["status"], "ok")
        r = self.one(call.format('"sum"', '"lognorm"'), rule)
        self.assertEqual((r["status"], r["evidence"][0]["note"]), ("violation", 'layer="lognorm"'))
        self.assertEqual(self.one(call.format('"sum"', "LAYER"), rule)["status"], "undetermined")
        self.assertEqual(self.one(call.format('"mean"', '"lognorm"'), rule)["status"], "not_applicable")
        # A literal list matches when any item does.
        self.assertEqual(self.one(call.format('["mean", "sum"]', '"lognorm"'), rule)["status"], "violation")
        for flt, status in (({"in": ["counts", "raw"]}, "ok"), ({"startswith": "log"}, "violation"),
                            ({"eq": "counts"}, "ok"), ({"ne": "counts"}, "violation"), (["counts"], "ok")):
            got = self.one(call.format('"sum"', '"counts"'), dict(rule, expect=flt))["status"]
            self.assertEqual(got, status, flt)

    def test_when_step(self):
        rule = {"id": "b", "call": "scanpy.pp.highly_variable_genes", "kwarg": "batch_key",
                "when_step": "integration", "missing": "violation", "description": "d"}
        hvg = "sc.pp.highly_variable_genes(a)\n"
        r = self.one(hvg, rule)
        self.assertEqual((r["status"], r["detail"]), ("not_applicable", "step integration not found"))
        self.assertEqual(self.one("import harmonypy\n" + hvg, rule)["status"], "violation")
        self.assertEqual(self.one('import harmonypy\nsc.pp.highly_variable_genes(a, batch_key="s")\n', rule)["status"], "ok")


class TestPresenceRules(unittest.TestCase):
    def one(self, scripts, rule=SEED):
        (r,) = run_rules(scripts, presence_rules=[rule])
        self.assertEqual(r["type"], "presence")
        return r

    def test_ok_by_kwarg_or_call(self):
        r = self.one("sc.pp.scrublet(a, random_state=0)\n")
        self.assertEqual((r["status"], r["evidence"][0]["note"]), ("ok", "random_state=0"))
        r = self.one("import numpy as np\nnp.random.seed(1)\nsc.pp.scrublet(a)\n")
        self.assertEqual((r["status"], r["evidence"][0]["name"]), ("ok", "numpy.random.seed"))
        self.assertEqual(self.one("sc.pp.scrublet(a)\nfoo(seed=3)\n", dict(SEED, or_kwarg="seed"))["status"], "ok")

    def test_violation(self):
        r = self.one("sc.pp.scrublet(a)\n")
        self.assertEqual((r["status"], r["evidence"]), ("violation", []))
        self.assertEqual(self.one("sc.pp.scrublet(a, random_state=None)\n")["status"], "violation")

    def test_not_applicable_without_any_catalogued_tool(self):
        self.assertEqual(self.one("print(1)\n")["status"], "not_applicable")

    def test_undetermined(self):
        r = self.one("sc.pp.scrublet(a, random_state=SEED)\n")
        self.assertEqual((r["status"], r["evidence"][0]["note"]), ("undetermined", "random_state is not a literal"))
        self.assertEqual(self.one("sc.pp.scrublet(a, **kw)\n")["status"], "undetermined")
        broken = "import scanpy as sc\nsc.pp.scrublet(a)\nx = (\n"
        self.assertEqual(self.one({"scripts/01.py": broken})["status"], "undetermined")
        # Shell records are regex-derived too, but they hold no keyword arguments to miss.
        scripts = {"scripts/01.py": "import scanpy as sc\nsc.pp.scrublet(a)\n", "scripts/01.sh": "python 01.py\n"}
        self.assertEqual(self.one(scripts)["status"], "violation")


class TestShippedRules(unittest.TestCase):
    def statuses(self, body):
        cat = load_catalogue()
        scan = scan_scripts({"scripts/01.py": "import scanpy as sc\nimport harmonypy as hm\n" + body})
        return {r["id"]: r["status"] for r in evaluate_rules(scan, classify(scan, cat), cat)}

    def test_sound_pipeline_has_no_violation(self):
        got = self.statuses(
            'sc.pp.scrublet(a, batch_key="s", random_state=0)\n'
            "sc.pp.normalize_total(a)\n"
            'sc.pp.highly_variable_genes(a, flavor="seurat_v3", layer="counts", batch_key="s")\n'
            "sc.pp.pca(a)\nhm.run_harmony(x, obs, 's')\nsc.pp.neighbors(a)\nsc.tl.leiden(a)\n"
            'pb = sc.get.aggregate(a, by=["s"], func="sum", layer="counts")\n')
        self.assertEqual(got.pop("pseudobulk_on_counts_decoupler"), "not_applicable")
        self.assertEqual(set(got.values()), {"ok"}, got)
        self.assertEqual(len(got), 9)

    def test_each_shipped_rule_can_fire(self):
        got = self.statuses(
            "sc.pp.normalize_total(a)\nsc.pp.scrublet(a)\n"
            "sc.pp.pca(a)\n"
            'sc.pp.highly_variable_genes(a, flavor="seurat_v3")\n'
            "sc.pp.neighbors(a)\nsc.tl.leiden(a)\nhm.run_harmony(x, obs, 's')\n"
            'pb = sc.get.aggregate(a, by=["s"], func="sum")\n'
            "import decoupler as dc\npb2 = dc.get_pseudobulk(a, sample_col='s', groups_col='c')\n")
        self.assertEqual(got.pop("neighbours_before_clustering"), "ok")
        self.assertEqual(set(got.values()), {"violation"}, got)
        got = self.statuses("sc.tl.leiden(a)\nsc.pp.neighbors(a)\n")
        self.assertEqual(got["neighbours_before_clustering"], "violation")
        # harmonypy is imported but never called: the step is present, its position is not known.
        self.assertEqual(got["integration_before_neighbours"], "undetermined")


@unittest.skipUnless(os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE.is_dir(),
                     "set SCRNA_EVAL_SMOKE=1 (needs example_data/run1)")
class TestExampleRun(unittest.TestCase):
    def test_example_scripts_classify(self):
        from scrna_eval.run_loader import load_run
        bundle = load_run(EXAMPLE)
        scan = scan_scripts(bundle.scripts)
        self.assertEqual(len(scan["files"]), 6)
        result = classify(scan, load_catalogue())
        self.assertIn("scrublet", tools_of(result, "doublets"))
        self.assertIn("harmony", tools_of(result, "integration"))
        self.assertIn("pydeseq2", tools_of(result, "de_condition"))
        self.assertIn("rank_genes_groups", tools_of(result, "marker_detection"))
        self.assertNotIn("rank_genes_groups", tools_of(result, "de_condition"))
        self.assertFalse(tools_of(result, "integration")["harmony"]["import_only"])
        json.dumps({"scan": scan, "result": result}, allow_nan=False)


# --------------------------------------------------------------------------- review fixes (Phase 5)

def statuses_of(result, step):
    return {t["tool"]: t["status"] for t in result["steps"][step]["tools"]}


def _strings(obj):
    """Every string (keys included) in a JSON-like value."""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _strings(k)
            yield from _strings(v)
    elif isinstance(obj, list):
        for x in obj:
            yield from _strings(x)


SURROGATES = {
    "scripts/01.py": 'import scanpy as sc\n'
                     'sc.tl.leiden(adata, random_state="\\ud800")\n'
                     'sc.get.aggregate(adata, by=["a\\udfff"], func="sum", layer="\\ud83d")\n'
                     'f(x={"k\\ud800": "v\\ud800"})\n',
    "scripts/02_broken.py": 'import scanpy as sc\nsc.tl.leiden(adata, key="\\ud800"\n',
    "scripts/03.sh": "python scripts/\ud800x.py --flag\n",
    "scripts/04_\ud800.py": "import scanpy as sc\nsc.pp.neighbors(adata)\n",
}


class TestUnencodableStrings(unittest.TestCase):
    """F1: a lone surrogate in a script must not reach the report (the UTF-8 file write would fail)."""

    def test_every_string_in_the_scan_encodes_as_utf8(self):
        scan = scan_scripts(SURROGATES)
        for s in _strings(scan):
            s.encode("utf-8")
        json.dumps(scan, allow_nan=False).encode("utf-8")
        json.dumps(scan, allow_nan=False, ensure_ascii=False).encode("utf-8")
        leiden = calls_named(scan, "scanpy.tl.leiden")[0]
        self.assertEqual(leiden["kwargs"]["random_state"], "?")
        self.assertEqual(calls_named(scan, "scanpy.get.aggregate")[0]["kwargs"]["layer"], "?")
        self.assertEqual(calls_named(scan, "python")[0]["target"], "scripts/?x.py")
        self.assertIn("scripts/04_?.py", [f["file"] for f in scan["files"]])

    def test_classification_and_rule_notes_encode_as_utf8(self):
        cat = load_catalogue()
        scan = scan_scripts(SURROGATES)
        result = classify(scan, cat)
        rules = evaluate_rules(scan, result, cat)
        for s in _strings([result, rules]):
            s.encode("utf-8")
        by = {r["id"]: r for r in rules}
        self.assertEqual(by["random_seed_set"]["status"], "ok")
        self.assertIn('random_state="?"', [e["note"] for e in by["random_seed_set"]["evidence"]])
        self.assertEqual(by["pseudobulk_on_counts"]["evidence"][0]["note"], 'layer="?"')

    def test_ordinary_non_ascii_text_is_kept(self):
        scan = scan_scripts({"scripts/a.py": 'import scanpy as sc\nsc.tl.leiden(adata, key_added="caf\u00e9 \U0001f600")\n'})
        self.assertEqual(scan["calls"][0]["kwargs"]["key_added"], "caf\u00e9 \U0001f600")


class TestResolvedMatching(unittest.TestCase):
    """F3: a package-rooted pattern matches only a call whose root name was imported."""

    VARIABLE = ('import scanpy as sc\n'
                'sc.tl.leiden(adata, key_added="louvain")\n'
                'louvain = adata.obs["louvain"]\n'
                'louvain.value_counts()\n')

    def test_scan_marks_resolved_calls(self):
        scan = scan_scripts({"scripts/a.py": self.VARIABLE + "sc.pp.neighbors(adata)\nadata.obs.groupby('x').size()\n"})
        by = {c["raw"]: c for c in scan["calls"]}
        self.assertIs(by["sc.tl.leiden"]["resolved"], True)
        self.assertIs(by["louvain.value_counts"]["resolved"], False)
        self.assertIs(by["adata.obs.groupby"]["resolved"], False)
        self.assertIs(by["<expr>.size"]["resolved"], False)
        approx = scan_scripts({"scripts/a.R": "louvain.fn(x)\n"})["calls"][0]
        self.assertNotIn("resolved", approx)

    def test_variable_named_like_a_package_is_not_the_tool(self):
        cat = load_catalogue()
        scan = scan_scripts({"scripts/a.py": self.VARIABLE})
        result = classify(scan, cat)
        self.assertEqual(statuses_of(result, "clustering"), {"leiden": "accepted"})

    def test_imported_package_still_matches(self):
        cat = load_catalogue()
        scan = scan_scripts({"scripts/a.py": "import louvain\npart = louvain.find_partition(g, louvain.ModularityVertexPartition)\n"})
        tool = [t for t in classify(scan, cat)["steps"]["clustering"]["tools"] if t["tool"] == "louvain"][0]
        self.assertFalse(tool["import_only"])
        self.assertIn("louvain.find_partition", [e["name"] for e in tool["evidence"]])

    def test_unresolved_call_matches_only_a_leading_star_pattern(self):
        cat = mini_catalogue()
        cat["steps"]["de"] = {"title": "DE", "tools": {
            "suffix": {"match": ["*.deseq2"], "status": "accepted"},
            "rooted": {"match": ["dds.*"], "status": "neutral"}}}
        cat = validate_catalogue(cat)
        scan = scan_scripts({"scripts/a.py": "dds = make()\ndds.deseq2()\n"})
        self.assertEqual(statuses_of(classify(scan, cat), "de"), {"suffix": "accepted"})

    def test_regex_records_keep_matching_bare_patterns(self):
        cat = load_catalogue()
        scan = scan_scripts({"scripts/a.R": "cl <- cluster_louvain(g)\n",
                             "scripts/b.py": "import scanpy as sc\nsc.tl.louvain(adata\n"})
        tool = [t for t in classify(scan, cat)["steps"]["clustering"]["tools"] if t["tool"] == "louvain"][0]
        self.assertEqual({e["file"] for e in tool["evidence"]}, {"scripts/a.R", "scripts/b.py"})

    def test_rules_use_the_same_matching(self):
        seed = {"id": "seed", "any_call": ["random.seed"], "description": "Set a seed."}
        arg = {"id": "arg", "call": "louvain.*", "kwarg": "seed", "missing": "violation", "description": "d"}
        order = {"id": "ord", "before": "louvain.*", "after": "scanpy.pp.scrublet", "description": "d"}
        body = ("sc.pp.scrublet(adata)\nrandom = Thing()\nrandom.seed(1)\n"
                "louvain = adata.obs['louvain']\nlouvain.value_counts()\n")
        by = {r["id"]: r for r in run_rules(body, presence_rules=[seed], arg_rules=[arg], order_rules=[order])}
        self.assertEqual(by["seed"]["status"], "violation")
        self.assertEqual(by["arg"]["status"], "not_applicable")
        self.assertEqual(by["ord"]["status"], "not_applicable")
        by = {r["id"]: r for r in run_rules("import random\nsc.pp.scrublet(adata)\nrandom.seed(1)\n",
                                            presence_rules=[seed])}
        self.assertEqual(by["seed"]["status"], "ok")


class TestRmdChunks(unittest.TestCase):
    """F4: in .Rmd / .qmd only the fenced {r} chunks are code."""

    RMD = ('---\ntitle: "x"\n---\n'                                                    # 1-3
           'cluster_louvain (the igraph default) was not used; library(DESeq2) neither.\n'   # 4
           '```{r setup, include=FALSE}\n'                                             # 5
           'library(Seurat)\n'                                                         # 6
           'obj <- FindClusters(obj)\n'                                                # 7
           '```\n'                                                                     # 8
           'We did not call RunHarmony(obj) here.\n'                                   # 9
           '```{python}\nsc.tl.louvain(adata)\n```\n'                                  # 10-12
           '```\nDESeq(dds)\n```\n'                                                    # 13-15
           '```{r}\n'                                                                  # 16
           'm <- FindAllMarkers(obj)\n')                                               # 17 (unclosed)

    def test_only_r_chunks_are_scanned_with_original_lines(self):
        for name in ("scripts/a.Rmd", "scripts/a.qmd"):
            scan = scan_scripts({name: self.RMD})
            self.assertEqual([(c["name"], c["line"]) for c in scan["calls"]],
                             [("FindClusters", 7), ("FindAllMarkers", 17)], name)
            self.assertEqual([(i["module"], i["line"]) for i in scan["imports"]], [("Seurat", 6)], name)

    def test_prose_gives_no_finding(self):
        cat = load_catalogue()
        scan = scan_scripts({"scripts/a.Rmd": self.RMD})
        result = classify(scan, cat)
        self.assertEqual(statuses_of(result, "clustering"), {"seurat_clusters": "accepted"})
        self.assertFalse(result["steps"]["integration"]["found"])
        self.assertFalse(result["steps"]["de_condition"]["found"])

    def test_plain_r_file_is_scanned_whole(self):
        scan = scan_scripts({"scripts/a.R": "cl <- cluster_louvain(g)\n"})
        self.assertEqual([c["name"] for c in scan["calls"]], ["cluster_louvain"])


class TestAfterMatch(unittest.TestCase):
    """F5: "after_match": "any" accepts a later occurrence of the after side."""

    PLOT_THEN_INTEGRATE = ('import scanpy as sc\nimport scanpy.external as sce\n'
                           'sc.pp.neighbors(adata)\nsc.tl.umap(adata)\n'
                           'sce.pp.harmony_integrate(adata, "batch")\n'
                           'sc.pp.neighbors(adata, use_rep="X_pca_harmony")\n')
    RULE = {"id": "r", "before": "scanpy.external.pp.harmony_integrate", "after": "scanpy.pp.neighbors",
            "description": "d"}

    def _status(self, text, **extra):
        return run_rules({"scripts/01.py": text}, order_rules=[dict(self.RULE, **extra)])[0]

    def test_default_compares_first_occurrences(self):
        self.assertEqual(self._status(self.PLOT_THEN_INTEGRATE)["status"], "violation")
        self.assertEqual(self._status(self.PLOT_THEN_INTEGRATE, after_match="first")["status"], "violation")

    def test_any_accepts_a_later_occurrence(self):
        r = self._status(self.PLOT_THEN_INTEGRATE, after_match="any")
        self.assertEqual(r["status"], "ok")
        self.assertEqual([(e["role"], e["line"]) for e in r["evidence"]], [("before", 5), ("after", 6)])

    def test_any_is_still_a_violation_with_no_later_occurrence(self):
        text = self.PLOT_THEN_INTEGRATE.rsplit("sc.pp.neighbors", 1)[0]
        self.assertEqual(self._status(text, after_match="any")["status"], "violation")

    def test_shipped_integration_rule(self):
        cat = load_catalogue()
        rule = [r for r in cat["order_rules"] if r["id"] == "integration_before_neighbours"][0]
        self.assertEqual(rule["after_match"], "any")
        self.assertEqual([r["id"] for r in cat["order_rules"] if "after_match" in r], ["integration_before_neighbours"])
        for text, want in ((self.PLOT_THEN_INTEGRATE, "ok"),
                           (self.PLOT_THEN_INTEGRATE.rsplit("sc.pp.neighbors", 1)[0], "violation")):
            scan = scan_scripts({"scripts/01.py": text})
            by = {r["id"]: r for r in evaluate_rules(scan, classify(scan, cat), cat)}
            self.assertEqual(by["integration_before_neighbours"]["status"], want)

    def test_after_match_is_validated(self):
        with self.assertRaisesRegex(ValueError, "after_match"):
            rule_catalogue(order_rules=[dict(self.RULE, after_match="last")])


class TestPositionalOk(unittest.TestCase):
    """F6: a keyword that may have been passed positionally is undetermined, not a violation."""

    RULE = {"id": "pb", "call": "decoupler.get_pseudobulk", "kwarg": "layer", "missing": "violation",
            "description": "d"}
    POSITIONAL = 'import decoupler as dc\ndc.get_pseudobulk(adata, "sample", "cell_type", None, "counts")\n'

    def _status(self, text, **extra):
        return run_rules({"scripts/01.py": text}, arg_rules=[dict(self.RULE, **extra)])[0]

    def test_without_the_key_an_absent_keyword_is_missing(self):
        self.assertEqual(self._status(self.POSITIONAL)["status"], "violation")

    def test_more_positional_arguments_than_positional_ok_is_undetermined(self):
        r = self._status(self.POSITIONAL, positional_ok=4)
        self.assertEqual(r["status"], "undetermined")
        self.assertIn("5 positional arguments", r["evidence"][0]["note"])

    def test_at_or_below_positional_ok_is_still_missing(self):
        text = 'import decoupler as dc\ndc.get_pseudobulk(adata, "sample", "cell_type", None)\n'
        self.assertEqual(self._status(text, positional_ok=4)["status"], "violation")
        self.assertEqual(self._status(text, positional_ok=3)["status"], "undetermined")

    def test_keyword_wins(self):
        text = 'import decoupler as dc\ndc.get_pseudobulk(adata, "s", "g", None, layer="counts")\n'
        self.assertEqual(self._status(text, positional_ok=0)["status"], "ok")

    def test_shipped_decoupler_rule(self):
        cat = load_catalogue()
        self.assertEqual([r["id"] for r in cat["arg_rules"] if "positional_ok" in r], ["pseudobulk_on_counts_decoupler"])
        for text, want in ((self.POSITIONAL, "undetermined"),
                           ('import decoupler as dc\ndc.get_pseudobulk(adata, "sample", "cell_type")\n', "violation"),
                           ('import decoupler as dc\ndc.pp.pseudobulk(adata, sample_col="s", groups_col="g")\n', "violation"),
                           ('import decoupler as dc\ndc.pp.pseudobulk(adata, "s", "g", layer="counts")\n', "ok")):
            scan = scan_scripts({"scripts/01.py": text})
            by = {r["id"]: r for r in evaluate_rules(scan, classify(scan, cat), cat)}
            self.assertEqual(by["pseudobulk_on_counts_decoupler"]["status"], want, text)

    def test_positional_ok_is_validated(self):
        for bad in (-1, True, "3", 1.5):
            with self.assertRaisesRegex(ValueError, "positional_ok"):
                rule_catalogue(arg_rules=[dict(self.RULE, positional_ok=bad)])


class TestImportOrder(unittest.TestCase):
    """F8: imports are sorted by (file, line)."""

    def test_imports_are_in_line_order(self):
        text = ("import scanpy as sc\n"
                "def f():\n    import harmonypy\n    return harmonypy\n"
                "import numpy as np\n")
        broken = "from a import b\nimport c\nfrom d import e\nx = (\n"
        scan = scan_scripts({"scripts/b.py": text, "scripts/a.py": broken})
        self.assertEqual([(i["file"], i["line"]) for i in scan["imports"]],
                         [("scripts/a.py", 1), ("scripts/a.py", 2), ("scripts/a.py", 3),
                          ("scripts/b.py", 1), ("scripts/b.py", 3), ("scripts/b.py", 5)])


# --------------------------------------------------------------------------- Stage 4: loops, job order

LOOPS = """\
import scanpy as sc
sc.pp.neighbors(a)
for s in samples(a):
    sc.pp.scrublet(sub)
    while cond(sub):
        sc.tl.leiden(sub)
else:
    sc.pp.pca(a)
out = [sc.pp.scale(x) for x in parts(a)]
both = {k: f(v) for k in keys(a) for v in vals(k)}
"""


class TestLoopDepth(unittest.TestCase):
    def test_depth_of_python_calls(self):
        scan = scan_scripts({"scripts/01.py": LOOPS})
        got = {c["raw"]: c["loop_depth"] for c in scan["calls"]}
        self.assertEqual(got, {
            "sc.pp.neighbors": 0, "samples": 0, "sc.pp.scrublet": 1, "cond": 2, "sc.tl.leiden": 2,
            "sc.pp.pca": 0,                                  # the else branch runs once
            "sc.pp.scale": 1, "parts": 0,                    # the first iterable is evaluated once
            "f": 1, "keys": 0, "vals": 1})
        json.dumps(scan, allow_nan=False)

    def test_regex_records_have_no_depth(self):
        scan = scan_scripts({"scripts/01.R": "for (s in x) {\n  scDblFinder(s)\n}\n",
                             "scripts/02.py": "for s in x:\n    f(s\n", "scripts/03.sh": "python a.py\n"})
        self.assertTrue(scan["calls"])
        for call in scan["calls"]:
            self.assertNotIn("loop_depth", call)

    RULE = {"id": "per_sample", "call": "scanpy.pp.scrublet", "kwarg": "batch_key", "missing": "violation",
            "description": "d"}

    def status(self, text, **extra):
        cat = rule_catalogue(arg_rules=[dict(self.RULE, **extra)])
        scan = scan_scripts({"scripts/01.py": "import scanpy as sc\n" + text})
        (row,) = evaluate_rules(scan, classify(scan, cat), cat)
        return row

    def test_loop_ok_makes_a_missing_keyword_in_a_loop_undetermined(self):
        looped = "for s in samples:\n    sc.pp.scrublet(sub)\n"
        row = self.status(looped, loop_ok=True)
        self.assertEqual(row["status"], "undetermined")
        self.assertIn("inside a loop (depth 1)", row["evidence"][0]["note"])
        self.assertEqual(self.status(looped)["status"], "violation")                  # option off
        self.assertEqual(self.status(looped, loop_ok=False)["status"], "violation")
        self.assertEqual(self.status("sc.pp.scrublet(a)\n", loop_ok=True)["status"], "violation")
        self.assertEqual(self.status("for s in x:\n    sc.pp.scrublet(a, batch_key='s')\n", loop_ok=True)["status"], "ok")
        # One call outside a loop is still a violation, whatever the others are.
        self.assertEqual(self.status(looped + "sc.pp.scrublet(a)\n", loop_ok=True)["status"], "violation")

    def test_loop_ok_is_validated(self):
        for bad in (1, "yes", None):
            with self.assertRaisesRegex(ValueError, "loop_ok"):
                rule_catalogue(arg_rules=[dict(self.RULE, loop_ok=bad)])

    def test_shipped_rule_allows_a_loop(self):
        cat = load_catalogue()
        scan = scan_scripts({"scripts/01.py": "import scanpy as sc\nfor s in x:\n    sc.pp.scrublet(sub)\n"})
        by = {r["id"]: r for r in evaluate_rules(scan, classify(scan, cat), cat)}
        self.assertEqual(by["doublets_per_sample"]["status"], "undetermined")


class TestShellVariables(unittest.TestCase):
    def test_a_variable_holding_python_is_a_command(self):
        text = ("PY=env/.venv/bin/python\nOUT=/data/out\n$PY scripts/01_a.py x\n${PY} scripts/02_b.py\n"
                "$OUT scripts/03_c.py\n$UNSET scripts/04_d.py\nPY=echo\n$PY scripts/05_e.py\n")
        calls = scan_scripts({"scripts/run.sh": text})["calls"]
        self.assertEqual([(c["line"], c["name"], c["raw"], c["target"]) for c in calls],
                         [(3, "python", "$PY", "scripts/01_a.py"), (4, "python", "${PY}", "scripts/02_b.py")])


def _logs(*pairs):
    return [{"path": f"logs/{s}_{j}.out", "script": s, "job_id": str(j)} for s, j in pairs]


class TestJobOrder(unittest.TestCase):
    SCRIPTS = {
        "scripts/01_norm.py": "import scanpy as sc\nsc.pp.normalize_total(a)\n",
        "scripts/02_doublets.py": "import scanpy as sc\nsc.pp.scrublet(a, batch_key='s')\n",
        "scripts/03_cluster.py": "import scanpy as sc\nsc.pp.neighbors(a)\nsc.tl.leiden(a)\n",
        "scripts/helpers.py": "def f():\n    return 1\n",
        "scripts/run_all.sh": "PY=python\n$PY scripts/03_cluster.py\n$PY scripts/01_norm.py\n",
    }

    def test_no_logs_or_no_match_is_none(self):
        from scrna_eval.methods_scan import job_order
        scan = scan_scripts(self.SCRIPTS)
        self.assertIsNone(job_order(scan, []))
        self.assertIsNone(job_order(scan, None))
        self.assertIsNone(job_order(scan, _logs(("other", 5))))
        self.assertIsNone(job_order(scan, [{"path": "logs/x.out", "script": "01_norm", "job_id": "abc"}]))

    def test_last_job_wins_and_unplaced_keep_their_place_by_name(self):
        from scrna_eval.methods_scan import job_order
        scan = scan_scripts(self.SCRIPTS)
        order = job_order(scan, _logs(("01_norm", 9), ("01_norm", 300), ("02_doublets", 20), ("03_cluster", 100)))
        self.assertEqual(order["files"], ["scripts/02_doublets.py", "scripts/03_cluster.py", "scripts/helpers.py",
                                          "scripts/run_all.sh", "scripts/01_norm.py"])
        self.assertEqual(order["unplaced"], ["scripts/helpers.py", "scripts/run_all.sh"])
        self.assertEqual(order["scripts"][0], {"file": "scripts/02_doublets.py", "job_id": 20, "via": "job log"})
        self.assertEqual(order["scripts"][2], {"file": "scripts/helpers.py", "job_id": None, "via": None})
        json.dumps(order, allow_nan=False)

    def test_wrapper_job_places_the_scripts_it_runs(self):
        from scrna_eval.methods_scan import job_order
        scan = scan_scripts(self.SCRIPTS)
        # 03 has an earlier job of its own; the wrapper's job is later and wins. 01 has none.
        order = job_order(scan, _logs(("02_doublets", 20), ("03_cluster", 30), ("run_all", 50)))
        # helpers.py has no job: it stays straight after 03_cluster.py, the placed file before it by name.
        self.assertEqual(order["files"], ["scripts/02_doublets.py", "scripts/run_all.sh", "scripts/03_cluster.py",
                                          "scripts/helpers.py", "scripts/01_norm.py"])
        by = {s["file"]: s for s in order["scripts"]}
        self.assertEqual(by["scripts/03_cluster.py"], {"file": "scripts/03_cluster.py", "job_id": 50,
                                                       "via": "wrapper scripts/run_all.sh"})
        self.assertEqual(by["scripts/01_norm.py"]["job_id"], 50)
        self.assertEqual(order["unplaced"], ["scripts/helpers.py"])
        # A later job of its own beats the wrapper.
        order = job_order(scan, _logs(("03_cluster", 70), ("run_all", 50)))
        self.assertEqual(order["files"][-2:], ["scripts/03_cluster.py", "scripts/helpers.py"])

    def test_reorder_scan_changes_rule_results_not_the_scan(self):
        from scrna_eval.methods_scan import job_order, reorder_scan
        cat = load_catalogue()
        scan = scan_scripts(self.SCRIPTS)
        before = copy.deepcopy(scan)
        static = {r["id"]: r["status"] for r in evaluate_rules(scan, classify(scan, cat), cat)}
        self.assertEqual(static["doublets_before_normalisation"], "violation")
        jobs = job_order(scan, _logs(("01_norm", 30), ("02_doublets", 20), ("03_cluster", 40)))
        moved = reorder_scan(scan, jobs)
        self.assertEqual(scan, before)
        self.assertEqual([c["file"] for c in moved["calls"] if c["file"].endswith(".py")][:2],
                         ["scripts/02_doublets.py", "scripts/01_norm.py"])
        by = {r["id"]: r["status"] for r in evaluate_rules(moved, classify(scan, cat), cat)}
        self.assertEqual(by["doublets_before_normalisation"], "ok")
        self.assertEqual(by["neighbours_before_clustering"], "ok")

    def test_out_of_order_on_an_unplaced_script_is_undetermined(self):
        from scrna_eval.methods_scan import job_order, reorder_scan
        cat = load_catalogue()
        scan = scan_scripts(self.SCRIPTS)
        jobs = job_order(scan, _logs(("01_norm", 30), ("03_cluster", 40)))      # 02_doublets has no job
        self.assertEqual(jobs["files"][:2], ["scripts/01_norm.py", "scripts/02_doublets.py"])
        moved = reorder_scan(scan, jobs)
        by = {r["id"]: r for r in evaluate_rules(moved, classify(scan, cat), cat)}
        row = by["doublets_before_normalisation"]
        self.assertEqual(row["status"], "undetermined")
        self.assertIn("no job log", row["detail"])
        self.assertNotIn("unplaced", row["evidence"][0])


if __name__ == "__main__":
    unittest.main()
