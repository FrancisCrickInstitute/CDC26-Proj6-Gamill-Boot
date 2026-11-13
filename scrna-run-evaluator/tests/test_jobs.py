"""Stage 5: job-log and actions-log parsers and the four process checks built on them."""
from __future__ import annotations

import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from scrna_eval.registry import load_check_modules, registered, run_check
from scrna_eval.report import build_context, build_report
from scrna_eval.run_loader import load_run
from scrna_eval.self_checks import jobs

ROOT = Path(__file__).resolve().parents[1]
MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_V2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
EXAMPLE = ROOT / "example_data" / "GSE243292"

PROCESS = [{"type": "job_log_summary", "expected_error_scripts": ["00_probe_env"]},
           "failures_documented", "scripts_executed", "deviations_reported"]


def config(process=None) -> dict:
    return {"schema_version": 2, "id": "jobs_test", "layout": "v2",
            "task": {"name": "t", "fallback": "task"}, "extract": {},
            "self_checks": {"checks": [], "structure": [],
                            "process": PROCESS if process is None else process}}


def run(bundle, spec, cfg=None, ctx=None):
    load_check_modules()
    cfg = cfg or config()
    ctx = ctx if ctx is not None else build_context(cfg, bundle, ROOT, {})
    return run_check("process", spec, bundle, ctx), ctx


