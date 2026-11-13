import json
import subprocess
from pathlib import Path

import pytest

from cdc_eval.cli import main
from tests.suite_fixtures import INSPECT, add_case, baseline, new_suite, run, seen_by_grader, trial_dir


def fake_helper(tmp_path: Path) -> tuple[Path, Path]:
    """Stand in for `nemo_ssh.sh`: record the call, then run the remote command on this machine."""
    calls = tmp_path / "helper_calls.log"
    helper = tmp_path / "nemo_ssh.sh"
    helper.write_text(f'#!/bin/sh\necho "$@" >> "{calls}"\nshift\nexec "$@"\n')
    helper.chmod(0o755)
    return helper, calls


def cluster_file(tmp_path: Path) -> Path:
    remote = tmp_path / "cluster" / "outputs" / "composition.csv"
    remote.parent.mkdir(parents=True)
    remote.write_text("cell_type,n\nAstrocyte,4\n")
    return remote


def suite_with_fetch(tmp_path: Path, remote: str, to: str = "outputs/composition.csv", config: dict | None = None):
    suite = new_suite(tmp_path)
    allowed = {"nemo_allowed_paths": [str(tmp_path / "cluster"), "/nemo/lab"]}
    (suite / "suite.json").write_text(json.dumps({"name": "demo", **allowed, **(config or {})}))
    source = {"type": "artifacts", "path": "pulled", "fetch": [{"remote": remote, "to": to}]}
    case = add_case(suite, "c1", [baseline(source=source, graders=["inspect"])], INSPECT)
    return suite, case / "pulled"


@pytest.fixture
def no_helper(monkeypatch):
    monkeypatch.delenv("NEMO_SSH_HELPER", raising=False)


def test_fetch_copies_the_named_file_through_the_helper(tmp_path, monkeypatch):
    helper, calls = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    remote = cluster_file(tmp_path)
    suite, pulled = suite_with_fetch(tmp_path, str(remote))

    assert main(["fetch", str(suite)]) == 0

    assert (pulled / "outputs" / "composition.csv").read_text() == remote.read_text()
    [call] = calls.read_text().splitlines()
    assert call.split()[0] == "nemo"
    assert str(remote) in call


def test_fetch_takes_the_helper_and_host_from_suite_json(tmp_path, no_helper):
    helper, calls = fake_helper(tmp_path)
    remote = cluster_file(tmp_path)
    suite, pulled = suite_with_fetch(tmp_path, str(remote), config={"nemo_helper": str(helper), "nemo_host": "nemo2"})

    assert main(["fetch", str(suite)]) == 0

    assert (pulled / "outputs" / "composition.csv").is_file()
    assert calls.read_text().split()[0] == "nemo2"


def test_fetch_without_a_helper_is_a_harness_error(tmp_path, no_helper, capfd):
    suite, pulled = suite_with_fetch(tmp_path, str(cluster_file(tmp_path)))

    assert main(["fetch", str(suite)]) == 2

    assert "NEMO_SSH_HELPER" in capfd.readouterr().err
    assert not pulled.exists()


def test_fetch_reports_a_file_the_helper_could_not_copy(tmp_path, monkeypatch, capfd):
    helper, _ = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    missing = tmp_path / "cluster" / "absent.csv"
    suite, _ = suite_with_fetch(tmp_path, str(missing))

    assert main(["fetch", str(suite)]) == 2

    assert str(missing) in capfd.readouterr().err


def test_run_does_not_fetch_and_names_the_fetch_command_when_a_file_is_missing(tmp_path, monkeypatch, capfd):
    helper, calls = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    suite, _ = suite_with_fetch(tmp_path, str(cluster_file(tmp_path)))

    assert run(suite, tmp_path / "out") == 2

    assert "cdc-eval fetch" in capfd.readouterr().err
    assert not calls.exists()


