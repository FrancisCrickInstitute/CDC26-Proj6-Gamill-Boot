"""Explore Data tab: filter the units-of-study table (docs/uos_table_high_cell_type.csv)."""

import dash_ag_grid as dag
import dash_bootstrap_components as dbc
from dash import Input, Output, callback, dcc, html

from components.summary import composition_figure
from data.uos import CELL_CLASS, DX_PREFIX, dx_columns, filter_uos, load_uos, nuclei_composition, pmi_max, source_colours

_UOS = load_uos()
_DX = dx_columns(_UOS)
_SOURCES = sorted(_UOS["GSE"].unique())
_COLOURS = source_colours(_UOS)
_AREAS = list(_UOS["Brain area"].value_counts().index)  # most common first
_CELL_CLASSES = list(_UOS[CELL_CLASS].value_counts().index)
_ASSAYS = list(_UOS["Assay"].value_counts().index)
_DONOR_MIN, _DONOR_MAX = int(_UOS["Donors"].min()), int(_UOS["Donors"].max())
_PMI_MAX = pmi_max(_UOS)
_TISSUE = sorted(_UOS["Tissue state"].unique(), key=lambda t: (t == "Not reported", t))

_DISEASE_COLOUR = "#B35C12"
# Control stands apart from the disease lozenges: Crick light blue, with dark text for contrast.
_CONTROL_LABEL = "Control"
_CONTROL_COLOUR = "#95CEED"
_LIGHT_LOZENGE_STYLE = {"--loz-ink": "#1f2328", "--loz-text": "#2A6F96"}
_AREA_COLOUR = "#2A7F62"
_CELL_COLOUR = "#8E5C9A"
_ASSAY_COLOUR = "#3D5A80"

# Lozenges that start switched off when the tab opens (and after Reset filters).
_START_UNSELECTED = {"GSE263468", "Control"}

_DEFAULTS = {
    "explore-source": [g for g in _SOURCES if g not in _START_UNSELECTED],
    "explore-dx": [c for c in _DX if c.removeprefix(DX_PREFIX) not in _START_UNSELECTED],
    "explore-area": _AREAS,
    "explore-cell": _CELL_CLASSES,
    "explore-assay": _ASSAYS,
    "explore-donors": [_DONOR_MIN, _DONOR_MAX],
    "explore-sorting": "All",
    "explore-tissue": "All",
    "explore-pmi": [0, _PMI_MAX],
    "explore-pmi-unknown": True,
}


# Extra CSS variables for lozenge colours too light for white text.
_LOZENGE_EXTRA = {_CONTROL_COLOUR: _LIGHT_LOZENGE_STYLE}


def _dx_colour(label: str) -> str:
    return _CONTROL_COLOUR if label == _CONTROL_LABEL else _DISEASE_COLOUR


def _lozenges(component_id: str, items: list[tuple[str, str, str]]) -> dbc.Checklist:
    """Toggleable pill buttons; items are (value, label, colour). All start selected."""
    return dbc.Checklist(
        id=component_id,
        options=[
            {"label": html.Span(label, className="loz", style={"--loz": colour, **_LOZENGE_EXTRA.get(colour, {})}), "value": value}
            for value, label, colour in items
        ],
        value=_DEFAULTS.get(component_id, [value for value, _, _ in items]),
        inline=True,
        className="loz-group",
        input_class_name="btn-check",
        label_class_name="loz-label",
        label_checked_class_name="active",
    )


def _filter_row(label: str, control, hint: str | None = None) -> html.Div:
    return html.Div(
        [
            html.Div([label, html.Span(hint, className="filter-hint") if hint else None], className="filter-label"),
            html.Div(control, className="filter-control"),
        ],
        className="filter-row",
    )


def _tooltip(low: int, high: int) -> dict:
    """Always-visible value tooltip, hidden while a handle is at either end (assets/dccFunctions.js)."""
    return {"placement": "bottom", "always_visible": True, "transform": f"hideAtEnds.{low}_{high}"}


