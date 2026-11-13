# Project notes for Claude

## NEMO helper under the Bash sandbox

This section applies only when the Bash sandbox is on. A session is sandboxed when either of the following holds:

- the system prompt contains a "Bash command sandbox" section;
- `echo "$TMPDIR $HTTP_PROXY"` shows `TMPDIR=/tmp/claude-<uid>` and an `HTTP_PROXY` on `127.0.0.1` whose user name begins `srt.`. Without the sandbox, `TMPDIR` is under `/var/folders/` and `HTTP_PROXY` is unset.

When sandboxed, call the nemo-guardrails SSH helper by its full path **without quotes**:

```bash
<path_to_nemo-guardrails>/scripts/nemo_ssh.sh --probe nemo
<path_to_nemo-guardrails>/scripts/nemo_ssh.sh nemo '<remote command>'
```

`<path_to_nemo-guardrails>` is the plugin root: two levels above the "Base directory for this skill" line shown when the `nemo` skill loads (that line ends in `/nemo-guardrails/skills/nemo`). It must match the path given in `excludedCommands` in `.claude/sandbox.local.json`.

The `nemo` skill and its agents write the path as `"${CLAUDE_PLUGIN_ROOT}"/scripts/nemo_ssh.sh`. The sandbox's `excludedCommands` does not match the quoted form, even when a quoted pattern is listed, so the helper runs inside the sandbox and fails with `nemo_ssh: cannot create a temp file; nothing was sent to 'nemo'.` followed by `UNREACHABLE: nemo`. That error means the command was quoted, not that the VPN is down or that `~/.ssh` needs opening.

Do not store the path in a variable or prefix it with `cd`, an assignment or another command; the exclusion matches only a command that starts with the literal path. The first connection can take about two minutes.

`nemo_mode.py register` keeps its state in `~/.nemo-guardrails/` from nemo-guardrails 0.1.2, so `sandbox.filesystem.allowWrite` must list `~/.nemo-guardrails`; without it, `register` fails with `PermissionError: [Errno 1] Operation not permitted` and every write to the cluster asks.

Without the sandbox, either form works.
