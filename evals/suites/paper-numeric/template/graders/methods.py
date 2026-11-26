"""Numeric methods for the paper-numeric suite's `numeric_output` graders: one comparison per analysis stage, run against paper tables.

Each method receives the run's data frame (from `.h5ad` `obs`, already cut to one dataset) and the ground-truth
data frame, plus any `extra` ground-truth files as keyword data frames (None when that dataset lacks the file),
and returns finite metrics by name. Metrics that cannot be computed (too few samples, nothing matched) are left
out rather than reported as NaN. Nothing here passes or fails a run: the case reports metrics only.

Label maps (`label_map.csv`: side, label, major_class) roll the agent's and the paper's labels up to a shared
set of major classes; `side` is `agent` or `paper`. Sample maps (`sample_map.csv`: agent_sample, paper_sample)
match the agent's sample names to the paper's where a metric pairs samples.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy import stats
from scipy.spatial.distance import jensenshannon
from sklearn.metrics import adjusted_rand_score

from cdc_eval.graders import method

UNASSIGNED = "Unassigned"


def _finite(metrics: dict[str, float]) -> dict[str, float]:
    return {k: float(v) for k, v in metrics.items() if v is not None and math.isfinite(float(v))}


def _mapping(label_map: pd.DataFrame | None, side: str) -> dict[str, str] | None:
    if label_map is None:
        return None
    rows = label_map[label_map["side"] == side]
    return dict(zip(rows["label"].astype(str), rows["major_class"].astype(str)))


# Reported instead of comparisons when the label map has no agent rows, so the run's labels cannot be rolled up.
NO_AGENT_LABELS = {"agent_labels_mapped": 0.0}


def _major(labels: pd.Series, label_map: pd.DataFrame | None, side: str) -> pd.Series:
    """Labels rolled up to major classes. Unmapped and `Unassigned` labels become NaN, so they drop out of sets
    and proportions on both sides; callers report the share of the agent's cells lost this way."""
    mapping = _mapping(label_map, side)
    labels = labels.astype("string")
    major = labels if mapping is None else labels.map(mapping)
    return major.where(major != UNASSIGNED)


def _samples(samples: pd.Series, sample_map: pd.DataFrame | None) -> pd.Series:
    if sample_map is None:
        return samples.astype(str)
    mapping = dict(zip(sample_map["agent_sample"].astype(str), sample_map["paper_sample"].astype(str)))
    return samples.astype(str).map(mapping)


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a | b else float("nan")


def jensen_shannon(p: np.ndarray, q: np.ndarray) -> float:
    """Jensen-Shannon divergence in bits: 0 for identical distributions, 1 for disjoint ones."""
    return float(jensenshannon(np.asarray(p, float), np.asarray(q, float), base=2) ** 2)


