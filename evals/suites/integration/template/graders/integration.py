"""Integration-quality grader types: `scib`, `scib_gates` and `cluster_agreement`.

The metrics and their aggregation follow Luecken et al. 2022 (scIB); batch mixing is scored with sBEE,
iLISI and PCR comparison, after Myradov et al. 2026. README.md beside this directory gives the definitions.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import anndata as ad
import h5py
import numpy as np
import pandas as pd
import scib_metrics
from scib_metrics.nearest_neighbors import NeighborsResults
from scipy.spatial.distance import cdist, jensenshannon
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score
from sklearn.neighbors import NearestNeighbors

from cdc_eval.graders import Grader, GraderSpec, grader_type
from cdc_eval.model import Evidence, HarnessError, ScoreItem, Trial

BIO = ("nmi_leiden", "ari_leiden", "silhouette_label", "isolated_labels", "clisi")
BATCH = ("sbee", "ilisi", "pcr_comparison")
# Myradov et al. 2026 show both saturate or rate visibly unmixed data highly, so they are reported, not scored.
REPORTED = ("bras", "graph_connectivity")
BIO_WEIGHT = 0.6
# ARI lies in [-1, 1]; a value at or below 0 is chance agreement, and scores must lie in [0, 1].
# Luecken et al. 2022 cluster and score graph connectivity on a 15-neighbour graph, and LISI on 90 neighbours.
# Leiden at the resolution that best matches the labels replaces scib-metrics' k-means, whose single start
# gave ARI 0.50 to 0.84 for one embedding over four 50,000-cell subsamples; Leiden varied by 0.01.
CONNECTIVITY_K = 15
SBEE_SENSITIVITY = 0.15
# Rows of one cell group at a time in sBEE's distance medians, which bounds memory to rows x type size.
DISTANCE_CHUNK = 1024
DATA_FIELDS = {"data", "batch", "labels", "unintegrated", "unintegrated_dims", "n_cells", "seed", "k"}


@dataclass(frozen=True)
class Labels:
    """A label column, optionally mapped to a shared vocabulary by `map` (a CSV under `reference/`)."""

    column: str
    map: Path | None = None
    by: str | None = None

    def columns(self) -> list[str]:
        return [self.column] + ([self.by] if self.by else [])


@dataclass(frozen=True)
class Data:
    """Where one run keeps its embeddings and cell table, and how to subsample them."""

    embedding_file: Path
    obs_file: Path | None
    cell_id: str | None
    batch: str
    labels: Labels
    unintegrated: str
    unintegrated_dims: int | None
    n_cells: int
    seed: int
    k: int


@dataclass(frozen=True)
class Cells:
    """The scored cells: their rows in the embedding file, labels and batches."""

    rows: np.ndarray
    labels: np.ndarray
    batches: np.ndarray


def _field(spec: GraderSpec, fields: dict, key: str, kind: type | tuple[type, ...], default: Any = None) -> Any:
    value = fields.get(key, default)
    if value is None or not isinstance(value, kind) or isinstance(value, bool):
        names = " or ".join(k.__name__ for k in (kind if isinstance(kind, tuple) else (kind,)))
        raise HarnessError(f"{spec.where}: {key} must be a {names}")
    return value


def _relative(spec: GraderSpec, key: str, raw: Any) -> str:
    """A path below the run directory or `reference/`: relative, without `..`."""
    if not isinstance(raw, str) or not raw or Path(raw).is_absolute() or ".." in Path(raw).parts:
        raise HarnessError(f"{spec.where}: {key} must be a relative path without '..'")
    return raw


def _labels_spec(spec: GraderSpec, raw: Any) -> dict:
    if not isinstance(raw, dict) or not isinstance(raw.get("column"), str):
        raise HarnessError(f"{spec.where}: labels must be a mapping with a column")
    unknown = set(raw) - {"column", "map", "by"}
    if unknown:
        raise HarnessError(f"{spec.where}: unknown labels fields {', '.join(sorted(unknown))}")
    if raw.get("map") is not None:
        _relative(spec, "labels.map", raw["map"])
    if raw.get("by") is not None and not isinstance(raw["by"], str):
        raise HarnessError(f"{spec.where}: labels.by must be a column name")
    return raw


def _bind_labels(raw: dict, evidence: Evidence) -> Labels:
    if not raw.get("map"):
        return Labels(raw["column"], by=raw.get("by"))
    if evidence.reference is None:
        raise HarnessError("labels map needs ground truth under reference/")
    return Labels(raw["column"], evidence.reference / raw["map"], raw.get("by"))


def _missing_map(raw: dict, evidence: Evidence) -> list[ScoreItem] | None:
    # Ground truth is optional: a grader whose label map the case lacks is recorded as missing, not an error.
    if raw.get("map") and (evidence.reference is None or not (evidence.reference / raw["map"]).is_file()):
        why = f"no {raw['map']} under reference/"
        return [ScoreItem(item="reference", value=None, verdict="missing", rationale=why, scorable=False)]
    return None


def _data_fields(spec: GraderSpec) -> dict:
    """Check the fields every embedding grader shares; returns them for `_bind_data`."""
    data = _field(spec, spec.fields, "data", dict)
    if set(data) - {"embedding_file", "obs_file", "cell_id"}:
        raise HarnessError(f"{spec.where}: data needs embedding_file and may set obs_file and cell_id")
    _relative(spec, "data.embedding_file", data.get("embedding_file"))
    if data.get("obs_file") is not None:
        _relative(spec, "data.obs_file", data["obs_file"])
    if data.get("obs_file") and not isinstance(data.get("cell_id"), str):
        raise HarnessError(f"{spec.where}: data.obs_file needs data.cell_id, the column joined to the embedding")
    fields = {
        "data": data,
        "batch": _field(spec, spec.fields, "batch", str),
        "labels": _labels_spec(spec, spec.fields.get("labels")),
        "unintegrated": _field(spec, spec.fields, "unintegrated", str),
        "unintegrated_dims": spec.fields.get("unintegrated_dims"),
        "n_cells": _field(spec, spec.fields, "n_cells", int, 50_000),
        "seed": _field(spec, spec.fields, "seed", int, 0),
        "k": _field(spec, spec.fields, "k", int, 90),
    }
    if fields["unintegrated_dims"] is not None:
        _field(spec, spec.fields, "unintegrated_dims", int)
    for key in ("unintegrated_dims", "n_cells", "k"):
        if fields[key] is not None and fields[key] < 1:
            raise HarnessError(f"{spec.where}: {key} must be at least 1")
    return fields


def _bind_data(fields: dict, evidence: Evidence) -> Data:
    if evidence.path is None:
        raise HarnessError("the run has no directory to read embeddings from")
    data = fields["data"]
    obs_file = data.get("obs_file")
    return Data(
        embedding_file=evidence.path / data["embedding_file"],
        obs_file=evidence.path / obs_file if obs_file else None,
        cell_id=data.get("cell_id"),
        batch=fields["batch"],
        labels=_bind_labels(fields["labels"], evidence),
        unintegrated=fields["unintegrated"],
        unintegrated_dims=fields["unintegrated_dims"],
        n_cells=fields["n_cells"],
        seed=fields["seed"],
        k=fields["k"],
    )


def _require(path: Path) -> Path:
    if not path.is_file():
        raise HarnessError(f"missing run file {path}")
    return path


def _read_obs(path: Path) -> pd.DataFrame:
    with h5py.File(_require(path)) as handle:
        obs = ad.io.read_elem(handle["obs"])
    if not isinstance(obs, pd.DataFrame):
        raise HarnessError(f"{path.name} obs is not a data frame")
    return obs


@lru_cache(maxsize=2)
def _embedding_index(path: Path) -> pd.Index:
    return _unique(_read_obs(path).index, path)


def _unique(ids: pd.Index, path: Path) -> pd.Index:
    # Barcodes repeat across samples; a combined run that did not prefix them cannot be matched cell by cell.
    if ids.has_duplicates:
        raise HarnessError(f"{path.name} repeats {ids.duplicated().sum()} cell ids; they must be unique")
    return ids


@lru_cache(maxsize=4)
def _embedding(path: Path, key: str) -> np.ndarray:
    with h5py.File(_require(path)) as handle:
        if key not in handle["obsm"]:
            raise HarnessError(f"{path.name} has no obsm {key}; it has {', '.join(handle['obsm'])}")
        return np.asarray(handle["obsm"][key], dtype=np.float32)


@lru_cache(maxsize=4)
def _cell_table(path: Path, columns: tuple[str, ...], index: str | None) -> pd.DataFrame:
    """Selected columns of a CSV cell table, as strings, indexed by `index` when given."""
    table = pd.read_csv(_require(path), usecols=list(columns), dtype=str)
    if index:
        table = table.set_index(index)
        _unique(table.index, path)
    return table


def _h5ad_obs(path: Path, columns: list[str]) -> pd.DataFrame:
    obs = _read_obs(path)
    missing = set(columns) - set(obs.columns)
    if missing:
        raise HarnessError(f"{path.name} obs has no column {', '.join(sorted(missing))}")
    return obs[columns].astype("string")


def mapped_labels(table: pd.DataFrame, labels: Labels) -> pd.Series:
    """Each cell's label, through the map when there is one; unmapped cells are NA."""
    if labels.map is None:
        return table[labels.column]
    keys = labels.columns()[::-1] if labels.by else [labels.column]
    mapping = pd.read_csv(_require(labels.map), dtype=str)
    missing = set(keys + ["label"]) - set(mapping.columns)
    if missing:
        raise HarnessError(f"{labels.map.name} has no column {', '.join(sorted(missing))}")
    if mapping.duplicated(keys).any():
        raise HarnessError(f"{labels.map.name} maps one {' and '.join(keys)} pair twice")
    lookup = mapping.set_index(keys)["label"]
    found = lookup.reindex(pd.MultiIndex.from_frame(table[keys]) if len(keys) > 1 else table[keys[0]])
    return pd.Series(found.to_numpy(), index=table.index)


