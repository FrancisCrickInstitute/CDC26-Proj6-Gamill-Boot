"""Evaluation runs tables for the Single and Multi Paper Analysis tabs (Dash port of modules/judgement/make_report.py).

Each tab is built by make_section() from its own folder: docs/evaluations/single_paper/
and docs/evaluations/multi_paper/, one subfolder per run plus an optional comparison.json.
Rows are re-read each time the tab is opened, so new runs show up without rebuilding anything.
Clicking a verdict, the cost or an icon opens a modal with that run's details.
"""

import dash_ag_grid as dag
import dash_bootstrap_components as dbc
from dash import Input, Output, callback, dcc, html, no_update

from data.evaluations import fmt_dt, fmt_time, load_json, parse_ts, load_run, load_runs, run_ids, run_path, table_rows
from components import umap
from data.loader import MULTI_PAPER_DIR, SINGLE_PAPER_DIR

# Column sizing (see fitThenFill in assets/dashAgGridFunctions.js): each column is first
# sized to its content, then all are stretched to fill the page width without going below
# that size. The small count columns start from a fixed width narrower than their header
# text, with the header wrapping (see _compact).


def _icon_column(name: str, icon: str, disabled: bool = False, enabled_field: str | None = None) -> dict:
    """A column holding an icon button."""
    return {
        "colId": icon,
        "headerName": name,
        "cellRenderer": "IconButton",
        "cellRendererParams": {"icon": icon, "label": name, "disabled": disabled, "enabledField": enabled_field},
        "sortable": False,
        "minWidth": 82 if name != "Results" else 70,  # header word on one line
        "cellClass": "cell-icon",
        "headerClass": "header-center",
    }


def _num(field: str, formatter: str = "fmtDash") -> dict:
    return {"field": field, "type": "rightAligned", "valueFormatter": {"function": f"{formatter}(params.value)"}}


def _compact(col: dict, width: int) -> dict:
    """A fixed narrow column: header text wraps, cell and header padding are reduced."""
    return {
        **col,
        "width": width,
        "minWidth": width,
        "wrapHeaderText": True,
        "autoHeaderHeight": True,
        "headerClass": "col-compact",
        "cellClass": "col-compact",
    }


_WRAP = {"wrapText": True, "autoHeight": True}

# The pinned Model and Skills columns are the row labels; the pinned edge draws the dividing line.
_MAIN = {"pinned": "left", "cellClass": "cell-strong"}

RUN_COLUMNS = [
    {"field": "Model", **_MAIN, **_WRAP, "cellClass": "cell-strong cell-wrap", "minWidth": 90},
    {"field": "Skills", **_MAIN, **_WRAP, "cellClass": "cell-strong cell-wrap", "minWidth": 70},
    {"field": "Judged", "headerName": "Judged (UTC)", "valueFormatter": {"function": "fmtNoUtc(params.value)"}, **_WRAP, "minWidth": 85},
    {"field": "Outcome", "cellRenderer": "OutcomeBadge", "autoHeight": True, "minWidth": 105},
    {"field": "Log check", "cellRenderer": "VerdictBadge", "cellRendererParams": {"countField": "log_warnings", "view": "log"}, "minWidth": 95},
    {
        "field": "Judge",
        "cellRenderer": "VerdictBadge",
        "cellRendererParams": {"countField": "judge_warnings", "empty": "not run", "view": "judge"},
        "minWidth": 95,
    },
    {
        # Rule check + judge on whether the agent read other runs' results (FAIL if either fails).
        "field": "Other results",
        "cellRenderer": "VerdictBadge",
        "cellRendererParams": {"countField": "other_warnings", "empty": "not run", "view": "other"},
        "minWidth": 95,
    },
    _compact(_num("Tool calls"), 84),  # wide enough for the header on one line
    _compact(_num("Turns"), 58),
    _compact(_num("Prompts"), 70),
    _num("Tokens", "fmtTokens"),
    # No dots in field names: AG Grid reads "a.b" as a nested path (data.a.b), which shows as blank.
    {"field": "est_cost", "headerName": "Est. cost", "type": "rightAligned", "cellRenderer": "CostButton", "minWidth": 85},
    _num("Time", "fmtDuration"),
    _icon_column("Decisions", "decisions", enabled_field="has_decisions"),  # only runs with a decisions.json
    _icon_column("Transcript", "transcript"),
    _icon_column("Results", "results", enabled_field="has_results"),  # only runs with UMAP parquet files
]


