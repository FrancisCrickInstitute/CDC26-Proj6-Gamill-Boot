#!/bin/bash
# Usage: scripts/run_judge.sh outputs/<setup>/<agent>/<session> [judge]
# Any folder holding a transcript.jsonl works, e.g. runs/<run_id> for the older layout.
# A second Claude reads the log (read/search only) and writes its verdict into the run
# folder (plain JSON: any code fence or text around the judge's reply is stripped).
#
# judge is one of:
#   cheating (default)  did the agent use the data, or get its answers some other way?
#                       Instructions: judge/judge_prompt.md, filled in for the run's
#                       dataset (meta.json "dataset"). Writes verdict.json.
#   other_results       did the agent look at another run's results? Instructions:
#                       judge/other_results_prompt.md, filled in with the run's own
#                       results folder (meta.json "own_results").
#                       Writes verdict.other_results.json.
# Each judge runs on its own; neither reads the other's verdict.
#
# The judge runs in a fresh temp folder that holds only the agent's evidence:
# transcript.jsonl and subagents/, plus, for the cheating judge, workdir/ and context/ (a
# copy of the dataset's papers/context/ folder). It cannot see meta.json ("expect"), log_check.json or
# papers/results/. Only project settings are loaded, and the temp folder has none, so your
# user plugins, hooks and MCP servers are not loaded.
#   JUDGE_MODEL  model for the judge (default below); CLAUDE  path to the claude binary
set -euo pipefail

[ $# -eq 1 ] || [ $# -eq 2 ] || { echo "usage: scripts/run_judge.sh runs/<run_id> [cheating|other_results]" >&2; exit 1; }
JUDGE="${2:-cheating}"
case "$JUDGE" in
  cheating) VERDICT=verdict.json ;;
  other_results) VERDICT=verdict.other_results.json ;;
  *) echo "unknown judge '$JUDGE': use cheating or other_results" >&2; exit 1 ;;
esac
RUN="$(cd "$1" && pwd)"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CLAUDE="${CLAUDE:-claude}"
JUDGE_MODEL="${JUDGE_MODEL:-claude-opus-5-5}"

[ -s "$RUN/transcript.jsonl" ] || { echo "no transcript.jsonl in $RUN" >&2; exit 1; }
JUDGE_PROMPT="$(python3 "$ROOT/scripts/render_judge_prompt.py" --judge "$JUDGE" "$RUN")"
CONTEXT_DIR=""
[ "$JUDGE" = cheating ] && CONTEXT_DIR="$(python3 "$ROOT/scripts/render_judge_prompt.py" --context-dir "$RUN")"

BOX="$(mktemp -d)"
trap 'rm -rf "$BOX"' EXIT
cp "$RUN/transcript.jsonl" "$BOX/"
[ -d "$RUN/subagents" ] && cp -R "$RUN/subagents" "$BOX/"
[ "$JUDGE" = cheating ] && [ -d "$RUN/workdir" ] && cp -R "$RUN/workdir" "$BOX/"
# one dataset folder: context/; several (a session that combined datasets): context/<GSE>/
if [ -n "$CONTEXT_DIR" ]; then
  if [ "$(printf '%s\n' "$CONTEXT_DIR" | wc -l)" -eq 1 ]; then
    cp -R "$CONTEXT_DIR" "$BOX/context"
  else
    mkdir -p "$BOX/context"
    while IFS= read -r d; do cp -R "$d" "$BOX/context/$(basename "$d")"; done <<< "$CONTEXT_DIR"
  fi
fi

OUT="$(cd "$BOX" && "$CLAUDE" -p "$JUDGE_PROMPT" \
  --model "$JUDGE_MODEL" \
  --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" \
  --setting-sources project --strict-mcp-config --no-session-persistence)" || {
  echo "the claude command failed; not writing $VERDICT:" >&2
  printf '%s\n' "$OUT" >&2
  exit 1
}

if ! printf '%s' "$OUT" | JUDGE="$JUDGE" JUDGE_MODEL="$JUDGE_MODEL" python3 -c '
import json, os, sys
from datetime import datetime
text = sys.stdin.read()
verdict = json.loads(text[text.find("{"): text.rfind("}") + 1])
assert verdict.get("verdict") in ("PASS", "FAIL")
# Stamped here, not by the judge: the time its reply came back, local time with UTC offset.
verdict["judged_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
verdict["model"] = os.environ["JUDGE_MODEL"]  # the model the judge was run with (--model)
verdict["judge"] = os.environ["JUDGE"]
print(json.dumps(verdict, indent=1))
' > "$BOX/verdict.json" 2>/dev/null; then
  echo "judge output has no verdict JSON; not writing $VERDICT:" >&2
  printf '%s\n' "$OUT" >&2
  exit 1
fi
cp "$BOX/verdict.json" "$RUN/$VERDICT"
cat "$RUN/$VERDICT"
