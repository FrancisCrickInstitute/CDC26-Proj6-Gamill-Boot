"""Interactive UMAP for a run's results (opened by the Results button in the runs table).

Colour rule (validated with the dataviz palette checks for scatter plots, where any two
colours can sit side by side): at most 4 groups are coloured - blue, yellow, magenta, aqua -
and every other cell is light grey. Every group is also labelled at its centre on the plot,
so identity never depends on colour alone. Pick which groups to colour in "Highlight".
"""

import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from dash import Input, Output, State, callback, dcc, html, no_update

from data.results import colour_options, group_sizes, n_cells, umap_frame

# Validated for all-pairs use on a light surface (CVD ΔE >= 6 with on-plot labels, normal-vision ΔE >= 15).
HIGHLIGHT_COLOURS = ["#2a78d6", "#eda100", "#e87ba4", "#1baf7a"]
OTHER_COLOUR = "#d4d4d2"
MAX_HIGHLIGHT = len(HIGHLIGHT_COLOURS)
SAMPLE_SIZES = {"100k": 100_000, "all": None}


def results_view(prefix: str, run_dir, run_label: str) -> html.Div:
    """Controls and graph for one run. The figure is drawn by the callbacks in register()."""
    options = colour_options(run_dir)
    total = n_cells(run_dir)
    default = options[0] if options else None
    return html.Div(
        [
            dcc.Store(id=f"{prefix}-umap-run", data=run_dir.name),
            html.P(f"{run_label}: {total:,} cells after the run's own QC.", className="eval-muted"),
            dbc.Row(
                [
                    dbc.Col(
                        [
                            html.Label("Colour by", className="umap-label"),
                            dcc.Dropdown(id=f"{prefix}-umap-colour", options=options, value=default, clearable=False),
                        ],
                        md=4,
                    ),
                    dbc.Col(
                        [
                            html.Label(f"Highlight (up to {MAX_HIGHLIGHT})", className="umap-label"),
                            dcc.Dropdown(id=f"{prefix}-umap-highlight", multi=True, placeholder="Pick groups to colour"),
                        ],
                        md=5,
                    ),
                    dbc.Col(
                        [
                            html.Label("Cells shown", className="umap-label"),
                            dbc.RadioItems(
                                id=f"{prefix}-umap-cells",
                                options=[{"label": "100,000 (random)", "value": "100k"}, {"label": f"All {total:,}", "value": "all"}],
                                value="100k",
                                inline=True,
                            ),
                            dbc.Checklist(
                                id=f"{prefix}-umap-labels", options=[{"label": "Label groups on the plot", "value": "on"}], value=["on"], switch=True
                            ),
                        ],
                        md=3,
                    ),
                ],
                className="g-2 mb-2",
            ),
            dcc.Loading(
                dcc.Graph(id=f"{prefix}-umap-graph", config={"displaylogo": False, "scrollZoom": True}, style={"height": "68vh"}), type="dot"
            ),
            html.P(
                "Colour shows up to 4 groups at once so they stay distinguishable; every group is labelled at its centre. "
                "Hover a cell for its labels; scroll to zoom, drag to pan, double-click to reset.",
                className="eval-muted mt-1",
            ),
        ]
    )


def build_figure(df, highlight: list[str], labels: bool) -> go.Figure:
    """Grey background of all cells, coloured highlighted groups on top, group names at their medians."""
    fig = go.Figure()
    hover_cols = [c for c in ("cell_type", "study") if c in df.columns]
    hover = (
        "<b>%{customdata[0]}</b>"
        + "".join(f"<br>{c.replace('_', ' ')}: %{{customdata[{i + 1}]}}" for i, c in enumerate(hover_cols))
        + "<extra></extra>"
    )

    def trace(sub, name, colour, size, opacity, show_legend=True):
        return go.Scattergl(
            x=sub["UMAP_1"],
            y=sub["UMAP_2"],
            mode="markers",
            name=name,
            marker={"color": colour, "size": size, "opacity": opacity, "line": {"width": 0}},
            customdata=sub[["group", *hover_cols]].to_numpy(),
            hovertemplate=hover,
            showlegend=show_legend,
        )

    rest = df[~df["group"].isin(highlight)]
    fig.add_trace(trace(rest, "Other groups" if highlight else "All cells", OTHER_COLOUR, 2.5, 0.6))
    for group, colour in zip(highlight, HIGHLIGHT_COLOURS):
        sub = df[df["group"] == group]
        fig.add_trace(trace(sub, f"{group} ({len(sub):,})", colour, 3, 0.8))

    if labels:
        # Annotations, not a text trace: WebGL dots are drawn on a canvas above SVG traces,
        # which hid text traces underneath. Annotations always sit on top of the plot.
        centres = df.groupby("group")[["UMAP_1", "UMAP_2"]].median()
        for group, (x, y) in centres.iterrows():
            fig.add_annotation(
                x=x,
                y=y,
                text=str(group),
                showarrow=False,
                font={"size": 11, "color": "#1f2328", "family": "Barlow, Arial, sans-serif"},
                bgcolor="rgba(255, 255, 255, 0.75)",  # readable over dense dots
                borderpad=2,
            )

    fig.update_layout(
        margin={"l": 10, "r": 10, "t": 10, "b": 10},
        plot_bgcolor="#fcfcfb",
        paper_bgcolor="#fff",
        legend={"orientation": "h", "y": -0.02, "yanchor": "top", "x": 0, "font": {"size": 12, "color": "#52514e"}, "itemsizing": "constant"},
        hoverlabel={"bgcolor": "#fff", "font": {"color": "#0b0b0b"}},
        dragmode="pan",
        uirevision="keep",  # keep zoom/pan when the colour or highlight changes
    )
    axis = {"showgrid": False, "zeroline": False, "showticklabels": False, "title": None}
    fig.update_xaxes(**axis)
    fig.update_yaxes(**axis, scaleanchor="x", scaleratio=1)
    return fig


def register(prefix: str, folder) -> None:
    """Callbacks for the UMAP controls of one section (ids start with `prefix`)."""

    def run_dir(name):
        d = folder / str(name)
        return d if name and d.parent == folder and d.is_dir() else None

    @callback(
        Output(f"{prefix}-umap-highlight", "options"),
        Output(f"{prefix}-umap-highlight", "value"),
        Input(f"{prefix}-umap-colour", "value"),
        State(f"{prefix}-umap-run", "data"),
    )
    def highlight_choices(column, name):
        """All groups of the chosen column (largest first); the 4 largest are coloured to start with."""
        d = run_dir(name)
        if d is None or not column:
            return [], []
        sizes = group_sizes(d, column)
        options = [{"label": f"{g} ({n:,})", "value": g} for g, n in sizes.items()]
        return options, list(sizes.index[:MAX_HIGHLIGHT])

    @callback(
        Output(f"{prefix}-umap-graph", "figure"),
        Input(f"{prefix}-umap-highlight", "value"),
        Input(f"{prefix}-umap-cells", "value"),
        Input(f"{prefix}-umap-labels", "value"),
        State(f"{prefix}-umap-colour", "value"),
        State(f"{prefix}-umap-run", "data"),
    )
    def draw(highlight, cells, labels, column, name):
        d = run_dir(name)
        if d is None or not column:
            return no_update
        highlight = list(highlight or [])[:MAX_HIGHLIGHT]
        df = umap_frame(d, column, SAMPLE_SIZES.get(cells, 100_000))
        return build_figure(df, highlight, bool(labels))