def _runs_grid(grid_id: str) -> dag.AgGrid:
    return dag.AgGrid(
        id=grid_id,
        rowData=[],
        columnDefs=RUN_COLUMNS,
        defaultColDef={
            "sortable": True,
            "resizable": True,
            "filter": False,
            "suppressMovable": False,
            # Headers wrap onto two lines when a column is squeezed to fit the page.
            "wrapHeaderText": True,
            "autoHeaderHeight": True,
            "minWidth": 60,
        },
        dashGridOptions={
            "animateRows": True,
            "enableCellTextSelection": True,
            "ensureDomOrder": True,
            "domLayout": "autoHeight",
            "getRowId": "params.data.Run",
            "suppressColumnVirtualisation": True,  # so off-screen columns are sized too
            # Drag a header to reorder columns; dragging one out of the grid does not hide it.
            "suppressDragLeaveHidesColumns": True,
            # Columns with a fixed width are not content-sized by fitThenFill.
            "context": {"fixedCols": [c.get("colId") or c["field"] for c in RUN_COLUMNS if "width" in c]},
        },
        eventListeners={
            "firstDataRendered": ["fitThenFill(params)"],
            "rowDataUpdated": ["fitThenFill(params)"],
            "gridSizeChanged": ["refillWidth(params)"],
        },
        className="ag-theme-alpine studies-grid eval-grid",
        style={"height": None},
    )


def _run_modal(prefix: str) -> dbc.Modal:
    return dbc.Modal(
        [
            dbc.ModalHeader(dbc.ModalTitle(id=f"{prefix}-run-modal-title", className="fs-5"), className="run-modal-header"),
            dbc.ModalBody(id=f"{prefix}-run-modal-body"),
        ],
        id=f"{prefix}-run-modal",
        is_open=False,
        size="xl",
        scrollable=True,
    )


# ---------- run detail ----------


def _badge(verdict: str | None, empty: str = "—") -> html.Span:
    cls = {"PASS": "pass", "FAIL": "fail", "WARN": "warn"}.get(verdict, "none")
    return html.Span(verdict or empty, className=f"verdict-badge verdict-{cls}")


def _muted(text) -> html.Span:
    return html.Span(text, className="eval-muted")


def _rule_list(items: list[dict], empty: str = "none") -> html.Ul:
    if not items:
        return html.Ul(html.Li(empty))
    return html.Ul(
        [
            html.Li(
                [
                    html.B(p.get("rule", "?")),
                    " ",
                    _muted(f"{p.get('source', '')} · {p.get('tool', '')}"),
                    html.Br(),
                    html.Code(p.get("detail", "")),
                ]
            )
            for p in items
        ]
    )


def _card(title, *body, wide: bool = False) -> html.Div:
    return html.Div([html.H4(title), *body], className="eval-card" + (" eval-card-wide" if wide else ""))


def _count_badge(n: int) -> html.Span:
    return html.Span(n, className="verdict-badge verdict-" + ("warn" if n else "none"))


_WARN_NOTE = "Warnings don't change the verdict; they flag things for a human to look at."


