"""Tests for the methods checks (scrna_eval.self_checks.methods): ``methods_inventory``, ``pipeline_order``."""
import contextlib
import copy
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval.judge_common import Redactor  # noqa: E402
from scrna_eval.methods_scan import DEFAULT_CATALOGUE  # noqa: E402
from scrna_eval.registry import load_check_modules, registered, run_check  # noqa: E402
from scrna_eval.report import build_context, build_report  # noqa: E402
from scrna_eval.run_loader import load_run  # noqa: E402
from scrna_eval.self_checks import methods  # noqa: E402

MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_CFG = ROOT / "tests" / "fixtures" / "mini_config.json"
EXAMPLE = ROOT / "example_data" / "run1"
EXAMPLE_CFG = ROOT / "configs" / "legacy" / "gse243292.json"

load_check_modules()

GOOD = '''\
import scanpy as sc
from pydeseq2.dds import DeseqDataSet

sc.pp.calculate_qc_metrics(adata)
sc.pp.scrublet(adata)
sc.pp.normalize_total(adata)
sc.pp.highly_variable_genes(adata)
sc.tl.leiden(adata)
sc.tl.rank_genes_groups(adata, "leiden")
pb = sc.get.aggregate(adata, by=["donor", "cell_type"], func="sum")
dds = DeseqDataSet(counts=pb, design="~condition")
'''
PER_CELL = '''\
import scanpy as sc
sc.tl.leiden(adata)
sc.tl.rank_genes_groups(adata, "condition", method="wilcoxon")
'''
LOUVAIN = "import scanpy as sc\nsc.tl.louvain(adata)\n"
ALL_REQUIRED = ["qc_metrics", "doublets", "normalisation", "hvg", "clustering", "marker_detection",
                "pseudobulk_aggregation", "de_condition"]


@contextlib.contextmanager
def temp_run(scripts=None, files=None):
    """A run folder holding ``scripts/<name>`` files (and other ``files``), in a temp root."""
    with tempfile.TemporaryDirectory() as td:
        run = Path(td) / "run"
        run.mkdir()
        (run / "analysis.md").write_text("# write-up\n")
        for name, text in {**{f"scripts/{k}": v for k, v in (scripts or {}).items()}, **(files or {})}.items():
            path = run / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        yield run


def inventory(run, root=ROOT, ctx=None, **options):
    bundle = load_run(run)
    ctx = ctx if ctx is not None else {"root": root, "cache": {}}
    res = run_check("structure", {"type": "methods_inventory", **options}, bundle, ctx)
    json.dumps(res.to_dict(), allow_nan=False)
    return res


def kinds(res):
    return [f["kind"] for f in res.metrics["findings"]]


