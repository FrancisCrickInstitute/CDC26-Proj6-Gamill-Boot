"""Read `.h5ad` `obs` columns and ground-truth tables as pandas data frames, for the `numeric_output` grader type.

pandas (and openpyxl, for `.xlsx`) come from the `evals` dependency group, so they are imported only when a
`numeric_output` grader runs.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Any

import h5py
import numpy as np

if TYPE_CHECKING:
    import pandas as pd

TABLES = {".csv": ",", ".tsv": "\t"}
SHEETS = {".xlsx", ".xls"}


def _pandas() -> Any:
    try:
        import pandas
    except ImportError as error:  # pragma: no cover - depends on the environment
        raise ImportError("numeric_output graders need pandas: run `uv sync --group evals`") from error
    return pandas


def obs_values(column: h5py.Group | h5py.Dataset) -> np.ndarray:
    """One `obs` column as an array: strings decoded, categoricals expanded, nullable values masked to None."""
    if isinstance(column, h5py.Dataset):
        return column.asstr()[:] if h5py.check_string_dtype(column.dtype) else column[:]
    if "categories" in column:
        categories = column["categories"]
        labels = categories.asstr()[:] if h5py.check_string_dtype(categories.dtype) else categories[:]
        codes = column["codes"][:]
        values = np.empty(len(codes), dtype=object)
        values[codes >= 0] = labels[codes[codes >= 0]]
        values[codes < 0] = None
        return values
    if "values" in column and "mask" in column:
        values = column["values"][:].astype(object)
        values[column["mask"][:]] = None
        return values
    raise ValueError(f"obs column {column.name} has an encoding this reader does not know")


def obs_columns(path: Path) -> list[str]:
    with h5py.File(path, "r") as handle:
        obs = handle["obs"]
        order = obs.attrs.get("column-order")
        names = order.tolist() if order is not None else [n for n in obs if not n.startswith("_")]
        return [name.decode() if isinstance(name, bytes) else str(name) for name in names]


def read_obs(path: Path, columns: list[str], where: tuple[str, str] | None = None) -> pd.DataFrame:
    """The named `obs` columns of an `.h5ad`, without reading X; with `where=(column, value)` only those rows."""
    pd = _pandas()
    with h5py.File(path, "r") as handle:
        obs = handle["obs"]
        wanted = list(dict.fromkeys(columns + ([where[0]] if where else [])))
        missing = [name for name in wanted if name not in obs]
        if missing:
            raise ValueError(f"{path.name} obs has no column {', '.join(map(repr, missing))}")
        frame = pd.DataFrame({name: obs_values(obs[name]) for name in wanted})
    if where:
        frame = frame[frame[where[0]].astype(str) == where[1]].reset_index(drop=True)
    return frame[columns]


def read_table(
    path: Path, columns: list[str] | None = None, sheet: str | int | None = None, skiprows: int = 0
) -> pd.DataFrame:
    """A CSV, TSV (optionally gzipped) or spreadsheet sheet as a data frame, optionally keeping some columns."""
    pd = _pandas()
    suffix = Path(path.name.removesuffix(".gz")).suffix
    if suffix in TABLES:
        frame = pd.read_csv(path, sep=TABLES[suffix], skiprows=skiprows)
    elif suffix in SHEETS:
        frame = pd.read_excel(path, sheet_name=0 if sheet is None else sheet, skiprows=skiprows)
    else:
        raise ValueError(f"{path.name}: a table must be .csv, .tsv (optionally .gz), .xlsx or .xls")
    if columns:
        missing = [name for name in columns if name not in frame.columns]
        if missing:
            raise ValueError(f"{path.name} has no column {', '.join(map(repr, missing))}")
        frame = frame[columns]
    return frame
