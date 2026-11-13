#!/usr/bin/env python3
"""Archive the Track B session's agent briefs, hand-backs and user requests, verbatim.

The Track B session is a fork of the original session. A fork carries a copy of the
messages before the fork, which `archive_prompts.py` already archives from the original
session, so only messages created after the fork are written here:

  docs/prompts/track-b/dispatched/NNNN-<slug>.md   one file per sub-agent call
  docs/handbacks/track-b/NNNN-<slug>.md            each sub-agent's final message
  docs/context/user-requests-track-b.md            the user's messages, in order

Usage: python3 tools/archive_track_b.py
"""
from __future__ import annotations

import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = Path.home() / ".local/share/opencode/opencode.db"
SESSION = "ses_e2b4ad9c0ffeo78KXCtS1fu0lm"


def stamp(ms: int | None) -> str:
    if not ms:
        return "unknown"
    return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "agent"


def main() -> int:
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    (forked_at,) = con.execute(
        "select time_created from session_v2 where id=?", (SESSION,)
    ).fetchone()
    rows = con.execute(
        "select seq, type, time_created, data from session_message "
        "where session_id=? and time_created>=? order by seq",
        (SESSION, forked_at),
    ).fetchall()

    briefs = ROOT / "docs/prompts/track-b/dispatched"
    backs = ROOT / "docs/handbacks/track-b"
    briefs.mkdir(parents=True, exist_ok=True)
    backs.mkdir(parents=True, exist_ok=True)
    requests: list[str] = []
    n_briefs = n_backs = 0
    for seq, kind, created, raw in rows:
        data = json.loads(raw)
        meta = data.get("metadata") or {}
        if kind == "user" and not meta:
            text = (data.get("text") or "").strip()
            if text:
                requests.append(f"## {stamp(created)} (message {seq})\n\n{text}\n")
        if kind == "synthetic" and meta.get("source") == "subagent":
            n_backs += 1
            head = [
                "---",
                f"session: {SESSION}",
                f"message: {seq}",
                f"received: {stamp(created)}",
                f"agent_session: {meta.get('childID', '')}",
                f"state: {meta.get('state', '')}",
                f"description: {data.get('description', '')}",
                "---",
                "",
            ]
            name = f"{seq:04d}-{slug(data.get('description', ''))}.md"
            (backs / name).write_text("\n".join(head) + (data.get("text") or "").rstrip() + "\n")
        if kind != "assistant":
            continue
        for part in data.get("content", []):
            if part.get("type") != "tool" or part.get("name") != "subagent":
                continue
            # While a call is still streaming, its input can be a partial JSON string; skip it until complete.
            args = (part.get("state") or {}).get("input") or {}
            if not isinstance(args, dict) or not args.get("prompt"):
                continue
            n_briefs += 1
            head = [
                "---",
                f"session: {SESSION}",
                f"message: {seq}",
                f"dispatched: {stamp(created)}",
                f"agent: {args.get('agent', '')}",
                f"description: {args.get('description', '')}",
                f"background: {args.get('background', False)}",
                f"follow_up_to: {args.get('sessionID', '')}",
                "---",
                "",
            ]
            name = f"{seq:04d}-{slug(args.get('description', ''))}.md"
            (briefs / name).write_text("\n".join(head) + args["prompt"].rstrip() + "\n")

    (ROOT / "docs/context/user-requests-track-b.md").write_text(
        "# What Mrinal asked for in the Track B session, verbatim\n\n"
        f"Session `{SESSION}`, messages after the fork. Several were dictated, so the\n"
        "wording is as spoken.\n\n" + "\n".join(requests)
    )
    print(f"{n_briefs} briefs, {n_backs} hand-backs, {len(requests)} user messages archived")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
