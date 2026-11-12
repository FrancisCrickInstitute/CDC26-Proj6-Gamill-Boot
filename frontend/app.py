from datetime import datetime

import dash
import dash_bootstrap_components as dbc
from dash import Dash, Input, Output, callback, dcc, html

from data.loader import load_studies

app = Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
    title="ADscape",
)
server = app.server  # Flask app for gunicorn (app:server)

app.index_string = """<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>"""

REPO_URL = "https://github.com/FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot"

navbar = dbc.Navbar(
    [
        html.Img(src="/assets/banner.png", className="navbar-logo navbar-logo-link"),
        html.A(
            html.Img(src="/assets/logo.png", className="navbar-logo-overlay"),
            href="https://www.crick.ac.uk/",
            target="_blank",
            rel="noopener noreferrer",
            className="navbar-logo-link navbar-logo-overlay-link",
        ),
        dbc.Container(
            [
                dbc.NavbarBrand(
                    ["AD", html.Span("scape", className="brand-accent")],
                    href="/",
                    className="fw-bold fs-4 text-white navbar-brand-text",
                ),
                dbc.Nav(
                    [
                        dbc.NavItem(dbc.NavLink("Studies", href="/")),
                        dbc.NavItem(dbc.NavLink("Download", id="nav-download", n_clicks=0, style={"cursor": "pointer"})),
                        dbc.NavItem(dbc.NavLink("GitHub", href=REPO_URL, target="_blank")),
                    ],
                    navbar=True,
                    className="ms-auto",
                ),
            ],
            fluid=True,
        ),
    ],
    color="dark",
    dark=True,
    sticky="top",
    className="mb-4 overflow-visible position-relative p-0",
)

footer = html.Footer(
    dbc.Container(
        [
            html.Span("The Francis Crick Institute, 1 Midland Road, London NW1 1AT"),
            html.A(
                f"© Francis Crick Institute {datetime.now().year}",
                href="https://www.crick.ac.uk/",
                target="_blank",
                rel="noopener noreferrer",
                className="footer-copyright",
            ),
            html.Span("Crick Data Challenge 2026 – Project 6"),
        ],
        fluid=True,
        className="d-flex flex-wrap justify-content-between align-items-center gap-3 py-3",
    ),
    className="crick-footer mt-auto",
)

app.layout = html.Div(
    [
        dcc.Location(id="url"),
        navbar,
        dcc.Download(id="download-file"),
        dbc.Container(dash.page_container, id="page-content", fluid=True, className="flex-grow-1"),
        footer,
    ],
    className="d-flex flex-column min-vh-100",
)


@callback(
    Output("download-file", "data"),
    Input("nav-download", "n_clicks"),
    prevent_initial_call=True,
)
def download_studies(n_clicks: int):
    """Download the tier 1–2 study table shown in the app as CSV."""
    return dcc.send_data_frame(load_studies().to_csv, "adscape_studies_tier1-2.csv", index=False)


if __name__ == "__main__":
    app.run(debug=True, use_reloader=True, port=8060)
