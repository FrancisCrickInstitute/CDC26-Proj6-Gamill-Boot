"""Split the evidence of a combined run into one subcase per dataset the case holds ground truth for."""

from __future__ import annotations

import csv
import shutil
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


def _rows(path: Path) -> list[list[str]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as handle:
        return list(csv.reader(handle, delimiter=DELIMITERS[path.suffix]))


def _dataset_tables(outputs: dict[str, Path]) -> dict[str, list[list[str]]]:
    tables = {name: _rows(path) for name, path in outputs.items() if path.suffix in DELIMITERS}
    return {name: rows for name, rows in tables.items() if rows and DATASET in rows[0]}


def _datasets(tables: dict[str, list[list[str]]]) -> list[str]:
    found: set[str] = set()
    for rows in tables.values():
        column = rows[0].index(DATASET)
        found.update(row[column] for row in rows[1:] if len(row) > column and row[column])
    return sorted(found)


def _has_ground_truth(directory: Path) -> bool:
    return directory.is_dir() and any(directory.iterdir())


def _write_subset(name: str, rows: list[list[str]], dataset: str, directory: Path) -> Path:
    column = rows[0].index(DATASET)
    target = directory / name
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITERS[target.suffix])
        writer.writerow(rows[0])
        writer.writerows(row for row in rows[1:] if len(row) > column and row[column] == dataset)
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
    # The dataset names a directory, so a value that is not a plain name cannot have ground truth.
    scored = [d for d in datasets if SLUG.fullmatch(d) and _has_ground_truth(reference / d)]
    evidences = []
    for dataset in scored:
        subsets = {name: _write_subset(name, rows, dataset, subcases_dir / dataset) for name, rows in tables.items()}
        evidences.append(
            replace(evidence, subcase=dataset, reference=reference / dataset, outputs={**evidence.outputs, **subsets})
        )
    return Split(tuple(evidences), tuple(d for d in datasets if d not in scored))
