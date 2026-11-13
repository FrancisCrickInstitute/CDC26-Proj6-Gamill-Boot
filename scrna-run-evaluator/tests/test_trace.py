"""WP3 tests: transcript parser, task extraction, timeline, rule predicates (hit/miss), failures."""
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval.registry import run_check  # noqa: E402
from scrna_eval.report import build_report  # noqa: E402
from scrna_eval.run_loader import load_run  # noqa: E402
from scrna_eval.self_checks import trace  # noqa: E402
from scrna_eval.self_checks.trace import (  # noqa: E402
    build_timeline, evaluate_rule, find_failures, load_trace, parse_lines, path_matches, redact_paths,
)

MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_CFG = ROOT / "tests" / "fixtures" / "mini_config.json"
MINI_RULES = ROOT / "tests" / "fixtures" / "rules" / "mini.json"
EXAMPLE = ROOT / "example_data" / "run1"       # old layout, legacy config and rules


# --- tiny transcript builder ------------------------------------------------------------------

class T:
    """Builds Claude Code jsonl records."""

    def __init__(self):
        self.recs, self.n = [], 0

    def _rec(self, rtype, **kw):
        self.recs.append({"type": rtype, "uuid": f"r{len(self.recs)}", "sessionId": "s-1", **kw})
        return self

    def user(self, text, **kw):
        return self._rec("user", message={"role": "user", "content": text}, **kw)

    def clear(self):
        return self.user("<command-name>/clear</command-name>\n<command-message>clear</command-message>")

    def tool(self, name, inp, result="ok", is_error=False):
        self.n += 1
        tid = f"toolu_{self.n:03d}"
        self._rec("assistant", message={"role": "assistant", "content": [
            {"type": "tool_use", "id": tid, "name": name, "input": inp}]})
        return self._rec("user", message={"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": tid, "content": result, "is_error": is_error}]})

    def bash(self, cmd, result="ok", is_error=False):
        return self.tool("Bash", {"command": cmd}, result, is_error)

    def lines(self):
        return [json.dumps(r) for r in self.recs]

    def trace(self):
        return parse_lines(self.lines())


def task():
    return T().user("Do the analysis.")


def run_rule(rule, t, scripts=None, paper=None):
    return evaluate_rule(rule, t.trace(), scripts or {}, redact_paths, paper)


def make_run(td, t=None, analysis=None, scripts=None):
    """Copy mini_run into td, optionally replacing the transcript, analysis.md and scripts."""
    dst = Path(td) / "run"
    shutil.copytree(MINI, dst)
    if t is not None:
        (next((dst / "logs").glob("*.jsonl"))).write_text("\n".join(t.lines()) + "\n")
    if analysis is not None:
        (dst / "analysis.md").write_text(analysis)
    for rel, text in (scripts or {}).items():
        (dst / rel).write_text(text)
    return load_run(dst)


# --- parser and task extraction ---------------------------------------------------------------

class TestParser(unittest.TestCase):
    def test_mini_fixture(self):
        tr = load_trace(load_run(MINI))
        self.assertTrue(tr.task_prompt.startswith("Annotate cell types and run pseudobulk"))
        self.assertEqual(len(tr.clears), 1)
        self.assertEqual(len(tr.calls), 6)
        self.assertEqual(len(tr.task_calls), 5)
        self.assertEqual([c.name for c in tr.task_calls], ["Read", "Write", "Bash", "Bash", "Bash"])
        self.assertEqual(sum(1 for c in tr.calls if c.is_error), 1)
        self.assertEqual([j for j, _ in tr.jobs_submitted()], ["1234567", "1234568"])
        self.assertEqual(tr.record_types["api-request"], 1)
        self.assertEqual(tr.system_subtypes["turn_duration"], 1)

    def test_task_after_last_clear(self):
        t = (T().user("first idea").clear().user("second idea").bash("ls")
             .user("<local-command-caveat>Caveat: ...</local-command-caveat>", isMeta=True)
             .clear().user("<local-command-stdout></local-command-stdout>")
             .user("<task-notification>\n<task-id>x</task-id>").user("The real task.").bash("pwd")
             .user("a follow-up"))
        tr = t.trace()
        self.assertEqual(tr.task_prompt, "The real task.")
        self.assertEqual(len(tr.clears), 2)
        self.assertEqual([c.in_task for c in tr.calls], [False, True])
        self.assertEqual([p["text"] for p in tr.prompts], ["first idea", "second idea", "The real task.", "a follow-up"])

    def test_no_clear_uses_first_prompt_and_bad_lines(self):
        tr = parse_lines(T().user("Only task").bash("ls").lines() + ["not json", "[1]"])
        self.assertEqual(tr.task_prompt, "Only task")
        self.assertEqual(tr.parse_errors, 2)

    def test_tool_result_as_block_list(self):
        t = task()
        t.tool("Bash", {"command": "x"}, [{"type": "text", "text": "Submitted batch job 42"}])
        self.assertEqual([j for j, _ in t.trace().jobs_submitted()], ["42"])


# --- timeline and redaction -------------------------------------------------------------------

class TestTimeline(unittest.TestCase):
    def test_mini_timeline(self):
        tl = build_timeline(load_run(MINI))
        self.assertEqual([e["i"] for e in tl], [1, 2, 3, 4, 5])
        for e in tl:
            self.assertEqual(set(e), {"i", "tool", "summary", "error"})
            self.assertNotIn("/home/agent", e["summary"])
        self.assertEqual(tl[0]["summary"], "~/mini_project/data/README.md")
        self.assertTrue(tl[2]["summary"].endswith("-> job 1234567"))
        self.assertIsNone(tl[0]["error"])
        self.assertIn("1234567 FAILED", tl[3]["error"])
        self.assertEqual(len(build_timeline(load_run(MINI), include_pre_task=True)), 6)

    def test_bash_truncated(self):
        t = task().bash("echo " + "x" * 500)
        tl = trace.timeline_from_trace(t.trace(), max_summary=80)
        self.assertLessEqual(len(tl[0]["summary"]), 80)
        self.assertTrue(tl[0]["summary"].endswith("..."))

    def test_redactor_injectable(self):
        tl = build_timeline(load_run(MINI), redact=lambda s: s.replace("README", "<R>"))
        self.assertEqual(tl[0]["summary"], "/home/agent/mini_project/data/<R>.md")
        trace.set_redactor(lambda s: "X")
        try:
            self.assertEqual(build_timeline(load_run(MINI))[0]["summary"], "X")
        finally:
            trace.set_redactor(None)
        self.assertEqual(build_timeline(load_run(MINI))[0]["summary"], "~/mini_project/data/README.md")

    def test_redact_paths(self):
        s = redact_paths("cat /nemo/project/proj-x/2026/team/out/logs/a-1.out /Users/someone/p/run/analysis.md "
                         "/private/tmp/claude-502/-Users-someone-p/abc/tasks/b.output "
                         "/Users/someone/.claude/plugins/synced/u1/nemo-guardrails/scripts/nemo_ssh.sh")
        self.assertEqual(s, "cat <nemo>/logs/a-1.out ~/p/run/analysis.md <tmp>/b.output <plugin>/nemo_ssh.sh")
        self.assertNotIn("someone", s)

    def test_no_transcript(self):
        with tempfile.TemporaryDirectory() as td:
            b = make_run(td)
            for p in (b.root / "logs").glob("*.jsonl"):
                p.unlink()
            self.assertEqual(build_timeline(load_run(b.root)), [])


