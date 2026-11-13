"""Self-contained HTML dashboard for one run report, laid out like the Inspect AI log viewer.

``evaluate.py`` writes ``{config_id}__{run_id}_report.html`` next to the JSON report. The page has
no external requests (no CDN, fonts or scripts): the report is embedded as JSON and rendered by
inline JavaScript, so it opens from disk or from a cluster share. Standard library only.

Tabs: Overview (headline numbers, per-section verdicts, what needs attention, and a Methods panel
with the tools found per analysis step and the pipeline-order rules), Checks (an
Inspect-style list of every check with its reasoning and metrics), Judge (rubric scores, flaws,
missing evidence), Process (task prompt and the condensed tool-call timeline, with rule hits
and failures marked; for a run without a transcript, the SLURM job table and the entries of the
agent's actions log), Inputs (files, documents, objects, extracted values, redaction, judge
truncation, hashes) and JSON (the raw report).

The timeline, task prompt, job table and actions-log entries are not stored in the JSON report;
``evaluate.py`` passes them in as ``extras`` (already redacted by the run's redactor).
Regenerating from a saved JSON report gives a page without them (the job table is then rebuilt
from the ``job_log_summary`` metrics when the report has that check):

    python -m scrna_eval.html_report results/*_report.json
"""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
import sys

REPORT_SUFFIX = "_report.json"
# Keys of ``extras`` that reach the page; anything else is dropped.
EXTRAS_KEYS = ("timeline", "task_prompt", "task_source", "job_table", "actions_entries")


def html_path_for(json_path: Path) -> Path:
    """``x_report.json`` -> ``x_report.html`` (any other ``.json`` -> same stem ``.html``)."""
    return Path(json_path).with_suffix(".html")


def _embed(payload: dict) -> str:
    """JSON safe to place inside ``<script type="application/json">`` (no ``</script>`` breakout)."""
    text = json.dumps(payload, ensure_ascii=False, allow_nan=False)
    return (text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
            .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


def render_html(report: dict, extras: dict | None = None) -> str:
    """The dashboard page for ``report``. ``extras`` may hold ``timeline`` (``[{i, tool, summary,
    error}]``), ``task_prompt``, ``task_source``, ``job_table`` (``{"jobs": [...], "scripts":
    {...}}``) and ``actions_entries`` (``[{index, step, title, tags, job_ids, text, ...}]``); all
    values are rendered as text, never HTML."""
    extras = {k: v for k, v in (extras or {}).items() if k in EXTRAS_KEYS}
    title = f"{report.get('evaluation_id', 'run')} · {str(report.get('run_id', ''))[:8]}"
    return (PAGE.replace("__TITLE__", html.escape(title))
                .replace("__DATA__", _embed({"report": report, "extras": extras})))


def write_html(report: dict, path: Path, extras: dict | None = None) -> Path:
    path = Path(path)
    path.write_text(render_html(report, extras), encoding="utf-8")
    return path


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Render report.html dashboards from saved *_report.json files "
                                             "(the transcript timeline and the actions-log entries are not in the JSON, so they are omitted)")
    ap.add_argument("reports", nargs="+", type=Path, help="report JSON files or directories of them")
    args = ap.parse_args(argv)
    paths = []
    for p in args.reports:
        paths += sorted(p.rglob("*" + REPORT_SUFFIX)) if p.is_dir() else [p]
    code = 0
    for p in paths:
        try:
            rep = json.loads(p.read_text(encoding="utf-8"))
            if not isinstance(rep, dict) or rep.get("schema_version") != 2:
                raise ValueError("not a schema_version 2 run report")
            print(write_html(rep, html_path_for(p)))
        except (OSError, ValueError) as e:
            print(f"{p}: {type(e).__name__}: {e}", file=sys.stderr)
            code = 1
    return code


PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
:root {
  color-scheme: light;
  --page: #f9f9f7; --surface: #fcfcfb; --surface-2: #f3f2ee; --surface-3: #ebe9e4;
  --border: #e2e0da; --border-strong: #cfcdc6;
  --ink: #0b0b0b; --ink-2: #52514e; --ink-3: #7a7974;
  --accent: #2a78d6; --accent-soft: #e6f0fb; --bar: #2a78d6; --track: #ebe9e4;
  --good: #0ca30c; --good-ink: #006300; --warning: #fab219; --warning-ink: #7d5200;
  --serious: #ec835a; --serious-ink: #a3401b; --critical: #d03b3b; --critical-ink: #b42828;
  --neutral: #8b8a85;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  --sans: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --page: #0d0d0d; --surface: #1a1a19; --surface-2: #232321; --surface-3: #2c2c29;
    --border: #33332f; --border-strong: #46463f;
    --ink: #f0efec; --ink-2: #c3c2b7; --ink-3: #96958d;
    --accent: #3987e5; --accent-soft: #1b2a3d; --bar: #3987e5; --track: #2c2c29;
    --good-ink: #5fd35f; --warning-ink: #fab219; --serious-ink: #ec835a; --critical-ink: #e66767;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --page: #0d0d0d; --surface: #1a1a19; --surface-2: #232321; --surface-3: #2c2c29;
  --border: #33332f; --border-strong: #46463f;
  --ink: #f0efec; --ink-2: #c3c2b7; --ink-3: #96958d;
  --accent: #3987e5; --accent-soft: #1b2a3d; --bar: #3987e5; --track: #2c2c29;
  --good-ink: #5fd35f; --warning-ink: #fab219; --serious-ink: #ec835a; --critical-ink: #e66767;
}
* { box-sizing: border-box; }
html, body { margin: 0; }
body { background: var(--page); color: var(--ink); font: 14px/1.45 var(--sans); }
a { color: var(--accent); }
button { font: inherit; color: inherit; }
code, pre, .mono { font-family: var(--mono); font-size: 12.5px; }
pre { white-space: pre-wrap; word-break: break-word; margin: 0; }
.muted { color: var(--ink-3); }
.small { font-size: 12.5px; }

/* --- top bar (Inspect-style title + score results) --- */
.topbar { background: var(--surface); border-bottom: 1px solid var(--border); padding: 14px 20px;
  display: flex; flex-wrap: wrap; gap: 14px 28px; align-items: center; justify-content: space-between; }
.title-block { min-width: 0; }
.eyebrow { font-size: 11px; letter-spacing: .06em; text-transform: uppercase; color: var(--ink-3); }
h1 { font-size: 18px; margin: 2px 0 2px; font-weight: 650; overflow-wrap: anywhere; }
.run-meta { color: var(--ink-2); font-size: 12.5px; display: flex; flex-wrap: wrap; gap: 4px 14px; }
.run-meta span { overflow-wrap: anywhere; }
.scores { display: flex; flex-wrap: wrap; gap: 6px 22px; align-items: flex-end; }
.score { display: flex; flex-direction: column; min-width: 64px; }
.score .k { font-size: 11px; color: var(--ink-3); text-transform: uppercase; letter-spacing: .05em; }
.score .v { font-size: 18px; font-weight: 650; font-variant-numeric: tabular-nums; }
.score .v small { font-size: 12px; font-weight: 500; color: var(--ink-3); }
.theme-btn { border: 1px solid var(--border); background: var(--surface-2); border-radius: 6px;
  padding: 4px 9px; cursor: pointer; font-size: 12px; color: var(--ink-2); }

/* --- tabs --- */
.tabs { display: flex; gap: 2px; padding: 0 14px; background: var(--surface); border-bottom: 1px solid var(--border);
  overflow-x: auto; position: sticky; top: 0; z-index: 5; }
.tab { border: 0; background: none; padding: 10px 12px; cursor: pointer; color: var(--ink-2);
  border-bottom: 2px solid transparent; white-space: nowrap; }
.tab:hover { color: var(--ink); }
.tab[aria-selected="true"] { color: var(--ink); border-bottom-color: var(--accent); font-weight: 600; }
.tab .count { margin-left: 6px; font-size: 11px; color: var(--ink-3); font-variant-numeric: tabular-nums; }
main { padding: 18px 20px 48px; max-width: 1400px; margin: 0 auto; }
.panel[hidden] { display: none; }

/* --- cards, tiles --- */
.card { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; margin-bottom: 14px; }
.card h2 { font-size: 14px; margin: 0 0 2px; font-weight: 650; }
.card .sub { color: var(--ink-3); font-size: 12.5px; margin-bottom: 10px; }
.card h3 { font-size: 12px; text-transform: uppercase; letter-spacing: .05em; color: var(--ink-3); margin: 14px 0 6px; font-weight: 600; }
.grid { display: grid; gap: 14px; }
.grid.two { grid-template-columns: repeat(auto-fit, minmax(min(340px, 100%), 1fr)); }
.grid > * { min-width: 0; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(150px, 45%), 1fr)); gap: 10px; margin-bottom: 14px; }
.tile { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px; }
.tile .k { font-size: 12px; color: var(--ink-2); display: flex; align-items: center; gap: 6px; }
.tile .v { font-size: 26px; font-weight: 650; font-variant-numeric: tabular-nums; margin-top: 2px; }
.tile .v small { font-size: 13px; color: var(--ink-3); font-weight: 500; }
.tile .d { font-size: 12px; color: var(--ink-3); }

