#!/usr/bin/env python3
"""Archive every agent brief and user request from an OpenCode session, verbatim.

Reads the local OpenCode database read-only and writes:
  docs/prompts/dispatched/NNNN-<slug>.md   one file per sub-agent call
  docs/handbacks/NNNN-<slug>.md            each sub-agent's final message, as received
  docs/context/user-requests.md            the user's messages, in order

Usage: python3 tools/archive_prompts.py [SESSION_ID]
"""
from __future__ import annotations

import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = Path.home() / ".local/share/opencode/opencode.db"
DEFAULT_SESSION = "ses_e2fcd48cbffePcRb3ZwQo0Jd83"


def stamp(ms: int | None) -> str:
    if not ms:
        return "unknown"
    return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "agent"


def main() -> int:
    session = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SESSION
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    rows = con.execute(
        "select seq, type, time_created, data from session_message "
        "where session_id=? order by seq",
        (session,),
    ).fetchall()

    out_dir = ROOT / "docs/prompts/dispatched"
    out_dir.mkdir(parents=True, exist_ok=True)
    back_dir = ROOT / "docs/handbacks"
    back_dir.mkdir(parents=True, exist_ok=True)
    requests: list[str] = []
    n = 0
    handbacks = 0
    for seq, kind, created, raw in rows:
        data = json.loads(raw)
        if kind == "user" and not data.get("metadata"):
            text = (data.get("text") or "").strip()
            if text:
                requests.append(f"## {stamp(created)} (message {seq})\n\n{text}\n")
        meta = data.get("metadata") or {}
        if kind == "synthetic" and meta.get("source") == "subagent":
            handbacks += 1
            name = f"{seq:04d}-{slug(data.get('description', ''))}.md"
            header = [
                "---",
                f"session: {session}",
                f"message: {seq}",
                f"received: {stamp(created)}",
                f"agent_session: {meta.get('childID', '')}",
                f"state: {meta.get('state', '')}",
                f"description: {data.get('description', '')}",
                "---",
                "",
            ]
            (back_dir / name).write_text("\n".join(header) + (data.get("text") or "").rstrip() + "\n")
        if kind != "assistant":
            continue
        for part in data.get("content", []):
            if part.get("type") != "tool" or part.get("name") != "subagent":
                continue
            args = part.get("state", {}).get("input", {})
            prompt = args.get("prompt")
            if not prompt:
                continue
            n += 1
            name = f"{seq:04d}-{slug(args.get('description', ''))}.md"
            header = [
                "---",
                f"session: {session}",
                f"message: {seq}",
                f"dispatched: {stamp(created)}",
                f"agent: {args.get('agent', '')}",
                f"description: {args.get('description', '')}",
                f"background: {args.get('background', False)}",
                f"follow_up_to: {args.get('sessionID', '')}",
                "---",
                "",
            ]
            (out_dir / name).write_text("\n".join(header) + prompt.rstrip() + "\n")

    ctx = ROOT / "docs/context"
    ctx.mkdir(parents=True, exist_ok=True)
    (ctx / "user-requests.md").write_text(
        "# What Mrinal asked for, verbatim\n\n"
        f"Extracted from OpenCode session `{session}`. Several messages were dictated,\n"
        "so the wording is as spoken.\n\n" + "\n".join(requests)
    )
    print(
        f"{n} agent briefs, {handbacks} agent hand-backs, {len(requests)} user messages "
        f"archived under {ROOT / 'docs'}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