@lru_cache(maxsize=4)
def cells(data: Data) -> Cells:
    """Cells with a label and a batch, subsampled to `n_cells` with `seed`."""
    columns = list(dict.fromkeys([data.batch, *data.labels.columns()]))
    if data.obs_file is None:
        table = _h5ad_obs(data.embedding_file, columns)
    else:
        assert data.cell_id is not None
        table = _cell_table(data.obs_file, tuple(dict.fromkeys([data.cell_id, *columns])), data.cell_id)
    labels = mapped_labels(table, data.labels)
    keep = labels.notna().to_numpy() & table[data.batch].notna().to_numpy()
    chosen = np.flatnonzero(keep)
    if chosen.size > data.n_cells:
        chosen = np.sort(np.random.default_rng(data.seed).choice(chosen, data.n_cells, replace=False))
    if chosen.size < 3:
        raise HarnessError(f"only {chosen.size} cells have a label and a batch")
    # cLISI, iLISI, sBEE and the silhouettes divide by the number of labels or batches less one.
    for name, values in (("labels", labels.to_numpy()[chosen]), ("batches", table[data.batch].to_numpy()[chosen])):
        if np.unique(values.astype(str)).size < 2:
            raise HarnessError(f"the scored cells need at least two {name}; {data.labels.column}/{data.batch} give one")
    rows = _embedding_index(data.embedding_file).get_indexer(table.index[chosen])
    if (rows < 0).any():
        raise HarnessError(f"{(rows < 0).sum()} labelled cells are not in {data.embedding_file.name}")
    return Cells(rows, labels.to_numpy()[chosen].astype(str), table[data.batch].to_numpy()[chosen].astype(str))