def log_view(run: dict) -> html.Div:
    """Everything in log_check.json: verdict, what was scanned, problems and warnings."""
    log = run["detail"]["log"]
    if not log:
        return html.P(["No ", html.Code("log_check.json"), " in this run folder."], className="eval-muted")
    scanned = [
        f"{log.get('n_tool_calls', '?')} tool calls scanned in {', '.join(log.get('sources', [])) or '—'}",
        f"dataset {log['dataset']}" if log.get("dataset") else None,
        f"data file {log['data_file']}" if log.get("data_file") else None,
        f"author label columns {', '.join(map(str, log['label_cols']))}" if log.get("label_cols") else None,
    ]
    return html.Div(
        [
            html.Div(
                [
                    _card(
                        ["Log check ", _badge(log.get("verdict"))],
                        html.P(" · ".join(x for x in scanned if x), className="eval-muted"),
                        html.H5(["Problems ", _count_badge(len(log.get("problems", [])))]),
                        html.P("Any problem makes the verdict FAIL.", className="eval-muted"),
                        _rule_list(log.get("problems", [])),
                        wide=True,
                    ),
                    _card(
                        ["Warnings ", _count_badge(run["log_warnings"])],
                        html.P(_WARN_NOTE, className="eval-muted"),
                        _rule_list(log.get("warnings", [])),
                        wide=True,
                    ),
                ],
                className="eval-cards",
            ),
        ]
    )


def split_sentences(text: str) -> list[str]:
    """Split prose into sentences, never inside `backtick code` (which often contains full stops).

    A sentence ends at . ! or ? followed by a space and a capital letter, quote or bracket.
    """
    out, buf, in_code = [], "", False
    for i, ch in enumerate(text):
        buf += ch
        if ch == "`":
            in_code = not in_code
        nxt = text[i + 1 : i + 3]
        if not in_code and ch in ".!?" and len(nxt) == 2 and nxt[0] == " " and (nxt[1].isupper() or nxt[1] in "'\"(`"):
            out.append(buf.strip())
            buf = ""
    if buf.strip():
        out.append(buf.strip())
    return out


def _inline_code(sentence: str) -> list:
    """Text with `backtick` spans shown as inline code."""
    parts = sentence.split("`")
    return [html.Code(part, className="judge-code") if i % 2 else part for i, part in enumerate(parts) if part]


def _readable(text: str, cls: str = "judge-sentence") -> list:
    """One block per sentence, with inline code, so long judge text reads as short lines."""
    return [html.P(_inline_code(sent), className=cls) for sent in split_sentences(str(text))]


def judge_view(run: dict) -> html.Div:
    """Everything in verdict.json: verdict, evidence and the judge's warnings."""
    judge, judge_warn = run["detail"]["judge"], run["detail"]["judge_warnings"]
    if not judge:
        return html.P(["No ", html.Code("verdict.json"), ". Run ", html.Code(f"modules/judgement/run_judge.sh {run['Run']}"), " to add one."])
    return html.Div(
        [
            html.Div(
                [
                    _card(
                        [
                            "Judge ",
                            _badge(judge.get("verdict"), "not run"),
                            " ",
                            _muted(f"source: {judge.get('source', '—')} · judged {run['Judged'] or '—'} · model {judge.get('model', '—')}"),
                        ],
                        html.H5("Evidence"),
                        html.Div(_readable(judge.get("evidence") or "none"), className="judge-text"),
                        wide=True,
                    ),
                ]
                # The Warnings section only appears when the judge raised any.
                + (
                    [
                        _card(
                            ["Warnings ", _count_badge(len(judge_warn))],
                            html.P(_WARN_NOTE, className="eval-muted"),
                            html.Ol([html.Li(_readable(w), className="judge-warning") for w in judge_warn], className="judge-warnings"),
                            wide=True,
                        )
                    ]
                    if judge_warn
                    else []
                ),
                className="eval-cards",
            ),
        ]
    )


