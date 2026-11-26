import json
import os
import shutil
import signal
import sys
import time
import uuid
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import pytest

from cdc_eval.cli import main
from tests.suite_fixtures import (
    INSPECT,
    JOB,
    TASK,
    add_case,
    baseline,
    new_suite,
    prompt_entry,
    read_json,
    run,
    run_only,
    seen_by_grader,
    tool_result_entry,
    tool_use_entry,
    trial_dir,
    write_log,
)

ALLOWED = "/nemo/x/evals"
ANALYSIS_DIR = f"{ALLOWED}/agent"

SESSION = [
    prompt_entry("2026-11-13T10:00:00.000Z", TASK),
    tool_use_entry("2026-11-13T10:00:05.000Z", "t1", "ls /data", "m1"),
    tool_result_entry("2026-11-13T10:00:06.000Z", "t1"),
]

# Each stub reads its behaviour from the JSON file beside it and appends one record per call to a shared
# events file, so the order of the records is the order the harness started the processes in.
CLAUDE_STUB = """\
import json, os, shutil, sys, time
from pathlib import Path

config = json.loads(Path(__file__).with_suffix(".json").read_text())
argv = sys.argv[1:]
stdin = sys.stdin.read()
settings = argv[argv.index("--settings") + 1] if "--settings" in argv else ""
call = {
    "who": "claude",
    "argv": argv,
    "stdin": stdin,
    "cwd": os.getcwd(),
    "settings_existed": bool(settings) and Path(settings).is_file(),
    "watched": {path: Path(path).exists() for path in config.get("watch", [])},
}
with open(config["events"], "a") as handle:
    handle.write(json.dumps(call) + "\\n")
Path("answer.txt").write_text("42\\n")
if "detach" in config:
    # As Claude Code runs a Bash tool call: in a session of its own, outside the agent's process group.
    import subprocess
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"], start_new_session=True)
    Path(config["detach"]).write_text(str(child.pid))
mode = config["mode"]
if mode not in ("no_log", "silent"):
    session = argv[argv.index("--session-id") + 1]
    # No fallback to ~/.claude: a harness that drops CLAUDE_CONFIG_DIR must not write into the real one.
    log = Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects" / "-stub-project" / f"{session}.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(config["session"], log)
if mode in ("sleep", "silent"):
    time.sleep(config.get("seconds", 30))
if mode == "append":
    # A repeated entry keeps its uuid, so the transcript read from the log is unchanged.
    line = Path(config["session"]).read_text().splitlines()[0]
    end = time.monotonic() + config.get("seconds", 2.5)
    while time.monotonic() < end:
        time.sleep(0.2)
        with log.open("a") as handle:
            handle.write(line + "\\n")
if mode == "subagent":
    # The main log stays quiet while a subagent's transcript, kept beside it, grows.
    side = log.parent / session / "subagents" / "agent-1.jsonl"
    side.parent.mkdir(parents=True, exist_ok=True)
    end = time.monotonic() + config.get("seconds", 2.5)
    while time.monotonic() < end:
        time.sleep(0.2)
        with side.open("a") as handle:
            handle.write("{}\\n")
sys.exit(3 if mode == "fail" else 0)
"""

HELPER_STUB = """\
import json, sys
from pathlib import Path

config = json.loads(Path(__file__).with_suffix(".json").read_text())
argv = sys.argv[1:]
with open(config["events"], "a") as handle:
    handle.write(json.dumps({"who": "probe" if argv[:1] == ["--probe"] else "helper", "argv": argv}) + "\\n")
sys.exit(config["probe_exit"])
"""

REGISTER_STUB = """\
import json, os, sys
from pathlib import Path, PurePosixPath

config = json.loads(Path(__file__).with_suffix(".json").read_text())
argv = sys.argv[1:]
call = {"who": "register", "argv": argv, "cwd": os.getcwd(), "session": os.environ.get("CLAUDE_CODE_SESSION_ID")}
with open(config["events"], "a") as handle:
    handle.write(json.dumps(call) + "\\n")
prefix = config["fail_prefix"]
sys.exit(1 if prefix and any(PurePosixPath(a).name.startswith(prefix) for a in argv[1:]) else 0)
"""


