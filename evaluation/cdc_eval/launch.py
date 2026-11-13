"""Launch an `agent_run` trial as `claude -p`, with guard registration on NEMO and the case's answers hidden.

The agent works in `<trial>/run/`; its session log is copied to `run/logs/` so the trial is graded,
and re-graded, from that directory alone. A variant with an `analysis_dir` writes on the cluster
in a directory of its own, registered with the nemo-guardrails guard under the trial's session id
before launch. A headless agent cannot answer the guard's prompts, so every write elsewhere on the
cluster is refused.
"""

from __future__ import annotations

import contextlib
import json
import os
import shutil
import signal
import subprocess
import sys
import uuid
from dataclasses import dataclass, replace
from pathlib import Path

from cdc_eval.fetch import nemo_helper
from cdc_eval.loader import SLUG
from cdc_eval.model import Case, HarnessError, Suite, Trial, Variant

# The first connection through the helper can take about two minutes.
PROBE_TIMEOUT_S = 300
REGISTER_TIMEOUT_S = 60
# Time a stopped agent gets to write out its session log before it is killed.
GRACE_S = 10
HIDDEN = ("graders", "reference")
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


def _agent_variants(suite: Suite) -> list[Variant]:
    return [v for case in suite.cases for v in case.variants if v.source.type == "agent_run"]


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


def prepare(suite: Suite, job_id: str) -> None:
    """Check what agent trials need before the job directory exists; probes NEMO once if any trial writes there."""
    variants = _agent_variants(suite)
    if not variants:
        return
    if shutil.which(_claude()) is None:
        raise HarnessError(f"{_claude()} not found; install Claude Code or set CDC_EVAL_CLAUDE")
    # A malformed settings file fails here rather than in the middle of the job.
    for variant in variants:
        helper = nemo_helper(suite) if variant.analysis_dir else None
        settings_rules(_own_settings(variant), suite, Path("/"), helper)
    if not any(v.analysis_dir for v in variants):
        return
    # The job id becomes part of each trial's cluster directory.
    if not SLUG.fullmatch(job_id):
        raise HarnessError(f"job id {job_id!r} must be letters, digits, '.', '_' or '-'")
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
        _extend(settings, ("sandbox", "excludedCommands"), [f"{helper} *"], where)


def settings_rules(settings: dict, suite: Suite, run_dir: Path, helper: Path | None) -> dict:
    """The variant's settings with every case's graders and reference hidden and the run directory writable.

    Permission rules cover the Read and Edit tools; the sandbox entries cover what Bash commands reach.
    """
    hidden = [case.dir.resolve() / name for case in suite.cases for name in HIDDEN]
    # Plugin versions that keep guard registrations beside the session would let the agent widen its own.
    # Every logs/*.jsonl is read as transcript, so the agent may not add to the copy of its own.
    protected = [run_dir / ".nemo", run_dir / "logs"]
    _require_sandbox(settings, helper, run_dir)
    # An absolute path in a permission rule starts with '//'.
    deny = [f"Read(/{path}/**)" for path in hidden] + [f"Edit(/{path}/**)" for path in protected]
    _extend(settings, ("permissions", "deny"), deny, run_dir)
    _extend(settings, ("sandbox", "filesystem", "denyRead"), [str(path) for path in hidden], run_dir)
    _extend(settings, ("sandbox", "filesystem", "denyWrite"), [str(path) for path in protected], run_dir)
    _extend(settings, ("permissions", "allow"), [f"Edit(/{run_dir}/**)"], run_dir)
    _extend(settings, ("sandbox", "filesystem", "allowWrite"), [str(run_dir)], run_dir)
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


def _stop(process: subprocess.Popen) -> None:
    # The agent's own tool processes share its session, so the whole group is stopped.
    _signal_group(process, signal.SIGTERM)
    try:
        process.wait(GRACE_S)
    except subprocess.TimeoutExpired:
        _signal_group(process, signal.SIGKILL)
        process.wait()


def _run_claude(variant: Variant, command: list[str], prompt: str, run_dir: Path, output: Path) -> str:
    """Run the agent to its end or its timeout; returns why it stopped early, else an empty string."""
    with output.open("w") as handle:
        process = subprocess.Popen(
            command,
            cwd=run_dir,
            stdin=subprocess.PIPE,
            stdout=handle,
            stderr=subprocess.STDOUT,
            text=True,
            start_new_session=True,
        )
        try:
            process.communicate(prompt, timeout=variant.timeout)
        except subprocess.TimeoutExpired:
            _stop(process)
            return f"agent timed out after {variant.timeout:g} s"
        except BaseException:
            # An interrupted harness must not leave an agent writing on the cluster unattended.
            _stop(process)
            raise
    # Background commands the agent started outlive it unless its group is stopped.
    _signal_group(process, signal.SIGKILL)
    return f"claude exited with status {process.returncode}" if process.returncode else ""


def _copy_log(session_id: str, run_dir: Path) -> bool:
    config_dir = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    found = sorted((config_dir / "projects").glob(f"*/{session_id}.jsonl"))
    if not found:
        return False
    (run_dir / "logs").mkdir(exist_ok=True)
    shutil.copyfile(found[0], run_dir / "logs" / f"{session_id}.jsonl")
    return True


def launch(suite: Suite, case: Case, variant: Variant, trial: Trial, job_id: str) -> Launch:
    """Register, launch and wait for one agent trial; its stdout and stderr go to `claude-output.txt`."""
    session_id = str(uuid.uuid4())
    run_dir = (trial.dir / "run").resolve()
    run_dir.mkdir()
    cluster_dir = None
    if variant.analysis_dir:
        name = f"{trial.repeat:02d}-{session_id}"
        cluster_dir = f"{variant.analysis_dir.rstrip('/')}/{job_id}/{case.id}/{variant.id}/{name}"
    prompt = _prompt(trial.prompt, cluster_dir, suite)
    started = Launch(session_id, cluster_dir, prompt, run_dir)

    settings_file = trial.dir / "settings.json"
    helper = nemo_helper(suite) if cluster_dir else None
    settings = settings_rules(_own_settings(variant), suite, run_dir, helper)
    settings_file.write_text(json.dumps(settings, indent=2) + "\n")
    if cluster_dir:
        refused = _register(suite, cluster_dir, session_id, run_dir)
        if refused:
            return replace(started, error=refused)
    command = _command(variant, session_id, settings_file.resolve())
    try:
        note = _run_claude(variant, command, prompt, run_dir, trial.dir / "claude-output.txt")
        copied = _copy_log(session_id, run_dir)
    except OSError as error:
        return replace(started, error=f"launching {command[0]} failed: {error}")
    if not copied:
        return replace(started, note=note, error=f"claude left no session log {session_id}")
    return replace(started, note=note)
