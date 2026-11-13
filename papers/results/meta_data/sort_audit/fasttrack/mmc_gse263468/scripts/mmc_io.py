"""Shared reader for cell_type_mapper CSV output (F2)."""
import json
from pathlib import Path

import pandas as pd

LEVELS = ["class", "subclass", "supertype"]


def read_mapping_csv(path):
    """Return (DataFrame indexed by cell_id, list of '#' header lines)."""
    header = []
    with open(path) as fh:
        for line in fh:
            if not line.startswith("#"):
                break
            header.append(line[1:].strip())
    df = pd.read_csv(path, skiprows=len(header), dtype={"cell_id": str}, keep_default_na=False, na_values=[])
    if df["cell_id"].duplicated().any():
        raise ValueError(f"{path}: duplicated cell_id")
    df = df.set_index("cell_id")
    readable = None
    for h in header:
        if h.startswith("readable taxonomy hierarchy"):
            readable = json.loads(h.split("=", 1)[1].strip())
    if readable is not None and readable != LEVELS:
        raise ValueError(f"{path}: unexpected hierarchy {readable}")
    # with verbose_csv, cell_type_mapper 1.7.5 writes avg_correlation under the name
    # <level>_correlation_coefficient (utils/write_hierarchical_results.py)
    df = df.rename(columns={f"{lv}_correlation_coefficient": f"{lv}_avg_correlation" for lv in LEVELS})
    for lv in LEVELS:
        for suffix in ("label", "name", "bootstrapping_probability", "avg_correlation", "aggregate_probability"):
            if f"{lv}_{suffix}" not in df.columns:
                raise KeyError(f"{path}: column {lv}_{suffix} missing; columns {list(df.columns)}")
        for suffix in ("bootstrapping_probability", "avg_correlation", "aggregate_probability"):
            df[f"{lv}_{suffix}"] = pd.to_numeric(df[f"{lv}_{suffix}"], errors="raise")
    return df, header


def read_cells(path):
    return pd.read_csv(path, header=None, dtype=str, keep_default_na=False)[0].tolist()


def run_csv(run_dir):
    return Path(run_dir) / "mapping.csv"