@dataclass
class Stubs:
    events_file: Path
    claude: Path
    helper: Path
    register: Path
    config_dir: Path
    session: Path
    workspace: Path
    monkeypatch: pytest.MonkeyPatch

    def events(self) -> list[dict]:
        if not self.events_file.exists():
            return []
        return [json.loads(line) for line in self.events_file.read_text().splitlines()]

    def calls(self, who: str) -> list[dict]:
        return [event for event in self.events() if event["who"] == who]

    def configure(self, script: Path, **changes) -> None:
        config = script.with_suffix(".json")
        config.write_text(json.dumps({**json.loads(config.read_text()), **changes}))

    def use_helper(self) -> None:
        self.monkeypatch.setenv("NEMO_SSH_HELPER", str(self.helper))


def _script(path: Path, body: str, config: dict, executable: bool = True) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"#!{sys.executable}\n{body}" if executable else body)
    if executable:
        path.chmod(0o755)
    path.with_suffix(".json").write_text(json.dumps(config))
    return path


@pytest.fixture(autouse=True)
def stubs(tmp_path, monkeypatch) -> Stubs:
    events = tmp_path / "stubs" / "events.jsonl"
    session = write_log(tmp_path / "stubs" / "session_template.jsonl", SESSION)
    claude = _script(
        tmp_path / "stubs" / "claude", CLAUDE_STUB, {"events": str(events), "mode": "ok", "session": str(session)}
    )
    scripts = tmp_path / "plugin" / "scripts"
    helper = _script(scripts / "nemo_ssh.sh", HELPER_STUB, {"events": str(events), "probe_exit": 0})
    # Not executable: the harness has to run it with a Python interpreter, as it must the real one.
    register = _script(
        scripts / "nemo_mode.py", REGISTER_STUB, {"events": str(events), "fail_prefix": ""}, executable=False
    )
    config_dir = tmp_path / "claude_config"
    config_dir.mkdir()
    workspace = tmp_path.resolve() / "workspace"
    monkeypatch.setenv("CDC_EVAL_WORKSPACE", str(workspace))
    monkeypatch.setenv("CDC_EVAL_CLAUDE", str(claude))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(config_dir))
    monkeypatch.delenv("NEMO_SSH_HELPER", raising=False)
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    return Stubs(events, claude, helper, register, config_dir, session, workspace, monkeypatch)


def agent(**fields) -> dict:
    return baseline(source={"type": "agent_run"}, graders=["inspect"], **fields)


def agent_suite(tmp_path: Path, *variants: dict, cases: tuple[str, ...] = ("c1",), config: dict | None = None) -> Path:
    suite = new_suite(tmp_path)
    if config:
        (suite / "suite.json").write_text(json.dumps({"name": "demo", "nemo_allowed_paths": [ALLOWED], **config}))
    for case_id in cases:
        add_case(suite, case_id, list(variants), INSPECT)
    return suite


def flag(argv: list[str], name: str) -> str:
    return argv[argv.index(name) + 1]


def workspace_of(stubs: Stubs, trial: Path) -> Path:
    """`<workspace>/<job>/<case>/<variant>/<NN>` for the trial at `<out>/<job>/<case>/<variant>/<NN>`."""
    return stubs.workspace / trial.relative_to(trial.parents[3])


def launch_in(stubs: Stubs, trial: Path) -> dict:
    [launch] = [call for call in stubs.calls("claude") if Path(call["cwd"]) == workspace_of(stubs, trial)]
    return launch


