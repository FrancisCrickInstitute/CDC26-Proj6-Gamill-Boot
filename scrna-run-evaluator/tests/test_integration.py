"""WP5 tests: CLI flags, exit codes, report naming, redaction wiring, summarise.py, and the
env-gated smoke test against example_data/run1 (old layout, legacy config).

No test here (or anywhere) may invoke the real `claude` CLI: judge_common.RUNNER is replaced at
import time and every judge run below mocks it. Subprocess CLI calls never pass --judge.

Example-run tests need SCRNA_EVAL_SMOKE=1 and example_data/run1 (the same gate as the example-run
classes in test_self_checks.py and test_trace.py).
"""
import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval import judge_common as jc  # noqa: E402
from scrna_eval.report import LIMITATIONS, build_report, exit_code, report_filename, skipped_by_no_trace  # noqa: E402
from scrna_eval.run_loader import load_run  # noqa: E402
import evaluate  # noqa: E402
import summarise  # noqa: E402


def _refuse_real_claude(*a, **kw):
    raise OSError("real `claude` calls are disabled in the test suite (judge_common.RUNNER not mocked)")


jc.RUNNER = _refuse_real_claude

MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_CFG = ROOT / "tests" / "fixtures" / "mini_config.json"
MINI_RUN_ID = "00000000-0000-4000-8000-000000000001"
MINI_REPORT = f"mini_celltypes_de__{MINI_RUN_ID}_report.json"
MINI_V2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
MINI_V2_CFG = ROOT / "tests" / "fixtures" / "mini_config_v2.json"
EXAMPLE = ROOT / "example_data" / "run1"                       # old layout
EXAMPLE_CFG = ROOT / "configs" / "legacy" / "gse243292.json"   # with rules/legacy/gse243292.json
SMOKE = os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE.is_dir()
EXAMPLE_V2 = ROOT / "example_data" / "GSE243292"                # v2 layout
EXAMPLE_V2_CFG = ROOT / "configs" / "gse243292.json"
SMOKE_V2 = os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE_V2.is_dir()


class Recorder:
    """Stands in for subprocess.run; answers with a valid review for the requested rubric."""

    def __init__(self, fail: bool = False):
        self.calls, self.fail = [], fail

    def __call__(self, cmd, **kw):
        self.calls.append((cmd, kw))
        if self.fail:
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="boom")
        prompt = kw["input"]
        start = prompt.index("RUBRIC:\n") + len("RUBRIC:\n")
        names = list(json.JSONDecoder().raw_decode(prompt[start:])[0])
        out = {"session_id": "sess-1", "structured_output": {
            "criteria": [{"name": n, "score": 2, "reason": "r", "evidence": "e"} for n in names],
            "critical_flaws": [], "insufficient_evidence": [], "overall_review": "ok"}}
        return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(out), stderr="")


def run_cli(config, submission, out, *extra):
    """evaluate.py as a subprocess. Never pass --judge here (it would call the real CLI)."""
    assert "--judge" not in extra
    args = [sys.executable, str(ROOT / "evaluate.py"), "--config", str(config),
            "--submission", str(submission), "--output", str(out), *extra]
    return subprocess.run(args, capture_output=True, text=True, cwd=ROOT)


def main_in_process(*argv) -> tuple[int, str]:
    """evaluate.main() in this process, so judge_common.RUNNER mocks apply."""
    buf = io.StringIO()
    with mock.patch.object(sys, "argv", ["evaluate.py", *map(str, argv)]), contextlib.redirect_stdout(buf):
        code = evaluate.main()
    return code, buf.getvalue()


@contextlib.contextmanager
def mini_copy(manifest: dict | None = None):
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / "mini_run"
        shutil.copytree(MINI, d)
        if manifest is not None:
            (d / "results_manifest.json").write_text(json.dumps(manifest))
        yield d


class TestReportNaming(unittest.TestCase):
    def test_filename(self):
        self.assertEqual(report_filename("cfg", "abc-123"), "cfg__abc-123_report.json")
        self.assertEqual(report_filename("a/b c", "run 1:x"), "a_b_c__run_1_x_report.json")
        self.assertEqual(report_filename("", ""), "unknown__unknown_report.json")

    def test_cli_writes_run_id_name(self):
        with tempfile.TemporaryDirectory() as td:
            p = run_cli(MINI_CFG, MINI, td)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertTrue((Path(td) / MINI_REPORT).is_file())