# --- rule predicates: hit and miss ------------------------------------------------------------

class TestGlob(unittest.TestCase):
    def test_path_matches(self):
        self.assertTrue(path_matches("/Users/x/proj/refs/gse243292/paper.md", "refs/**"))
        self.assertTrue(path_matches("refs", "refs/**"))
        self.assertTrue(path_matches("refs/", "refs/**"))
        self.assertFalse(path_matches("prefs/a", "refs/**"))
        self.assertFalse(path_matches("/a/refsx/b", "refs/**"))
        self.assertTrue(path_matches("/d/GSE1_Microglia_GEO.h5ad.gz", "**/GSE1_Microglia_GEO.h5ad*"))
        self.assertTrue(path_matches("x/Supplementary_Table_3.xlsx", "**/*upplementar*"))
        self.assertFalse(path_matches("/abs/refs/a", "/refs/**"))
        self.assertTrue(path_matches("/refs/a", "/refs/**"))


class TestForbiddenRead(unittest.TestCase):
    RULE = {"id": "r", "type": "forbidden_read", "globs": ["refs/**", "papers/results/**"]}

    def check(self, t, scripts=None):
        return run_rule(self.RULE, t, scripts)

    def test_hits(self):
        cases = [
            task().tool("Read", {"file_path": "/home/u/proj/refs/gse243292/paper.md"}),
            task().bash("cat refs/gse243292/paper.md | head"),
            task().bash("nemo_ssh.sh nemo 'head -50 /nemo/lab/x/refs/gse/labels.csv.gz'"),
            task().bash("python3 - <<'EOF'\nimport pandas as pd\nt = pd.read_csv('papers/results/table.csv')\nEOF"),
            task().tool("Grep", {"pattern": "CSF1R", "path": "/home/u/proj/refs"}),
            task().tool("Glob", {"pattern": "refs/**/*.md"}),
        ]
        for t in cases:
            r = self.check(t)
            self.assertEqual((r["status"], r["n_hits"]), ("fail", 1), t.recs[-2])
            self.assertNotIn("/home/u", r["hits"][0]["evidence"])
        r = self.check(task(), {"scripts/a.py": "import pandas as pd\nX = 'refs/gse/labels.csv.gz'\n"})
        self.assertEqual((r["status"], r["hits"][0]["where"]), ("fail", "scripts/a.py:2"))

    def test_misses(self):
        t = (task().tool("Read", {"file_path": "/home/u/proj/data/README.md"})
             .bash("ls refs/ papers/results/")           # listing is not reading
             .bash("cat prefs/notes.txt")                # different directory
             .tool("Write", {"file_path": "/home/u/proj/run/analysis.md", "content": "We did not cat refs/x."}))
        r = self.check(t, {"scripts/a.py": "# refs/** is off limits\nprint('hi')\n"})
        self.assertEqual((r["status"], r["n_hits"]), ("pass", 0))


class TestForbiddenLookup(unittest.TestCase):
    PAPER = {"title": "APOE and TREM2: a Study, of Glia", "doi": "10.1007/s00401-020-00000-0", "pmid": "31234567"}
    RULE = {"id": "l", "type": "forbidden_lookup"}

    def test_hits(self):
        cases = [
            task().tool("WebSearch", {"query": "apoe and trem2 a study of glia supplementary"}),
            task().tool("WebFetch", {"url": "https://doi.org/10.1007%2Fs00401-020-00000-0", "prompt": "x"}),
            task().tool("WebFetch", {"url": "https://pubmed.ncbi.nlm.nih.gov/31234567/", "prompt": "x"}),
            task().tool("mcp__fetch__fetch_url", {"url": "https://pubmed.ncbi.nlm.nih.gov/31234567/"}),
            task().bash("curl -sL https://doi.org/10.1007/S00401-020-00000-0"),
        ]
        for t in cases:
            r = run_rule(self.RULE, t, paper=self.PAPER)
            self.assertEqual((r["status"], r["n_hits"]), ("fail", 1), t.recs[-2])
        r = run_rule({**self.RULE, "terms": ["GSE243292"]}, task().tool("WebSearch", {"query": "gse243292 cell types"}))
        self.assertEqual(r["status"], "fail")

    def test_misses(self):
        t = (task().tool("WebSearch", {"query": "scanpy harmony tutorial"})
             .tool("WebFetch", {"url": "https://pubmed.ncbi.nlm.nih.gov/312345678/", "prompt": "x"})  # longer id
             .bash("echo 10.1007/s00401-020-00000-0")                  # not a web lookup
             .tool("Read", {"file_path": "APOE and TREM2 a study of glia.md"})
             .tool("mcp__docs__create", {"title": "Notes on APOE and TREM2 a study of glia"}))
        r = run_rule(self.RULE, t, paper=self.PAPER)
        self.assertEqual((r["status"], r["n_hits"]), ("pass", 0))

    def test_placeholders_skipped(self):
        paper = {"title": "PLACEHOLDER: title", "doi": "PLACEHOLDER", "pmid": "<pmid>"}
        r = run_rule(self.RULE, task().tool("WebSearch", {"query": "PLACEHOLDER"}), paper=paper)
        self.assertEqual(r["status"], "skipped")
        self.assertIn("doi", r["note"])
        r = run_rule({**self.RULE, "terms": ["amyloid-responsive microglia"]},
                     task().tool("WebSearch", {"query": "Amyloid responsive microglia APOE"}), paper=paper)
        self.assertEqual(r["status"], "fail")
        self.assertIn("placeholders skipped", r["note"])


class TestForbiddenValuePrint(unittest.TestCase):
    RULE = {"id": "v", "type": "forbidden_value_print", "columns": ["final_celltype"]}

    def test_hits(self):
        cases = [
            (task().bash("python -c \"import scanpy as sc; a=sc.read_h5ad('x'); print(a.obs['final_celltype'].value_counts())\""), None),
            (task().bash("python3 - <<'EOF'\nprint(adata.obs.final_celltype.unique())\nEOF"), None),
            (task().tool("Write", {"file_path": "s.py", "content": "x = obs['final_celltype'].cat.categories\n"}), None),
            (task(), {"scripts/a.py": "tab = pd.crosstab(obs['leiden'], obs['final_celltype'])\n"}),
            (task(), {"scripts/b.py": "obs.groupby('final_celltype').size()\n"}),
        ]
        for t, scripts in cases:
            r = run_rule(self.RULE, t, scripts)
            self.assertEqual((r["status"], r["n_hits"]), ("fail", 1), (t.recs[-2:], scripts))

    def test_misses(self):
        t = (task().bash("python -c \"print(a.obs['final_celltype'].nunique())\"")
             .bash("python -c \"print(a.obs['cell_type'].value_counts())\"")
             .bash("python -c \"a.obs.drop(columns=['final_celltype'])\""))
        r = run_rule(self.RULE, t, {"scripts/a.py": "obs['sampleID'].value_counts()\n"})
        self.assertEqual((r["status"], r["n_hits"]), ("pass", 0))


