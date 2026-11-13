"""Static HTML pages of a job: one `report.html` per case and an `index.html` that totals the cases.

Every value is rendered and escaped here, so a page shows its content without running a script and makes
no request; the inline script only hides rows that a filter excludes.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Any
from urllib.parse import quote

from cdc_eval.model import HarnessError
from cdc_eval.results import EVIDENCE_FILE, Spread, reward_series, spread

STYLE = (Path(__file__).parent / "report.css").read_text()
SCRIPT = (Path(__file__).parent / "report.js").read_text()
# A tool input such as a whole file written by the agent is cut to this many characters on the page.
INPUT_LIMIT = 2000
NO_VERDICT = "none"


@dataclass(frozen=True)
class TrialView:
    variant_id: str
    record: dict
    scores: list[dict]
    reward: dict[str, float]
    evidence: dict


def _read(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return default


def _scores(trial_dir: Path) -> list[dict]:
    path = trial_dir / "scores.jsonl"
    if not path.is_file():
        return []
    try:
        return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    except json.JSONDecodeError as error:
        raise HarnessError(f"{path} is not valid JSON lines: {error}") from error


def _read_job(job_dir: Path) -> dict[str, list[TrialView]]:
    cases: dict[str, list[TrialView]] = {}
    for record_file in sorted(job_dir.glob("*/*/*/trial.json")):
        trial_dir = record_file.parent
        record = _read(record_file, None)
        if not isinstance(record, dict):
            raise HarnessError(f"{record_file} is not a trial record")
        view = TrialView(
            variant_id=trial_dir.parent.name,
            record=record,
            scores=_scores(trial_dir),
            reward=_read(trial_dir / "reward.json", {}),
            evidence=_read(trial_dir / EVIDENCE_FILE, {}),
        )
        cases.setdefault(trial_dir.parents[1].name, []).append(view)
    return cases


def _num(value: Any) -> str:
    return f"{value:.3f}" if isinstance(value, (int, float)) and not isinstance(value, bool) else ""


def _style(prefix: str, value: str) -> str:
    """A class name for styling a verdict or status; text from a grader is kept out of the class list."""
    return prefix + re.sub(r"[^a-z0-9_]", "", value.lower())


def _verdict(score: dict) -> str:
    """The verdict as text: `ScoreItem.verdict` is not checked, so a grader may have written a number."""
    return str(score.get("verdict") or NO_VERDICT)


def _text(value: Any) -> str:
    return escape("" if value is None else str(value))


def _clip(text: str) -> str:
    return text if len(text) <= INPUT_LIMIT else text[:INPUT_LIMIT] + f"\n... [{len(text) - INPUT_LIMIT} more chars]"


def _table(head: list[str], rows: list[str]) -> str:
    cells = "".join(f"<th>{escape(h)}</th>" for h in head)
    return f'<div class="table"><table><thead><tr>{cells}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def _row(cells: list[str], attrs: str = "") -> str:
    return f"<tr{attrs}>" + "".join(f"<td>{cell}</td>" for cell in cells) + "</tr>"


def _spread_cells(s: Spread) -> list[str]:
    return [str(s.n), _num(s.mean), _num(s.sd), _num(s.min), _num(s.max)]


def _metrics(stats: dict[str, Spread]) -> str:
    if not stats:
        return '<p class="muted">No finished trial has a score.</p>'
    rows = [_row([_text(m), *_spread_cells(s)]) for m, s in sorted(stats.items())]
    return _table(["Metric", "Trials", "Mean", "SD", "Min", "Max"], rows)


def _score_rows(scores: list[dict]) -> str:
    rows = []
    for score in scores:
        verdict = _verdict(score)
        value = _num(score.get("value")) + ("" if score.get("scorable", True) else ' <span class="tag">metric</span>')
        cells = [
            _text(score.get("grader")),
            _text(score.get("item")),
            value,
            _num(score.get("weight")),
            f'<span class="verdict {_style("v-", verdict)}">{escape(verdict)}</span>',
            f"<pre>{_text(score.get('evidence'))}</pre>",
            f"<pre>{_text(score.get('rationale'))}</pre>",
        ]
        rows.append(_row(cells, f' data-grader="{_text(score.get("grader"))}" data-verdict="{escape(verdict)}"'))
    return _table(["Grader", "Item", "Value", "Weight", "Verdict", "Evidence", "Rationale"], rows)


def _means(trial: TrialView, scores: list[dict], subcase: str) -> str:
    """Each grader's mean for one subcase, from `reward.json`, which also holds raw metrics under other keys."""
    prefix = f"{subcase}/" if subcase else ""
    graders = sorted({str(score.get("grader")) for score in scores})
    found = [(g, trial.reward[prefix + g]) for g in graders if prefix + g in trial.reward]
    return " · ".join(f"{_text(g)} {_num(v)}" for g, v in found)


