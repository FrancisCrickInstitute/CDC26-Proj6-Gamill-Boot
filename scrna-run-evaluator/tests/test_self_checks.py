"""WP2 tests: consistency checks (checks.py) and structure checks (structure.py).

Pass cases run on the unchanged mini_run fixture; fail cases run on a temporary copy that each
test edits. Donor metadata for the donor-group sub-check is written to a temporary meta dir, so
``tests/fixtures/meta/mini/`` stays absent (test_foundation asserts that).
"""
import contextlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval.registry import load_check_modules, run_check  # noqa: E402
from scrna_eval.report import build_context  # noqa: E402
from scrna_eval.run_loader import load_run  # noqa: E402

MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_CFG = ROOT / "tests" / "fixtures" / "mini_config.json"
MINI2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
MINI2_CFG = ROOT / "tests" / "fixtures" / "mini_config_v2.json"
EXAMPLE = ROOT / "example_data" / "run1"                       # old layout, legacy config
EXAMPLE_CFG = ROOT / "configs" / "legacy" / "gse243292.json"
EXAMPLE2 = ROOT / "example_data" / "GSE243292"                 # v2 layout
EXAMPLE2_CFG = ROOT / "configs" / "gse243292.json"

load_check_modules()


def mini_cfg():
    return json.loads(MINI_CFG.read_text())


def spec_for(cfg, key, name):
    for item in cfg["self_checks"][key]:
        if item == name or (isinstance(item, dict) and item.get("type") == name):
            return item
    raise KeyError(name)


def run(section, name, folder=MINI, cfg=None, spec=None, meta_dir=None):
    cfg = cfg or mini_cfg()
    key = "checks" if section == "consistency" else section
    bundle = load_run(folder)
    ctx = build_context(cfg, bundle, ROOT)
    if meta_dir is not None:
        ctx["meta_dir"] = Path(meta_dir)
    res = run_check(section, spec if spec is not None else spec_for(cfg, key, name), bundle, ctx)
    json.dumps(res.to_dict(), allow_nan=False)
    return res


@contextlib.contextmanager
def mini_copy():
    with tempfile.TemporaryDirectory() as td:
        dst = Path(td) / "run"
        shutil.copytree(MINI, dst)
        yield dst


def edit(path: Path, old: str, new: str):
    text = path.read_text()
    assert old in text, (path, old)
    path.write_text(text.replace(old, new))


