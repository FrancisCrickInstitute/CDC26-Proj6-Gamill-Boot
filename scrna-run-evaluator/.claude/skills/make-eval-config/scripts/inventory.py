#!/usr/bin/env python3
"""Inventory of a run folder, for writing an evaluation config.

    python inventory.py RUN_FOLDER --out DIR

Prints what the evaluator can see in the run: documents, tables (rows, columns, column sums),
totals shared by several tables, constants assigned in the scripts, job logs and env files.
Writes into DIR:

    report.txt, decision_log.txt, actions_log.txt   the documents as the checks read them
    inventory.json                                  the full inventory (nothing truncated)

Write DIR outside the repository: the texts hold cluster paths and usernames.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _repo import documents, load  # noqa: E402

CONSTANT = re.compile(r"^\s*([A-Z][A-Z0-9_]+)\s*(?:=|<-)\s*([^#\n]*\d[^#\n]*?)\s*(?:#.*)?$")
MAX_COLS_SHOWN = 14
CONTEXT_NAME = re.compile(r"[\w.-]*(?:background|readme)[\w-]*\.(?:md|txt|rst)\b|\bREADME\b", re.IGNORECASE)
READ_CMD = re.compile(r"\b(?:cat|head|tail|less|more|sed|awk)\b")


def number(cell):
    t = str(cell).strip().replace(",", "")
    try:
        return int(t)
    except ValueError:
        return float(t)


def table_record(table) -> dict:
    try:
        rows, columns = table.rows, list(table.columns)
    except Exception as e:  # a malformed table should not stop the inventory
        return {"error": f"{type(e).__name__}: {e}"}
    sums = {}
    for col in columns:
        cells = [r.get(col) for r in rows if r.get(col) not in (None, "")]
        if not cells:
            continue
        try:
            total = sum(number(c) for c in cells)
        except ValueError:
            continue
        sums[col] = round(total, 6) if isinstance(total, float) else total
    rec = {"rows": len(rows), "columns": columns, "sums": sums}
    if len(sums) > 1:
        # the total over every numeric column but the first: what {"columns": "*", "exclude": key} gives
        rest = [v for c, v in sums.items() if c != columns[0]]
        if rest:
            total = sum(rest)
            rec["sum_all_but_first_column"] = round(total, 6) if isinstance(total, float) else total
    return rec


def script_constants(scripts: dict) -> list[dict]:
    found = []
    for rel, text in sorted(scripts.items()):
        for lineno, line in enumerate(text.splitlines(), 1):
            m = CONSTANT.match(line)
            if m and len(m.group(2)) <= 80:
                found.append({"file": rel, "line": lineno, "name": m.group(1), "value": m.group(2)})
    return found


def shared_totals(tables: dict) -> list[dict]:
    """Totals over 100 that two or more tables agree on: candidates for a sum_equal relation."""
    seen = defaultdict(list)
    for rel, rec in tables.items():
        for col, value in (rec.get("sums") or {}).items():
            seen[value].append(f"{rel} :: {col}")
        if "sum_all_but_first_column" in rec:
            seen[rec["sum_all_but_first_column"]].append(f"{rel} :: * (all but {rec['columns'][0]})")
    out = []
    for value, where in seen.items():
        if isinstance(value, int) and value > 100 and len({w.split(" :: ")[0] for w in where}) > 1:
            out.append({"total": value, "where": sorted(set(where))})
    return sorted(out, key=lambda r: -r["total"])


def transcript_record(bundle, out: Path) -> dict | None:
    """Task prompt and later user messages, parsed with the evaluator's own transcript parser
    (the same one that decides what the judge is told the task was)."""
    if bundle.transcript_path is None:
        return None
    from scrna_eval.self_checks.trace import load_trace

    try:
        tr = load_trace(bundle)
    except Exception as e:  # noqa: BLE001 - a broken transcript should not stop the inventory
        return {"file": str(bundle.transcript_path), "error": f"{type(e).__name__}: {e}"}
    rec = {"file": str(bundle.transcript_path), "n_transcripts": len(bundle.transcripts),
           "task_prompt_found": bool(tr.task_prompt), "n_tool_calls": len(tr.task_calls),
           "n_jobs_submitted": len(tr.jobs_submitted())}
    if tr.task_prompt:
        rec["task_prompt_file"] = str(out / "task_prompt.txt")
        Path(rec["task_prompt_file"]).write_text(tr.task_prompt, encoding="utf-8")
    later = [p["text"] for p in tr.prompts
             if tr.task_record is not None and p["record"] > tr.task_record]
    rec["n_later_user_messages"] = len(later)
    if later:
        rec["later_user_messages_file"] = str(out / "later_user_messages.txt")
        Path(rec["later_user_messages_file"]).write_text(
            "\n\n----- next message -----\n\n".join(later), encoding="utf-8")

    # Task context the agent was pointed at (background.md, the data readme, the env README):
    # the output of the agent's own reads of those files, saved so the paper's identity, the
    # dataset's files and its metadata columns can be taken from what the agent was given.
    rec["context_reads"] = []
    ctx_dir = out / "context"
    for c in tr.task_calls:
        target = str(c.input.get("file_path", "")) if c.name == "Read" else c.command()
        if not CONTEXT_NAME.search(target) or not c.result or c.is_error:
            continue
        if c.name == "Bash" and not READ_CMD.search(target):
            continue
        ctx_dir.mkdir(exist_ok=True)
        path = ctx_dir / f"call_{c.i:04d}_{c.name}.txt"
        path.write_text(f"# {c.name}: {' '.join(target.split())[:2000]}\n\n{c.result}", encoding="utf-8")
        rec["context_reads"].append({"call": c.i, "tool": c.name, "file": str(path),
                                     "names": sorted(set(m.group(0) for m in CONTEXT_NAME.finditer(target)))})
    return rec


def clip(items, n=MAX_COLS_SHOWN):
    items = list(items)
    return ", ".join(map(str, items[:n])) + (f", ... (+{len(items) - n})" if len(items) > n else "")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run", help="run folder")
    ap.add_argument("--out", help="directory for the text copies and inventory.json (default: a new temp dir)")
    ap.add_argument("--layout", choices=["v1", "v2"], help="default: detected from the folder")
    ap.add_argument("--repo", help="evaluator repository (default: found from this script or the cwd)")
    args = ap.parse_args()

    _, b = load(args.run, args.repo, args.layout)
    out = Path(args.out) if args.out else Path(tempfile.mkdtemp(prefix="eval_inventory_"))
    out.mkdir(parents=True, exist_ok=True)

    docs = documents(b)
    doc_files = {}
    for key, text in docs.items():
        doc_files[key] = str(out / f"{key}.txt")
        Path(doc_files[key]).write_text(text, encoding="utf-8")

    tables = {rel: table_record(t) for rel, t in sorted(b.tables.items())}
    large = {rel: rec for rel, rec in sorted(b.large_tables.items()) if not rec.get("restricted")}
    restricted = {rel: rec.get("bytes") for rel, rec in sorted(b.large_tables.items()) if rec.get("restricted")}
    restricted.update({s["path"]: s.get("bytes") for s in b.skipped_files
                       if "restricted" in str(s.get("reason", "")).lower()})
    logs = defaultdict(list)
    for j in b.job_logs:
        logs[j["script"]].append(j["job_id"])
    constants = script_constants(b.code_scripts)
    shared = shared_totals(tables)
    env = sorted(k for k, v in b.env.items() if isinstance(v, dict) and v.get("present"))
    trans = transcript_record(b, out)

    inv = {"transcript_info": trans,"run": str(b.root), "layout": b.layout.get("name"),
           "report": b.report_md_name if b.report_text else None,
           "documents": {k: b.document_name(k) for k in b.documents},
           "transcript": bool(b.transcript_path), "manifest": b.manifest is not None,
           "task_prompt_md": b.exists("task_prompt.md"),
           "tables": tables, "large_tables": large, "restricted_tables": restricted,
           "shared_totals": shared, "scripts": sorted(b.scripts), "code_scripts": sorted(b.code_scripts),
           "script_constants": constants, "job_logs": dict(sorted(logs.items())), "env": env,
           "n_figures": len(b.figures), "n_objects": len(b.objects),
           "skipped_files": b.skipped_files, "text_copies": doc_files}
    (out / "inventory.json").write_text(json.dumps(inv, indent=1, default=str), encoding="utf-8")

    p = print
    p(f"run: {b.root}\nlayout: {inv['layout']}")
    p(f"write-up: {inv['report'] or 'ABSENT'}   documents: "
      f"{', '.join(f'{k} ({v})' for k, v in inv['documents'].items()) or 'none'}")
    p(f"transcript (logs/*.jsonl): {'yes' if inv['transcript'] else 'no'}   "
      f"task_prompt.md: {'yes' if inv['task_prompt_md'] else 'no'}   "
      f"results_manifest.json: {'yes' if inv['manifest'] else 'no'}")
    p(f"figures: {inv['n_figures']}   objects: {inv['n_objects']}   env files: {', '.join(env) or 'none'}")

    p("\n== transcript ==")
    if trans is None:
        p("NONE: no logs/*.jsonl. The task prompt must come from task_prompt.md or the user, and the "
          "transcript-only rules will be not_assessed.")
    elif "error" in trans:
        p(f"{trans['file']}: UNPARSEABLE ({trans['error']})")
    else:
        p(f"file: {trans['file']}")
        if trans["n_transcripts"] > 1:
            p(f"WARNING: {trans['n_transcripts']} transcripts in logs/; the evaluator parses only this "
              "first one (sorted by name). Merge or keep the main session first.")
        p(f"task prompt: {'found -> ' + trans['task_prompt_file'] if trans['task_prompt_found'] else 'NOT FOUND'}")
        p(f"tool calls after the prompt: {trans['n_tool_calls']}   jobs submitted: {trans['n_jobs_submitted']}")
        if trans["n_later_user_messages"]:
            p(f"later user messages: {trans['n_later_user_messages']} -> {trans['later_user_messages_file']} "
              "(may change the scope)")
        for r in trans["context_reads"]:
            p(f"context read by the agent (call {r['call']}, {', '.join(r['names'])}) -> {r['file']}")
        if not trans["context_reads"]:
            p("context read by the agent: none found (no read of a background or readme file)")

    p(f"\n== tables read ({len(tables)}) ==")
    for rel, rec in tables.items():
        if "error" in rec:
            p(f"{rel}: UNREADABLE ({rec['error']})")
            continue
        p(f"{rel}  [{rec['rows']} rows]  {clip(rec['columns'])}")
        if rec["sums"]:
            p("    sums: " + clip(f"{c}={v}" for c, v in rec["sums"].items()))
    if large:
        p(f"\n== large tables ({len(large)}): header only; a check reads one only if the config names it ==")
        for rel, rec in large.items():
            p(f"{rel}  [{rec.get('bytes')} bytes]  {clip(rec.get('header') or [])}")
    if restricted:
        p(f"\n== restricted tables ({len(restricted)}): never read; do not name them in the config ==")
        for rel, size in restricted.items():
            p(f"{rel}  [{size} bytes]")

    if shared:
        p("\n== totals shared by several tables (candidates for tables_agree / sum_equal) ==")
        for rec in shared[:25]:
            p(f"{rec['total']}:")
            for w in rec["where"][:8]:
                p(f"    {w}")

    p(f"\n== scripts ({len(inv['scripts'])}) ==")
    p(clip(inv["scripts"], 60))
    if constants:
        p("\n== constants assigned in scripts (candidates for code_matches_params) ==")
        for c in constants:
            p(f"{c['file']}:{c['line']}  {c['name']} = {c['value']}")

    p(f"\n== job logs ({len(b.job_logs)}) by script ==")
    for script, ids in sorted(logs.items()):
        p(f"{script}: {', '.join(ids)}")

    p("\n== written ==")
    for key, path in doc_files.items():
        p(f"{key}: {path}")
    p(f"inventory: {out / 'inventory.json'}")


if __name__ == "__main__":
    main()