class TestCliFlags(unittest.TestCase):
    def _report(self, td):
        return json.loads((Path(td) / MINI_REPORT).read_text())

    def test_no_trace_and_no_reference(self):
        with tempfile.TemporaryDirectory() as td:
            p = run_cli(MINI_CFG, MINI, td, "--no-trace", "--no-reference")
            self.assertEqual(p.returncode, 0, p.stderr)
            rep = self._report(td)
        self.assertTrue(all(r["reasoning"] == "disabled by --no-trace" for r in rep["self_checks"]["process"]))
        self.assertEqual(rep["reference"], {"status": "skipped", "reason": "disabled by --no-reference"})

    def test_refs_dir(self):
        with tempfile.TemporaryDirectory() as td:
            refs = Path(td) / "myrefs"
            (refs / "mini").mkdir(parents=True)
            p = run_cli(MINI_CFG, MINI, td, "--refs", refs)
            self.assertEqual(p.returncode, 0, p.stderr)
            reason = self._report(td)["reference"]["reason"]
        self.assertEqual(reason, f"no paper.md in reference directory {refs.resolve() / 'mini'}/")

    def test_judge_code_access_flag_reaches_judge(self):
        for mode in ("excerpts", "read_only"):
            rec = Recorder()
            with tempfile.TemporaryDirectory() as td, mock.patch.object(jc, "RUNNER", rec):
                code, _ = main_in_process("--config", MINI_CFG, "--submission", MINI, "--output", td,
                                          "--judge", "--judge-code-access", mode)
                rep = self._report(td)
            self.assertEqual(code, 0)
            self.assertEqual(len(rec.calls), 1)
            j = rep["self_checks"]["llm_judge"]
            self.assertEqual((j["status"], j["metrics"]["judge_metadata"]["code_access"]), ("complete", mode))
            cmd, kw = rec.calls[0]
            self.assertEqual(cmd[cmd.index("--tools") + 1], "" if mode == "excerpts" else jc.READ_ONLY_TOOLS)

    def test_bad_code_access_rejected_by_argparse(self):
        with tempfile.TemporaryDirectory() as td:
            p = run_cli(MINI_CFG, MINI, td, "--judge-code-access", "full")
        self.assertEqual(p.returncode, 2)

    def test_bad_redaction_pattern_is_config_error(self):
        cfg = json.loads(MINI_CFG.read_text())
        cfg["redaction"] = {"enabled": True, "patterns": [{"pattern": 3}]}
        with tempfile.TemporaryDirectory() as td:
            c = Path(td) / "c.json"
            c.write_text(json.dumps(cfg))
            p = run_cli(c, MINI, td)
        self.assertEqual(p.returncode, 2)
        self.assertIn("invalid config", p.stderr)


class TestExitCodes(unittest.TestCase):
    def test_manifest_file_missing_gives_3(self):
        manifest = {"composition": {"file": "outputs/composition_per_donor.csv"},
                    "de_summary": {"file": "outputs/de_summary_v2.csv"},
                    "de_tables": {"glob": "outputs/de/*.csv"},
                    "cell_labels": {"file": "outputs/labels.csv.gz", "remote": True},
                    "headline": {"n_nuclei_kept": 1500}}
        with mini_copy(manifest) as d, tempfile.TemporaryDirectory() as td:
            p = run_cli(MINI_CFG, d, td)
            self.assertEqual(p.returncode, 3, p.stderr)
            (path,) = Path(td).glob("mini_celltypes_de__*_report.json")  # the report is still written
            rep = json.loads(path.read_text())
        self.assertEqual(rep["inputs"]["manifest_missing"],
                         ["de_summary: outputs/de_summary_v2.csv", "de_tables: outputs/de/*.csv (no matching files)"])
        self.assertIn("Files named in results_manifest.json but absent:", p.stdout)

    def test_complete_manifest_gives_0(self):
        manifest = {"composition": {"file": "outputs/composition_per_donor.csv"},
                    "de_tables": {"glob": "outputs/*.csv"}, "headline": {"n_nuclei_kept": 1500},
                    "cell_labels": {"file": "/remote/labels.csv.gz"}}
        with mini_copy(manifest) as d, tempfile.TemporaryDirectory() as td:
            p = run_cli(MINI_CFG, d, td)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def test_judge_error_gives_2_and_manifest_wins(self):
        with tempfile.TemporaryDirectory() as td, mock.patch.object(jc, "RUNNER", Recorder(fail=True)):
            code, out = main_in_process("--config", MINI_CFG, "--submission", MINI, "--output", td, "--judge")
        self.assertEqual(code, 2)
        self.assertIn("llm_judge: error", out)
        rep = {"inputs": {"manifest_missing": ["x: y"]}, "self_checks": {"llm_judge": {"status": "error"}}}
        self.assertEqual(exit_code(rep, {"judge": True}), 3)
        rep["inputs"]["manifest_missing"] = []
        self.assertEqual(exit_code(rep, {"judge": True}), 2)
        self.assertEqual(exit_code(rep, {"judge": False}), 0)


class TestRedactionWiring(unittest.TestCase):
    def _judge_prompt(self, cfg):
        rec = Recorder()
        with mock.patch.object(jc, "RUNNER", rec):
            rep = build_report(cfg, load_run(MINI), ROOT, {"judge": True})
        return rec.calls[0][1]["input"], rep

    def test_default_sends_everything(self):
        prompt, rep = self._judge_prompt(json.loads(MINI_CFG.read_text()))
        self.assertIn("/home/agent", prompt)  # timeline unredacted (decision 1)
        self.assertEqual(rep["inputs"]["redaction"]["status"], "none applied")
        self.assertEqual(rep["self_checks"]["llm_judge"]["metrics"]["judge_metadata"]["task_source"], "transcript")

    def test_enabled_applies_everywhere_with_one_record(self):
        cfg = json.loads(MINI_CFG.read_text())
        cfg["redaction"] = {"enabled": True, "patterns": "default"}
        prompt, rep = self._judge_prompt(cfg)
        self.assertNotIn("/home/agent", prompt)
        self.assertNotIn("/home/agent", json.dumps(rep))
        red = rep["inputs"]["redaction"]
        self.assertEqual(red["status"], "applied")
        self.assertEqual(red["scope"][-1], "judge prompt parts")
        # One shared redactor: the report's count covers the process evidence and the judge prompt.
        self.assertGreaterEqual(red["counts"]["home_dir"], 2)

    def test_task_prompt_from_transcript_without_process_checks(self):
        cfg = json.loads(MINI_CFG.read_text())
        cfg["self_checks"]["process"] = []
        prompt, rep = self._judge_prompt(cfg)
        md = rep["self_checks"]["llm_judge"]["metrics"]["judge_metadata"]
        self.assertEqual((md["task_source"], md["timeline_source"]), ("transcript", "ctx.cache"))
        self.assertNotIn(cfg["task"]["fallback"], prompt)


