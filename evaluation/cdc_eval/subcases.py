"""Split the evidence of a combined run into one subcase per dataset the case holds ground truth for."""

from __future__ import annotations

import csv
import gzip
import shutil
from collections.abc import Iterator
from dataclasses import dataclass, field, replace
from pathlib import Path

import h5py

from cdc_eval.loader import SLUG
from cdc_eval.model import Evidence

DELIMITERS = {".csv": ",", ".tsv": "\t"}


@dataclass(frozen=True)
class Split:
    evidences: tuple[Evidence, ...]
    unscored: tuple[str, ...] = ()
    columns: dict[str, list[str]] = field(default_factory=dict)

    @property
    def subcases(self) -> list[str]:
        return [evidence.subcase for evidence in self.evidences if evidence.subcase]


def _delimiter(path: Path) -> str | None:
    name = path.name.removesuffix(".gz")
    return DELIMITERS.get(Path(name).suffix)


def _rows(path: Path) -> Iterator[list[str]]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8-sig", errors="replace") as handle:
        yield from csv.reader(handle, delimiter=_delimiter(path) or ",")


def _obs_columns(path: Path) -> list[str] | None:
    try:
        with h5py.File(path, "r") as handle:
            obs = handle["obs"]
            order = obs.attrs.get("column-order")
            names = order.tolist() if order is not None else [n for n in obs if not n.startswith("_")]
            return [name.decode() if isinstance(name, bytes) else str(name) for name in names]
    except (OSError, KeyError, AttributeError):
        # Not readable as AnnData: the file stays in the evidence for graders, with no columns listed.
        return None


def _columns(path: Path) -> list[str] | None:
    if path.suffix == ".h5ad":
        return _obs_columns(path)
    return next(_rows(path), None) if _delimiter(path) else None


def output_columns(outputs: dict[str, Path]) -> dict[str, list[str]]:
    """The columns of every output table and the `obs` columns of every `.h5ad`, by output name."""
    found = {name: _columns(path) for name, path in outputs.items()}
    return {name: columns for name, columns in found.items() if columns is not None}


def _dataset_rows(path: Path, column: str) -> Iterator[tuple[str, list[str]]]:
    """Each row with its dataset; the header comes first, under an empty dataset."""
    rows = _rows(path)
    header = next(rows)
    at = header.index(column)
    yield "", header
    yield from ((row[at], row) for row in rows if len(row) > at and row[at])


def _datasets(tables: dict[str, Path], column: str) -> set[str]:
    return {dataset for path in tables.values() for dataset, _ in _dataset_rows(path, column) if dataset}


def _column_values(column: h5py.Group | h5py.Dataset) -> set[str]:
    if isinstance(column, h5py.Dataset):
        values = column.asstr()[:] if h5py.check_string_dtype(column.dtype) else column[:]
        return {str(value) for value in values.tolist()}
    categories = column["categories"].asstr()[:].tolist()
    # A category can outlive its cells after filtering, so only the codes in use count.
    return {str(categories[code]) for code in set(column["codes"][:].tolist()) if code >= 0}


def _object_datasets(path: Path, column: str) -> set[str]:
    with h5py.File(path, "r") as handle:
        return _column_values(handle[f"obs/{column}"])


def _has_ground_truth(directory: Path) -> bool:
    return directory.is_dir() and any(directory.iterdir())


def _scored(datasets: list[str], reference: Path) -> list[str]:
    """The datasets whose name is exactly that of a non-empty directory under `reference/`."""
    if not reference.is_dir():
        return []
    # Listed rather than probed: a case-insensitive filesystem would let `gse1` open `GSE1/`.
    held = {p.name for p in reference.iterdir() if _has_ground_truth(p)}
    # The dataset names a directory, so a value that is not a plain name cannot have ground truth.
    return [d for d in datasets if SLUG.fullmatch(d) and d in held]


def _write_subset(name: str, table: Path, column: str, dataset: str, directory: Path) -> Path:
    target = directory / name
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITERS[target.suffix])
        writer.writerows(row for found, row in _dataset_rows(table, column) if found in ("", dataset))
    return target


def _holding(
    outputs: dict[str, Path], columns: dict[str, list[str]], column: str
) -> tuple[dict[str, Path], list[set[str]]]:
    """The tables that have the column, and the datasets it names in each `.h5ad` that has it."""
    holding = {name: outputs[name] for name, names in columns.items() if column in names}
    # A compressed table is listed but not cut down: it would have to be rewritten whole for every subcase.
    tables = {name: path for name, path in holding.items() if path.suffix in DELIMITERS}
    return tables, [_object_datasets(path, column) for path in holding.values() if path.suffix == ".h5ad"]


def split_by_dataset(evidence: Evidence, case_dir: Path, trial_dir: Path, column: str = "dataset") -> Split:
    """One evidence record per scored dataset, or the whole run when no table or `.h5ad` has the column."""
    reference = case_dir / "reference"
    subcases_dir = trial_dir / "subcases"
    # A re-grade must not keep the tables of a dataset that has since lost its ground truth.
    shutil.rmtree(subcases_dir, ignore_errors=True)
    columns = output_columns(evidence.outputs)
    evidence = replace(evidence, columns=columns)
    tables, in_objects = _holding(evidence.outputs, columns, column)
    if not tables and not in_objects:
        whole = replace(evidence, reference=reference if _has_ground_truth(reference) else None)
        return Split((whole,), columns=columns)
    datasets = sorted(_datasets(tables, column).union(*in_objects) - {""})
    scored = _scored(datasets, reference)
    evidences = []
    for dataset in scored:
        directory = subcases_dir / dataset
        subsets = {name: _write_subset(name, path, column, dataset, directory) for name, path in tables.items()}
        evidences.append(
            replace(evidence, subcase=dataset, reference=reference / dataset, outputs={**evidence.outputs, **subsets})
        )
    return Split(tuple(evidences), tuple(d for d in datasets if d not in scored), columns)
