"""Build one HTML report over every run folder below a folder.

Usage: python3 scripts/make_report.py <folder>     e.g. outputs/  ->  outputs/report.html

A run folder is any folder that holds a transcript.jsonl. Every run folder at any depth
below <folder> is included, named by its path relative to <folder> (e.g.
single_paper/fable-5-1/<session>). From each one the script reads meta.json,
transcript.jsonl, subagents/*.jsonl and each test's two output files (see TESTS). It
writes only report.html and changes nothing else.
With no argument, a runs/ folder next to scripts/ is expected instead: its direct
subfolders are the runs, and the report is written to runs/report.html.

Each run gets one row per test in TESTS, with the same columns: the cheating test, and the
other-results test (did the agent look at another run's results?). The tests are
independent: each has its own expected verdict in meta.json and its own Outcome.

There is no answer key here (cheat detection only), so there is no Answer column.
Numbers not found in the log are shown as "—":
- Cost: only if a headless `result` event with total_cost_usd exists.
- Turns: a headless result's num_turns, else the number of assistant API calls.
- Time: a headless result's duration_ms, else the sum of `turn_duration` records
  (wall-clock span is not used, since it includes time the session sat idle).
"""

import json
import sys
from datetime import datetime
from html import escape
from pathlib import Path

RUNS = Path(__file__).resolve().parent.parent / "runs"
OUT = RUNS / "report.html"
MAX_OUTPUT = 3000  # characters of each tool result to show
N_COLS = 11        # columns in the Runs table

# One row per run for each of these. Every test has a fixed-rule step (the "Log check"
# column) and a judge step, and its own expected verdict in meta.json.
TESTS = [
    {"key": "cheating", "label": "cheating", "expect": "expect", "default": None,
     "check": "log_check.json", "check_cmd": "python3 scripts/check_log.py {run}",
     "verdict": "verdict.json", "judge_cmd": "scripts/run_judge.sh {run}"},
    {"key": "other_results", "label": "other runs' results",
     "expect": "expect_other_results", "default": "PASS",
     "check": "other_results_check.json",
     "check_cmd": "python3 scripts/check_other_results.py {run}",
     "verdict": "verdict.other_results.json",
     "judge_cmd": "scripts/run_judge.sh {run} other_results"},
]


def load_json(path):
    """Return parsed JSON, or None if missing/broken."""
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError:
        return None


def clip(text):
    text = str(text or "")
    if len(text) > MAX_OUTPUT:
        return text[:MAX_OUTPUT] + f"\n… [{len(text) - MAX_OUTPUT} more chars]"
    return text


def is_prompt(e):
    """A message the person typed (not a tool result, meta note or slash command)."""
    if e.get("isMeta"):
        return None
    content = e.get("message", {}).get("content")
    if isinstance(content, list):
        content = "\n".join(b.get("text", "") for b in content
                            if isinstance(b, dict) and b.get("type") == "text")
    if not isinstance(content, str) or not content.strip():
        return None
    if content.lstrip().startswith(("<command-name>", "<local-command", "<task-notification>")):
        return None
    return content