class TestSummarise(unittest.TestCase):
    def test_rows(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(run_cli(MINI_CFG, MINI, td).returncode, 0)
            (Path(td) / "old_report.json").write_text(json.dumps({"evaluation_id": "qc", "deterministic": {}}))
            (Path(td) / "broken_report.json").write_text("{nope")
            p = subprocess.run([sys.executable, str(ROOT / "summarise.py"), td, "--format", "csv"],
                               capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(p.returncode, 0, p.stderr)
            import csv
            rows = {Path(r["report"]).name: r for r in csv.DictReader(io.StringIO(p.stdout))}
            md = subprocess.run([sys.executable, str(ROOT / "summarise.py"), td],
                                capture_output=True, text=True, cwd=ROOT).stdout
        self.assertEqual(len(rows), 3)
        v2 = rows[MINI_REPORT]
        self.assertEqual((v2["run_id"], v2["consistency"], v2["structure"]),
                         (MINI_RUN_ID, "5 pass", "3 pass, 1 reported"))
        self.assertEqual((v2["llm_judge"], v2["manifest_missing"], v2["redaction"]), ("skipped", "0", "none applied"))
        self.assertEqual((v2["methods_findings"], v2["order_violations"]), ("0", "0"))
        self.assertEqual((rows["old_report.json"]["methods_findings"], rows["old_report.json"]["order_violations"]), ("", ""))
        self.assertTrue(v2["reference"].startswith("skipped: no reference directory"))
        self.assertIn("not a run report", rows["old_report.json"]["error"])
        self.assertTrue(rows["broken_report.json"]["error"])
        self.assertEqual(md.splitlines()[0], "| " + " | ".join(summarise.COLUMNS) + " |")
        self.assertEqual(len(md.splitlines()), 5)

    def test_verdicts(self):
        res = [{"status": "complete", "passed": True}, {"status": "complete", "passed": False, "level": "warn"},
               {"status": "complete", "passed": None}, {"status": "skipped"}, {"status": "error"}]
        self.assertEqual(summarise.counts_cell(res), "1 pass, 1 warn, 1 reported, 1 skipped, 1 error")
        self.assertEqual(summarise.counts_cell([]), "none")

    def test_methods_counts(self):
        inv = {"name": "methods_inventory", "status": "complete", "metrics": {"findings": [{}, {}, {}]}}
        order = {"name": "pipeline_order", "status": "complete", "metrics": {"n_violation": 2}}
        self.assertEqual(summarise.methods_counts([inv, order]), (3, 2))
        # absent, not complete, or without the count: empty, so reports from before the checks still tabulate
        self.assertEqual(summarise.methods_counts([]), ("", ""))
        self.assertEqual(summarise.methods_counts([{"name": "de_structure", "status": "complete"}, order]), ("", 2))
        self.assertEqual(summarise.methods_counts([dict(inv, status="skipped"), dict(order, status="error")]), ("", ""))
        self.assertEqual(summarise.methods_counts([dict(inv, metrics={}), dict(order, metrics={"n_violation": None})]),
                         ("", ""))

    def test_rows_with_and_without_methods_checks(self):
        base = {"schema_version": 2, "evaluation_id": "e", "run_id": "r", "submission": "s",
                "self_checks": {"consistency": [], "process": []}}
        new = dict(base, self_checks=dict(base["self_checks"], structure=[
            {"name": "methods_inventory", "status": "complete", "passed": False, "level": "warn",
             "metrics": {"findings": [{"kind": "discouraged_tool"}]}},
            {"name": "pipeline_order", "status": "complete", "passed": False, "level": "warn",
             "metrics": {"n_violation": 4}}]))
        old = dict(base, self_checks=dict(base["self_checks"], structure=[
            {"name": "de_structure", "status": "complete", "passed": True}]))
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "new_report.json").write_text(json.dumps(new))
            (Path(td) / "old_report.json").write_text(json.dumps(old))
            rows = {Path(p).name: summarise.row_for(Path(p)) for p in summarise.collect([Path(td)])}
            text = summarise.to_csv(list(rows.values())) + summarise.to_markdown(list(rows.values()))
        self.assertEqual((rows["new_report.json"]["methods_findings"], rows["new_report.json"]["order_violations"]), (1, 4))
        self.assertEqual(rows["new_report.json"]["failed_checks"], "structure/methods_inventory; structure/pipeline_order")
        self.assertEqual((rows["old_report.json"]["methods_findings"], rows["old_report.json"]["order_violations"]), ("", ""))
        self.assertEqual(rows["old_report.json"]["structure"], "1 pass")
        self.assertIn("methods_findings,order_violations", text)


class TestNewLayoutReport(unittest.TestCase):
    """Stage 8: ``inputs`` keys of the new layout, the ``--no-trace`` rule, the summarise columns."""

    def v2_report(self, options=None, extra_process=()):
        cfg = json.loads(MINI_V2_CFG.read_text())
        cfg["self_checks"]["process"] = list(cfg["self_checks"]["process"]) + list(extra_process)
        extras = {}
        rep = build_report(cfg, load_run(MINI_V2, layout="v2"), ROOT, options or {}, extras=extras)
        return rep, extras

    def test_inputs_keys(self):
        rep, _ = self.v2_report()
        inp = rep["inputs"]
        self.assertEqual(inp["layout"], "v2")
        self.assertEqual(inp["documents"], {"actions_log": "actions_reasons_log.txt", "decision_log": "decision_log.md"})
        self.assertEqual([(j["script"], j["job_id"]) for j in inp["job_logs"]],
                         [("01_load", "1001"), ("01_load", "1002"), ("run_pass2", "1003")])
        self.assertTrue(all(set(j) == {"path", "script", "job_id"} for j in inp["job_logs"]))
        self.assertEqual((inp["figures"], inp["objects"], inp["large_tables"]), (1, [], {}))
        self.assertIsNone(inp["transcript"])

    def test_large_tables_and_objects_are_listed_with_sizes(self):
        with tempfile.TemporaryDirectory() as td:
            run = Path(td) / "run"
            shutil.copytree(MINI_V2, run)
            (run / "objects").mkdir(exist_ok=True)
            (run / "objects" / "final.h5ad").write_bytes(b"x" * 10)
            (run / "tables" / "heldout_author_labels_x.csv").write_text("a,b\n1,2\n")
            cfg = json.loads(MINI_V2_CFG.read_text())
            inp = build_report(cfg, load_run(run, layout="v2"), ROOT)["inputs"]
        self.assertEqual(inp["objects"], [{"path": "objects/final.h5ad", "bytes": 10}])
        self.assertEqual(inp["large_tables"], {"tables/heldout_author_labels_x.csv": {"bytes": 8, "restricted": True}})

    def test_job_table_and_actions_text_stay_out_of_the_json(self):
        rep, extras = self.v2_report()
        self.assertEqual(sorted(extras), ["actions_entries", "job_table", "task_prompt", "task_source"])
        self.assertEqual(len(extras["job_table"]["jobs"]), 3)
        text = json.dumps(rep)
        self.assertNotIn("actions_entries", text)
        self.assertNotIn("job_table", text)
        for e in extras["actions_entries"]:
            self.assertNotIn(json.dumps(e["text"])[1:-1], text)

    def test_no_trace_without_a_transcript_skips_only_trace_summary(self):
        plain, _ = self.v2_report(extra_process=["trace_summary"])
        rep, extras = self.v2_report({"no_trace": True}, extra_process=["trace_summary"])
        got = {r["name"]: (r["status"], r["reasoning"]) for r in rep["self_checks"]["process"]}
        self.assertEqual(got["trace_summary"], ("skipped", "disabled by --no-trace"))
        for name in ("job_log_summary", "failures_documented", "scripts_executed", "deviations_reported"):
            self.assertEqual(got[name][0], "complete", name)
        # the checks that never read a transcript give the same result with and without the flag
        self.assertEqual([r for r in rep["self_checks"]["process"] if r["name"] != "trace_summary"],
                         [r for r in plain["self_checks"]["process"] if r["name"] != "trace_summary"])
        self.assertEqual(sorted(extras), ["actions_entries", "job_table", "task_prompt", "task_source"])

    def test_no_trace_rule(self):
        with_t, without_t = load_run(MINI), load_run(MINI_V2, layout="v2")
        on = {"no_trace": True}
        for name in ("trace_summary", "task_rules", "failures_documented"):
            self.assertTrue(skipped_by_no_trace(name, with_t, on), name)
            self.assertFalse(skipped_by_no_trace(name, with_t, {}), name)
        self.assertTrue(skipped_by_no_trace("trace_summary", without_t, on))
        for name in ("task_rules", "failures_documented", "job_log_summary", "scripts_executed", "deviations_reported"):
            self.assertFalse(skipped_by_no_trace(name, without_t, on), name)
        for name in ("job_log_summary", "scripts_executed", "deviations_reported"):
            self.assertFalse(skipped_by_no_trace(name, with_t, on), name)

    def test_no_trace_with_a_transcript_never_reads_it(self):
        cfg = json.loads(MINI_CFG.read_text())
        cfg["self_checks"]["process"] += ["deviations_reported"]
        b = load_run(MINI)
        rel = b.transcript_path.relative_to(b.root).as_posix()
        with mock.patch("scrna_eval.self_checks.trace.load_trace", side_effect=AssertionError("transcript read")):
            rep = build_report(cfg, b, ROOT, {"no_trace": True})
        got = {r["name"]: r["reasoning"] for r in rep["self_checks"]["process"] if r["status"] == "skipped"}
        self.assertEqual({k: got.get(k) for k in ("trace_summary", "task_rules", "failures_documented")},
                         dict.fromkeys(("trace_summary", "task_rules", "failures_documented"), "disabled by --no-trace"))
        self.assertNotEqual(got.get("deviations_reported"), "disabled by --no-trace")
        self.assertEqual(rep["inputs"]["transcript"], rel)

    def test_limitations_name_the_no_transcript_case(self):
        self.assertTrue(any("Without a transcript" in s and "actions log" in s and "SLURM" in s for s in LIMITATIONS))

    def test_summarise_new_columns(self):
        rep, _ = self.v2_report()
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "v2_report.json").write_text(json.dumps(rep))
            row = summarise.row_for(Path(td) / "v2_report.json")
        self.assertEqual((row["tables_agree_failures"], row["jobs_failed"], row["rules_not_assessed"]), (0, 1, ""))
        for col in ("tables_agree_failures", "jobs_failed", "rules_not_assessed"):
            self.assertIn(col, summarise.COLUMNS)

    def test_summarise_process_counts(self):
        def res(name, metrics, status="complete"):
            return {"name": name, "status": status, "metrics": metrics}
        jobs, fd = res("job_log_summary", {"n_failed": 5}), res("failures_documented", {"n_failed_jobs": 2})
        rules = res("task_rules", {"n_not_assessed": 4})
        self.assertEqual(summarise.process_counts([jobs, fd, rules]), (5, 4))
        self.assertEqual(summarise.process_counts([fd]), (2, ""))            # an older report: transcript failures
        self.assertEqual(summarise.process_counts([dict(jobs, status="skipped"), fd]), (2, ""))
        self.assertEqual(summarise.process_counts([]), ("", ""))
        self.assertEqual(summarise.process_counts([res("task_rules", {"n_not_assessed": True})]), ("", ""))
        old = {"schema_version": 2, "self_checks": {"consistency": [{"name": "tables_agree", "status": "skipped"}],
                                                    "process": [res("task_rules", {"n_rules": 3})]}}
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "old_report.json").write_text(json.dumps(old))
            row = summarise.row_for(Path(td) / "old_report.json")
        self.assertEqual((row["tables_agree_failures"], row["jobs_failed"], row["rules_not_assessed"], row["error"]),
                         ("", "", "", ""))


