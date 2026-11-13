"""Builders and readers for throwaway suites under tmp_path, shared by the harness test files."""

import csv
import hashlib
import json
from pathlib import Path

from cdc_eval.cli import main

JOB = "job"
TASK = "Count the cells."
ARTIFACTS = {"type": "artifacts", "path": "artifacts"}

GRADER_IMPORTS = """\
import json
from pathlib import Path

from cdc_eval.graders import register
from cdc_eval.model import ScoreItem
"""

ALWAYS_HALF = """
@register("always_half")
def always_half(trial, evidence):
    return [
        ScoreItem(item="a", value=0.5),
        ScoreItem(item="b", value=1.0, weight=3.0, verdict="full", evidence="x:1", rationale="why"),
    ]
"""


def constant_grader(name: str, value: float) -> str:
    return f"""
@register({name!r})
def {name}(trial, evidence):
    return [ScoreItem(item="only", value={value!r})]
"""


def new_suite(tmp_path: Path) -> Path:
    suite = tmp_path / "suite"
    suite.mkdir()
    (suite / "suite.json").write_text(json.dumps({"name": "demo", "nemo_allowed_paths": ["/nemo/x/evals"]}))
    return suite


def baseline(**fields) -> dict:
    return {"id": "baseline", "source": ARTIFACTS, "graders": ["always_half"], **fields}


def set_variants(case: Path, variants: list[dict]) -> None:
    (case / "variants.json").write_text(json.dumps(variants))


def add_case(suite: Path, case_id: str, variants: list[dict], graders: str = ALWAYS_HALF) -> Path:
    case = suite / "cases" / case_id
    (case / "graders").mkdir(parents=True)
    (case / "graders" / "checks.py").write_text(GRADER_IMPORTS + graders)
    (case / "artifacts").mkdir()
    (case / "artifacts" / "answer.txt").write_text("42\n")
    (case / "task.md").write_text(TASK)
    set_variants(case, variants)
    return case


def run(suite: Path, out: Path) -> int:
    return main(["run", str(suite), "--out", str(out), "--job-id", JOB])


def run_only(suite: Path, out: Path, *selected: str) -> int:
    argv = ["run", str(suite), "--out", str(out), "--job-id", JOB]
    for selection in selected:
        argv += ["--only", selection]
    return main(argv)


def trial_dir(out: Path, case_id: str, variant_id: str, repeat: int) -> Path:
    return out / JOB / case_id / variant_id / f"{repeat:02d}"


def read_json(path: Path):
    return json.loads(path.read_text())


def read_scores(trial: Path) -> list[dict]:
    return [json.loads(line) for line in (trial / "scores.jsonl").read_text().splitlines() if line.strip()]


def read_summary(out: Path) -> dict[tuple[str, str, str], dict[str, str]]:
    with (out / JOB / "summary.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    keyed = {(row["case_id"], row["variant_id"], row["metric"]): row for row in rows}
    assert len(keyed) == len(rows), "summary.csv repeats a case/variant/metric row"
    return keyed


def snapshot(trial: Path) -> dict[str, bytes]:
    return {path.name: path.read_bytes() for path in trial.iterdir() if path.is_file()}


INSPECT = """
from dataclasses import asdict


@register("inspect")
def inspect(trial, evidence):
    seen = {
        "source_type": evidence.source_type,
        "prompts": list(evidence.prompts),
        "tool_calls": [asdict(call) for call in evidence.tool_calls],
        "scripts": evidence.scripts,
        "dependencies": list(evidence.dependencies),
        "outputs": sorted(evidence.outputs),
        "tokens": evidence.tokens,
        "cost_usd": evidence.cost_usd,
        "wall_time_s": evidence.wall_time_s,
        "subcase": evidence.subcase,
        "reference": str(evidence.reference) if evidence.reference else None,
    }
    return [ScoreItem(item="seen", value=1.0, rationale=json.dumps(seen))]
"""


def seen_by_grader(trial: Path) -> dict:
    [score] = read_scores(trial)
    return json.loads(score["rationale"])


def prompt_entry(time: str, text: str) -> dict:
    return {"type": "user", "timestamp": time, "message": {"content": text}}


def tool_use_entry(time: str, call_id: str, command: str, message_id: str, usage: dict | None = None) -> dict:
    message = {
        "id": message_id,
        "model": "claude-x",
        "usage": usage or {"input_tokens": 10, "output_tokens": 5},
        "content": [{"type": "tool_use", "id": call_id, "name": "Bash", "input": {"command": command}}],
    }
    return {"type": "assistant", "timestamp": time, "message": message}


def tool_result_entry(time: str, call_id: str, is_error: bool = False, permission: dict | None = None) -> dict:
    entry = {
        "type": "user",
        "timestamp": time,
        "message": {"content": [{"type": "tool_result", "tool_use_id": call_id, "is_error": is_error, "content": "x"}]},
    }
    if permission:
        entry["permissionDecision"] = permission
    return entry


ACCEPTED = {"decision": "accept", "source": "user_temporary", "grantScope": "once", "reasonCode": "hook:PreToolUse"}


def guard_entry(call_id: str, decision: str, reason: str) -> dict:
    output = {"hookEventName": "PreToolUse", "permissionDecision": decision, "permissionDecisionReason": reason}
    return {
        "type": "attachment",
        "attachment": {
            "type": "hook_success",
            "hookEvent": "PreToolUse",
            "hookName": "PreToolUse:Bash",
            "toolUseID": call_id,
            "stdout": json.dumps({"hookSpecificOutput": output}),
        },
    }


def write_log(path: Path, entries: list[dict]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Claude Code gives each entry a uuid, and a resumed session's log repeats entries under the same one.
    stamped = [{"uuid": hashlib.sha1(json.dumps(e, sort_keys=True).encode()).hexdigest(), **e} for e in entries]
    path.write_text("".join(json.dumps(entry) + "\n" for entry in stamped))
    return path
