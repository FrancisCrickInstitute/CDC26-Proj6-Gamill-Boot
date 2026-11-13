"""Stage 3: ``marker_plausibility`` with a label map, ``table_thresholds``, and the catalogue
version 2 changes to ``methods_inventory``. Uses ``tests/fixtures/mini_run_v2`` and temp folders."""
import contextlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval.methods_scan import DEFAULT_CATALOGUE  # noqa: E402
from scrna_eval.registry import load_check_modules, registered, run_check  # noqa: E402
from scrna_eval.run_loader import load_run  # noqa: E402

MINI_V2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
MINI_V1 = ROOT / "tests" / "fixtures" / "mini_run"

load_check_modules()

LABEL_MAP = {"file": "tables/s3_label_map.csv", "from": "cell_subtype", "to": "cell_type"}
MARKERS = {
    "type": "marker_plausibility", "file": "tables/s3_markers_by_subtype.csv",
    "group_col": "group", "gene_col": "names", "label_map": LABEL_MAP,
    "canonical_markers": {"Excitatory": ["SLC17A7", "RALYL", "CBLN2"], "Inhibitory": ["GAD1", "GAD2"],
                          "Astrocyte": ["GFAP", "AQP4"], "Microglia": ["CSF1R"]},
    "aliases": {"Excitatory": ["Exc"], "Inhibitory": ["Inh"], "Astrocyte": ["Ast"]},
}
QC = "tables/s3_cluster_qc.csv"


def check(spec, run=MINI_V2):
    res = run_check("structure", spec, load_run(run), {"root": ROOT, "cache": {}})
    json.dumps(res.to_dict(), allow_nan=False)
    return res


def thresholds(*rows, run=MINI_V2):
    return check({"type": "table_thresholds", "thresholds": list(rows)}, run)


@contextlib.contextmanager
def temp_run(files):
    with tempfile.TemporaryDirectory() as td:
        run = Path(td) / "run"
        for name, text in files.items():
            path = run / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        yield run


class TestMarkerPlausibilityLabelMap(unittest.TestCase):
    def test_subtypes_map_to_cell_types(self):
        r = check(MARKERS)
        self.assertEqual((r.status, r.passed, r.level), ("complete", True, None))
        m = r.metrics
        self.assertEqual((m["n_types"], m["n_matched"]), (4, 4))
        self.assertEqual([(e["type"], e["mapped_type"], e["canonical_type"], e["hits"]) for e in m["per_type"]],
                         [("Exc L2-3", "Exc", "Excitatory", ["CBLN2", "RALYL"]),
                          ("Exc L5-6", "Exc", "Excitatory", ["SLC17A7"]),
                          ("Inh PVALB", "Inh", "Inhibitory", ["GAD1"]),
                          ("Ast", "Ast", "Astrocyte", ["GFAP", "AQP4"])])
        self.assertEqual(m["label_map"], {"file": LABEL_MAP["file"], "from": "cell_subtype", "to": "cell_type",
                                          "n_labels": 4, "groups_not_in_map": []})
        self.assertEqual(m["canonical_types_not_reported"], ["Microglia"])
        self.assertEqual(m["run_types_without_canonical"], [])

    def test_top_n_flags_a_subtype(self):
        r = check({**MARKERS, "top_n": 2})
        self.assertEqual((r.status, r.passed, r.level), ("complete", False, None))
        self.assertEqual(r.metrics["flagged_no_canonical_marker"], ["Exc L5-6"])
        self.assertEqual({e["k"] for e in r.metrics["per_type"]}, {2})
        self.assertIn("Exc L5-6", r.reasoning)

    def test_k_is_still_read_and_top_n_wins(self):
        self.assertEqual(check({**MARKERS, "k": 2}).metrics["flagged_no_canonical_marker"], ["Exc L5-6"])
        self.assertTrue(check({**MARKERS, "k": 2, "top_n": 3}).passed)

    def test_level_warn(self):
        r = check({**MARKERS, "top_n": 2, "level": "warn"})
        self.assertEqual((r.passed, r.level), (False, "warn"))
        self.assertEqual(check({**MARKERS, "level": "warn"}).level, None)
        self.assertEqual(check({**MARKERS, "level": "loud"}).status, "error")

    def test_without_label_map_subtypes_do_not_match(self):
        spec = {k: v for k, v in MARKERS.items() if k != "label_map"}
        r = check(spec)
        self.assertEqual(r.metrics["run_types_without_canonical"], ["Exc L2-3", "Exc L5-6", "Inh PVALB"])
        self.assertEqual([e["type"] for e in r.metrics["per_type"]], ["Ast"])
        self.assertNotIn("label_map", r.metrics)
        self.assertNotIn("mapped_type", r.metrics["per_type"][0])

    def test_group_missing_from_map_matches_by_own_name(self):
        with temp_run({"report.html": "<p>x</p>",
                       "tables/m.csv": "group,names\nAst,GFAP\nInh X,GAD1\n",
                       "tables/map.csv": "cell_subtype,cell_type\nInh X,Inh\n"}) as run:
            r = check({**MARKERS, "file": "tables/m.csv",
                       "label_map": {**LABEL_MAP, "file": "tables/map.csv"}}, run)
        self.assertEqual(r.passed, True)
        self.assertEqual(r.metrics["label_map"]["groups_not_in_map"], ["Ast"])
        self.assertEqual([e["canonical_type"] for e in r.metrics["per_type"]], ["Astrocyte", "Inhibitory"])

    def test_label_map_errors(self):
        r = check({**MARKERS, "label_map": {**LABEL_MAP, "file": "tables/absent.csv"}})
        self.assertEqual((r.status, r.reasoning), ("skipped", "missing input: tables/absent.csv"))
        r = check({**MARKERS, "label_map": {**LABEL_MAP, "to": "nope"}})
        self.assertEqual(r.status, "error")
        self.assertIn("nope", r.reasoning)
        self.assertEqual(check({**MARKERS, "label_map": "tables/s3_label_map.csv"}).status, "error")

    def test_v1_text_markers_unchanged(self):
        with temp_run({"analysis.md": "# x\n", "outputs/top_markers.txt": "Astrocytes: GFAP, AQP4\nMicroglia: FOO\n"}) as run:
            r = check({"type": "marker_plausibility", "canonical_markers": MARKERS["canonical_markers"]}, run)
        self.assertEqual((r.status, r.passed, r.level), ("complete", False, None))
        self.assertEqual(r.metrics["flagged_no_canonical_marker"], ["Microglia"])
        self.assertEqual(set(r.metrics["per_type"][0]),
                         {"type", "canonical_type", "k", "hits", "precision_at_k", "recall"})
        self.assertNotIn("label_map", r.metrics)