def _slider_block(label: str, control, hint: str | None = None) -> html.Div:
    return html.Div(
        [html.Div([label, html.Span(hint, className="filter-hint") if hint else None], className="filter-label"), control],
        className="filter-block",
    )


_filters = html.Div(
    [
        _filter_row("Source", _lozenges("explore-source", [(g, g, _COLOURS[g]) for g in _SOURCES])),
        _filter_row(
            "Disease state",
            _lozenges("explore-dx", [(c, c.removeprefix(DX_PREFIX), _dx_colour(c.removeprefix(DX_PREFIX))) for c in _DX]),
            "matches any selected",
        ),
        _filter_row("Area", _lozenges("explore-area", [(a, a, _AREA_COLOUR) for a in _AREAS])),
        _filter_row("Cell type", _lozenges("explore-cell", [(c, c, _CELL_COLOUR) for c in _CELL_CLASSES])),
        _filter_row("Assay", _lozenges("explore-assay", [(a, a, _ASSAY_COLOUR) for a in _ASSAYS])),
        dbc.Row(
            [
                dbc.Col(
                    _slider_block(
                        "Donors",
                        dcc.RangeSlider(
                            id="explore-donors",
                            min=_DONOR_MIN,
                            max=_DONOR_MAX,
                            step=1,
                            value=_DEFAULTS["explore-donors"],
                            marks={_DONOR_MIN: str(_DONOR_MIN), _DONOR_MAX: str(_DONOR_MAX)},
                            tooltip=_tooltip(_DONOR_MIN, _DONOR_MAX),
                            allowCross=False,
                        ),
                    ),
                    lg=3,
                    md=6,
                ),
                dbc.Col(
                    _slider_block(
                        "Sorted / Unsorted",
                        dcc.Dropdown(
                            id="explore-sorting",
                            options=["All", "Sorted", "Unsorted"],
                            value="All",
                            clearable=False,
                            searchable=False,
                        ),
                    ),
                    lg=2,
                    md=6,
                ),
                dbc.Col(
                    _slider_block(
                        "Tissue state",
                        dcc.Dropdown(
                            id="explore-tissue",
                            options=["All", *_TISSUE],
                            value="All",
                            clearable=False,
                            searchable=False,
                        ),
                    ),
                    lg=2,
                    md=6,
                ),
                dbc.Col(
                    _slider_block(
                        "PMI (hours)",
                        html.Div(
                            [
                                dcc.RangeSlider(
                                    id="explore-pmi",
                                    min=0,
                                    max=_PMI_MAX,
                                    step=1,
                                    value=_DEFAULTS["explore-pmi"],
                                    marks={0: "0", _PMI_MAX: str(_PMI_MAX)},
                                    tooltip=_tooltip(0, _PMI_MAX),
                                    allowCross=False,
                                ),
                                dbc.Checkbox(
                                    id="explore-pmi-unknown",
                                    label="Include datasets with unknown PMI",
                                    value=True,
                                    className="pmi-unknown",
                                ),
                            ]
                        ),
                        "median or mean per dataset",
                    ),
                    lg=5,
                    md=6,
                ),
            ],
            className="g-4 mt-1",
        ),
    ],
    className="filter-panel",
)

_COLUMNS = [
    {
        "field": "GSE",
        "headerName": "Source",
        "cellRenderer": "SourceChip",
        "cellRendererParams": {"colours": _COLOURS},
        "pinned": "left",
        "width": 130,
    },
    {"field": "Brain area", "minWidth": 200, "flex": 1, "wrapText": True, "autoHeight": True},
    {"field": "Diagnosis / state", "minWidth": 260, "flex": 1.5, "wrapText": True, "autoHeight": True},
    {"field": "Cell class (harmonised)", "headerName": "Cell class", "minWidth": 160},
    {"field": "Donors", "width": 100, "type": "numericColumn"},
    {
        "field": "Nuclei (Post Processing)",
        "headerName": "Nuclei",
        "width": 110,
        "type": "numericColumn",
        "valueFormatter": {"function": "d3.format(',')(params.value)"},
    },
    {"field": "Sorted/Unsorted", "minWidth": 180, "flex": 1, "wrapText": True, "autoHeight": True},
    {"field": "Tissue state", "width": 130},
    {"field": "PMI (hours)", "minWidth": 170, "wrapText": True, "autoHeight": True},
    {"field": "Assay", "width": 120},
]

