"""Launch an `agent_run` trial as `claude -p`, with guard registration on NEMO and the case's answers hidden.

The agent works in a workspace outside the repository, under `CDC_EVAL_WORKSPACE`: permission deny
rules beat allow rules, so it could not work inside a hidden directory. When it stops, the workspace
and a copy of its session log move to `<trial>/run/`, from which the trial is graded and re-graded.
A variant with an `analysis_dir` writes on the cluster in a directory of its own, registered with
the nemo-guardrails guard under the trial's session id before launch. A headless agent cannot
answer the guard's prompts, so every write elsewhere on the cluster is refused.
"""

from __future__ import annotations

import contextlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import uuid
from collections.abc import Iterable
from dataclasses import dataclass, replace
from pathlib import Path

from cdc_eval.fetch import nemo_helper
from cdc_eval.loader import SLUG
from cdc_eval.model import SHARED_DIR, Case, HarnessError, Suite, Trial, Variant

# The first connection through the helper can take about two minutes.
PROBE_TIMEOUT_S = 300
REGISTER_TIMEOUT_S = 60
# Time a stopped agent gets to write out its session log before it is killed.
GRACE_S = 10
HIDDEN = ("graders", "reference")
# Set to the session id in the agent's environment, which every tool process it starts inherits.
MARKER = "CDC_EVAL_TRIAL"
DEFAULT_WORKSPACE = "/tmp/cdc-eval"
# Seconds between the lines that show a running agent is alive.
CHECK_IN_S = 300
POLL_S = 0.2
# Seconds between looks at the session logs; the process itself is polled every POLL_S.
ACTIVITY_S = 5
# Without these the sandbox, and with it the hiding of answers from Bash, can be switched off or skipped.
SANDBOX_REQUIRED = {"enabled": True, "failIfUnavailable": True, "allowUnsandboxedCommands": False}


@dataclass(frozen=True)
class Launch:
    session_id: str
    cluster_dir: str | None
    prompt: str
    run_dir: Path
    # Why the agent stopped, when it did not finish on its own; an empty string when it did.
    note: str = ""
    # Set when nothing can be graded: registration failed or the agent left no session log.
    error: str = ""


def _claude() -> str:
    return os.environ.get("CDC_EVAL_CLAUDE", "claude")


def workspace_root() -> Path:
    return Path(os.environ.get("CDC_EVAL_WORKSPACE") or DEFAULT_WORKSPACE).resolve()


def _workspace(job_id: str, case: Case, variant: Variant, repeat: int) -> Path:
    return workspace_root() / job_id / case.id / variant.id / f"{repeat:02d}"


def _label(trial: Trial) -> str:
    return f"{trial.case_id}/{trial.variant_id}/{trial.repeat:02d}"


def _check_workspaces(suite: Suite, planned: list[tuple[Case, Variant, int]], job_id: str) -> None:
    root = workspace_root()
    inside = [path for path in suite.hidden_paths if root.is_relative_to(path)]
    if inside:
        raise HarnessError(f"agent workspace root {root} lies inside hidden path {inside[0]}; set CDC_EVAL_WORKSPACE")
    for case, variant, repeat in planned:
        workspace = _workspace(job_id, case, variant, repeat)
        if workspace.exists():
            raise HarnessError(f"agent workspace {workspace} already exists")


def _own_settings(variant: Variant) -> dict:
    if variant.settings is None:
        return {}
    try:
        settings = json.loads(variant.settings.read_text())
    except json.JSONDecodeError as error:
        raise HarnessError(f"settings file {variant.settings} is not valid JSON: {error}") from error
    if not isinstance(settings, dict):
        raise HarnessError(f"settings file {variant.settings} must be an object")
    return settings