def other_results_view(run: dict) -> html.Div:
    """other_results_check.json (rule check) and verdict.other_results.json (judge): did the run read other runs' results?"""
    d = run["detail"]
    check, judge = d.get("other_check"), d.get("other_judge")
    if not check and not judge:
        return html.P(
            ["No ", html.Code("other_results_check.json"), " or ", html.Code("verdict.other_results.json"), " in this run folder."],
            className="eval-muted",
        )
    cards = []
    if check:
        where = [
            f"own results folder: {check.get('own_results') or '—'}" + ("" if check.get("own_results_set", True) else " (guessed)"),
            f"{check.get('n_tool_calls', '?')} tool calls scanned in {', '.join(check.get('sources', [])) or '—'}",
        ]
        cards += [
            _card(
                ["Rule check ", _badge(check.get("verdict"))],
                html.P(" · ".join(where), className="eval-muted"),
                html.H5(["Problems ", _count_badge(len(check.get("problems", [])))]),
                html.P("Any problem makes the verdict FAIL.", className="eval-muted"),
                _rule_list(check.get("problems", [])),
                wide=True,
            ),
        ]
        if check.get("warnings"):
            cards.append(
                _card(
                    ["Warnings ", _count_badge(len(check["warnings"]))],
                    html.P(_WARN_NOTE, className="eval-muted"),
                    _rule_list(check["warnings"]),
                    wide=True,
                )
            )
    if judge:
        warns = [str(w) for w in judge.get("warnings") or []]
        when = parse_ts(judge.get("judged_at"))
        cards.append(
            _card(
                [
                    "Judge ",
                    _badge(judge.get("verdict"), "not run"),
                    " ",
                    _muted(f"source: {judge.get('source', '—')} · judged {fmt_dt(when) or '—'} · model {judge.get('model', '—')}"),
                ],
                html.H5("Evidence"),
                html.Div(_readable(judge.get("evidence") or "none"), className="judge-text"),
                wide=True,
            )
        )
        if warns:
            cards.append(
                _card(
                    ["Judge warnings ", _count_badge(len(warns))],
                    html.P(_WARN_NOTE, className="eval-muted"),
                    html.Ol([html.Li(_readable(w), className="judge-warning") for w in warns], className="judge-warnings"),
                    wide=True,
                )
            )
    return html.Div(html.Div(cards, className="eval-cards"))


def decisions_view(run: dict) -> html.Div:
    """The run's major decisions (decisions.json), stage by stage in pipeline order, numbered throughout."""
    dec = run["detail"].get("decisions")
    if not dec:
        return html.P(["No ", html.Code("decisions.json"), " in this run folder."], className="eval-muted")
    cards, n = [], 0
    for stage in dec.get("stages", []):
        items = []
        for d in stage.get("decisions", []):
            n += 1
            items.append(
                html.Li(
                    [
                        html.Div([html.Span(f"{n}", className="dec-num"), html.B(d.get("title", ""))], className="dec-title"),
                        html.Div(d.get("what", ""), className="dec-what"),
                        html.Div(["Why: ", d["why"]], className="dec-why") if d.get("why") else None,
                        (
                            html.Div(
                                [html.Code(d["evidence"]), " ", _muted(f"transcript line {d['line']}") if d.get("line") else None],
                                className="dec-evidence",
                            )
                            if d.get("evidence")
                            else None
                        ),
                    ],
                    className="dec-item",
                )
            )
        cards.append(_card(stage.get("stage", ""), html.Ol(items, className="dec-list"), wide=True))
    summary = [html.P(dec["summary"], className="dec-summary")] if dec.get("summary") else []
    return html.Div(summary + [html.Div(cards, className="eval-cards")])


def _session_card(run: dict) -> html.Div:
    d, tok, secs, cost = run["detail"], run["detail"]["tokens"], run["Time"], run["Cost"]
    usage = (
        f"input {tok['input']:,} · output {tok['output']:,} · cache read {tok['cache_read']:,} · cache write {tok['cache_write']:,}"
        if tok
        else "no usage data"
    )
    time_note = (
        f"sum of {d['n_durations']} recorded turn durations; a turn still running when the log was copied has none"
        if secs is not None
        else "no turn durations in the log"
    )
    lines = [
        f"models in log {', '.join(d['session_models']) or '?'}",
        f"skills {run['Skills']}",
        f"log span {run['Analysis began'] or '?'} → {run['Analysis finished'] or '?'}",
        f"active time {fmt_time(secs) if secs is not None else '—'} ({time_note})",
        f"tokens: {usage}",
        f"cost: {f'${cost:.3f}' if cost is not None else 'not in log'}",
        f"subagent logs: {d['n_subagent_logs']}",
    ]
    body = [x for line in lines for x in (line, html.Br())][:-1]
    return html.Div(_card("Session", html.P(body, className="eval-mono"), wide=True), className="eval-cards")