class TestMethodsInventory(unittest.TestCase):
    def test_registered(self):
        self.assertIn("methods_inventory", registered("structure"))

    def test_accepted_tools_pass(self):
        with temp_run({"01.py": GOOD}) as run:
            r = inventory(run, required_steps=ALL_REQUIRED)
        self.assertEqual((r.status, r.passed, r.level), ("complete", True, None))
        m = r.metrics
        self.assertEqual(m["findings"], [])
        self.assertEqual((m["n_scripts"], m["n_calls"], m["unparsed"]), (1, 8, {}))
        self.assertEqual(m["required_steps"], ALL_REQUIRED)
        self.assertEqual([s for s, v in m["steps"].items() if v["found"]], ALL_REQUIRED)
        tool = m["steps"]["de_condition"]["tools"][0]
        self.assertEqual((tool["tool"], tool["status"], tool["n_more_evidence"]), ("pydeseq2", "accepted", 0))
        self.assertEqual({e["kind"] for e in tool["evidence"]}, {"call", "import"})
        cat = json.loads(DEFAULT_CATALOGUE.read_text())
        self.assertEqual((m["catalogue"]["name"], m["catalogue"]["version"]), (cat["catalogue"], cat["version"]))
        self.assertRegex(m["catalogue"]["sha256"], r"^[0-9a-f]{64}$")
        self.assertIn("clustering=leiden", r.reasoning)
        self.assertIn("No catalogued tool for: ambient_rna", r.reasoning)
        self.assertTrue(r.reasoning.endswith(" 0 findings."))

    def test_no_required_steps_and_no_findings_passes(self):
        with temp_run({"01.py": "import scanpy as sc\nsc.tl.leiden(adata)\n"}) as run:
            r = inventory(run)
        self.assertEqual((r.passed, r.metrics["findings"]), (True, []))

    def test_discouraged_tool_warns(self):
        with temp_run({"01.py": LOUVAIN}) as run:
            r = inventory(run)
        self.assertEqual((r.status, r.passed, r.level), ("complete", False, "warn"))
        (f,) = r.metrics["findings"]
        cat = json.loads(DEFAULT_CATALOGUE.read_text())
        self.assertEqual((f["kind"], f["step"], f["tool"], f["level"]),
                         ("discouraged_tool", "clustering", "louvain", "warn"))
        self.assertIn(cat["steps"]["clustering"]["tools"]["louvain"]["why"], f["message"])
        self.assertEqual(f["evidence"], [{"file": "scripts/01.py", "line": 2, "name": "scanpy.tl.louvain",
                                          "kind": "call"}])
        self.assertIn("clustering=louvain (discouraged)", r.reasoning)
        self.assertIn("1 finding:", r.reasoning)

    def test_missing_required_step_warns_unless_expected_absent(self):
        with temp_run({"01.py": "import scanpy as sc\nsc.tl.leiden(adata)\n"}) as run:
            r = inventory(run, required_steps=["clustering", "doublets", "ambient_rna"])
            ok = inventory(run, required_steps=["clustering", "doublets", "ambient_rna"],
                           expect_absent_ok={"doublets": "sorted nuclei", "ambient_rna": "CellBender upstream"})
        self.assertEqual((r.passed, r.level), (False, "warn"))
        self.assertEqual([(f["kind"], f["step"], f["evidence"]) for f in r.metrics["findings"]],
                         [("required_step_missing", "doublets", []), ("required_step_missing", "ambient_rna", [])])
        self.assertEqual((ok.passed, ok.metrics["findings"]), (True, []))
        self.assertEqual(ok.metrics["steps"]["doublets"]["absent_ok"], "sorted nuclei")
        self.assertNotIn("absent_ok", ok.metrics["steps"]["clustering"])

    def test_unknown_step_name_is_an_error(self):
        with temp_run({"01.py": GOOD}) as run:
            r = inventory(run, required_steps=["clusterin"])
        self.assertEqual(r.status, "error")
        self.assertIn("clusterin", r.reasoning)

    def test_per_cell_de_finding(self):
        with temp_run({"01.py": PER_CELL}) as run:
            r = inventory(run)
        self.assertEqual((r.passed, r.level, kinds(r)), (False, "warn", ["no_replicate_level_de"]))
        f = r.metrics["findings"][0]
        self.assertEqual((f["step"], f["message"]), ("de_condition", methods.PER_CELL_DE_MESSAGE))
        self.assertEqual(f["evidence"][0]["name"], "scanpy.tl.rank_genes_groups")

    def test_per_cell_de_finding_not_for_pseudobulk_pattern(self):
        aggregated_only = PER_CELL + 'pb = sc.get.aggregate(adata, by=["donor"], func="sum")\n'
        r_script = "library(Seurat)\nlibrary(MAST)\nm <- FindAllMarkers(obj)\nz <- MAST::zlm(~ cond, sca)\n"
        with temp_run({"01.py": GOOD}) as good, temp_run({"01.py": aggregated_only}) as agg, \
                temp_run({"01.R": r_script}) as neutral:
            self.assertEqual(kinds(inventory(good)), [])
            self.assertEqual(kinds(inventory(agg)), [])
            r = inventory(neutral)
        # A neutral DE tool (MAST) is not replicate-level: the step is found, the finding still fires.
        self.assertTrue(r.metrics["steps"]["de_condition"]["found"])
        self.assertEqual(kinds(r), ["no_replicate_level_de"])
        self.assertIn("de_condition=mast (neutral)", r.reasoning)

    def test_evidence_capped_at_five_with_count(self):
        text = "import scanpy as sc\n" + "sc.tl.leiden(adata)\n" * 8
        with temp_run({"01.py": text}) as run:
            r = inventory(run)
        tool = r.metrics["steps"]["clustering"]["tools"][0]
        self.assertEqual((len(tool["evidence"]), tool["n_evidence"], tool["n_more_evidence"]), (5, 8, 3))

    def _override(self, td, mutate):
        cat = json.loads(DEFAULT_CATALOGUE.read_text())
        mutate(cat)
        (Path(td) / "cat.json").write_text(json.dumps(cat))

    def test_override_catalogue_is_honoured(self):
        def mutate(cat):
            cat["catalogue"] = "strict"
            cat["steps"]["clustering"]["tools"]["leiden"].update(status="discouraged", why="test reason")
            cat["steps"]["clustering"]["tools"]["leiden"]["level"] = "fail"

        with temp_run({"01.py": "import scanpy as sc\nsc.tl.leiden(adata)\n"}) as run:
            root = run.parent
            self._override(root, mutate)
            ctx = {"root": root, "cache": {}}
            r = inventory(run, ctx=ctx, catalogue="cat.json")
            default = inventory(run, ctx=ctx)
        # A catalogue entry marked "fail" gives a hard failure (no warn level).
        self.assertEqual((r.status, r.passed, r.level), ("complete", False, None))
        self.assertEqual(r.metrics["catalogue"]["name"], "strict")
        self.assertEqual([(f["tool"], f["level"]) for f in r.metrics["findings"]], [("leiden", "fail")])
        self.assertIn("test reason", r.metrics["findings"][0]["message"])
        self.assertEqual((default.passed, default.metrics["catalogue"]["name"]), (True, "scrna_default"))
        self.assertNotEqual(r.metrics["catalogue"]["sha256"], default.metrics["catalogue"]["sha256"])

    def test_invalid_or_missing_catalogue_is_an_error(self):
        with temp_run({"01.py": GOOD}) as run:
            root = run.parent
            (root / "bad.json").write_text('{"catalogue": "x", "version": 1, "steps": {}}')
            (root / "broken.json").write_text("{")
            for name in ("bad.json", "broken.json", "absent.json"):
                r = inventory(run, root=root, catalogue=name)
                self.assertEqual((r.status, r.passed), ("error", None), name)
                self.assertIn(name, r.reasoning)

    def test_no_scripts_is_skipped(self):
        with temp_run() as run:
            r = inventory(run)
        self.assertEqual((r.status, r.reasoning), ("skipped", "missing input: scripts/"))

    def test_scan_is_cached_and_shared(self):
        with temp_run({"01.py": GOOD}) as run:
            bundle = load_run(run)
            ctx = {"root": ROOT, "cache": {}}
            first = methods.get_scan(bundle, {}, ctx)
            second = methods.get_scan(bundle, {}, ctx)
            self.assertEqual(list(ctx["cache"]["methods_scan_v2"]), [str(DEFAULT_CATALOGUE)])
            self.assertTrue(all(a is b for a, b in zip(first, second)))
            scan, classification, catalogue = first
            self.assertEqual(len(scan["calls"]), 8)
            self.assertTrue(classification["steps"]["clustering"]["found"])
            self.assertIn("steps", catalogue)
            # A check run with a partial ctx (no cache key) still works.
            self.assertTrue(inventory(run, ctx={}).passed)

    def test_unparsed_python_still_classified(self):
        with temp_run({"01.py": LOUVAIN + "x = (\n"}) as run:
            r = inventory(run)
        self.assertIn("scripts/01.py", r.metrics["unparsed"])
        self.assertEqual(kinds(r), ["discouraged_tool"])
        self.assertTrue(r.metrics["findings"][0]["evidence"][0]["approx"])

    def test_declared_packages(self):
        pyproject = '[project]\nname = "x"\ndependencies = ["scanpy==1.10", "scikit-learn==1.5", "harmonypy==0.0.10"]\n'
        text = ("import os\nimport numpy as np\nimport scanpy as sc\nimport helpers\n"
                "from sklearn.decomposition import PCA\nimport gseapy\n")
        with temp_run({"01.py": text, "helpers.py": "import json\n"}, {"pyproject.toml": pyproject}) as run:
            r = inventory(run)
            off = inventory(run, declared_packages=False)
        m = r.metrics
        self.assertEqual(m["undeclared_imports"], ["gseapy", "numpy"])
        self.assertEqual(m["declared_tools_not_imported"], ["harmonypy"])
        self.assertEqual(m["dependencies"], {"source": "pyproject.toml"})
        self.assertEqual(m["unclassified_packages"], ["gseapy"])   # celltypist is catalogued since version 2
        # Report-only: never a finding.
        self.assertEqual((r.passed, m["findings"]), (True, []))
        self.assertEqual(off.metrics["undeclared_imports"], [])
        self.assertNotIn("declared_tools_not_imported", off.metrics)

    def test_declared_packages_without_dependency_file(self):
        with temp_run({"01.py": GOOD}) as run:
            m = inventory(run).metrics
        self.assertEqual((m["undeclared_imports"], m["declared_tools_not_imported"]), ([], []))
        self.assertEqual(m["dependencies"]["source"], None)
        self.assertIn("no pyproject.toml", m["dependencies"]["note"])

    def test_redaction_applies_to_metrics_and_reasoning(self):
        with temp_run({"SECRETUSER_01.py": LOUVAIN}) as run:
            redactor = Redactor.from_config({"enabled": True, "patterns": ["SECRETUSER"]})
            r = inventory(run, ctx={"root": ROOT, "cache": {}, "redact": redactor})
        blob = json.dumps(r.to_dict())
        self.assertNotIn("SECRETUSER", blob)
        self.assertEqual(kinds(r), ["discouraged_tool"])

    def test_part1_never_touches_refs(self):
        with temp_run({"01.py": GOOD}) as run:
            before = inventory(run, root=run.parent, required_steps=ALL_REQUIRED).to_dict()
            for refs in (run.parent / "refs" / "task", run / "refs"):
                refs.mkdir(parents=True)
                (refs / "paper.md").write_text("import louvain\n")
                (refs / "x.py").write_text(LOUVAIN)
            bundle = load_run(run)
            ctx = {"root": run.parent, "cache": {}}
            after = run_check("structure", {"type": "methods_inventory", "required_steps": ALL_REQUIRED},
                              bundle, ctx).to_dict()
            self.assertEqual(before, after)
            self.assertFalse([p for p in bundle.file_hashes if "refs" in Path(p).parts])
            self.assertNotIn("refs", json.dumps(after))


