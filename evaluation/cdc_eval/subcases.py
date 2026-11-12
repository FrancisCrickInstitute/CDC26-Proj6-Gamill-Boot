"""Split the evidence of a combined run into one subcase per dataset the case holds ground truth for."""

from __future__ import annotations

import csv
import shutil
from collections.abc import Iterator
from dataclasses import dataclass, replace
from pathlib import Path

from cdc_eval.loader import SLUG
from cdc_eval.model import Evidence

DATASET = "dataset"
DELIMITERS = {".csv": ",", ".tsv": "\t"}


@dataclass(frozen=True)
class Split:
    evidences: tuple[Evidence, ...]
    unscored: tuple[str, ...] = ()

    @property
    def subcases(self) -> list[str]:
        return [evidence.subcase for evidence in self.evidences if evidence.subcase]


def _rows(path: Path) -> Iterator[list[str]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as handle:
        yield from csv.reader(handle, delimiter=DELIMITERS[path.suffix])


def _dataset_tables(outputs: dict[str, Path]) -> dict[str, Path]:
    tables = {name: path for name, path in outputs.items() if path.suffix in DELIMITERS}
    return {name: path for name, path in tables.items() if DATASET in next(_rows(path), [])}


def _dataset_rows(path: Path) -> Iterator[tuple[str, list[str]]]:
    """Each row with its dataset; the header comes first, under an empty dataset."""
    rows = _rows(path)
    header = next(rows)
    column = header.index(DATASET)
    yield "", header
    yield from ((row[column], row) for row in rows if len(row) > column and row[column])


def _datasets(tables: dict[str, Path]) -> list[str]:
    return sorted({dataset for path in tables.values() for dataset, _ in _dataset_rows(path) if dataset})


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


def _write_subset(name: str, table: Path, dataset: str, directory: Path) -> Path:
    target = directory / name
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITERS[target.suffix])
        writer.writerows(row for found, row in _dataset_rows(table) if found in ("", dataset))
    return target


def split_by_dataset(evidence: Evidence, case_dir: Path, trial_dir: Path) -> Split:
    """One evidence record per scored dataset, or the whole run when no output table has a `dataset` column."""
    reference = case_dir / "reference"
    subcases_dir = trial_dir / "subcases"
    # A re-grade must not keep the tables of a dataset that has since lost its ground truth.
    shutil.rmtree(subcases_dir, ignore_errors=True)
    tables = _dataset_tables(evidence.outputs)
    if not tables:
        whole = replace(evidence, reference=reference if _has_ground_truth(reference) else None)
        return Split((whole,))
    datasets = _datasets(tables)
    scored = _scored(datasets, reference)
    evidences = []
    for dataset in scored:
        subsets = {name: _write_subset(name, path, dataset, subcases_dir / dataset) for name, path in tables.items()}
        evidences.append(
            replace(evidence, subcase=dataset, reference=reference / dataset, outputs={**evidence.outputs, **subsets})
        )
    return Split(tuple(evidences), tuple(d for d in datasets if d not in scored))