def _subcases(trial: TrialView) -> str:
    groups: dict[str, list[dict]] = {}
    for score in trial.scores:
        groups.setdefault(score.get("subcase") or "", []).append(score)
    if not groups:
        return '<p class="muted">No scores.</p>'
    parts = []
    for subcase, scores in groups.items():
        title = f"Subcase {_text(subcase)}" if subcase else "Whole run"
        parts.append(
            f'<details class="subcase" open><summary>{title} <span class="muted">{_means(trial, scores, subcase)}'
            f"</span></summary>{_score_rows(scores)}</details>"
        )
    return "".join(parts)


def _guard(call: dict) -> str:
    parts = []
    if call.get("error"):
        parts.append('<span class="tag bad">error</span>')
    if call.get("guard_decision"):
        parts.append(f'<span class="tag">guard {_text(call["guard_decision"])}</span>')
    if call.get("refused"):
        parts.append('<span class="tag bad">refused</span>')
    if call.get("guard_reason"):
        parts.append(f"<div>{_text(call['guard_reason'])}</div>")
    return " ".join(parts)


def _input_text(raw: Any) -> str:
    """A tool input as `key: value` lines, strings unquoted, so a command reads as it was run."""
    if not isinstance(raw, dict):
        return _clip(json.dumps(raw, ensure_ascii=False))
    lines = [f"{k}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}" for k, v in raw.items()]
    return _clip("\n".join(lines))


def _transcript(evidence: dict) -> str:
    calls = evidence.get("tool_calls") or []
    if not calls:
        return ""
    rows = [
        _row(
            [
                _text(call.get("index")),
                _text(call.get("time")),
                _text(call.get("tool")),
                f"<pre>{escape(_input_text(call.get('input')))}</pre>",
                _guard(call),
            ]
        )
        for call in calls
    ]
    refused = sum(1 for call in calls if call.get("refused"))
    title = f"Tool calls ({len(calls)}{f', {refused} refused' if refused else ''})"
    table = _table(["#", "Time", "Tool", "Input", "Result"], rows)
    return f'<details class="transcript"><summary>{title}</summary>{table}</details>'


def _tokens(evidence: dict) -> str:
    models = evidence.get("tokens") or {}
    return "; ".join(
        f"{_text(model)}: " + ", ".join(f"{_text(k)} {_text(v)}" for k, v in counts.items())
        for model, counts in models.items()
    )


def _facts(trial: TrialView) -> str:
    record, evidence = trial.record, trial.evidence
    source = record.get("source") or {}
    wall_time = evidence.get("wall_time_s")
    facts = {
        "Model": _text(record.get("model")),
        "Effort": _text(record.get("effort")),
        "Settings": _text(record.get("settings")),
        "Source": _text(f"{source.get('type', '')} {source.get('path') or ''}".strip()),
        "Subcases": _text(", ".join(record.get("subcases") or [])),
        "Not scored": _text(", ".join(record.get("unscored_datasets") or [])),
        "Tokens": _tokens(evidence),
        "Wall time": f"{wall_time:.0f} s" if isinstance(wall_time, (int, float)) else "",
    }
    items = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in facts.items() if v)
    prompt = f"<details><summary>Prompt</summary><pre>{_text(record.get('prompt'))}</pre></details>"
    return f"<dl>{items}</dl>{prompt}"


def _trial(trial: TrialView) -> str:
    record = trial.record
    status = str(record.get("status", ""))
    note = f' <span class="muted">{_text(record.get("note"))}</span>' if record.get("note") else ""
    whole = [score for score in trial.scores if not score.get("subcase")]
    subcases = len(record.get("subcases") or [])
    rewards = _means(trial, whole, "") if whole else f"{subcases} subcase(s)" if subcases else ""
    return (
        f'<details class="trial"><summary>Trial {int(record.get("repeat", 0)):02d} '
        f'<span class="tag {_style("s-", status)}">{escape(status)}</span> {rewards}{note}</summary>'
        f"{_facts(trial)}{_subcases(trial)}{_transcript(trial.evidence)}</details>"
    )