def test_run_grades_fetched_files_with_no_helper_and_no_subprocess(tmp_path, monkeypatch):
    helper, _ = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    suite, _ = suite_with_fetch(tmp_path, str(cluster_file(tmp_path)))
    assert main(["fetch", str(suite)]) == 0
    monkeypatch.delenv("NEMO_SSH_HELPER")

    def refuse(*args, **kwargs):
        raise AssertionError(f"a subprocess was started: {args}")

    monkeypatch.setattr(subprocess, "Popen", refuse)
    out = tmp_path / "out"

    assert run(suite, out) == 0
    assert seen_by_grader(trial_dir(out, "c1", "baseline", 1))["outputs"] == ["outputs/composition.csv"]


@pytest.mark.parametrize(
    ("remote", "to"),
    [
        ("/nemo/lab/run/out.csv", "../escaped.csv"),
        ("/nemo/lab/run/out.csv", "/tmp/absolute.csv"),
        ("lab/run/out.csv", "out.csv"),
        ("/nemo/lab/../other/out.csv", "out.csv"),
        ("/nemo/lab/$(id)/out.csv", "out.csv"),
        ("/nemo/lab/run dir/out.csv", "out.csv"),
        ("/nemo/lab/run/outputs/", "outputs"),
    ],
    ids=[
        "to-escapes",
        "to-absolute",
        "remote-relative",
        "remote-dotdot",
        "remote-substitution",
        "remote-space",
        "remote-directory",
    ],
)
def test_unsafe_fetch_paths_are_refused_before_anything_is_copied(tmp_path, monkeypatch, remote, to):
    helper, calls = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    suite, _ = suite_with_fetch(tmp_path, remote, to)

    assert main(["fetch", str(suite)]) == 2
    assert not calls.exists()


def test_fetch_copies_the_file_a_remote_symlink_points_at(tmp_path, monkeypatch):
    helper, _ = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    target = cluster_file(tmp_path)
    link = target.with_name("published.csv")
    link.symlink_to(target)
    suite, pulled = suite_with_fetch(tmp_path, str(link))

    assert main(["fetch", str(suite)]) == 0

    copied = pulled / "outputs" / "composition.csv"
    assert not copied.is_symlink()
    assert copied.read_text() == target.read_text()


def test_fetch_refuses_a_remote_directory_and_leaves_nothing_behind(tmp_path, monkeypatch):
    helper, _ = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    suite, pulled = suite_with_fetch(tmp_path, str(cluster_file(tmp_path).parent))

    assert main(["fetch", str(suite)]) == 2
    assert not (pulled / "outputs" / "composition.csv").exists()


def test_two_fetch_entries_for_one_local_file_are_refused(tmp_path, monkeypatch):
    helper, calls = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    suite, _ = suite_with_fetch(tmp_path, str(cluster_file(tmp_path)))
    variants = json.loads((suite / "cases" / "c1" / "variants.json").read_text())
    variants[0]["source"]["fetch"].append({"remote": "/nemo/lab/other.csv", "to": "outputs/./composition.csv"})
    (suite / "cases" / "c1" / "variants.json").write_text(json.dumps(variants))

    assert main(["fetch", str(suite)]) == 2
    assert not calls.exists()


def test_remote_outside_the_allowed_paths_is_refused(tmp_path, monkeypatch, capfd):
    helper, calls = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    remote = cluster_file(tmp_path)
    suite, pulled = suite_with_fetch(tmp_path, str(remote), config={"nemo_allowed_paths": ["/nemo/lab/evals"]})

    assert main(["fetch", str(suite)]) == 2

    assert "nemo_allowed_paths" in capfd.readouterr().err
    assert not calls.exists()
    assert not pulled.exists()


def test_host_alias_that_rsync_would_read_as_an_option_is_refused(tmp_path, monkeypatch):
    helper, calls = fake_helper(tmp_path)
    monkeypatch.setenv("NEMO_SSH_HELPER", str(helper))
    suite, _ = suite_with_fetch(tmp_path, str(cluster_file(tmp_path)), config={"nemo_host": "--remove-source-files"})

    assert main(["fetch", str(suite)]) == 2
    assert not calls.exists()


def test_missing_source_stops_the_run_before_a_job_directory_is_written(tmp_path, no_helper):
    suite, _ = suite_with_fetch(tmp_path, str(cluster_file(tmp_path)))
    out = tmp_path / "out"

    assert run(suite, out) == 2
    assert not (out / "job").exists()