class TempRun(unittest.TestCase):
    """A writable copy of ``mini_run_v2``."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.run_dir = Path(self._tmp.name) / "mini_run_v2"
        shutil.copytree(MINI_V2, self.run_dir)

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, rel: str, text: str):
        p = self.run_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def append(self, rel: str, text: str):
        with open(self.run_dir / rel, "a", encoding="utf-8") as fh:
            fh.write(text)

    def load(self):
        return load_run(self.run_dir, layout="v2")


class TestJobLogParser(unittest.TestCase):
    def test_ok(self):
        p = jobs.parse_job_log("loading\nwrote x\n")
        self.assertEqual(p, {"error_kinds": [], "first_error": None, "n_lines": 2})

    def test_python_traceback(self):
        p = jobs.parse_job_log('start\nTraceback (most recent call last):\n  File "a.py", line 1, in <module>\n'
                               "    f()\nKeyError: 'sample'\n")
        self.assertEqual(p["error_kinds"], ["python_traceback"])
        self.assertEqual(p["first_error"], "KeyError: 'sample'")

    def test_chained_traceback_uses_first_exception(self):
        p = jobs.parse_job_log("Traceback (most recent call last):\n  File \"a.py\", line 1\nValueError: first\n\n"
                               "During handling of the above exception, another exception occurred:\n\n"
                               "Traceback (most recent call last):\n  File \"a.py\", line 2\nRuntimeError: second\n")
        self.assertEqual(p["first_error"], "ValueError: first")
        self.assertEqual(p["error_kinds"], ["python_traceback"])

    def test_r_error_needs_halt(self):
        text = 'Error in h5read(f, "obs/_index") : \n  Object \'obs/_index\' does not exist.\n'
        self.assertEqual(jobs.parse_job_log(text)["error_kinds"], [])
        p = jobs.parse_job_log(text + "Execution halted\n")
        self.assertEqual(p["error_kinds"], ["r_error"])
        self.assertEqual(p["first_error"], "Error in h5read(f, \"obs/_index\") : Object 'obs/_index' does not exist.")

    def test_slurm_lines(self):
        p = jobs.parse_job_log("x\n[2026-01-01T00:00:00.000] error: *** JOB 7 ON cn1 CANCELLED AT 2026 DUE to SIGNAL ***\n")
        self.assertEqual(p["error_kinds"], ["slurm"])
        self.assertIn("CANCELLED", p["first_error"])
        p = jobs.parse_job_log("slurmstepd: error: Detected 1 oom_kill event\n")
        self.assertEqual(p["error_kinds"], ["slurm"])

    def test_bare_exception_line(self):
        p = jobs.parse_job_log("probe\nModuleNotFoundError: No module named 'scanpy'\nSeurat FALSE\n")
        self.assertEqual(p["error_kinds"], ["error_line"])
        self.assertEqual(p["first_error"], "ModuleNotFoundError: No module named 'scanpy'")

    def test_not_errors(self):
        text = ("gcc -Werror=format-security -c a.c\nERROR: scanpy logger text\n  ValueError: indented\n"
                "WARNING: saving figure\nerror rate 0.1\n")
        self.assertEqual(jobs.parse_job_log(text)["error_kinds"], [])

    def test_ansi_and_carriage_returns(self):
        text = ("\x1b[44;97m i \x1b[0m banner\n\rEmbeddings:   0%|\x1b[32m   \x1b[0m| 0/3\r100%\n"
                "\x1b[31mTraceback (most recent call last):\x1b[0m\n  File \"a.py\"\n\x1b[31mKeyError: 'x'\x1b[0m\n")
        p = jobs.parse_job_log(text)
        self.assertEqual(p["error_kinds"], ["python_traceback"])
        self.assertEqual(p["first_error"], "KeyError: 'x'")
        self.assertNotIn("\x1b", jobs.strip_ansi(text))

    def test_first_error_is_one_clipped_line(self):
        p = jobs.parse_job_log("Traceback (most recent call last):\n  x\nValueError: " + "a" * 500 + "\n")
        self.assertEqual(len(p["first_error"]), jobs.ERROR_CHARS)
        self.assertTrue(p["first_error"].endswith("..."))

    def test_kinds_in_order_of_appearance(self):
        p = jobs.parse_job_log("Traceback (most recent call last):\n  x\nKeyError: 1\nslurmstepd: error: killed\n")
        self.assertEqual(p["error_kinds"], ["python_traceback", "slurm"])
        self.assertEqual(p["first_error"], "KeyError: 1")


class TestActionsLogParser(unittest.TestCase):
    TEXT = ("TITLE\nTags: [FAILURE] [RERUN] flag events.\n" + "=" * 40 + "\n"
            "2026-01-05T10:00:00+00:00\n"
            "STEP 0a  Read background\n  WHAT: read. Pattern ^RP[SL]\\d is not a tag.\n\n"
            "STEP 0b  Probe (SLURM job 2001)\n  WHY: probe.\n"
            "2026-01-05T10:05:00+00:00\n"
            "STEP 1  Load -- [FAILURE][RERUN]\n  First submission (job 2002) failed; resubmitted as job 2003, then 2004 and 2005.\n"
            "STEP 1 result: 10 samples. Rerun 2010 not after the word.\n"
            "STEP 3+5 pass2 -- [RERUN by design]\n  [SHORTCUT] subsample.\n"
            "[2026-01-05 10:30] free note without a step, job 2006\n  more\n")

    def test_entries(self):
        doc = jobs.parse_actions_log(self.TEXT, known_job_ids=["2010"])
        self.assertEqual(doc["preamble"], "TITLE\nTags: [FAILURE] [RERUN] flag events.")
        es = doc["entries"]
        self.assertEqual([e["step"] for e in es], ["0a", "0b", "1", "1", "3+5", None])
        self.assertEqual([e["index"] for e in es], list(range(6)))
        self.assertEqual([e["timestamp"] for e in es],
                         ["2026-01-05T10:00:00+00:00"] * 2 + ["2026-01-05T10:05:00+00:00"] * 3 + ["2026-01-05 10:30"])
        self.assertEqual([e["tags"] for e in es], [[], [], ["FAILURE", "RERUN"], [], ["SHORTCUT"], []])
        self.assertEqual([e["job_ids"] for e in es],
                         [[], ["2001"], ["2002", "2003", "2004", "2005"], ["2010"], [], ["2006"]])
        self.assertEqual(es[0]["title"], "Read background")
        self.assertEqual(es[3]["title"], "result: 10 samples. Rerun 2010 not after the word.")
        self.assertEqual(es[0]["line"], 5)
        self.assertTrue(es[2]["text"].startswith("STEP 1  Load"))
        self.assertIn("more", es[5]["text"])

    def test_empty(self):
        self.assertEqual(jobs.parse_actions_log(""), {"preamble": "", "entries": []})

    def test_fixture(self):
        es = jobs.parse_actions_log((MINI_V2 / "actions_reasons_log.txt").read_text())["entries"]
        self.assertEqual([e["step"] for e in es], ["0", "1", "2", "3"])
        self.assertEqual(es[1]["tags"], ["FAILURE", "RERUN"])
        self.assertEqual(es[1]["job_ids"], ["1001", "1002"])
        self.assertEqual(es[2]["tags"], ["PRIOR-KNOWLEDGE"])
        self.assertEqual((es[3]["tags"], es[3]["job_ids"]), (["DEVIATION"], ["1003"]))


class TestChecksOnFixture(unittest.TestCase):
    def setUp(self):
        self.bundle = load_run(MINI_V2, layout="v2")

    def test_registered(self):
        load_check_modules()
        names = registered("process")
        for n in ("job_log_summary", "failures_documented", "scripts_executed", "deviations_reported"):
            self.assertIn(n, names)

    def test_job_log_summary(self):
        res, ctx = run(self.bundle, PROCESS[0])
        self.assertEqual((res.status, res.passed), ("complete", None))
        m = res.metrics
        self.assertEqual((m["n_logs"], m["n_scripts"], m["n_failed"], m["n_expected_error"], m["n_reruns"]),
                         (3, 2, 1, 0, 1))
        self.assertEqual(m["failed_jobs"], ["1001"])
        self.assertEqual(m["scripts_rerun"], {"01_load": 1})
        self.assertEqual(m["scripts"]["01_load"],
                         {"job_ids": ["1001", "1002"], "n_jobs": 2, "n_failed": 1, "n_reruns": 1,
                          "last_job_id": "1002", "last_outcome": "ok"})
        table = ctx["cache"]["job_table"]
        self.assertEqual(sorted(table), ["expected_error_scripts", "jobs", "scripts"])
        self.assertEqual(table["jobs"][0],
                         {"script": "01_load", "job_id": "1001", "path": "logs/01_load_1001.out",
                          "outcome": "failed", "error_kinds": ["python_traceback"],
                          "first_error": "KeyError: 'sample'", "n_lines": 5})
        self.assertEqual([j["outcome"] for j in table["jobs"]], ["failed", "ok", "ok"])
        json.dumps(m, allow_nan=False)
        # logs were read through the bundle, so their hashes are recorded
        for e in self.bundle.job_logs:
            self.assertIn(e["path"], self.bundle.file_hashes)

    def test_failures_documented_uses_job_logs_without_transcript(self):
        res, ctx = run(self.bundle, "failures_documented")
        self.assertEqual((res.name, res.status, res.passed), ("failures_documented", "complete", True))
        m = res.metrics
        self.assertEqual(m["source"], "job_logs")
        self.assertEqual((m["failed_jobs"], m["undocumented_jobs"]), (["1001"], []))
        f = m["failures"][0]
        self.assertEqual((f["job_id"], f["script"], f["documented"], f["rerun_ok"]), ("1001", "01_load", True, True))
        self.assertIn("actions_log[FAILURE]", f["documented_in"])
        self.assertEqual(len(ctx["cache"]["actions_entries"]), 4)
        self.assertEqual(sorted(ctx["cache"]["actions_entries"][0]),
                         ["index", "job_ids", "line", "step", "tags", "text", "timestamp", "title"])

    def test_scripts_executed(self):
        res, _ = run(self.bundle, "scripts_executed")
        self.assertEqual((res.status, res.passed), ("complete", True), res.reasoning)
        rows = {r["script"]: r for r in res.metrics["scripts"]}
        self.assertEqual(sorted(rows), ["scripts/01_load.py", "scripts/02_annotate.py", "scripts/run_pass2.sh"])
        self.assertEqual((rows["scripts/01_load.py"]["last_job_id"], rows["scripts/01_load.py"]["last_outcome"]),
                         ("1002", "ok"))
        r = rows["scripts/02_annotate.py"]
        self.assertEqual((r["job_ids"], r["via"], r["wrapper_job_ids"], r["last_via"]),
                         ([], ["scripts/run_pass2.sh"], ["1003"], "scripts/run_pass2.sh"))
        self.assertEqual(res.metrics["n_via_wrapper_only"], 1)

    def test_deviations_reported(self):
        res, _ = run(self.bundle, "deviations_reported")
        self.assertEqual((res.status, res.passed), ("complete", None))
        m = res.metrics
        self.assertEqual((m["n_entries"], m["n_flagged"], m["by_tag"]), (4, 1, {"DEVIATION": 1, "SHORTCUT": 0}))
        self.assertEqual(m["decision_log_section"], {"heading": "9. Deviations from the skill", "line": 21, "n_rows": 2})
        e = m["entries"][0]
        self.assertEqual((e["step"], e["tags"], e["job_ids"]), ("3", ["DEVIATION"], ["1003"]))
        self.assertIn("embedding", e["terms_in_decision_log_section"])
        self.assertLessEqual(len(e["excerpt"]), jobs.EXCERPT_CHARS)

    def test_end_to_end_report(self):
        rep = build_report(config(), load_run(MINI_V2, layout="v2"), ROOT, {})
        got = {r["name"]: (r["status"], r["passed"]) for r in rep["self_checks"]["process"]}
        self.assertEqual(got, {"job_log_summary": ("complete", None), "failures_documented": ("complete", True),
                               "scripts_executed": ("complete", True), "deviations_reported": ("complete", None)})
        json.dumps(rep, allow_nan=False)

    def test_redaction_applied(self):
        cfg = config()
        ctx = build_context(cfg, self.bundle, ROOT, {})
        ctx["redact"] = lambda s: s.replace("sample", "<X>").replace("artefact", "<Y>")
        res, _ = run(self.bundle, PROCESS[0], cfg, ctx)
        self.assertEqual(res.metrics["jobs"][0]["first_error"], "KeyError: '<X>'")
        res, _ = run(self.bundle, "deviations_reported", cfg, ctx)
        self.assertIn("<Y>", res.metrics["entries"][0]["excerpt"])
        self.assertNotIn("artefact", json.dumps(ctx["cache"]["actions_entries"]))


class TestChecksOnVariants(TempRun):
    def test_expected_error_scripts(self):
        self.write("logs/00_probe_env_900.out", "probe\nModuleNotFoundError: No module named 'scanpy'\n")
        self.write("scripts/00_probe_env.sh", "#!/bin/bash\npython -c 'import scanpy'\n")
        b = self.load()
        res, ctx = run(b, PROCESS[0])
        m = res.metrics
        self.assertEqual((m["n_error_pattern"], m["n_failed"], m["expected_error_jobs"]), (2, 1, ["900"]))
        # the list is written once in the config and inherited by the other checks
        res, _ = run(b, "failures_documented", ctx=ctx)
        self.assertEqual((res.passed, res.metrics["failed_jobs"], res.metrics["expected_error_jobs"]),
                         (True, ["1001"], ["900"]))
        res, _ = run(b, "scripts_executed", ctx=ctx)
        self.assertTrue(res.passed, res.reasoning)
        # without the exemption the probe is an undocumented failure and its last job failed
        cfg = config(["job_log_summary", "failures_documented", "scripts_executed"])
        b2 = self.load()
        res, ctx = run(b2, "failures_documented", cfg)
        self.assertEqual((res.passed, res.metrics["undocumented_jobs"]), (False, ["900"]))
        res, _ = run(b2, "scripts_executed", cfg, ctx)
        self.assertEqual((res.passed, res.metrics["last_job_failed"]), (False, ["scripts/00_probe_env.sh"]))
        # an own option overrides the cached table without replacing it
        res, _ = run(b2, {"type": "scripts_executed", "expected_error_scripts": ["00_probe_*"]}, cfg, ctx)
        self.assertTrue(res.passed)
        self.assertEqual(ctx["cache"]["job_table"]["expected_error_scripts"], [])

    def test_undocumented_failure_and_report_mention(self):
        self.write("logs/01_load_1004.out", "x\nslurmstepd: error: *** JOB 1004 CANCELLED DUE TO TIME LIMIT ***\n")
        res, _ = run(self.load(), "failures_documented")
        self.assertEqual((res.passed, res.metrics["undocumented_jobs"]), (False, ["1004"]))
        self.assertIn("1004", res.reasoning)
        # named in an entry without a [FAILURE] tag: still undocumented
        self.append("actions_reasons_log.txt", "\nSTEP 4  Note\n  job 1004 ran out of time.\n")
        res, _ = run(self.load(), "failures_documented")
        f = [x for x in res.metrics["failures"] if x["job_id"] == "1004"][0]
        self.assertEqual((res.passed, f["documented_in"]), (False, ["actions_log"]))
        # named in the write-up: documented
        html = (self.run_dir / "report.html").read_text()
        self.write("report.html", html.replace("</body>", "<p>Job 1004 hit the time limit.</p></body>"))
        res, _ = run(self.load(), "failures_documented")
        f = [x for x in res.metrics["failures"] if x["job_id"] == "1004"][0]
        self.assertEqual((res.passed, f["documented"]), (True, True))
        self.assertIn("report", f["documented_in"])
        # the last job of 01_load is now a failure
        res, _ = run(self.load(), "scripts_executed")
        self.assertEqual((res.passed, res.metrics["last_job_failed"]), (False, ["scripts/01_load.py"]))

    def test_no_actions_log_falls_back_to_report(self):
        (self.run_dir / "actions_reasons_log.txt").unlink()
        b = self.load()
        res, ctx = run(b, "failures_documented")
        # the fixture write-up names job 1001
        self.assertEqual((res.status, res.passed, res.metrics["undocumented_jobs"]), ("complete", True, []))
        self.assertEqual(res.metrics["failures"][0]["documented_in"], ["report"])
        self.assertNotIn("actions_entries", ctx["cache"])
        res, _ = run(b, "deviations_reported")
        self.assertEqual(res.status, "skipped")
        self.assertIn("actions_reasons_log.txt", res.reasoning)

    def test_never_run_helper_and_exemptions(self):
        self.write("scripts/03_extra.py", "import qc_utils\nprint('never submitted')\n")
        self.write("scripts/qc_utils.py", "def f():\n    return 1\n")
        self.write("scripts/submit.sh", "#!/bin/bash\nsbatch --output=logs/x_%j.out $1\n")
        self.write("scripts/genes.csv", "gene\nA\n")
        b = self.load()
        res, _ = run(b, "scripts_executed")
        self.assertEqual((res.passed, res.level, res.metrics["never_run"]), (False, None, ["scripts/03_extra.py"]))
        self.assertEqual({e["script"]: e["reason"] for e in res.metrics["exempt"]},
                         {"scripts/qc_utils.py": "imported by scripts/03_extra.py",
                          "scripts/submit.sh": "exempt pattern submit.sh"})
        self.assertNotIn("scripts/genes.csv", [r["script"] for r in res.metrics["scripts"]])
        res, _ = run(b, {"type": "scripts_executed", "exempt": ["submit.sh", "03_*"], "level": "warn"})
        self.assertTrue(res.passed)
        res, _ = run(b, {"type": "scripts_executed", "exempt": [], "exempt_imported": False, "level": "warn"})
        self.assertEqual((res.passed, res.level), (False, "warn"))
        self.assertEqual(res.metrics["never_run"],
                         ["scripts/03_extra.py", "scripts/qc_utils.py", "scripts/submit.sh"])

    def test_wrapper_must_be_shell_and_uncommented(self):
        self.write("scripts/run_pass2.sh", "#!/bin/bash\n# python scripts/02_annotate.py pass2\necho PASS2_DONE\n")
        res, _ = run(self.load(), "scripts_executed")
        self.assertEqual((res.passed, res.metrics["never_run"]), (False, ["scripts/02_annotate.py"]))
        # a Python script that only names another script is not a wrapper by default
        self.write("scripts/01_load.py", "# see 02_annotate.py\nprint('02_annotate.py')\n")
        res, _ = run(self.load(), "scripts_executed")
        self.assertEqual(res.metrics["never_run"], ["scripts/02_annotate.py"])
        res, _ = run(self.load(), {"type": "scripts_executed", "wrapper_suffixes": [".py"]})
        self.assertTrue(res.passed)

    def test_no_job_logs_skips(self):
        shutil.rmtree(self.run_dir / "logs")
        b = self.load()
        for spec in (PROCESS[0], "scripts_executed"):
            res, _ = run(b, spec)
            self.assertEqual((res.status, res.reasoning), ("skipped", "missing input: logs/*.out"))
        # no transcript and no job logs: the transcript implementation answers as before
        res, _ = run(b, "failures_documented")
        self.assertEqual((res.status, res.reasoning), ("skipped", "missing input: logs/*.jsonl"))

    def test_no_deviation_section(self):
        text = (self.run_dir / "decision_log.md").read_text().split("## 9.")[0]
        self.write("decision_log.md", text)
        res, _ = run(self.load(), "deviations_reported")
        self.assertEqual((res.passed, res.metrics["decision_log_section"]), (None, None))
        self.assertIn("no deviations section", res.reasoning)


class TestTranscriptRunsUnchanged(unittest.TestCase):
    def test_v1_fixture_uses_transcript_implementation(self):
        b = load_run(MINI)
        self.assertIsNotNone(b.transcript_path)
        cfg = {"schema_version": 2, "id": "t", "task": {}, "extract": {},
               "self_checks": {"checks": [], "structure": [], "process": ["failures_documented", "job_log_summary"]}}
        ctx = build_context(cfg, b, ROOT, {})
        load_check_modules()
        res = run_check("process", "failures_documented", b, ctx)
        self.assertEqual(res.status, "complete")
        self.assertNotIn("source", res.metrics)
        self.assertIn("n_tool_errors", res.metrics)
        self.assertNotIn("job_table", ctx["cache"])
        res = run_check("process", "job_log_summary", b, ctx)
        self.assertEqual((res.status, res.reasoning), ("skipped", "missing input: logs/*.out"))

    def test_markdown_section(self):
        s = jobs.markdown_section("# T\n## 9. Deviations\n- a\n- b\n### sub\n- c\n## 10. Next\n- d\n", "deviation")
        self.assertEqual((s["heading"], s["line"], s["n_rows"]), ("9. Deviations", 2, 3))
        self.assertIsNone(jobs.markdown_section("# T\n", "deviation"))


@unittest.skipUnless(os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE.is_dir(),
                     "set SCRNA_EVAL_SMOKE=1 to run against example_data/GSE243292")
class TestExampleRun(unittest.TestCase):
    FAILED = ["63899069", "63899301", "63900422", "63901527", "63903622"]

    def test_example(self):
        b = load_run(EXAMPLE, layout="v2")
        res, ctx = run(b, PROCESS[0])
        m = res.metrics
        self.assertEqual((m["n_logs"], m["n_error_pattern"], m["n_failed"]), (19, 6, 5))
        self.assertEqual((m["failed_jobs"], m["expected_error_jobs"]), (self.FAILED, ["63898624"]))
        kinds = {j["job_id"]: j["error_kinds"] for j in m["jobs"] if j["error_kinds"]}
        self.assertEqual(kinds, {"63898624": ["error_line"], "63899069": ["slurm"], "63899301": ["r_error"],
                                 "63900422": ["python_traceback"], "63901527": ["python_traceback"],
                                 "63903622": ["python_traceback"]})
        res, _ = run(b, "failures_documented", ctx=ctx)
        self.assertEqual((res.passed, res.metrics["failed_jobs"], res.metrics["undocumented_jobs"]),
                         (True, self.FAILED, []))
        for f in res.metrics["failures"]:
            self.assertIn("actions_log[FAILURE]", f["documented_in"])
        res, _ = run(b, "scripts_executed", ctx=ctx)
        self.assertTrue(res.passed, res.reasoning)
        self.assertEqual([e["script"] for e in res.metrics["exempt"]], ["scripts/qc_utils.py", "scripts/submit.sh"])
        res, _ = run(b, "deviations_reported", ctx=ctx)
        self.assertEqual((res.metrics["n_entries"], res.metrics["by_tag"]), (22, {"DEVIATION": 1, "SHORTCUT": 2}))


if __name__ == "__main__":
    unittest.main()


# --- a run with both a transcript and job logs (review round 3, item 1) -------------------------

TRANSCRIPT = next((MINI / "logs").glob("*.jsonl"))


def _strip_job(path: Path, job_id: str = "1001"):
    import re
    path.write_text(re.sub(rf"(?<!\d){job_id}(?!\d)", "an earlier job", path.read_text()))


class TestFailuresBothSources(TempRun):
    """``failures_documented`` on a ``v2`` run that also ships a transcript: both sources are read
    and merged by job ID, with one criterion for "documented"."""

    def add_transcript(self, seen_failure=True):
        text = TRANSCRIPT.read_text().replace("1234567", "1001").replace("1234568", "1002")
        if not seen_failure:        # the session never looks at the failed job
            old = '"Exit code 1\\n1001 FAILED 1:0", "is_error": true'
            self.assertIn(old, text)
            text = text.replace(old, '"1001 RUNNING 0:0", "is_error": false')
        self.write("logs/" + TRANSCRIPT.name, text)

    def check(self, cfg=None):
        b = self.load()
        res, _ = run(b, "failures_documented", cfg)
        return b, res

    def test_log_failure_the_session_never_saw_is_still_a_failure(self):
        for name in ("report.html", "actions_reasons_log.txt", "decision_log.md"):
            _strip_job(self.run_dir / name)
        _, without = self.check()
        self.assertEqual((without.passed, without.metrics["undocumented_jobs"]), (False, ["1001"]))
        self.add_transcript(seen_failure=False)
        b, res = self.check()
        self.assertIsNotNone(b.transcript_path)
        self.assertEqual((res.status, res.passed), ("complete", False), res.reasoning)
        m = res.metrics
        self.assertEqual((m["failed_jobs"], m["undocumented_jobs"]), (["1001"], ["1001"]))
        self.assertEqual(m["sources"], ["transcript", "job_logs"])
        job = [f for f in m["failures"] if f["kind"] == "job"]
        self.assertEqual([(f["job_id"], f["source"], f["documented"]) for f in job], [("1001", ["job_logs"], False)])

    def test_failure_entry_of_the_actions_log_documents_a_job_under_both(self):
        _strip_job(self.run_dir / "report.html")
        _, without = self.check()
        self.assertTrue(without.passed)
        self.add_transcript()
        _, res = self.check()
        self.assertEqual((res.status, res.passed), ("complete", True), res.reasoning)
        m = res.metrics
        job = [f for f in m["failures"] if f["kind"] == "job"][0]
        self.assertEqual((job["job_id"], job["source"], job["documented"]), ("1001", ["transcript", "job_logs"], True))
        self.assertIn("actions_log[FAILURE]", job["documented_in"])
        self.assertEqual(job["script"], "01_load")
        # every key of the two single-source versions is still there
        for key in ("n_failed_jobs", "n_tool_errors", "failed_jobs", "failures", "undocumented_jobs",
                    "expected_error_jobs", "source", "sources"):
            self.assertIn(key, m)
        for key in ("kind", "job_id", "i", "tool", "submitted_at", "evidence", "documented", "script", "log",
                    "error_kinds", "documented_in", "entry_steps", "entry_tags", "rerun_ok", "source"):
            self.assertIn(key, job)
        self.assertTrue(job["rerun_ok"])

    def test_untagged_mention_does_not_document(self):
        _strip_job(self.run_dir / "report.html")
        p = self.run_dir / "actions_reasons_log.txt"
        p.write_text(p.read_text().replace("[FAILURE]", ""))
        self.add_transcript()
        _, res = self.check()
        self.assertEqual((res.passed, res.metrics["undocumented_jobs"]), (False, ["1001"]))

    def test_expected_error_scripts_exempt_with_a_transcript(self):
        self.write("logs/00_probe_env_9000.out", "probe\nModuleNotFoundError: No module named 'scanpy'\n")
        self.write("scripts/00_probe_env.sh", "#!/bin/bash\npython -c 'import scanpy'\n")
        text = TRANSCRIPT.read_text().replace("1234567", "9000").replace("1234568", "1002")
        self.write("logs/" + TRANSCRIPT.name, text)        # the session sees job 9000 FAILED
        cfg = config()
        b, res = self.check(cfg)
        m = res.metrics
        self.assertEqual(m["expected_error_jobs"], ["9000"])
        self.assertNotIn("9000", m["failed_jobs"])
        self.assertEqual((res.passed, m["failed_jobs"], m["undocumented_jobs"]), (True, ["1001"], []), res.reasoning)
        self.assertEqual([f["source"] for f in m["failures"] if f["kind"] == "job"], [["job_logs"]])

    def test_transcript_job_without_a_log_and_tool_errors(self):
        text = TRANSCRIPT.read_text()                       # jobs 1234567 (FAILED) and 1234568
        self.write("logs/" + TRANSCRIPT.name, text)
        _, res = self.check()
        m = res.metrics
        self.assertEqual(m["failed_jobs"], ["1001", "1234567"])
        self.assertEqual({f["job_id"]: f["source"] for f in m["failures"] if f["kind"] == "job"},
                         {"1001": ["job_logs"], "1234567": ["transcript"]})
        self.assertEqual((res.passed, m["undocumented_jobs"]), (False, ["1234567"]))
        self.append("actions_reasons_log.txt", "\n2026-01-05T12:00:00+00:00\nSTEP 4  Retry\n"
                                               "  [FAILURE] job 1234567 ran out of memory.\n")
        _, res = self.check()
        self.assertEqual((res.passed, res.metrics["undocumented_jobs"]), (True, []))

    def test_single_source_results_are_unchanged(self):
        b = load_run(MINI)                                  # transcript only
        res, _ = run(b, "failures_documented", {"schema_version": 2, "id": "t", "task": {}, "extract": {},
                                                "self_checks": {"process": ["failures_documented"]}})
        self.assertEqual(sorted(res.metrics), ["failed_jobs", "failures", "n_failed_jobs", "n_tool_errors",
                                               "undocumented_jobs"])
        self.assertEqual(res.reasoning, "1 failed job(s), all mentioned in analysis.md: 1234567")
        self.assertEqual([sorted(f) for f in res.metrics["failures"]],
                         [["documented", "evidence", "i", "job_id", "kind", "submitted_at", "tool"]])
        _, res = self.check()                               # job logs only
        self.assertEqual(sorted(res.metrics), ["expected_error_jobs", "failed_jobs", "failures", "n_failed_jobs",
                                               "n_tool_errors", "source", "undocumented_jobs"])
        self.assertEqual(res.metrics["source"], "job_logs")
        self.assertNotIn("source", res.metrics["failures"][0])
        self.assertEqual(res.reasoning, "1 failed job(s) in the job logs, all named in a [FAILURE] entry of the "
                                        "actions log or the write-up: 1001")


class TestEnvPinnedImages(TempRun):
    """``env_pinned`` counts one image when it is written with and without a scheme (item 9)."""

    def test_scheme_does_not_make_a_second_image(self):
        self.append("decision_log.md", "\nImage: `ghcr.io/astral-sh/uv:python3.12-bookworm-slim`.\n")
        self.write("scripts/00_build.sh", "#!/bin/bash\nsingularity build env.sif "
                                          "docker://ghcr.io/astral-sh/uv:python3.12-bookworm-slim\n")
        b = self.load()
        load_check_modules()
        cfg = config()
        ctx = build_context(cfg, b, ROOT, {})
        res = run_check("consistency", "env_pinned", b, ctx)
        img = res.metrics["container_image"]
        self.assertEqual((img["n_pinned"], img["n_unpinned"], len(img["images"])), (1, 0, 1), img)
        self.assertEqual(img["images"][0]["image"], "ghcr.io/astral-sh/uv:python3.12-bookworm-slim")
        self.assertEqual(img["images"][0]["found_in"], ["decision_log.md", "scripts/00_build.sh"])
        self.assertIn("1 pinned container image", res.reasoning)