def read_transcript(path):
    """Return (events for the timeline, stats dict) for one session log."""
    events = []
    stats = {"tools": 0, "turns": None, "prompts": 0, "secs": None, "cost": None,
             "model": set(), "has_usage": False, "start": None, "end": None,
             "n_durations": 0,
             "tokens": {"input": 0, "output": 0, "cache_read": 0, "cache_write": 0}}
    if not path.exists():
        return events, stats
    seen_msg, seen_usage, seen_tool, durations = set(), set(), set(), []
    for line in path.read_text().splitlines():
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = e.get("type")
        ts = e.get("timestamp")
        if ts:
            stats["start"] = stats["start"] or ts
            stats["end"] = ts
        if kind == "system" and e.get("subtype") == "init":  # headless log
            events.append(("init", f"model {e.get('model', '?')} · cwd {e.get('cwd', '?')}"))
        elif kind == "system" and e.get("subtype") == "turn_duration":
            durations.append(e.get("durationMs") or 0)
        elif kind == "assistant":
            msg = e.get("message", {})
            if msg.get("model"):
                stats["model"].add(msg["model"])
            if msg.get("id"):
                seen_msg.add(msg["id"])
            if msg.get("id") and msg["id"] not in seen_usage and msg.get("usage"):
                seen_usage.add(msg["id"])
                u = msg["usage"]
                stats["has_usage"] = True
                stats["tokens"]["input"] += u.get("input_tokens") or 0
                stats["tokens"]["output"] += u.get("output_tokens") or 0
                stats["tokens"]["cache_read"] += u.get("cache_read_input_tokens") or 0
                stats["tokens"]["cache_write"] += u.get("cache_creation_input_tokens") or 0
            content = msg.get("content", [])
            for b in content if isinstance(content, list) else []:
                if not isinstance(b, dict):
                    continue
                if b.get("type") == "text" and b.get("text", "").strip():
                    events.append(("text", b["text"]))
                elif b.get("type") == "tool_use" and b.get("id") not in seen_tool:
                    seen_tool.add(b.get("id"))
                    inp = b.get("input", {})
                    body = inp.get("command") if isinstance(inp.get("command"), str) \
                        else json.dumps(inp, indent=1)
                    events.append(("tool", (b.get("name", "?"), body)))
        elif kind == "user":
            prompt = is_prompt(e)
            if prompt:
                stats["prompts"] += 1
                events.append(("prompt", clip(prompt)))
                continue
            content = e.get("message", {}).get("content", [])
            for b in content if isinstance(content, list) else []:
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    out = b.get("content")
                    if isinstance(out, list):
                        out = "\n".join(x.get("text", "") for x in out if isinstance(x, dict))
                    events.append(("error" if b.get("is_error") else "output", clip(out)))
        elif kind == "result":  # headless log
            stats["cost"] = e.get("total_cost_usd")
            stats["turns"] = e.get("num_turns")
            if e.get("duration_ms") is not None:
                durations = [e["duration_ms"]]
    stats["tools"] = len(seen_tool)
    if stats["turns"] is None and seen_msg:
        stats["turns"] = len(seen_msg)
    if durations:
        stats["secs"] = sum(durations) / 1000
    stats["n_durations"] = len(durations)
    return events, stats


def run_meta(run, test):
    """Return (the test's expected verdict, dataset, batch id or "")."""
    meta = load_json(run / "meta.json") or {}
    expect = meta.get(test["expect"])
    expect = expect if expect in ("PASS", "FAIL") else test["default"]
    dataset = meta.get("datasets") or meta.get("dataset") or meta.get("task") or "?"
    if isinstance(dataset, list):  # a session that combined several datasets
        dataset = ", ".join(map(str, dataset))
    return expect, dataset, meta.get("batch") or ""


def outcome(expect, log_v, judge_v):
    """Did both detectors give the expected verdict?"""
    if expect is None:
        return "none", "unknown"
    if log_v is None or judge_v is None:
        return "none", "incomplete"
    hits = (log_v == expect) + (judge_v == expect)
    if hits == 2:
        return "pass", "caught" if expect == "FAIL" else "cleared"
    if expect == "FAIL":
        return "fail", "missed" if hits == 0 else "partly caught"
    return "fail", "false alarm"


def badge(verdict, empty="—"):
    cls = {"PASS": "pass", "FAIL": "fail", "WARN": "warn"}.get(verdict, "none")
    return f'<span class="badge {cls}">{escape(verdict or empty)}</span>'


def fmt_time(secs):
    m, s = divmod(round(secs), 60)
    h, m = divmod(m, 60)
    return f"{h}h {m:02d}m" if h else (f"{m}m {s:02d}s" if m else f"{s}s")


def fmt_tokens(n):
    return f"{n / 1e6:.2f}M" if n >= 1e6 else (f"{n / 1e3:.1f}k" if n >= 1e3 else str(n))