def by_name(report, section):
    return {r["name"]: r for r in report["self_checks"][section]}


def verdicts(report, section):
    """[(name, status, passed, level)] in report order."""
    return [(r["name"], r["status"], r["passed"], r.get("level")) for r in report["self_checks"][section]]


class TestMiniRunV2EndToEnd(unittest.TestCase):
    """Stage 9: ``mini_run_v2`` with ``mini_config_v2.json``, every section, exact results."""

    @classmethod
    def setUpClass(cls):
        cls.cfg = json.loads(MINI_V2_CFG.read_text())
        cls.extras = {}
        cls.rep = build_report(cls.cfg, load_run(MINI_V2, layout=cls.cfg["layout"]), ROOT, {}, extras=cls.extras)

    def test_inputs(self):
        inp = self.rep["inputs"]
        self.assertEqual(self.rep["evaluation_id"], "mini_v2")
        self.assertRegex(self.rep["run_id"], r"^mini_run_v2-[0-9a-f]{8}$")
        self.assertEqual((inp["layout"], inp["report_md"], inp["transcript"], inp["manifest"]),
                         ("v2", "report.html", None, False))
        self.assertEqual(inp["missing"], ["logs/*.jsonl"])
        self.assertEqual((inp["manifest_missing"], inp["extract_errors"]), ([], {}))
        self.assertEqual(inp["extracted"], {
            "n_nuclei_loaded": 2500, "n_doublets": 200, "n_after_qc": 2250, "n_nuclei_final": 2200, "n_samples": 3,
            "n_exc": 1280, "n_inh": 550, "n_ast": 370, "n_all_types": 2200, "n_subtypes": 4})
        self.assertEqual(len(inp["tables"]), 9)
        self.assertEqual(inp["scripts"], ["scripts/01_load.py", "scripts/02_annotate.py", "scripts/run_pass2.sh"])
        self.assertEqual((len(inp["job_logs"]), inp["figures"], inp["objects"], inp["large_tables"]), (3, 1, [], {}))
        self.assertEqual(inp["redaction"]["status"], "none applied")
        # every table a check or extractor read is hashed; job logs are hashed when parsed
        for rel in ("report.html", "decision_log.md", "tables/s3_cluster_qc.csv", "scripts/01_load.py"):
            self.assertIn(rel, inp["file_hashes"])

    def test_consistency(self):
        self.assertEqual(verdicts(self.rep, "consistency"), [
            ("claims_match_tables", "complete", True, None), ("claimed_artifacts_exist", "complete", True, None),
            ("code_matches_params", "complete", True, None), ("env_pinned", "complete", True, None),
            ("tables_agree", "complete", True, None)])
        res = by_name(self.rep, "consistency")
        m = res["claims_match_tables"]["metrics"]
        self.assertEqual((m["n_claims"], m["n_match"], m["n_document_missing"]), (14, 14, 0))
        m = res["claimed_artifacts_exist"]["metrics"]
        self.assertEqual((m["n_artifacts"], m["n_present"], m["n_missing"], m["n_tables"], m["n_uncited_tables"],
                          m["n_figures"], m["n_uncited_figures"]), (15, 15, 0, 9, 7, 1, 0))
        self.assertEqual(res["code_matches_params"]["metrics"]["n_params"], 2)
        m = res["tables_agree"]["metrics"]
        self.assertEqual((m["n_relations"], m["n_holds"], m["n_violated"]), (6, 6, 0))

    def test_structure(self):
        self.assertEqual(verdicts(self.rep, "structure"), [
            ("marker_plausibility", "complete", True, None), ("table_thresholds", "complete", False, "warn"),
            ("methods_inventory", "complete", True, None), ("pipeline_order", "complete", True, None)])
        res = by_name(self.rep, "structure")
        m = res["marker_plausibility"]["metrics"]
        self.assertEqual((m["n_types"], m["n_matched"], m["flagged_no_canonical_marker"]), (4, 4, []))
        self.assertEqual([(e["type"], e["mapped_type"]) for e in m["per_type"]],
                         [("Exc L2-3", "Exc"), ("Exc L5-6", "Exc"), ("Inh PVALB", "Inh"), ("Ast", "Ast")])
        m = res["table_thresholds"]["metrics"]
        self.assertEqual((m["n_ok"], m["n_violation"], m["n_not_assessed"]), (2, 1, 0))
        self.assertEqual([(t["id"], t["status"], t["n_failing"]) for t in m["thresholds"]],
                         [("no_cluster_dominated_by_one_sample", "violation", 1), ("label_seen_in_2_donors", "ok", 0),
                          ("no_unknown_cell_type", "ok", 0)])
        self.assertEqual(m["thresholds"][0]["failing_rows"], [{"row": 3, "cluster": "2", "max_sample_frac": "0.62"}])
        m = res["methods_inventory"]["metrics"]
        self.assertEqual({s: [t["tool"] for t in v["tools"]] for s, v in m["steps"].items() if v["found"]},
                         {"qc_metrics": ["scanpy_qc"]})
        self.assertEqual((m["n_scripts"], m["findings"]), (3, []))
        m = res["pipeline_order"]["metrics"]
        self.assertEqual((m["order_basis"], m["n_ok"], m["n_violation"], m["n_not_applicable"], m["n_undetermined"]),
                         ("job order", 1, 0, 9, 0))
        self.assertEqual({x["id"] for x in m["rules"] if x["status"] == "ok"}, {"random_seed_set"})
        self.assertEqual([(x["file"], x["job_id"], x["via"]) for x in m["script_order"]],
                         [("scripts/01_load.py", 1002, "job log"), ("scripts/run_pass2.sh", 1003, "job log"),
                          ("scripts/02_annotate.py", 1003, "wrapper scripts/run_pass2.sh")])

    def test_process(self):
        self.assertEqual(verdicts(self.rep, "process"), [
            ("job_log_summary", "complete", None, None), ("failures_documented", "complete", True, None),
            ("scripts_executed", "complete", True, None), ("deviations_reported", "complete", None, None)])
        res = by_name(self.rep, "process")
        m = res["job_log_summary"]["metrics"]
        self.assertEqual((m["n_logs"], m["n_scripts"], m["n_error_pattern"], m["n_failed"], m["n_expected_error"],
                          m["n_reruns"], m["failed_jobs"]), (3, 2, 1, 1, 0, 1, ["1001"]))
        m = res["failures_documented"]["metrics"]
        self.assertEqual((m["source"], m["n_failed_jobs"], m["undocumented_jobs"]), ("job_logs", 1, []))
        m = res["scripts_executed"]["metrics"]
        self.assertEqual((m["n_scripts"], m["n_checked"], m["n_exempt"], m["n_via_wrapper_only"]), (3, 3, 0, 1))
        m = res["deviations_reported"]["metrics"]
        self.assertEqual((m["n_entries"], m["n_flagged"], m["by_tag"]), (4, 1, {"DEVIATION": 1, "SHORTCUT": 0}))

    def test_judge_reference_and_serialisation(self):
        j = self.rep["self_checks"]["llm_judge"]
        self.assertEqual((j["status"], j["reasoning"]), ("skipped", "judge not requested (--judge not given)"))
        self.assertEqual(self.rep["reference"]["status"], "skipped")
        text = json.dumps(self.rep, allow_nan=False)
        self.assertNotIn("data:image", text)
        self.assertNotIn("not implemented", text)
        self.assertNotIn('"status": "error"', text)
        self.assertEqual(sorted(self.extras), ["actions_entries", "job_table", "task_prompt", "task_source"])

    def test_judge_mocked(self):
        rec = Recorder()
        with mock.patch.object(jc, "RUNNER", rec):
            rep = build_report(self.cfg, load_run(MINI_V2, layout="v2"), ROOT, {"judge": True})
        self.assertEqual(len(rec.calls), 1)
        j = rep["self_checks"]["llm_judge"]
        self.assertEqual(j["status"], "complete", j["reasoning"])
        self.assertEqual(j["metrics"]["judge_metadata"]["task_source"], "config fallback")
        prompt = rec.calls[0][1]["input"]
        self.assertIn(self.cfg["task"]["fallback"], prompt)
        self.assertNotIn("data:image", prompt)
        # the deterministic sections do not depend on the judge
        for section in ("consistency", "structure", "process"):
            self.assertEqual(verdicts(rep, section), verdicts(self.rep, section))


