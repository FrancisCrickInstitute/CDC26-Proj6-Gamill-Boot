"""Read the evaluation runs in docs/evaluations/ for the Single Paper Analysis tab.

This is the Dash version of modules/judgement/make_report.py. Each subfolder of
docs/evaluations/ is one run and may contain:

- meta.json        mode, expected verdict ("expect"), dataset/task, batch, skills
- verdict.json     the judge's verdict, evidence, warnings, judged_at, model, skills
- log_check.json   the rule-based log check: verdict, problems, warnings
- transcript.json  the session log as JSON Lines (transcript.jsonl also works)
- subagents/       optional subagent logs (*.jsonl / *.json)

Numbers not found in the log are None (shown as "—"):
- Cost: only if a headless `result` event with total_cost_usd exists.
- Turns: a headless result's num_turns, else the number of assistant API calls.
- Time: a headless result's duration_ms, else the sum of `turn_duration` records
  (wall-clock span is not used, since it includes time the session sat idle).

Results are cached on each file's modification time, so new or re-judged runs
appear on the next page load without restarting the app.
"""

import json
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

from data.costs import evaluate_logs
from data.results import has_results

MAX_OUTPUT = 3000  # characters of each transcript block to keep
TRANSCRIPT_NAMES = ("transcript.json", "transcript.jsonl")


def load_json(path: Path) -> dict | None:
    """Return parsed JSON, or None if missing/broken."""
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None


def clip(text) -> str:
    text = str(text or "")
    if len(text) > MAX_OUTPUT:
        return text[:MAX_OUTPUT] + f"\n… [{len(text) - MAX_OUTPUT} more chars]"
    return text


def parse_ts(value) -> datetime | None:
    """Parse an ISO 8601 timestamp such as 2026-11-12T14:49:36.470Z (naive times are taken as UTC)."""
    if not isinstance(value, str) or not value:
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def fmt_dt(dt: datetime | None) -> str | None:
    return f"{dt.astimezone(timezone.utc):%Y-%m-%d %H:%M} UTC" if dt else None


def fmt_time(secs: float) -> str:
    m, s = divmod(round(secs), 60)
    h, m = divmod(m, 60)
    return f"{h}h {m:02d}m" if h else (f"{m}m {s:02d}s" if m else f"{s}s")


def _is_prompt(e: dict) -> str | None:
    """A message the person typed (not a tool result, meta note or slash command)."""
    if e.get("isMeta"):
        return None
    content = e.get("message", {}).get("content")
    if isinstance(content, list):
        content = "\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    if not isinstance(content, str) or not content.strip():
        return None
    if content.lstrip().startswith(("<command-name>", "<local-command", "<task-notification>")):
        return None
    return content


def _empty_stats() -> dict:
    return {
        "tools": 0,
        "turns": None,
        "prompts": 0,
        "secs": None,
        "cost": None,
        "model": set(),
        "has_usage": False,
        "start": None,
        "end": None,
        "n_durations": 0,
        "tokens": {"input": 0, "output": 0, "cache_read": 0, "cache_write": 0},
    }


@lru_cache(maxsize=32)
def _read_transcript_cached(path: str, _mtime: int) -> tuple[list, dict]:
    events, stats = [], _empty_stats()
    seen_msg, seen_usage, seen_tool, durations = set(), set(), set(), []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                e = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(e, dict):
                continue
            kind = e.get("type")
            ts = parse_ts(e.get("timestamp"))
            if ts:
                stats["start"] = min(stats["start"] or ts, ts)
                stats["end"] = max(stats["end"] or ts, ts)
            if kind == "system" and e.get("subtype") == "init":  # headless log
                events.append(("init", f"model {e.get('model', '?')} · cwd {e.get('cwd', '?')}"))
            elif kind == "system" and e.get("subtype") == "turn_duration":
                durations.append(e.get("durationMs") or 0)
            elif kind == "assistant":
                msg = e.get("message", {})
                if msg.get("model") and not str(msg["model"]).startswith("<"):
                    stats["model"].add(msg["model"])
                if msg.get("id"):
                    seen_msg.add(msg["id"])
                if msg.get("id") and msg["id"] not in seen_usage and msg.get("usage"):
                    seen_usage.add(msg["id"])
                    u = msg["usage"]
                    stats["has_usage"] = True
                    stats["tokens"]["input"] += u.get("input_tokens") or 0
                    stats["tokens"]["output"] += u.get("output_tokens") or 0
                    stats["tokens"]["cache_read"] += u.get("cache_read_input_tokens") or 0
                    stats["tokens"]["cache_write"] += u.get("cache_creation_input_tokens") or 0
                content = msg.get("content", [])
                for b in content if isinstance(content, list) else []:
                    if not isinstance(b, dict):
                        continue
                    if b.get("type") == "text" and b.get("text", "").strip():
                        events.append(("text", clip(b["text"])))
                    elif b.get("type") == "tool_use" and b.get("id") not in seen_tool:
                        seen_tool.add(b.get("id"))
                        inp = b.get("input", {})
                        body = inp.get("command") if isinstance(inp.get("command"), str) else json.dumps(inp, indent=1)
                        events.append(("tool", clip(body), b.get("name", "?")))
            elif kind == "user":
                prompt = _is_prompt(e)
                if prompt:
                    stats["prompts"] += 1
                    events.append(("prompt", clip(prompt)))
                    continue
                content = e.get("message", {}).get("content", [])
                for b in content if isinstance(content, list) else []:
                    if isinstance(b, dict) and b.get("type") == "tool_result":
                        out = b.get("content")
                        if isinstance(out, list):
                            out = "\n".join(x.get("text", "") for x in out if isinstance(x, dict))
                        events.append(("error" if b.get("is_error") else "output", clip(out)))
            elif kind == "result":  # headless log
                stats["cost"] = e.get("total_cost_usd")
                stats["turns"] = e.get("num_turns")
                if e.get("duration_ms") is not None:
                    durations = [e["duration_ms"]]
    stats["tools"] = len(seen_tool)
    if stats["turns"] is None and seen_msg:
        stats["turns"] = len(seen_msg)
    if durations:
        stats["secs"] = sum(durations) / 1000
    stats["n_durations"] = len(durations)
    return events, stats


