"""HTML dashboard (scrna_eval.html_report): written next to the JSON, embeds the report and the
redacted timeline, cannot be broken out of by report text, and --no-html turns it off.

No test calls the real `claude` CLI (the judge is never requested here)."""
import contextlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval import judge_common as jc  # noqa: E402
from scrna_eval.html_report import html_path_for, main as html_main, render_html  # noqa: E402
from scrna_eval.report import build_report  # noqa: E402
from scrna_eval.run_loader import load_run  # noqa: E402


def _refuse_real_claude(*a, **kw):
    raise OSError("real `claude` calls are disabled in the test suite")


jc.RUNNER = _refuse_real_claude

MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_CFG = ROOT / "tests" / "fixtures" / "mini_config.json"
MINI_V2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
MINI_V2_CFG = ROOT / "tests" / "fixtures" / "mini_config_v2.json"


def embedded(page: str) -> dict:
    m = re.search(r'<script id="report-data" type="application/json">(.*?)</script>', page, re.S)
    assert m, "no embedded report data"
    return json.loads(m.group(1))


def mini_report(**options):
    extras = {}
    cfg = json.loads(MINI_CFG.read_text())
    rep = build_report(cfg, load_run(MINI), ROOT, options, extras=extras)
    return rep, extras


def v2_report(**options):
    extras = {}
    cfg = json.loads(MINI_V2_CFG.read_text())
    rep = build_report(cfg, load_run(MINI_V2, layout="v2"), ROOT, options, extras=extras)
    return rep, extras


class ProcessTabTests(unittest.TestCase):
    """A run without a transcript: the Process tab gets the job table and the actions-log entries."""

    def test_run_without_transcript_embeds_job_table_and_actions(self):
        rep, extras = v2_report()
        self.assertNotIn("timeline", extras)
        page = render_html(rep, extras)
        data = embedded(page)
        self.assertEqual(sorted(data["extras"]), ["actions_entries", "job_table", "task_prompt", "task_source"])
        self.assertEqual([j["job_id"] for j in data["extras"]["job_table"]["jobs"]], ["1001", "1002", "1003"])
        self.assertEqual(data["extras"]["job_table"]["jobs"][0]["outcome"], "failed")
        self.assertEqual(len(data["extras"]["actions_entries"]), len(extras["actions_entries"]))
        self.assertTrue(all({"index", "title", "tags", "job_ids", "text"} <= set(e) for e in data["extras"]["actions_entries"]))
        self.assertEqual(data["report"]["inputs"]["layout"], "v2")

    def test_page_code_for_the_process_tab(self):
        page = render_html(*mini_report())
        for needle in ('["process", "Process"', "RENDER.process", "function jobsCard()", "function actionsCard()",
                       "function timelineCards(", "function scriptOrder(", 'not_assessed: "skipped"', "allowed_hits",
                       "INP.documents", "INP.objects", "INP.large_tables"):
            self.assertIn(needle, page)
        self.assertNotIn("RENDER.transcript", page)
        for banned in ("innerHTML", "insertAdjacentHTML", "document.write", "http://", "https://"):
            self.assertNotIn(banned, page)

    def test_job_and_actions_text_cannot_break_out(self):
        rep, extras = v2_report()
        evil = '</script><script>alert(1)</script><img src=x onerror=alert(2)> & '
        extras["job_table"]["jobs"][0].update(first_error=evil, script=evil)
        extras["actions_entries"][0].update(text=evil, title=evil, tags=[evil])
        rep["inputs"]["documents"]["actions_log"] = evil
        rep["inputs"]["objects"] = [{"path": evil, "bytes": 1}]
        page = render_html(rep, extras)
        self.assertEqual(page.count("</script>"), 2)
        self.assertNotIn("<img src=x", page)
        block = re.search(r'<script id="report-data" type="application/json">(.*?)</script>', page, re.S).group(1)
        for ch in "<>&":
            self.assertNotIn(ch, block)
        data = embedded(page)
        self.assertEqual(data["extras"]["job_table"]["jobs"][0]["first_error"], evil)
        self.assertEqual(data["extras"]["actions_entries"][0]["text"], evil)

    def test_rebuilt_from_json_has_no_actions_text(self):
        rep, extras = v2_report()
        data = embedded(render_html(json.loads(json.dumps(rep))))
        self.assertEqual(data["extras"], {})
        # the job table is still available to the page through the job_log_summary metrics
        (jobs,) = [r for r in data["report"]["self_checks"]["process"] if r["name"] == "job_log_summary"]
        self.assertEqual(len(jobs["metrics"]["jobs"]), 3)
        self.assertNotIn(json.dumps(extras["actions_entries"][0]["text"])[1:-1], json.dumps(data["report"]))


