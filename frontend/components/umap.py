"""Interactive UMAP for a run's results (opened by the Results button in the runs table).

Every group gets its own colour, assigned by group size (largest first), so a group keeps
its colour while you change the highlight. With 20+ groups some colours are close, so every
group is also labelled at its centre on the plot and named on hover. "Highlight" is optional:
pick groups to keep them in colour and grey out the rest.
"""

import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
from dash import Input, Output, State, callback, dcc, html, no_update

from data.evaluations import run_path
from data.results import MISSING, colour_options, group_sizes, n_cells, umap_frame

# The 8 validated categorical slots first, then Plotly's Dark24 and Light24 for more groups.
BASE_COLOURS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
PALETTE = list(dict.fromkeys(c.lower() for c in BASE_COLOURS + px.colors.qualitative.Dark24 + px.colors.qualitative.Light24))
OTHER_COLOUR = "#d4d4d2"  # greyed-out cells, and "Not recorded"


def group_colours(groups: list[str]) -> dict[str, str]:
    """A colour per group in the given order (largest first); "Not recorded" is always grey."""
    named = [g for g in groups if g != MISSING]
    colours = {g: PALETTE[i % len(PALETTE)] for i, g in enumerate(named)}
    colours[MISSING] = OTHER_COLOUR
    return colours


SAMPLE_SIZES = {"100k": 100_000, "all": None}


def results_view(prefix: str, run_dir, run_label: str, run_id: str) -> html.Div:
    """Controls and graph for one run. The figure is drawn by the callbacks in register()."""
    options = colour_options(run_dir)
    total = n_cells(run_dir)
    default = options[0] if options else None
    return html.Div(
        [
            # The run id (skill-set folder name); register() looks the session folder up from it.
            dcc.Store(id=f"{prefix}-umap-run", data=run_id),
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
                            html.Label("Highlight (optional)", className="umap-label"),
                            dcc.Dropdown(
                                id=f"{prefix}-umap-highlight", multi=True, placeholder="All groups coloured; pick some to grey out the rest"
                            ),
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
                "Every group has its own colour and is labelled at its centre. Click a legend entry to hide a group, "
                "double-click it to show only that group. Hover a cell for its labels; scroll to zoom, drag to pan, "
                "double-click the plot to reset.",
                className="eval-muted mt-1",
            ),
        ]
    )


def build_figure(df, highlight: list[str], labels: bool, order: list[str] | None = None) -> go.Figure:
    """One coloured trace per group, largest first (drawn underneath); group names at their medians.

    order: groups largest first over all cells (sets each group's colour); defaults to sizes in df.
    highlight: if given, only these groups are coloured and every other cell is grey.
    """
    fig = go.Figure()
    order = list(order) if order is not None else list(df["group"].value_counts().index)
    order += [g for g in df["group"].unique() if g not in order]
    colours = group_colours(order)
    hover_cols = [c for c in ("cell_type", "study") if c in df.columns]
    hover = (
        "<b>%{customdata[0]}</b>"
        + "".join(f"<br>{c.replace('_', ' ')}: %{{customdata[{i + 1}]}}" for i, c in enumerate(hover_cols))
        + "<extra></extra>"
    )

    def trace(sub, name, colour, size, opacity):
        return go.Scattergl(
            x=sub["UMAP_1"],
            y=sub["UMAP_2"],
            mode="markers",
            name=name,
            marker={"color": colour, "size": size, "opacity": opacity, "line": {"width": 0}},
            customdata=sub[["group", *hover_cols]].to_numpy(),
            hovertemplate=hover,
        )

    known = set(order)
    highlight = [g for g in highlight if g in known]
    if highlight:
        rest = df[~df["group"].isin(highlight)]
        fig.add_trace(trace(rest, "Other groups", OTHER_COLOUR, 2.5, 0.5))
    shown = set(highlight) if highlight else known
    for group in order:
        if group not in shown:
            continue
        sub = df[df["group"] == group]
        if len(sub):
            fig.add_trace(trace(sub, f"{group} ({len(sub):,})", colours[group], 3, 0.8))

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
        # Legend on the right; Plotly scrolls it when there are many groups.
        legend={"orientation": "v", "x": 1.01, "y": 1, "font": {"size": 11, "color": "#52514e"}, "itemsizing": "constant"},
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
        """The run folder for an id sent from the browser (a skill-set folder name), only if it is a real run."""
        return run_path(folder, name) if name else None

    @callback(
        Output(f"{prefix}-umap-highlight", "options"),
        Output(f"{prefix}-umap-highlight", "value"),
        Input(f"{prefix}-umap-colour", "value"),
        State(f"{prefix}-umap-run", "data"),
    )
    def highlight_choices(column, name):
        """All groups of the chosen column (largest first); nothing highlighted, so every group is coloured."""
        d = run_dir(name)
        if d is None or not column:
            return [], []
        sizes = group_sizes(d, column)
        options = [{"label": f"{g} ({n:,})", "value": g} for g, n in sizes.items()]
        return options, []

    @callback(
        Output(f"{prefix}-umap-graph", "figure"),
        Input(f"{prefix}-umap-colour", "value"),
        Input(f"{prefix}-umap-highlight", "value"),
        Input(f"{prefix}-umap-cells", "value"),
        Input(f"{prefix}-umap-labels", "value"),
        State(f"{prefix}-umap-run", "data"),
    )
    def draw(column, highlight, cells, labels, name):
        d = run_dir(name)
        if d is None or not column:
            return no_update
        df = umap_frame(d, column, SAMPLE_SIZES.get(cells, 100_000))
        order = list(group_sizes(d, column).index)  # colours follow size over all cells, not the sample
        return build_figure(df, list(highlight or []), bool(labels), order)
