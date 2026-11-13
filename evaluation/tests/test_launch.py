import json
import shutil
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
}
with open(config["events"], "a") as handle:
    handle.write(json.dumps(call) + "\\n")
Path("answer.txt").write_text("42\\n")
if config["mode"] != "no_log":
    session = argv[argv.index("--session-id") + 1]
    # No fallback to ~/.claude: a harness that drops CLAUDE_CONFIG_DIR must not write into the real one.
    log = Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects" / "-stub-project" / f"{session}.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(config["session"], log)
if config["mode"] == "sleep":
    time.sleep(30)
sys.exit(3 if config["mode"] == "fail" else 0)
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
    monkeypatch.setenv("CDC_EVAL_CLAUDE", str(claude))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(config_dir))
    monkeypatch.delenv("NEMO_SSH_HELPER", raising=False)
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    return Stubs(events, claude, helper, register, config_dir, session, monkeypatch)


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


def launch_in(stubs: Stubs, trial: Path) -> dict:
    [launch] = [call for call in stubs.calls("claude") if Path(call["cwd"]) == (trial / "run").resolve()]
    return launch


def test_claude_is_launched_in_the_trial_run_dir_with_the_prompt_on_stdin(tmp_path, stubs):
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
    + [("timeout", 0), ("timeout", -1), ("timeout", "60")],
)
def test_non_positive_or_mistyped_limit_is_a_harness_error(tmp_path, stubs, field, value):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent(**{field: value})), out) == 2
    assert not (out / JOB).exists()
    assert stubs.calls("claude") == []


def test_settings_deny_every_cases_graders_and_reference_and_allow_writes_to_the_trial(tmp_path, stubs):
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
    run_dir = (trial / "run").resolve()
    other_run_dir = (trial_dir(out, "c2", "baseline", 1) / "run").resolve()
    permissions, filesystem = settings["permissions"], settings["sandbox"]["filesystem"]

    assert (settings["env"], settings["sandbox"]["enabled"]) == ({"KEEP": "1"}, True)
    assert "Bash(rm:*)" in permissions["deny"] and "Bash(ls:*)" in permissions["allow"]
    assert "~/.ssh" in filesystem["denyRead"] and "/tmp/own" in filesystem["allowWrite"]
    for case in cases:
        for hidden in ("graders", "reference"):
            assert f"Read(/{case}/{hidden}/**)" in permissions["deny"]
            assert str(case / hidden) in filesystem["denyRead"]
    assert f"Edit(/{run_dir}/**)" in permissions["allow"]
    assert str(run_dir) in filesystem["allowWrite"]
    assert f"Edit(/{other_run_dir}/**)" not in permissions["allow"]
    assert str(other_run_dir) not in filesystem["allowWrite"]


def test_settings_are_written_even_when_the_variant_names_none(tmp_path, stubs):
    out = tmp_path / "out"

    assert run(agent_suite(tmp_path, agent()), out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    settings = read_json(trial / "settings.json")
    case = (tmp_path / "suite" / "cases" / "c1").resolve()
    assert f"Read(/{case}/graders/**)" in settings["permissions"]["deny"]
    assert str((trial / "run").resolve()) in settings["sandbox"]["filesystem"]["allowWrite"]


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
    assert Path(registration["cwd"]) == (trial / "run").resolve()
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
    assert Path(launch["cwd"]) == (first / "run").resolve()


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
    run_dir = (trial / "run").resolve()
    assert (sandbox["enabled"], sandbox["failIfUnavailable"], sandbox["allowUnsandboxedCommands"]) == (
        True,
        True,
        False,
    )
    assert sandbox["excludedCommands"] == [f"{stubs.helper.resolve()} *"]
    # The guard's registrations live in the run directory with plugin versions that keep them beside the session.
    assert str(run_dir / ".nemo") in sandbox["filesystem"]["denyWrite"]
    deny = read_json(trial / "settings.json")["permissions"]["deny"]
    assert f"Edit(/{run_dir}/.nemo/**)" in deny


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
    logs = (trial / "run" / "logs").resolve()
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