def neighbours(X: np.ndarray, k: int) -> NeighborsResults:
    """Exact k nearest neighbours of every cell, the cell itself first."""
    k = min(k, X.shape[0])
    distances, indices = NearestNeighbors(n_neighbors=k).fit(X).kneighbors(X)
    return NeighborsResults(indices=indices, distances=distances)


def _median_distances(X: np.ndarray, rows: np.ndarray, others: np.ndarray, exclude_self: bool) -> np.ndarray:
    medians = np.empty(rows.size)
    for start in range(0, rows.size, DISTANCE_CHUNK):
        chunk = rows[start : start + DISTANCE_CHUNK]
        distances = cdist(X[chunk], X[others])
        if exclude_self:
            distances[others[None, :] == chunk[:, None]] = np.nan
        medians[start : start + chunk.size] = np.nanmedian(distances, axis=1)
    return medians


def _distance_ratio(X: np.ndarray, label_codes: np.ndarray, batch_codes: np.ndarray) -> np.ndarray:
    """Median distance to same-type cells of the cell's own batch over that to other batches; NaN if undefined."""
    intra = np.zeros(label_codes.size)
    inter = np.zeros(label_codes.size)
    groups = pd.DataFrame({"label": label_codes, "batch": batch_codes}).groupby(["label", "batch"]).indices
    for (label, batch), group in groups.items():
        same_type = label_codes == label
        if group.size > 1:
            intra[group] = _median_distances(X, group, group, exclude_self=True)
        others = np.flatnonzero(same_type & (batch_codes != batch))
        inter[group] = _median_distances(X, group, others, exclude_self=False) if others.size else intra[group]
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where((intra == 0) | (inter == 0), np.nan, intra / inter)