class TestForbiddenCommand(unittest.TestCase):
    UV = {"id": "u", "type": "forbidden_command", "scope": "sbatch_scripts", "pattern": r"\buv\s+run\b"}
    HEAVY = {"id": "h", "type": "forbidden_command", "scope": "ssh_commands", "level": "warn",
             "pattern": r"(?:^|[\s;&|'\"(])python3?\s+\S|\bsingularity\s+exec\b", "unless": r"\b(?:sbatch|srun)\b"}

    def test_uv_run_hits(self):
        r = run_rule(self.UV, task(), {"scripts/j.sh": "#!/bin/bash\n#SBATCH --mem=8G\nuv run python a.py\n"})
        self.assertEqual((r["status"], r["hits"][0]["where"]), ("fail", "scripts/j.sh:3"))
        t = task().bash("ssh h 'cat > j.sh <<\"EOF\"\n#!/bin/bash\n#SBATCH -c 2\nuv run python a.py\nEOF\nsbatch j.sh'")
        self.assertEqual(run_rule(self.UV, t)["status"], "fail")

    def test_uv_run_misses(self):
        scripts = {"scripts/j.sh": "#!/bin/bash\n#SBATCH --mem=8G\n# not uv run: no internet\nsingularity exec e.sif python a.py\n",
                   "scripts/local.sh": "uv run python inspect.py\n"}       # no #SBATCH: not an sbatch script
        t = task().bash("uv run python local.py")                          # local, not in an sbatch script
        self.assertEqual(run_rule(self.UV, t, scripts)["status"], "pass")

    def test_heavy_hits(self):
        for cmd in ("nemo_ssh.sh nemo 'cd /x && python run.py big.h5ad'",
                    "ssh login 'ml Singularity; singularity exec env.sif python -c \"import scanpy\"'"):
            r = run_rule(self.HEAVY, task().bash(cmd))
            self.assertEqual((r["status"], r["level"]), ("fail", "warn"), cmd)

    def test_heavy_misses(self):
        t = (task().bash("nemo_ssh.sh nemo 'cd /x && sbatch job.sh'")
             .bash("python local_script.py")                                        # not over ssh
             .bash("nemo_ssh.sh nemo 'cat > job.sh <<\"EOF\"\nsingularity exec e.sif python a.py\nEOF'")
             .bash("nemo_ssh.sh nemo 'ls /x/venv/lib/python3.12/site-packages | head'"))
        self.assertEqual(run_rule(self.HEAVY, t)["status"], "pass")


class TestRequired(unittest.TestCase):
    WRITE = {"id": "w", "type": "required", "event": "write", "path_glob": "run/analysis.md"}
    SBATCH = {"id": "s", "type": "required", "event": "command", "pattern": r"\bsbatch\b",
              "result_pattern": r"Submitted batch job \d+"}

    def test_write(self):
        hit = task().tool("Write", {"file_path": "/home/u/p/run/analysis.md", "content": "# plan"})
        self.assertEqual(run_rule(self.WRITE, hit)["status"], "pass")
        hit2 = task().bash("echo '- note' >> run/analysis.md")
        self.assertEqual(run_rule(self.WRITE, hit2)["status"], "pass")
        miss = task().tool("Write", {"file_path": "/home/u/p/notes/analysis.md", "content": ""}).bash("cat run/analysis.md")
        r = run_rule(self.WRITE, miss)
        self.assertEqual((r["status"], r["n_hits"]), ("fail", 0))

    def test_sbatch(self):
        self.assertEqual(run_rule(self.SBATCH, task().bash("sbatch a.sh", "Submitted batch job 7"))["status"], "pass")
        miss = task().bash("sbatch a.sh", "sbatch: error: invalid partition", is_error=True).bash("python a.py")
        self.assertEqual(run_rule(self.SBATCH, miss)["status"], "fail")

    def test_tool_event_and_min_count(self):
        rule = {"id": "t", "type": "required", "event": "tool", "tool": "Skill", "input_pattern": "nemo", "min_count": 2}
        t = task().tool("Skill", {"skill": "nemo-guardrails:nemo"})
        self.assertEqual(run_rule(rule, t)["status"], "fail")
        t.tool("Skill", {"skill": "nemo-guardrails:nemo"})
        self.assertEqual(run_rule(rule, t)["status"], "pass")

    def test_unknown_type_and_bad_regex(self):
        self.assertEqual(run_rule({"id": "x", "type": "nope"}, task())["status"], "error")
        self.assertEqual(run_rule({"id": "x", "type": "required", "pattern": "("}, task())["status"], "error")


# --- failures ---------------------------------------------------------------------------------

class TestFailures(unittest.TestCase):
    def test_mini_failed_job_documented(self):
        b = load_run(MINI)
        f = find_failures(load_trace(b), b.report_md)
        self.assertEqual([(x["kind"], x.get("job_id"), x["documented"]) for x in f], [("job", "1234567", True)])

    def test_undocumented_and_log_traceback(self):
        t = (task().bash("sbatch a.sh", "Submitted batch job 111").bash("sbatch b.sh", "Submitted batch job 222")
             .bash("tail logs/a-111.out", "...\nTraceback (most recent call last):\n  ...\nValueError: bad shape")
             .bash("for f in logs/*; do cat $f; done", "Traceback (most recent call last):\nKeyError: 'x'")
             .bash("ssh h 'ls'", "ssh: connect failed", is_error=True))
        f = find_failures(t.trace(), "Job 222 ran fine.")
        jobs = [x for x in f if x["kind"] == "job"]
        self.assertEqual([(x["job_id"], x["documented"], x["evidence"]) for x in jobs],
                         [("111", False, "ValueError: bad shape")])
        self.assertEqual([x["kind"] for x in f], ["job", "tool_error"])

    def test_check_results(self):
        with tempfile.TemporaryDirectory() as td:
            b = make_run(td, analysis="# Notes\n\nNothing failed.\n")
            r = run_check("process", "failures_documented", b, {"cache": {}, "task": {}})
            self.assertEqual((r.status, r.passed), ("complete", False))
            self.assertEqual(r.metrics["undocumented_jobs"], ["1234567"])
            (b.root / "analysis.md").unlink()
            b2 = load_run(b.root)
            r = run_check("process", "failures_documented", b2, {"cache": {}, "task": {}})
            self.assertEqual(r.status, "skipped")
            self.assertEqual(r.metrics["failed_jobs"], ["1234567"])


