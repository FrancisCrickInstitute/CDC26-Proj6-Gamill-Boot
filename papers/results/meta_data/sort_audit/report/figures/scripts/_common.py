"""Shared paths, names, colours and the save function for the report's figures.

Every figure script reads only files under report/data/ (filled by 00_collect_data.sh) and writes a
PNG (300 dpi) and an SVG of the same figure to report/figures/.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

REPORT = Path(__file__).resolve().parents[2]
DATA = REPORT / "data"
FIG = REPORT / "figures"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.titlesize": 9,
    "axes.labelsize": 8,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 7,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "svg.fonttype": "none",
})

TIER1 = ["GSE263468", "GSE243292", "GSE303823", "GSE284141"]
STUDIES_WITH_AUTHOR_CLASSES = TIER1 + ["GSE327289", "GSE138852"]

# Labellings, in the order used in every figure: teams first (primary), then ours (no metadata).
LABELLINGS = ["custom_curated", "custom_mmc", "fable", "clawbio", "azimuth", "f2_mmc"]
LABEL_NAME = {
    "authors": "Authors",
    "custom_curated": "Custom team, curated",
    "custom_mmc": "Custom team, MapMyCells (per cell)",
    "fable": "fable5.1, curated",
    "clawbio": "clawbio, curated",
    "azimuth": "Ours: Pan-human Azimuth (per cell)",
    "f2_mmc": "Ours: MapMyCells, F2 (per cell)",
    "mapped": "Best available",
}
SHORT = {
    "authors": "Authors",
    "custom_curated": "Custom\ncurated",
    "custom_mmc": "Custom\nMapMyCells",
    "fable": "fable5.1\ncurated",
    "clawbio": "clawbio\ncurated",
    "azimuth": "Ours:\nAzimuth",
    "f2_mmc": "Ours:\nMapMyCells (F2)",
}
COLOUR = {
    "custom_curated": "#1f77b4",
    "custom_mmc": "#6baed6",
    "fable": "#2ca02c",
    "clawbio": "#9467bd",
    "azimuth": "#d62728",
    "f2_mmc": "#ff7f0e",
    "authors": "#444444",
}

CLASSES = [
    "excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte",
    "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid",
    "endothelial", "mural", "fibroblast", "ependymal",
]
CLASS_NAME = {
    "excitatory_neuron": "Excitatory neuron",
    "inhibitory_neuron": "Inhibitory neuron",
    "astrocyte": "Astrocyte",
    "oligodendrocyte": "Oligodendrocyte",
    "oligodendrocyte_precursor": "Oligodendrocyte precursor",
    "microglia": "Microglia",
    "other_myeloid": "Other myeloid",
    "lymphoid": "Lymphoid",
    "endothelial": "Endothelial",
    "mural": "Mural",
    "fibroblast": "Fibroblast (incl. VLMC)",
    "ependymal": "Ependymal",
}
CLASS_COLOUR = {
    "excitatory_neuron": "#3b6fb6",
    "inhibitory_neuron": "#d1495b",
    "astrocyte": "#66a182",
    "oligodendrocyte": "#edae49",
    "oligodendrocyte_precursor": "#f2d16b",
    "microglia": "#8d6a9f",
    "other_myeloid": "#c3a6d1",
    "lymphoid": "#00798c",
    "endothelial": "#a05a2c",
    "mural": "#d4a373",
    "fibroblast": "#7f5539",
    "ependymal": "#999999",
}


def read_tsv(path: Path) -> pd.DataFrame:
    """Read a result table the way every analysis says to: strings kept, empty means empty."""
    df = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)
    return df


def num(df: pd.DataFrame, cols) -> pd.DataFrame:
    for c in cols:
        df[c] = pd.to_numeric(df[c].replace({"NA": None, "": None, "nan": None}), errors="coerce")
    return df


def save(fig, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.png", dpi=300, bbox_inches="tight")
    fig.savefig(FIG / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", FIG / f"{name}.png", "and .svg")
