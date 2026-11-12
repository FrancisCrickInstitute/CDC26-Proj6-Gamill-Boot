"""Units-of-study table (one row per dataset × area × diagnosis × cell type).

Reads docs/uos_table_high_cell_type.csv and adds the parsed columns the Explore Data
filters need (Dx flags, donor count, sort category, PMI as a number).
"""

import math
import re

import pandas as pd

from data.loader import DOCS_DIR

UOS_FILE = DOCS_DIR / "uos_table_high_cell_type.csv"

DX_PREFIX = "Dx: "

# Highest level of cell organisation in the table.
CELL_CLASS = "Cell class (harmonised)"

# One colour per source dataset (Crick palette), assigned in GSE order.
SOURCE_COLOURS = ["#4066AA", "#E3001A", "#7AB51D", "#D57C2C", "#8E5C9A", "#2A9BB8", "#B8A100", "#707173"]

_NUM = r"\d+(?:\.\d+)?"


def pmi_value(text: str) -> float | None:
    """Typical PMI in hours from the free-text column, or None if not reported.

    "1–44 (median 14)" -> 14 (median); "16.8 ± 6.8 (group mean ± s.d.)" -> 16.8 (mean);
    a bare range "4–84" -> its midpoint; a single number -> that number.
    """
    text = str(text)
    median = re.search(rf"median\s+({_NUM})", text)
    if median:
        return float(median.group(1))
    mean = re.match(rf"\s*({_NUM})\s*±", text)
    if mean:
        return float(mean.group(1))
    rng = re.match(rf"\s*({_NUM})\s*[–-]\s*({_NUM})", text)
    if rng:
        return (float(rng.group(1)) + float(rng.group(2))) / 2
    single = re.match(rf"\s*({_NUM})\s*$", text)
    return float(single.group(1)) if single else None


def sort_category(text: str) -> str:
    """ "Sorted (FANS…)" -> Sorted, "Unsorted" -> Unsorted, "Mixed: …" -> Mixed."""
    text = str(text).strip().lower()
    if text.startswith("unsorted"):
        return "Unsorted"
    if text.startswith("sorted"):
        return "Sorted"
    if text.startswith("mixed"):
        return "Mixed"
    return "Not reported"


def load_uos(path=UOS_FILE) -> pd.DataFrame:
    df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    df["Donors"] = pd.to_numeric(df["Donors"], errors="coerce").astype("Int64")
    df["Nuclei (Post Processing)"] = pd.to_numeric(df["Nuclei (Post Processing)"], errors="coerce").astype("Int64")
    df["Sort category"] = df["Sorted/Unsorted"].map(sort_category)
    df["PMI value"] = df["PMI (hours)"].map(pmi_value)
    dx = dx_columns(df)
    shares = dx_shares(df[dx])
    for col in dx:
        df[col] = df[col].str.startswith("Yes")
        df[share_column(col)] = shares[col]
    return df


def dx_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if c.startswith(DX_PREFIX) and not c.endswith(_SHARE_SUFFIX)]


# Broad Dx flags that are also set alongside a more specific one (e.g. Pick's disease rows are
# also "Primary tauopathy"). For nuclei composition, the broad flag gives way to the specific one.
_UMBRELLA_DX = {
    "Dx: Alzheimer's disease": ["Dx: Early-onset AD", "Dx: Down syndrome"],
    "Dx: Primary tauopathy": ["Dx: PART", "Dx: Corticobasal degeneration", "Dx: Pick's disease", "Dx: Progressive supranuclear palsy"],
}
_SHARE_SUFFIX = " share"


def share_column(dx_col: str) -> str:
    return dx_col + _SHARE_SUFFIX


def _dx_weight(value: str) -> float:
    """ "Yes" -> 1, "Yes (2 of 7 donors)" -> 2/7, "No" -> 0."""
    if not str(value).startswith("Yes"):
        return 0.0
    m = re.search(r"(\d+) of (\d+)", value)
    return int(m.group(1)) / int(m.group(2)) if m else 1.0


def dx_shares(raw: pd.DataFrame) -> pd.DataFrame:
    """Fraction of each row's nuclei attributed to each diagnosis (rows sum to 1).

    Uses the donor fractions in "Yes (k of n donors)", gives each row to its most specific
    diagnosis (see _UMBRELLA_DX), then normalises.
    """
    w = raw.map(_dx_weight)
    for umbrella, specific in _UMBRELLA_DX.items():
        present = [c for c in specific if c in w.columns]
        if umbrella in w.columns and present:
            w.loc[(w[present] > 0).any(axis=1), umbrella] = 0.0
    total = w.sum(axis=1).replace(0, 1)
    return w.div(total, axis=0)


def nuclei_composition(df: pd.DataFrame) -> dict[str, list[tuple[str, int]]]:
    """Nuclei per category for Source, Disease state, Area and Cell type, largest first."""
    nuclei = df["Nuclei (Post Processing)"].fillna(0).astype(float)

    def by(col: str) -> list[tuple[str, int]]:
        s = nuclei.groupby(df[col]).sum()
        return [(k, int(round(v))) for k, v in s.sort_values(ascending=False).items() if v > 0]

    dx = {c.removeprefix(DX_PREFIX): float((df[share_column(c)] * nuclei).sum()) for c in dx_columns(df)}
    return {
        "Source": by("GSE"),
        "Disease state": [(k, int(round(v))) for k, v in sorted(dx.items(), key=lambda kv: -kv[1]) if v > 0],
        "Area": by("Brain area"),
        "Cell type": by(CELL_CLASS),
    }


def source_colours(df: pd.DataFrame) -> dict[str, str]:
    return {gse: SOURCE_COLOURS[i % len(SOURCE_COLOURS)] for i, gse in enumerate(sorted(df["GSE"].unique()))}


def pmi_max(df: pd.DataFrame) -> int:
    """Top of the PMI slider (the largest reported value, rounded up)."""
    values = df["PMI value"].dropna()
    return math.ceil(values.max()) if len(values) else 0


def filter_uos(
    df: pd.DataFrame,
    sources: list[str],
    diagnoses: list[str],
    areas: list[str],
    donors: tuple[int, int],
    sorting: str = "All",
    tissue: str = "All",
    pmi: tuple[float, float] | None = None,
    cell_classes: list[str] | None = None,
    include_unknown_pmi: bool = True,
    assays: list[str] | None = None,
) -> pd.DataFrame:
    """Apply the Explore Data filters.

    diagnoses: Dx column names; a row passes if it is "Yes" for any of them.
    sorting: "All", "Sorted" or "Unsorted" ("Mixed" rows count as both).
    pmi: (low, high) range in hours for rows with a reported PMI.
    include_unknown_pmi: keep rows whose PMI is not reported.
    """
    mask = df["GSE"].isin(sources) & df["Brain area"].isin(areas)
    if cell_classes is not None:
        mask &= df[CELL_CLASS].isin(cell_classes)
    if assays is not None:
        mask &= df["Assay"].isin(assays)
    mask &= df[diagnoses].any(axis=1) if diagnoses else False
    mask &= df["Donors"].between(donors[0], donors[1]).fillna(False)
    if sorting != "All":
        mask &= df["Sort category"].isin([sorting, "Mixed"])
    if tissue != "All":
        mask &= df["Tissue state"] == tissue
    value = df["PMI value"]
    known = value.between(*pmi) if pmi is not None else value.notna()
    mask &= known.fillna(False) | (value.isna() & include_unknown_pmi)
    return df[mask]