def read_transcript(path: Path | None) -> tuple[list, dict]:
    """Return (timeline events, stats) for one session log. Events are (kind, body) or ("tool", body, tool name)."""
    if path is None or not path.is_file():
        return [], _empty_stats()
    events, stats = _read_transcript_cached(str(path), path.stat().st_mtime_ns)
    # Callers add subagent numbers to these, so hand out copies.
    return list(events), {**stats, "model": set(stats["model"]), "tokens": dict(stats["tokens"])}


def _transcript_path(run: Path) -> Path | None:
    return next((run / n for n in TRANSCRIPT_NAMES if (run / n).is_file()), None)


def _subagent_logs(run: Path) -> list[Path]:
    sub = run / "subagents"
    return sorted(p for p in sub.iterdir() if p.suffix in (".json", ".jsonl")) if sub.is_dir() else []


def _skills(*sources) -> list[str] | None:
    """First "skills" value found in the given dicts, as a list of names (None if no source has one)."""
    for src in sources:
        if "skills" in src:
            skills = src["skills"]
            if isinstance(skills, str):
                skills = [skills]
            return [str(s).strip() for s in (skills or []) if str(s).strip()]
    return None


def outcome(expect: str | None, log_v: str | None, judge_v: str | None) -> tuple[str, str]:
    """Did both detectors give the expected verdict? Returns (css class, text)."""
    if expect is None:
        return "none", "Unknown"
    if log_v is None or judge_v is None:
        return "none", "Incomplete"
    hits = (log_v == expect) + (judge_v == expect)
    if hits == 2:
        return "pass", "Caught" if expect == "FAIL" else "Cleared"
    if expect == "FAIL":
        return "fail", "Missed" if hits == 0 else "Partly Caught"
    return "fail", "False Alarm"


RUN_FILES = ("verdict.json", "meta.json", "log_check.json", *TRANSCRIPT_NAMES)

# Display names for skill-set folders; any other folder name is shown as it is.
SKILL_NAMES = {"clawbio": "ClawBio", "fable-5-1": "Fable-5-1", "custom": "Custom", "none": "None", "no-skills": "None", "no_skills": "None"}


def _is_run(d: Path) -> bool:
    return d.is_dir() and any((d / f).is_file() for f in RUN_FILES)


def run_paths(root: Path) -> dict[str, Path]:
    """{run id: run folder} for `root`.

    Layout <root>/<skill set>/<session>/ has one session folder per skill set, so the run id is
    the skill-set folder name (e.g. "fable-5-1") and the session folder is only a container.
    A run folder directly under root (<root>/<run>/) is also accepted, with its own name as id.
    """
    if not root.is_dir():
        return {}
    runs = {}
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        if _is_run(d):
            runs[d.name] = d
        else:
            sessions = [s for s in sorted(d.iterdir()) if _is_run(s)]
            if sessions:
                runs[d.name] = sessions[0]  # one session per skill set
    return runs


def find_runs(root: Path) -> list[Path]:
    return list(run_paths(root).values())


def run_ids(root: Path) -> set[str]:
    """Run ids under `root` (skill-set folder names), used to check ids sent from the browser."""
    return set(run_paths(root))


def run_path(root: Path, run_id: str) -> Path | None:
    """The run folder for an id, or None if it is not a run under `root`."""
    return run_paths(root).get(run_id)


def combined_verdict(*results: dict | None) -> str | None:
    """FAIL if any check failed, PASS if all present checks passed, None if none ran."""
    verdicts = [r.get("verdict") for r in results if r and r.get("verdict")]
    if not verdicts:
        return None
    return "FAIL" if "FAIL" in verdicts else ("PASS" if all(v == "PASS" for v in verdicts) else verdicts[0])