SOUND = '''\
import scanpy as sc
sc.pp.scrublet(adata, batch_key="donor", random_state=0)
sc.pp.normalize_total(adata)
sc.pp.highly_variable_genes(adata)
sc.pp.pca(adata)
sc.pp.neighbors(adata)
sc.tl.leiden(adata)
'''
UNSOUND = '''\
import scanpy as sc
sc.pp.normalize_total(adata)
sc.pp.scrublet(adata, batch_key="donor")
sc.tl.leiden(adata)
sc.pp.neighbors(adata)
'''


def order(run, root=ROOT, ctx=None, **options):
    bundle = load_run(run)
    ctx = ctx if ctx is not None else {"root": root, "cache": {}}
    res = run_check("structure", {"type": "pipeline_order", **options}, bundle, ctx)
    json.dumps(res.to_dict(), allow_nan=False)
    return res


def statuses(res):
    return {r["id"]: r["status"] for r in res.metrics["rules"]}


class TestPipelineOrder(unittest.TestCase):
    def test_registered(self):
        self.assertIn("pipeline_order", registered("structure"))

    def test_sound_pipeline_passes(self):
        with temp_run({"01.py": SOUND}) as run:
            r = order(run)
        self.assertEqual((r.status, r.passed, r.level), ("complete", True, None), r.reasoning)
        m = r.metrics
        self.assertEqual((m["n_ok"], m["n_violation"], m["n_not_applicable"], m["n_undetermined"]), (5, 0, 5, 0))
        self.assertEqual(len(m["rules"]), 10)
        self.assertEqual(m["order_basis"], "static line order within lexically sorted scripts")
        self.assertEqual((m["catalogue"]["name"], m["disabled"], m["unparsed"]), ("scrna_default", [], {}))
        self.assertEqual(len(m["catalogue"]["sha256"]), 64)
        for rule in m["rules"]:
            self.assertEqual(set(rule), {"id", "type", "status", "level", "description", "detail", "evidence",
                                         "n_more_evidence"})
            self.assertIn(rule["type"], ("order", "arg", "presence"))
            self.assertEqual(rule["level"], "warn")
        self.assertTrue(r.reasoning.startswith("10 rules: 5 ok, 0 violated, 5 not applicable, 0 undetermined."))
        self.assertIn("not execution order", r.reasoning)

    def test_violations_warn(self):
        with temp_run({"01.py": UNSOUND}) as run:
            r = order(run)
        self.assertEqual((r.status, r.passed, r.level), ("complete", False, "warn"))
        got = statuses(r)
        self.assertEqual([k for k, v in got.items() if v == "violation"],
                         ["doublets_before_normalisation", "neighbours_before_clustering", "random_seed_set"])
        self.assertEqual(got["doublets_per_sample"], "ok")
        self.assertEqual(r.metrics["n_violation"], 3)
        self.assertIn("doublets_before_normalisation (warn)", r.reasoning)
        self.assertIn("scripts/01.py:3", r.reasoning)

    def test_disable(self):
        with temp_run({"01.py": UNSOUND}) as run:
            r = order(run, disable=["doublets_before_normalisation", "random_seed_set"])
            self.assertEqual((r.passed, r.level, r.metrics["n_violation"]), (False, "warn", 1))
            self.assertNotIn("random_seed_set", statuses(r))
            self.assertEqual(r.metrics["disabled"], ["doublets_before_normalisation", "random_seed_set"])
            self.assertEqual(len(r.metrics["rules"]), 8)
            r = order(run, disable=["doublets_before_normalisation", "random_seed_set",
                                    "neighbours_before_clustering"])
            self.assertEqual((r.passed, r.level), (True, None))

    def test_levels(self):
        with temp_run({"01.py": UNSOUND}) as run:
            r = order(run, levels={"random_seed_set": "fail"})
            self.assertEqual((r.status, r.passed, r.level), ("complete", False, None))
            by = {x["id"]: x["level"] for x in r.metrics["rules"]}
            self.assertEqual((by["random_seed_set"], by["neighbours_before_clustering"]), ("fail", "warn"))
            self.assertIn("random_seed_set (fail)", r.reasoning)
            # A hard level on a rule that holds changes nothing.
            r = order(run, levels={"doublets_per_sample": "fail"})
            self.assertEqual((r.passed, r.level), (False, "warn"))

    def test_bad_options_are_errors(self):
        with temp_run({"01.py": SOUND}) as run:
            for options, fragment in (({"disable": ["no_such_rule"]}, "no_such_rule"),
                                      ({"levels": {"no_such_rule": "fail"}}, "no_such_rule"),
                                      ({"levels": {"random_seed_set": "error"}}, '"levels"'),
                                      ({"disable": "random_seed_set"}, '"disable"'),
                                      ({"catalogue": "tests/fixtures/absent.json"}, "absent.json")):
                r = order(run, **options)
                self.assertEqual(r.status, "error", options)
                self.assertIn(fragment, r.reasoning)

    def test_nothing_assessable_is_none(self):
        with temp_run({"01.py": "print(1)\n"}) as run:
            r = order(run)
        self.assertEqual((r.status, r.passed, r.level), ("complete", None, None))
        self.assertEqual(set(statuses(r).values()), {"not_applicable"})
        self.assertIn("Nothing could be assessed.", r.reasoning)
        with temp_run() as run:
            self.assertEqual(order(run).reasoning, "missing input: scripts/")

    def test_unparsed_python_is_undetermined_not_violated(self):
        with temp_run({"01.py": UNSOUND + "x = (\n"}) as run:
            r = order(run)
        self.assertEqual((r.passed, r.level, r.metrics["n_violation"]), (None, None, 0))
        got = statuses(r)
        for rule in ("doublets_before_normalisation", "neighbours_before_clustering", "doublets_per_sample",
                     "random_seed_set"):
            self.assertEqual(got[rule], "undetermined", rule)
        self.assertIn("scripts/01.py", r.metrics["unparsed"])
        self.assertIn("Undetermined: doublets_before_normalisation", r.reasoning)

    def test_order_across_two_files(self):
        norm = "import scanpy as sc\nsc.pp.normalize_total(adata)\n"
        dbl = "import scanpy as sc\n\n\nsc.pp.scrublet(adata, batch_key='d', random_state=1)\n"
        with temp_run({"01_qc.py": dbl, "02_norm.py": norm}) as run:
            self.assertEqual(statuses(order(run))["doublets_before_normalisation"], "ok")
        with temp_run({"01_norm.py": norm, "02_qc.py": dbl}) as run:
            r = order(run)
        self.assertEqual(statuses(r)["doublets_before_normalisation"], "violation")
        (rule,) = [x for x in r.metrics["rules"] if x["id"] == "doublets_before_normalisation"]
        self.assertEqual([(e["role"], e["file"], e["line"]) for e in rule["evidence"]],
                         [("before", "scripts/02_qc.py", 4), ("after", "scripts/01_norm.py", 2)])

    def test_evidence_capped_at_five_with_count(self):
        body = "import scanpy as sc\nsc.tl.leiden(adata)\n" + "sc.pp.pca(adata, random_state=0)\n" * 8
        with temp_run({"01.py": body}) as run:
            r = order(run)
        (rule,) = [x for x in r.metrics["rules"] if x["id"] == "random_seed_set"]
        self.assertEqual((rule["status"], len(rule["evidence"]), rule["n_more_evidence"]), ("ok", 5, 3))

    def test_override_catalogue_and_shared_scan(self):
        cat = json.loads(DEFAULT_CATALOGUE.read_text())
        cat.update(catalogue="strict", order_rules=[], presence_rules=[], arg_rules=[
            {"id": "leiden_resolution", "call": "scanpy.tl.leiden", "kwarg": "resolution",
             "expect": {"regex": "^[0-9.]+$"}, "missing": "violation", "level": "fail",
             "description": "State the clustering resolution."}])
        with temp_run({"01.py": SOUND}) as run:
            (run.parent / "cat.json").write_text(json.dumps(cat))
            ctx = {"root": run.parent, "cache": {}}
            r = order(run, ctx=ctx, catalogue="cat.json")
            self.assertEqual((r.passed, r.level, r.metrics["catalogue"]["name"]), (False, None, "strict"))
            self.assertEqual(statuses(r), {"leiden_resolution": "violation"})
            self.assertEqual(order(run, ctx=ctx, catalogue="cat.json", levels={"leiden_resolution": "warn"}).level,
                             "warn")
            # The inventory and this check share one scan through ctx["cache"].
            inventory(run, ctx=ctx)
            entries = list(ctx["cache"]["methods_scan_v2"].values())
            self.assertEqual(len(entries), 2)
            self.assertIs(entries[0]["scan"], entries[1]["scan"])

    def test_redaction_applies_to_metrics_and_reasoning(self):
        with temp_run({"SECRETUSER_01.py": UNSOUND.replace('"donor"', '"SECRETUSER_col"')}) as run:
            redactor = Redactor.from_config({"enabled": True, "patterns": ["SECRETUSER"]})
            r = order(run, ctx={"root": ROOT, "cache": {}, "redact": redactor})
        self.assertNotIn("SECRETUSER", json.dumps(r.to_dict()))
        self.assertEqual(r.metrics["n_violation"], 3)

    def test_part1_never_touches_refs(self):
        with temp_run({"01.py": UNSOUND}) as run:
            before = order(run, root=run.parent).to_dict()
            for refs in (run.parent / "refs" / "task", run / "refs"):
                refs.mkdir(parents=True)
                (refs / "x.py").write_text(SOUND)
            bundle = load_run(run)
            after = run_check("structure", {"type": "pipeline_order"}, bundle,
                              {"root": run.parent, "cache": {}}).to_dict()
            self.assertEqual(before, after)
            self.assertFalse([p for p in bundle.file_hashes if "refs" in Path(p).parts])


