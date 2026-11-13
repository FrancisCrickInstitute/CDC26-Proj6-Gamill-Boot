"""Copy the cluster files a suite's sources name, through the nemo-guardrails SSH helper.

The nemo-guardrails guard inspects commands an agent sends, so it does not see this copy; the
loader's checks on each remote path stand in for it. Under the Claude Code Bash sandbox only the
helper itself may reach `~/.ssh`, so run `cdc-eval fetch` outside the sandbox.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from cdc_eval.loader import load_suite
from cdc_eval.model import HarnessError, Suite


def nemo_helper(suite: Suite) -> Path:
    """The nemo-guardrails SSH helper the suite names, checked to exist and to be usable as rsync's transport."""
    helper = suite.nemo_helper
    if helper is None:
        raise HarnessError("no SSH helper: set NEMO_SSH_HELPER or nemo_helper in suite.json to nemo_ssh.sh")
    if not helper.is_file():
        raise HarnessError(f"SSH helper {helper} does not exist")
    # rsync splits its -e value on spaces.
    if any(char.isspace() for char in str(helper)):
        raise HarnessError(f"SSH helper path {helper} contains a space, which rsync cannot pass on")
    return helper


def _copy(helper: Path, host: str, remote: str, local: Path) -> str:
    """Copy one file with the helper as rsync's transport; returns the reason on failure, else an empty string.

    `-L` copies what a link points at: pipelines publish their outputs as symlinks.
    """
    local.parent.mkdir(parents=True, exist_ok=True)
    try:
        done = subprocess.run(
            ["rsync", "-aL", "-e", str(helper), f"{host}:{remote}", str(local)],
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError as error:
        raise HarnessError("rsync is not installed") from error
    if done.returncode:
        # The cause is on an early line; rsync and the helper each end with a generic trailer.
        lines = [line.strip() for line in done.stderr.splitlines() if line.strip()]
        return " | ".join(lines)[:500] or f"rsync exited {done.returncode}"
    if local.is_file() and not local.is_symlink():
        return ""
    if local.is_dir() and not local.is_symlink():
        shutil.rmtree(local)
    else:
        local.unlink(missing_ok=True)
    return "the remote path is not a regular file; name one file per fetch entry"


def fetch_suite(suite_dir: Path) -> bool:
    """Fetch every file the suite's sources declare; raises `HarnessError` naming each one that failed."""
    suite = load_suite(suite_dir)
    wanted = {
        (variant.source.path / item.to, item.remote)
        for case in suite.cases
        for variant in case.variants
        if variant.source.path
        for item in variant.source.fetch
    }
    if not wanted:
        print("nothing to fetch")
        return True
    helper = nemo_helper(suite)
    failed = []
    for local, remote in sorted(wanted):
        reason = _copy(helper, suite.nemo_host, remote, local)
        if reason:
            failed.append(f"{remote} ({reason})")
        else:
            print(local)
    if failed:
        raise HarnessError("could not fetch " + "; ".join(failed))
    return True