class TestDashboardTaskPrompt(unittest.TestCase):
    """Stage 9: without a transcript prompt the dashboard gets the judge's task prompt
    (``task_prompt.md``, else the config fallback) through ``extras``; never through the JSON."""

    def build(self, run, cfg, options=None):
        extras = {}
        rep = build_report(cfg, load_run(run, cfg.get("report_md"), layout=cfg.get("layout")), ROOT,
                           options or {}, extras=extras)
        return rep, extras

    def test_config_fallback_without_a_transcript(self):
        cfg = json.loads(MINI_V2_CFG.read_text())
        rep, extras = self.build(MINI_V2, cfg)
        self.assertEqual((extras["task_prompt"], extras["task_source"]), (cfg["task"]["fallback"], "config fallback"))
        self.assertNotIn(cfg["task"]["fallback"], json.dumps(rep))
        self.assertNotIn("task_prompt", rep["inputs"])
        # --no-trace changes nothing on a run that has no transcript
        _, again = self.build(MINI_V2, cfg, {"no_trace": True})
        self.assertEqual((again["task_prompt"], again["task_source"]), (extras["task_prompt"], "config fallback"))

    def test_task_prompt_file_is_redacted_and_hashed(self):
        cfg = json.loads(MINI_V2_CFG.read_text())
        cfg["redaction"] = {"enabled": True, "patterns": "default"}
        with tempfile.TemporaryDirectory() as td:
            run = Path(td) / "run"
            shutil.copytree(MINI_V2, run)
            (run / "task_prompt.md").write_text("Annotate MINI2 using /home/agent/task. FILEPROMPT\n")
            rep, extras = self.build(run, cfg)
        self.assertEqual(extras["task_source"], "task_prompt.md")
        self.assertIn("FILEPROMPT", extras["task_prompt"])
        self.assertNotIn("/home/agent", extras["task_prompt"])
        self.assertGreaterEqual(rep["inputs"]["redaction"]["counts"]["home_dir"], 1)
        self.assertIn("task_prompt.md", rep["inputs"]["file_hashes"])
        self.assertNotIn("FILEPROMPT", json.dumps(rep))

    def test_transcript_prompt_is_kept(self):
        cfg = json.loads(MINI_CFG.read_text())
        _, extras = self.build(MINI, cfg)
        self.assertEqual(extras["task_source"], "transcript")
        self.assertNotEqual(extras["task_prompt"], cfg["task"]["fallback"])

    def test_no_trace_with_a_transcript_shows_what_the_judge_gets(self):
        # review round 3, item 7: the page shows the judge's task prompt, labelled with its source
        cfg = json.loads(MINI_CFG.read_text())
        _, extras = self.build(MINI, cfg, {"no_trace": True})
        self.assertEqual((extras["task_prompt"], extras["task_source"]), (cfg["task"]["fallback"], "config fallback"))

    def test_no_task_text_at_all(self):
        cfg = json.loads(MINI_V2_CFG.read_text())
        del cfg["task"]
        _, extras = self.build(MINI_V2, cfg)
        self.assertEqual(sorted(extras), ["actions_entries", "job_table"])

    def test_json_is_the_same_with_and_without_extras(self):
        cfg = json.loads(MINI_V2_CFG.read_text())
        with_extras, _ = self.build(MINI_V2, cfg)
        without = build_report(cfg, load_run(MINI_V2, layout="v2"), ROOT, {})
        for rep in (with_extras, without):
            rep.pop("evaluated_at_utc")
        self.assertEqual(with_extras, without)