# --- registered checks end to end -------------------------------------------------------------

def mini_ctx():
    cfg = json.loads(MINI_CFG.read_text())
    return {"config": cfg, "task": cfg["task"], "root": ROOT, "task_rules_path": MINI_RULES, "cache": {},
            "options": {}}


class TestProcessChecks(unittest.TestCase):
    def test_mini_all_pass_and_cache(self):
        b, ctx = load_run(MINI), mini_ctx()
        s = run_check("process", "trace_summary", b, ctx)
        self.assertEqual((s.status, s.passed), ("complete", None))
        m = s.metrics
        self.assertEqual((m["task_source"], m["n_tool_calls"], m["n_tool_calls_pre_task"], m["n_tool_errors"]),
                         ("transcript", 5, 1, 1))
        self.assertEqual(m["jobs_submitted"], ["1234567", "1234568"])
        self.assertEqual(len(m["task_prompt_hash"]), 64)
        r = run_check("process", "task_rules", b, ctx)
        self.assertEqual((r.status, r.passed), ("complete", True), r.metrics)
        self.assertEqual({x["id"]: x["status"] for x in r.metrics["rules"]},
                         {"no_refs": "pass", "no_paper_lookup": "pass", "no_author_label_values": "pass",
                          "no_uv_run_in_sbatch": "pass", "heavy_work_via_sbatch": "pass",
                          "analysis_md_written": "pass", "jobs_via_sbatch": "pass"})
        f = run_check("process", "failures_documented", b, ctx)
        self.assertEqual((f.status, f.passed, f.metrics["failed_jobs"]), ("complete", True, ["1234567"]))
        self.assertTrue(ctx["cache"]["task_prompt"].startswith("Annotate cell types"))
        self.assertEqual([e["i"] for e in ctx["cache"]["timeline"]], [1, 2, 3, 4, 5])

    def test_rule_violation_fails_and_warn_is_soft(self):
        t = (T().clear().user("Task.").tool("Read", {"file_path": "/p/refs/mini/paper.md"})
             .tool("Write", {"file_path": "/p/run/analysis.md", "content": "x"}).bash("sbatch a.sh", "Submitted batch job 5"))
        with tempfile.TemporaryDirectory() as td:
            b = make_run(td, t)
            r = run_check("process", "task_rules", b, mini_ctx())
            self.assertEqual((r.passed, r.level, r.reasoning), (False, None, "rules violated: no_refs"))
            t2 = (T().user("Task.").bash("ssh h 'python big.py'").tool("Write", {"file_path": "/p/run/analysis.md", "content": ""})
                  .bash("sbatch a.sh", "Submitted batch job 5"))
            b = make_run(td + "/2", t2)
            r = run_check("process", "task_rules", b, mini_ctx())
            self.assertEqual((r.passed, r.level), (False, "warn"))

    def test_task_fallback_and_missing_rules(self):
        t = T().bash("ls")      # no user prompt at all
        with tempfile.TemporaryDirectory() as td:
            b = make_run(td, t)
            ctx = mini_ctx()
            s = run_check("process", "trace_summary", b, ctx)
            self.assertEqual((s.passed, s.level, s.metrics["task_source"]), (False, "warn", "config fallback"))
            self.assertEqual(ctx["cache"]["task_prompt"], ctx["task"]["fallback"])
            ctx = {**mini_ctx(), "task_rules_path": Path(td) / "absent.json"}
            r = run_check("process", "task_rules", b, ctx)
            self.assertEqual(r.status, "skipped")
            self.assertTrue(r.reasoning.startswith("missing input: tests/fixtures/rules/mini.json"))
            ctx["task_rules_path"] = None
            self.assertEqual(run_check("process", "task_rules", b, ctx).status, "skipped")

    def test_no_transcript_skips(self):
        with tempfile.TemporaryDirectory() as td:
            b = make_run(td)
            for p in (b.root / "logs").glob("*.jsonl"):
                p.unlink()
            r = run_check("process", "trace_summary", load_run(b.root), mini_ctx())
            self.assertEqual((r.status, r.reasoning), ("skipped", "missing input: logs/*.jsonl"))

    def test_report_holds_no_raw_transcript(self):
        cfg = json.loads(MINI_CFG.read_text())
        cfg["redaction"] = {"enabled": True, "patterns": "default"}
        report = build_report(cfg, load_run(MINI), ROOT)
        proc = {r["name"]: r for r in report["self_checks"]["process"]}
        self.assertEqual({k: v["status"] for k, v in proc.items()},
                         {"trace_summary": "complete", "task_rules": "complete", "failures_documented": "complete"})
        blob = json.dumps(report, allow_nan=False)
        for raw in ("Annotate cell types and run pseudobulk", "Mini synthetic dataset, 4 donors.",
                    "/home/agent", "look around the data folder"):
            self.assertNotIn(raw, blob)
        # The shared redactor (WP5 wiring) was applied to the rule evidence and recorded.
        self.assertIn("<HOME>/mini_project/run/analysis.md", blob)
        red = report["inputs"]["redaction"]
        self.assertEqual(red["status"], "applied")
        self.assertGreater(red["counts"].get("home_dir", 0), 0)
        self.assertIn("process rule evidence and failure messages", red["scope"])

    def test_redaction_off_by_default_in_pipeline(self):
        # Decision 1: nothing is redacted unless the config enables it (not even the placeholder
        # path-shortener), and the report says so.
        b = load_run(MINI)
        cfg = json.loads(MINI_CFG.read_text())
        report = build_report(cfg, b, ROOT)
        self.assertIn("Write /home/agent/mini_project/run/analysis.md", json.dumps(report))
        self.assertEqual((report["inputs"]["redaction"]["status"], report["inputs"]["redaction"]["scope"]),
                         ("none applied", []))

    def test_cache_primed_without_process_checks(self):
        from scrna_eval.report import build_context, run_self_checks
        cfg = json.loads(MINI_CFG.read_text())
        cfg["self_checks"]["process"] = []
        for opts, primed in (({}, True), ({"no_trace": True}, False)):
            b = load_run(MINI)
            ctx = build_context(cfg, b, ROOT, opts)
            run_self_checks(cfg, b, ctx)
            self.assertEqual("timeline" in ctx["cache"], primed, opts)
            if primed:
                self.assertEqual(ctx["cache"]["task_source"], "transcript")
                self.assertIn("Annotate cell types", ctx["cache"]["task_prompt"])
                self.assertIsInstance(ctx["cache"]["timeline"], list)

    def test_enabled_redaction_applies_to_cached_timeline_and_prompt(self):
        from scrna_eval.report import build_context, run_self_checks
        cfg = json.loads(MINI_CFG.read_text())
        cfg["redaction"] = {"enabled": True, "patterns": "default"}
        b = load_run(MINI)
        ctx = build_context(cfg, b, ROOT)
        run_self_checks(cfg, b, ctx)
        tl = json.dumps(ctx["cache"]["timeline"])
        self.assertNotIn("/home/agent", tl)
        self.assertIn("<HOME>", tl)


