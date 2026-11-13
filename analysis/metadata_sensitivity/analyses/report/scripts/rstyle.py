"""Shared figure style for the Track B report.

One colour-blind-safe scheme for the whole report. The same flag, verdict, team, condition or study has the same
colour in every figure. Sources of the palettes: Paul Tol's qualitative schemes (muted, light, high-contrast,
medium-contrast; https://personal.sron.nl/~pault/) and Okabe & Ito (2008). All are designed to stay distinguishable
under the common forms of colour blindness; every categorical colour is also paired with a text label or a marker
shape in the figures, so that no reading rests on colour alone.
"""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

# ------------------------------------------------------------------ page geometry (A4, 2 cm margins)
TEXT_WIDTH_IN = 6.7          # 170 mm
HALF_WIDTH_IN = 3.25
LANDSCAPE_WIDTH_IN = 9.9     # 257 mm

# ------------------------------------------------------------------ the eight metadata flags (Tol muted)
FLAG_ORDER = ["sex", "chemistry", "region", "sort", "apoe4", "age", "pmi", "study"]
FLAG_COLOURS = {
    "sex": "#CC6677",        # rose
    "chemistry": "#332288",  # indigo
    "region": "#DDCC77",     # sand
    "sort": "#117733",       # green
    "apoe4": "#88CCEE",      # cyan
    "age": "#882255",        # wine
    "pmi": "#44AA99",        # teal
    "study": "#999933",      # olive
}
FLAG_LABELS = {
    "sex": "Sex", "chemistry": "Chemistry", "region": "Region", "sort": "Sort",
    "apoe4": "APOE4", "age": "Age", "pmi": "PMI", "study": "Study left out",
}
HALF_LABELS = {
    "female": "female", "male": "male", "10x_v3": "10x v3", "other": "other", "frontal": "frontal",
    "sorted": "sorted", "unsorted": "unsorted", "e4_carrier": "ε4 carrier", "no_e4": "no ε4",
    "ge_median": "≥ median", "lt_median": "< median",
}

# ------------------------------------------------------------------ sensitivity verdicts (B2, B3, B4)
VERDICT_ORDER = ["matters", "candidate", "one criterion only", "no detectable effect", "not separable",
                 "not assessable", "awaiting result"]
VERDICT_COLOURS = {
    "matters": "#EE7733",               # Tol vibrant orange
    "candidate": "#EECC66",             # Tol medium-contrast light yellow: one criterion, or not robust
    "one criterion only": "#EECC66",    # same colour as candidate
    "no detectable effect": "#0077BB",  # Tol vibrant blue
    "not separable": "#888888",         # mid grey, drawn hatched
    "not assessable": "#DDDDDD",        # light grey
    "awaiting result": "#FFFFFF",       # white, dashed outline
}
VERDICT_HATCH = {"not separable": "///", "not assessable": "", "awaiting result": ""}
VERDICT_TEXT_COLOUR = {"matters": "black", "candidate": "black", "one criterion only": "black", "no detectable effect": "white",
                       "not separable": "white", "not assessable": "black", "awaiting result": "black"}
# Words the analyses use for the same verdicts, mapped onto the report's words
VERDICT_SYNONYMS = {
    "matters": "matters", "structure changes": "matters",
    "no detectable effect": "no detectable effect", "does not matter detectably": "no detectable effect",
    "structure holds": "no detectable effect", "no detectable modification": "no detectable effect",
    "candidate": "candidate",
    "not separable": "not separable", "not separable from study": "not separable",
    "not assessable": "not assessable",
}

# ------------------------------------------------------------------ claim verdicts (B5; ad-sc-claim-reproducer)
CLAIM_ORDER = ["reproduced", "direction only", "not reproduced", "contradicted", "untestable", "not assessable"]
CLAIM_COLOURS = {
    "reproduced": "#004488",       # Tol medium-contrast dark blue
    "direction only": "#6699CC",   # light blue
    "not reproduced": "#EECC66",   # light yellow
    "contradicted": "#994455",     # dark red
    "untestable": "#BBBBBB",       # grey
    "not assessable": "#EEEEEE",   # pale grey
}
CLAIM_TEXT_COLOUR = {"reproduced": "white", "direction only": "black", "not reproduced": "black",
                     "contradicted": "white", "untestable": "black", "not assessable": "black"}