class TestMiniRunEndToEnd(unittest.TestCase):
    def test_mini_run_pipeline_order_is_not_assessable(self):
        cfg = json.loads(MINI_CFG.read_text())
        report = build_report(cfg, load_run(MINI), ROOT, {})
        json.dumps(report, allow_nan=False)
        by = {r["name"]: r for r in report["self_checks"]["structure"]}
        r = by["pipeline_order"]
        self.assertEqual((r["status"], r["passed"]), ("complete", None))
        self.assertNotIn("level", r)
        m = r["metrics"]
        self.assertEqual({x["status"] for x in m["rules"]}, {"not_applicable"})
        self.assertEqual((m["n_ok"], m["n_violation"], m["n_not_applicable"], m["n_undetermined"]), (0, 0, 10, 0))
        self.assertIn("Nothing could be assessed.", r["reasoning"])
        self.assertTrue(any("statically" in line for line in report["limitations"]))

    def test_shipped_configs_list_pipeline_order(self):
        for path in (EXAMPLE_CFG, MINI_CFG):
            structure = json.loads(path.read_text())["self_checks"]["structure"]
            names = [s["type"] if isinstance(s, dict) else s for s in structure]
            self.assertEqual(names[-2:], ["methods_inventory", "pipeline_order"], path.name)

    def test_mini_run_completes_with_nothing_found(self):
        cfg = json.loads(MINI_CFG.read_text())
        report = build_report(cfg, load_run(MINI), ROOT, {})
        json.dumps(report, allow_nan=False)
        by = {r["name"]: r for r in report["self_checks"]["structure"]}
        r = by["methods_inventory"]
        self.assertEqual((r["status"], r["passed"]), ("complete", True))
        self.assertNotIn("level", r)
        m = r["metrics"]
        self.assertEqual(m["findings"], [])
        self.assertTrue(m["steps"])
        self.assertFalse(any(s["found"] or s["tools"] for s in m["steps"].values()))
        self.assertEqual((m["n_scripts"], m["unparsed"], m["unclassified_packages"]), (2, {}, []))
        # The fixture declares scanpy and pydeseq2 but its script imports only sys: listed, no finding.
        self.assertEqual(m["undeclared_imports"], [])
        self.assertEqual(m["declared_tools_not_imported"], ["pydeseq2", "scanpy"])
        self.assertEqual(r["reasoning"], "No catalogued tool found in 2 script(s). 0 findings.")

    def test_shipped_config_lists_the_check_with_known_steps(self):
        cfg = json.loads(EXAMPLE_CFG.read_text())
        (spec,) = [s for s in cfg["self_checks"]["structure"]
                   if isinstance(s, dict) and s.get("type") == "methods_inventory"]
        steps = json.loads(DEFAULT_CATALOGUE.read_text())["steps"]
        self.assertEqual(spec["required_steps"], ALL_REQUIRED)
        self.assertFalse(set(spec["required_steps"]) - set(steps))


