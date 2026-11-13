"""A run's UMAP results: cell coordinates and per-cell metadata, as Parquet files in its run folder.

    docs/evaluations/<tab>/<run>/umap_integrated.parquet   cell_id, UMAP_1, UMAP_2
    docs/evaluations/<tab>/<run>/metadata.parquet          cell_id, plus one column per annotation

A run has results when both files are present; its Results button then opens the UMAP.
Files are read once and cached on their modification time.
"""

from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

UMAP_FILE = "umap_integrated.parquet"
META_FILE = "metadata.parquet"
MISSING = "Not recorded"

# Colour-by columns shown first, in this order, when the metadata has them.
PREFERRED = [
    "cell_type",
    "cell_type_coarse",
    "cell_class",
    "leiden_int_r0.5",
    "leiden_int_r1.0",
    "study",
    "diagnosis",
    "ad_pathology_stage",
    "region_group",
    "tissue_region",
    "sex",
    "phase",
    "scDblFinder_class",
    "author_cell_type",
]
MAX_LEVELS = 40  # columns with more distinct values than this are not offered


def _umap_path(run_dir: Path) -> Path | None:
    p = run_dir / UMAP_FILE
    if p.is_file():
        return p
    found = sorted(run_dir.glob("umap*.parquet"))
    return found[0] if found else None


def has_results(run_dir: Path) -> bool:
    return _umap_path(run_dir) is not None and (run_dir / META_FILE).is_file()


def _mtime(p: Path) -> int:
    return p.stat().st_mtime_ns


@lru_cache(maxsize=4)
def _coords(path: str, _mtime: int) -> pd.DataFrame:
    """UMAP coordinates in a fixed random order (seed 0), so taking the first n rows is a random sample."""
    df = pd.read_parquet(path, columns=["cell_id", "UMAP_1", "UMAP_2"])
    order = np.random.default_rng(0).permutation(len(df))
    return df.iloc[order].reset_index(drop=True)


@lru_cache(maxsize=32)
def _column(path: str, _mtime: int, column: str) -> pd.Series:
    """One metadata column as text labels, indexed by cell_id (missing values read "Not recorded")."""
    df = pd.read_parquet(path, columns=["cell_id", column])
    values = df[column].astype("string").fillna(MISSING).replace("", MISSING)
    return pd.Series(values.to_numpy(), index=df["cell_id"].to_numpy(), name=column)


@lru_cache(maxsize=8)
def _options(path: str, _mtime: int) -> tuple[str, ...]:
    """Metadata columns worth colouring by: text, boolean or cluster columns with 2-40 values."""
    names = pq.read_schema(path).names
    df = pd.read_parquet(path, columns=[c for c in names if c != "cell_id"])
    ok = []
    for c in df.columns:
        s = df[c]
        is_cluster = c.startswith("leiden")
        if pd.api.types.is_float_dtype(s) or (pd.api.types.is_integer_dtype(s) and not is_cluster):
            continue
        if s.isna().mean() > 0.9:
            continue
        if 2 <= s.nunique() <= MAX_LEVELS:
            ok.append(c)
    first = [c for c in PREFERRED if c in ok]
    return tuple(first + sorted(c for c in ok if c not in first))


def colour_options(run_dir: Path) -> list[str]:
    meta = run_dir / META_FILE
    return list(_options(str(meta), _mtime(meta)))


def n_cells(run_dir: Path) -> int:
    p = _umap_path(run_dir)
    return len(_coords(str(p), _mtime(p)))


def umap_frame(run_dir: Path, column: str, n: int | None) -> pd.DataFrame:
    """cell_id, UMAP_1, UMAP_2 and the chosen column (as `group`) for a random n cells (all if n is None).

    Hover columns (cell_type, study) are added as `cell_type` / `study` when the metadata has them.
    """
    p, meta = _umap_path(run_dir), run_dir / META_FILE
    coords = _coords(str(p), _mtime(p))
    df = coords if n is None or n >= len(coords) else coords.iloc[:n]
    df = df.copy()
    df["group"] = _column(str(meta), _mtime(meta), column).reindex(df["cell_id"]).fillna(MISSING).to_numpy()
    names = set(pq.read_schema(meta).names)
    for extra in ("cell_type", "study"):
        if extra in names and extra != column:
            df[extra] = _column(str(meta), _mtime(meta), extra).reindex(df["cell_id"]).fillna(MISSING).to_numpy()
    return df


def group_sizes(run_dir: Path, column: str) -> pd.Series:
    """Cells per value of `column` over all cells, largest first."""
    meta = run_dir / META_FILE
    return _column(str(meta), _mtime(meta), column).value_counts()