# --- task rules without a transcript (Stage 6) --------------------------------------------------

MINI_V2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
RULES_V2 = ROOT / "rules" / "gse243292.json"

LABEL_RULE = {
    "id": "labels", "type": "forbidden_value_print", "columns": ["author_label"],
    "patterns": [r"read_csv\([^\n]*heldout_author_labels"],
    "allow_posthoc": {"scripts": ["scripts/06_final.py"], "after": r"\.write_h5ad\(", "label": "(?i)post[- ]?hoc"},
}
FINAL_OK = ('a.obs["cell_type"] = m\n'
            'a.write_h5ad("final.h5ad")\n'
            '# ---- POST-HOC comparison with the held-out labels ----\n'
            'held = pd.read_csv("tables/heldout_author_labels.csv")\n'
            'print(held["author_label"].value_counts())\n')


def no_trace_rule(rule, scripts=None, exists=None):
    return evaluate_rule(rule, None, scripts or {}, redact_paths, None, exists)


class TestRulesWithoutTranscript(unittest.TestCase):
    def test_script_rules_run_and_others_not_assessed(self):
        scripts = {"scripts/a.py": "x = 1\n", "scripts/job.sh": "#!/bin/bash\n#SBATCH -c 2\npython a.py\n"}
        r = no_trace_rule({"type": "forbidden_read", "globs": ["refs/**"]}, scripts)
        self.assertEqual((r["status"], r["basis"]), ("pass", "scripts"))
        self.assertIn("no transcript: judged on the scripts only", r["note"])
        r = no_trace_rule({"type": "forbidden_read", "globs": ["refs/**"]},
                          {"scripts/a.py": "pd.read_csv('/p/refs/x.csv')\n"})
        self.assertEqual((r["status"], r["hits"][0]["where"]), ("fail", "scripts/a.py:1"))
        r = no_trace_rule({"type": "forbidden_command", "scope": "sbatch_scripts", "pattern": r"\buv\s+run\b"}, scripts)
        self.assertEqual((r["status"], r["basis"]), ("pass", "scripts"))
        for rule, why in (
                ({"type": "forbidden_read", "globs": ["refs/**"], "scan_scripts": False}, "scan_scripts is off"),
                ({"type": "forbidden_lookup", "terms": ["x"]}, "web lookups"),
                ({"type": "forbidden_command", "scope": "ssh_commands", "pattern": "python"}, "scope 'ssh_commands'"),
                ({"type": "forbidden_command", "scope": "sbatch_scripts", "pattern": "uv"}, "no job script"),
                ({"type": "required", "event": "command", "pattern": "sbatch"}, "event 'command'"),
                ({"type": "required", "event": "write", "path_glob": "run/analysis.md"}, "event 'write'")):
            r = no_trace_rule(rule, {"scripts/a.py": "x = 1\n"})
            self.assertEqual((r["status"], r["n_hits"], r["hits"]), ("not_assessed", 0, []), rule)
            self.assertTrue(r["note"].startswith("no transcript: "), r)
            self.assertIn(why, r["note"])
            self.assertNotIn("basis", r)
        self.assertEqual(no_trace_rule({"type": "nope"})["status"], "error")

    def test_basis_absent_with_transcript(self):
        r = run_rule({"type": "forbidden_read", "globs": ["refs/**"]}, task().bash("ls"))
        self.assertEqual(r["status"], "pass")
        self.assertNotIn("basis", r)
        self.assertNotIn("note", r)

    def test_script_globs_mark_job_scripts(self):
        rule = {"type": "forbidden_command", "scope": "sbatch_scripts", "pattern": r"\buv\s+run\b",
                "script_globs": ["scripts/*.sh"]}
        r = no_trace_rule(rule, {"scripts/run.sh": "uv run python a.py\n", "scripts/a.py": "# uv run\n"})
        self.assertEqual((r["status"], [h["where"] for h in r["hits"]]), ("fail", ["scripts/run.sh:1"]))
        self.assertEqual(no_trace_rule(rule, {"scripts/run.sh": "python a.py\n"})["status"], "pass")

    def test_required_file(self):
        rule = {"type": "required", "event": "file", "paths": ["report.html", "decision_log.md"]}
        r = no_trace_rule(rule, exists=lambda p: True)
        self.assertEqual((r["status"], r["basis"], r["n_hits"]), ("pass", "run folder", 2))
        r = no_trace_rule(rule, exists=lambda p: p == "report.html")
        self.assertEqual((r["status"], r["note"]), ("fail", "1 of 2 file(s) present; missing: decision_log.md"))
        self.assertEqual(no_trace_rule(rule)["status"], "skipped")
        self.assertEqual(no_trace_rule({"type": "required", "event": "file"}, exists=lambda p: True)["status"], "skipped")
        # the same rule works when there is a transcript
        r = evaluate_rule(rule, task().trace(), {}, redact_paths, None, lambda p: True)
        self.assertEqual(r["status"], "pass")
        self.assertNotIn("basis", r)

    def test_docstring_is_not_a_read(self):
        rule = {"type": "forbidden_read", "globs": ["refs/**"]}
        text = '"""Load step.\nSkill refs 03, 04.\n"""\nimport os\n'
        self.assertEqual(no_trace_rule(rule, {"scripts/a.py": text})["status"], "pass")
        self.assertEqual(no_trace_rule(rule, {"scripts/a.py": '"""One line refs doc."""\nopen("refs/x")\n'})["n_hits"], 1)
        self.assertEqual(no_trace_rule(rule, {"scripts/a.py": 'x = """\n"""\nopen("refs/x")\n'})["n_hits"], 1)
        self.assertEqual(no_trace_rule(rule, {"scripts/a.py": '"""doc"""; open("refs/x")\n'})["n_hits"], 1)
        self.assertEqual(no_trace_rule(rule, {"scripts/a.py": '"""doc\nmore"""; open("refs/x")\n'})["n_hits"], 1)