class TestTableThresholds(unittest.TestCase):
    def test_registered(self):
        self.assertIn("table_thresholds", registered("structure"))

    def test_all_ok(self):
        r = thresholds({"file": QC, "column": "max_sample_frac", "op": "<=", "value": 0.7},
                       {"file": "tables/s3_label_map.csv", "column": "n_donors_ge10", "op": ">=", "value": 2},
                       {"file": "tables/s3_label_map.csv", "column": "cell_type", "op": "not_in",
                        "value": ["Unknown", ""]})
        self.assertEqual((r.status, r.passed, r.level), ("complete", True, None))
        m = r.metrics
        self.assertEqual((m["n_ok"], m["n_violation"], m["n_not_assessed"]), (3, 0, 0))
        t = m["thresholds"][0]
        self.assertEqual((t["id"], t["status"], t["level"], t["n_rows"], t["n_failing"], t["failing_rows"]),
                         ("max_sample_frac <= 0.7", "ok", "warn", 4, 0, []))
        self.assertEqual((t["observed_min"], t["observed_max"], t["n_not_numeric"]), (0.35, 0.62, 0))
        self.assertEqual(m["thresholds"][2]["observed_values"], ["Ast", "Exc", "Inh"])
        self.assertEqual(r.reasoning, "3 thresholds: 3 ok, 0 violated, 0 not assessed.")

    def test_violation_is_a_warning_by_default(self):
        r = thresholds({"id": "dominance", "file": QC, "column": "max_sample_frac", "op": "<=", "value": 0.5,
                        "description": "no cluster dominated by one sample"})
        self.assertEqual((r.status, r.passed, r.level), ("complete", False, "warn"))
        (t,) = r.metrics["thresholds"]
        self.assertEqual((t["status"], t["n_failing"], t["description"]),
                         ("violation", 1, "no cluster dominated by one sample"))
        self.assertEqual(t["failing_rows"], [{"row": 3, "cluster": "2", "max_sample_frac": "0.62"}])
        self.assertIn("dominance in tables/s3_cluster_qc.csv (warn; 1 of 4 rows; observed 0.35 to 0.62)",
                      r.reasoning)

    def test_level_fail_is_a_hard_failure(self):
        r = thresholds({"file": QC, "column": "max_sample_frac", "op": "<", "value": 0.5, "level": "fail"},
                       {"file": QC, "column": "max_sample_frac", "op": ">", "value": 0.1})
        self.assertEqual((r.passed, r.level), (False, None))
        self.assertEqual([t["status"] for t in r.metrics["thresholds"]], ["violation", "ok"])

    def test_empty_cell_fails_a_numeric_threshold(self):
        r = thresholds({"file": QC, "column": "purity", "op": ">=", "value": 0.95, "key": "note"})
        (t,) = r.metrics["thresholds"]
        self.assertEqual((t["status"], t["n_failing"], t["n_not_numeric"]), ("violation", 1, 1))
        self.assertEqual(t["failing_rows"], [{"row": 4, "note": "ok", "purity": ""}])
        self.assertEqual((t["observed_min"], t["observed_max"]), (0.96, 0.99))

    def test_set_ops(self):
        r = thresholds({"file": "tables/s3_label_map.csv", "column": "cell_type", "op": "not_in",
                        "value": ["exc "], "key": "cell_subtype"})
        (t,) = r.metrics["thresholds"]
        self.assertEqual((r.passed, t["n_failing"]), (False, 2))
        self.assertEqual(t["failing_rows"][0], {"row": 1, "cell_subtype": "Exc L2-3", "cell_type": "Exc"})
        self.assertTrue(thresholds({"file": QC, "column": "note", "op": "in", "value": ["ok"]}).passed)
        r = thresholds({"file": QC, "column": "purity", "op": "not_in", "value": [""]})
        self.assertEqual((r.passed, r.metrics["thresholds"][0]["n_failing"]), (False, 1))
        self.assertIn("(empty)", r.reasoning)

    def test_equality_ops(self):
        self.assertTrue(thresholds({"file": "tables/s3_label_map.csv", "column": "n_donors_ge10",
                                    "op": "!=", "value": 0}).passed)
        self.assertFalse(thresholds({"file": "tables/s3_label_map.csv", "column": "n_donors_ge10",
                                     "op": "==", "value": 3}).passed)

    def test_missing_file_or_column_is_not_assessed(self):
        r = thresholds({"file": QC, "column": "max_sample_frac", "op": "<=", "value": 0.7},
                       {"file": "tables/absent.csv", "column": "x", "op": ">=", "value": 1},
                       {"file": QC, "column": "nope", "op": ">=", "value": 1})
        self.assertEqual((r.status, r.passed, r.level), ("complete", None, "warn"))
        self.assertEqual([t["status"] for t in r.metrics["thresholds"]], ["ok", "not_assessed", "not_assessed"])
        self.assertEqual(r.metrics["thresholds"][1]["reason"], "missing input: tables/absent.csv")
        self.assertIn("no column nope", r.metrics["thresholds"][2]["reason"])
        r = thresholds({"file": QC, "column": "max_sample_frac", "op": "<=", "value": 0.5},
                       {"file": "tables/absent.csv", "column": "x", "op": ">=", "value": 1})
        self.assertEqual((r.passed, r.level), (False, "warn"))

    def test_nothing_assessed_is_skipped(self):
        r = thresholds({"file": "tables/absent.csv", "column": "x", "op": ">=", "value": 1})
        self.assertEqual((r.status, r.passed), ("skipped", None))
        self.assertIn("missing input: tables/absent.csv", r.reasoning)
        self.assertEqual(check({"type": "table_thresholds"}).status, "skipped")
        with temp_run({"report.html": "<p>x</p>", "tables/empty.csv": "a,b\n"}) as run:
            r = thresholds({"file": "tables/empty.csv", "column": "a", "op": ">=", "value": 1}, run=run)
        self.assertEqual(r.status, "skipped")
        self.assertIn("has no rows", r.reasoning)

    def test_restricted_table_is_not_read(self):
        with temp_run({"report.html": "<p>x</p>", "tables/heldout_author_labels_x.csv": "a\n1\n"}) as run:
            r = thresholds({"file": "tables/heldout_author_labels_x.csv", "column": "a", "op": ">=", "value": 1},
                           run=run)
        self.assertEqual(r.status, "skipped")
        self.assertIn("restricted", r.reasoning)

    def test_bad_config_is_an_error(self):
        for bad in ({"file": QC, "column": "purity", "op": "~", "value": 1},
                    {"file": QC, "column": "purity", "op": ">=", "value": "0.9"},
                    {"file": QC, "column": "purity", "op": ">="},
                    {"file": QC, "column": "purity", "op": "in", "value": "ok"},
                    {"file": QC, "op": ">=", "value": 1},
                    {"file": QC, "column": "purity", "op": ">=", "value": 1, "level": "info"},
                    "purity"):
            r = thresholds(bad)
            self.assertEqual(r.status, "error", bad)
            self.assertIn("thresholds[0]", r.reasoning)

    def test_no_nan_in_metrics(self):
        with temp_run({"report.html": "<p>x</p>", "tables/t.csv": "k,v\na,nan\nb,inf\nc,0.5\n"}) as run:
            r = thresholds({"file": "tables/t.csv", "column": "v", "op": "<=", "value": 1}, run=run)
        (t,) = r.metrics["thresholds"]
        self.assertEqual((t["n_failing"], t["n_not_numeric"], t["observed_min"], t["observed_max"]),
                         (2, 2, 0.5, 0.5))