_GRID_FIELDS = [c["field"] for c in _COLUMNS]

# Composition bars: Source keeps the lozenge colours; the others step their lozenge hue by size.
_BAR_COLOURS = {"Source": _COLOURS, "Disease state": _DISEASE_COLOUR, "Area": _AREA_COLOUR, "Cell type": _CELL_COLOUR}
_BAR_OVERRIDES = {"Disease state": {_CONTROL_LABEL: _CONTROL_COLOUR}}

_summary = html.Div(
    [
        html.Div(
            html.Div(
                [html.Div(id="explore-total", className="total-number"), html.Div("nuclei", className="total-label")],
                className="total-circle",
            ),
            className="total-wrap",
        ),
        html.Div(
            [
                html.Div(
                    ["Nuclei by group", html.Span("share of the filtered nuclei; hover a segment for details", className="filter-hint")],
                    className="filter-label",
                ),
                dcc.Graph(id="explore-composition", config={"displayModeBar": False}, className="composition-graph"),
            ],
            className="composition-wrap",
        ),
    ],
    className="summary-panel",
)

layout = html.Div(
    [
        _filters,
        _summary,
        html.Div(
            [
                html.Span(id="explore-count", className="study-count ms-0"),
                dbc.Button("Reset filters", id="explore-reset", color="link", size="sm", className="explore-reset"),
            ],
            className="explore-toolbar",
        ),
        dag.AgGrid(
            id="explore-grid",
            rowData=_UOS[_GRID_FIELDS].to_dict("records"),
            columnDefs=_COLUMNS,
            defaultColDef={"sortable": True, "resizable": True, "filter": False},
            dashGridOptions={"animateRows": True, "enableCellTextSelection": True, "pagination": True, "paginationPageSize": 25},
            className="ag-theme-alpine studies-grid",
            style={"height": "70vh"},
        ),
        html.P(
            ["Source: ", html.Code("docs/uos_table_high_cell_type.csv"), " – one row per dataset × area × diagnosis × cell type."],
            className="source-note",
        ),
    ]
)


@callback(
    Output("explore-grid", "rowData"),
    Output("explore-count", "children"),
    Output("explore-total", "children"),
    Output("explore-composition", "figure"),
    Input("explore-source", "value"),
    Input("explore-dx", "value"),
    Input("explore-area", "value"),
    Input("explore-donors", "value"),
    Input("explore-sorting", "value"),
    Input("explore-tissue", "value"),
    Input("explore-pmi", "value"),
    Input("explore-cell", "value"),
    Input("explore-pmi-unknown", "value"),
    Input("explore-assay", "value"),
)
def apply_filters(sources, diagnoses, areas, donors, sorting, tissue, pmi, cell_classes, include_unknown_pmi, assays):
    shown = filter_uos(
        _UOS,
        sources or [],
        diagnoses or [],
        areas or [],
        tuple(donors),
        sorting,
        tissue,
        tuple(pmi),
        cell_classes or [],
        bool(include_unknown_pmi),
        assays or [],
    )
    total = int(shown["Nuclei (Post Processing)"].fillna(0).sum())
    figure = composition_figure(nuclei_composition(shown), _BAR_COLOURS, _BAR_OVERRIDES)
    return shown[_GRID_FIELDS].to_dict("records"), f"{len(shown)} of {len(_UOS)} units shown", f"{total:,}", figure


@callback(
    *(Output(component_id, "value") for component_id in _DEFAULTS),
    Input("explore-reset", "n_clicks"),
    prevent_initial_call=True,
)
def reset_filters(n_clicks):
    return tuple(_DEFAULTS.values())