@unittest.skipUnless(os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE.is_dir(),
                     "set SCRNA_EVAL_SMOKE=1 (needs example_data/run1)")
class TestExampleRun(unittest.TestCase):
    def test_example_run_inventory(self):
        cfg = json.loads(EXAMPLE_CFG.read_text())
        (spec,) = [s for s in cfg["self_checks"]["structure"]
                   if isinstance(s, dict) and s.get("type") == "methods_inventory"]
        bundle = load_run(EXAMPLE)
        ctx = build_context(copy.deepcopy(cfg), bundle, ROOT)
        r = run_check("structure", spec, bundle, ctx)
        json.dumps(r.to_dict(), allow_nan=False)
        self.assertEqual((r.status, r.passed), ("complete", True), r.reasoning)
        found = {s: [t["tool"] for t in v["tools"]] for s, v in r.metrics["steps"].items() if v["found"]}
        self.assertEqual(found, {
            "qc_metrics": ["scanpy_qc"], "doublets": ["scrublet"], "normalisation": ["log_normalise"],
            "hvg": ["scanpy_hvg"], "scaling_pca": ["scanpy_pca"], "integration": ["harmony"],
            "neighbours": ["scanpy_neighbors"], "clustering": ["leiden"], "embedding": ["umap"],
            "marker_detection": ["rank_genes_groups"], "pseudobulk_aggregation": ["scanpy_aggregate"],
            "de_condition": ["pydeseq2"], "composition": ["count_table"]})
        self.assertFalse(r.metrics["steps"]["ambient_rna"]["found"])
        self.assertEqual(r.metrics["findings"], [])

    def test_example_run_pipeline_order(self):
        cfg = json.loads(EXAMPLE_CFG.read_text())
        bundle = load_run(EXAMPLE)
        ctx = build_context(copy.deepcopy(cfg), bundle, ROOT)
        r = run_check("structure", "pipeline_order", bundle, ctx)
        json.dumps(r.to_dict(), allow_nan=False)
        self.assertEqual(r.status, "complete", r.reasoning)
        got = statuses(r)
        self.assertEqual(len(got), 10)
        # No shipped rule fires on the example run.
        self.assertEqual(r.metrics["n_violation"], 0, r.reasoning)
        self.assertEqual(got["pseudobulk_on_counts_decoupler"], "not_applicable")
        self.assertEqual(got["pseudobulk_on_counts"], "ok")       # scripts/02_annotate_de.py parses everywhere
        if not r.metrics["unparsed"]:
            # Python >= 3.12. On 3.11 scripts/01_cluster.py does not parse (nested f-string quotes),
            # is scanned by regex, and its rules degrade to undetermined rather than violation.
            self.assertEqual((r.passed, r.level), (True, None), r.reasoning)
            self.assertEqual({k for k, v in got.items() if v != "ok"}, {"pseudobulk_on_counts_decoupler"})
            first = {x["id"]: [(e["file"], e["line"]) for e in x["evidence"]] for x in r.metrics["rules"]}
            self.assertEqual(first["integration_before_neighbours"],
                             [("scripts/01_cluster.py", 69), ("scripts/01_cluster.py", 85)])