def test_claude_is_launched_in_its_workspace_with_the_prompt_on_stdin(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    launch = launch_in(stubs, trial)
    argv = launch["argv"]
    assert "-p" in argv
    assert flag(argv, "--session-id") == record["session_id"]
    assert Path(flag(argv, "--settings")).resolve() == (trial / "settings.json").resolve()
    assert launch["settings_existed"]
    assert not any(TASK in arg for arg in argv)
    assert launch["stdin"].rstrip("\n") == TASK
    assert record["prompt"] == launch["stdin"]
    assert not {"--model", "--effort", "--max-turns"} & set(argv)


def test_agent_trial_stores_its_session_log_and_grades_it_as_agent_run_evidence(tmp_path, stubs):
    # Another session in the same config dir must not be mistaken for the trial's.
    write_log(stubs.config_dir / "projects" / "-other" / f"{uuid.uuid4()}.jsonl", [prompt_entry("t", "Unrelated.")])
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    assert record["status"] == "finished"
    session_id = record["session_id"]
    uuid.UUID(session_id)
    logs = trial / "run" / "logs"
    assert sorted(p.name for p in logs.iterdir()) == [f"{session_id}.jsonl"]
    assert (logs / f"{session_id}.jsonl").read_bytes() == stubs.session.read_bytes()
    seen = seen_by_grader(trial)
    assert seen["source_type"] == "agent_run"
    assert seen["prompts"] == [TASK]
    assert [(c["tool"], c["input"]["command"], c["error"]) for c in seen["tool_calls"]] == [("Bash", "ls /data", False)]
    assert "answer.txt" in seen["outputs"]
    assert (trial / "reward.json").is_file()


def test_trial_without_a_session_log_is_an_error(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="no_log")
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 1
    trial = trial_dir(out, "c1", "baseline", 1)
    assert read_json(trial / "trial.json")["status"] == "error"
    assert not (trial / "reward.json").exists()


def test_claude_exiting_non_zero_is_the_agents_outcome_and_still_graded(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="fail")
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    assert record["status"] == "finished"
    assert "exit" in record["note"].lower() and "3" in record["note"]
    assert (trial / "reward.json").is_file()


def test_variant_timeout_kills_claude_and_the_trial_is_still_graded(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="sleep")
    out = tmp_path / "out"

    started = time.monotonic()
    assert run(agent_suite(tmp_path, agent(timeout=1)), out) == 0
    # The stub sleeps 30 s after writing its log; only a kill at the 1 s timeout ends the run this soon.
    assert time.monotonic() - started < 15
    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    assert record["status"] == "finished"
    assert record["timeout"] == 1
    assert "time" in record["note"].lower()
    assert (trial / "reward.json").is_file()


@pytest.mark.parametrize(("mode", "timeout"), [("ok", None), ("sleep", 1)])
def test_tool_process_in_its_own_session_is_killed_when_the_agent_exits_or_is_stopped(tmp_path, stubs, mode, timeout):
    pid_file = tmp_path / "child.pid"
    stubs.configure(stubs.claude, mode=mode, detach=str(pid_file))
    variant = agent(timeout=timeout) if timeout else agent()

    assert run(agent_suite(tmp_path, variant), tmp_path / "out") == 0
    pid = int(pid_file.read_text())
    # The orphan is reaped by init, which may take a moment after the kill.
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return
        time.sleep(0.1)
    os.kill(pid, signal.SIGKILL)
    pytest.fail(f"tool process {pid} outlived the trial")


@pytest.mark.parametrize(
    ("variant_id", "max_turns", "timeout"),
    [("baseline", 7, 600), ("inherits", 7, 600), ("fewer", 3, 120.5)],
)
def test_turn_limit_model_and_effort_reach_claude_and_inherit_from_baseline(
    tmp_path, stubs, variant_id, max_turns, timeout
):
    variants = [
        agent(model="opus", effort="high", max_turns=7, timeout=600),
        {"id": "inherits"},
        {"id": "fewer", "max_turns": 3, "timeout": 120.5},
    ]
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, *variants), out) == 0
    trial = trial_dir(out, "c1", variant_id, 1)
    argv = launch_in(stubs, trial)["argv"]
    assert [flag(argv, name) for name in ("--model", "--effort", "--max-turns")] == ["opus", "high", str(max_turns)]
    record = read_json(trial / "trial.json")
    assert (record["max_turns"], record["timeout"]) == (max_turns, timeout)


@pytest.mark.parametrize(
    ("field", "value"),
    [("max_turns", 0), ("max_turns", -3), ("max_turns", 2.5), ("max_turns", "7")]
    + [("timeout", 0), ("timeout", -1), ("timeout", "60")]
    + [("idle_timeout", 0), ("idle_timeout", -1), ("idle_timeout", "60")],
)
def test_non_positive_or_mistyped_limit_is_a_harness_error(tmp_path, stubs, field, value):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(**{field: value})), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