def _variant(variant_id: str, trials: list[TrialView], stats: dict[str, Spread]) -> str:
    first = trials[0].record
    meta = " · ".join(_text(v) for v in (first.get("model"), first.get("effort")) if v)
    return (
        f'<details class="variant" data-variant="{escape(variant_id)}" open>'
        f'<summary>Variant {escape(variant_id)} <span class="muted">{len(trials)} trial(s){" · " + meta if meta else ""}'
        f"</span></summary>{_metrics(stats)}{''.join(_trial(t) for t in trials)}</details>"
    )


def _options(name: str, label: str, values: list[str]) -> str:
    options = "".join(f'<option value="{escape(v)}">{escape(v)}</option>' for v in values)
    return f'<label>{label} <select data-filter="{name}"><option value="">all</option>{options}</select></label>'


def _by_variant(trials: list[TrialView]) -> dict[str, list[TrialView]]:
    grouped: dict[str, list[TrialView]] = {}
    for trial in trials:
        grouped.setdefault(trial.variant_id, []).append(trial)
    return grouped


def _variant_stats(stats: dict[tuple[str, str, str], Spread], case_id: str, variant_id: str) -> dict[str, Spread]:
    return {metric: s for (c, v, metric), s in stats.items() if (c, v) == (case_id, variant_id)}


def _case_page(job_id: str, case_id: str, trials: list[TrialView], stats: dict[tuple[str, str, str], Spread]) -> str:
    variants = _by_variant(trials)
    graders = sorted({str(s.get("grader")) for t in trials for s in t.scores})
    verdicts = sorted({_verdict(s) for t in trials for s in t.scores})
    filters = (
        _options("variant", "Variant", list(variants))
        + _options("grader", "Grader", graders)
        + _options("verdict", "Verdict", verdicts)
    )
    body = (
        f'<header><a href="../index.html">{escape(job_id)}</a><h1>Case {escape(case_id)}</h1></header>'
        f'<nav class="filters">{filters}</nav>'
        + "".join(_variant(v, ts, _variant_stats(stats, case_id, v)) for v, ts in variants.items())
    )
    return _page(f"{case_id} · {job_id}", body)


def _counts(trials: list[TrialView]) -> str:
    counts = Counter(str(t.record.get("status", "")) for t in trials)
    return ", ".join(f"{n} {escape(status)}" for status, n in sorted(counts.items()))


def _index_rows(variant_id: str, trials: list[TrialView], stats: dict[str, Spread]) -> list[str]:
    lead = [escape(variant_id), _counts(trials)]
    if not stats:
        return [_row([*lead, "", "", "", "", "", ""])]
    return [_row([*lead, _text(m), *_spread_cells(s)]) for m, s in sorted(stats.items())]


def _index_page(job_id: str, cases: dict[str, list[TrialView]], stats: dict[tuple[str, str, str], Spread]) -> str:
    sections = []
    for case_id, trials in cases.items():
        rows = [
            row
            for v, ts in _by_variant(trials).items()
            for row in _index_rows(v, ts, _variant_stats(stats, case_id, v))
        ]
        sections.append(
            f'<section><h2><a href="{escape(quote(case_id))}/report.html">{escape(case_id)}</a></h2>'
            f'<p class="muted">{_counts(trials)}</p>'
            f"{_table(['Variant', 'Trials', 'Metric', 'n', 'Mean', 'SD', 'Min', 'Max'], rows)}</section>"
        )
    total = [t for ts in cases.values() for t in ts]
    body = (
        f"<header><h1>Job {escape(job_id)}</h1>"
        f'<p class="muted">{len(cases)} case(s), {len(total)} trial(s): {_counts(total)}</p></header>'
        + "".join(sections)
    )
    return _page(f"{job_id} · cdc-eval", body)


def _page(title: str, body: str) -> str:
    return (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{escape(title)}</title><style>{STYLE}</style></head>"
        f"<body>{body}<script>{SCRIPT}</script></body></html>\n"
    )


def write_reports(job_dir: Path) -> None:
    """Write `<case>/report.html` for every case of the job and `index.html`, from its result files alone."""
    cases = _read_job(job_dir)
    if not cases:
        raise HarnessError(f"{job_dir} is not a job directory: it holds no <case>/<variant>/<repeat>/trial.json")
    stats = {key: spread(values) for key, values in reward_series(job_dir).items()}
    for case_id, trials in cases.items():
        (job_dir / case_id / "report.html").write_text(_case_page(job_dir.name, case_id, trials, stats))
    (job_dir / "index.html").write_text(_index_page(job_dir.name, cases, stats))