def _neighbourhood_divergence(indices: np.ndarray, label_codes: np.ndarray, batch_codes: np.ndarray) -> np.ndarray:
    """Jensen-Shannon distance between each cell's same-type neighbours' batches and its type's batches."""
    n_cells, k = indices.shape
    n_batches = batch_codes.max() + 1
    type_sizes = np.bincount(label_codes)
    within = np.arange(k)[None, :] < np.minimum(k, type_sizes[label_codes])[:, None]
    same_type = within & (label_codes[indices] == label_codes[:, None])
    local = np.zeros((n_cells, n_batches))
    cell_rows = np.broadcast_to(np.arange(n_cells)[:, None], indices.shape)
    np.add.at(local, (cell_rows[same_type], batch_codes[indices][same_type]), 1)
    per_type = np.zeros((type_sizes.size, n_batches))
    np.add.at(per_type, (label_codes, batch_codes), 1)
    floor = 1e-10
    local, overall = np.clip(local, floor, None), np.clip(per_type[label_codes], floor, None)
    return jensenshannon(local, overall, base=2.0, axis=1)


def sbee(nn: NeighborsResults, X: np.ndarray, batches: np.ndarray, labels: np.ndarray) -> float:
    """sBEE of Myradov et al. 2026, equal to `scib_metrics.sbee` but without its per-cell Python loops."""
    label_codes = pd.factorize(labels, sort=True)[0]
    batch_codes = pd.factorize(batches, sort=True)[0]
    neighbourhood = 1.0 - _neighbourhood_divergence(nn.indices, label_codes, batch_codes)
    ratio = np.clip(_distance_ratio(X, label_codes, batch_codes), None, 1.0)
    distance = np.exp(-np.abs(1.0 - ratio) / SBEE_SENSITIVITY)
    total = neighbourhood + distance
    with np.errstate(divide="ignore", invalid="ignore"):
        # A NaN ratio fails `> 0`, so such a cell scores 0, as in the reference implementation.
        per_cell = np.where(total > 0, 2 * neighbourhood * distance / total, 0.0)
    frame = pd.DataFrame({"label": label_codes, "batch": batch_codes, "score": per_cell})
    return float(frame.groupby(["label", "batch"])["score"].mean().groupby(level="label").mean().mean())