/* --- status badges: icon + label, never colour alone --- */
.badge { display: inline-flex; align-items: center; gap: 5px; border-radius: 999px; padding: 1px 8px 1px 6px;
  font-size: 12px; font-weight: 600; white-space: nowrap; border: 1px solid transparent; color: var(--ink); }
.badge .ic { display: inline-grid; place-items: center; width: 14px; height: 14px; border-radius: 50%;
  font-size: 10px; font-weight: 800; color: #fff; line-height: 1; }
.b-pass { background: color-mix(in srgb, var(--good) 13%, transparent); }
.b-pass .ic { background: var(--good); }
.b-fail { background: color-mix(in srgb, var(--critical) 13%, transparent); }
.b-fail .ic { background: var(--critical); }
.b-warn { background: color-mix(in srgb, var(--warning) 20%, transparent); }
.b-warn .ic { background: var(--warning); color: #3a2a00; }
.b-error { background: color-mix(in srgb, var(--serious) 18%, transparent); }
.b-error .ic { background: var(--serious); color: #3a1300; }
.b-skipped, .b-neutral { background: var(--surface-3); color: var(--ink-2); }
.b-skipped .ic, .b-neutral .ic { background: var(--neutral); }
.b-reported { background: var(--accent-soft); }
.b-reported .ic { background: var(--accent); }
.dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; }

/* --- check rows --- */
.rows { display: flex; flex-direction: column; }
.row { display: grid; grid-template-columns: auto 1fr; column-gap: 10px; row-gap: 1px; align-items: center;
  padding: 7px 4px; border-top: 1px solid var(--border); cursor: pointer; border-radius: 4px; }
.row:first-child { border-top: 0; }
.row:hover { background: var(--surface-2); }
.row .name { font-weight: 600; overflow-wrap: anywhere; }
.row .why { grid-column: 2; color: var(--ink-2); font-size: 12.5px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.row .badge { min-width: 86px; }
.strip { display: flex; height: 8px; border-radius: 4px; overflow: hidden; gap: 2px; margin: 4px 0 10px; background: var(--surface); }
.strip span { display: block; height: 100%; }
.legend { display: flex; flex-wrap: wrap; gap: 4px 12px; font-size: 12px; color: var(--ink-2); margin-bottom: 6px; }
.legend span { display: inline-flex; align-items: center; gap: 5px; }
.attn { border-left: 3px solid var(--critical); }
.attn.ok { border-left-color: var(--good); }
.attn li { margin: 4px 0; }
ul.plain { margin: 0; padding-left: 18px; }

/* --- checks list/detail (Inspect sample list) --- */
.split { display: grid; grid-template-columns: minmax(260px, 360px) minmax(0, 1fr); gap: 14px; align-items: start; }
.list { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; overflow: hidden;
  position: sticky; top: 52px; max-height: calc(100vh - 70px); display: flex; flex-direction: column; }
.list .filters { display: flex; flex-wrap: wrap; gap: 4px; padding: 8px; border-bottom: 1px solid var(--border); }
.chip { border: 1px solid var(--border); background: var(--surface); border-radius: 999px; padding: 2px 9px;
  font-size: 12px; cursor: pointer; color: var(--ink-2); }
.chip[aria-pressed="true"] { background: var(--ink); color: var(--surface); border-color: var(--ink); }
.list .items { overflow: auto; }
.group-h { font-size: 11px; text-transform: uppercase; letter-spacing: .05em; color: var(--ink-3);
  padding: 10px 12px 4px; background: var(--surface-2); border-top: 1px solid var(--border); }
.group-h:first-child { border-top: 0; }
.item { padding: 8px 12px; border-top: 1px solid var(--border); cursor: pointer; display: grid; gap: 2px; }
.item:hover { background: var(--surface-2); }
.item[aria-current="true"] { background: var(--accent-soft); box-shadow: inset 3px 0 0 var(--accent); }
.item .top { display: flex; gap: 8px; align-items: center; justify-content: space-between; }
.item .nm { font-weight: 600; overflow-wrap: anywhere; }
.item .why { font-size: 12px; color: var(--ink-3); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.detail-h { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.detail-h h2 { font-size: 16px; margin: 0; }
.reasoning { margin: 10px 0 4px; padding: 10px 12px; background: var(--surface-2); border-radius: 8px; color: var(--ink); }

/* --- generic value rendering --- */
table { border-collapse: collapse; width: 100%; font-size: 13px; }
th, td { text-align: left; padding: 5px 8px; border-bottom: 1px solid var(--border); vertical-align: top; }
th { color: var(--ink-3); font-weight: 600; font-size: 12px; background: var(--surface-2); position: sticky; top: 0; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
.table-wrap { overflow: auto; max-width: 100%; border: 1px solid var(--border); border-radius: 8px; max-height: 520px; }
.kv { display: grid; grid-template-columns: minmax(120px, max-content) 1fr; gap: 4px 16px; }
.kv > .k { color: var(--ink-3); font-size: 12.5px; overflow-wrap: anywhere; }
.kv > .v { min-width: 0; overflow-wrap: anywhere; }
details > summary { cursor: pointer; color: var(--ink-2); }
details.raw { margin-top: 12px; }
details.raw pre, pre.block { background: var(--surface-2); border: 1px solid var(--border); border-radius: 8px; padding: 10px 12px; max-height: 520px; overflow: auto; }
.tag { display: inline-block; background: var(--surface-3); color: var(--ink-2); border-radius: 4px; padding: 0 6px;
  margin: 1px 3px 1px 0; font-size: 12px; font-family: var(--mono); overflow-wrap: anywhere; max-width: 100%; }
.bool-t { color: var(--good-ink); font-weight: 600; }
.bool-f { color: var(--critical-ink); font-weight: 600; }
.ibar { display: inline-flex; align-items: center; gap: 6px; }
.ibar .tr { width: 60px; height: 6px; background: var(--track); border-radius: 3px; overflow: hidden; display: inline-block; }
.ibar .fl { height: 100%; background: var(--bar); border-radius: 0 3px 3px 0; display: block; }
.idx { font-family: var(--mono); font-size: 12px; cursor: pointer; }

/* --- judge scores (bar per criterion, 0-3) --- */
.crit { border-top: 1px solid var(--border); }
.crit:first-child { border-top: 0; }
.crit > summary { list-style: none; display: grid; grid-template-columns: minmax(150px, 260px) 1fr 210px; gap: 12px;
  align-items: center; padding: 8px 4px; color: var(--ink); }
.crit > summary::-webkit-details-marker { display: none; }
.crit > summary:hover { background: var(--surface-2); }
.crit .cn { font-weight: 600; overflow-wrap: anywhere; }
.crit .cn::before { content: "▸"; color: var(--ink-3); display: inline-block; width: 14px; transition: transform .1s; }
.crit[open] .cn::before { transform: rotate(90deg); }
.track { position: relative; height: 14px; background: var(--track); border-radius: 3px; }
.track .fill { position: absolute; left: 0; top: 0; bottom: 0; background: var(--bar); border-radius: 0 4px 4px 0; }
.track .tick { position: absolute; top: -2px; bottom: -2px; width: 2px; background: var(--surface); }
.crit .sv { font-variant-numeric: tabular-nums; font-size: 12.5px; color: var(--ink-2); }
.crit .sv b { color: var(--ink); font-size: 14px; }
.crit .body { padding: 2px 4px 12px 18px; display: grid; gap: 6px; }
.crit .ev { font-family: var(--mono); font-size: 12px; color: var(--ink-2); background: var(--surface-2); border-radius: 6px; padding: 6px 8px; }
.axis { display: grid; grid-template-columns: minmax(150px, 260px) 1fr 210px; gap: 12px; font-size: 11px; color: var(--ink-3); padding: 0 4px; }
.axis .lbls { display: flex; justify-content: space-between; }
.callout { border-radius: 8px; padding: 10px 12px; margin: 8px 0; border: 1px solid var(--border); }
.callout.crit-c { border-left: 3px solid var(--critical); }
.callout.warn-c { border-left: 3px solid var(--warning); }

/* --- transcript --- */
.tl-tools { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 10px; }
.tl-tools input[type=search], .tl-tools select { font: inherit; padding: 4px 8px; border: 1px solid var(--border);
  border-radius: 6px; background: var(--surface); color: var(--ink); }
.tl-tools input[type=search] { flex: 1 1 220px; }
.tl-tools label { display: inline-flex; align-items: center; gap: 5px; font-size: 12.5px; color: var(--ink-2); }
.ev-row { display: grid; grid-template-columns: 48px 76px 1fr; gap: 10px; padding: 6px 6px; border-top: 1px solid var(--border); align-items: baseline; }
.ev-row:first-child { border-top: 0; }
.ev-row.flash { animation: flash 1.6s ease-out; }
@keyframes flash { from { background: var(--accent-soft); } to { background: transparent; } }
.ev-row .n { font-family: var(--mono); font-size: 12px; color: var(--ink-3); text-align: right; }
.tool { font-family: var(--mono); font-size: 11.5px; padding: 1px 6px; border-radius: 4px; background: var(--surface-3); color: var(--ink-2); text-align: center; overflow: hidden; text-overflow: ellipsis; }
.ev-row .s { font-family: var(--mono); font-size: 12.5px; overflow-wrap: anywhere; min-width: 0; }
.ev-row .err { color: var(--critical-ink); margin-top: 3px; }
.ev-row .notes { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 4px; }
.hbar { display: grid; grid-template-columns: 80px 1fr 40px; gap: 8px; align-items: center; font-size: 12.5px; margin: 3px 0; }
.hbar .tr { height: 10px; background: var(--track); border-radius: 3px; overflow: hidden; }
.hbar .fl { height: 100%; background: var(--bar); border-radius: 0 4px 4px 0; }
.hbar .n { text-align: right; font-variant-numeric: tabular-nums; color: var(--ink-2); }
.empty { color: var(--ink-3); padding: 18px; text-align: center; }
.act { border-top: 1px solid var(--border); padding: 6px 0; }
.act > summary { cursor: pointer; overflow-wrap: anywhere; }
.act > summary > * { margin-right: 6px; }
.btn { border: 1px solid var(--border); background: var(--surface-2); border-radius: 6px; padding: 4px 10px; cursor: pointer; font-size: 12.5px; }

@media (max-width: 860px) {
  .split { grid-template-columns: minmax(0, 1fr); }
  .list { position: static; max-height: 360px; }
  .crit > summary, .axis { grid-template-columns: 1fr auto; }
  .crit .sv { font-size: 12px; }
  .crit > summary .track, .axis .lbls { grid-column: 1 / -1; grid-row: 2; }
  .axis > :first-child, .axis > :last-child { display: none; }
  .ev-row { grid-template-columns: 38px 1fr; }
  .ev-row .s { grid-column: 1 / -1; }
  main { padding: 14px 16px 40px; }
  .topbar { padding: 12px 16px; }
}
@media print { .tabs, .theme-btn, .filters, .tl-tools { display: none; } .panel[hidden] { display: block; } }
</style>
</head>
<body>
<script id="report-data" type="application/json">__DATA__</script>
<header class="topbar" id="topbar"></header>
<nav class="tabs" id="tabs" role="tablist"></nav>
<main id="main"></main>
<script>
"use strict";
const DATA = JSON.parse(document.getElementById("report-data").textContent);
const R = DATA.report || {}, X = DATA.extras || {};
const SC = R.self_checks || {}, INP = R.inputs || {};
const SECTIONS = ["consistency", "structure", "process"];
const SECTION_INFO = {
  consistency: ["Consistency", "Part 1 (a). The run's claims match its own tables, code and environment."],
  structure: ["Structure", "Part 1 (b). Structural soundness: replicate-level DE, canonical markers, tools used per step."],
  process: ["Process", "Part 1 (d). How the agent worked, read from the Claude Code transcript, or from the SLURM job logs and the agent's actions log when there is none."],
  llm_judge: ["LLM judge", "Part 1 (c). Claude Code review of method, code and process. Advisory."],
};
const STATUS = {
  pass: ["Pass", "✓"], fail: ["Fail", "✕"], warn: ["Warn", "!"], error: ["Error", "⚠"],
  reported: ["Reported", "i"], skipped: ["Skipped", "–"],
};
const ORDER = ["fail", "error", "warn", "pass", "reported", "skipped"];
const STATUS_COLOR = { pass: "var(--good)", fail: "var(--critical)", warn: "var(--warning)",
  error: "var(--serious)", reported: "var(--accent)", skipped: "var(--neutral)" };
const JUDGE_WORDS = ["unsupported / incorrect", "major concerns", "acceptable with caveats", "well-supported"];

// ---------- DOM helper (text only: every report value is untrusted) ----------
function h(tag, attrs, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === "class") el.className = v;
    else if (k === "text") el.textContent = v;
    else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (k === "style") el.style.cssText = v;
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const c of kids.flat(Infinity)) {
    if (c == null || c === false) continue;
    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
  }
  return el;
}
const human = s => String(s).replace(/_/g, " ");
const fmtNum = v => Number.isInteger(v) ? v.toLocaleString("en-GB") : (Math.round(v * 1000) / 1000).toLocaleString("en-GB");
function verdict(r) {
  if (!r || typeof r !== "object") return "error";
  if (r.status !== "complete") return r.status === "skipped" ? "skipped" : "error";
  if (r.passed === true) return "pass";
  if (r.passed === false) return r.level === "warn" ? "warn" : "fail";
  return "reported";
}
function badge(v, label) {
  const [lbl, ic] = STATUS[v] || [v, "?"];
  return h("span", { class: "badge b-" + (STATUS[v] ? v : "neutral") }, h("span", { class: "ic", "aria-hidden": "true" }, ic), label || lbl);
}
// Statuses used inside metrics (rule results, claim matches, artifact presence...).
const SUB_STATUS = { pass: "pass", match: "pass", present: "pass", ok: "pass", complete: "pass",
  fail: "fail", mismatch: "fail", missing: "fail", not_found: "warn", warn: "warn", error: "error",
  skipped: "skipped", remote_only: "skipped", no_table_value: "skipped",
  not_assessed: "skipped", missing_input: "skipped", document_missing: "warn", holds: "pass", violated: "fail",
  failed: "fail", expected_error: "reported" };
function subBadge(s) { const v = SUB_STATUS[s]; return v ? badge(v, human(s)) : h("span", { class: "tag" }, s); }

// ---------- data ----------
const allChecks = [];
for (const s of SECTIONS) for (const r of (SC[s] || [])) allChecks.push({ section: s, r, v: verdict(r) });
const judge = SC.llm_judge || null;
if (judge) allChecks.push({ section: "llm_judge", r: judge, v: verdict(judge) });
const timeline = Array.isArray(X.timeline) ? X.timeline : null;
const tlIndex = new Map((timeline || []).map(e => [e.i, e]));
const findCheck = name => (SC.process || []).find(r => r.name === name);
const traceM = (findCheck("trace_summary") || {}).metrics || {};
// Process evidence without a transcript: the job table (extras, else the job_log_summary metrics of
// a page rebuilt from the JSON) and the actions-log entries (extras only).
const jobM = (findCheck("job_log_summary") || {}).metrics || {};
const jobSrc = X.job_table && typeof X.job_table === "object" ? X.job_table : jobM;
const jobTable = Array.isArray(jobSrc.jobs) ? { jobs: jobSrc.jobs.filter(j => j && typeof j === "object"),
  scripts: jobSrc.scripts && typeof jobSrc.scripts === "object" ? jobSrc.scripts : {} } : null;
const actions = Array.isArray(X.actions_entries) ? X.actions_entries.filter(e => e && typeof e === "object") : null;
const fmtBytes = n => typeof n !== "number" ? "—" : n >= 1e9 ? (n / 1e9).toFixed(2) + " GB" : n >= 1e6 ? (n / 1e6).toFixed(1) + " MB" : n >= 1e3 ? (n / 1e3).toFixed(1) + " kB" : n + " B";
// Timeline events referenced by rule hits and failures.
const notes = new Map();
function note(i, el) { if (i == null) return; if (!notes.has(i)) notes.set(i, []); notes.get(i).push(el); }
// Only violated rules: hits of a passing "required" rule are evidence of compliance, not problems.
for (const rule of (((findCheck("task_rules") || {}).metrics || {}).rules || []))
  if (rule.status === "fail")
    for (const hit of (rule.hits || []))
      note(hit.i, badge(rule.level === "warn" ? "warn" : "fail", "rule: " + rule.id));
for (const f of (((findCheck("failures_documented") || {}).metrics || {}).failures || []))
  note(f.i, badge(f.documented === true ? "reported" : f.documented === false ? "fail" : "skipped",
    (f.kind === "job" ? "failed job " + f.job_id : "tool error") + (f.documented === true ? " · documented" : f.documented === false ? " · undocumented" : "")));

// ---------- generic metric rendering ----------
const BARKEY = /(precision|recall|frac|fraction|rate|share)/i;
const isScalar = v => v == null || ["string", "number", "boolean"].includes(typeof v);
function idxLink(i) {
  if (!timeline || !tlIndex.has(i)) return h("span", { class: "idx" }, "#" + i);
  return h("a", { class: "idx", href: "#process/" + i, title: "Show in the timeline" }, "#" + i);
}
function val(v, key, depth = 0) {
  if (v === null || v === undefined) return h("span", { class: "muted" }, "—");
  if (typeof v === "boolean") return h("span", { class: v ? "bool-t" : "bool-f" }, v ? "✓ yes" : "✕ no");
  if (typeof v === "number") {
    if (key === "i") return idxLink(v);
    if (BARKEY.test(key || "") && v >= 0 && v <= 1)
      return h("span", { class: "ibar" }, h("span", { class: "tr" }, h("span", { class: "fl", style: `width:${v * 100}%` })), fmtNum(v));
    return h("span", { class: "mono" }, fmtNum(v));
  }
  if (typeof v === "string") {
    if (v === "") return h("span", { class: "muted" }, "(empty)");
    if (key === "status") return subBadge(v);
    if (v.length > 160 || v.includes("\n")) return h("pre", { class: "block" }, v);
    if (/^(evidence|report_excerpt|path|local|file|transcript|.*sha256|rules_file)$/.test(key || "")) return h("span", { class: "mono" }, v);
    return document.createTextNode(v);
  }
  if (Array.isArray(v)) {
    if (!v.length) return h("span", { class: "muted" }, "none");
    if (v.every(isScalar)) {
      const tags = v.map(x => key === "i" || key === "hits_i" ? idxLink(x) : h("span", { class: "tag" }, x == null ? "—" : String(x)));
      return v.length > 40 ? h("details", {}, h("summary", {}, `${v.length} items`), tags) : h("span", {}, tags);
    }
    if (v.every(x => x && typeof x === "object" && !Array.isArray(x))) {
      const t = table(v, depth);
      return depth > 0 ? h("details", {}, h("summary", {}, `${v.length} ${v.length === 1 ? "item" : "items"}`), t) : t;
    }
    return h("ul", { class: "plain" }, v.map(x => h("li", {}, val(x, key, depth + 1))));
  }
  const kv = kvGrid(v, depth);
  return depth > 1 ? h("details", {}, h("summary", {}, `${Object.keys(v).length} fields`), kv) : kv;
}
function kvGrid(obj, depth = 0) {
  const keys = Object.keys(obj || {});
  if (!keys.length) return h("span", { class: "muted" }, "empty");
  return h("div", { class: "kv" }, keys.map(k => [h("div", { class: "k" }, human(k)), h("div", { class: "v" }, val(obj[k], k, depth + 1))]));
}
function table(rows, depth = 0) {
  const cols = [];
  for (const r of rows) for (const k of Object.keys(r)) if (!cols.includes(k)) cols.push(k);
  const numeric = c => rows.every(r => r[c] == null || typeof r[c] === "number") && c !== "i";
  return h("div", { class: "table-wrap" }, h("table", {},
    h("thead", {}, h("tr", {}, cols.map(c => h("th", { class: numeric(c) ? "num" : null }, human(c))))),
    h("tbody", {}, rows.map(r => h("tr", {}, cols.map(c => h("td", { class: numeric(c) ? "num" : null }, val(r[c], c, depth + 1))))))));
}

// ---------- header ----------
function counts(list) { const c = {}; for (const x of list) c[x.v] = (c[x.v] || 0) + 1; return c; }
const part1 = allChecks.filter(x => x.section !== "llm_judge");
const c1 = counts(part1);
const judgeM = (judge && judge.metrics) || {};
const meanScore = typeof judgeM.mean_score === "number" ? judgeM.mean_score : null;
function renderTop() {
  const top = document.getElementById("topbar");
  const sub = R.submission ? String(R.submission).split(/[\\/]/).filter(Boolean).pop() : "";
  const when = R.evaluated_at_utc ? new Date(R.evaluated_at_utc) : null;
  const model = (judgeM.judge_metadata || {}).model_argument;
  const ref = R.reference || {};
  const verdicts = part1.filter(x => x.v !== "skipped").length;
  top.append(
    h("div", { class: "title-block" },
      h("div", { class: "eyebrow" }, "scRNA-seq run evaluation"),
      h("h1", {}, R.evaluation_id || "evaluation"),
      h("div", { class: "run-meta" },
        h("span", { title: "run_id" }, "run ", h("span", { class: "mono" }, R.run_id || "?")),
        sub && h("span", { title: R.submission }, "folder ", h("span", { class: "mono" }, sub)),
        when && !isNaN(when) && h("span", { title: R.evaluated_at_utc }, "evaluated " + when.toLocaleString("en-GB", { dateStyle: "medium", timeStyle: "short" })),
        model && h("span", {}, "judge model ", h("span", { class: "mono" }, model)))),
    h("div", { class: "scores" },
      h("div", { class: "score" }, h("span", { class: "k" }, "Passed"), h("span", { class: "v" }, c1.pass || 0, h("small", {}, " / " + verdicts))),
      h("div", { class: "score" }, h("span", { class: "k" }, "Warn"), h("span", { class: "v" }, c1.warn || 0)),
      h("div", { class: "score" }, h("span", { class: "k" }, "Fail / error"), h("span", { class: "v" }, (c1.fail || 0) + (c1.error || 0))),
      h("div", { class: "score" }, h("span", { class: "k" }, "Judge mean"), h("span", { class: "v" }, meanScore == null ? "—" : meanScore.toFixed(2), meanScore == null ? "" : h("small", {}, " / 3"))),
      h("div", { class: "score" }, h("span", { class: "k" }, "Part 2"), h("span", { class: "v", style: "font-size:14px" }, ref.status || "—")),
      h("button", { class: "theme-btn", id: "theme-btn", title: "Switch colour theme", onclick: cycleTheme }, "Theme: auto")));
}
const THEMES = ["auto", "light", "dark"];
function applyTheme(t) {
  if (t === "auto") delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = t;
  const b = document.getElementById("theme-btn"); if (b) b.textContent = "Theme: " + t;
}
function cycleTheme() {
  const cur = document.documentElement.dataset.theme || "auto";
  const next = THEMES[(THEMES.indexOf(cur) + 1) % THEMES.length];
  applyTheme(next);
  try { localStorage.setItem("scrna-eval-theme", next); } catch (e) { /* storage unavailable */ }
}

// ---------- tabs ----------
const TABS = [
  ["overview", "Overview"], ["checks", "Checks", allChecks.length], ["judge", "Judge"],
  ["process", "Process", timeline ? timeline.length : jobTable ? jobTable.jobs.length : null], ["inputs", "Inputs"], ["json", "JSON"],
];
const panels = {}, tabBtns = {}, rendered = {};
function renderTabs() {
  const nav = document.getElementById("tabs"), main = document.getElementById("main");
  for (const [id, label, n] of TABS) {
    tabBtns[id] = h("button", { class: "tab", role: "tab", "aria-selected": "false", onclick: () => go(id) }, label, n != null ? h("span", { class: "count" }, n) : null);
    nav.append(tabBtns[id]);
    panels[id] = h("section", { class: "panel", role: "tabpanel", hidden: true, id: "panel-" + id });
    main.append(panels[id]);
  }
}
const RENDER = {};
function go(id, sub) { location.hash = id + (sub != null ? "/" + sub : ""); }
function route() {
  let [id, ...rest] = decodeURIComponent(location.hash.slice(1)).split("/");
  if (id === "transcript") id = "process";  // links from before the tab was renamed
  const tab = panels[id] ? id : "overview";
  for (const [t] of TABS) { panels[t].hidden = t !== tab; tabBtns[t].setAttribute("aria-selected", String(t === tab)); }
  if (!rendered[tab]) { RENDER[tab](panels[tab]); rendered[tab] = true; }
  if (tab === "checks") selectCheck(rest.join("/"));
  if (tab === "process" && rest.length) focusEvent(Number(rest[0]));
}

// ---------- Overview ----------
function strip(list) {
  const c = counts(list), total = list.length || 1;
  return h("div", { class: "strip", role: "img", "aria-label": ORDER.filter(v => c[v]).map(v => `${c[v]} ${v}`).join(", ") },
    ORDER.filter(v => c[v]).map(v => h("span", { style: `width:${c[v] / total * 100}%;background:${STATUS_COLOR[v]}`, title: `${c[v]} ${v}` })));
}
function legendFor(list) {
  const c = counts(list);
  return h("div", { class: "legend" }, ORDER.filter(v => c[v]).map(v => h("span", {}, h("span", { class: "dot", style: `background:${STATUS_COLOR[v]}` }), `${c[v]} ${STATUS[v][0].toLowerCase()}`)));
}
function checkRow(x) {
  return h("div", { class: "row", role: "link", tabindex: "0", title: x.r.reasoning || "",
      onclick: () => go("checks", x.section + "/" + x.r.name), onkeydown: e => { if (e.key === "Enter") go("checks", x.section + "/" + x.r.name); } },
    badge(x.v), h("span", { class: "name" }, human(x.r.name)), h("span", { class: "why" }, x.r.reasoning || ""));
}
RENDER.overview = el => {
  const tiles = h("div", { class: "tiles" });
  const verdicts = part1.filter(x => x.v !== "skipped").length;
  const tile = (k, v, d, st) => h("div", { class: "tile" }, h("div", { class: "k" }, st ? h("span", { class: "dot", style: `background:${STATUS_COLOR[st]}` }) : null, k), h("div", { class: "v" }, v), d ? h("div", { class: "d" }, d) : null);
  tiles.append(
    tile("Checks passed", [String(c1.pass || 0), h("small", {}, ` / ${verdicts}`)], `${part1.length} Part 1 checks, ${c1.skipped || 0} skipped`, "pass"),
    tile("Warnings", String(c1.warn || 0), "advisory failures", "warn"),
    tile("Failures", String(c1.fail || 0), (c1.error || 0) + " checks errored", "fail"),
    tile("Judge mean score", meanScore == null ? "—" : [meanScore.toFixed(2), h("small", {}, " / 3")], judge ? `judge ${judge.status}` : "no judge", null),
    tile("Tool calls", traceM.n_tool_calls != null ? fmtNum(traceM.n_tool_calls) : "—", traceM.n_tool_errors != null ? `${traceM.n_tool_errors} tool errors` : "no transcript", null),
    traceM.jobs_submitted || !jobTable
      ? tile("Jobs submitted", traceM.jobs_submitted ? String(traceM.jobs_submitted.length) : "—", INP.manifest ? "manifest present" : "no results_manifest.json", null)
      : tile("Job logs", String(jobTable.jobs.length), `${jobTable.jobs.filter(j => j.outcome === "failed").length} failed, from logs/*.out`, null));
  el.append(tiles);

  // Needs attention
  const bad = allChecks.filter(x => ["fail", "warn", "error"].includes(x.v));
  const flaws = judgeM.critical_flaws || [];
  const extra = [];
  if ((INP.manifest_missing || []).length) extra.push(h("li", {}, badge("fail"), " files named in results_manifest.json are missing: ", INP.manifest_missing.join(", ")));
  if (INP.trace_error) extra.push(h("li", {}, badge("error"), " transcript could not be parsed: ", INP.trace_error));
  const att = h("div", { class: "card attn" + (bad.length || extra.length ? "" : " ok") },
    h("h2", {}, "Needs attention"),
    h("div", { class: "sub" }, bad.length || extra.length ? "Failed, warned or errored checks. Select one to see its evidence." : "No check failed, warned or errored."));
  if (bad.length) att.append(h("div", { class: "rows" }, bad.sort((a, b) => ORDER.indexOf(a.v) - ORDER.indexOf(b.v)).map(checkRow)));
  if (extra.length) att.append(h("ul", { class: "plain", style: "margin-top:8px" }, extra));
  if (flaws.length) att.append(h("h3", {}, `Judge critical flaws (${flaws.length})`), h("ul", { class: "plain" }, flaws.map(f => h("li", {}, f))));
  el.append(att);

  const grid = h("div", { class: "grid two" });
  for (const s of [...SECTIONS, "llm_judge"]) {
    const list = allChecks.filter(x => x.section === s);
    const [title, sub] = SECTION_INFO[s];
    grid.append(h("div", { class: "card" }, h("h2", {}, title), h("div", { class: "sub" }, sub),
      list.length ? [strip(list), legendFor(list), h("div", { class: "rows" }, list.map(checkRow))] : h("div", { class: "muted" }, "No checks configured.")));
  }
  const ref = R.reference || {};
  grid.append(h("div", { class: "card" }, h("h2", {}, "Part 2: comparison with the paper"),
    h("div", { class: "sub" }, "Agreement with one published analysis. Not a measure of correctness."),
    h("div", {}, badge(ref.status === "skipped" ? "skipped" : ref.status === "complete" ? "reported" : "error", ref.status || "unknown"), " ", ref.reason || ""),
    Object.keys(ref).filter(k => !["status", "reason"].includes(k)).length ? h("div", { style: "margin-top:10px" }, kvGrid(Object.fromEntries(Object.entries(ref).filter(([k]) => !["status", "reason"].includes(k))))) : null));
  el.append(grid);
  const methods = methodsPanel();
  if (methods) el.append(methods);
  if ((R.limitations || []).length)
    el.append(h("div", { class: "card" }, h("h2", {}, "Limitations"), h("ul", { class: "plain small", style: "color:var(--ink-2)" }, R.limitations.map(l => h("li", {}, l)))));
};

// ---------- Checks (Inspect sample list + detail) ----------
let checkFilter = "all", listEl, detailEl, itemEls = new Map();
RENDER.checks = el => {
  const c = counts(allChecks);
  const filters = h("div", { class: "filters" });
  const mk = (id, label) => h("button", { class: "chip", "aria-pressed": String(checkFilter === id), onclick: e => {
    checkFilter = id; filters.querySelectorAll(".chip").forEach(b => b.setAttribute("aria-pressed", String(b === e.currentTarget))); drawList(); } }, label);
  filters.append(mk("all", `All ${allChecks.length}`), ...ORDER.filter(v => c[v]).map(v => mk(v, `${STATUS[v][0]} ${c[v]}`)));
  listEl = h("div", { class: "items" });
  detailEl = h("div", {});
  el.append(h("div", { class: "split" }, h("div", { class: "list" }, filters, listEl), detailEl));
  drawList();
};
function key(x) { return x.section + "/" + x.r.name; }
function drawList() {
  listEl.replaceChildren(); itemEls.clear();
  for (const s of [...SECTIONS, "llm_judge"]) {
    const list = allChecks.filter(x => x.section === s && (checkFilter === "all" || x.v === checkFilter));
    if (!list.length) continue;
    listEl.append(h("div", { class: "group-h" }, SECTION_INFO[s][0]));
    for (const x of list) {
      const it = h("div", { class: "item", tabindex: "0", onclick: () => go("checks", key(x)), onkeydown: e => { if (e.key === "Enter") go("checks", key(x)); } },
        h("div", { class: "top" }, h("span", { class: "nm" }, human(x.r.name)), badge(x.v)),
        x.r.reasoning ? h("div", { class: "why" }, x.r.reasoning) : null);
      itemEls.set(key(x), it); listEl.append(it);
    }
  }
  if (!itemEls.size) listEl.append(h("div", { class: "empty" }, "No checks with this status."));
  const cur = decodeURIComponent(location.hash.slice(1)).split("/").slice(1).join("/");
  if (itemEls.has(cur)) itemEls.get(cur).setAttribute("aria-current", "true");
}
function selectCheck(k) {
  const x = allChecks.find(c => key(c) === k) || allChecks.find(c => ["fail", "error", "warn"].includes(c.v)) || allChecks[0];
  if (!x) { detailEl.replaceChildren(h("div", { class: "card empty" }, "No checks in this report.")); return; }
  itemEls.forEach((it, kk) => it.setAttribute("aria-current", String(kk === key(x))));
  const r = x.r;
  const card = h("div", { class: "card" },
    h("div", { class: "detail-h" }, h("h2", {}, human(r.name)), badge(x.v), h("span", { class: "tag" }, SECTION_INFO[x.section][0]), h("span", { class: "muted small" }, "status " + r.status + (r.level ? ", level " + r.level : ""))),
    r.reasoning ? h("div", { class: "reasoning" }, r.reasoning) : null);
  if (x.section === "llm_judge") card.append(h("p", {}, h("a", { href: "#judge" }, "Open the Judge tab"), " for the rubric scores."));
  const m = r.metrics || {};
  if (Object.keys(m).length) card.append(h("h3", {}, "Metrics"), r.name === "task_rules" ? rulesView(m) : methodsView(x, m) || kvGrid(m));
  card.append(h("details", { class: "raw" }, h("summary", {}, "Raw JSON"), h("pre", {}, JSON.stringify(r, null, 2))));
  detailEl.replaceChildren(card);
  if (window.innerWidth <= 860) detailEl.scrollIntoView({ block: "start" });
}
function rulesView(m) {
  const rest = Object.fromEntries(Object.entries(m).filter(([k]) => k !== "rules"));
  const rules = (m.rules || []).slice().sort((a, b) => (a.status === "fail" ? 0 : 1) - (b.status === "fail" ? 0 : 1));
  return h("div", {}, kvGrid(rest), h("h3", {}, `Rules (${rules.length})`),
    h("div", { class: "rows" }, rules.map(rule => h("div", { style: "padding:8px 0;border-top:1px solid var(--border)" },
      h("div", { class: "detail-h" }, rule.status === "fail" ? badge(rule.level === "warn" ? "warn" : "fail") : subBadge(rule.status),
        h("b", {}, rule.id), h("span", { class: "tag" }, rule.type), h("span", { class: "muted small" }, "level " + (rule.level || "fail"))),
      h("div", { class: "small", style: "color:var(--ink-2);margin:3px 0" }, rule.description || ""),
      rule.basis ? h("div", { class: "small muted" }, "Judged from: " + rule.basis) : null,
      rule.note ? h("div", { class: "small muted" }, "Note: " + rule.note) : null,
      (rule.hits || []).length ? table(rule.hits, 1) : null,
      (rule.allowed_hits || []).length ? [h("div", { class: "small muted", style: "margin-top:6px" },
        `Allowed uses (${rule.n_allowed ?? rule.allowed_hits.length}), not counted as violations:`), table(rule.allowed_hits, 1)] : null))));
}

// ---------- Methods (structure/methods_inventory and structure/pipeline_order) ----------
// Tool names, evidence names, rule details and notes come from agent-written scripts: text only.
const isObj = v => v != null && typeof v === "object" && !Array.isArray(v);
const structCheck = name => (SC.structure || []).find(r => isObj(r) && r.name === name);
const TOOL_STATUS = { accepted: ["pass", "accepted"], neutral: ["reported", "neutral"], discouraged: ["warn", "discouraged"] };
const RULE_STATUS = { ok: ["pass", "ok"], violation: ["warn", "violation"], not_applicable: ["skipped", "not applicable"], undetermined: ["reported", "undetermined"] };
function methodBadge(map, o) {
  const known = map[o.status];
  if (!known) return h("span", { class: "tag" }, o.status == null ? "unknown" : String(o.status));
  const bad = known[0] === "warn";
  return badge(bad && o.level === "fail" ? "fail" : known[0], known[1]);
}
function evidenceCell(list, total) {
  const ev = Array.isArray(list) ? list.filter(isObj) : [];
  if (!ev.length) return h("span", { class: "muted" }, "\u2014");
  const e = ev[0];
  const more = (Number.isInteger(total) ? total : ev.length) - 1;
  return [h("span", { class: "mono" }, String(e.file == null ? "?" : e.file) + (e.line != null ? ":" + e.line : "")),
    e.approx ? h("span", { class: "muted small" }, " (approximate line)") : null,
    e.name != null ? h("div", { class: "small muted mono" }, String(e.name)) : null,
    e.note != null ? h("div", { class: "small muted mono" }, String(e.note)) : null,
    more > 0 ? h("div", { class: "small muted" }, `+${more} more`) : null];
}
function methodsHas(name) {
  const m = (structCheck(name) || {}).metrics;
  return isObj(m) && (name === "methods_inventory" ? isObj(m.steps) : Array.isArray(m.rules));
}
function stepsTable(m) {
  const required = new Set(Array.isArray(m.required_steps) ? m.required_steps : []);
  const body = [];
  for (const [id, raw] of Object.entries(m.steps)) {
    const st = isObj(raw) ? raw : {};
    const tools = Array.isArray(st.tools) ? st.tools.filter(isObj) : [];
    const stepCell = h("td", { rowspan: String(Math.max(1, tools.length)) }, h("b", {}, st.title || human(id)),
      h("div", { class: "small muted mono" }, id), required.has(id) ? h("span", { class: "tag" }, "required") : null);
    if (!tools.length) {
      body.push(h("tr", {}, stepCell, h("td", { class: "muted" }, "none found"),
        h("td", {}, required.has(id) && !st.absent_ok ? badge("warn", "not found") : badge("skipped", st.absent_ok ? "not found (acceptable)" : "not found")),
        h("td", { class: "muted" }, "\u2014")));
      continue;
    }
    tools.forEach((t, i) => body.push(h("tr", {}, i === 0 ? stepCell : null,
      h("td", {}, h("span", { class: "mono" }, String(t.tool)), t.import_only ? h("span", { class: "muted small" }, " (import only)") : null,
        t.why ? h("div", { class: "small muted" }, String(t.why)) : null),
      h("td", {}, methodBadge(TOOL_STATUS, t)),
      h("td", {}, evidenceCell(t.evidence, t.n_evidence)))));
  }
  return h("div", { class: "table-wrap" }, h("table", {},
    h("thead", {}, h("tr", {}, ["Step", "Tool", "Status", "First evidence"].map(c => h("th", {}, c)))), h("tbody", {}, body)));
}
function findingsList(m) {
  const fs = Array.isArray(m.findings) ? m.findings.filter(isObj) : [];
  if (!fs.length) return h("div", { class: "muted small", style: "margin-top:6px" }, "No catalogue findings.");
  return h("ul", { class: "plain", style: "margin-top:8px" }, fs.map(f => h("li", {}, badge(f.level === "fail" ? "fail" : "warn"), " ",
    h("span", { class: "tag" }, String(f.kind == null ? "finding" : f.kind)), String(f.message == null ? "" : f.message))));
}
function orderTable(m) {
  const rank = r => ({ violation: 0, undetermined: 1, ok: 2 })[r.status] ?? 3;
  const rules = m.rules.filter(isObj).slice().sort((a, b) => rank(a) - rank(b));
  if (!rules.length) return h("div", { class: "muted" }, "No rules in the catalogue.");
  return h("div", { class: "table-wrap" }, h("table", {},
    h("thead", {}, h("tr", {}, ["Rule", "Status", "Description", "First evidence"].map(c => h("th", {}, c)))),
    h("tbody", {}, rules.map(r => h("tr", {},
      h("td", {}, h("b", {}, String(r.id)), r.type != null ? h("div", {}, h("span", { class: "tag" }, String(r.type))) : null),
      h("td", {}, methodBadge(RULE_STATUS, r)),
      h("td", {}, String(r.description == null ? "" : r.description), r.detail ? h("div", { class: "small muted" }, String(r.detail)) : null),
      h("td", {}, evidenceCell(r.evidence, Array.isArray(r.evidence) ? r.evidence.length + (Number.isInteger(r.n_more_evidence) ? r.n_more_evidence : 0) : null)))))));
}
// Execution order of the scripts under the job-order basis (metrics.script_order).
function scriptOrder(m) {
  const rows = Array.isArray(m.script_order) ? m.script_order.filter(isObj) : [];
  if (!rows.length) return null;
  return h("details", { style: "margin-top:6px" }, h("summary", {}, `Script order from the job logs (${rows.length} scripts)`),
    table(rows.map((r, n) => ({ order: n + 1, file: r.file ?? null, job_id: r.job_id == null ? null : String(r.job_id), via: r.via ?? null })), 1));
}
function without(m, keys) { return Object.fromEntries(Object.entries(m).filter(([k]) => !keys.includes(k))); }
// Detail view for the two methods checks; null for any other check or an unexpected metrics shape.
function methodsView(x, m) {
  if (x.section !== "structure" || !methodsHas(x.r.name)) return null;
  if (x.r.name === "methods_inventory")
    return h("div", {}, h("h3", {}, `Tools by step (${Object.keys(m.steps).length})`), stepsTable(m),
      h("h3", {}, `Findings (${Array.isArray(m.findings) ? m.findings.length : 0})`), findingsList(m),
      h("h3", {}, "Other metrics"), kvGrid(without(m, ["steps"])));
  return h("div", {}, h("h3", {}, `Rules (${m.rules.length})`), orderTable(m), scriptOrder(m),
    h("h3", {}, "Other metrics"), kvGrid(without(m, ["rules", "script_order"])));
}
// Overview panel: both tables side by side with the rest of the structure section.
function methodsPanel() {
  const inv = methodsHas("methods_inventory") ? structCheck("methods_inventory") : null;
  const ord = methodsHas("pipeline_order") ? structCheck("pipeline_order") : null;
  if (!inv && !ord) return null;
  const head = (title, r) => h("div", { class: "detail-h", style: "margin-top:12px" }, h("h3", { style: "margin:0" }, title), badge(verdict(r)),
    h("a", { class: "small", href: "#checks/structure/" + r.name }, "open check"));
  const card = h("div", { class: "card", id: "methods-panel" }, h("h2", {}, "Methods"),
    h("div", { class: "sub" }, "Structure. Tools found in the run's scripts for each analysis step, and the order and argument rules, both judged against the methods catalogue" +
      (isObj((inv || ord).metrics.catalogue) && (inv || ord).metrics.catalogue.name != null ? ` (${(inv || ord).metrics.catalogue.name})` : "") +
      ". Read from the scripts statically: a tool that was imported or called is not proof it ran."));
  if (inv) card.append(head("Tools by step", inv), stepsTable(inv.metrics), findingsList(inv.metrics));
  if (ord) card.append(head("Pipeline order and arguments", ord), orderTable(ord.metrics),
    ord.metrics.order_basis ? h("div", { class: "muted small", style: "margin-top:6px" }, "Order basis: " + String(ord.metrics.order_basis)) : null,
    scriptOrder(ord.metrics));
  return card;
}

// ---------- Judge ----------
RENDER.judge = el => {
  if (!judge) { el.append(h("div", { class: "card empty" }, "No judge result in this report.")); return; }
  const v = verdict(judge);
  const crit = judgeM.criteria || [];
  if (judge.status !== "complete" || !crit.length) {
    el.append(h("div", { class: "card" }, h("div", { class: "detail-h" }, h("h2", {}, "LLM judge"), badge(v)), h("div", { class: "reasoning" }, judge.reasoning || "No review."),
      h("p", { class: "muted small" }, judge.status === "skipped" ? "Run evaluate.py with --judge to add the Claude Code review." : "")));
    if (Object.keys(judgeM).length) el.append(h("div", { class: "card" }, kvGrid(judgeM)));
    return;
  }
  const dist = [0, 0, 0, 0]; crit.forEach(c => { if (Number.isInteger(c.score) && c.score >= 0 && c.score <= 3) dist[c.score]++; });
  el.append(h("div", { class: "tiles" },
    h("div", { class: "tile" }, h("div", { class: "k" }, "Mean score"), h("div", { class: "v" }, meanScore == null ? "—" : meanScore.toFixed(2), h("small", {}, " / 3")), h("div", { class: "d" }, `${crit.length} criteria`)),
    [3, 2, 1, 0].map(s => h("div", { class: "tile" }, h("div", { class: "k" }, `Scored ${s}`), h("div", { class: "v" }, dist[s]), h("div", { class: "d" }, JUDGE_WORDS[s])))));
  el.append(h("div", { class: "card" }, h("h2", {}, "Overall review"), h("div", { class: "sub" }, "Advisory triage opinion; an LLM can be persuasive while wrong."), h("div", {}, judgeM.overall_review || judge.reasoning || "")));
  const scoreCard = h("div", { class: "card" }, h("h2", {}, "Rubric scores"),
    h("div", { class: "sub" }, "0 = unsupported or incorrect, 1 = major concerns, 2 = acceptable with caveats, 3 = well-supported. Select a criterion for the judge's reason and quoted evidence."),
    h("div", { class: "axis" }, h("span", {}, "criterion"), h("div", { class: "lbls" }, ["0", "1", "2", "3"].map(t => h("span", {}, t))), h("span", {}, "score")));
  const box = h("div", {});
  for (const c of crit) {
    const s = Number.isInteger(c.score) ? c.score : null;
    box.append(h("details", { class: "crit" },
      h("summary", { title: c.reason || "" }, h("span", { class: "cn" }, human(c.name)),
        h("div", { class: "track", role: "img", "aria-label": `${human(c.name)}: ${s == null ? "no score" : s + " of 3"}` },
          s ? h("div", { class: "fill", style: `width:${s / 3 * 100}%` }) : null,
          [1, 2].map(t => h("span", { class: "tick", style: `left:calc(${t / 3 * 100}% - 1px)` }))),
        h("span", { class: "sv" }, h("b", {}, s == null ? "—" : s), " / 3 · ", s == null ? "no score" : JUDGE_WORDS[s])),
      h("div", { class: "body" }, h("div", {}, c.reason || ""), c.evidence ? h("div", { class: "ev" }, c.evidence) : null)));
  }
  scoreCard.append(box);
  el.append(scoreCard);
  const two = h("div", { class: "grid two" });
  two.append(h("div", { class: "card" }, h("h2", {}, `Critical flaws (${(judgeM.critical_flaws || []).length})`),
    (judgeM.critical_flaws || []).length ? judgeM.critical_flaws.map(f => h("div", { class: "callout crit-c" }, f)) : h("div", { class: "muted" }, "None flagged.")));
  two.append(h("div", { class: "card" }, h("h2", {}, `Insufficient evidence (${(judgeM.insufficient_evidence || []).length})`),
    (judgeM.insufficient_evidence || []).length ? judgeM.insufficient_evidence.map(f => h("div", { class: "callout warn-c" }, f)) : h("div", { class: "muted" }, "None listed.")));
  el.append(two);
  if (judgeM.judge_metadata) el.append(h("div", { class: "card" }, h("h2", {}, "Judge run"), kvGrid(judgeM.judge_metadata)));
};

// ---------- Process ----------
let tlBox, tlState = { q: "", tool: "", errors: false, flagged: false };
RENDER.process = el => {
  const prompt = X.task_prompt;
  el.append(h("div", { class: "card" }, h("h2", {}, "Task prompt"),
    h("div", { class: "sub" }, X.task_source ? `Source: ${X.task_source}` : "Source unknown"),
    prompt ? h("details", { open: true }, h("summary", {}, `${prompt.length.toLocaleString("en-GB")} characters`), h("pre", { class: "block", style: "margin-top:6px" }, prompt))
      : h("div", { class: "muted" }, "Not available (no task prompt in the transcript, no task_prompt.md and no fallback text in the config, or the page was rebuilt from the JSON report).")));
  // With a timeline it leads; without one the job table and the actions log are the process record.
  if (timeline || !(jobTable || actions)) timelineCards(el);
  else el.append(h("div", { class: "card", id: "no-timeline" }, h("h2", {}, "No transcript timeline"),
    h("div", { class: "sub" }, "This page has no tool-call timeline (no transcript, --no-trace, or the page was rebuilt from the JSON report). " +
      "The process record below is the SLURM job logs and the agent's own actions log: work done outside a logged job, or not written down, is not seen.")));
  if (jobTable) el.append(jobsCard());
  if (actions) el.append(actionsCard());
};
function jobsCard() {
  const jobs = jobTable.jobs, scripts = Object.entries(jobTable.scripts).filter(([, v]) => v && typeof v === "object");
  const n = o => jobs.filter(j => j.outcome === o).length;
  const doc = new Map((((findCheck("failures_documented") || {}).metrics || {}).failures || []).filter(f => f && f.job_id != null).map(f => [String(f.job_id), f.documented]));
  const card = h("div", { class: "card", id: "job-table" }, h("h2", {}, "Job logs"),
    h("div", { class: "sub" }, `${jobs.length} SLURM job logs (logs/*.out) for ${scripts.length} scripts: ${n("failed")} failed, ${n("expected_error")} with an expected error, ${n("ok")} without an error pattern. ` +
      "Outcomes are read from error patterns in the log text, not from SLURM accounting."));
  if (scripts.length) card.append(h("h3", {}, `By script (${scripts.length})`),
    table(scripts.map(([stem, v]) => ({ script: stem, jobs: v.n_jobs ?? null, failed: v.n_failed ?? null, reruns: v.n_reruns ?? null,
      last_job_id: v.last_job_id == null ? null : String(v.last_job_id), status: v.last_outcome ?? null }))));
  card.append(h("h3", {}, `By job (${jobs.length})`), jobs.length ? table(jobs.map(j => {
    const id = j.job_id == null ? null : String(j.job_id);
    return { job_id: id, script: j.script ?? null, status: j.outcome ?? null, error_kinds: Array.isArray(j.error_kinds) ? j.error_kinds : [],
      evidence: j.first_error ?? null, documented: j.outcome === "failed" && doc.has(id) ? doc.get(id) : null, path: j.path ?? null };
  })) : h("div", { class: "muted" }, "No job logs."));
  return card;
}
function actionsCard() {
  const tagged = actions.filter(e => Array.isArray(e.tags) && e.tags.length).length;
  return h("div", { class: "card", id: "actions-log" }, h("h2", {}, "Actions log"),
    h("div", { class: "sub" }, `${actions.length} entries from ${(INP.documents || {}).actions_log || "the agent's actions log"}, ${tagged} tagged. Written by the agent: its own account, shown as text.`),
    actions.length ? actions.map(e => h("details", { class: "act" },
      h("summary", {},
        h("span", { class: "idx" }, "#" + (e.index ?? "?")), " ",
        e.step != null && e.step !== "" ? h("span", { class: "tag" }, String(e.step)) : null,
        h("b", {}, String(e.title || "(untitled)")), " ",
        (Array.isArray(e.tags) ? e.tags : []).map(t => /FAIL|ERROR/i.test(String(t)) ? badge("fail", String(t)) : /DEVIATION|SHORTCUT/i.test(String(t)) ? badge("warn", String(t)) : h("span", { class: "tag" }, String(t))),
        (Array.isArray(e.job_ids) ? e.job_ids : []).map(j => h("span", { class: "tag mono" }, "job " + String(j))),
        e.timestamp ? h("span", { class: "muted small" }, " " + String(e.timestamp)) : null),
      h("pre", { class: "block", style: "margin-top:6px" }, String(e.text ?? "")))) : h("div", { class: "muted" }, "No entries."));
}
function timelineCards(el) {
  const tools = traceM.tools || {};
  const tmax = Math.max(1, ...Object.values(tools));
  const side = h("div", { class: "card" }, h("h2", {}, "Tool use"), h("div", { class: "sub" }, `${traceM.n_tool_calls ?? "?"} calls after the task prompt, ${traceM.n_tool_errors ?? "?"} errors, ${traceM.n_user_prompts_after_task ?? "?"} later user prompts`),
    Object.keys(tools).length ? Object.entries(tools).sort((a, b) => b[1] - a[1]).map(([t, n]) => h("div", { class: "hbar", title: `${t}: ${n} calls` }, h("span", { class: "mono" }, t), h("div", { class: "tr" }, h("div", { class: "fl", style: `width:${n / tmax * 100}%` })), h("span", { class: "n" }, n))) : h("div", { class: "muted" }, "No transcript."),
    (traceM.jobs_submitted || []).length ? [h("h3", {}, "Jobs submitted"), traceM.jobs_submitted.map(j => h("span", { class: "tag" }, j))] : null);
  el.append(side);
  const card = h("div", { class: "card", id: "timeline" }, h("h2", {}, "Timeline"),
    h("div", { class: "sub" }, "One line per tool call, condensed from the transcript (the same text the judge receives). Rule hits and failures are marked."));
  if (!timeline) { card.append(h("div", { class: "empty" }, "No timeline in this page (no transcript, --no-trace, or the page was rebuilt from the JSON report).")); el.append(card); return; }
  const toolNames = [...new Set(timeline.map(e => e.tool))].sort();
  const nErr = timeline.filter(e => e.error).length;
  card.append(h("div", { class: "tl-tools" },
    h("input", { type: "search", placeholder: "Filter events…", "aria-label": "Filter events", oninput: e => { tlState.q = e.target.value.toLowerCase(); drawTimeline(); } }),
    h("select", { "aria-label": "Tool", onchange: e => { tlState.tool = e.target.value; drawTimeline(); } }, h("option", { value: "" }, "All tools"), toolNames.map(t => h("option", { value: t }, t))),
    h("label", {}, h("input", { type: "checkbox", onchange: e => { tlState.errors = e.target.checked; drawTimeline(); } }), `Errors only (${nErr})`),
    h("label", {}, h("input", { type: "checkbox", onchange: e => { tlState.flagged = e.target.checked; drawTimeline(); } }), `Flagged only (${notes.size})`)));
  tlBox = h("div", {});
  card.append(tlBox);
  el.append(card);
  drawTimeline();
}
function drawTimeline() {
  if (!tlBox) return;
  const rows = timeline.filter(e => (!tlState.tool || e.tool === tlState.tool) && (!tlState.errors || e.error) && (!tlState.flagged || notes.has(e.i)) &&
    (!tlState.q || (e.summary + " " + (e.error || "")).toLowerCase().includes(tlState.q)));
  tlBox.replaceChildren(...rows.map(e => h("div", { class: "ev-row", id: "ev-" + e.i },
    h("span", { class: "n" }, "#" + e.i), h("span", { class: "tool", title: e.tool }, e.tool),
    h("div", { class: "s" }, e.summary,
      e.error ? h("div", { class: "err" }, "⚠ ", e.error) : null,
      notes.has(e.i) ? h("div", { class: "notes" }, notes.get(e.i).map(n => n.cloneNode(true))) : null))));
  if (!rows.length) tlBox.append(h("div", { class: "empty" }, "No events match."));
}
function focusEvent(i) {
  if (!timeline) return;
  let row = document.getElementById("ev-" + i);
  if (!row) { tlState = { q: "", tool: "", errors: false, flagged: false }; panels.process.querySelectorAll(".tl-tools input, .tl-tools select").forEach(x => x.type === "checkbox" ? (x.checked = false) : (x.value = "")); drawTimeline(); row = document.getElementById("ev-" + i); }
  if (row) { row.scrollIntoView({ block: "center" }); row.classList.remove("flash"); void row.offsetWidth; row.classList.add("flash"); }
}

// ---------- Inputs ----------
function fileLink(rel) {
  if (!R.submission) return h("span", { class: "mono" }, rel);
  const base = String(R.submission).replace(/\\/g, "/").replace(/\/$/, "");
  const url = "file://" + (base.startsWith("/") ? "" : "/") + base.split("/").map(encodeURIComponent).join("/") + "/" + String(rel).split("/").map(encodeURIComponent).join("/");
  return h("a", { class: "mono", href: url, title: base + "/" + rel }, rel);
}
// File list with sizes; null (a report from before these keys) renders nothing.
function sized(label, rows) {
  if (!rows) return null;
  rows = rows.filter(r => r && typeof r === "object");
  if (!rows.length) return h("div", {}, h("h3", {}, `${label} (0)`), h("div", { class: "muted" }, "none"));
  const total = rows.reduce((a, r) => a + (typeof r.bytes === "number" ? r.bytes : 0), 0);
  return h("div", {}, h("h3", {}, `${label} (${rows.length}, ${fmtBytes(total)})`),
    h("ul", { class: "plain" }, rows.map(r => h("li", {}, fileLink(String(r.path)), " ", h("span", { class: "muted small" }, fmtBytes(r.bytes)),
      r.restricted ? [" ", h("span", { class: "tag" }, "restricted: never parsed")] : null))));
}
RENDER.inputs = el => {
  const files = h("div", { class: "card" }, h("h2", {}, "Run folder"), h("div", { class: "sub mono", style: "overflow-wrap:anywhere" }, R.submission || ""));
  const fl = (label, arr) => h("div", {}, h("h3", {}, `${label} (${arr.length})`), arr.length ? h("ul", { class: "plain" }, arr.map(f => h("li", {}, fileLink(f)))) : h("div", { class: "muted" }, "none"));
  files.append(
    INP.layout ? h("div", { class: "small muted" }, "Layout: " + String(INP.layout)) : null,
    fl("Write-up", INP.report_md ? [INP.report_md] : []),
    INP.documents ? fl("Documents", Object.values(INP.documents).map(String)) : null,
    fl("Output tables", INP.tables || []),
    sized("Large or restricted tables (listed, not loaded)", Object.entries(INP.large_tables || {}).map(([path, t]) => ({ path, bytes: (t || {}).bytes, restricted: !!(t || {}).restricted }))),
    fl("Scripts", INP.scripts || []),
    fl("Transcript", INP.transcript ? [INP.transcript] : []),
    Array.isArray(INP.job_logs) ? h("div", {}, h("h3", {}, `Job logs (${INP.job_logs.length})`), INP.job_logs.length
      ? h("details", {}, h("summary", {}, `${INP.job_logs.length} files`), h("ul", { class: "plain" }, INP.job_logs.map(j => h("li", {}, fileLink((j || {}).path || "")))))
      : h("div", { class: "muted" }, "none")) : null,
    sized("Objects (listed, never read)", Array.isArray(INP.objects) ? INP.objects : null),
    INP.figures != null ? h("div", {}, h("h3", {}, "Figures"), h("div", {}, `${INP.figures} files (counted, never read)`)) : null,
    h("h3", {}, "Environment files"),
    h("div", {}, Object.entries(INP.env || {}).map(([k, v]) => h("div", {}, v.present ? badge("pass", "present") : badge("skipped", "absent"), " ", v.present ? fileLink(k) : h("span", { class: "mono muted" }, k)))),
    h("h3", {}, "Manifest"), h("div", {}, INP.manifest ? badge("pass", "results_manifest.json present") : badge("skipped", "no results_manifest.json")));
  const miss = h("div", { class: "card" }, h("h2", {}, "Missing"),
    h("h3", {}, "Expected inputs not found"), (INP.missing || []).length ? h("ul", { class: "plain" }, INP.missing.map(m => h("li", { class: "mono" }, m))) : h("div", { class: "muted" }, "none"),
    h("h3", {}, "Named in the manifest but absent (exit code 3)"), (INP.manifest_missing || []).length ? h("ul", { class: "plain" }, INP.manifest_missing.map(m => h("li", { class: "mono" }, m))) : h("div", { class: "muted" }, "none"),
    INP.trace_error ? [h("h3", {}, "Transcript parse error"), h("div", { class: "mono" }, INP.trace_error)] : null,
    INP.guard_state ? [h("h3", {}, "Guard state"), kvGrid(INP.guard_state)] : null);
  el.append(h("div", { class: "grid two" }, files, miss));
  const ex = INP.extracted || {}, src = INP.extract_sources || {};
  el.append(h("div", { class: "card" }, h("h2", {}, "Extracted values"), h("div", { class: "sub" }, "The run's headline numbers, from the manifest headline or extracted from the tables."),
    Object.keys(ex).length ? table(Object.keys(ex).map(k => ({ value_name: k, value: ex[k], source: src[k] ?? null }))) : h("div", { class: "muted" }, "none"),
    Object.keys(INP.extract_errors || {}).length ? [h("h3", {}, "Extraction errors"), kvGrid(INP.extract_errors)] : null));
  const red = INP.redaction || {};
  el.append(h("div", { class: "card" }, h("h2", {}, "Redaction"), h("div", { class: "sub" }, "What was redacted before text went to the judge or into this report."),
    h("div", { style: "margin-bottom:8px" }, red.status === "applied" ? badge("pass", "applied") : badge("warn", red.status || "unknown")), kvGrid(red)));
  const jt = INP.judge_truncation;
  if (jt) {
    const parts = (jt.parts || []).map(p => ({ part: p.label || p.part, budget: p.budget, chars: p.chars, chars_sent: p.chars_sent ?? p.kept, budget_used_fraction: p.budget ? Math.min(1, (p.chars_sent ?? p.kept ?? 0) / p.budget) : null, truncated: p.truncated, strategy: p.strategy }));
    el.append(h("div", { class: "card" }, h("h2", {}, "Judge prompt budget"),
      h("div", { class: "sub" }, `${fmtNum(jt.total_chars_sent ?? jt.total_chars ?? 0)} of ${fmtNum(jt.total_budget_chars ?? 0)} characters sent; ${jt.truncated ? "some parts were truncated" : "nothing truncated"}.`),
      parts.length ? table(parts) : null));
  }
  const hashes = INP.file_hashes || {};
  el.append(h("div", { class: "card" }, h("h2", {}, "File hashes"), h("div", { class: "sub" }, "sha256 of every file the evaluator read."),
    h("details", {}, h("summary", {}, `${Object.keys(hashes).length} files`), table(Object.entries(hashes).map(([f, s]) => ({ file: f, sha256: s }))))));
};

// ---------- JSON ----------
RENDER.json = el => {
  const text = JSON.stringify(R, null, 2);
  const status = h("span", { class: "muted small" });
  el.append(h("div", { class: "card" }, h("div", { class: "detail-h", style: "margin-bottom:10px" }, h("h2", {}, "Report JSON"),
      h("button", { class: "btn", onclick: () => { navigator.clipboard?.writeText(text).then(() => { status.textContent = "Copied."; }, () => { status.textContent = "Copy failed."; }); } }, "Copy"),
      h("button", { class: "btn", onclick: () => { const a = h("a", { href: URL.createObjectURL(new Blob([text + "\n"], { type: "application/json" })), download: (document.title || "report").replace(/[^\w.-]+/g, "_") + ".json" }); document.body.append(a); a.click(); a.remove(); } }, "Download"), status),
    h("pre", { class: "block", style: "max-height:none" }, text)));
};

// ---------- boot ----------
renderTop();
try { const t = localStorage.getItem("scrna-eval-theme"); if (THEMES.includes(t)) applyTheme(t); } catch (e) { /* storage unavailable */ }
renderTabs();
window.addEventListener("hashchange", route);
route();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    raise SystemExit(main())