class TestClaimsMatchTables(unittest.TestCase):
    def test_pass(self):
        r = run("consistency", "claims_match_tables")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual(r.metrics["n_match"], 5)
        first = r.metrics["claims"][0]
        self.assertEqual((first["claim"], first["table_value"], first["claimed"]["report"]),
                         ("n_nuclei_kept", 1500, "1,500"))

    def test_fail_report_differs(self):
        with mini_copy() as d:
            edit(d / "analysis.md", "1,500 kept", "1,499 kept")
            r = run("consistency", "claims_match_tables", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        self.assertIsNone(r.level)
        bad = [c for c in r.metrics["claims"] if c["status"] == "mismatch"]
        self.assertEqual([c["claim"] for c in bad], ["n_nuclei_kept"])

    def test_headline_is_a_claim(self):
        with mini_copy() as d:
            (d / "results_manifest.json").write_text(json.dumps({"headline": {"n_microglia": 99}}))
            r = run("consistency", "claims_match_tables", d)
            self.assertFalse(r.passed)
            row = next(c for c in r.metrics["claims"] if c["claim"] == "n_microglia")
            self.assertEqual(row["claimed"], {"headline": 99, "report": "100"})
            (d / "results_manifest.json").write_text(json.dumps({"headline": {"n_microglia": 100}}))
            self.assertTrue(run("consistency", "claims_match_tables", d).passed)

    def test_unstated_claim_warns(self):
        spec = {"type": "claims_match_tables", "claims": [
            {"claim": "n_nuclei_kept", "pattern": "(\\d[\\d,]*) kept"},
            {"claim": "n_donors", "pattern": "(\\d+) donors in total"}]}
        r = run("consistency", "claims_match_tables", spec=spec)
        self.assertEqual((r.passed, r.level, r.metrics["n_not_found"]), (False, "warn", 1))


class TestClaimedArtifactsExist(unittest.TestCase):
    def test_pass_with_remote_only(self):
        r = run("consistency", "claimed_artifacts_exist")
        self.assertEqual((r.status, r.passed), ("complete", True))
        status = {a["path"]: a["status"] for a in r.metrics["artifacts"]}
        for p in ("annotated.h5ad", "umap.png", "de/<type>__<contrast>.csv"):
            self.assertEqual(status[p], "remote_only")
        self.assertEqual(status["outputs/de_summary.csv"], "present")
        self.assertEqual(r.metrics["n_missing"], 0)

    def test_fail_missing_local_output(self):
        with mini_copy() as d:
            with open(d / "analysis.md", "a") as fh:
                fh.write("\n- Marker table written to `outputs/markers_all.csv`.\n")
            (d / "results_manifest.json").write_text(json.dumps({
                "cell_labels": {"file": "outputs/cell_type_per_nucleus.csv.gz"},
                "de_tables": {"glob": "outputs/de/*.csv", "remote": True}}))
            r = run("consistency", "claimed_artifacts_exist", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        status = {a["path"]: a["status"] for a in r.metrics["artifacts"]}
        self.assertEqual(status["outputs/markers_all.csv"], "missing")
        self.assertEqual(status["outputs/cell_type_per_nucleus.csv.gz"], "missing")
        self.assertEqual(status["outputs/de/*.csv"], "remote_only")


class TestCodeMatchesParams(unittest.TestCase):
    def test_pass(self):
        r = run("consistency", "code_matches_params")
        self.assertEqual((r.status, r.passed), ("complete", True))
        vals = {p["name"]: (p["code_values"], p["report_value"]) for p in r.metrics["params"]}
        self.assertEqual(vals["DOUBLET_SCORE_MAX"], (["0.25"], "0.25"))   # "0.25." in prose
        self.assertEqual(vals["MIN_NUCLEI"], (["10"], "10"))

    def test_fail_code_differs(self):
        with mini_copy() as d:
            edit(d / "scripts" / "01_analysis.py", "DOUBLET_SCORE_MAX = 0.25", "DOUBLET_SCORE_MAX = 0.35")
            r = run("consistency", "code_matches_params", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        self.assertEqual([p["status"] for p in r.metrics["params"]], ["mismatch", "match"])

    def test_skipped_without_script(self):
        with mini_copy() as d:
            (d / "scripts" / "01_analysis.py").unlink()
            r = run("consistency", "code_matches_params", d)
        self.assertEqual(r.status, "skipped")
        self.assertIn("scripts/01_analysis.py", r.reasoning)


class TestEnvPinned(unittest.TestCase):
    def test_pass(self):
        r = run("consistency", "env_pinned")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual(r.metrics["direct_deps_pinned"]["n_deps"], 3)
        self.assertEqual(r.metrics["frozen_record"]["mentioned_in"], ["env.def"])

    def test_fail_unpinned_no_lock_no_frozen(self):
        with mini_copy() as d:
            edit(d / "pyproject.toml", '"scanpy==1.12.5"', '"scanpy>=1.10"')
            (d / "uv.lock").unlink()
            edit(d / "env.def", "uv pip freeze > /opt/app/requirements.frozen.txt", "true")
            r = run("consistency", "env_pinned", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        self.assertFalse(r.metrics["lockfile"]["ok"])
        self.assertEqual(r.metrics["direct_deps_pinned"]["unpinned"], ["scanpy"])
        self.assertFalse(r.metrics["frozen_record"]["ok"])

    def test_frozen_file_present_counts(self):
        with mini_copy() as d:
            edit(d / "env.def", "uv pip freeze > /opt/app/requirements.frozen.txt", "true")
            (d / "requirements.frozen.txt").write_text("anndata==0.13.4\n")
            r = run("consistency", "env_pinned", d)
        self.assertTrue(r.passed)
        self.assertEqual(r.metrics["frozen_record"]["present"], ["requirements.frozen.txt"])


DE_HEADER = "cell_type,contrast,status,design,donors_test,donors_ref,genes_tested,up_padj05,down_padj05,top_up,top_down\n"
DONORS = "donor,group,age\n1,ctrl,70\n2,ctrl,65\n3,case,80\n4,case,75\n"
GROUPS = {"case_vs_ctrl": {"test": {"group": "case"}, "ref": {"group": "ctrl"}}}


class TestDeSummarySanity(unittest.TestCase):
    def test_pass_and_donor_groups_skipped_without_meta(self):
        r = run("consistency", "de_summary_sanity")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual((r.metrics["n_tested"], r.metrics["n_skipped"]), (3, 1))
        self.assertEqual(r.metrics["donor_groups"]["status"], "skipped")
        self.assertIn("donors.csv", r.metrics["donor_groups"]["reason"])

    def test_fail_overlap_counts_and_reason(self):
        with mini_copy() as d:
            (d / "outputs" / "de_summary.csv").write_text(DE_HEADER + "\n".join([
                'Astrocyte,case_vs_ctrl,tested,~group,"2,3,4","1,2",5000,3,2,,',
                'Microglia,case_vs_ctrl,tested,~group,"3,4","1,2",10,8,5,,',
                'Neuron,late_vs_ctrl,skipped,,,,,,,,']) + "\n")
            r = run("consistency", "de_summary_sanity", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        p = r.metrics["problems"]
        self.assertEqual(p["donor_overlap"], ["Astrocyte/case_vs_ctrl: 2"])
        self.assertEqual(p["up_down_exceed_tested"], ["Microglia/case_vs_ctrl: 8+5 > 10"])
        self.assertEqual(p["skipped_without_reason"], ["Neuron/late_vs_ctrl"])

    def test_donor_groups_pass_and_fail(self):
        spec = {"type": "de_summary_sanity", "contrast_groups": GROUPS}
        with tempfile.TemporaryDirectory() as meta:
            (Path(meta) / "donors.csv").write_text(DONORS)
            ok = run("consistency", "de_summary_sanity", spec=spec, meta_dir=meta)
            (Path(meta) / "donors.csv").write_text(DONORS.replace("3,case", "3,ctrl"))
            bad = run("consistency", "de_summary_sanity", spec=spec, meta_dir=meta)
        self.assertEqual((ok.passed, ok.metrics["donor_groups"]["status"]), (True, "complete"))
        self.assertEqual(ok.metrics["donor_groups"]["n_rows_checked"], 3)
        self.assertFalse(bad.passed)
        self.assertEqual(bad.metrics["donor_groups"]["rows"][0]["test"]["outside_group"], ["3"])

    def test_skipped_without_table(self):
        with mini_copy() as d:
            (d / "outputs" / "de_summary.csv").unlink()
            r = run("consistency", "de_summary_sanity", d)
        self.assertEqual((r.status, r.reasoning), ("skipped", "missing input: outputs/de_summary.csv"))


class TestDeStructure(unittest.TestCase):
    def test_pass(self):
        r = run("structure", "de_structure")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual((r.metrics["n_tested"], r.metrics["n_replicate_level"]), (3, 3))

    def test_fail_per_cell_or_single_donor(self):
        with mini_copy() as d:
            (d / "outputs" / "de_summary.csv").write_text(
                "cell_type,contrast,status,method,donors_test,donors_ref,genes_tested,up_padj05,down_padj05\n"
                'Astrocyte,case_vs_ctrl,tested,wilcoxon,"3,4","1,2",5000,300,200\n'
                'Microglia,case_vs_ctrl,tested,pydeseq2,"3","1,2",3000,1,0\n'
                'Neuron,case_vs_ctrl,tested,pydeseq2,"3,4","1,2",8000,0,4\n')
            r = run("structure", "de_structure", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        flagged = {f["cell_type"]: f["issues"] for f in r.metrics["flagged"]}
        self.assertEqual(set(flagged), {"Astrocyte", "Microglia"})
        self.assertIn("per-cell method: wilcoxon", flagged["Astrocyte"])

    def test_unknown_unit_warns_and_manifest_resolves(self):
        with mini_copy() as d:
            (d / "outputs" / "de_summary.csv").write_text(
                "cell_type,contrast,genes_tested,up_padj05,down_padj05\nNeuron,case_vs_ctrl,8000,0,4\n")
            r = run("structure", "de_structure", d)
            self.assertEqual((r.passed, r.level), (False, "warn"))
            (d / "results_manifest.json").write_text(json.dumps(
                {"de_summary": {"file": "outputs/de_summary.csv", "method": "pseudobulk PyDESeq2", "unit": "donor"}}))
            self.assertTrue(run("structure", "de_structure", d).passed)


class TestMarkerPlausibility(unittest.TestCase):
    def test_pass(self):
        r = run("structure", "marker_plausibility")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual(r.metrics["n_types"], 3)                 # header line not parsed as a type
        astro = next(t for t in r.metrics["per_type"] if t["type"] == "Astrocyte")
        self.assertEqual((astro["hits"], astro["precision_at_k"], astro["recall"]),
                         (["GFAP", "AQP4", "SLC1A2"], 0.6, 1.0))

    def test_fail_no_canonical_marker(self):
        with mini_copy() as d:
            edit(d / "outputs" / "top_markers.txt", "Microglia: CSF1R,P2RY12,C1QA,CD74,PTPRC",
                 "Microglia: MBP,PLP1,MOBP,CD74,PTPRC")
            r = run("structure", "marker_plausibility", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        self.assertEqual(r.metrics["flagged_no_canonical_marker"], ["Microglia"])

    def test_csv_aliases_case_and_missing_types(self):
        spec = {"type": "marker_plausibility", "file": "outputs/top_markers.csv", "k": 2,
                "canonical_markers": {"Astrocyte": ["GFAP", "AQP4"], "Excitatory": ["SLC17A7"],
                                      "Endothelial": ["CLDN5"]},
                "aliases": {"Excitatory": ["Excitatory neuron"]}}
        with mini_copy() as d:
            (d / "outputs" / "top_markers.csv").write_text(
                "cell_type,gene,rank\nastrocytes,aqp4,2\nastrocytes,Gfap,1\nastrocytes,SLC1A2,3\n"
                "Excitatory neurons,Slc17a7,1\nWeird,FOO,1\n")
            r = run("structure", "marker_plausibility", d, spec=spec)
        self.assertTrue(r.passed)
        per = {t["canonical_type"]: t for t in r.metrics["per_type"]}
        self.assertEqual((per["Astrocyte"]["hits"], per["Astrocyte"]["k"]), (["Gfap", "aqp4"], 2))
        self.assertEqual(r.metrics["canonical_types_not_reported"], ["Endothelial"])
        self.assertEqual(r.metrics["run_types_without_canonical"], ["Weird"])

    def test_skipped_without_file(self):
        with mini_copy() as d:
            (d / "outputs" / "top_markers.txt").unlink()
            r = run("structure", "marker_plausibility", d)
        self.assertEqual(r.status, "skipped")


# --------------------------------------------------------------------------- v2 layout


def mini2_cfg():
    return json.loads(MINI2_CFG.read_text())


def run2(name, folder=MINI2, spec=None, cfg=None):
    cfg = cfg or mini2_cfg()
    bundle = load_run(folder, layout=cfg.get("layout"))
    ctx = build_context(cfg, bundle, ROOT)
    res = run_check("consistency", spec if spec is not None else spec_for(cfg, "checks", name), bundle, ctx)
    json.dumps(res.to_dict(), allow_nan=False)
    return res


@contextlib.contextmanager
def mini2_copy():
    with tempfile.TemporaryDirectory() as td:
        dst = Path(td) / "run"
        shutil.copytree(MINI2, dst)
        yield dst


FLOW = "tables/06_nuclei_flow_per_sample.csv"
CELL_TYPES = "tables/06_nuclei_per_sample_by_cell_type.csv"


class TestV2Claims(unittest.TestCase):
    def test_pass_in_three_documents(self):
        r = run2("claims_match_tables")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual(r.metrics["n_match"], r.metrics["n_claims"])
        got = {(c["claim"], c["document"]): c for c in r.metrics["claims"]}
        self.assertEqual(got[("n_nuclei_final", "decision_log")]["claimed"], {"decision_log": "2,200"})
        self.assertEqual(got[("n_nuclei_final", "actions_log")]["table_value"], 2200)
        self.assertEqual(got[("n_exc", "report")]["claimed"], {"report": "1,280"})

    def test_fail_names_the_document(self):
        with mini2_copy() as d:
            edit(d / "decision_log.md", "| Final nuclei | 2,200 |", "| Final nuclei | 2,201 |")
            r = run2("claims_match_tables", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        self.assertEqual(r.metrics["n_mismatch"], 1)
        self.assertIn("n_nuclei_final (decision_log)", r.reasoning)

    def test_absent_document_warns(self):
        with mini2_copy() as d:
            (d / "decision_log.md").unlink()
            r = run2("claims_match_tables", d)
        self.assertEqual((r.status, r.passed, r.level), ("complete", False, "warn"))
        self.assertEqual(r.metrics["n_document_missing"], 3)
        self.assertEqual(r.metrics["n_mismatch"], 0)

    def test_exclude_option_of_extractors(self):
        cfg = mini2_cfg()
        ctx = build_context(cfg, load_run(MINI2, layout="v2"), ROOT)
        self.assertEqual(ctx["answer"]["n_all_types"], 2200)


class TestV2Artifacts(unittest.TestCase):
    def test_pass_sources_dirs_and_uncited(self):
        r = run2("claimed_artifacts_exist")
        self.assertEqual((r.status, r.passed), ("complete", True))
        got = {(a["source"], a["path"]): a["status"] for a in r.metrics["artifacts"]}
        for key in (("report_sources", "figures/01_load/qc_violins.png"), ("report_sources", FLOW),
                    ("report", "env/python_requirements.lock.txt"), ("report", "scripts/"), ("report", "logs/"),
                    ("actions_log", "scripts/01_load.py"), ("actions_log", "logs/01_load_<jobid>.out"),
                    ("actions_log", CELL_TYPES)):
            self.assertEqual(got.get(key), "present", key)
        self.assertEqual(r.metrics["n_missing"], 0)
        self.assertIn("tables/sample_sheet.csv", r.metrics["uncited"]["tables"])
        self.assertNotIn(FLOW, r.metrics["uncited"]["tables"])
        self.assertEqual(r.metrics["uncited"]["figures"], [])

    def test_fail_missing_paths_without_backticks(self):
        with mini2_copy() as d:
            with open(d / "decision_log.md", "a") as fh:
                fh.write("\n| Markers | tables/09_not_written.csv, figures/09_none/x.png | |\n"
                         "| Env | env/.venv and objects/final.h5ad | |\n")
            (d / "env" / ".venv").mkdir()
            r = run2("claimed_artifacts_exist", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        got = {a["path"]: a["status"] for a in r.metrics["artifacts"] if a["source"] == "decision_log"}
        self.assertEqual(got["tables/09_not_written.csv"], "missing")
        self.assertEqual(got["figures/09_none/x.png"], "missing")
        self.assertEqual(got["objects/final.h5ad"], "missing")
        self.assertEqual(got["env/.venv"], "present")          # a directory, on the loader's ignore list

    def test_ignore_option(self):
        with mini2_copy() as d:
            with open(d / "decision_log.md", "a") as fh:
                fh.write("\nInput: `data/MINI2/counts.h5ad`.\n")
            self.assertFalse(run2("claimed_artifacts_exist", d).passed)
            r = run2("claimed_artifacts_exist", d, spec={"type": "claimed_artifacts_exist", "ignore": ["data/*"]})
        self.assertTrue(r.passed)


class TestV2CodeParams(unittest.TestCase):
    def test_pass_per_document(self):
        r = run2("code_matches_params")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual([(p["document"], p["status"]) for p in r.metrics["params"]],
                         [("decision_log", "match"), ("report", "match")])

    def test_fail_decision_log_differs(self):
        with mini2_copy() as d:
            edit(d / "decision_log.md", "`N_MADS = 3`", "`N_MADS = 5`")
            r = run2("code_matches_params", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        self.assertEqual([p["status"] for p in r.metrics["params"]], ["mismatch", "match"])

    def test_as_list_and_missing_document(self):
        with mini2_copy() as d:
            with open(d / "scripts" / "01_load.py", "a") as fh:
                fh.write("\nRES = (0.2, 0.5, 1.0)\n")
            with open(d / "decision_log.md", "a") as fh:
                fh.write("\n| Leiden | res 0.2/0.5/1.0; chosen 1.0 | |\n")
            spec = {"type": "code_matches_params", "params": [
                {"name": "RES", "file": "scripts/01_load.py", "regex": "RES = \\(([^)]*)\\)",
                 "document": "decision_log", "expect_from_report": "res ([\\d./]+);", "as_list": True}]}
            self.assertTrue(run2("code_matches_params", d, spec=spec).passed)
            edit(d / "decision_log.md", "res 0.2/0.5/1.0;", "res 0.2/0.5/2.0;")
            self.assertIs(run2("code_matches_params", d, spec=spec).passed, False)
            (d / "decision_log.md").unlink()
            r = run2("code_matches_params", d, spec=spec)
        self.assertEqual((r.passed, r.level, r.metrics["params"][0]["status"]), (False, "warn", "document_missing"))


class TestV2EnvPinned(unittest.TestCase):
    def test_pass_freeze_lock_r_table_versions(self):
        r = run2("env_pinned")
        self.assertEqual((r.status, r.passed), ("complete", True))
        m = r.metrics
        self.assertEqual(m["lockfile"]["files"], ["env/python_requirements.lock.txt"])
        self.assertEqual((m["direct_deps_pinned"]["source"], m["direct_deps_pinned"]["n_deps"]),
                         ("env/python_requirements.lock.txt", 3))
        self.assertEqual((m["r_packages"]["ok"], m["r_packages"]["n_packages"]), (True, 2))
        v = m["versions_match_lock"]
        self.assertEqual((v["ok"], v["n_match"], v["not_stated"], v["not_in_lock"]), (True, 2, [], []))
        self.assertEqual(m["container_image"]["n_pinned"], 0)

    def test_fail_quoted_version_differs(self):
        with mini2_copy() as d:
            edit(d / "report.html", "scanpy 1.12.5", "scanpy 1.11.0")
            r = run2("env_pinned", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        (bad,) = r.metrics["versions_match_lock"]["mismatch"]
        self.assertEqual((bad["package"], bad["stated"], bad["lock"], bad["document"]),
                         ("scanpy", "1.11.0", "1.12.5", "report"))

    def test_other_version_next_to_locked_one_passes(self):
        with mini2_copy() as d:
            with open(d / "actions_reasons_log.txt", "a") as fh:
                fh.write("\n  [FAILURE] scanpy 1.13.0 crashed; pinned scanpy 1.12.5.\n")
            r = run2("env_pinned", d, spec={"type": "env_pinned"})        # every lock package
        self.assertTrue(r.passed)
        row = [x for x in r.metrics["versions_match_lock"]["matched"]
               if (x["package"], x["document"]) == ("scanpy", "actions_log")][0]
        self.assertEqual(row["other_versions"], ["1.13.0"])

    def test_fail_unpinned_line_and_r_row_without_version(self):
        with mini2_copy() as d:
            edit(d / "env" / "python_requirements.lock.txt", "numpy==2.4.1", "numpy>=2")
            edit(d / "env" / "R_packages.lock.tsv", "SingleCellExperiment\t1.34.0", "SingleCellExperiment\t")
            r = run2("env_pinned", d)
        self.assertEqual((r.status, r.passed), ("complete", False))
        m = r.metrics
        self.assertFalse(m["lockfile"]["ok"])
        self.assertEqual(m["direct_deps_pinned"]["unpinned"], ["numpy"])
        self.assertEqual(m["r_packages"]["no_version"], ["env/R_packages.lock.tsv: SingleCellExperiment"])

    def test_container_image_counted(self):
        with mini2_copy() as d:
            with open(d / "decision_log.md", "a") as fh:
                fh.write("\n| Environment | ghcr.io/example/bioc_docker:3.23-v1.14.0 and docker://quay.io/x/y:latest |\n")
            img = run2("env_pinned", d).metrics["container_image"]
        self.assertEqual((img["n_pinned"], img["n_unpinned"]), (1, 1))
        self.assertEqual(img["images"][0]["found_in"], ["decision_log.md"])

    def test_direct_deps_falls_back_to_lock(self):
        from scrna_eval.self_checks.checks import _direct_deps
        src, deps, note = _direct_deps(load_run(MINI2, layout="v2"))
        self.assertEqual((src, note), ("env/python_requirements.lock.txt", ""))
        self.assertIn("scanpy==1.12.5", deps)


class TestTablesAgree(unittest.TestCase):
    def status(self, r):
        return {x["name"]: x["status"] for x in r.metrics["relations"]}

    def test_pass(self):
        r = run2("tables_agree")
        self.assertEqual((r.status, r.passed), ("complete", True))
        self.assertEqual(set(self.status(r).values()), {"holds"})
        self.assertEqual({x["type"] for x in r.metrics["relations"]},
                         {"sum_equal", "row_sum_equals_column", "rows_sum_to", "non_increasing",
                          "rowcount_equals_difference"})
        total = r.metrics["relations"][0]["values"]
        self.assertEqual(set(total.values()), {2200})

    def test_fail_sum_equal(self):
        with mini2_copy() as d:
            edit(d / "tables" / "06_cluster_to_label_map_final.csv", "3,370,Ast", "3,371,Ast")
            r = run2("tables_agree", d)
        self.assertIs(r.passed, False)
        st = self.status(r)
        self.assertEqual(st["final_totals_agree"], "violated")
        self.assertEqual(st["cell_type_rows_equal_final"], "holds")

    def test_fail_row_sum_and_unmatched_key(self):
        with mini2_copy() as d:
            edit(d / CELL_TYPES, "S02,400,200,110", "S02,400,200,111")
            edit(d / "tables" / "sample_sheet.csv", "S03,case,700", "S04,case,700")
            r = run2("tables_agree", d)
        self.assertIs(r.passed, False)
        rel = {x["name"]: x for x in r.metrics["relations"]}
        self.assertEqual(rel["cell_type_rows_equal_final"]["violations"],
                         [{"key": "S02", "row_sum": 711, "other": 710}])
        self.assertEqual(sorted(v["key"] for v in rel["sample_sheet_equals_loaded"]["violations"]), ["S03", "S04"])

    def test_fail_rows_sum_to(self):
        with mini2_copy() as d:
            edit(d / "tables" / "06_proportion_per_sample_by_cell_type.csv", "S01,0.5814", "S01,0.6814")
            r = run2("tables_agree", d)
        rel = {x["name"]: x for x in r.metrics["relations"]}
        self.assertEqual((r.passed, rel["proportions_sum_to_1"]["status"]), (False, "violated"))
        self.assertEqual(rel["proportions_sum_to_1"]["violations"][0]["key"], "S01")

    def test_fail_non_increasing(self):
        with mini2_copy() as d:
            edit(d / FLOW, "S01,1000,100,880,870,860", "S01,1000,100,880,890,860")
            r = run2("tables_agree", d)
        rel = {x["name"]: x for x in r.metrics["relations"]}
        self.assertEqual(rel["nuclei_flow_non_increasing"]["status"], "violated")
        self.assertEqual(rel["nuclei_flow_non_increasing"]["violations"][0]["values"], [880, 890])

    def test_fail_rowcount_difference(self):
        with mini2_copy() as d:
            with open(d / "tables" / "06_removed_at_annotation.csv", "a") as fh:
                fh.write("BC999-1,S03,9\n")
            r = run2("tables_agree", d)
        rel = {x["name"]: x for x in r.metrics["relations"]}
        self.assertEqual(rel["removed_at_annotation_rows"]["violations"], [{"rowcount": 26, "difference": 25}])

    def test_missing_table_warns_bad_spec_errors_all_missing_skips(self):
        with mini2_copy() as d:
            (d / "tables" / "sample_sheet.csv").unlink()
            r = run2("tables_agree", d)
            self.assertEqual((r.status, r.passed, r.level), ("complete", False, "warn"))
            self.assertEqual(self.status(r)["sample_sheet_equals_loaded"], "missing_input")
        spec = {"type": "tables_agree", "relations": [
            {"type": "non_increasing", "file": FLOW, "columns": ["loaded", "no_such_column"]},
            {"type": "sideways", "file": FLOW},
            {"type": "rows_sum_to", "file": FLOW, "value": 1}]}          # non-numeric condition column
        r = run2("tables_agree", spec=spec)
        self.assertEqual([x["status"] for x in r.metrics["relations"]], ["error"] * 3)
        self.assertEqual((r.passed, r.level), (False, "warn"))
        r = run2("tables_agree", spec={"type": "tables_agree", "relations": [
            {"type": "rows_sum_to", "file": "tables/absent.csv", "value": 1}]})
        self.assertEqual(r.status, "skipped")
        self.assertEqual(run2("tables_agree", spec={"type": "tables_agree"}).status, "skipped")


class TestConfigs(unittest.TestCase):
    def test_new_config_is_v2_and_legacy_keeps_the_old_layout(self):
        new = json.loads(EXAMPLE2_CFG.read_text())
        old = json.loads(EXAMPLE_CFG.read_text())
        self.assertEqual(new["layout"], "v2")
        self.assertNotIn("report_md", new)
        types = [c if isinstance(c, str) else c["type"] for c in new["self_checks"]["checks"]]
        self.assertEqual(types, ["claims_match_tables", "claimed_artifacts_exist", "code_matches_params",
                                 "env_pinned", "tables_agree"])
        self.assertEqual(old["report_md"], "analysis.md")
        self.assertIn("de_summary_sanity", [c if isinstance(c, str) else c["type"]
                                            for c in old["self_checks"]["checks"]])


@unittest.skipUnless(os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE2.is_dir(),
                     "set SCRNA_EVAL_SMOKE=1 (needs example_data/GSE243292)")
class TestExampleRunV2(unittest.TestCase):
    """Consistency checks on the v2 example run: all complete, none skipped for a missing file."""

    @classmethod
    def setUpClass(cls):
        cfg = json.loads(EXAMPLE2_CFG.read_text())
        bundle = load_run(EXAMPLE2, layout=cfg.get("layout"))
        ctx = build_context(cfg, bundle, ROOT)
        cls.results = {}
        for item in cfg["self_checks"]["checks"]:
            r = run_check("consistency", item, bundle, ctx)
            cls.results[r.name] = r

    def test_all_complete(self):
        self.assertEqual({r.status for r in self.results.values()}, {"complete"})
        for name in ("claims_match_tables", "code_matches_params", "env_pinned", "tables_agree"):
            self.assertIs(self.results[name].passed, True, name)

    def test_numbers(self):
        claims = {(c["claim"], c["document"]): c["table_value"]
                  for c in self.results["claims_match_tables"].metrics["claims"]}
        self.assertEqual(claims[("n_nuclei_loaded", "report")], 122606)
        self.assertEqual(claims[("n_nuclei_final", "decision_log")], 107892)
        self.assertEqual(claims[("n_doublets", "actions_log")], 12635)
        self.assertEqual(self.results["tables_agree"].metrics["n_holds"], 9)

    def test_only_the_launcher_is_missing(self):
        r = self.results["claimed_artifacts_exist"]
        missing = {a["path"] for a in r.metrics["artifacts"] if a["status"] == "missing"}
        self.assertEqual(missing, {"env/R-4.6.0"})


# Same gate as tests/test_integration.py: example-run tests need SCRNA_EVAL_SMOKE=1.
@unittest.skipUnless(os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE.is_dir(),
                     "set SCRNA_EVAL_SMOKE=1 (needs example_data/run1)")
class TestExampleRun(unittest.TestCase):
    """The Phase 2/3 'done when' numbers on the real example run (no transcript is read)."""

    @classmethod
    def setUpClass(cls):
        cfg = json.loads(EXAMPLE_CFG.read_text())
        cls.results = {}
        for key, section in (("checks", "consistency"), ("structure", "structure")):
            bundle = load_run(EXAMPLE)
            ctx = build_context(cfg, bundle, ROOT)
            for item in cfg["self_checks"][key]:
                r = run_check(section, item, bundle, ctx)
                cls.results[r.name] = r

    def test_all_pass(self):
        for name, r in self.results.items():
            self.assertEqual((name, r.status, r.passed), (name, "complete", True))

    def test_numbers(self):
        claims = {c["claim"]: c for c in self.results["claims_match_tables"].metrics["claims"]}
        self.assertEqual(claims["n_nuclei_kept"]["table_value"], 115624)
        self.assertEqual(claims["n_de_tested"]["table_value"], 37)
        de = self.results["de_summary_sanity"].metrics
        self.assertEqual((de["n_tested"], de["n_skipped"]), (37, 3))
        self.assertEqual(de["donor_groups"]["status"], "skipped")

    def test_remote_only(self):
        status = {a["path"]: a["status"] for a in self.results["claimed_artifacts_exist"].metrics["artifacts"]}
        for p in ("annotated.h5ad", "X_umap_harmony_cell_types.png", "de/<type>__<contrast>.csv"):
            self.assertEqual(status[p], "remote_only")
        self.assertEqual(status["outputs/de_summary.csv"], "present")


if __name__ == "__main__":
    unittest.main()