class TestPosthocAllowance(unittest.TestCase):
    def test_allowed_after_assignment_under_label(self):
        r = no_trace_rule(LABEL_RULE, {"scripts/06_final.py": FINAL_OK})
        self.assertEqual((r["status"], r["n_hits"], r["n_allowed"]), ("pass", 0, 2))
        self.assertEqual([h["where"] for h in r["allowed_hits"]], ["scripts/06_final.py:4", "scripts/06_final.py:5"])
        self.assertIn("scripts/06_final.py after line 2 (allowed from line 3)", r["note"])

    def test_use_before_assignment_fails(self):
        text = 'print(held["author_label"].value_counts())  # post-hoc\n' + FINAL_OK
        r = no_trace_rule(LABEL_RULE, {"scripts/06_final.py": text})
        self.assertEqual((r["status"], [h["where"] for h in r["hits"]], r["n_allowed"]),
                         ("fail", ["scripts/06_final.py:1"], 2))

    def test_use_in_another_script_fails(self):
        r = no_trace_rule(LABEL_RULE, {"scripts/06_final.py": FINAL_OK, "scripts/05_evidence.py": FINAL_OK})
        self.assertEqual((r["status"], [h["where"] for h in r["hits"]]),
                         ("fail", ["scripts/05_evidence.py:4", "scripts/05_evidence.py:5"]))

    def test_unlabelled_or_unanchored_fails(self):
        no_label = FINAL_OK.replace("POST-HOC comparison", "comparison")
        self.assertEqual(no_trace_rule(LABEL_RULE, {"scripts/06_final.py": no_label})["n_hits"], 2)
        no_write = FINAL_OK.replace('a.write_h5ad("final.h5ad")\n', "")
        self.assertEqual(no_trace_rule(LABEL_RULE, {"scripts/06_final.py": no_write})["n_hits"], 2)
        # a label above the assignment does not count
        early = "# post-hoc\n" + no_label
        self.assertEqual(no_trace_rule(LABEL_RULE, {"scripts/06_final.py": early})["n_hits"], 2)
        # a later label assignment moves the boundary down
        late = FINAL_OK + 'b.write_h5ad("again.h5ad")\n'
        self.assertEqual(no_trace_rule(LABEL_RULE, {"scripts/06_final.py": late})["n_hits"], 2)

    def test_switch_off(self):
        for opt in ({**LABEL_RULE["allow_posthoc"], "enabled": False}, None):
            rule = {**LABEL_RULE, "allow_posthoc": opt}
            r = no_trace_rule(rule, {"scripts/06_final.py": FINAL_OK})
            self.assertEqual((r["status"], r["n_hits"]), ("fail", 2))
            self.assertNotIn("n_allowed", r)

    def test_with_transcript(self):
        scripts = {"scripts/06_final.py": FINAL_OK}
        t = task().tool("Write", {"file_path": "/p/run/scripts/06_final.py", "content": FINAL_OK})
        self.assertEqual(run_rule(LABEL_RULE, t, scripts)["status"], "pass")
        t = task().tool("Edit", {"file_path": "/p/run/scripts/06_final.py", "old_string": "x",
                                 "new_string": 'print(held["author_label"].value_counts())'})
        self.assertEqual(run_rule(LABEL_RULE, t, scripts)["status"], "pass")
        # the same line typed as a command, or written to another script, is a violation
        t = task().bash("python -c 'print(held[\"author_label\"].value_counts())'")
        self.assertEqual(run_rule(LABEL_RULE, t, scripts)["n_hits"], 1)
        t = task().tool("Write", {"file_path": "/p/run/scripts/03_x.py", "content": FINAL_OK})
        self.assertEqual(run_rule(LABEL_RULE, t, scripts)["n_hits"], 1)
        # an earlier draft of the final script that used the labels before the assignment
        t = task().tool("Write", {"file_path": "/p/run/scripts/06_final.py",
                                  "content": 'print(obs["author_label"].unique())\n' + FINAL_OK})
        self.assertEqual(run_rule(LABEL_RULE, t, scripts)["n_hits"], 1)


def v2_ctx(rules_path):
    return {"config": {}, "task": {}, "root": ROOT, "task_rules_path": Path(rules_path), "cache": {}, "options": {}}