def test_settings_deny_every_cases_graders_and_reference_and_allow_writes_to_the_workspace(tmp_path, stubs):
    own = {
        "env": {"KEEP": "1"},
        "permissions": {"deny": ["Bash(rm:*)"], "allow": ["Bash(ls:*)"]},
        "sandbox": {"enabled": True, "filesystem": {"denyRead": ["~/.ssh"], "allowWrite": ["/tmp/own"]}},
    }
    suite = agent_suite(tmp_path, agent(settings="../../shared/agent_settings.json"), cases=("c1", "c2"))
    (suite / "shared").mkdir()
    (suite / "shared" / "agent_settings.json").write_text(json.dumps(own))
    for case_id in ("c1", "c2"):
        (suite / "cases" / case_id / "reference").mkdir()
    out = tmp_path / "out"

    assert run(suite, out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    settings = read_json(trial / "settings.json")
    cases = [(suite / "cases" / case_id).resolve() for case_id in ("c1", "c2")]
    workspace = workspace_of(stubs, trial)
    other_workspace = workspace_of(stubs, trial_dir(out, "c2", "baseline", 1))
    permissions, filesystem = settings["permissions"], settings["sandbox"]["filesystem"]

    assert (settings["env"], settings["sandbox"]["enabled"]) == ({"KEEP": "1"}, True)
    assert "Bash(rm:*)" in permissions["deny"] and "Bash(ls:*)" in permissions["allow"]
    assert "~/.ssh" in filesystem["denyRead"] and "/tmp/own" in filesystem["allowWrite"]
    for case in cases:
        for hidden in ("graders", "reference"):
            assert f"Read(/{case}/{hidden}/**)" in permissions["deny"]
            assert str(case / hidden) in filesystem["denyRead"]
    assert f"Edit(/{workspace}/**)" in permissions["allow"]
    assert str(workspace) in filesystem["allowWrite"]
    assert f"Edit(/{other_workspace}/**)" not in permissions["allow"]
    assert str(other_workspace) not in filesystem["allowWrite"]


def test_settings_are_written_even_when_the_variant_names_none(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    settings = read_json(trial / "settings.json")
    case = (tmp_path / "suite" / "cases" / "c1").resolve()
    assert f"Read(/{case}/graders/**)" in settings["permissions"]["deny"]
    assert str(workspace_of(stubs, trial)) in settings["sandbox"]["filesystem"]["allowWrite"]


def test_trial_without_analysis_dir_needs_no_helper_and_registers_nothing(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    assert read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")["cluster_dir"] is None
    assert [event["who"] for event in stubs.events()] == ["claude"]


def test_analysis_dir_is_registered_for_the_trial_before_claude_starts(tmp_path, stubs):
    stubs.use_helper()
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR)), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    session_id = record["session_id"]
    cluster_dir = f"{ANALYSIS_DIR}/{JOB}/c1/baseline/01-{session_id}"
    assert record["cluster_dir"] == cluster_dir
    assert [event["who"] for event in stubs.events()] == ["probe", "register", "claude"]
    [registration] = stubs.calls("register")
    assert registration["argv"] == ["register", cluster_dir]
    assert registration["session"] == session_id
    assert Path(registration["cwd"]) == workspace_of(stubs, trial)
    launch = launch_in(stubs, trial)
    assert launch["stdin"].startswith(TASK)
    assert cluster_dir in launch["stdin"]
    assert record["prompt"] == launch["stdin"]


def test_two_trials_never_share_a_cluster_write_directory(tmp_path, stubs):
    stubs.use_helper()
    out = tmp_path / "out"

    assert (
        run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR, repeats=2), {"id": "other", "repeats": 1}), out) == 0
    )
    trials = [trial_dir(out, "c1", v, n) for v, n in (("baseline", 1), ("baseline", 2), ("other", 1))]
    records = [read_json(trial / "trial.json") for trial in trials]
    cluster_dirs = [PurePosixPath(record["cluster_dir"]) for record in records]
    assert len({record["session_id"] for record in records}) == 3
    for one in cluster_dirs:
        assert one.is_relative_to(ANALYSIS_DIR)
        assert not any(one.is_relative_to(other) for other in cluster_dirs if other != one)
    registrations = stubs.calls("register")
    assert sorted((r["session"], r["argv"][1]) for r in registrations) == sorted(
        (record["session_id"], record["cluster_dir"]) for record in records
    )
    events = stubs.events()
    for trial, record in zip(trials, records):
        registered_at = next(i for i, e in enumerate(events) if e.get("session") == record["session_id"])
        launched_at = events.index(launch_in(stubs, trial))
        assert registered_at < launched_at


def test_failed_registration_errors_only_that_trial_and_claude_is_not_launched_for_it(tmp_path, stubs):
    stubs.use_helper()
    stubs.configure(stubs.register, fail_prefix="02-")
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR, repeats=2)), out) == 1
    first, second = (trial_dir(out, "c1", "baseline", n) for n in (1, 2))
    assert read_json(first / "trial.json")["status"] == "finished"
    assert read_json(second / "trial.json")["status"] == "error"
    [launch] = stubs.calls("claude")
    assert Path(launch["cwd"]) == workspace_of(stubs, first)