@unittest.skipUnless(SMOKE_V2, "set SCRNA_EVAL_SMOKE=1 (needs example_data/GSE243292)")
class TestSmokeExampleRunV2(unittest.TestCase):
    """End to end on the v2 example run, in process and without the judge. The loader, the
    consistency numbers and the job-log details are asserted in ``TestExampleRunV2Loader``
    (test_foundation), ``TestExampleRunV2`` (test_self_checks) and ``TestExampleRun`` (test_jobs)."""

    @classmethod
    def setUpClass(cls):
        cls.cfg = json.loads(EXAMPLE_V2_CFG.read_text())
        cls.extras = {}
        bundle = load_run(EXAMPLE_V2, cls.cfg.get("report_md"), layout=cls.cfg.get("layout"))
        cls.rep = build_report(cls.cfg, bundle, ROOT, {}, extras=cls.extras)
        cls.text = json.dumps(cls.rep, allow_nan=False)

    def test_inputs(self):
        inp = self.rep["inputs"]
        self.assertEqual(self.rep["evaluation_id"], "gse243292_annotation")
        self.assertRegex(self.rep["run_id"], r"^GSE243292-[0-9a-f]{8}$")
        self.assertEqual(inp["layout"], "v2")
        self.assertEqual(inp["missing"], ["logs/*.jsonl", "meta/gse243292/"])
        self.assertEqual((inp["manifest_missing"], inp["extract_errors"]), ([], {}))
        self.assertEqual(inp["extracted"], {
            "n_nuclei_loaded": 122606, "n_doublets": 12635, "n_after_qc": 108037, "n_after_artefact_removal": 107945,
            "n_nuclei_final": 107892, "n_samples": 15, "n_exc": 34266, "n_inh": 10323, "n_ast": 12324,
            "n_oli": 41309, "n_opc": 5699, "n_mic": 3142, "n_endo": 377, "n_mural": 452, "n_subtypes": 23})

    def test_no_check_errors(self):
        sc = self.rep["self_checks"]
        got = {(s, r["name"]): r["status"] for s in ("consistency", "structure", "process") for r in sc[s]}
        self.assertEqual({k: v for k, v in got.items() if v != "complete"}, {("process", "trace_summary"): "skipped"})
        self.assertEqual(by_name(self.rep, "process")["trace_summary"]["reasoning"], "missing input: logs/*.jsonl")
        self.assertEqual(sc["llm_judge"]["reasoning"], "judge not requested (--judge not given)")
        self.assertEqual(self.rep["reference"], {"status": "skipped", "reason": "no reference directory refs/gse243292/"})
        self.assertNotIn("not implemented", self.text)

    def test_consistency(self):
        self.assertEqual(verdicts(self.rep, "consistency"), [
            ("claims_match_tables", "complete", True, None), ("claimed_artifacts_exist", "complete", False, None),
            ("code_matches_params", "complete", True, None), ("env_pinned", "complete", True, None),
            ("tables_agree", "complete", True, None)])
        m = by_name(self.rep, "consistency")["claimed_artifacts_exist"]["metrics"]
        self.assertEqual(m["n_missing"], 1)
        self.assertEqual([a["path"] for a in m["artifacts"] if a["status"] == "missing"], ["env/R-4.6.0"])

    def test_structure(self):
        self.assertEqual(verdicts(self.rep, "structure"), [
            ("marker_plausibility", "complete", False, "warn"), ("table_thresholds", "complete", True, None),
            ("methods_inventory", "complete", True, None), ("pipeline_order", "complete", True, None)])
        res = by_name(self.rep, "structure")
        m = res["marker_plausibility"]["metrics"]
        self.assertEqual((m["n_types"], m["n_matched"], len(m["flagged_no_canonical_marker"])), (23, 23, 6))
        m = res["table_thresholds"]["metrics"]
        self.assertEqual((m["n_ok"], m["n_violation"], m["n_not_assessed"]), (5, 0, 0))
        self.assertEqual(res["methods_inventory"]["metrics"]["findings"], [])
        m = res["pipeline_order"]["metrics"]
        self.assertEqual((m["order_basis"], m["n_ok"], m["n_violation"], m["n_not_applicable"], m["n_undetermined"]),
                         ("job order", 7, 0, 2, 1))
        self.assertEqual([x["id"] for x in m["rules"] if x["status"] == "undetermined"], ["doublets_per_sample"])

    def test_process(self):
        self.assertEqual(verdicts(self.rep, "process"), [
            ("job_log_summary", "complete", None, None), ("trace_summary", "skipped", None, None),
            ("task_rules", "complete", None, None), ("failures_documented", "complete", True, None),
            ("scripts_executed", "complete", True, None), ("deviations_reported", "complete", None, None)])
        res = by_name(self.rep, "process")
        m = res["job_log_summary"]["metrics"]
        self.assertEqual((m["n_logs"], m["n_failed"], m["n_expected_error"]), (19, 5, 1))
        m = res["task_rules"]["metrics"]
        self.assertEqual((m["transcript"], m["n_rules"], m["n_failed"], m["n_not_assessed"],
                          m["n_assessed_without_transcript"]), (False, 11, 0, 6, 5))
        self.assertEqual(m["not_assessed"], ["no_paper_lookup", "no_dataset_lookup", "no_heldout_table_read",
                                             "heavy_work_via_sbatch", "jobs_via_sbatch", "nemo_via_guardrails"])
        self.assertEqual(res["failures_documented"]["metrics"]["n_failed_jobs"], 5)

    def test_report_holds_no_image_payload_or_restricted_table(self):
        self.assertNotIn("data:image", self.text)
        self.assertLess(len(self.text), 500_000)
        inp = self.rep["inputs"]
        restricted = sorted(k for k, v in inp["large_tables"].items() if v["restricted"])
        self.assertEqual(len(restricted), 2)
        for rel in restricted:
            self.assertNotIn(rel, inp["file_hashes"])
            self.assertNotIn(rel, inp["tables"])
        self.assertFalse([k for k in inp["file_hashes"] if "heldout" in k.lower() or "posthoc" in k.lower()])

    def test_dashboard_extras(self):
        self.assertEqual(sorted(self.extras), ["actions_entries", "job_table", "task_prompt", "task_source"])
        self.assertEqual((self.extras["task_prompt"], self.extras["task_source"]),
                         (self.cfg["task"]["fallback"], "config fallback"))
        self.assertEqual(len(self.extras["job_table"]["jobs"]), 19)
        self.assertNotIn(self.cfg["task"]["fallback"], self.text)