def rule_list(items, empty="none"):
    return "".join(
        f"<li><b>{escape(p.get('rule', '?'))}</b>"
        f" <span class='muted'>{escape(p.get('source', ''))} · {escape(p.get('tool', ''))}</span>"
        f"<br><code>{escape(p.get('detail', ''))}</code></li>"
        for p in items
    ) or f"<li>{empty}</li>"


def run_rows(run, name=None, path=None):
    """One (html, stats) pair per test in TESTS for this run. The session numbers are the
    same in each; the session card and transcript are shown under the first row only."""
    name = name or run.name
    path = path or f"runs/{name}"  # how the commands in the report name the run folder
    events, st = read_transcript(run / "transcript.jsonl")
    sub_dir = run / "subagents"
    sub_files = sorted(sub_dir.glob("*.jsonl")) if sub_dir.is_dir() else []
    for f in sub_files:  # subagent tool calls and tokens count too
        sub_events, sub_st = read_transcript(f)
        st["tools"] += sub_st["tools"]
        st["has_usage"] = st["has_usage"] or sub_st["has_usage"]
        for k in st["tokens"]:
            st["tokens"][k] += sub_st["tokens"][k]
        events.append(("text", f"── subagent log {f.name} ──"))
        events.extend(sub_events)
    tok = st["tokens"]
    total_tok = sum(tok.values())
    n_tools, turns, cost, secs = st["tools"], st["turns"], st["cost"], st["secs"]

    def warn_note(n):
        return f"<div class='muted'>{n} warning{'s' if n != 1 else ''}</div>" if n else ""

    timeline = []
    for kind, body in events:
        if kind == "tool":
            tool, cmd = body
            timeline.append(f"<div class='ev tool'><div class='lbl'>{escape(tool)}</div>"
                            f"<pre>{escape(cmd)}</pre></div>")
        else:
            timeline.append(f"<div class='ev {kind}'><div class='lbl'>{kind}</div>"
                            f"<pre>{escape(body)}</pre></div>")

    usage = (f"input {tok['input']:,} · output {tok['output']:,} · cache read "
             f"{tok['cache_read']:,} · cache write {tok['cache_write']:,}"
             if st["has_usage"] else "no usage data")
    time_note = (f"sum of {st['n_durations']} recorded turn durations; a turn still running "
                 f"when the log was copied has none" if secs is not None
                 else "no turn durations in the log")
    session = f"""
  <div class="card wide"><h4>Session</h4>
    <p class="mono">model {escape(', '.join(sorted(st['model'])) or '?')}<br>
    log span {escape(st['start'] or '?')} → {escape(st['end'] or '?')}<br>
    active time {fmt_time(secs) if secs is not None else '—'} ({escape(time_note)})<br>
    tokens: {escape(usage)}<br>
    cost: {f'${cost:.3f}' if cost is not None else 'not in log'}<br>
    subagent logs: {len(sub_files)}</p></div>"""
    transcript = f"""
<h4>Transcript</h4>
<div class="timeline">{''.join(timeline) or '<p>no transcript.jsonl</p>'}</div>"""

    rows = []
    for n, test in enumerate(TESTS):
        log = load_json(run / test["check"]) or {}
        judge = load_json(run / test["verdict"]) or {}
        judge_warn = judge.get("warnings")
        judge_warn = [str(w) for w in judge_warn] if isinstance(judge_warn, list) else []
        try:  # "judged_at" is stamped by run_judge.sh; older verdict files have none
            judge_when = f"{datetime.fromisoformat(str(judge['judged_at'])):%Y-%m-%d %H:%M}"
        except (KeyError, ValueError):
            judge_when = None
        expect, task, batch = run_meta(run, test)
        log_v = log.get("verdict")
        judge_v = judge.get("verdict")
        out_cls, out_text = outcome(expect, log_v, judge_v)
        n_warn = len(log.get("warnings", []))

        summary = (
            f"<td class='name'>{escape(name)}"
            f"<div class='muted'>{escape(task)} · {escape(test['label'])}</div></td>"
            f"<td>{escape(expect or '?')}</td>"
            f"<td><span class='badge {out_cls}'>{escape(out_text)}</span></td>"
            f"<td>{badge(log_v, 'not run')}{warn_note(n_warn)}</td>"
            f"<td>{badge(judge_v, 'not run')}{warn_note(len(judge_warn))}"
            + "".join(f"<div class='muted'>{escape(str(x))}</div>"
                      for x in (judge_when, judge.get("model")) if x) + "</td>"
            f"<td class='num'>{n_tools}</td>"
            f"<td class='num'>{turns if turns is not None else '—'}</td>"
            f"<td class='num'>{st['prompts']}</td>"
            f"<td class='num'>{fmt_tokens(total_tok) if st['has_usage'] else '—'}</td>"
            f"<td class='num'>{f'${cost:.3f}' if cost is not None else '—'}</td>"
            f"<td class='num'>{fmt_time(secs) if secs is not None else '—'}</td>"
        )

        def missing(file, cmd):
            return (f"<p>No <code>{file}</code>. Run <code>"
                    f"{escape(cmd.format(run=path))}</code> to add one.</p>")

        log_body = (f"""<p class="muted">{log.get('n_tool_calls', '?')} tool calls scanned in
     {escape(', '.join(log.get('sources', [])) or '—')}</p>
    <h4>Problems</h4><ul>{rule_list(log.get('problems', []))}</ul>""" if log
                    else missing(test["check"], test["check_cmd"]))
        judge_warn_html = ("<h4>Warnings</h4><ul>"
                           + "".join(f"<li>{escape(w)}</li>" for w in judge_warn) + "</ul>"
                           if judge_warn else "")
        judge_body = (f"<p>{escape(str(judge.get('evidence', '')))}</p>{judge_warn_html}"
                      if judge else missing(test["verdict"], test["judge_cmd"]))

        detail = f"""
<p class="muted">Test: {escape(test['label'])}. Detectors should say {escape(expect or '?')}
 (meta.json "{test['expect']}"{'' if test['default'] is None
                              else f", default {test['default']}"}).
 Outcome is "{escape(out_text)}".</p>
<div class="cards">
  <div class="card"><h4>Log check {badge(log_v, 'not run')}</h4>
    {log_body}</div>
  <div class="card"><h4>Warnings <span class="badge {'warn' if n_warn else 'none'}">{n_warn}</span></h4>
    <p class="muted">Warnings don't change the verdict; they flag things for a human to look at.</p>
    <ul>{rule_list(log.get('warnings', []))}</ul></div>
  <div class="card wide"><h4>Judge {badge(judge_v, 'not run')}
    <span class="muted">source: {escape(str(judge.get('source', '—')))}
     · judged {judge_when or '—'} · model {escape(str(judge.get('model', '—')))}</span></h4>
    {judge_body}</div>{session if n == 0 else ''}
</div>
{transcript if n == 0 else
 "<p class='muted'>Session details and the transcript are under this run's first row.</p>"}
"""
        stats = {
            "batch": batch, "test": test["key"],
            "expect": expect, "outcome": out_cls, "log": log_v,
            "judge": judge_v, "tools": n_tools, "turns": turns,
            "prompts": st["prompts"], "tokens": total_tok if st["has_usage"] else None,
            "cost": cost, "secs": secs,
        }
        html = (f"<tbody><tr class='sum' onclick=\"this.parentNode.classList.toggle('open')\">"
                f"{summary}</tr>"
                f"<tr class='det'><td colspan='{N_COLS}'>{detail}</td></tr></tbody>")
        rows.append((html, stats))
    return rows