_EVENT_LABELS = {"prompt": "User input", "text": "Assistant", "output": "Tool output", "error": "Tool error", "init": "Session start"}


def transcript_view(run: dict) -> html.Div:
    """Session numbers, then every prompt, message, tool call and tool output in order."""
    if not run["events"]:
        return html.Div([_session_card(run), html.P("No transcript.json in this run folder.", className="eval-muted")])
    items = []
    for ev in run["events"]:
        kind, body = ev[0], ev[1]
        label = f"Tool call · {ev[2]}" if kind == "tool" else _EVENT_LABELS.get(kind, kind)
        items.append(html.Div([html.Div(label, className="ev-label"), html.Pre(body)], className=f"ev ev-{kind}"))
    return html.Div([_session_card(run), html.H5("Transcript", className="mt-3"), html.Div(items, className="eval-timeline")])


_COST_LINES = {
    "input": "Input",
    "output": "Output (incl. thinking)",
    "cache_write_5m": "Cache write (5 min)",
    "cache_write_1h": "Cache write (1 hour)",
    "cache_read": "Cache read",
}
_LEVEL_CLASS = {5: "pass", 4: "pass", 3: "warn", 2: "fail", 1: "fail"}
_METRIC_NAMES = {"total_tokens": "Tokens", "turns": "Turns", "tool_calls": "Tool calls"}


def _table(header: list[str], rows: list[list], right_from: int = 1) -> dbc.Table:
    """A small table; columns from right_from onwards are right-aligned numbers."""

    def cell(tag, i, v):
        return tag(v, className="text-end" if i >= right_from else None)

    return dbc.Table(
        [
            html.Thead(html.Tr([cell(html.Th, i, h) for i, h in enumerate(header)])),
            html.Tbody([html.Tr([cell(html.Td, i, v) for i, v in enumerate(r)]) for r in rows]),
        ],
        size="sm",
        className="eval-table",
    )


