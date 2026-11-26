"""Read a suite directory into `Suite`, `Case` and `Variant` records."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path, PurePosixPath
from typing import Any

from cdc_eval import cheat_rules, cost, grader_types  # noqa: F401 - registers the built-in grader types
from cdc_eval.graders import load_case_graders, lookup
from cdc_eval.model import SOURCE_TYPES, Case, FetchItem, HarnessError, Source, Suite, Variant, inside_suite

BASELINE = "baseline"
NOT_INHERITED = ("id", "extra_prompt")
SUITE_PATH_FIELDS = ("settings", "rubric")
VARIANT_FIELDS = {
    "id",
    "extra_prompt",
    "model",
    "effort",
    "settings",
    "analysis_dir",
    "rubric",
    "repeats",
    "source",
    "graders",
    "max_turns",
    "timeout",
    "idle_timeout",
}
# Long enough for a full analysis; a hung agent is caught sooner by the idle limit.
DEFAULT_TIMEOUT_S = 12 * 60 * 60
# A live agent writes to its log at least once per Bash call, and Bash calls stop at 10 minutes.
DEFAULT_IDLE_TIMEOUT_S = 30 * 60
# Ids become directory names under the job directory.
SLUG = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*")
# A leading '-' would reach rsync as an option.
HOST_ALIAS = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
# rsync hands the remote path to a shell on the cluster, so it may hold nothing a shell would expand or split.
REMOTE_PATH = re.compile(r"/[A-Za-z0-9_@%+=:,./-]+")


def _read_json(path: Path) -> Any:
    if not path.is_file():
        raise HarnessError(f"missing {path}")
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as error:
        raise HarnessError(f"{path} is not valid JSON: {error}") from error


def _source(raw: Any, case_dir: Path, variant_id: str) -> Source:
    where = f"{case_dir.name}/{variant_id}"
    if not isinstance(raw, dict) or raw.get("type") not in SOURCE_TYPES:
        raise HarnessError(f"{where}: source.type must be one of {', '.join(SOURCE_TYPES)}")
    if raw["type"] == "agent_run":
        return Source("agent_run", split_by=_split_by(raw.get("split_by", "dataset"), where))
    if not isinstance(raw.get("path"), str) or not raw["path"]:
        raise HarnessError(f"{where}: a {raw['type']} source needs a path string")
    path = (case_dir / raw["path"]).resolve()
    fetch = _fetch_items(raw.get("fetch", []), path, where)
    # A source that is fetched may not exist until `cdc-eval fetch` has run.
    if not fetch and not path.exists():
        raise HarnessError(f"{where}: source path {path} does not exist")
    return Source(raw["type"], path, fetch, _split_by(raw.get("split_by", "dataset"), where))


def _split_by(raw: Any, where: str) -> str:
    # The name becomes part of an HDF5 path, so it cannot hold a separator.
    if not isinstance(raw, str) or not raw or "/" in raw:
        raise HarnessError(f"{where}: source.split_by must be a column name")
    return raw


def _fetch_item(raw: Any, path: Path, where: str) -> FetchItem:
    if not isinstance(raw, dict) or not all(isinstance(raw.get(key), str) for key in ("remote", "to")):
        raise HarnessError(f"{where}: each fetch entry needs a remote and a to path string")
    remote, to = raw["remote"], raw["to"]
    if not REMOTE_PATH.fullmatch(remote) or ".." in remote.split("/") or remote.endswith("/"):
        raise HarnessError(
            f"{where}: fetch remote {remote!r} must be an absolute file path of plain characters with no '..'"
        )
    local = (path / to).resolve()
    if local == path or not local.is_relative_to(path):
        raise HarnessError(f"{where}: fetch to {to!r} must be a relative path inside the source path {path}")
    return FetchItem(remote, to)


def _fetch_items(raw: Any, path: Path, where: str) -> tuple[FetchItem, ...]:
    if not isinstance(raw, list):
        raise HarnessError(f"{where}: source.fetch must be a list")
    items = tuple(_fetch_item(item, path, where) for item in raw)
    targets = [(path / item.to).resolve() for item in items]
    if len(set(targets)) < len(targets):
        raise HarnessError(f"{where}: two fetch entries write the same file")
    return items


def _grader_names(raw: Any, where: str) -> tuple[str, ...]:
    if not isinstance(raw, list) or not all(isinstance(name, str) for name in raw):
        raise HarnessError(f"{where}: graders must be a list of grader names")
    return tuple(raw)


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _seconds(fields: dict, key: str, default: float, where: str) -> float:
    value = fields.get(key, default)
    if not (_is_number(value) and 0 < value < float("inf")):
        raise HarnessError(f"{where}: {key} must be a positive number of seconds")
    return value


def _limits(fields: dict, where: str) -> tuple[int | None, float, float]:
    max_turns = fields.get("max_turns")
    if max_turns is not None and not (isinstance(max_turns, int) and not isinstance(max_turns, bool) and max_turns > 0):
        raise HarnessError(f"{where}: max_turns must be a positive integer")
    timeout = _seconds(fields, "timeout", DEFAULT_TIMEOUT_S, where)
    return max_turns, timeout, _seconds(fields, "idle_timeout", DEFAULT_IDLE_TIMEOUT_S, where)


def _variant(raw: dict, baseline: dict, case_dir: Path, suite_dir: Path) -> Variant:
    inherited = {k: v for k, v in baseline.items() if k not in NOT_INHERITED}
    fields = {**inherited, **raw}
    paths = {f: inside_suite(fields[f], case_dir, suite_dir, f) for f in SUITE_PATH_FIELDS if fields.get(f)}
    repeats = fields.get("repeats", 1)
    if not isinstance(repeats, int) or repeats < 1:
        raise HarnessError(f"{case_dir.name}/{raw['id']}: repeats must be a positive integer")
    max_turns, timeout, idle_timeout = _limits(fields, f"{case_dir.name}/{raw['id']}")
    return Variant(
        id=raw["id"],
        source=_source(fields.get("source"), case_dir, raw["id"]),
        graders=_grader_names(fields.get("graders", []), f"{case_dir.name}/{raw['id']}"),
        repeats=repeats,
        extra_prompt=raw.get("extra_prompt"),
        model=fields.get("model"),
        effort=fields.get("effort"),
        settings=paths.get("settings"),
        rubric=paths.get("rubric"),
        analysis_dir=fields.get("analysis_dir"),
        max_turns=max_turns,
        timeout=timeout,
        idle_timeout=idle_timeout,
    )


def _check_variant_keys(raw: dict, case_id: str) -> None:
    if not isinstance(raw.get("id"), str) or not SLUG.fullmatch(raw["id"]):
        raise HarnessError(f"{case_id}: variant id {raw.get('id')!r} must be letters, digits, '.', '_' or '-'")
    unknown = sorted(set(raw) - VARIANT_FIELDS)
    if unknown:
        raise HarnessError(f"{case_id}/{raw['id']}: unknown fields {', '.join(unknown)}")


def _raw_variants(case_dir: Path) -> list[dict]:
    raw_variants = _read_json(case_dir / "variants.json")
    if not isinstance(raw_variants, list) or not all(isinstance(v, dict) for v in raw_variants):
        raise HarnessError(f"{case_dir / 'variants.json'} must be a list of objects")
    for raw in raw_variants:
        _check_variant_keys(raw, case_dir.name)
    ids = [v["id"] for v in raw_variants]
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    if duplicates:
        raise HarnessError(f"{case_dir.name}: duplicate variant ids {', '.join(duplicates)}")
    if BASELINE not in ids:
        raise HarnessError(f"{case_dir.name}: no variant with id {BASELINE!r}")
    return raw_variants


def _case(case_dir: Path, suite_dir: Path) -> Case:
    if not SLUG.fullmatch(case_dir.name):
        raise HarnessError(f"case directory name {case_dir.name!r} must be letters, digits, '.', '_' or '-'")
    task = case_dir / "task.md"
    if not task.is_file():
        raise HarnessError(f"missing {task}")
    raw_variants = _raw_variants(case_dir)
    baseline = next(v for v in raw_variants if v["id"] == BASELINE)

    load_case_graders(case_dir.name, case_dir, suite_dir)
    variants = tuple(_variant(raw, baseline, case_dir, suite_dir) for raw in raw_variants)
    for variant in variants:
        for name in variant.graders:
            lookup(case_dir.name, name)
    return Case(case_dir.name, case_dir, task.read_text(), variants)


def _nemo_helper(config: dict, suite_dir: Path) -> Path | None:
    # The helper's location differs by machine, so the environment overrides the suite file.
    from_environment = os.environ.get("NEMO_SSH_HELPER")
    if from_environment:
        return Path(from_environment).resolve()
    raw = config.get("nemo_helper")
    if raw is None or raw == "":
        return None
    if not isinstance(raw, str):
        raise HarnessError(f"{suite_dir / 'suite.json'}: nemo_helper must be a path string")
    return (suite_dir / raw).resolve()


def _allowed_paths(config: dict, suite_file: Path) -> tuple[str, ...]:
    raw = config.get("nemo_allowed_paths", [])
    if not isinstance(raw, list) or not all(isinstance(p, str) and p.startswith("/") for p in raw):
        raise HarnessError(f"{suite_file}: nemo_allowed_paths must be a list of absolute cluster paths")
    return tuple(raw)


def _below(path: str, allowed: tuple[str, ...]) -> bool:
    return any(PurePosixPath(path).is_relative_to(root) for root in allowed)


def _check_analysis_dir(variant: Variant, where: str, allowed: tuple[str, ...], suite_file: Path) -> None:
    raw = variant.analysis_dir
    if raw is None:
        return
    # The path reaches the guard's registration and the agent's prompt, so it holds only plain characters.
    if not isinstance(raw, str) or not REMOTE_PATH.fullmatch(raw) or ".." in raw.split("/"):
        raise HarnessError(f"{where}: analysis_dir {raw!r} must be an absolute cluster path of plain characters")
    if not _below(raw, allowed):
        raise HarnessError(f"{where}: analysis_dir {raw} is outside nemo_allowed_paths in {suite_file}")


def _check_remotes(cases: tuple[Case, ...], allowed: tuple[str, ...], suite_file: Path) -> None:
    for case in cases:
        for variant in case.variants:
            where = f"{case.id}/{variant.id}"
            outside = [i.remote for i in variant.source.fetch if not _below(i.remote, allowed)]
            if outside:
                raise HarnessError(f"{where}: fetch remote {outside[0]} is outside nemo_allowed_paths in {suite_file}")
            _check_analysis_dir(variant, where, allowed, suite_file)


def _hidden_paths(config: dict, suite_dir: Path) -> tuple[Path, ...]:
    raw = config.get("hidden_paths", [])
    if not isinstance(raw, list) or not all(isinstance(p, str) and p for p in raw):
        raise HarnessError(f"{suite_dir / 'suite.json'}: hidden_paths must be a list of paths relative to the suite")
    paths = [(suite_dir / p).resolve() for p in raw]
    missing = [str(p) for p in paths if not p.exists()]
    if missing:
        raise HarnessError(f"{suite_dir / 'suite.json'}: hidden path {missing[0]} does not exist")
    return tuple(dict.fromkeys([suite_dir, *paths]))


def load_suite(suite_dir: Path) -> Suite:
    suite_dir = suite_dir.resolve()
    config = _read_json(suite_dir / "suite.json")
    if not isinstance(config, dict):
        raise HarnessError(f"{suite_dir / 'suite.json'} must be an object")
    nemo_host = config.get("nemo_host", "nemo")
    if not isinstance(nemo_host, str) or not HOST_ALIAS.fullmatch(nemo_host):
        raise HarnessError(f"{suite_dir / 'suite.json'}: nemo_host must be an SSH host alias")
    cases_dir = suite_dir / "cases"
    case_dirs = sorted(p for p in cases_dir.iterdir() if p.is_dir()) if cases_dir.is_dir() else []
    if not case_dirs:
        raise HarnessError(f"no cases under {cases_dir}")
    allowed = _allowed_paths(config, suite_dir / "suite.json")
    cases = tuple(_case(case_dir, suite_dir) for case_dir in case_dirs)
    _check_remotes(cases, allowed, suite_dir / "suite.json")
    return Suite(
        name=config.get("name", suite_dir.name),
        dir=suite_dir,
        nemo_allowed_paths=allowed,
        cases=cases,
        nemo_helper=_nemo_helper(config, suite_dir),
        nemo_host=nemo_host,
        hidden_paths=_hidden_paths(config, suite_dir),
    )