def lin_ccc(x: np.ndarray, y: np.ndarray) -> float:
    """Lin's concordance correlation coefficient: agreement with the line y = x."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    denom = x.var() + y.var() + (x.mean() - y.mean()) ** 2
    return float(2 * np.mean((x - x.mean()) * (y - y.mean())) / denom) if denom > 0 else float("nan")


def holm(pvalues: list[float]) -> list[float]:
    """Holm step-down adjustment. NaN entries stay NaN and do not count as tests."""
    p = np.asarray(pvalues, float)
    out = np.full(p.shape, np.nan)
    valid = np.where(~np.isnan(p))[0]
    order = valid[np.argsort(p[valid])]
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(order) - rank) * p[i]))
        out[i] = running
    return out.tolist()


def _proportions(samples: pd.Series, labels: pd.Series, min_cells: int) -> pd.DataFrame:
    """Sample × class proportions, over samples with at least `min_cells` mapped cells."""
    table = pd.crosstab(samples, labels)
    table = table[table.sum(axis=1) >= min_cells]
    return table.div(table.sum(axis=1), axis=0)


# --- 01 load ---------------------------------------------------------------------------------------------------


@method("sample_overlap")
def sample_overlap(observed, reference, sample_map=None, column="sample"):
    """Jaccard of the agent's samples (mapped to paper IDs) with the paper's analysed samples."""
    run = set(_samples(observed[column], sample_map).dropna())
    paper = set(reference["sample"].astype(str))
    return _finite(
        {
            "jaccard": jaccard(run, paper) if sample_map is not None else None,
            "n_samples_run": len(set(observed[column].astype(str))),
            "n_samples_paper": len(paper),
            "n_samples_ratio": len(set(observed[column].astype(str))) / len(paper) if paper else None,
            "n_cells_run": len(observed),
        }
    )


# --- 02 QC ------------------------------------------------------------------------------------------------------


@method("cells_total")
def cells_total(observed, reference, keep=None):
    """Cells the agent kept against the paper's post-QC total. `keep` names a boolean obs column to count."""
    kept = observed[observed[keep].astype(bool)] if keep else observed
    paper = float(reference["n_cells"].iloc[0])
    return _finite(
        {"n_cells_run": len(kept), "n_cells_paper": paper, "rel_diff": (len(kept) - paper) / paper if paper else None}
    )


@method("cells_per_sample")
def cells_per_sample(observed, reference, sample_map=None, column="sample", keep=None):
    """Post-QC cells per sample against the paper's.

    Unpaired, always: a two-sided Mann-Whitney U test of the two sets of per-sample counts and the ratio of their
    medians. Paired, where a `sample_map` matches samples: Lin's concordance, Spearman correlation and the median
    relative difference over matched samples.
    """
    kept = observed[observed[keep].astype(bool)] if keep else observed
    unpaired = kept[column].astype(str).value_counts()
    run = _samples(kept[column], sample_map).value_counts()
    paper = reference.assign(sample=reference["sample"].astype(str)).groupby("sample")["n_cells"].sum()
    both = pd.concat([run.rename("run"), paper.rename("paper")], axis=1, join="inner").astype(float)
    metrics: dict[str, float | None] = {
        "n_samples_run": len(unpaired),
        "n_samples_paper": len(paper),
        "n_samples_matched": len(both),
        "total_rel_diff": (unpaired.sum() - paper.sum()) / paper.sum() if paper.sum() else None,
        "median_ratio": unpaired.median() / paper.median() if paper.median() else None,
    }
    if len(unpaired) >= 3 and len(paper) >= 3:
        metrics["mwu_p"] = stats.mannwhitneyu(unpaired, paper, alternative="two-sided").pvalue
    # Samples pair by name only through a sample map: the same name can be a different donor in the paper.
    if sample_map is not None and len(both) >= 3:
        metrics["lin_ccc"] = lin_ccc(both["run"], both["paper"])
        metrics["spearman"] = stats.spearmanr(both["run"], both["paper"]).statistic
        metrics["median_abs_rel_diff"] = float(((both["run"] - both["paper"]).abs() / both["paper"]).median())
    return _finite(metrics)


# --- 03-05 clustering / integration -----------------------------------------------------------------------------


@method("cluster_count")
def cluster_count(observed, reference, column="leiden", levels=("cluster", "major"), min_cells=20, author_column=None):
    """Clusters holding at least `min_cells` of this dataset's cells against the paper's count.

    The paper's count is the first of `levels` it publishes (`cluster`: its own clustering; `major`: major cell
    types); `paper_level_cluster` records which. With `author_column` (labels deposited by the authors, in the
    run's obs), also the adjusted Rand index of the agent's clusters against them.
    """
    sizes = observed[column].astype(str).value_counts()
    n_run = int((sizes >= min_cells).sum())
    published = dict(zip(reference["level"].astype(str), reference["n_clusters"].astype(float)))
    level = next((name for name in levels if name in published), None)
    n_paper = published[level] if level else None
    metrics = {
        "n_clusters_run": n_run,
        "n_clusters_paper": n_paper,
        "ratio": n_run / n_paper if n_paper else None,
        "paper_level_cluster": float(level == "cluster") if level else None,
    }
    if author_column and author_column in observed:
        labelled = observed[observed[author_column].notna()]
        if len(labelled):
            metrics["ari_vs_author"] = adjusted_rand_score(
                labelled[author_column].astype(str), labelled[column].astype(str)
            )
            metrics["n_author_labels"] = labelled[author_column].nunique()
    return _finite(metrics)