def cost_view(run: dict) -> html.Div:
    """Output of modules/cost_eval/cost.py for this run: estimated cost, levels and tool calls."""
    ce = run["detail"].get("cost_eval")
    if not ce:
        return html.P("No session log to measure (or modules/cost_eval/cost.py is missing).", className="eval-muted")
    raw, evals, est = ce["raw"], ce["evals"], ce["estimated_cost"]

    if est:
        price_body = []
        for model, m in est["by_model"].items():
            rows = [[_COST_LINES[k], f"{b['tokens']:,}", f"${b['usd_per_mtok']:g}", f"${b['usd']:.2f}"] for k, b in m["breakdown"].items()]
            rows.append([html.B("Total"), f"{sum(b['tokens'] for b in m['breakdown'].values()):,}", "", html.B(f"${m['usd']:.2f}")])
            price_body += [html.H5(model), _table(["Token type", "Tokens", "Price / M tokens", "Cost"], rows)]
        if est["unpriced_models"]:
            price_body.append(html.P(f"No price set for {', '.join(est['unpriced_models'])}; not included in the total.", className="eval-muted"))
        price_title = ["Estimated cost ", html.Span(f"~${est['total_usd']:,.2f}", className="verdict-badge verdict-none")]
    else:
        price_body = [html.P("No prices in cost_config.json, so no estimate.", className="eval-muted")]
        price_title = "Estimated cost"

    level_rows = []
    for metric, e in evals.items():
        lvl = e["level"]
        level_rows.append(
            [
                _METRIC_NAMES.get(metric, metric),
                f"{raw[metric]:,}",
                html.Span(f"L{lvl}", className=f"verdict-badge verdict-{_LEVEL_CLASS.get(lvl, 'none')}") if lvl else "—",
                "none" if e["limit"] is None else f"{e['limit']:,}" + (" (over)" if e["within_limit"] is False else ""),
            ]
        )
    tool_rows = [[tool, f"{n:,}"] for tool, n in raw["tool_calls_by_tool"].items()]

    return html.Div(
        html.Div(
            [
                _card(
                    price_title,
                    html.P(
                        "What these tokens would cost at Anthropic API list prices. "
                        "Runs on a prepaid plan are not billed this way; use it to compare runs.",
                        className="eval-muted",
                    ),
                    *price_body,
                    wide=True,
                ),
                _card(
                    "Cost eval levels",
                    html.P("5 = what a good run normally uses, 1 = far too little or too much. The ranges are placeholders.", className="eval-muted"),
                    _table(["Measure", "Value", "Level", "Limit"], level_rows),
                ),
                _card(["Tool calls by tool ", _count_badge(raw["tool_calls"])], _table(["Tool", "Calls"], tool_rows)),
            ]
            + (
                [_card("Log problems", html.P(f"{raw['unreadable_lines']} unreadable lines in the session log.", className="eval-muted"), wide=True)]
                if raw["unreadable_lines"]
                else []
            ),
            className="eval-cards",
        )
    )


# Modal title and body for each clickable cell.
_VIEWS = {
    "log": ("Log Check", log_view),
    "judge": ("Judgement", judge_view),
    "other": ("Other Results Check", other_results_view),
    "transcript": ("Transcript", transcript_view),
    "cost": ("Estimated Cost", cost_view),
    "decisions": ("Decisions", decisions_view),
}


# ---------- comparison diagram ----------

_CMP_LABELS = {"same": "Same", "similar": "Similar", "different": "Different"}
_CMP_ORDER = ("same", "similar", "different", "only_a", "only_b")


def _cmp_box(text: str | None, status: str) -> html.Div:
    if not text:
        return html.Div("Not done", className="cmp-box cmp-box-empty")
    return html.Div(text, className=f"cmp-box cmp-box-{status}")


def run_label(row: dict) -> str:
    """A run named by its skill set: "ClawBio", "Fable-5-1", or "No Skills"."""
    skills = row.get("Skills") or "None"
    return "No Skills" if skills == "None" else skills


def comparison_view(cmp: dict | None, rows: list[dict]) -> html.Div | None:
    """Side-by-side diagram of two runs' decisions, step by step (docs/evaluations/comparison.json).

    Each row: step name, run A's choice, a coloured link saying Same / Similar / Different
    (or that only one run did it), run B's choice.
    """
    if not cmp or len(cmp.get("runs", [])) != 2:
        return None
    a, b = cmp["runs"]
    by_run = {r["Run"]: r for r in rows}
    # Runs are named by their set-up (model + skills), not their folder name.
    # "labels" in comparison.json name the two runs; otherwise they are named by their skills.
    given = cmp.get("labels") or []
    name = {run: (given[i] if i < len(given) else run_label(by_run.get(run, {"Skills": "None"}))) for i, run in enumerate((a, b))}
    labels = {**_CMP_LABELS, "only_a": f"Only {name[a]}", "only_b": f"Only {name[b]}"}

    def head(run):
        return html.Div(html.Div(name[run], className="cmp-run"), className="cmp-head")

    counts = {k: sum(1 for x in cmp["rows"] if x["status"] == k) for k in _CMP_ORDER}
    legend = html.Div(
        [
            html.Span([html.Span(className=f"cmp-dot cmp-dot-{k}"), f"{labels[k]} ({counts[k]})"], className="cmp-key")
            for k in _CMP_ORDER
            if counts[k]
        ],
        className="cmp-legend",
    )
    body = [html.Div([html.Div(), head(a), html.Div(), head(b)], className="cmp-row cmp-row-head")]
    for x in cmp["rows"]:
        st = x["status"]
        body.append(
            html.Div(
                [
                    html.Div(x["step"], className="cmp-step"),
                    _cmp_box(x.get("a"), st),
                    html.Div(html.Span(labels.get(st, st), className=f"cmp-pill cmp-pill-{st}"), className=f"cmp-link cmp-link-{st}"),
                    _cmp_box(x.get("b"), st),
                ],
                className="cmp-row",
            )
        )
    content = [
        legend,
        html.Div(body, className="cmp-grid"),
        # The note from comparison.json sits at the bottom; "{a}" / "{b}" become the runs' names.
        (html.P("Note: " + cmp["note"].replace("{a}", name[a]).replace("{b}", name[b]), className="source-note") if cmp.get("note") else None),
    ]
    # Closed by default: click the "Comparison" header to open it.
    return html.Div(
        dbc.Accordion(
            dbc.AccordionItem(content, title="Comparison", item_id="comparison"),
            start_collapsed=True,
            className="cmp-accordion",
        ),
        className="cmp-section",
    )