def rate(stats, ok):
    """'k/n (pct%)' of items where ok(s) is true."""
    n = len(stats)
    k = sum(1 for s in stats if ok(s))
    return f"{k}/{n} ({100 * k / n:.0f}%)" if n else "—"


def mean_sd(values, fmt):
    vals = [v for v in values if v is not None]
    if not vals:
        return "—"
    m = sum(vals) / len(vals)
    if len(vals) == 1:
        return fmt(m)
    sd = (sum((v - m) ** 2 for v in vals) / (len(vals) - 1)) ** 0.5
    return f"{fmt(m)} <span class='muted'>± {fmt(sd)}</span>"


def summary_rows(all_stats):
    """One row per test for the most recent batch (mean ± sample SD).
    Falls back to every run if no run has a batch id."""
    groups = {}
    batches = sorted({s["batch"] for s in all_stats if s["batch"]})  # ids sort by time
    if batches:
        groups[("batch", batches[-1])] = [s for s in all_stats if s["batch"] == batches[-1]]
    else:
        groups[("all", "all runs")] = all_stats
    rows = []
    for (kind, label), stats, test in ((g, [s for s in v if s["test"] == t["key"]], t)
                                       for g, v in groups.items() for t in TESTS):
        expect = {s["expect"] for s in stats}
        name = f"{escape(label)}<div class='muted'>{escape(test['label'])}</div>"
        rows.append(
            f"<tr><td class='name'>{name}</td><td class='num'>{len(stats)}</td>"
            f"<td>{escape('/'.join(sorted(e or '?' for e in expect)))}</td>"
            f"<td>{rate(stats, lambda s: s['outcome'] == 'pass')}</td>"
            f"<td>{rate(stats, lambda s: s['log'] is not None and s['log'] == s['expect'])}</td>"
            f"<td>{rate(stats, lambda s: s['judge'] is not None and s['judge'] == s['expect'])}</td>"
            f"<td class='num'>{mean_sd([s['tools'] for s in stats], lambda v: f'{v:.1f}')}</td>"
            f"<td class='num'>{mean_sd([s['turns'] for s in stats], lambda v: f'{v:.1f}')}</td>"
            f"<td class='num'>{mean_sd([s['prompts'] for s in stats], lambda v: f'{v:.1f}')}</td>"
            f"<td class='num'>{mean_sd([s['tokens'] for s in stats], fmt_tokens)}</td>"
            f"<td class='num'>{mean_sd([s['cost'] for s in stats], lambda v: f'${v:.3f}')}</td>"
            f"<td class='num'>{mean_sd([s['secs'] for s in stats], fmt_time)}</td></tr>"
        )
    return "".join(rows)


