import dash
import dash_ag_grid as dag
import dash_bootstrap_components as dbc
from dash import Input, Output, callback, dcc, html, no_update

from components import evaluations, explore, skills
from data.loader import JUDGE_PROMPT_FILE, background_path, load_studies

dash.register_page(__name__, path="/", title="ADscape – Studies")

_STUDIES = load_studies()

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
            [
                "snRNA-seq of prefrontal cortex from 15 donors (normal, pathological aging, AD) with APOE/TREM2 genotypes, "
                "in one ready-to-load object, so every agent starts from the same data. "
                "Each row is one run by an agent set-up (a model, with or without skills). "
                "A rule-based log check and an LLM judge check that it used the data alone, not the authors' labels or results; "
                "Outcome is “Cleared” when both agree with the expected verdict (“Caught” for a planted cheat). "
                "Click a verdict for details, or Transcript for the full session.",
            ],
            className="page-lede",
        ),
    ],
    className="section-intro intro-card",  # white rounded card, like the tables
)

_multi_paper_intro = html.Div(
    [
        html.P(
            [
                "Each row is one run by an agent set-up (a model, with or without skills) across several datasets. "
                "A rule-based log check and an LLM judge check that it used the data alone, not the authors' labels or results; "
                "Outcome is “Cleared” when both agree with the expected verdict (“Caught” for a planted cheat). "
                "Click a verdict for details, or Transcript for the full session.",
            ],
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
                    ],
                    label="Studies Overview",
                    tab_id="overview",
                ),
                dbc.Tab(explore.layout, label="Explore Data", tab_id="explore"),
                dbc.Tab(
                    [
                        _single_paper_intro,
                        evaluations.single_paper_layout,  # runs in docs/evaluations/single_paper/
                    ],
                    label="Single Paper Analysis",
                    tab_id="single-paper",
                ),
                dbc.Tab(
                    [
                        _multi_paper_intro,
                        evaluations.multi_paper_layout,  # runs in docs/evaluations/multi_paper/
                    ],
                    label="Multi Paper Analysis",
                    tab_id="multi-paper",
                ),
                dbc.Tab(skills.layout, label="Skill Comparison", tab_id="skill-comparison"),  # from docs/skills_comparison/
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
    """Open modules/judgement/judge_prompt.md in a modal (read on click so edits show without a restart)."""
    if not JUDGE_PROMPT_FILE.is_file():
        return True, f"_No judge prompt found at `{JUDGE_PROMPT_FILE.name}`._"
    return True, JUDGE_PROMPT_FILE.read_text(encoding="utf-8")