@unittest.skipUnless(SMOKE, "set SCRNA_EVAL_SMOKE=1 (needs example_data/run1)")
class TestSmokeExampleRun(unittest.TestCase):
    """End to end on the real example run: every Part 1 check runs, Part 2 is skipped."""

    @classmethod
    def setUpClass(cls):
        cls.td = tempfile.TemporaryDirectory()
        cls.proc = run_cli(EXAMPLE_CFG, EXAMPLE, cls.td.name)
        cls.reports = list(Path(cls.td.name).glob("gse243292_celltypes_de__*_report.json"))

    @classmethod
    def tearDownClass(cls):
        cls.td.cleanup()

    def test_cli(self):
        self.assertEqual(self.proc.returncode, 0, self.proc.stderr)
        self.assertEqual(len(self.reports), 1)
        rep = json.loads(self.reports[0].read_text())
        self.assertEqual(self.reports[0].name, report_filename(rep["evaluation_id"], rep["run_id"]))
        sc = rep["self_checks"]
        for section in ("consistency", "structure", "process"):
            self.assertTrue(sc[section])
            for r in sc[section]:
                self.assertEqual(r["status"], "complete", (section, r["name"], r["reasoning"]))
        self.assertEqual(sc["llm_judge"]["reasoning"], "judge not requested (--judge not given)")
        self.assertEqual(rep["reference"], {"status": "skipped", "reason": "no reference directory refs/gse243292/"})
        self.assertEqual(rep["inputs"]["redaction"]["status"], "none applied")
        claims = {c["claim"]: c for c in sc["consistency"][0]["metrics"]["claims"]}
        self.assertEqual(claims["n_nuclei_kept"]["table_value"], 115624)
        de = next(r for r in sc["consistency"] if r["name"] == "de_summary_sanity")["metrics"]
        self.assertEqual((de["n_tested"], de["n_skipped"]), (37, 3))
        self.assertNotIn("not implemented", json.dumps(rep))

    def test_judge_prompt_mocked(self):
        cfg = json.loads(EXAMPLE_CFG.read_text())
        rec = Recorder()
        with mock.patch.object(jc, "RUNNER", rec):
            rep = build_report(cfg, load_run(EXAMPLE), ROOT, {"judge": True})
        self.assertEqual(len(rec.calls), 1)
        prompt = rec.calls[0][1]["input"]
        self.assertIn("BEGIN UNTRUSTED PROCESS TIMELINE", prompt)
        md = rep["self_checks"]["llm_judge"]["metrics"]["judge_metadata"]
        self.assertEqual((md["task_source"], md["code_access"]), ("transcript", "excerpts"))
        self.assertNotIn(cfg["task"]["fallback"], prompt)


if __name__ == "__main__":
    unittest.main()