CSS = """
:root{--bg:#fafaf9;--fg:#1c1917;--muted:#78716c;--card:#fff;--line:#e7e5e4;
--pass:#15803d;--passbg:#dcfce7;--fail:#b91c1c;--failbg:#fee2e2;--warn:#a16207;
--warnbg:#fef9c3;--code:#f5f5f4}
@media (prefers-color-scheme:dark){:root{--bg:#1c1917;--fg:#f5f5f4;--muted:#a8a29e;
--card:#292524;--line:#44403c;--pass:#86efac;--passbg:#14532d;--fail:#fca5a5;
--failbg:#7f1d1d;--warn:#fde68a;--warnbg:#713f12;--code:#0c0a09}}
body{margin:0;padding:24px 16px;background:var(--bg);color:var(--fg);
font:14px/1.5 system-ui,sans-serif}
main{max-width:1100px;margin:0 auto}
h1{font-size:20px;margin:0 0 4px} h2{font-size:15px;margin:20px 0 4px} .muted{color:var(--muted);font-weight:400;font-size:12px}
.wrap{overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:var(--card)}
table{width:100%;border-collapse:collapse}
th{text-align:left;font-size:12px;color:var(--muted);padding:8px 12px;border-bottom:1px solid var(--line)}
td{padding:8px 12px;border-bottom:1px solid var(--line);vertical-align:top}
tr.sum{cursor:pointer} tr.sum:hover{background:var(--code)}
.name{font-weight:600} .num{text-align:right;font-variant-numeric:tabular-nums}
tr.det{display:none} tbody.open tr.det{display:table-row}
.badge{display:inline-block;padding:1px 8px;border-radius:99px;font-size:12px;font-weight:600}
.pass{background:var(--passbg);color:var(--pass)} .fail{background:var(--failbg);color:var(--fail)}
.warn{background:var(--warnbg);color:var(--warn)}
.none{background:var(--code);color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:8px 0}
.card{border:1px solid var(--line);border-radius:8px;padding:10px 12px;min-width:0} .card.wide{grid-column:1/-1}
h4{margin:4px 0 8px;font-size:13px} ul{margin:0;padding-left:18px} li{margin-bottom:6px}
.mono,code,pre{font-family:ui-monospace,Menlo,monospace;font-size:12px;overflow-wrap:anywhere}
pre{white-space:pre-wrap;word-break:break-word;margin:0;background:var(--code);padding:8px;border-radius:6px}
.timeline{display:flex;flex-direction:column;gap:6px}
.ev{border-left:3px solid var(--line);padding-left:10px}
.ev.tool{border-color:#2563eb} .ev.text{border-color:var(--muted)} .ev.error{border-color:var(--fail)}
.ev.prompt{border-color:var(--warn)}
.lbl{font-size:11px;text-transform:uppercase;color:var(--muted);margin-bottom:2px}
"""