def metrics(X: np.ndarray, unintegrated: np.ndarray, labels: np.ndarray, batches: np.ndarray, k: int) -> dict:
    """Every metric for one embedding, plus the bio, batch and total scores."""
    nn = neighbours(X, k)
    graph = nn.subset_neighbors(min(CONNECTIVITY_K, nn.n_neighbors))
    leiden = scib_metrics.nmi_ari_cluster_labels_leiden(graph, labels, optimize_resolution=True, n_jobs=-1)
    values = {
        "nmi_leiden": leiden["nmi"],
        "ari_leiden": max(leiden["ari"], 0.0),
        "silhouette_label": scib_metrics.silhouette_label(X, labels),
        "isolated_labels": scib_metrics.isolated_labels(X, labels, batches),
        "clisi": scib_metrics.clisi_knn(nn, labels),
        "sbee": sbee(nn, X, batches, labels),
        "ilisi": scib_metrics.ilisi_knn(nn, batches),
        "pcr_comparison": scib_metrics.pcr_comparison(unintegrated, X, batches, categorical=True),
        "bras": scib_metrics.bras(X, labels, batches),
        "graph_connectivity": scib_metrics.graph_connectivity(graph, labels),
    }
    values = {name: float(value) for name, value in values.items()}
    undefined = [name for name, value in values.items() if not math.isfinite(value)]
    if undefined:
        raise HarnessError(f"metrics undefined on these cells: {', '.join(undefined)}")
    values["bio_score"] = float(np.mean([values[name] for name in BIO]))
    values["batch_score"] = float(np.mean([values[name] for name in BATCH]))
    values["total"] = BIO_WEIGHT * values["bio_score"] + (1 - BIO_WEIGHT) * values["batch_score"]
    return values


def _unintegrated(data: Data, scored: Cells) -> np.ndarray:
    X = _embedding(data.embedding_file, data.unintegrated)[scored.rows]
    return X[:, : data.unintegrated_dims] if data.unintegrated_dims else X


@lru_cache(maxsize=8)
def embedding_metrics(data: Data, embedding: str) -> dict:
    """`metrics` for a named obsm embedding, or for the controls `@unintegrated` and `@random`."""
    scored = cells(data)
    pre = _unintegrated(data, scored)
    if embedding == "@unintegrated":
        X = pre
    elif embedding == "@random":
        X = np.random.default_rng(data.seed).normal(size=pre.shape).astype(np.float32)
    else:
        X = _embedding(data.embedding_file, embedding)[scored.rows]
    return metrics(X, pre, scored.labels, scored.batches, data.k)


def _counts(scored: Cells) -> list[ScoreItem]:
    return [
        ScoreItem(item="n_cells", value=float(scored.rows.size), scorable=False),
        ScoreItem(item="n_labels", value=float(np.unique(scored.labels).size), scorable=False),
        ScoreItem(item="n_batches", value=float(np.unique(scored.batches).size), scorable=False),
    ]


def scib_items(values: dict) -> list[ScoreItem]:
    """One scored item per metric, weighted so that the grader's mean is the total score."""
    items = [ScoreItem(item=name, value=values[name], weight=BIO_WEIGHT / len(BIO)) for name in BIO]
    items += [ScoreItem(item=name, value=values[name], weight=(1 - BIO_WEIGHT) / len(BATCH)) for name in BATCH]
    reported = (*REPORTED, "bio_score", "batch_score")
    return items + [ScoreItem(item=name, value=values[name], scorable=False) for name in reported]


@grader_type("scib")
def scib(spec: GraderSpec) -> Grader:
    """Bio-conservation and batch-removal metrics of one embedding; the score is 0.6 bio + 0.4 batch."""
    spec.check_fields(DATA_FIELDS | {"embedding"})
    fields = _data_fields(spec)
    embedding = _field(spec, spec.fields, "embedding", str)

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        if missing := _missing_map(fields["labels"], evidence):
            return missing
        data = _bind_data(fields, evidence)
        return scib_items(embedding_metrics(data, embedding)) + _counts(cells(data))

    return grade


def _gate(item: str, passed: bool, rationale: str) -> ScoreItem:
    return ScoreItem(item=item, value=1.0 if passed else 0.0, verdict="pass" if passed else "fail", rationale=rationale)


