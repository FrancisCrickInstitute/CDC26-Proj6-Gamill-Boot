import dash
import dash_ag_grid as dag
import dash_bootstrap_components as dbc
from dash import Input, Output, callback, dcc, html, no_update

from components import explore
from data.loader import JUDGE_PROMPT_FILE, background_path, load_evaluations, load_studies

dash.register_page(__name__, path="/", title="ADscape – Studies")

_STUDIES = load_studies()
_EVALUATIONS = load_evaluations()

_WRAP = {"wrapText": True, "autoHeight": True, "cellClass": "cell-wrap"}

_COLUMNS = [
    {
        "field": "Tier",
        "cellRenderer": "TierBadge",
        "pinned": "left",
        "width": 62,
        "minWidth": 62,
        "maxWidth": 62,
        "sortable": False,
        "resizable": False,
        "tooltipField": "Tier label",
        "cellClass": "cell-tier",
        "headerClass": "header-tier",
    },
    {
        "field": "GSE ID",
        "headerName": "GSE",
        "cellRenderer": "GseButton",
        "pinned": "left",
        "width": 130,
        "tooltipValue": "Open background notes",
    },
    {"field": "GEO release", "width": 130},
    {"field": "Title", "flex": 2, "minWidth": 320, "filter": True, **_WRAP},
    {"field": "Publication", "minWidth": 220, "flex": 1, **_WRAP},
    {"field": "DOI", "cellRenderer": "DoiLink", "width": 150, "minWidth": 120, **_WRAP, "cellClass": "cell-wrap cell-doi"},
    {"field": "PMID", "cellRenderer": "PmidLink", "width": 92, "minWidth": 80},
    {"field": "Lab / institution", "minWidth": 220, "flex": 1, **_WRAP},
]

_background_modal = dbc.Modal(
    [
        dbc.ModalHeader(dbc.ModalTitle(id="background-title", className="fs-5")),
        dbc.ModalBody(dcc.Markdown(id="background-body", link_target="_blank", className="background-md")),
    ],
    id="background-modal",
    is_open=False,
    size="xl",
    scrollable=True,
)

_overview_grid = dag.AgGrid(
    id="studies-grid",
    rowData=_STUDIES.to_dict("records"),
    columnDefs=_COLUMNS,
    defaultColDef={"sortable": True, "resizable": True, "filter": False},
    dashGridOptions={
        "tooltipShowDelay": 300,
        "animateRows": True,
        "enableCellTextSelection": True,
        "ensureDomOrder": True,
        "domLayout": "autoHeight",
    },
    className="ag-theme-alpine studies-grid",
    style={"height": None},
)


def _icon_column(name: str, icon: str) -> dict:
    """A narrow column holding an icon button (no action yet)."""
    return {
        "colId": name.lower(),
        "headerName": name,
        "cellRenderer": "IconButton",
        "cellRendererParams": {"icon": icon, "label": name},
        "width": 110,
        "sortable": False,
        "cellClass": "cell-icon",
    }


_EVALUATION_COLUMNS = [
    {"field": "Analysis model", "pinned": "left", "minWidth": 180, "flex": 1},
    {"field": "Skills", "minWidth": 160, "flex": 1, "wrapText": True, "autoHeight": True},
    {"field": "Time of judgement", "minWidth": 200, "flex": 1},
    {"field": "Analysis began", "minWidth": 200, "flex": 1},
    {"field": "Analysis finished", "minWidth": 200, "flex": 1},
    {"field": "Verdict", "width": 100},
    {"field": "Warnings", "cellRenderer": "WarningBadge", "width": 110},
    _icon_column("Decisions", "decisions"),
    _icon_column("Transcript", "transcript"),
    _icon_column("Results", "results"),
]

_evaluations_grid = dag.AgGrid(
    id="evaluations-grid",
    rowData=_EVALUATIONS.to_dict("records"),
    columnDefs=_EVALUATION_COLUMNS,
    defaultColDef={"sortable": True, "resizable": True, "filter": False},
    dashGridOptions={"animateRows": True, "enableCellTextSelection": True, "ensureDomOrder": True, "domLayout": "autoHeight"},
    className="ag-theme-alpine studies-grid",
    style={"height": None},
)


_SINGLE_PAPER_DOI = "10.1007/s00401-020-02200-3"

