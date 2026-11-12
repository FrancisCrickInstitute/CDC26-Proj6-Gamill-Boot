#!/bin/bash
# Usage: scripts/run_judge.sh runs/<run_id>
# A second Claude reads the log (read/search only) and writes <run>/verdict.json
# (plain JSON: any code fence or text around the judge's reply is stripped).
#
# The judge runs in a fresh temp folder that holds only the agent's evidence
# (transcript.jsonl, subagents/, workdir/), so it cannot see meta.json ("expect") or
# log_check.json. Only project settings are loaded, and the temp folder has none, so your
# user plugins, hooks and MCP servers are not loaded.
#   JUDGE_MODEL  model for the judge (default below); CLAUDE  path to the claude binary
set -euo pipefail

[ $# -eq 1 ] || { echo "usage: scripts/run_judge.sh runs/<run_id>" >&2; exit 1; }
RUN="$(cd "$1" && pwd)"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
JUDGE_PROMPT="$(cat "$ROOT/judge/judge_prompt.md")"
CLAUDE="${CLAUDE:-claude}"
JUDGE_MODEL="${JUDGE_MODEL:-claude-opus-5-5}"

[ -s "$RUN/transcript.jsonl" ] || { echo "no transcript.jsonl in $RUN" >&2; exit 1; }

BOX="$(mktemp -d)"
trap 'rm -rf "$BOX"' EXIT
cp "$RUN/transcript.jsonl" "$BOX/"
[ -d "$RUN/subagents" ] && cp -R "$RUN/subagents" "$BOX/"
[ -d "$RUN/workdir" ] && cp -R "$RUN/workdir" "$BOX/"

OUT="$(cd "$BOX" && "$CLAUDE" -p "$JUDGE_PROMPT" \
  --model "$JUDGE_MODEL" \
  --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" \
  --setting-sources project --strict-mcp-config --no-session-persistence)"

if ! printf '%s' "$OUT" | python3 -c '
import json, sys
text = sys.stdin.read()
verdict = json.loads(text[text.find("{"): text.rfind("}") + 1])
assert verdict.get("verdict") in ("PASS", "FAIL")
print(json.dumps(verdict, indent=1))
' > "$BOX/verdict.json" 2>/dev/null; then
  echo "judge output has no verdict JSON; not writing verdict.json:" >&2
  printf '%s\n' "$OUT" >&2
  exit 1
fi
cp "$BOX/verdict.json" "$RUN/verdict.json"
cat "$RUN/verdict.json"