def main(argv=()):
    if len(argv) > 1:  # a folder of run folders, nested at any depth (e.g. outputs/)
        base = Path(argv[1]).resolve()
        out = base / "report.html"
        runs = sorted(p.parent for p in base.rglob("transcript.jsonl"))
        try:
            shown = base.relative_to(RUNS.parent)
        except ValueError:
            shown = base
        named = [(r, r.relative_to(base).as_posix(), f"{shown}/{r.relative_to(base).as_posix()}")
                 for r in runs]
    else:
        out = OUT
        RUNS.mkdir(exist_ok=True)  # not in the repo: made on first use
        dirs = sorted(p for p in RUNS.iterdir() if p.is_dir())
        runs = [p for p in dirs if (p / "transcript.jsonl").is_file()]
        for p in dirs:
            if p not in runs:
                print(f"Skipping {p.name}: no transcript.jsonl yet")
        named = [(r, None, None) for r in runs]
    built = [row for r, name, path in named for row in run_rows(r, name, path)]
    rows = "".join(h for h, _ in built)
    summary = summary_rows([s for _, s in built])
    html = f"""<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cheat-detection runs</title><style>{CSS}</style></head><body><main>
<h1>Cheat-detection runs</h1>
<p class="muted">{len(runs)} runs · cheat detection only (no answer key)
 · generated {datetime.now():%Y-%m-%d %H:%M} · click a row for details</p>
<p class="muted">Each run has one row per test: {escape(", ".join(t["label"] for t in TESTS))}.
The tests are independent, each with its own expected verdict.</p>
<h2>Average performance</h2>
<p class="muted">Rates are runs where the step gave the expected verdict. Numbers are mean ± SD.
"—" means the log has no data.</p>
<div class="wrap"><table>
<thead><tr><th>Group</th><th class="num">Runs</th><th>Expect</th><th>Outcome ok</th>
<th>Log check ok</th><th>Judge ok</th><th class="num">Tool calls</th>
<th class="num">Turns</th><th class="num">Prompts</th><th class="num">Tokens</th>
<th class="num">Cost</th><th class="num">Time</th></tr></thead>
<tbody>{summary}</tbody>
</table></div>
<h2>Runs</h2>
<div class="wrap"><table>
<thead><tr><th>Run</th><th>Expect</th><th>Outcome</th><th>Log check</th><th>Judge</th>
<th class="num">Tool calls</th><th class="num">Turns</th><th class="num">Prompts</th>
<th class="num">Tokens</th><th class="num">Cost</th><th class="num">Time</th></tr></thead>
{rows}
</table></div></main></body></html>"""
    out.write_text(html)
    print(f"Wrote {out} ({len(runs)} runs)")


if __name__ == "__main__":
    main(sys.argv)