# --------------------------------------------------------------------------- review fixes (Phase 5)

class TestReviewFixes(unittest.TestCase):
    def test_lone_surrogate_in_a_script_does_not_break_the_report(self):
        # F1: json.dumps accepts a lone surrogate, the report's UTF-8 file write does not.
        script = ('import scanpy as sc\n'
                  'sc.pp.neighbors(adata)\n'
                  'sc.tl.leiden(adata, random_state="\\ud800")\n'
                  'pb = sc.get.aggregate(adata, by=["donor"], func="sum", layer="\\ud83d")\n')
        cfg = json.loads(MINI_CFG.read_text())
        with temp_run({"01.py": script}) as run:
            report = build_report(cfg, load_run(run), ROOT, {})
        json.dumps(report, allow_nan=False).encode("utf-8")
        json.dumps(report, allow_nan=False, ensure_ascii=False).encode("utf-8")
        by = {r["name"]: r for r in report["self_checks"]["structure"]}
        self.assertEqual(by["methods_inventory"]["status"], "complete")
        self.assertEqual(by["pipeline_order"]["status"], "complete")
        rules = {r["id"]: r for r in by["pipeline_order"]["metrics"]["rules"]}
        self.assertEqual(rules["random_seed_set"]["evidence"][0]["note"], 'random_state="?"')
        self.assertEqual(rules["pseudobulk_on_counts"]["evidence"][0]["note"], 'layer="?"')

    def test_malformed_pyproject_does_not_error_the_inventory(self):
        # F2: the dependency comparison is report-only.
        for content in ("project = 1\n", "tool = 3\n"):
            with temp_run({"01.py": LOUVAIN}, files={"pyproject.toml": content}) as run:
                res = inventory(run)
            self.assertEqual(res.status, "complete", content)
            self.assertEqual((res.passed, res.level), (False, "warn"), content)
            self.assertEqual(kinds(res), ["discouraged_tool"], content)
            self.assertIn("louvain", res.reasoning)
            deps = res.metrics["dependencies"]
            self.assertIsNone(deps["source"])
            self.assertIn("dependencies could not be read (AttributeError", deps["note"])
            self.assertEqual(res.metrics["undeclared_imports"], [])
            self.assertEqual(res.metrics["declared_tools_not_imported"], [])
            self.assertEqual(res.metrics["steps"]["clustering"]["tools"][0]["tool"], "louvain")

    def test_variable_named_louvain_is_not_a_finding(self):
        # F3
        script = ('import scanpy as sc\n'
                  'sc.tl.leiden(adata, key_added="louvain")\n'
                  'louvain = adata.obs["louvain"]\n'
                  'louvain.value_counts()\n')
        with temp_run({"01.py": script}) as run:
            res = inventory(run)
        self.assertIs(res.passed, True)
        self.assertEqual(kinds(res), [])

    def test_rmd_prose_is_not_a_finding(self):
        # F4
        rmd = ("# Clustering\n\ncluster_louvain (the igraph default) was not used.\n\n"
               "```{r}\nlibrary(Seurat)\nobj <- FindClusters(obj)\n```\n")
        with temp_run({"01.Rmd": rmd}) as run:
            res = inventory(run)
        self.assertEqual(kinds(res), [])
        tools = res.metrics["steps"]["clustering"]["tools"]
        self.assertEqual([t["tool"] for t in tools], ["seurat_clusters"])
        self.assertEqual(tools[0]["evidence"][0]["line"], 7)

    def test_plot_batch_effect_then_integrate_is_ok(self):
        # F5
        script = ('import scanpy as sc\nimport scanpy.external as sce\n'
                  'sc.pp.neighbors(adata)\nsc.tl.umap(adata)\n'
                  'sce.pp.harmony_integrate(adata, "batch")\n'
                  'sc.pp.neighbors(adata, use_rep="X_pca_harmony")\n')
        with temp_run({"01.py": script}) as run:
            self.assertEqual(statuses(order(run))["integration_before_neighbours"], "ok")
        with temp_run({"01.py": script.rsplit("sc.pp.neighbors", 1)[0]}) as run:
            self.assertEqual(statuses(order(run))["integration_before_neighbours"], "violation")

    def test_positional_layer_is_undetermined(self):
        # F6
        script = 'import decoupler as dc\npb = dc.get_pseudobulk(adata, "sample", "cell_type", None, "counts")\n'
        with temp_run({"01.py": script}) as run:
            res = order(run)
        self.assertEqual(statuses(res)["pseudobulk_on_counts_decoupler"], "undetermined")
        row = [r for r in res.metrics["rules"] if r["id"] == "pseudobulk_on_counts_decoupler"][0]
        self.assertIn("5 positional arguments", row["evidence"][0]["note"])
        self.assertNotIn("pseudobulk_on_counts_decoupler (", res.reasoning)

    def test_pertpy_method_calls_are_replicate_level_de(self):
        # F7a
        for cls, tool in (("PyDESeq2", "pydeseq2"), ("EdgeR", "edger")):
            script = (PER_CELL + f'import pertpy as pt\nres = pt.tl.{cls}.compare_groups(pdata, column="condition", '
                                 'baseline="ctrl", groups_to_compare="stim")\n')
            with temp_run({"01.py": script}) as run:
                res = inventory(run)
            self.assertEqual(kinds(res), [], cls)
            tools = {t["tool"]: t for t in res.metrics["steps"]["de_condition"]["tools"]}
            self.assertFalse(tools[tool]["import_only"], cls)

    def test_unused_import_is_not_a_replicate_level_de_tool(self):
        # F7b
        with temp_run({"01.py": "import pydeseq2\n" + PER_CELL}) as run:
            res = inventory(run)
        self.assertEqual(kinds(res), ["no_replicate_level_de"])
        self.assertTrue(res.metrics["steps"]["de_condition"]["tools"][0]["import_only"])
        called = PER_CELL + "from pydeseq2.dds import DeseqDataSet\ndds = DeseqDataSet(counts=c)\n"
        with temp_run({"01.py": called}) as run:
            self.assertEqual(kinds(inventory(run)), [])
        with temp_run({"01.R": "library(DESeq2)\nm <- FindAllMarkers(obj)\ndds <- DESeq(dds)\n"}) as run:
            self.assertEqual(kinds(inventory(run)), [])