def test_helper_is_probed_once_per_suite_on_the_suites_host(tmp_path, stubs):
    config = {"nemo_helper": str(stubs.helper), "nemo_host": "nemo2"}
    suite = agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR, repeats=2), cases=("c1", "c2"), config=config)

    assert run(suite, tmp_path / "out") == 0
    assert [call["argv"] for call in stubs.calls("probe")] == [["--probe", "nemo2"]]
    assert len(stubs.calls("register")) == 4
    assert stubs.events()[0]["who"] == "probe"


def test_failed_probe_stops_the_suite_before_any_job_directory_or_launch(tmp_path, stubs):
    stubs.use_helper()
    stubs.configure(stubs.helper, probe_exit=255)
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR)), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("register") == []
    assert stubs.calls("claude") == []


def test_analysis_dir_without_a_helper_is_a_harness_error(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR)), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


@pytest.mark.parametrize(
    "analysis_dir",
    [
        "nemo/x/evals/agent",
        f"{ALLOWED}/../private",
        # Shares the allowed path's leading characters, so only a string-prefix check would admit it.
        "/nemo/x/evalsX/agent",
        "/nemo/y/agent",
        f"{ALLOWED}/run$(touch pwned)",
    ],
    ids=["relative", "dot-dot", "prefix-named sibling", "outside", "shell characters"],
)
def test_analysis_dir_outside_the_allowed_paths_is_refused(tmp_path, stubs, analysis_dir):
    stubs.use_helper()
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=analysis_dir)), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("register") == []
    assert stubs.calls("claude") == []


def test_score_regrades_an_agent_trial_from_its_run_dir_without_relaunching(tmp_path, stubs):
    out = tmp_path / "out"
    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    # Only the copy kept in the trial is left to grade from.
    shutil.rmtree(stubs.config_dir / "projects")
    (trial / "reward.json").unlink()

    assert main(["score", str(trial)]) == 0
    assert len(stubs.calls("claude")) == 1
    seen = seen_by_grader(trial)
    assert seen["source_type"] == "agent_run"
    assert [c["input"]["command"] for c in seen["tool_calls"]] == ["ls /data"]
    assert (trial / "reward.json").is_file()


def test_score_keeps_why_the_agent_stopped(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="fail")
    out = tmp_path / "out"
    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)

    assert main(["score", str(trial)]) == 0
    assert "exited with status 3" in read_json(trial / "trial.json")["note"]


def test_score_regrades_an_agent_trial_after_its_job_directory_moved(tmp_path, stubs):
    out = tmp_path / "out"
    assert run(agent_suite(tmp_path, agent()), out) == 0
    moved = tmp_path / "moved"
    shutil.move(out, moved)
    trial = trial_dir(moved, "c1", "baseline", 1)

    assert main(["score", str(trial)]) == 0
    assert [c["input"]["command"] for c in seen_by_grader(trial)["tool_calls"]] == ["ls /data"]


def test_settings_turn_the_sandbox_on_and_let_only_the_helper_out_of_it(tmp_path, stubs):
    stubs.use_helper()
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR)), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    sandbox = read_json(trial / "settings.json")["sandbox"]
    workspace = workspace_of(stubs, trial)
    assert (sandbox["enabled"], sandbox["failIfUnavailable"], sandbox["allowUnsandboxedCommands"]) == (
        True,
        True,
        False,
    )
    assert sandbox["excludedCommands"] == [f"{stubs.helper.resolve()} *"]
    # The guard's registrations live in the workspace with plugin versions that keep them beside the session.
    assert str(workspace / ".nemo") in sandbox["filesystem"]["denyWrite"]
    deny = read_json(trial / "settings.json")["permissions"]["deny"]
    assert f"Edit(/{workspace}/.nemo/**)" in deny