PY_V2 = '''\
import scanpy as sc
import celltypist
import scib_metrics
import h5py

sc.pp.calculate_qc_metrics(adata)
sc.tl.leiden(adata)
sc.tl.rank_genes_groups(adata, "leiden", method="wilcoxon")
pred = celltypist.annotate(adata, model="m.pkl")
'''
R_V2 = "library(scDblFinder)\nlibrary(rhdf5)\nsce <- scDblFinder(sce, samples = 'sample')\n"
OUT_OF_SCOPE = {"pseudobulk_aggregation": "out of scope", "de_condition": "out of scope"}


class TestMethodsInventoryCatalogueV2(unittest.TestCase):
    def inventory(self, scripts, **options):
        files = {"report.html": "<p>x</p>", **{f"scripts/{k}": v for k, v in scripts.items()}}
        with temp_run(files) as run:
            return check({"type": "methods_inventory", **options}, run)

    def test_catalogue_version_and_new_steps(self):
        cat = json.loads(DEFAULT_CATALOGUE.read_text())
        self.assertEqual(cat["version"], 2)
        steps = list(cat["steps"])
        self.assertLess(steps.index("integration"), steps.index("integration_evaluation"))
        self.assertLess(steps.index("marker_detection"), steps.index("reference_annotation"))
        self.assertIn("rhdf5", cat["ignore_packages"])

    def test_new_steps_are_classified(self):
        r = self.inventory({"01.py": PY_V2, "02.R": R_V2}, expect_absent_ok=OUT_OF_SCOPE)
        m = r.metrics
        self.assertEqual(m["catalogue"]["version"], 2)
        self.assertEqual([t["tool"] for t in m["steps"]["reference_annotation"]["tools"]], ["celltypist"])
        self.assertEqual([t["tool"] for t in m["steps"]["integration_evaluation"]["tools"]], ["scib_metrics"])
        self.assertEqual(m["unclassified_packages"], [])
        self.assertIn("reference_annotation=celltypist", r.reasoning)

    def test_out_of_scope_de_gives_no_per_cell_de_finding(self):
        scripts = {"01.py": PY_V2, "02.R": R_V2}
        r = self.inventory(scripts, required_steps=["qc_metrics", "doublets", "clustering", "marker_detection"],
                           expect_absent_ok=OUT_OF_SCOPE)
        self.assertEqual((r.status, r.passed, r.level, r.metrics["findings"]), ("complete", True, None, []))
        self.assertEqual(r.metrics["steps"]["de_condition"]["absent_ok"], "out of scope")
        # Without the declaration the finding is still raised, also when only pseudobulk is excused.
        for options in ({}, {"expect_absent_ok": {"pseudobulk_aggregation": "out of scope"}}):
            r = self.inventory(scripts, **options)
            self.assertEqual([f["kind"] for f in r.metrics["findings"]], ["no_replicate_level_de"])
            self.assertEqual((r.passed, r.level), (False, "warn"))


class TestMiniRunV2Structure(unittest.TestCase):
    def test_fixture_tables_load_under_v2(self):
        bundle = load_run(MINI_V2)
        self.assertEqual(bundle.layout["name"], "v2")
        for name in ("s3_label_map.csv", "s3_markers_by_subtype.csv", "s3_cluster_qc.csv"):
            self.assertIn(f"tables/{name}", bundle.tables)


if __name__ == "__main__":
    unittest.main()