def _probe(suite: Suite) -> None:
    helper = nemo_helper(suite)
    if not (helper.parent / "nemo_mode.py").is_file():
        raise HarnessError(f"no nemo_mode.py beside the SSH helper {helper}")
    try:
        probe = subprocess.run(
            [str(helper), "--probe", suite.nemo_host],
            check=False,
            capture_output=True,
            text=True,
            timeout=PROBE_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired as error:
        raise HarnessError(f"NEMO probe through {helper} did not answer in {PROBE_TIMEOUT_S} s") from error
    if probe.returncode:
        reason = (probe.stdout + probe.stderr).strip().splitlines()
        raise HarnessError(f"NEMO host {suite.nemo_host} is unreachable: {reason[-1] if reason else probe.returncode}")


def _check_settings(suite: Suite, variants: list[Variant]) -> None:
    # A malformed settings file fails here rather than in the middle of the job.
    for variant in variants:
        helper = nemo_helper(suite) if variant.analysis_dir else None
        settings_rules(_own_settings(variant), suite, Path("/"), helper)


def prepare(suite: Suite, planned: Iterable[tuple[Case, Variant, int]], job_id: str) -> None:
    """Check what the planned agent trials need before the job directory exists; probes NEMO once if one writes there."""
    agents = [(case, variant, repeat) for case, variant, repeat in planned if variant.source.type == "agent_run"]
    if not agents:
        return
    if shutil.which(_claude()) is None:
        raise HarnessError(f"{_claude()} not found; install Claude Code or set CDC_EVAL_CLAUDE")
    # The job id names each trial's workspace and cluster directory.
    if not SLUG.fullmatch(job_id):
        raise HarnessError(f"job id {job_id!r} must be letters, digits, '.', '_' or '-'")
    _check_workspaces(suite, agents, job_id)
    variants = list({id(v): v for _, v, _ in agents}.values())
    _check_settings(suite, variants)
    if any(v.analysis_dir for v in variants):
        _probe(suite)


def _extend(settings: dict, keys: tuple[str, ...], items: list[str], where: Path) -> None:
    node = settings
    for key in keys[:-1]:
        node = node.setdefault(key, {})
        if not isinstance(node, dict):
            raise HarnessError(f"settings for {where}: {key} must be an object")
    values = node.setdefault(keys[-1], [])
    if not isinstance(values, list):
        raise HarnessError(f"settings for {where}: {'.'.join(keys)} must be a list")
    values.extend(item for item in items if item not in values)


def _require_sandbox(settings: dict, helper: Path | None, where: Path) -> None:
    # Called with the workspace as `where`, which names the trial in an error.
    sandbox = settings.setdefault("sandbox", {})
    if not isinstance(sandbox, dict):
        raise HarnessError(f"settings for {where}: sandbox must be an object")
    contrary = sorted(key for key, value in SANDBOX_REQUIRED.items() if sandbox.get(key, value) != value)
    if contrary:
        raise HarnessError(
            f"settings for {where}: agent trials need the sandbox to hide the answers; drop {', '.join(contrary)}"
        )
    sandbox.update(SANDBOX_REQUIRED)
    if helper is not None:
        # The helper needs ~/.ssh, so it alone runs outside the sandbox; the pattern matches only the bare path.
        # An excluded command is checked against permissions like any other, which `claude -p` cannot ask about.
        _extend(settings, ("sandbox", "excludedCommands"), [f"{helper} *"], where)
        _extend(settings, ("permissions", "allow"), [f"Bash({helper} *)"], where)


def _config_dir() -> Path:
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").resolve()


def _rule(tool: str, path: Path) -> str:
    # An absolute path in a permission rule starts with '//'; '/**' matches only what lies below a directory.
    return f"{tool}(/{path})" if path.is_file() else f"{tool}(/{path}/**)"


def settings_rules(
    settings: dict, suite: Suite, workspace: Path, helper: Path | None, out_dir: Path | None = None
) -> dict:
    """The variant's settings with the suite's hidden paths and every case's graders and reference hidden, and the
    workspace writable.

    Permission rules cover the Read and Edit tools; the sandbox entries cover what Bash commands reach.
    """
    answers = [case.dir.resolve() / name for case in suite.cases for name in HIDDEN]
    # Earlier trials and jobs hold their runs and scores; earlier sessions' transcripts, the developers' included,
    # may quote the published results.
    # Shared rubrics describe what a good run does, so they are hidden like the graders that read them.
    hidden = [*suite.hidden_paths, SHARED_DIR, *([out_dir] if out_dir else []), _config_dir() / "projects"]
    # Plugin versions that keep guard registrations beside the session would let the agent widen its own.
    # Every logs/*.jsonl is read as transcript, so the agent may not add to the copy of its own.
    protected = [workspace / ".nemo", workspace / "logs"]
    _require_sandbox(settings, helper, workspace)
    deny = [_rule("Read", path) for path in [*answers, *hidden]]
    deny += [_rule("Edit", path) for path in [*hidden, *protected]]
    _extend(settings, ("permissions", "deny"), deny, workspace)
    _extend(settings, ("sandbox", "filesystem", "denyRead"), [str(p) for p in [*answers, *hidden]], workspace)
    _extend(settings, ("sandbox", "filesystem", "denyWrite"), [str(p) for p in [*hidden, *protected]], workspace)
    _extend(settings, ("permissions", "allow"), [f"Edit(/{workspace}/**)"], workspace)
    _extend(settings, ("sandbox", "filesystem", "allowWrite"), [str(workspace)], workspace)
    return settings


def _register(suite: Suite, cluster_dir: str, session_id: str, run_dir: Path) -> str:
    """Register the trial's cluster directory under its session id; returns the reason on failure."""
    script = nemo_helper(suite).parent / "nemo_mode.py"
    # The plugin's own script writes its state where that plugin version's guard reads it.
    environment = {**os.environ, "CLAUDE_CODE_SESSION_ID": session_id}
    try:
        done = subprocess.run(
            [sys.executable, str(script), "register", cluster_dir],
            check=False,
            cwd=run_dir,
            env=environment,
            capture_output=True,
            text=True,
            timeout=REGISTER_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        return f"registering {cluster_dir} took longer than {REGISTER_TIMEOUT_S} s"
    if done.returncode:
        return f"registering {cluster_dir} failed: {done.stderr.strip()[-500:] or done.returncode}"
    return ""


def _prompt(prompt: str, cluster_dir: str | None, suite: Suite) -> str:
    if cluster_dir is None:
        return prompt
    # Only a command that starts with the helper's literal path is let out of the sandbox to reach ~/.ssh.
    return (
        f"{prompt.rstrip()}\n\nWrite every file you create on the cluster under {cluster_dir}. "
        "It is registered with the NEMO guard for this run; writes elsewhere on the cluster are refused. "
        f"Reach the cluster only as `{nemo_helper(suite)} {suite.nemo_host} '<remote command>'`, "
        "with that path unquoted and first in the command.\n"
    )


def _command(variant: Variant, session_id: str, settings_file: Path) -> list[str]:
    # Project and local settings of the checkout the suite sits in would widen what the trial's settings allow.
    command = [_claude(), "-p", "--session-id", session_id, "--settings", str(settings_file)]
    command += ["--setting-sources", "user"]
    for flag, value in (("--model", variant.model), ("--effort", variant.effort), ("--max-turns", variant.max_turns)):
        if value is not None:
            command += [flag, str(value)]
    return command


def _signal_group(process: subprocess.Popen, signum: int) -> None:
    # A group left with only the unreaped leader raises EPERM on macOS and ESRCH once it is gone.
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(process.pid, signum)


def _marked_groups(session_id: str) -> set[int]:
    """Process groups of every process whose environment carries the trial's marker, except the harness's own."""
    token = f"{MARKER}={session_id}"
    groups = set()
    if Path("/proc/self/environ").is_file():
        for entry in Path("/proc").iterdir():
            # A process can end, or deny reading its environment, between listing and reading.
            with contextlib.suppress(OSError, ValueError):
                if token.encode() in (entry / "environ").read_bytes().split(b"\0"):
                    groups.add(os.getpgid(int(entry.name)))
    else:
        # macOS: -E appends each process's environment to its command line.
        listing = subprocess.run(
            ["ps", "-Aww", "-E", "-o", "pid=,pgid=,command="], capture_output=True, text=True, check=False
        ).stdout
        for line in listing.splitlines():
            fields = line.split(None, 2)
            if len(fields) == 3 and token in fields[2].split():
                groups.add(int(fields[1]))
    groups.discard(os.getpgrp())
    return groups


def _stop_marked(session_id: str) -> None:
    """Stop every process group holding one of the trial's processes, SIGKILL after GRACE_S."""
    groups = _marked_groups(session_id)
    deadline = time.monotonic() + GRACE_S
    for signum in (signal.SIGTERM, signal.SIGKILL):
        for group in groups:
            with contextlib.suppress(ProcessLookupError, PermissionError):
                os.killpg(group, signum)
        while signum == signal.SIGTERM and groups and time.monotonic() < deadline:
            time.sleep(POLL_S)
            groups = _marked_groups(session_id)


def _stop(process: subprocess.Popen, session_id: str) -> None:
    _signal_group(process, signal.SIGTERM)
    try:
        process.wait(GRACE_S)
    except subprocess.TimeoutExpired:
        _signal_group(process, signal.SIGKILL)
        process.wait()
    # Claude Code starts each Bash tool call in a session of its own, outside the agent's group.
    _stop_marked(session_id)


def _session_log(session_id: str) -> Path | None:
    found = sorted((_config_dir() / "projects").glob(f"*/{session_id}.jsonl"))
    return found[0] if found else None


def _minutes(seconds: float) -> str:
    return f"{seconds / 60:.0f} min" if seconds >= 60 else f"{seconds:.0f} s"


@dataclass
class _Watch:
    """When the agent started and when its session log last grew, for the time and idle limits and the check-ins."""

    variant: Variant
    session_id: str
    label: str
    started: float
    active: float
    checked_in: float
    log: Path | None = None
    scanned: float = float("-inf")

    def _last_write(self) -> float | None:
        """Wall-clock time of the latest write to the session log or to a subagent transcript kept beside it."""
        self.log = self.log or _session_log(self.session_id)
        if self.log is None:
            return None
        # A subagent's transcript grows while the main log waits for it to return.
        paths = [self.log, *(self.log.parent / self.session_id).rglob("*.jsonl")]
        return max(path.stat().st_mtime for path in paths if path.is_file())

    def _refresh(self, now: float) -> None:
        self.scanned = now
        written = self._last_write()
        if written is not None:
            # The log's own clock is not the harness's, so growth is judged by the harness's.
            self.active = max(self.active, now - max(0.0, time.time() - written))

    def _idle(self, now: float) -> bool:
        return bool(self.variant.idle_timeout) and now - self.active >= float(self.variant.idle_timeout or 0)

    def stop_reason(self, now: float) -> str:
        # The logs are looked at every ACTIVITY_S, and again before an agent is judged idle on a stale look.
        if now - self.scanned >= ACTIVITY_S or self._idle(now):
            self._refresh(now)
        if self.variant.timeout is not None and now - self.started >= self.variant.timeout:
            return f"agent timed out after {self.variant.timeout:g} s"
        if self._idle(now):
            return f"agent stopped as idle: its session log did not grow for {self.variant.idle_timeout:g} s"
        if now - self.checked_in >= CHECK_IN_S:
            self.checked_in = now
            print(
                f"{self.label}: running {_minutes(now - self.started)}, "
                f"session log last grew {_minutes(now - self.active)} ago",
                file=sys.stderr,
            )
        return ""


def _wait(process: subprocess.Popen, watch: _Watch) -> str:
    """Wait for the agent to end, or stop it at a limit; returns why it was stopped, else an empty string."""
    while process.poll() is None:
        reason = watch.stop_reason(time.monotonic())
        if reason:
            _stop(process, watch.session_id)
            return reason
        time.sleep(POLL_S)
    return ""


def _send(process: subprocess.Popen, prompt: str) -> None:
    # An agent that exits before reading its prompt reports why in its output and exit status.
    with contextlib.suppress(BrokenPipeError):
        if process.stdin is not None:
            process.stdin.write(prompt)
            process.stdin.close()


def _run_claude(
    variant: Variant, command: list[str], prompt: str, workspace: Path, trial: Trial, session_id: str
) -> str:
    """Run the agent to its end or a limit; returns why it stopped early, else an empty string."""
    with (trial.dir / "claude-output.txt").open("w") as handle:
        process = subprocess.Popen(
            command,
            cwd=workspace,
            stdin=subprocess.PIPE,
            stdout=handle,
            stderr=subprocess.STDOUT,
            text=True,
            start_new_session=True,
            # Every tool process inherits the marker, so it can be found after it leaves the agent's group.
            env={**os.environ, MARKER: session_id},
        )
        try:
            _send(process, prompt)
            now = time.monotonic()
            reason = _wait(process, _Watch(variant, session_id, _label(trial), now, now, now))
        except BaseException:
            # An interrupted harness must not leave an agent writing on the cluster unattended.
            _stop(process, session_id)
            raise
    # Background commands the agent started outlive it, reparented to init, unless they are stopped.
    _signal_group(process, signal.SIGKILL)
    _stop_marked(session_id)
    if reason:
        return reason
    return f"claude exited with status {process.returncode}" if process.returncode else ""


def _keep(workspace: Path, session_id: str, run_dir: Path) -> str:
    """Copy the session log into the workspace and move the workspace to the trial; returns why not, else ''."""
    try:
        found = _move(workspace, session_id, run_dir)
    except OSError as error:
        return f"could not move the agent workspace {workspace} to {run_dir}: {error}"
    return "" if found else f"claude left no session log {session_id}"


def _move(workspace: Path, session_id: str, run_dir: Path) -> bool:
    log = _session_log(session_id)
    if log is not None:
        (workspace / "logs").mkdir(exist_ok=True)
        shutil.copyfile(log, workspace / "logs" / f"{session_id}.jsonl")
        subagents = sorted((log.parent / session_id / "subagents").glob("*.jsonl"))
        if subagents:
            (workspace / "logs" / "subagents").mkdir(exist_ok=True)
        for transcript in subagents:
            shutil.copyfile(transcript, workspace / "logs" / "subagents" / transcript.name)
    shutil.move(workspace, run_dir)
    # The job, case and variant directories above it are left empty once the last trial has moved out.
    for parent in workspace.parents:
        if parent == workspace_root() or not parent.is_relative_to(workspace_root()):
            break
        with contextlib.suppress(OSError):
            parent.rmdir()
    return log is not None


def launch(suite: Suite, case: Case, variant: Variant, trial: Trial, job_dir: Path) -> Launch:
    """Register, launch and wait for one agent trial; its stdout and stderr go to `claude-output.txt`."""
    job_id = job_dir.name
    session_id = str(uuid.uuid4())
    run_dir = (trial.dir / "run").resolve()
    workspace = _workspace(job_id, case, variant, trial.repeat)
    cluster_dir = None
    if variant.analysis_dir:
        name = f"{trial.repeat:02d}-{session_id}"
        cluster_dir = f"{variant.analysis_dir.rstrip('/')}/{job_id}/{case.id}/{variant.id}/{name}"
    prompt = _prompt(trial.prompt, cluster_dir, suite)
    started = Launch(session_id, cluster_dir, prompt, run_dir)

    settings_file = trial.dir / "settings.json"
    helper = nemo_helper(suite) if cluster_dir else None
    settings = settings_rules(_own_settings(variant), suite, workspace, helper, job_dir.resolve().parent)
    settings_file.write_text(json.dumps(settings, indent=2) + "\n")
    command = _command(variant, session_id, settings_file.resolve())
    try:
        workspace.mkdir(parents=True)
    except OSError as error:
        return replace(started, error=f"cannot create the agent workspace {workspace}: {error}")
    note, failed = "", ""
    try:
        failed = _register(suite, cluster_dir, session_id, workspace) if cluster_dir else ""
        if not failed:
            note = _run_claude(variant, command, prompt, workspace, trial, session_id)
    except OSError as error:
        failed = f"running {command[0]} failed: {error}"
    finally:
        # Runs on an interrupt too, so the workspace is not left behind; its own failure must not mask one above.
        unkept = _keep(workspace, session_id, run_dir)
    return replace(started, note=note, error=failed or unkept)