def gate_items(run: dict, unintegrated: dict, random: dict, bio_retention_min: float) -> list[ScoreItem]:
    """Pass or fail against the unintegrated and random-embedding controls."""
    retained = run["bio_score"] / unintegrated["bio_score"] if unintegrated["bio_score"] else math.inf
    items = [
        _gate(
            "batch_beats_unintegrated",
            run["batch_score"] > unintegrated["batch_score"],
            f"batch {run['batch_score']:.3f} vs unintegrated {unintegrated['batch_score']:.3f}",
        ),
        _gate(
            "bio_retained",
            retained >= bio_retention_min,
            f"bio {run['bio_score']:.3f} is {retained:.3f} of unintegrated; need {bio_retention_min}",
        ),
        _gate(
            "total_beats_unintegrated",
            run["total"] > unintegrated["total"],
            f"total {run['total']:.3f} vs unintegrated {unintegrated['total']:.3f}",
        ),
        _gate(
            "total_beats_random",
            run["total"] > random["total"],
            f"total {run['total']:.3f} vs random embedding {random['total']:.3f}",
        ),
    ]
    for name, control in (("unintegrated", unintegrated), ("random", random)):
        items += [
            ScoreItem(item=f"{name}_{key}", value=control[key], scorable=False)
            for key in ("bio_score", "batch_score", "total")
        ]
    return items


@grader_type("scib_gates")
def scib_gates(spec: GraderSpec) -> Grader:
    """The embedding must beat both controls on the scores `gate_items` names."""
    spec.check_fields(DATA_FIELDS | {"embedding", "bio_retention_min"})
    fields = _data_fields(spec)
    embedding = _field(spec, spec.fields, "embedding", str)
    bio_retention_min = float(_field(spec, spec.fields, "bio_retention_min", (int, float), 0.9))
    if not 0 < bio_retention_min <= 1:
        raise HarnessError(f"{spec.where}: bio_retention_min must be a fraction in (0, 1]")

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        if missing := _missing_map(fields["labels"], evidence):
            return missing
        data = _bind_data(fields, evidence)
        run = embedding_metrics(data, embedding)
        controls = embedding_metrics(data, "@unintegrated"), embedding_metrics(data, "@random")
        return gate_items(run, *controls, bio_retention_min)

    return grade


def agreement(observed: pd.Series, reference: pd.Series) -> tuple[float, float]:
    """NMI (arithmetic mean normalisation) and ARI of two labellings of the same cells."""
    return (
        float(normalized_mutual_info_score(reference, observed, average_method="arithmetic")),
        max(float(adjusted_rand_score(reference, observed)), 0.0),
    )


