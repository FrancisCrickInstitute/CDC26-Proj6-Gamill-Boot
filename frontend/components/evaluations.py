"""Evaluation runs table for the Single Paper Analysis tab (Dash port of modules/judgement/make_report.py).

Rows are read from docs/evaluations/<run>/ each time the tab is opened, so new runs
show up without rebuilding anything. The Decisions and Transcript icons open a modal
with the log check, judge verdict, session numbers and the full transcript.
"""

import dash_ag_grid as dag
import dash_bootstrap_components as dbc
from dash import Input, Output, callback, html, no_update

from data.evaluations import fmt_time, load_run, load_runs, table_rows
from data.loader import EVALUATIONS_DIR

# Column sizing (see fitThenFill in assets/dashAgGridFunctions.js): each column is first
# sized to its content, then all are stretched to fill the page width without going below
# that size. The small count columns start from a fixed width narrower than their header
# text, with the header wrapping (see _compact).


def _icon_column(name: str, icon: str, disabled: bool = False) -> dict:
    """A column holding an icon button."""
    return {
        "colId": icon,
        "headerName": name,
        "cellRenderer": "IconButton",
        "cellRendererParams": {"icon": icon, "label": name, "disabled": disabled},
        "sortable": False,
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


# The pinned Model and Skills columns are the row labels; the pinned edge draws the dividing line.
_MAIN = {"pinned": "left", "cellClass": "cell-strong"}

RUN_COLUMNS = [
    {"field": "Model", **_MAIN},
    {"field": "Skills", **_MAIN},
    {"field": "Judged", "headerName": "Judged (UTC)", "valueFormatter": {"function": "fmtNoUtc(params.value)"}},
    {"field": "Outcome", "cellRenderer": "OutcomeBadge", "autoHeight": True},
    {"field": "Log check", "cellRenderer": "VerdictBadge", "cellRendererParams": {"countField": "log_warnings", "view": "log"}},
    {"field": "Judge", "cellRenderer": "VerdictBadge", "cellRendererParams": {"countField": "judge_warnings", "empty": "not run", "view": "judge"}},
    _compact(_num("Tool calls"), 58),
    _compact(_num("Turns"), 58),
    _compact(_num("Prompts"), 70),
    _num("Tokens", "fmtTokens"),
    _num("Cost", "fmtCost"),
    _num("Time", "fmtDuration"),
    _icon_column("Decisions", "decisions", disabled=True),
    _icon_column("Transcript", "transcript"),
    _icon_column("Results", "results", disabled=True),
]

_runs_grid = dag.AgGrid(
    id="evaluations-grid",
    rowData=[],
    columnDefs=RUN_COLUMNS,
    defaultColDef={"sortable": True, "resizable": True, "filter": False},
    dashGridOptions={
        "animateRows": True,
        "enableCellTextSelection": True,
        "ensureDomOrder": True,
        "domLayout": "autoHeight",
        "getRowId": "params.data.Run",
        "suppressColumnVirtualisation": True,  # so off-screen columns are sized too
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



_run_modal = dbc.Modal(
    [
        dbc.ModalHeader(dbc.ModalTitle(id="run-modal-title", className="fs-5"), className="run-modal-header"),
        dbc.ModalBody(id="run-modal-body"),
    ],
    id="run-modal",
    is_open=False,
    size="xl",
    scrollable=True,
)

layout = html.Div(
    [
        _run_modal,
        _runs_grid,
        html.P(
            [
                "Source: one folder per run in ",
                html.Code("docs/evaluations/"),
                " (meta.json, log_check.json, verdict.json, transcript.json). Times are UTC.",
            ],
            className="source-note",
        ),
    ]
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
                        html.P(str(judge.get("evidence", "")) or "none"),
                        wide=True,
                    ),
                    _card(
                        ["Warnings ", _count_badge(len(judge_warn))],
                        html.P(_WARN_NOTE, className="eval-muted"),
                        html.Ul([html.Li(w) for w in judge_warn] or [html.Li("none")]),
                        wide=True,
                    ),
                ],
                className="eval-cards",
            ),
        ]
    )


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


# Modal title and body for each clickable cell.
_VIEWS = {"log": ("Log Check", log_view), "judge": ("Judgement", judge_view), "transcript": ("Transcript", transcript_view)}


# ---------- callbacks ----------


@callback(
    Output("evaluations-grid", "rowData"),
    Input("studies-tabs", "active_tab"),
)
def load_tables(active_tab: str):
    """Re-read docs/evaluations/ whenever the tab is shown (cached on file times, so this is cheap)."""
    if active_tab != "single-paper":
        return no_update
    return table_rows(load_runs(EVALUATIONS_DIR))


@callback(
    Output("run-modal", "is_open"),
    Output("run-modal-title", "children"),
    Output("run-modal-body", "children"),
    Input("evaluations-grid", "cellRendererData"),
    prevent_initial_call=True,
)
def show_run(data: dict | None):
    """Open the clicked Log check verdict, Judge verdict or Transcript icon for that run."""
    data = data or {}
    name, view = data.get("rowId"), data.get("value")
    # Only accept names of real run folders (rowId comes from the browser).
    known = {p.name for p in EVALUATIONS_DIR.iterdir() if p.is_dir()} if EVALUATIONS_DIR.is_dir() else set()
    if name not in known or view not in _VIEWS:
        return no_update, no_update, no_update
    title, render = _VIEWS[view]
    return True, title, render(load_run(EVALUATIONS_DIR / name))