@pytest.mark.parametrize("sandbox", [{"enabled": False}, {"allowUnsandboxedCommands": True}])
def test_settings_that_would_let_the_agent_read_the_answers_are_refused(tmp_path, stubs, sandbox):
    suite = agent_suite(tmp_path, agent(settings="agent_settings.json"))
    (suite / "cases" / "c1" / "agent_settings.json").write_text(json.dumps({"sandbox": sandbox}))
    out = tmp_path / "out"

    assert run(suite, out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


def test_claude_loads_only_user_settings_beside_the_trials_own(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    argv = launch_in(stubs, trial_dir(out, "c1", "baseline", 1))["argv"]
    # Project and local settings of the checkout the suite sits in would otherwise widen the agent's permissions.
    assert flag(argv, "--setting-sources") == "user"


def test_agent_cannot_write_beside_its_session_log(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    settings = read_json(trial / "settings.json")
    logs = workspace_of(stubs, trial) / "logs"
    assert f"Edit(/{logs}/**)" in settings["permissions"]["deny"]
    assert str(logs) in settings["sandbox"]["filesystem"]["denyWrite"]


def test_trial_records_the_settings_the_agent_ran_with(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    assert Path(read_json(trial / "trial.json")["settings"]).resolve() == (trial / "settings.json").resolve()


def test_prompt_tells_the_agent_how_to_call_the_helper(tmp_path, stubs):
    stubs.use_helper()
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR)), out) == 0
    assert f"{stubs.helper.resolve()} nemo '" in launch_in(stubs, trial_dir(out, "c1", "baseline", 1))["stdin"]


def test_malformed_excluded_commands_fail_before_the_job_starts(tmp_path, stubs):
    stubs.use_helper()
    suite = agent_suite(tmp_path, agent(settings="agent_settings.json", analysis_dir=ANALYSIS_DIR))
    (suite / "cases" / "c1" / "agent_settings.json").write_text(json.dumps({"sandbox": {"excludedCommands": "x"}}))
    out = tmp_path / "out"

    assert run(suite, out) == 2
    assert not (out / JOB).exists()


ENDINGS = {
    "exits": ({"mode": "ok"}, {}),
    "exits non-zero": ({"mode": "fail"}, {}),
    "times out": ({"mode": "sleep"}, {"timeout": 1}),
    "goes idle": ({"mode": "sleep"}, {"idle_timeout": 1}),
}


@pytest.mark.parametrize(("behaviour", "limits"), ENDINGS.values(), ids=list(ENDINGS))
def test_workspace_becomes_the_trial_run_dir_however_the_agent_ends(tmp_path, stubs, behaviour, limits):
    out = tmp_path / "out"
    trial = trial_dir(out, "c1", "baseline", 1)
    stubs.configure(stubs.claude, watch=[str(trial / "run")], **behaviour)

    assert run(agent_suite(tmp_path, agent(**limits)), out) == 0
    workspace = workspace_of(stubs, trial)
    [launch] = stubs.calls("claude")
    assert Path(launch["cwd"]) == workspace
    assert launch["watched"] == {str(trial / "run"): False}
    assert not workspace.exists()
    assert (trial / "run" / "answer.txt").read_text() == "42\n"
    session_id = read_json(trial / "trial.json")["session_id"]
    assert (trial / "run" / "logs" / f"{session_id}.jsonl").read_bytes() == stubs.session.read_bytes()
    assert "answer.txt" in seen_by_grader(trial)["outputs"]


def test_workspace_root_defaults_to_tmp_cdc_eval(tmp_path, stubs, monkeypatch):
    monkeypatch.delenv("CDC_EVAL_WORKSPACE")
    # A job id of its own keeps this run apart from any other under the shared default root.
    job = f"default-root-{uuid.uuid4().hex}"
    root = Path("/tmp/cdc-eval").resolve()
    suite = agent_suite(tmp_path, agent())

    try:
        assert main(["run", str(suite), "--out", str(tmp_path / "out"), "--job-id", job]) == 0
    finally:
        shutil.rmtree(root / job, ignore_errors=True)
    [launch] = stubs.calls("claude")
    assert Path(launch["cwd"]) == root / job / "c1" / "baseline" / "01"


def test_existing_workspace_refuses_the_job_before_any_trial(tmp_path, stubs):
    # Only the second trial's workspace is left over, so the check must come before the first launch.
    (stubs.workspace / JOB / "c1" / "baseline" / "02").mkdir(parents=True)
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(repeats=2)), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


def test_workspace_root_inside_the_suite_is_refused(tmp_path, stubs):
    suite = agent_suite(tmp_path, agent())
    stubs.monkeypatch.setenv("CDC_EVAL_WORKSPACE", str(suite.resolve() / "workspaces"))
    out = tmp_path / "out"

    assert run(suite, out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


def test_workspace_root_inside_a_hidden_path_is_refused(tmp_path, stubs):
    # ".." is tmp_path, which holds the workspace root the fixture sets.
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(), config={"hidden_paths": [".."]}), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


