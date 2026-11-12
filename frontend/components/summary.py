"""Nuclei summary for the Explore Data tab: total count + 100% stacked composition bars."""

import plotly.graph_objects as go

_FONT = "Barlow, Helvetica Neue, Arial, sans-serif"
_INK = "#1f2328"
_MUTED = "#707173"
_SURFACE = "#ffffff"


def _tint(hex_colour: str, t: float) -> str:
    """Mix a colour towards white by t (0 = unchanged, 1 = white)."""
    h = hex_colour.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return "#" + "".join(f"{round(c + (255 - c) * t):02x}" for c in (r, g, b))


def _shades(base: str, n: int) -> list[str]:
    """n steps of one hue, darkest first (largest category gets the strongest colour)."""
    if n <= 1:
        return [base]
    return [_tint(base, 0.72 * i / (n - 1)) for i in range(n)]


def composition_figure(
    composition: dict[str, list[tuple[str, int]]],
    colours: dict[str, dict[str, str] | str],
    overrides: dict[str, dict[str, str]] | None = None,
) -> go.Figure:
    """One 100% stacked horizontal bar per stratification.

    colours: per stratification, either a {category: colour} map (Source) or one base hue
    that is stepped light->dark by size.
    overrides: per stratification, fixed colours for named categories (taken out of the stepping).
    """
    overrides = overrides or {}
    fig = go.Figure()
    rows = list(composition)
    total = sum(n for _, n in composition.get(rows[0], [])) if rows else 0

    if total == 0:
        fig.add_annotation(text="No nuclei match the current filters", showarrow=False, font={"color": _MUTED, "size": 14})
        fig.update_xaxes(visible=False)
        fig.update_yaxes(visible=False)
    else:
        for row in rows:
            items = composition[row]
            spec = colours.get(row, _MUTED)
            fixed = overrides.get(row, {})
            if isinstance(spec, dict):
                fills = [spec.get(k, _MUTED) for k, _ in items]
                light_flags = [False] * len(items)
            else:
                stepped = iter(_shades(spec, sum(k not in fixed for k, _ in items)))
                n_stepped = max(sum(k not in fixed for k, _ in items) - 1, 1)
                fills, light_flags, j = [], [], 0
                for k, _ in items:
                    if k in fixed:
                        fills.append(fixed[k])
                        light_flags.append(True)
                    else:
                        fills.append(next(stepped))
                        light_flags.append(j / n_stepped > 0.5)
                        j += 1
            row_total = sum(n for _, n in items) or 1
            for (label, n), fill, light in zip(items, fills, light_flags):
                pct = 100 * n / row_total
                fig.add_trace(
                    go.Bar(
                        y=[row],
                        x=[pct],
                        orientation="h",
                        name=label,
                        text=[label],
                        textposition="inside",
                        insidetextanchor="middle",
                        textfont={"color": _INK if light else "#ffffff", "size": 12},
                        marker={"color": fill, "line": {"color": _SURFACE, "width": 2}},
                        customdata=[[label, n]],
                        hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]:,} nuclei · %{x:.1f}%<extra>" + row + "</extra>",
                        showlegend=False,
                    )
                )
        fig.update_xaxes(range=[0, 100], ticksuffix="%", showgrid=False, zeroline=False, tickfont={"color": _MUTED, "size": 11}, fixedrange=True)
        fig.update_yaxes(autorange="reversed", tickfont={"color": _INK, "size": 13}, fixedrange=True, ticklabelstandoff=8)

    fig.update_layout(
        barmode="stack",
        bargap=0.32,
        height=250,
        margin={"l": 10, "r": 10, "t": 6, "b": 24},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": _FONT, "color": _INK},
        uniformtext={"minsize": 10, "mode": "hide"},
        hoverlabel={"bgcolor": _SURFACE, "bordercolor": "#d9d9d9", "font": {"family": _FONT, "color": _INK, "size": 13}},
    )
    return fig
