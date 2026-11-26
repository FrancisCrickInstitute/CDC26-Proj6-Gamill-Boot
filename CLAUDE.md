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

## Writing files on NEMO through the helper

- Under the sandbox, a helper call must be only the helper path, the host and one single-quoted
  remote command. `2>&1` after it is accepted. Each of the following makes the helper run inside
  the sandbox and fail with `nemo_ssh: cannot create a temp file; nothing was sent to 'nemo'.`
  (tested 2026-11-11 with `claude --settings restricted_settings.test.json`):
  - a local `$(...)` substitution in the remote command;
  - a local pipe (`| head`), output redirect (`> file`) or input redirect (`< file`);
  - a local heredoc after the remote command (`nemo 'cat > f' <<'EOF'`);
  - a `cd ... &&` prefix, or the helper path in quotes.
- Put file content inside the remote command, as a heredoc that the cluster shell reads. Newlines,
  `;`, `&&`, pipes, `$VAR` and double quotes inside the single-quoted remote command are accepted.
  Write a single quote in the content as `'\''`. Use the `<<"EOF"` delimiter form: the guard does
  not recognise `<<\EOF` until the plugin includes nemo_guardrails_plugin#4.

  ```bash
  <path_to_nemo-guardrails>/scripts/nemo_ssh.sh nemo 'mkdir -p /nemo/.../code && cat > /nemo/.../code/pyproject.toml <<"EOF"
  [project]
  name = "example"
  EOF'
  ```
- Filter or redirect output inside the remote command (`nemo 'ls /nemo/x | head -5'`), not locally.
- Write remote paths in full, or `cd <registered dir> &&` and use relative paths. The guard
  compares paths as written, so a path that depends on a variable counts as outside the analysis
  dir and asks. From the plugin version that includes
  [nemo_guardrails_plugin#4](https://github.com/FrancisCrickInstitute/nemo_guardrails_plugin/pull/4),
  one form of variable resolves: set once, to a literal absolute path, as a plain assignment at the
  start of the remote command (`A=/nemo/.../work; mkdir -p $A/out`).
- Use the `/nemo/...` spelling that was registered with `nemo_mode.py register`, never `/camp/...`
  or `~`.
- Under the sandbox, do not use `scp`, `rsync` or plain `ssh` to reach NEMO. Only the helper is
  excluded from the sandbox, so the others cannot read `~/.ssh`.