CLAIM_SYNONYMS = {"reproduced": "reproduced", "direction_only": "direction only", "direction only": "direction only",
                  "not_reproduced": "not reproduced", "not reproduced": "not reproduced",
                  "contradicted": "contradicted", "untestable": "untestable", "not assessable": "not assessable"}

# ------------------------------------------------------------------ teams (Okabe-Ito)
TEAM_ORDER = ["custom", "fable5.1", "ClawBio"]
TEAM_COLOURS = {"custom": "#0072B2", "fable5.1": "#E69F00", "ClawBio": "#009E73"}
TEAM_MARKERS = {"custom": "o", "fable5.1": "s", "ClawBio": "^"}

# ------------------------------------------------------------------ conditions (Tol high-contrast + grey)
CONDITION_ORDER = ["AD", "Control", "Intermediate", "Non-AD dementia"]
CONDITION_COLOURS = {"AD": "#BB5566", "Control": "#004488", "Intermediate": "#DDAA33", "Non-AD dementia": "#AAAAAA"}

# ------------------------------------------------------------------ studies (Tol light)
STUDY_ORDER = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]
STUDY_COLOURS = dict(zip(STUDY_ORDER, ["#77AADD", "#EE8866", "#EEDD88", "#FFAABB", "#99DDFF", "#44BB99",
                                       "#BBCC33"]))

# ------------------------------------------------------------------ pools
POOL_LABELS = {"ALL": "TIER1+TIER2 ALL (7 studies)", "excGSE263468": "TIER1+TIER2 excGSE263468 (6 studies)",
               "all": "TIER1+TIER2 ALL (7 studies)", "exc": "TIER1+TIER2 excGSE263468 (6 studies)"}
POOL_SHORT = {"ALL": "ALL", "excGSE263468": "excGSE263468", "all": "ALL", "exc": "excGSE263468"}

GREY = "#777777"
LIGHT_GREY = "#DDDDDD"
FULL_DATA_COLOUR = "#000000"
NULL_COLOUR = "#BBBBBB"


def apply_style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 7.5,
        "axes.titlesize": 8,
        "axes.labelsize": 7.5,
        "xtick.labelsize": 7,
        "ytick.labelsize": 7,
        "legend.fontsize": 7,
        "legend.title_fontsize": 7.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.6,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.major.size": 2.5,
        "ytick.major.size": 2.5,
        "lines.linewidth": 0.9,
        "patch.linewidth": 0.5,
        "legend.frameon": False,
        "figure.dpi": 100,
        "savefig.dpi": 220,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03,
        "svg.fonttype": "path",
        "pdf.fonttype": 42,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
    })


apply_style()


def test_mode() -> bool:
    return os.environ.get("REPORT_TEST_MODE", "") == "1"


def panel_label(ax, letter, x=-0.02, y=1.02):
    ax.text(x, y, letter, transform=ax.transAxes, fontsize=9, fontweight="bold", va="bottom", ha="right")


def verdict_patch(v, **kw):
    return Patch(facecolor=VERDICT_COLOURS[v], edgecolor="#444444" if v != "awaiting result" else "#444444",
                 hatch=VERDICT_HATCH.get(v, ""), linestyle="--" if v == "awaiting result" else "-",
                 linewidth=0.5, label=v, **kw)


def claim_patch(v):
    return Patch(facecolor=CLAIM_COLOURS[v], edgecolor="#444444", linewidth=0.5, label=v)


def save(fig, path_stem: Path) -> dict:
    """Save a figure as PNG (embedded in the HTML) and SVG (vector, used in the PDF). Returns the two paths.

    In test mode every figure carries a SYNTHETIC watermark, so that a test figure can never pass for a result.
    """
    path_stem = Path(path_stem)
    path_stem.parent.mkdir(parents=True, exist_ok=True)
    if test_mode():
        fig.text(0.5, 0.5, "SYNTHETIC TEST DATA", fontsize=28, color="red", alpha=0.25, rotation=25,
                 ha="center", va="center", transform=fig.transFigure, zorder=1000)
    png = path_stem.with_suffix(".png")
    svg = path_stem.with_suffix(".svg")
    fig.savefig(png, dpi=160)
    fig.savefig(svg)
    plt.close(fig)
    # palette PNG (256 colours, optimised): charts lose nothing visible and the self-contained HTML stays small
    from PIL import Image
    im = Image.open(png).convert("RGB")
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(png, optimize=True)
    return {"png": png, "svg": svg}