# --- 06 annotation ----------------------------------------------------------------------------------------------


@method("celltype_set")
def celltype_set(observed, reference, column="cell_type", min_fraction=0.001):
    """Jaccard of the major classes the agent found (holding at least `min_fraction` of cells) with the paper's.

    `reference` is the dataset's `label_map.csv`: its `paper` rows are every population the paper names, and its
    `agent` rows roll the run's labels up to the same classes.
    """
    if not _mapping(reference, "agent"):
        return NO_AGENT_LABELS
    run = _major(observed[column], reference, "agent")
    shares = run.value_counts(normalize=True, dropna=False)
    found = {c for c, share in shares.items() if isinstance(c, str) and share >= min_fraction}
    paper = set(_major(reference.loc[reference["side"] == "paper", "label"], reference, "paper").dropna())
    return _finite(
        {
            "jaccard": jaccard(found, paper),
            "n_classes_run": len(found),
            "n_classes_paper": len(paper),
            "n_classes_run_only": len(found - paper),
            "n_classes_paper_only": len(paper - found),
            "unassigned_cell_fraction": float(run.isna().mean()),
        }
    )


@method("composition_mwu")
def composition_mwu(observed, reference, label_map=None, sample_column="sample", column="cell_type", min_cells=50):
    """Per major class, a two-sided Mann-Whitney U test of per-sample proportions, run against paper.

    The test is unpaired, so samples need not be matched. p-values are Holm-adjusted across classes. A high p
    means no detectable difference, not equivalence: with ~15 donors per side the test has little power, so
    effect sizes are reported beside it (median difference per class, mean absolute difference, pooled JSD).
    """
    if not _mapping(label_map, "agent"):
        return NO_AGENT_LABELS
    run_major = _major(observed[column], label_map, "agent")
    run = _proportions(observed[sample_column].astype(str), run_major, min_cells)
    ref = reference.assign(major=_major(reference["cell_type"], label_map, "paper")).dropna(subset=["major"])
    counts = ref.pivot_table(index="sample", columns="major", values="n_cells", aggfunc="sum", fill_value=0)
    paper = counts[counts.sum(axis=1) >= min_cells]
    paper = paper.div(paper.sum(axis=1), axis=0)
    classes = sorted(set(run.columns) & set(paper.columns))
    metrics: dict[str, float | None] = {
        "n_samples_run": len(run),
        "n_samples_paper": len(paper),
        "n_classes_compared": len(classes),
        "unassigned_cell_fraction": float(run_major.isna().mean()),
    }
    if len(run) < 3 or len(paper) < 3 or not classes:
        return _finite(metrics)
    pvalues, deltas = [], []
    for name in classes:
        a, b = run[name].to_numpy(), paper[name].to_numpy()
        p = stats.mannwhitneyu(a, b, alternative="two-sided").pvalue
        pvalues.append(p)
        deltas.append(float(np.median(a) - np.median(b)))
        metrics[f"mwu_p.{name}"] = p
        metrics[f"median_diff.{name}"] = deltas[-1]
    adjusted = holm(pvalues)
    for name, p in zip(classes, adjusted):
        metrics[f"mwu_p_holm.{name}"] = p
    metrics["n_classes_p_holm_lt_0.05"] = sum(p < 0.05 for p in adjusted)
    metrics["mean_abs_median_diff"] = float(np.mean(np.abs(deltas)))
    # Pooled over every class either side has, so a class only one side found counts against the run.
    pooled = sorted(set(run_major.dropna()) | set(counts.columns))
    pooled_run = run_major.value_counts().reindex(pooled, fill_value=0).to_numpy()
    pooled_paper = counts.sum().reindex(pooled, fill_value=0).to_numpy()
    metrics["jsd_pooled"] = jensen_shannon(pooled_run, pooled_paper)
    return _finite(metrics)