def load_run(run: Path, root: Path | None = None) -> dict:
    """Everything shown for one run: the table row fields plus the detail used by the run modal."""
    meta = load_json(run / "meta.json") or {}
    log = load_json(run / "log_check.json") or {}
    judge = load_json(run / "verdict.json") or {}
    # Did the agent read another run's results? A rule check and an LLM judge, like log_check / verdict.
    other_check = load_json(run / "other_results_check.json")
    other_judge = load_json(run / "verdict.other_results.json")

    events, st = read_transcript(_transcript_path(run))
    subs = _subagent_logs(run)
    for f in subs:  # subagent tool calls and tokens count too
        sub_events, sub_st = read_transcript(f)
        st["tools"] += sub_st["tools"]
        st["has_usage"] = st["has_usage"] or sub_st["has_usage"]
        for k in st["tokens"]:
            st["tokens"][k] += sub_st["tokens"][k]
        events.append(("text", f"── subagent log {f.name} ──"))
        events.extend(sub_events)

    expect = meta.get("expect") if meta.get("expect") in ("PASS", "FAIL") else None
    log_v, judge_v = log.get("verdict"), judge.get("verdict")
    out_cls, out_text = outcome(expect, log_v, judge_v)
    judge_warn = [str(w) for w in judge["warnings"]] if isinstance(judge.get("warnings"), list) else []
    skills = _skills(judge, meta)
    # Nested layout: the skill set is the folder above the session (verdict/meta often don't say).
    skill_folder = run.parent.name if root is not None and run.parent != root else None
    if not skills and skill_folder:
        name = SKILL_NAMES.get(skill_folder.lower(), skill_folder)
        skills = [] if name == "None" else [name]
    session_models = sorted(st["model"])
    judged = parse_ts(judge.get("judged_at"))
    # Tool calls, turns, tokens and the cost estimate come from modules/cost_eval/cost.py.
    decisions = load_json(run / "decisions.json")
    cost_eval = evaluate_logs([_transcript_path(run), *subs])
    cost_raw = cost_eval["raw"] if cost_eval else None
    has_usage = bool(cost_raw and cost_raw["tokens_by_model"])  # no usage in the log -> "—", not 0 / $0.00
    estimate = cost_eval["estimated_cost"] if has_usage else None

    return {
        # --- table row ---
        "Run": skill_folder or run.name,  # the skill-set folder name (one session per skill set)
        "Skill set": skill_folder or "",
        "Dataset": meta.get("dataset") or meta.get("task") or "?",
        "Model": judge.get("model") or meta.get("model") or ", ".join(session_models) or "?",
        "Skills": ", ".join(skills) if skills else "None",
        "Judged": fmt_dt(judged),
        "judged_iso": judged.isoformat() if judged else None,
        "Mode": meta.get("mode", "?"),
        "Expect": expect,
        "Batch": meta.get("batch") or "",
        "Outcome": out_text,
        "outcome_class": out_cls,
        "Log check": log_v,
        "log_warnings": len(log.get("warnings", [])),
        "Judge": judge_v,
        "judge_warnings": len(judge_warn),
        "Other results": combined_verdict(other_check, other_judge),
        "other_warnings": len((other_check or {}).get("warnings", [])) + len((other_judge or {}).get("warnings", []) or []),
        "Tool calls": cost_raw["tool_calls"] if cost_raw else st["tools"],
        "Turns": cost_raw["turns"] if cost_raw else st["turns"],
        "Prompts": st["prompts"],
        "Tokens": cost_raw["total_tokens"] if has_usage else None,
        "est_cost": estimate["total_usd"] if estimate else None,
        "has_decisions": decisions is not None,
        "has_results": has_results(run),  # umap_integrated.parquet + metadata.parquet in the run folder
        "Cost": st["cost"],
        "Time": st["secs"],
        "Analysis began": fmt_dt(st["start"]),
        "Analysis finished": fmt_dt(st["end"]),
        # --- detail ---
        "detail": {
            "log": log,
            "judge": judge,
            "judge_warnings": judge_warn,
            "other_check": other_check,
            "other_judge": other_judge,
            "session_models": session_models,
            "tokens": st["tokens"] if st["has_usage"] else None,
            "n_durations": st["n_durations"],
            "n_subagent_logs": len(subs),
            "has_transcript": _transcript_path(run) is not None,
            "cost_eval": cost_eval,
            # Major decisions, written from the transcript into decisions.json (optional).
            "decisions": decisions,
        },
        "events": events,
    }


def load_runs(eval_dir: Path) -> list[dict]:
    """One entry per run folder in eval_dir (sorted by name); [] if the folder does not exist."""
    if not eval_dir.is_dir():
        return []
    return [load_run(p, eval_dir) for p in find_runs(eval_dir)]


def table_rows(runs: list[dict]) -> list[dict]:
    """Grid rows: each run without its detail and transcript."""
    return [{k: v for k, v in r.items() if k not in ("detail", "events")} for r in runs]