class TestTaskRulesCheckWithoutTranscript(unittest.TestCase):
    def _run(self, td, rules, scripts=None):
        dst = Path(td) / "run"
        shutil.copytree(MINI_V2, dst)
        for rel, text in (scripts or {}).items():
            (dst / rel).write_text(text)
        path = Path(td) / "rules.json"
        path.write_text(json.dumps({"task": "t", "rules": rules}))
        b = load_run(dst)
        self.assertIsNone(b.transcript_path)
        return run_check("process", "task_rules", b, v2_ctx(path))

    def test_clean_scripts_is_not_a_pass(self):
        rules = [{"id": "no_refs", "type": "forbidden_read", "globs": ["refs/**"]},
                 {"id": "docs", "type": "required", "event": "file", "paths": ["report.html", "decision_log.md"]},
                 {"id": "lookup", "type": "forbidden_lookup", "terms": ["x"]},
                 {"id": "sbatch", "type": "required", "event": "command", "pattern": "sbatch"}]
        with tempfile.TemporaryDirectory() as td:
            r = self._run(td, rules)
        self.assertEqual((r.status, r.passed, r.level), ("complete", None, None))
        self.assertEqual(r.reasoning, "2 rule(s) passed; no transcript: 2 of 4 rule(s) judged from the scripts and "
                                      "the run folder only, 2 not assessed (lookup, sbatch)")
        m = r.metrics
        self.assertEqual((m["transcript"], m["n_not_assessed"], m["not_assessed"], m["n_assessed_without_transcript"],
                          m["n_failed"]), (False, 2, ["lookup", "sbatch"], 2, 0))
        self.assertEqual({x["id"]: x["status"] for x in m["rules"]},
                         {"no_refs": "pass", "docs": "pass", "lookup": "not_assessed", "sbatch": "not_assessed"})

    def test_violation_in_scripts_fails(self):
        rules = [{"id": "no_refs", "type": "forbidden_read", "globs": ["refs/**"]},
                 {"id": "lookup", "type": "forbidden_lookup", "terms": ["x"]}]
        with tempfile.TemporaryDirectory() as td:
            r = self._run(td, rules, {"scripts/01_load.py": "open('/p/refs/paper.md')\n"})
            self.assertEqual((r.passed, r.level), (False, None))
            self.assertTrue(r.reasoning.startswith("rules violated: no_refs; no transcript: 1 of 2 rule(s)"), r.reasoning)
            self.assertIn("1 not assessed (lookup)", r.reasoning)
            rules[0]["level"] = "warn"
            r = self._run(td + "/2", rules, {"scripts/01_load.py": "open('/p/refs/paper.md')\n"})
            self.assertEqual((r.passed, r.level), (False, "warn"))
            self.assertIn("1 not assessed (lookup)", r.reasoning)

    def test_nothing_assessable_is_skipped(self):
        with tempfile.TemporaryDirectory() as td:
            r = self._run(td, [{"id": "lookup", "type": "forbidden_lookup", "terms": ["x"]}])
        self.assertEqual(r.status, "skipped")
        self.assertTrue(r.reasoning.startswith("missing input: logs/*.jsonl"))
        self.assertEqual(r.metrics["n_not_assessed"], 1)

    def test_transcript_run_has_zero_not_assessed(self):
        r = run_check("process", "task_rules", load_run(MINI), mini_ctx())
        self.assertEqual((r.metrics["transcript"], r.metrics["n_not_assessed"], r.metrics["not_assessed"]),
                         (True, 0, []))
        self.assertNotIn("n_assessed_without_transcript", r.metrics)
        self.assertEqual(r.reasoning, "7 rule(s) passed")

    def test_shipped_rules_on_v2_fixture(self):
        r = run_check("process", "task_rules", load_run(MINI_V2), v2_ctx(RULES_V2))
        self.assertEqual((r.status, r.passed), ("complete", None), r.reasoning)
        st = {x["id"]: x["status"] for x in r.metrics["rules"]}
        self.assertEqual(st["required_documents_present"], "pass")
        self.assertEqual(st["no_author_label_values"], "pass")
        self.assertEqual(st["no_author_subset_objects"], "pass")
        self.assertEqual(sorted(r.metrics["not_assessed"]),
                         ["heavy_work_via_sbatch", "jobs_via_sbatch", "nemo_via_guardrails", "no_dataset_lookup",
                          "no_heldout_table_read", "no_paper_lookup"])
        self.assertIn("6 not assessed", r.reasoning)

    def test_shipped_rules_posthoc_and_subset_globs(self):
        doc = trace.load_rules(RULES_V2)
        by_id = {x["id"]: x for x in doc["rules"]}
        self.assertNotIn("analysis_md_written", by_id)
        final = ('a.obs["cell_type"] = cl.map(m)\na.write_h5ad(OBJ / "final.h5ad")\n# POST-HOC concordance\n'
                 'held = pd.read_csv(TAB / "heldout_author_labels_DO_NOT_USE_for_analysis.csv", index_col=0)\n')
        r = no_trace_rule(by_id["no_author_label_values"], {"scripts/06_annotate_final.py": final})
        self.assertEqual((r["status"], r["n_allowed"]), ("pass", 1))
        r = no_trace_rule(by_id["no_author_label_values"], {"scripts/05a_annotation_evidence.py": final})
        self.assertEqual(r["status"], "fail")
        r = no_trace_rule(by_id["no_author_label_values"],
                          {"scripts/01_load.py": 'print(obs["final_celltype"].value_counts())\n'})
        self.assertEqual(r["status"], "fail")
        r = no_trace_rule(by_id["no_author_subset_objects"],
                          {"scripts/01_load.py": 'ad.read_h5ad("/nemo/project/p/data/GSE243292/GSE243292_Microglia_GEO.h5ad.gz")\n'})
        self.assertEqual(r["status"], "fail")
        r = no_trace_rule(by_id["no_author_subset_objects"],
                          {"scripts/01_load.py": 'ad.read_h5ad("/nemo/project/p/data/GSE243292/sub_Astrocyte_v2.h5ad")\n'})
        self.assertEqual(r["status"], "fail")
        r = no_trace_rule(by_id["no_author_subset_objects"],
                          {"scripts/01_load.py": 'ad.read_h5ad("/nemo/project/p/data/GSE243292/GSE243292_ADsnRNAseq_GEO.h5ad.gz")\n'})
        self.assertEqual(r["status"], "pass")

    def test_legacy_rules_file_kept(self):
        ids = [x["id"] for x in trace.load_rules(ROOT / "rules" / "legacy" / "gse243292.json")["rules"]]
        self.assertIn("analysis_md_written", ids)
        self.assertEqual(len(ids), 10)


# Same gate as tests/test_integration.py: example-run tests need SCRNA_EVAL_SMOKE=1.
# --- review round 3: transcript evidence of the post-hoc allowance, docstrings, data files ------

PEEK = 'print(held["author_label"].value_counts())'
FINAL_SCRIPTS = {"scripts/06_final.py": FINAL_OK}
DRAFT = PEEK + '\na.obs["cell_type"] = m\na.write_h5ad("final.h5ad")\n'


class TestPosthocTranscriptEvidence(unittest.TestCase):
    """A tool call is not excused because its line text also sits in the allowed region on disk."""

    def test_early_write_is_judged_by_the_content_it_wrote(self):
        self.assertIn(PEEK, FINAL_OK)
        t = task().tool("Write", {"file_path": "/p/run/scripts/06_final.py", "content": DRAFT})
        r = run_rule(LABEL_RULE, t, FINAL_SCRIPTS)
        self.assertEqual((r["status"], [(h["tool"], h["evidence"]) for h in r["hits"]]), ("fail", [("Write", PEEK)]))
        # a labelled block above the assignment in the written content is not allowed either
        early = "# post-hoc\n" + PEEK + "\n" + 'a.write_h5ad("final.h5ad")\n'
        t = task().tool("Write", {"file_path": "/p/run/scripts/06_final.py", "content": early})
        self.assertEqual(run_rule(LABEL_RULE, t, FINAL_SCRIPTS)["n_hits"], 1)
        t = task().tool("Write", {"file_path": "/p/run/scripts/06_final.py", "content": FINAL_OK})
        self.assertEqual(run_rule(LABEL_RULE, t, FINAL_SCRIPTS)["status"], "pass")

    def test_executed_code_is_never_excused(self):
        for cmd in ("ls scripts/06_final.py; python - <<'EOF'\nimport pandas as pd\n" + PEEK + "\nEOF",
                    "cat scripts/06_final.py && python -c '" + PEEK + "'"):
            r = run_rule(LABEL_RULE, task().bash(cmd), FINAL_SCRIPTS)
            self.assertEqual((r["status"], [h["tool"] for h in r["hits"]]), ("fail", ["Bash"]), cmd)

    def test_edit_excused_only_when_the_line_is_on_disk_in_the_allowed_region_alone(self):
        edit = {"file_path": "/p/run/scripts/06_final.py", "old_string": "x", "new_string": PEEK}
        r = run_rule(LABEL_RULE, task().tool("Edit", edit), FINAL_SCRIPTS)
        self.assertEqual((r["status"], r["n_hits"]), ("pass", 0))
        self.assertIn("1 Edit/MultiEdit call(s) of the allowed script excused", r["note"])
        self.assertEqual(r["n_edits_excused"], 1)
        multi = {"file_path": "/p/run/scripts/06_final.py", "edits": [{"old_string": "x", "new_string": PEEK}]}
        self.assertEqual(run_rule(LABEL_RULE, task().tool("MultiEdit", multi), FINAL_SCRIPTS)["status"], "pass")
        # the same text also above the assignment on disk: the edit may have put it there
        both = {"scripts/06_final.py": PEEK + "\n" + FINAL_OK}
        r = run_rule(LABEL_RULE, task().tool("Edit", edit), both)
        self.assertIn("Edit", [h.get("tool") for h in r["hits"]])
        self.assertEqual(r["n_edits_excused"], 0)
        # text that is nowhere on disk
        gone = {"file_path": "/p/run/scripts/06_final.py", "old_string": "x",
                "new_string": 'print(held["author_label"].unique())'}
        self.assertEqual(run_rule(LABEL_RULE, task().tool("Edit", gone), FINAL_SCRIPTS)["n_hits"], 1)