@method("composition_pooled")
def composition_pooled(observed, reference, label_map=None, column="cell_type"):
    """Pooled class fractions against the paper's, for datasets that publish no per-sample counts."""
    if not _mapping(label_map, "agent"):
        return NO_AGENT_LABELS
    run = _major(observed[column], label_map, "agent").value_counts(normalize=True)
    ref = reference.assign(major=_major(reference["cell_type"], label_map, "paper")).dropna(subset=["major"])
    weights = ref["n_cells"] if ref["n_cells"].notna().all() else ref["fraction"]
    paper = weights.groupby(ref["major"]).sum()
    paper = paper / paper.sum()
    classes = sorted(set(run.index) | set(paper.index))
    p, q = run.reindex(classes, fill_value=0), paper.reindex(classes, fill_value=0)
    metrics = {f"fraction_diff.{c}": float(p[c] - q[c]) for c in classes}
    metrics.update(
        jsd_pooled=jensen_shannon(p.to_numpy(), q.to_numpy()), total_variation=float((p - q).abs().sum() / 2)
    )
    return _finite(metrics)


@method("marker_overlap")
def marker_overlap(
    observed,
    reference,
    label_map=None,
    cluster_map=None,
    group="cluster",
    gene="names",
    rank=None,
    rank_ascending=True,
    cluster_label="cell_type",
    top_k=20,
):
    """Per major class, Jaccard of the agent's top-k marker genes with the paper's top-k, and their mean.

    `observed` is the agent's marker table: one row per group and gene, ordered by `rank` (ascending, or with
    `rank_ascending: false` a score where higher is better), or, with `rank` unset, one row per group whose `gene`
    cell lists genes best first, comma-separated. A `cluster_map` (the run's own cluster-to-label table, keyed by
    `group`) turns clusters into its `cluster_label` labels before the label map rolls them up. Groups that roll
    up to one class pool their genes, best first. The paper's `markers.csv` is ranked 1, 2, ... per cell type.
    """
    if not _mapping(label_map, "agent"):
        return NO_AGENT_LABELS
    frame = observed.copy()
    if rank is None:
        frame[gene] = frame[gene].astype(str).str.split(",")
        frame = frame.explode(gene)
        frame[gene] = frame[gene].str.strip()
        frame["_rank"] = frame.groupby(group).cumcount() + 1
        rank, rank_ascending = "_rank", True
    if cluster_map is not None:
        lookup = dict(zip(cluster_map[group].astype(str), cluster_map[cluster_label].astype(str)))
        frame[group] = frame[group].astype(str).map(lookup)

    def top(table: pd.DataFrame, side: str, group_col: str, gene_col: str, rank_col: str, asc: bool) -> dict:
        table = table.assign(major=_major(table[group_col], label_map, side)).dropna(subset=["major"])
        table = table.sort_values(rank_col, ascending=asc, kind="stable")
        return {
            name: set(rows[gene_col].astype(str).str.upper().drop_duplicates().head(top_k))
            for name, rows in table.groupby("major")
        }

    run = top(frame, "agent", group, gene, rank, rank_ascending)
    paper = top(reference, "paper", "cell_type", "gene", "rank", True)
    classes = sorted(set(run) & set(paper))
    metrics: dict[str, float | None] = {f"jaccard.{c}": jaccard(run[c], paper[c]) for c in classes}
    metrics["n_classes_compared"] = len(classes)
    if classes:
        metrics["mean_jaccard"] = float(np.mean([metrics[f"jaccard.{c}"] for c in classes]))
    return _finite(metrics)