class HtmlRenderTests(unittest.TestCase):
    def test_embeds_report_and_timeline(self):
        rep, extras = mini_report()
        self.assertTrue(extras.get("timeline"), "the mini run has a transcript, so a timeline")
        self.assertIn("task_prompt", extras)
        page = render_html(rep, extras)
        data = embedded(page)
        self.assertEqual(data["report"], json.loads(json.dumps(rep)))
        self.assertEqual(data["extras"]["timeline"], extras["timeline"])
        self.assertIn("<title>mini_celltypes_de · 00000000</title>", page)

    def test_no_trace_gives_no_timeline(self):
        rep, extras = mini_report(no_trace=True)
        self.assertNotIn("timeline", extras)
        # the task prompt shown is the one the judge is given under --no-trace (review round 3, item 7)
        self.assertEqual(sorted(embedded(render_html(rep, extras))["extras"]), ["task_prompt", "task_source"])
        self.assertEqual(extras["task_source"], "config fallback")

    def test_report_text_cannot_break_out_of_the_data_block(self):
        rep, _ = mini_report()
        evil = "</script><script>alert(1)</script><!-- &  "
        rep["self_checks"]["consistency"][0]["reasoning"] = evil
        page = render_html(rep, {"timeline": [{"i": 0, "tool": "Bash", "summary": evil, "error": None}],
                                 "task_prompt": evil})
        self.assertNotIn("<script>alert(1)", page)
        self.assertEqual(page.count("</script>"), 2)  # the data block and the app script only
        data = embedded(page)
        self.assertEqual(data["report"]["self_checks"]["consistency"][0]["reasoning"], evil)
        self.assertEqual(data["extras"]["task_prompt"], evil)

    def _structure_check(self, rep, name):
        (check,) = [r for r in rep["self_checks"]["structure"] if r["name"] == name]
        return check

    def test_methods_panel_data_is_embedded(self):
        rep, extras = mini_report()
        page = render_html(rep, extras)
        structure = {r["name"]: r for r in embedded(page)["report"]["self_checks"]["structure"]}
        inv, order = structure["methods_inventory"]["metrics"], structure["pipeline_order"]["metrics"]
        self.assertEqual(inv, json.loads(json.dumps(self._structure_check(rep, "methods_inventory")["metrics"])))
        self.assertTrue(inv["steps"])
        self.assertTrue(all({"title", "found", "tools"} <= set(s) for s in inv["steps"].values()))
        self.assertEqual(inv["findings"], [])
        self.assertTrue(order["rules"])
        self.assertTrue(all({"id", "status", "description"} <= set(r) for r in order["rules"]))
        # the page carries the panel code and builds it from text nodes only
        for needle in ("function methodsPanel()", "function stepsTable(", "function orderTable(", '"methods-panel"'):
            self.assertIn(needle, page)
        self.assertNotIn("innerHTML", page)
        self.assertNotIn("insertAdjacentHTML", page)
        self.assertNotIn("document.write", page)

    def test_methods_strings_are_escaped(self):
        rep, _ = mini_report()
        evil = '<img src=x onerror=alert(1)> & </script><script>alert(2)</script>'
        inv = self._structure_check(rep, "methods_inventory")["metrics"]
        step = next(iter(inv["steps"]))
        inv["steps"][step] = {"title": evil, "found": True, "tools": [{
            "tool": evil, "status": "discouraged", "why": evil, "import_only": False, "n_evidence": 1,
            "evidence": [{"file": evil, "line": 3, "name": evil, "kind": "call"}], "n_more_evidence": 0}]}
        inv["findings"] = [{"kind": "discouraged_tool", "step": step, "tool": evil, "level": "warn",
                            "message": evil, "evidence": []}]
        order = self._structure_check(rep, "pipeline_order")["metrics"]
        order["rules"] = [{"id": evil, "type": "arg", "status": "violation", "level": "warn", "description": evil,
                           "detail": evil, "evidence": [{"file": "scripts/a.py", "line": 1, "name": evil, "note": evil}],
                           "n_more_evidence": 0}]
        page = render_html(rep)
        self.assertNotIn("<img src=x", page)
        self.assertNotIn("alert(2)</script>", page)
        self.assertEqual(page.count("</script>"), 2)
        block = re.search(r'<script id="report-data" type="application/json">(.*?)</script>', page, re.S).group(1)
        for ch in "<>&":
            self.assertNotIn(ch, block)
        structure = {r["name"]: r for r in embedded(page)["report"]["self_checks"]["structure"]}
        tool = structure["methods_inventory"]["metrics"]["steps"][step]["tools"][0]
        self.assertEqual((tool["tool"], tool["evidence"][0]["name"]), (evil, evil))
        self.assertEqual(structure["pipeline_order"]["metrics"]["rules"][0]["detail"], evil)

    def test_reports_without_methods_checks_still_render(self):
        rep, _ = mini_report()
        rep["self_checks"]["structure"] = [r for r in rep["self_checks"]["structure"]
                                           if r["name"] not in ("methods_inventory", "pipeline_order")]
        names = [r["name"] for r in embedded(render_html(rep))["report"]["self_checks"]["structure"]]
        self.assertTrue(names)
        self.assertNotIn("methods_inventory", names)

    def test_unknown_extras_are_dropped(self):
        rep, _ = mini_report()
        data = embedded(render_html(rep, {"timeline": [], "raw_transcript": "secret"}))
        self.assertEqual(data["extras"], {"timeline": []})

    def test_html_path_for(self):
        self.assertEqual(html_path_for(Path("r/a__b_report.json")), Path("r/a__b_report.html"))

    def test_regenerate_from_json(self):
        rep, _ = mini_report()
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "x_report.json"
            src.write_text(json.dumps(rep))
            (Path(td) / "old_report.json").write_text(json.dumps({"schema_version": 1}))
            with contextlib.redirect_stdout(io.StringIO()):
                code = html_main([td])
            self.assertEqual(code, 1)  # the schema_version 1 file is reported, the good one rendered
            self.assertTrue((Path(td) / "x_report.html").is_file())
            self.assertFalse((Path(td) / "old_report.html").exists())


class HtmlCliTests(unittest.TestCase):
    def run_cli(self, out, *extra):
        args = [sys.executable, str(ROOT / "evaluate.py"), "--config", str(MINI_CFG),
                "--submission", str(MINI), "--output", str(out), *extra]
        return subprocess.run(args, capture_output=True, text=True, cwd=ROOT)

    def test_cli_writes_dashboard_beside_json(self):
        with tempfile.TemporaryDirectory() as td:
            res = self.run_cli(td)
            self.assertEqual(res.returncode, 0, res.stderr)
            (js,) = Path(td).glob("*_report.json")
            page = html_path_for(js)
            self.assertTrue(page.is_file())
            self.assertIn(f"Dashboard: {page}", res.stdout)
            self.assertEqual(embedded(page.read_text())["report"], json.loads(js.read_text()))

    def test_no_html_flag(self):
        with tempfile.TemporaryDirectory() as td:
            res = self.run_cli(td, "--no-html")
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(list(Path(td).glob("*.html")), [])
            self.assertNotIn("Dashboard:", res.stdout)


if __name__ == "__main__":
    unittest.main()