def test_settings_hide_the_suite_and_every_hidden_path_from_the_agent(tmp_path, stubs):
    papers = tmp_path / "papers" / "results"
    papers.mkdir(parents=True)
    suite = agent_suite(tmp_path, agent(), config={"hidden_paths": ["../papers/results"]})
    out = tmp_path / "out"

    assert run(suite, out) == 0
    settings = read_json(trial_dir(out, "c1", "baseline", 1) / "settings.json")
    deny, filesystem = settings["permissions"]["deny"], settings["sandbox"]["filesystem"]
    # The suite directory is hidden though suite.json does not list it.
    for hidden in (papers.resolve(), suite.resolve()):
        assert f"Read(/{hidden}/**)" in deny and f"Edit(/{hidden}/**)" in deny
        assert str(hidden) in filesystem["denyRead"] and str(hidden) in filesystem["denyWrite"]
    case = (suite / "cases" / "c1").resolve()
    assert f"Read(/{case}/graders/**)" in deny
    assert str(case / "graders") in filesystem["denyRead"]


@pytest.mark.parametrize("hidden_paths", [["../missing"], ".."], ids=["missing path", "not a list"])
def test_bad_hidden_paths_fail_the_suite_load(tmp_path, stubs, hidden_paths):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(), config={"hidden_paths": hidden_paths}), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


def test_settings_let_the_agent_write_in_its_workspace_but_not_the_trial(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    settings = read_json(trial / "settings.json")
    permissions, filesystem = settings["permissions"], settings["sandbox"]["filesystem"]
    workspace, run_dir = workspace_of(stubs, trial), (trial / "run").resolve()
    assert f"Edit(/{workspace}/**)" in permissions["allow"]
    assert str(workspace) in filesystem["allowWrite"]
    assert f"Edit(/{run_dir}/**)" not in permissions["allow"]
    assert str(run_dir) not in filesystem["allowWrite"]
    for protected in (workspace / ".nemo", workspace / "logs"):
        assert f"Edit(/{protected}/**)" in permissions["deny"]
        assert str(protected) in filesystem["denyWrite"]


def test_analysis_dir_lets_the_agent_run_the_helper_without_a_permission_prompt(tmp_path, stubs):
    stubs.use_helper()
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(analysis_dir=ANALYSIS_DIR)), out) == 0
    allow = read_json(trial_dir(out, "c1", "baseline", 1) / "settings.json")["permissions"]["allow"]
    # Excluded commands leave the sandbox and so face permission checks, which claude -p denies.
    assert f"Bash({stubs.helper.resolve()} *)" in allow


def test_without_analysis_dir_no_command_is_allowed_to_bash(tmp_path, stubs):
    stubs.use_helper()
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    allow = read_json(trial_dir(out, "c1", "baseline", 1) / "settings.json")["permissions"]["allow"]
    assert not [rule for rule in allow if rule.startswith("Bash(")]


@pytest.mark.parametrize("selected", ["c1", "c2/baseline"])
def test_only_probes_no_cluster_when_the_selected_trials_need_none(tmp_path, stubs, selected):
    stubs.use_helper()
    # A probe would fail and stop the run, so exit 0 shows it never happened.
    stubs.configure(stubs.helper, probe_exit=255)
    suite = agent_suite(tmp_path, agent())
    add_case(suite, "c2", [agent(), {"id": "cluster", "analysis_dir": ANALYSIS_DIR}], INSPECT)
    out = tmp_path / "out"

    assert run_only(suite, out, selected) == 0
    assert stubs.calls("probe") == [] and stubs.calls("register") == []
    assert len(stubs.calls("claude")) == 1


def test_agent_limits_default_to_twelve_hours_and_thirty_idle_minutes(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    record = read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")
    assert (record["timeout"], record["idle_timeout"]) == (43200, 1800)


@pytest.mark.parametrize(("variant_id", "idle_timeout"), [("baseline", 5), ("inherits", 5), ("shorter", 2.5)])
def test_idle_timeout_is_recorded_and_inherits_from_baseline(tmp_path, stubs, variant_id, idle_timeout):
    variants = [agent(idle_timeout=5), {"id": "inherits"}, {"id": "shorter", "idle_timeout": 2.5}]
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, *variants), out) == 0
    assert read_json(trial_dir(out, "c1", variant_id, 1) / "trial.json")["idle_timeout"] == idle_timeout