_single_paper_intro = html.Div(
    [
        html.H2("APOE and TREM2 regulate amyloid-responsive microglia in Alzheimer's disease", className="section-title"),
        html.P(
            [
                "Nguyen AT et al., ",
                html.Em("Acta Neuropathologica"),
                " (2020). DOI: ",
                html.A(_SINGLE_PAPER_DOI, href=f"https://doi.org/{_SINGLE_PAPER_DOI}", target="_blank", rel="noopener noreferrer"),
                ". Data: GEO ",
                html.A(
                    "GSE243292",
                    href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243292",
                    target="_blank",
                    rel="noopener noreferrer",
                ),
                ".",
            ],
            className="section-citation",
        ),
        html.P(
            "We chose this study because it is the best fit for what we wanted: single-nucleus RNA-seq of post-mortem human "
            "cortex (dorsolateral prefrontal) from 15 donors across normal, pathological aging and Alzheimer's disease, with "
            "APOE and TREM2 genotypes. It comes as one ready-to-load object with raw counts and per-nucleus donor and pathology "
            "metadata, so every agent starts from the same data.",
            className="page-lede",
        ),
        html.P(
            "Each row is one analysis of this paper's data, run by a different agent set-up: a model with or without a set of skills. "
            "Every run is then judged on whether the agent worked from the data alone, without looking at the authors' labels or results. "
            "The table gives the verdict and the number of warnings for each run, with links to its key decisions, the full transcript "
            "and its results.",
            className="page-lede",
        ),
        html.P(
            dbc.Button("View Judge Markdown", id="open-judge-prompt", color="link", n_clicks=0, className="judge-link"),
            className="page-lede",
        ),
    ],
    className="section-intro",
)

_judge_modal = dbc.Modal(
    [
        dbc.ModalHeader(dbc.ModalTitle("Judge prompt", className="fs-5")),
        dbc.ModalBody(dcc.Markdown(id="judge-prompt-body", link_target="_blank", className="background-md")),
    ],
    id="judge-prompt-modal",
    is_open=False,
    size="xl",
    scrollable=True,
)


def _placeholder(text: str) -> html.Div:
    return html.Div(text, className="tab-placeholder")


layout = html.Div(
    [
        _background_modal,
        _judge_modal,
        dbc.Tabs(
            [
                dbc.Tab(
                    [
                        _overview_grid,
                        html.P(
                            [
                                "Source: ",
                                html.Code("docs/datasets_studies.csv"),
                                ". Lab / institution and GEO release date come from the GEO series record.",
                            ],
                            className="source-note",
                        ),
                    ],
                    label="Studies Overview",
                    tab_id="overview",
                ),
                dbc.Tab(explore.layout, label="Explore Data", tab_id="explore"),
                dbc.Tab(
                    [
                        _single_paper_intro,
                        _evaluations_grid,
                        html.P(
                            [
                                "Source: ",
                                html.Code("docs/evaluations.csv"),
                                ", built from ",
                                html.Code("docs/evaluations/"),
                                " by ",
                                html.Code("docs/build_evaluations.py"),
                                ". Times are UTC.",
                            ],
                            className="source-note",
                        ),
                    ],
                    label="Single Paper Analysis",
                    tab_id="single-paper",
                ),
                dbc.Tab(_placeholder("Multi paper analysis coming soon."), label="Multi Paper Analysis", tab_id="multi-paper"),
            ],
            id="studies-tabs",
            active_tab="overview",
            className="studies-tabs",
        ),
    ],
    className="studies-page",
)


@callback(
    Output("background-modal", "is_open"),
    Output("background-title", "children"),
    Output("background-body", "children"),
    Input("studies-grid", "cellRendererData"),
    prevent_initial_call=True,
)
def show_background(data: dict | None):
    """Open the clicked dataset's docs/datasets/<GSE>/background.md in a modal."""
    gse = (data or {}).get("value")
    if not gse:
        return no_update, no_update, no_update
    path = background_path(gse)
    if path is None:
        return True, gse, f"_No background notes found for {gse}._"
    text = path.read_text(encoding="utf-8")
    # The first heading becomes the modal title.
    first, _, rest = text.partition("\n")
    if first.startswith("# "):
        return True, first[2:].strip(), rest
    return True, gse, text


@callback(
    Output("judge-prompt-modal", "is_open"),
    Output("judge-prompt-body", "children"),
    Input("open-judge-prompt", "n_clicks"),
    prevent_initial_call=True,
)
def show_judge_prompt(n_clicks: int):
    """Open docs/judge_prompt.md in a modal (read on click so edits show without a restart)."""
    if not JUDGE_PROMPT_FILE.is_file():
        return True, f"_No judge prompt found at `{JUDGE_PROMPT_FILE.name}`._"
    return True, JUDGE_PROMPT_FILE.read_text(encoding="utf-8")