# ---------- sections ----------


def make_section(prefix: str, folder, tab_id: str) -> html.Div:
    """Runs table, run modal and Comparison for the runs in `folder`, shown on tab `tab_id`.

    Component ids start with `prefix`, so several sections can live on one page.
    """
    grid_id, cmp_id, modal_id = f"{prefix}-grid", f"{prefix}-comparison", f"{prefix}-run-modal"

    @callback(Output(grid_id, "rowData"), Output(cmp_id, "children"), Input("studies-tabs", "active_tab"))
    def load_tables(active_tab: str):
        """Re-read the folder whenever this tab is shown (cached on file times, so this is cheap)."""
        if active_tab != tab_id:
            return no_update, no_update
        rows = table_rows(load_runs(folder))
        return rows, comparison_view(load_json(folder / "comparison.json"), rows)

    @callback(
        Output(modal_id, "is_open"),
        Output(f"{modal_id}-title", "children"),
        Output(f"{modal_id}-body", "children"),
        Input(grid_id, "cellRendererData"),
        prevent_initial_call=True,
    )
    def show_run(data: dict | None):
        """Open the clicked verdict, cost or icon for that run."""
        data = data or {}
        name, view = data.get("rowId"), data.get("value")
        # Only accept names of real run folders (rowId comes from the browser).
        known = run_ids(folder)  # skill-set folder names
        if name in known and view == "results":
            # Open straight away with a spinner inside the modal; fill_results() then builds the
            # controls and plot (reading the metadata takes a second or two the first time).
            body = html.Div(
                [
                    dcc.Store(id=f"{prefix}-results-run", data=name),
                    dcc.Loading(html.Div(id=f"{prefix}-results-body", className="results-body"), type="circle", color="#4066AA"),
                ]
            )
            return True, "Results", body
        if name not in known or view not in _VIEWS:
            return no_update, no_update, no_update
        title, render = _VIEWS[view]
        return True, title, render(load_run(run_path(folder, name), folder))

    @callback(Output(f"{prefix}-results-body", "children"), Input(f"{prefix}-results-run", "data"))
    def fill_results(name):
        """Runs as soon as the Results modal opens; its spinner shows inside the modal meanwhile."""
        if name not in run_ids(folder):
            return no_update
        run_dir = run_path(folder, name)
        return umap.results_view(prefix, run_dir, run_label(load_run(run_dir, folder)), name)

    umap.register(prefix, folder)
    return html.Div([_run_modal(prefix), _runs_grid(grid_id), html.Div(id=cmp_id)])


single_paper_layout = make_section("single", SINGLE_PAPER_DIR, "single-paper")
multi_paper_layout = make_section("multi", MULTI_PAPER_DIR, "multi-paper")