def _key(label: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", label).strip("_")


def confusion_items(predicted: pd.Series, truth: pd.Series) -> list[ScoreItem]:
    """Per class, one against the rest: TP, FP, FN and TN counts, precision, recall and F1, over every cell with a
    reference label. A cell the run left unannotated is a false negative for its reference class, never a positive.
    The score is macro F1 over the reference classes."""
    truth, predicted = truth.astype(str), predicted.astype("string")
    total = len(truth)
    items, f1s = [], []
    for label in sorted(set(truth) | set(predicted.dropna())):
        tp = int(((predicted == label) & (truth == label)).sum())
        fp = int(((predicted == label) & (truth != label)).sum())
        fn = int((truth == label).sum()) - tp
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        if tp + fn:
            f1s.append(f1)
        counts = {"tp": tp, "fp": fp, "fn": fn, "tn": total - tp - fp - fn, "precision": precision, "recall": recall}
        items += [ScoreItem(item=f"{name}.{_key(label)}", value=float(v), scorable=False) for name, v in counts.items()]
        items.append(ScoreItem(item=f"f1.{_key(label)}", value=f1, scorable=False))
    correct = int((predicted == truth).fillna(False).sum())
    return [
        ScoreItem(item="macro_f1", value=float(np.mean(f1s)), rationale=f"{len(f1s)} reference classes"),
        ScoreItem(item="accuracy", value=correct / total, scorable=False),
        ScoreItem(item="unannotated", value=float(predicted.isna().sum()), scorable=False),
        *items,
    ]


def cluster_items(
    table: pd.DataFrame,
    labels: pd.Series,
    clusters: list[str],
    annotated: str,
    annotation: str,
    annotation_labels: pd.Series | None = None,
) -> list[ScoreItem]:
    """Agreement of the run's clusters and cell types with the reference labels. `annotation_labels` is the run's
    annotation in the reference vocabulary, when the case maps it."""
    labelled = labels.notna().to_numpy()
    if not labelled.any():
        raise HarnessError("no cell has a reference label; check the label map against the cell table")
    predicted = (table[annotation] if annotation_labels is None else annotation_labels)[labelled]
    confusion = confusion_items(predicted, labels[labelled])
    # NMI and ARI need both labellings: a cell without a cluster or cell type counts only in the confusion counts.
    keep = labelled & table[[*clusters, annotation]].notna().all(axis=1).to_numpy()
    if keep.sum() < 2:
        none = "fewer than two labelled cells have a cluster and a cell type"
        agree = [
            ScoreItem(item=item, value=0.0, rationale=none)
            for item in ("nmi_best", "ari_best", "nmi_annotation", "ari_annotation")
        ]
        return agree + [ScoreItem(item="n_cells", value=float(keep.sum()), scorable=False), *confusion]
    table, labels = table[keep], labels[keep]
    sweep = {column: agreement(table[column], labels) for column in clusters}
    best = max(sweep, key=lambda column: sweep[column][0])
    nmi_annotation, ari_annotation = agreement(table[annotation], labels)
    note = f"{best} has the highest NMI of {', '.join(clusters)}"
    return [
        ScoreItem(item="nmi_best", value=sweep[best][0], rationale=note),
        ScoreItem(item="ari_best", value=sweep[best][1], rationale=note),
        ScoreItem(item="nmi_annotation", value=nmi_annotation, rationale=f"{annotation} against the labels"),
        ScoreItem(item="ari_annotation", value=ari_annotation, rationale=f"{annotation} against the labels"),
        ScoreItem(item="nmi_annotated", value=sweep[annotated][0], scorable=False),
        ScoreItem(item="ari_annotated", value=sweep[annotated][1], scorable=False),
        ScoreItem(item="n_cells", value=float(keep.sum()), scorable=False),
        *confusion,
    ]


@grader_type("cluster_agreement")
def cluster_agreement(spec: GraderSpec) -> Grader:
    """NMI and ARI of the run's cluster sweep, and per-class confusion counts of its annotation, against reference
    labels. `annotation_map` (a CSV under `reference/` with the annotation column and `label`) maps the run's cell types to
    the reference vocabulary; without it they are compared as they are."""
    spec.check_fields({"obs_file", "clusters", "annotated", "annotation", "labels", "annotation_map"})
    annotation_map = spec.fields.get("annotation_map")
    if annotation_map is not None:
        _relative(spec, "annotation_map", annotation_map)
    obs_file = _relative(spec, "obs_file", spec.fields.get("obs_file"))
    clusters = _field(spec, spec.fields, "clusters", list)
    annotated = _field(spec, spec.fields, "annotated", str)
    annotation = _field(spec, spec.fields, "annotation", str)
    raw_labels = _labels_spec(spec, spec.fields.get("labels"))
    if not clusters or annotated not in clusters or not all(isinstance(c, str) for c in clusters):
        raise HarnessError(f"{spec.where}: clusters must list column names, annotated among them")

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        if evidence.path is None:
            raise HarnessError("the run has no directory to read the cell table from")
        if missing := _missing_map(raw_labels, evidence):
            return missing
        labels = _bind_labels(raw_labels, evidence)
        columns = tuple(dict.fromkeys([*clusters, annotation, *labels.columns()]))
        table = _cell_table(evidence.path / obs_file, columns, None)
        annotation_labels = None
        if annotation_map is not None:
            if evidence.reference is None or not (evidence.reference / annotation_map).is_file():
                why = f"no {annotation_map} under reference/"
                return [ScoreItem(item="reference", value=None, verdict="missing", rationale=why, scorable=False)]
            annotation_labels = mapped_labels(table, Labels(annotation, evidence.reference / annotation_map))
        return cluster_items(table, mapped_labels(table, labels), clusters, annotated, annotation, annotation_labels)

    return grade