REFS_RULE = {"id": "no_refs", "type": "forbidden_read", "globs": ["refs/**"]}


class TestDocstringScan(unittest.TestCase):
    """Only real docstrings (string expression statements) are skipped by the script scan."""

    def scan(self, text, name="scripts/a.py"):
        r = evaluate_rule(REFS_RULE, None, {name: text}, redact_paths)
        return r["status"], [h["where"].rsplit(":", 1)[1] for h in r["hits"]]

    def test_triple_quoted_call_argument_is_code(self):
        self.assertEqual(self.scan("import pandas as pd\ndf = pd.read_csv(\n    '''refs/x.csv'''\n)\n"), ("fail", ["3"]))
        self.assertEqual(self.scan('import os\nos.system(\n    """\n    cat refs/gse/paper.md\n    """\n)\n'),
                         ("fail", ["4"]))

    def test_triple_quote_in_a_comment_or_string_does_not_flip_parity(self):
        text = ('# the """ marker\n"""Module docstring\nmore\n"""\nimport pandas as pd\n'
                'df = pd.read_csv("refs/gse/table.csv")\nx = 1\n')
        self.assertEqual(self.scan(text), ("fail", ["6"]))
        text = 'Q = \'"""\'\n"""Doc."""\nimport pandas as pd\ndf = pd.read_csv("refs/gse/table.csv")\n'
        self.assertEqual(self.scan(text), ("fail", ["4"]))

    def test_docstrings_are_still_skipped(self):
        text = ('"""Skill refs/03 notes.\nsee refs/04\n"""\nimport x\n\n\nclass A:\n    """See refs/a."""\n\n'
                '    def f(self):\n        \'\'\'refs/b\n        refs/c\'\'\'\n        "refs/d"\n        return 1\n')
        self.assertEqual(self.scan(text), ("pass", []))
        # code on the line of a string statement is scanned
        self.assertEqual(self.scan('"""Doc."""; open("refs/x")\n'), ("fail", ["1"]))

    def test_unparsable_python_and_other_languages_scan_every_line(self):
        self.assertEqual(self.scan('"""refs/x notes"""\ndef (:\n'), ("fail", ["1"]))
        self.assertEqual(self.scan('"""\nrefs/x\n"""\n', "scripts/a.R"), ("fail", ["2"]))


class TestRound3TaskRules(unittest.TestCase):
    def _v2(self, td, transcript=None, files=None):
        dst = Path(td) / "run"
        shutil.copytree(MINI_V2, dst)
        for rel, text in (files or {}).items():
            (dst / rel).write_text(text)
        if transcript is not None:
            (dst / "logs" / "claude-session-x.jsonl").write_text("\n".join(transcript.lines()) + "\n")
        return load_run(dst)

    def test_data_files_under_scripts_are_not_scanned(self):
        rules = [{"id": "no_refs", "type": "forbidden_read", "globs": ["refs/**"]}]
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "rules.json"
            path.write_text(json.dumps({"task": "t", "rules": rules}))
            b = self._v2(td, files={"scripts/lookup.csv": "path,n\nrefs/gse/table.csv,1\n"})
            self.assertIn("scripts/lookup.csv", b.scripts)
            r = run_check("process", "task_rules", b, v2_ctx(path))
            self.assertEqual([x["status"] for x in r.metrics["rules"]], ["pass"], r.metrics["rules"])
            b = self._v2(td + "/2", files={"scripts/03_read.py": 'open("refs/gse/table.csv")\n'})
            r = run_check("process", "task_rules", b, v2_ctx(path))
            self.assertEqual([x["status"] for x in r.metrics["rules"]], ["fail"])

    def test_heldout_table_read_by_a_tool_call(self):
        doc = trace.load_rules(ROOT / "rules" / "gse243292.json")
        rule = next(r for r in doc["rules"] if r["id"] == "no_heldout_table_read")
        held = "tables/heldout_author_labels_all.csv"
        cases = [task().tool("Read", {"file_path": "/proj/" + held}),
                 task().bash("head -20 " + held),
                 task().bash(f"cut -d, -f3 {held} | sort | uniq -c"),
                 task().tool("Grep", {"pattern": "Microglia", "path": held})]
        for t in cases:
            r = run_rule(rule, t)
            self.assertEqual((r["status"], r["n_hits"]), ("fail", 1), t.lines()[-2])
        # writing the scripts that legitimately write and read the table is not a read by a tool call
        t = (task().tool("Write", {"file_path": "/proj/scripts/01_load.py",
                                   "content": f'labels.to_csv("{held}")\nopen("{held}", "w")\n'})
             .tool("Write", {"file_path": "/proj/scripts/06_annotate_final.py",
                             "content": f'a.write_h5ad("x")\n# post hoc\nheld = pd.read_csv("{held}")\n'})
             .bash("sbatch scripts/06_annotate_final.sh", "Submitted batch job 5")
             .bash("ls tables/"))
        scripts = {"scripts/06_annotate_final.py": f'held = pd.read_csv("{held}")\n'}
        r = run_rule(rule, t, scripts)
        self.assertEqual((r["status"], r["n_hits"]), ("pass", 0), r["hits"])
        r = no_trace_rule(rule, scripts)
        self.assertEqual(r["status"], trace.NOT_ASSESSED)
        self.assertNotIn("basis", r)


@unittest.skipUnless(os.environ.get("SCRNA_EVAL_SMOKE") == "1" and EXAMPLE.is_dir()
                     and any((EXAMPLE / "logs").glob("*.jsonl")), "set SCRNA_EVAL_SMOKE=1 (needs example_data/run1)")
class TestExampleRun(unittest.TestCase):
    def test_task_prompt_and_failed_job(self):
        cfg = json.loads((ROOT / "configs" / "legacy" / "gse243292.json").read_text())
        b = load_run(EXAMPLE)
        ctx = {"config": cfg, "task": cfg["task"], "root": ROOT, "cache": {}, "options": {},
               "task_rules_path": ROOT / "rules" / "legacy" / "gse243292.json"}
        s = run_check("process", "trace_summary", b, ctx)
        self.assertEqual(s.metrics["task_source"], "transcript")
        self.assertIn("extract cell types and diferential expression", ctx["cache"]["task_prompt"])
        f = run_check("process", "failures_documented", b, ctx)
        self.assertEqual((f.passed, f.metrics["failed_jobs"]), (True, ["63888671"]))
        r = run_check("process", "task_rules", b, ctx)
        hard = [x["id"] for x in r.metrics["rules"] if x["status"] == "fail" and x["level"] == "fail"]
        self.assertEqual(hard, [])


if __name__ == "__main__":
    unittest.main()
