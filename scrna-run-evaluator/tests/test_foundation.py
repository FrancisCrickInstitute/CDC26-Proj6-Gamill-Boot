"""Foundation tests: run loader, extractors, registry, report, CLI."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval import registry  # noqa: E402
from scrna_eval.extractors import build_answer, extract_one, run_extractors, ExtractError  # noqa: E402
from scrna_eval.registry import CheckResult, MissingInput, register, run_check  # noqa: E402
from scrna_eval.report import build_report, check_config  # noqa: E402
from scrna_eval.run_loader import load_run, looks_like_run  # noqa: E402

MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_CFG = ROOT / "tests" / "fixtures" / "mini_config.json"
SESSION = "00000000-0000-4000-8000-000000000001"


def mini_cfg():
    return json.loads(MINI_CFG.read_text())


class TestRunLoader(unittest.TestCase):
    def test_run_layout(self):
        b = load_run(MINI)
        self.assertIn("1,500 kept", b.report_md)
        self.assertEqual(sorted(b.tables), ["outputs/composition_per_donor.csv",
                                            "outputs/de_summary.csv", "outputs/top_markers.txt"])
        self.assertEqual(sorted(b.scripts), ["scripts/01_analysis.py", "scripts/01_analysis.sh"])
        self.assertIn("DOUBLET_SCORE_MAX = 0.25", b.scripts["scripts/01_analysis.py"])
        for name in ("pyproject.toml", "uv.lock", "env.def"):
            self.assertTrue(b.env[name]["present"], name)
            self.assertEqual(len(b.env[name]["sha256"]), 64)
        self.assertFalse(b.env["requirements.frozen.txt"]["present"])
        self.assertEqual(b.transcript_path.name, f"claude-session-{SESSION}.jsonl")
        self.assertEqual(b.run_id, SESSION)
        self.assertIsNone(b.manifest)

    def test_tables_lazy_and_hashed_on_read(self):
        b = load_run(MINI)
        self.assertNotIn("outputs/de_summary.csv", b.file_hashes)
        t = b.table("outputs/de_summary.csv")
        self.assertEqual(len(t.rows), 4)
        self.assertIn("genes_tested", t.columns)
        self.assertIn("outputs/de_summary.csv", b.file_hashes)
        self.assertIn("analysis.md", b.file_hashes)
        self.assertIn(f"logs/claude-session-{SESSION}.jsonl", b.file_hashes)
        markers = b.table("outputs/top_markers.txt")
        self.assertTrue(markers.lines[1].startswith("Astrocyte:"))
        with self.assertRaises(TypeError):
            markers.rows

    def test_missing_and_escaping_paths(self):
        b = load_run(MINI)
        with self.assertRaises(MissingInput):
            b.table("outputs/nope.csv")
        with self.assertRaises(MissingInput):
            b.read_text("results_manifest.json")
        with self.assertRaises(ValueError):
            b.path("../mini_config.json")
        self.assertFalse(b.exists("../mini_config.json"))

    def test_ignore_list_and_guard_state(self):
        with tempfile.TemporaryDirectory() as td:
            run = Path(td) / "run"
            shutil.copytree(MINI, run)
            (run / "outputs" / ".DS_Store").write_bytes(b"\0")
            (run / ".DS_Store").write_bytes(b"\0")
            (run / "__MACOSX" / "outputs").mkdir(parents=True)
            (run / "__MACOSX" / "outputs" / "._x.csv").write_text("a\n1\n")
            (run / ".claude").mkdir()
            (run / ".claude" / "notes.txt").write_text("x")
            (run / ".nemo").mkdir()
            (run / ".nemo" / "guard-state.json").write_text(json.dumps(
                {"analysis_dirs": ["/remote/project/mini"], "session_id": "s"}))
            (run / "scripts" / ".DS_Store").write_bytes(b"\0")
            b = load_run(run)
            every = list(b.tables) + list(b.scripts) + list(b.file_hashes) + b.glob("*") + b.glob("**/*")
            for p in every:
                self.assertNotIn(".DS_Store", p)
                self.assertNotIn("__MACOSX", p)
                self.assertFalse(p.startswith((".claude", ".nemo")), p)
            self.assertEqual(b.guard_state, {"analysis_dirs": ["/remote/project/mini"]})
            with self.assertRaises(ValueError):
                b.read_text(".nemo/guard-state.json")

    def test_looks_like_run(self):
        self.assertTrue(looks_like_run(MINI))
        with tempfile.TemporaryDirectory() as td:
            self.assertFalse(looks_like_run(td))
            (Path(td) / "answer.json").write_text("{}")
            self.assertFalse(looks_like_run(td))
            (Path(td) / "analysis.md").write_text("# write-up\n")
            self.assertTrue(looks_like_run(td))
            b = load_run(td)
            self.assertEqual((b.tables, b.scripts, b.transcript_path), ({}, {}, None))
            self.assertTrue(b.run_id.startswith(Path(td).name + "-"))

    def test_manifest_loaded(self):
        with tempfile.TemporaryDirectory() as td:
            run = Path(td) / "run"
            shutil.copytree(MINI, run)
            (run / "results_manifest.json").write_text(json.dumps({"headline": {"n_nuclei_kept": 1500}}))
            self.assertEqual(load_run(run).manifest["headline"], {"n_nuclei_kept": 1500})
            (run / "results_manifest.json").write_text("{not json")
            b = load_run(run)
            self.assertIsNone(b.manifest)
            self.assertIn("not valid JSON", b.manifest_error)


class TestExtractors(unittest.TestCase):
    def setUp(self):
        self.b = load_run(MINI)
        self.comp = "outputs/composition_per_donor.csv"
        self.de = "outputs/de_summary.csv"

    def x(self, **spec):
        return extract_one(self.b, spec)

    def test_sum_glob_and_column(self):
        self.assertEqual(self.x(file=self.comp, agg="sum", columns="n_*"), 1500)
        self.assertEqual(self.x(file=self.comp, agg="sum", columns=["n_Astro*", "n_Micro*"]), 460)
        self.assertEqual(self.x(file=self.comp, agg="sum", column="n_Neuron"), 1040)
        self.assertIsInstance(self.x(file=self.comp, agg="sum", column="n_Neuron"), int)

    def test_mean_count_rowcount(self):
        self.assertAlmostEqual(self.x(file=self.comp, agg="mean", column="pct_Microglia"), 7.375)
        self.assertEqual(self.x(file=self.de, agg="count", column="top_up"), 2)
        self.assertEqual(self.x(file=self.comp, agg="rowcount"), 4)

    def test_filters(self):
        self.assertEqual(self.x(file=self.de, agg="rowcount", filter={"status": "tested"}), 3)
        self.assertEqual(self.x(file=self.de, agg="rowcount",
                                filter={"status": {"startswith": "skipped"}}), 1)
        self.assertEqual(self.x(file=self.de, agg="rowcount", filter={"cell_type": ["Neuron", "Microglia"]}), 3)
        self.assertEqual(self.x(file=self.de, agg="rowcount", filter={"status": {"ne": "tested"}}), 1)
        self.assertEqual(self.x(file=self.de, agg="rowcount",
                                filter={"cell_type": "Neuron", "status": {"regex": "^test"}}), 1)
        self.assertEqual(self.x(file=self.comp, agg="sum", column="n_Neuron", filter={"group": "case"}), 370)

    def test_value(self):
        self.assertEqual(self.x(file=self.comp, agg="value", column="n_Neuron", filter={"sampleID": "4"}), 30)
        self.assertEqual(self.x(file=self.comp, agg="value", column="group", filter={"sampleID": "4"}), "case")
        with self.assertRaises(ExtractError):
            self.x(file=self.comp, agg="value", column="n_Neuron")

    def test_errors_are_collected(self):
        values, errors = run_extractors(self.b, {
            "ok": {"file": self.comp, "agg": "rowcount"},
            "missing": {"file": "outputs/missing.csv", "agg": "rowcount"},
            "badcol": {"file": self.comp, "agg": "sum", "column": "n_Nope"},
            "badagg": {"file": self.comp, "agg": "median", "column": "n_Neuron"},
            "txt": {"file": "outputs/top_markers.txt", "agg": "rowcount"},
            "nonnum": {"file": self.comp, "agg": "sum", "column": "group"},
        })
        self.assertEqual(values, {"ok": 4})
        self.assertTrue(errors["missing"].startswith("missing input: outputs/missing.csv"))
        self.assertEqual(set(errors), {"missing", "badcol", "badagg", "txt", "nonnum"})

    def test_build_answer_merges_headline(self):
        with tempfile.TemporaryDirectory() as td:
            run = Path(td) / "run"
            shutil.copytree(MINI, run)
            (run / "results_manifest.json").write_text(json.dumps(
                {"headline": {"n_nuclei_kept": 9999, "n_clusters": 12}}))
            b = load_run(run)
            answer, sources, errors = build_answer(b, {"n_nuclei_kept": {
                "file": self.comp, "agg": "sum", "columns": "n_*"}})
            self.assertEqual(answer, {"n_nuclei_kept": 1500, "n_clusters": 12})
            self.assertEqual(sources, {"n_nuclei_kept": "extract", "n_clusters": "manifest.headline"})
            self.assertEqual(errors, {})
            self.assertEqual(b.manifest["headline"]["n_nuclei_kept"], 9999)

    def test_answer_json_ignored(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "analysis.md").write_text("# write-up\n")
            (Path(td) / "answer.json").write_text(json.dumps({"n_degs": 1150}))
            answer, sources, _ = build_answer(load_run(td), None)
        self.assertEqual((answer, sources), ({}, {}))


@register("consistency", "_wp1_test_ok")
def _ok(bundle, cfg, ctx):
    return CheckResult.complete("", True, {"opt": cfg.get("opt")})


@register("consistency", "_wp1_test_missing")
def _missing(bundle, cfg, ctx):
    bundle.table("outputs/absent.csv")


@register("consistency", "_wp1_test_crash")
def _crash(bundle, cfg, ctx):
    raise KeyError("boom")


@register("consistency", "_wp1_test_bad_return")
def _bad(bundle, cfg, ctx):
    return {"status": "complete"}


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.b = load_run(MINI)

    def test_run_check_outcomes(self):
        r = run_check("consistency", {"type": "_wp1_test_ok", "opt": 3}, self.b, {})
        self.assertEqual(r.to_dict(), {"name": "_wp1_test_ok", "status": "complete", "passed": True,
                                       "metrics": {"opt": 3}, "reasoning": ""})
        r = run_check("consistency", "_wp1_test_missing", self.b, {})
        self.assertEqual((r.status, r.passed, r.reasoning), ("skipped", None, "missing input: outputs/absent.csv"))
        r = run_check("consistency", "_wp1_test_crash", self.b, {})
        self.assertEqual(r.status, "error")
        self.assertIn("KeyError", r.reasoning)
        self.assertEqual(run_check("consistency", "_wp1_test_bad_return", self.b, {}).status, "error")
        r = run_check("consistency", "no_such_check", self.b, {})
        self.assertEqual((r.name, r.status, r.reasoning), ("no_such_check", "error", "not implemented"))
        # Section matters: a consistency check is unknown under "structure".
        self.assertEqual(run_check("structure", "_wp1_test_ok", self.b, {}).status, "error")
        self.assertEqual(run_check("consistency", {"no_type": 1}, self.b, {}).status, "error")

    def test_result_shape(self):
        self.assertEqual(CheckResult.complete("x", False, level="warn").to_dict()["level"], "warn")
        self.assertNotIn("level", CheckResult.skipped("x", "why").to_dict())
        with self.assertRaises(ValueError):
            CheckResult("x", "pass")
        with self.assertRaises(ValueError):
            CheckResult("x", "complete", level="info")

    def test_duplicate_registration_raises(self):
        with self.assertRaises(ValueError):
            register("consistency", "_wp1_test_ok")(lambda b, c, x: None)

    def test_check_modules_import(self):
        registry.load_check_modules()


class TestConfigAndReport(unittest.TestCase):
    def test_check_config(self):
        check_config(json.loads((ROOT / "configs" / "gse243292.json").read_text()))
        check_config(mini_cfg())
        for bad in ({"schema_version": 3}, {"id": "legacy", "grader": {}}, ["not", "a", "dict"]):
            with self.assertRaises(ValueError):
                check_config(bad)

    def test_report_sections_and_reference_skipped(self):
        report = build_report(mini_cfg(), load_run(MINI), ROOT)
        self.assertEqual(list(report["self_checks"]), ["consistency", "structure", "process", "llm_judge"])
        self.assertEqual(report["reference"],
                         {"status": "skipped", "reason": "no reference directory refs/mini/"})
        self.assertEqual(report["run_id"], SESSION)
        inp = report["inputs"]
        self.assertEqual(inp["extracted"]["n_nuclei_kept"], 1500)
        self.assertEqual(inp["extracted"]["n_de_tested"], 3)
        self.assertEqual(inp["extracted"]["n_de_skipped"], 1)
        self.assertIn("results_manifest.json", inp["missing"])
        self.assertIn("tests/fixtures/meta/mini/", inp["missing"])
        self.assertIn("outputs/composition_per_donor.csv", inp["file_hashes"])
        self.assertEqual(report["self_checks"]["llm_judge"]["status"], "skipped")
        names = [r["name"] for r in report["self_checks"]["consistency"]]
        self.assertEqual(names, ["claims_match_tables", "claimed_artifacts_exist", "code_matches_params",
                                 "env_pinned", "de_summary_sanity"])
        for section in ("consistency", "structure", "process"):
            for r in report["self_checks"][section]:
                self.assertIn(r["status"], ("complete", "skipped", "error"))
                self.assertEqual(set(r) - {"level"}, {"name", "status", "passed", "metrics", "reasoning"})
        json.dumps(report, allow_nan=False)

    def test_part1_unchanged_by_refs(self):
        cfg = mini_cfg()
        with tempfile.TemporaryDirectory() as td:
            absent = build_report(cfg, load_run(MINI), ROOT, refs_root=Path(td) / "refs")
            (Path(td) / "refs" / "mini").mkdir(parents=True)
            no_paper = build_report(cfg, load_run(MINI), ROOT, refs_root=Path(td) / "refs")
            (Path(td) / "refs" / "mini" / "paper.md").write_text("# paper\n")
            present = build_report(cfg, load_run(MINI), ROOT, refs_root=Path(td) / "refs")
            disabled = build_report(cfg, load_run(MINI), ROOT, {"no_reference": True}, refs_root=Path(td) / "refs")
        self.assertIn("no reference directory", absent["reference"]["reason"])
        self.assertIn("no paper.md", no_paper["reference"]["reason"])
        self.assertEqual(present["reference"], {"status": "skipped", "reason": "Part 2 not implemented"})
        self.assertEqual(disabled["reference"]["reason"], "disabled by --no-reference")
        for other in (no_paper, present, disabled):
            self.assertEqual(other["self_checks"], absent["self_checks"])
        cfg.pop("reference")
        self.assertEqual(build_report(cfg, load_run(MINI), ROOT)["reference"]["reason"],
                         "no reference block in config")

    def test_options_no_trace_and_judge(self):
        from unittest import mock
        from scrna_eval import judge_common
        # Never call the real `claude` CLI from tests (WP4 registers self_judge).
        no_cli = mock.Mock(side_effect=OSError("claude CLI disabled in tests"))
        with mock.patch.object(judge_common, "RUNNER", no_cli):
            report = build_report(mini_cfg(), load_run(MINI), ROOT, {"no_trace": True, "judge": True})
        for r in report["self_checks"]["process"]:
            self.assertEqual((r["status"], r["reasoning"]), ("skipped", "disabled by --no-trace"))
        j = report["self_checks"]["llm_judge"]
        if registry.get_check("llm_judge", "self_judge") is None:
            self.assertEqual((j["name"], j["status"], j["reasoning"]), ("self_judge", "error", "not implemented"))

    def test_no_deterministic_key_and_layout_inputs(self):
        cfg = mini_cfg()
        cfg["grader"] = {"type": "numeric_tolerance", "config": {"ground_truth": {"n_nuclei_kept": 1500}}}
        report = build_report(cfg, load_run(MINI), ROOT)
        self.assertNotIn("deterministic", report)
        inp = report["inputs"]
        # the old layout reports its name and empty values for what only the new layout has
        self.assertEqual((inp["layout"], inp["documents"], inp["job_logs"], inp["figures"], inp["objects"],
                          inp["large_tables"]), ("v1", {}, [], 0, [], {}))


class TestCli(unittest.TestCase):
    def run_cli(self, config, submission, out, *extra):
        args = [sys.executable, str(ROOT / "evaluate.py"), "--config", str(config),
                "--submission", str(submission), "--output", str(out), *extra]
        return subprocess.run(args, capture_output=True, text=True, cwd=ROOT)

    def test_v2_cli_on_mini_run(self):
        with tempfile.TemporaryDirectory() as td:
            p = self.run_cli(MINI_CFG, MINI, td)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn("Part 2 reference: skipped: no reference directory refs/mini/", p.stdout)
            self.assertIn("skipped for lack of a file:", p.stdout)
            name = "mini_celltypes_de__00000000-0000-4000-8000-000000000001_report.json"
            report = json.loads((Path(td) / name).read_text())
            self.assertEqual(report["schema_version"], 2)

    def test_cli_rejects_non_run_folder(self):
        with tempfile.TemporaryDirectory() as td:
            sub = Path(td) / "sub"
            sub.mkdir()
            (sub / "answer.json").write_text("{}")
            p = self.run_cli(MINI_CFG, sub, Path(td) / "out")
            self.assertEqual(p.returncode, 2)
            self.assertIn("does not look like a run folder", p.stderr)

    def test_bad_schema_version_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = Path(td) / "c.json"
            cfg.write_text(json.dumps({"schema_version": 7, "id": "x"}))
            p = self.run_cli(cfg, MINI, td)
            self.assertEqual(p.returncode, 2)
            self.assertIn("unsupported schema_version", p.stderr)

    def test_config_without_schema_version_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = Path(td) / "c.json"
            cfg.write_text(json.dumps({"id": "x", "grader": {}}))
            p = self.run_cli(cfg, MINI, td)
            self.assertEqual(p.returncode, 2)
            self.assertIn("scBench-style answer.json configs are not supported", p.stderr)

    def test_unreadable_config_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = Path(td) / "c.json"
            cfg.write_text("{nope")
            p = self.run_cli(cfg, MINI, td)
            self.assertEqual(p.returncode, 2)
            self.assertIn("invalid config", p.stderr)


# ---------------------------------------------------------------- new run layout (v2)
MINI2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
MINI2_CFG = ROOT / "tests" / "fixtures" / "mini_config_v2.json"
EXAMPLE2 = ROOT / "example_data" / "GSE243292"


class TestHtmlText(unittest.TestCase):
    def test_text_keeps_rows_and_markers_and_drops_payload(self):
        from scrna_eval.html_text import html_to_text, html_sources
        raw = (MINI2 / "report.html").read_bytes()
        text = html_to_text(raw)
        self.assertNotIn("data:", text)
        self.assertNotIn("base64", text)
        self.assertNotIn("font-family", text)          # <style> dropped
        self.assertNotIn("MINI2 report", text)         # <title> dropped
        self.assertIn("# MINI2: snRNA-seq", text)
        self.assertIn("## 1. Summary", text)
        self.assertIn("S01 | 1000 | 860", text)        # one table row per line, in cell order
        self.assertIn("MAD ≥ 3", text)                 # entities decoded
        self.assertIn('`adata.obs["pct_counts_mt"]`', text)
        self.assertIn("A & B agree", text)
        self.assertEqual(html_to_text(raw.decode("utf-8")), text)   # str and bytes agree
        self.assertEqual(html_sources(raw), ["figures/01_load/qc_violins.png",
                                             "tables/06_nuclei_flow_per_sample.csv"])

    def test_markers_are_only_bracketed_table_and_figure_paths(self):
        from scrna_eval.html_text import sources_in_text
        text = ("[prior knowledge / external] layers[\"counts\"] [tables/a.csv] `tables/b.csv` "
                "[figures/x/y.png] [tables/a.csv] [objects/z.h5ad]")
        self.assertEqual(sources_in_text(text), ["tables/a.csv", "figures/x/y.png"])

    def test_unquoted_attributes_omitted_end_tags_and_prose_data(self):
        from scrna_eval.html_text import html_to_text
        html = ("<div class=posthoc><p>the data: 3 runs<table><tr><td>a<td>b<tr><td>c<td>d</table>"
                "<img src=data:image/png;base64,AAAA alt=plot><script>var x = '<p>no</p>';</script>"
                "<img src='data:image/svg+xml;utf8,<svg></svg>'>end</div>")
        text = html_to_text(html)
        self.assertIn("the data: 3 runs", text)
        self.assertIn("a | b", text)
        self.assertIn("c | d", text)
        self.assertIn("[image: plot]", text)
        self.assertNotIn("AAAA", text)
        self.assertNotIn("var x", text)
        self.assertTrue(text.rstrip().endswith("end"))


class TestLayoutV2(unittest.TestCase):
    def test_resolve_layout(self):
        from scrna_eval.run_loader import LAYOUTS, resolve_layout
        self.assertEqual(resolve_layout(None, MINI)["name"], "v1")        # auto-detect
        self.assertEqual(resolve_layout(None, MINI2)["name"], "v2")
        self.assertEqual(resolve_layout({"schema_version": 2}, MINI2)["name"], "v2")
        self.assertEqual(resolve_layout({"schema_version": 2, "layout": "v1"}, MINI2)["name"], "v1")
        lay = resolve_layout({"base": "v2", "max_table_bytes": 10}, MINI)
        self.assertEqual((lay["name"], lay["max_table_bytes"], lay["report"]), ("v2", 10, "report.html"))
        self.assertEqual(LAYOUTS["v2"]["max_table_bytes"], 2_000_000)     # the shared dict is not edited
        self.assertEqual(resolve_layout("v2", MINI, "notes.md")["report_format"], "md")
        with self.assertRaises(ValueError):
            resolve_layout("v9", MINI)
        with self.assertRaises(ValueError):
            resolve_layout({"base": "v2", "tabels": []}, MINI)

    def test_bundle_fields(self):
        b = load_run(MINI2)
        self.assertEqual(b.layout["name"], "v2")
        self.assertEqual(b.report_md_name, "report.html")
        self.assertIs(b.report_text, b.report_md)
        self.assertIn("2,200 nuclei retained", b.report_text)
        self.assertNotIn("data:", b.report_text)
        self.assertEqual(b.report_sources, ["figures/01_load/qc_violins.png",
                                            "tables/06_nuclei_flow_per_sample.csv"])
        self.assertEqual(sorted(b.documents), ["actions_log", "decision_log"])
        self.assertIn("[FAILURE]", b.documents["actions_log"])
        self.assertEqual(b.document("report"), b.report_text)
        self.assertEqual(b.document_name("decision_log"), "decision_log.md")
        # later stages add files to the fixture, so these are membership tests
        for name in ("tables/06_nuclei_flow_per_sample.csv", "tables/06_nuclei_per_sample_by_cell_type.csv"):
            self.assertIn(name, b.tables)
        self.assertEqual(b.large_tables, {})
        self.assertIn("scripts/01_load.py", b.scripts)
        for entry in ({"path": "logs/01_load_1001.out", "script": "01_load", "job_id": "1001"},
                      {"path": "logs/01_load_1002.out", "script": "01_load", "job_id": "1002"}):
            self.assertIn(entry, b.job_logs)
        self.assertIn("figures/01_load/qc_violins.png", [f["path"] for f in b.figures])
        self.assertEqual(b.objects, [])
        for name in ("env/python_requirements.lock.txt", "env/R_packages.lock.tsv"):
            self.assertTrue(b.env[name]["present"], name)
        self.assertFalse(b.env["pyproject.toml"]["present"])
        self.assertIsNone(b.transcript_path)
        self.assertNotIn("figures/01_load/qc_violins.png", b.file_hashes)   # listed, not hashed
        self.assertIn("report.html", b.file_hashes)
        self.assertIn("decision_log.md", b.file_hashes)

    def test_v1_bundle_has_empty_new_fields(self):
        b = load_run(MINI)
        self.assertEqual(b.layout["name"], "v1")
        self.assertEqual((b.documents, b.figures, b.objects, b.job_logs, b.large_tables, b.report_sources),
                         ({}, [], [], [], {}, []))
        self.assertEqual(b.report_text, b.report_md)

    def test_run_id_and_label(self):
        b = load_run(MINI2)
        self.assertRegex(b.run_id, r"^mini_run_v2-[0-9a-f]{8}$")
        first = b.run_id
        b.table("tables/06_nuclei_flow_per_sample.csv").rows       # a lazy read does not change it
        self.assertEqual(b.run_id, first)
        self.assertEqual(load_run(MINI2, run_label="agentA").run_id, "agentA-" + first.split("-")[1])
        self.assertRegex(load_run(MINI, run_label="old").run_id, r"^old-[0-9a-f]{8}$")
        self.assertEqual(load_run(MINI).run_id, SESSION)

    def test_looks_like_run_accepts_new_layout(self):
        self.assertTrue(looks_like_run(MINI2))
        for make in (lambda d: (d / "report.html").write_text("<p>x</p>"),
                     lambda d: (d / "tables").mkdir(),
                     lambda d: (d / "decision_log.md").write_text("# x")):
            with tempfile.TemporaryDirectory() as tmp:
                self.assertFalse(looks_like_run(tmp))
                make(Path(tmp))
                self.assertTrue(looks_like_run(tmp))

    def test_missing_inputs_follow_the_layout(self):
        cfg = json.loads(MINI2_CFG.read_text())
        report = build_report(cfg, load_run(MINI2, layout=cfg["layout"]), ROOT, {})
        self.assertEqual(report["inputs"]["missing"], ["logs/*.jsonl"])
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "tables").mkdir()
            miss = build_report(cfg, load_run(tmp, layout="v2"), ROOT, {})["inputs"]["missing"]
        self.assertEqual(miss, ["report.html", "decision_log.md", "actions_reasons_log.txt", "tables/",
                                "scripts/", "logs/*.jsonl", "env/python_requirements.lock.txt",
                                "env/R_packages.lock.tsv"])
        self.assertNotIn("analysis.md", miss)

    def _heavy_run(self, tmp):
        run = Path(tmp) / "run"
        shutil.copytree(MINI2, run)
        (run / "tables" / "04_per_nucleus.csv").write_text("barcode,score\n" + "AAAC,0.1\n" * 400)
        (run / "tables" / "heldout_author_labels_DO_NOT_USE.csv").write_text("barcode,final_celltype\nAAAC,Ex\n")
        (run / "tables" / "07_POSTHOC_concordance.csv").write_text("this,Ex\nExc,5\n")
        for rel in ("objects/01_loaded.h5ad", "env/.venv/lib/site.py", "env/Rlib/pkg/DESCRIPTION",
                    "env/celltypist/models/m.pkl", "figures/02_qc/a.png"):
            (run / rel).parent.mkdir(parents=True, exist_ok=True)
            (run / rel).write_bytes(b"x" * 100)
        return run

    def test_large_and_restricted_tables(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = self._heavy_run(tmp)
            b = load_run(run, layout={"base": "v2", "max_table_bytes": 1000})
            self.assertEqual(sorted(b.large_tables), ["tables/04_per_nucleus.csv",
                                                      "tables/07_POSTHOC_concordance.csv",
                                                      "tables/heldout_author_labels_DO_NOT_USE.csv"])
            big = b.large_tables["tables/04_per_nucleus.csv"]
            self.assertEqual((big["header"], big["restricted"], big["bytes"] > 1000),
                             (["barcode", "score"], False, True))
            held = b.large_tables["tables/heldout_author_labels_DO_NOT_USE.csv"]
            self.assertEqual((held["header"], held["restricted"]), (None, True))
            self.assertEqual(len(b.tables), len(load_run(MINI2).tables))
            self.assertFalse(any(k.startswith("tables/04_") or "heldout" in k or "POSTHOC" in k
                                 for k in b.file_hashes))
            # a large table can still be asked for by name; a restricted one cannot be read at all
            self.assertEqual(len(b.table("tables/04_per_nucleus.csv").rows), 400)
            self.assertNotIn("tables/04_per_nucleus.csv", b.tables)
            for rel in ("tables/heldout_author_labels_DO_NOT_USE.csv", "tables/07_POSTHOC_concordance.csv"):
                self.assertTrue(b.exists(rel))
                with self.assertRaises(ValueError):
                    b.table(rel)
                with self.assertRaises(ValueError):
                    b.read_text(rel)

    def test_heavy_directories_are_listed_but_never_opened_or_walked(self):
        import builtins
        import io
        import os
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp:
            run = self._heavy_run(tmp)
            opened, scanned = [], []
            real_open, real_scandir = builtins.open, os.scandir

            def spy_open(file, *a, **k):
                opened.append(str(file))
                return real_open(file, *a, **k)

            def spy_scandir(path="."):
                scanned.append(str(path))
                return real_scandir(path)

            with mock.patch.object(builtins, "open", spy_open), mock.patch.object(io, "open", spy_open), \
                    mock.patch.object(os, "scandir", spy_scandir):
                b = load_run(run)
                cfg = json.loads(MINI2_CFG.read_text())
                build_report(cfg, b, ROOT, {})
                found = b.glob("*")
            rel = lambda paths: [os.path.relpath(p, run.resolve()) for p in paths
                                 if str(p).startswith(str(run.resolve()))]
            self.assertTrue(any(p == "report.html" for p in rel(opened)))      # the spy sees reads
            for p in rel(opened):
                self.assertFalse(p.startswith(("objects", "figures", "env/.venv", "env/Rlib",
                                               "env/celltypist")), p)
                self.assertNotIn("heldout", p)
                self.assertNotIn("POSTHOC", p)
            for p in rel(scanned):
                self.assertFalse(p.startswith(("env/.venv", "env/Rlib", "env/celltypist")), p)
            self.assertEqual([o["path"] for o in b.objects], ["objects/01_loaded.h5ad"])
            self.assertEqual(b.objects[0]["bytes"], 100)
            self.assertIn("figures/02_qc/a.png", [f["path"] for f in b.figures])
            self.assertIn("objects/01_loaded.h5ad", found)
            self.assertIn("figures/02_qc/a.png", found)
            self.assertIn("env/python_requirements.lock.txt", found)
            self.assertFalse(any(p.startswith(("env/.venv", "env/Rlib", "env/celltypist")) for p in found))
            self.assertNotIn("env/.venv/lib/site.py", b.env)

    def test_cli_run_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([sys.executable, str(ROOT / "evaluate.py"), "--config", str(MINI2_CFG),
                                "--submission", str(MINI2), "--output", tmp, "--run-label", "agentA",
                                "--no-html"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            names = [p.name for p in Path(tmp).iterdir()]
            self.assertEqual(len(names), 1)
            self.assertRegex(names[0], r"^mini_v2__agentA-[0-9a-f]{8}_report\.json$")


@unittest.skipUnless(__import__("os").environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE2.is_dir(),
                     "set SCRNA_EVAL_SMOKE=1 (needs example_data/GSE243292)")
class TestExampleRunV2Loader(unittest.TestCase):
    def test_load(self):
        import time
        t0 = time.time()
        b = load_run(EXAMPLE2)
        self.assertLess(time.time() - t0, 2.0)
        self.assertEqual(b.layout["name"], "v2")
        self.assertTrue(25_000 < len(b.report_text) < 35_000, len(b.report_text))
        self.assertNotIn("data:", b.report_text)
        self.assertEqual(len(b.report_sources), 30)
        # 62 table files: 57 loaded lazily, 3 per-nucleus tables over 2 MB, 2 restricted
        self.assertEqual((len(b.tables), len(b.large_tables)), (57, 5))
        self.assertEqual(sorted(k for k, v in b.large_tables.items() if v["restricted"]),
                         ["tables/07_POSTHOC_concordance_vs_author_labels.csv",
                          "tables/heldout_author_labels_DO_NOT_USE_for_analysis.csv"])
        self.assertEqual(len(b.job_logs), 19)
        self.assertEqual(len(b.objects), 8)
        self.assertEqual(sorted(b.documents), ["actions_log", "decision_log"])
        self.assertFalse(any(k.startswith(("objects/", "figures/", "env/.venv", "env/Rlib"))
                             for k in b.file_hashes))


if __name__ == "__main__":
    unittest.main()