def test_agent_whose_session_log_goes_quiet_is_stopped_and_still_graded(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="sleep")
    out = tmp_path / "out"

    started = time.monotonic()
    assert run(agent_suite(tmp_path, agent(idle_timeout=1)), out) == 0
    # The stub sleeps 30 s after writing its log, and the 12 h timeout is far off; only an idle stop ends it now.
    assert time.monotonic() - started < 10
    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    assert record["status"] == "finished"
    assert "idle" in record["note"].lower() and "idle" in record["stopped"].lower()
    assert (trial / "reward.json").is_file()


def test_agent_whose_session_log_never_appears_is_stopped_when_idle(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="silent")
    out = tmp_path / "out"

    started = time.monotonic()
    assert run(agent_suite(tmp_path, agent(idle_timeout=1)), out) == 1
    assert time.monotonic() - started < 10
    record = read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")
    assert record["status"] == "error"
    assert "idle" in record["stopped"].lower()


def test_agent_that_keeps_writing_its_session_log_is_not_stopped_as_idle(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="append", seconds=2.5)
    out = tmp_path / "out"

    started = time.monotonic()
    assert run(agent_suite(tmp_path, agent(idle_timeout=1)), out) == 0
    # It outlives its idle timeout twice over, so only fresh log writes kept it running.
    assert time.monotonic() - started >= 2.5
    record = read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")
    assert record["status"] == "finished"
    assert "idle" not in record["note"].lower()
    assert record["stopped"] == ""


def test_harness_checks_in_on_a_running_agent(tmp_path, stubs, capfd, monkeypatch):
    monkeypatch.setattr("cdc_eval.launch.CHECK_IN_S", 0.3)
    stubs.configure(stubs.claude, mode="sleep", seconds=1.5)

    assert run(agent_suite(tmp_path, agent()), tmp_path / "out") == 0
    lines = capfd.readouterr().err.splitlines()
    assert any("c1/baseline/01" in line and "running" in line for line in lines)


def test_moving_the_workspace_leaves_no_empty_directories_behind(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    assert not (stubs.workspace / JOB).exists()


def test_agent_whose_subagent_keeps_working_is_not_stopped_as_idle(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="subagent", seconds=2.5)
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(idle_timeout=1)), out) == 0
    assert read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")["stopped"] == ""


def test_the_results_directory_outside_the_suite_is_hidden_from_the_agent(tmp_path, stubs):
    # Earlier jobs under the same --out hold their runs, evidence and scores.
    out = tmp_path / "elsewhere"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    settings = read_json(trial_dir(out, "c1", "baseline", 1) / "settings.json")
    results = out.resolve()
    assert f"Read(/{results}/**)" in settings["permissions"]["deny"]
    assert str(results) in settings["sandbox"]["filesystem"]["denyRead"]
    assert str(results) in settings["sandbox"]["filesystem"]["denyWrite"]


def test_earlier_session_transcripts_are_hidden_from_the_agent(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    settings = read_json(trial_dir(out, "c1", "baseline", 1) / "settings.json")
    projects = (stubs.config_dir / "projects").resolve()
    assert f"Read(/{projects}/**)" in settings["permissions"]["deny"]
    assert str(projects) in settings["sandbox"]["filesystem"]["denyRead"]


def test_a_hidden_file_is_denied_by_its_own_path(tmp_path, stubs):
    suite = agent_suite(tmp_path, agent())
    answer = tmp_path / "answer.toml"
    answer.write_text("")
    config = json.loads((suite / "suite.json").read_text())
    (suite / "suite.json").write_text(json.dumps({**config, "hidden_paths": [str(answer)]}))
    out = tmp_path / "out"

    assert run(suite, out) == 0
    deny = read_json(trial_dir(out, "c1", "baseline", 1) / "settings.json")["permissions"]["deny"]
    file = answer.resolve()
    assert f"Read(/{file})" in deny and f"Edit(/{file})" in deny
    assert f"Read(/{file}/**)" not in deny


def test_subagent_transcripts_are_kept_with_the_trial(tmp_path, stubs):
    stubs.configure(stubs.claude, mode="subagent", seconds=0.5)
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    logs = trial_dir(out, "c1", "baseline", 1) / "run" / "logs"
    assert (logs / "subagents" / "agent-1.jsonl").is_file()