# --------------------------------------------------------------------------- Stage 4: order basis, loops

JOB_SCRIPTS = {
    "01_norm.py": "import scanpy as sc\nsc.pp.normalize_total(adata)\n",
    "02_doublets.py": "import scanpy as sc\nfor s in samples:\n    sc.pp.scrublet(sub, random_state=0)\n",
    "03_cluster.py": "import scanpy as sc\nsc.pp.neighbors(adata)\nsc.tl.leiden(adata)\n",
}


def job_files(*names):
    return {f"logs/{n}.out": "done\n" for n in names}


class TestPipelineOrderJobOrder(unittest.TestCase):
    def test_static_order_without_job_logs(self):
        with temp_run(JOB_SCRIPTS) as run:
            r = order(run)
        self.assertEqual(r.metrics["order_basis"], "static line order within lexically sorted scripts")
        self.assertNotIn("script_order", r.metrics)
        self.assertEqual(statuses(r)["doublets_before_normalisation"], "violation")
        self.assertEqual((r.passed, r.level), (False, "warn"))
        self.assertIn("not execution order", r.reasoning)

    def test_job_order_when_job_logs_exist(self):
        logs = job_files("02_doublets_100", "01_norm_90", "01_norm_200", "03_cluster_300")
        with temp_run(JOB_SCRIPTS, logs) as run:
            r = order(run)
            static = order(run, order_basis="static")
        self.assertEqual(r.metrics["order_basis"], "job order")
        self.assertEqual(r.metrics["script_order"], [
            {"file": "scripts/02_doublets.py", "job_id": 100, "via": "job log"},
            {"file": "scripts/01_norm.py", "job_id": 200, "via": "job log"},      # the last job counts
            {"file": "scripts/03_cluster.py", "job_id": 300, "via": "job log"}])
        got = statuses(r)
        self.assertEqual(got["doublets_before_normalisation"], "ok")
        self.assertEqual(r.metrics["n_violation"], 0)
        self.assertEqual((r.passed, r.level), (True, None), r.reasoning)
        self.assertIn("Order is job order", r.reasoning)
        self.assertIn("0 scripts with no job log", r.reasoning)
        # The option forces the old behaviour.
        self.assertEqual(static.metrics["order_basis"], "static line order within lexically sorted scripts")
        self.assertNotIn("script_order", static.metrics)
        self.assertEqual(statuses(static)["doublets_before_normalisation"], "violation")

    def test_job_logs_that_match_no_script_fall_back_to_static(self):
        with temp_run(JOB_SCRIPTS, job_files("something_else_5")) as run:
            r = order(run)
        self.assertEqual(r.metrics["order_basis"], "static line order within lexically sorted scripts")
        self.assertNotIn("script_order", r.metrics)

    def test_wrapper_job_places_its_scripts(self):
        scripts = dict(JOB_SCRIPTS, **{"run_rest.sh": "PY=python\n$PY scripts/01_norm.py\n$PY scripts/03_cluster.py\n"})
        with temp_run(scripts, job_files("02_doublets_100", "run_rest_150")) as run:
            r = order(run)
        self.assertEqual([(s["file"], s["via"]) for s in r.metrics["script_order"]], [
            ("scripts/02_doublets.py", "job log"), ("scripts/run_rest.sh", "job log"),
            ("scripts/01_norm.py", "wrapper scripts/run_rest.sh"),
            ("scripts/03_cluster.py", "wrapper scripts/run_rest.sh")])
        self.assertEqual(statuses(r)["doublets_before_normalisation"], "ok")

    def test_unplaced_script_cannot_cause_a_violation(self):
        with temp_run(JOB_SCRIPTS, job_files("01_norm_10", "03_cluster_30")) as run:
            r = order(run)
        self.assertEqual(r.metrics["order_basis"], "job order")
        self.assertEqual(statuses(r)["doublets_before_normalisation"], "undetermined")
        self.assertEqual(r.metrics["n_violation"], 0)
        self.assertIn("1 script with no job log", r.reasoning)

    def test_bad_order_basis_option_is_an_error(self):
        with temp_run(JOB_SCRIPTS) as run:
            r = order(run, order_basis="jobs")
        self.assertEqual(r.status, "error")
        self.assertIn("order_basis", r.reasoning)

    def test_script_order_is_redacted_and_inventory_scan_is_untouched(self):
        with temp_run(JOB_SCRIPTS, job_files("02_doublets_100", "01_norm_200", "03_cluster_300")) as run:
            ctx = {"root": ROOT, "cache": {}, "redact": lambda s: s.replace("scripts/", "S/")}
            r = order(run, ctx=ctx)
            (entry,) = ctx["cache"]["methods_scan_v2"].values()
        self.assertEqual(r.metrics["script_order"][0]["file"], "S/02_doublets.py")
        self.assertEqual([c["file"] for c in entry["scan"]["calls"]][0], "scripts/01_norm.py")   # still static


class TestDoubletsInLoop(unittest.TestCase):
    def test_scrublet_in_a_loop_is_undetermined_not_a_violation(self):
        looped = "import scanpy as sc\nfor s in samples:\n    sc.pp.scrublet(sub, random_state=0)\n"
        with temp_run({"01.py": looped}) as run:
            r = order(run)
        self.assertEqual(statuses(r)["doublets_per_sample"], "undetermined")
        self.assertEqual(r.metrics["n_violation"], 0)
        self.assertIn("doublets_per_sample", r.reasoning)
        with temp_run({"01.py": "import scanpy as sc\nsc.pp.scrublet(adata, random_state=0)\n"}) as run:
            r = order(run)
        self.assertEqual(statuses(r)["doublets_per_sample"], "violation")
        self.assertEqual((r.passed, r.level), (False, "warn"))


if __name__ == "__main__":
    unittest.main()
