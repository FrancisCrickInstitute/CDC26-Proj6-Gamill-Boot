"""The paper-numeric suite's numeric methods on small known inputs."""

import importlib.util
from pathlib import Path

import pandas as pd
import pytest

METHODS = Path(__file__).parents[1] / "suites" / "paper-numeric" / "template" / "graders" / "methods.py"


@pytest.fixture(scope="module")
def m():
    spec = importlib.util.spec_from_file_location("paper_numeric_methods", METHODS)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LABELS = pd.DataFrame(
    {
        "side": ["agent", "agent", "agent", "paper", "paper"],
        "label": ["Ast A", "Ast B", "Mic", "Astro", "Micro"],
        "major_class": ["Astrocyte", "Astrocyte", "Microglia", "Astrocyte", "Microglia"],
    }
)


def cells(per_sample: dict[str, dict[str, int]]) -> pd.DataFrame:
    rows = [(s, t) for s, counts in per_sample.items() for t, n in counts.items() for _ in range(n)]
    return pd.DataFrame(rows, columns=["sample", "cell_type"])


def test_composition_mwu_identical_distributions_do_not_differ(m):
    shares = [(60, 40), (70, 30), (50, 50), (65, 35)]
    observed = cells({f"s{i}": {"Ast A": a // 2, "Ast B": a - a // 2, "Mic": b} for i, (a, b) in enumerate(shares)})
    reference = pd.DataFrame(
        [(f"p{i}", t, n) for i, (a, b) in enumerate(shares) for t, n in (("Astro", a), ("Micro", b))],
        columns=["sample", "cell_type", "n_cells"],
    )

    metrics = m.composition_mwu(observed, reference, label_map=LABELS, min_cells=10)

    assert metrics["n_classes_compared"] == 2
    assert metrics["mwu_p.Astrocyte"] == pytest.approx(1.0)
    assert metrics["n_classes_p_holm_lt_0.05"] == 0
    assert metrics["jsd_pooled"] == pytest.approx(0.0, abs=1e-12)
    assert metrics["unassigned_cell_fraction"] == 0.0


def test_composition_mwu_flags_a_shifted_class(m):
    observed = cells({f"s{i}": {"Ast A": 90, "Mic": 10} for i in range(8)})
    reference = pd.DataFrame(
        [(f"p{i}", t, n) for i in range(8) for t, n in (("Astro", 20), ("Micro", 80 + i))],
        columns=["sample", "cell_type", "n_cells"],
    )

    metrics = m.composition_mwu(observed, reference, label_map=LABELS, min_cells=10)

    assert metrics["mwu_p_holm.Microglia"] < 0.05
    assert metrics["median_diff.Microglia"] < -0.6
    assert metrics["n_classes_p_holm_lt_0.05"] == 2


def test_without_agent_labels_only_that_is_reported(m):
    paper_only = LABELS[LABELS["side"] == "paper"]
    observed = cells({"s": {"Mic": 3}})
    assert m.composition_mwu(observed, pd.DataFrame(), label_map=None) == {"agent_labels_mapped": 0.0}
    assert m.celltype_set(observed, paper_only) == {"agent_labels_mapped": 0.0}


def test_pooled_jsd_counts_a_class_only_the_paper_found(m):
    observed = cells({f"s{i}": {"Mic": 100} for i in range(4)})
    reference = pd.DataFrame(
        [(f"p{i}", t, n) for i in range(4) for t, n in (("Astro", 80), ("Micro", 20))],
        columns=["sample", "cell_type", "n_cells"],
    )

    metrics = m.composition_mwu(observed, reference, label_map=LABELS, min_cells=10)

    assert metrics["n_classes_compared"] == 1
    assert metrics["jsd_pooled"] > 0.5


def test_cells_per_sample_pairs_samples_only_through_a_sample_map(m):
    observed = cells({f"S{i}": {"Mic": 10 * i} for i in range(1, 5)})
    reference = pd.DataFrame({"sample": [f"S{i}" for i in range(1, 5)], "n_cells": [10, 20, 30, 40]})
    sample_map = pd.DataFrame({"agent_sample": [f"S{i}" for i in range(1, 5)], "paper_sample": reference["sample"]})

    assert "lin_ccc" not in m.cells_per_sample(observed, reference)
    assert m.cells_per_sample(observed, reference, sample_map=sample_map)["lin_ccc"] == pytest.approx(1.0)


def test_celltype_set_and_unmapped_fraction(m):
    observed = cells({"s1": {"Ast A": 5, "Mic": 4, "Weird": 1}})
    metrics = m.celltype_set(observed, LABELS[LABELS["label"] != "Micro"])
    assert metrics["jaccard"] == 0.5
    assert metrics["unassigned_cell_fraction"] == pytest.approx(0.1)


def test_sample_overlap_and_cells_per_sample_with_a_sample_map(m):
    observed = cells({"S01": {"Mic": 10}, "S02": {"Mic": 20}, "S03": {"Mic": 30}, "S99": {"Mic": 1}})
    sample_map = pd.DataFrame({"agent_sample": ["S01", "S02", "S03"], "paper_sample": ["1", "2", "3"]})
    samples = pd.DataFrame({"sample": [1, 2, 3, 4]})
    overlap = m.sample_overlap(observed, samples, sample_map=sample_map)
    assert overlap["jaccard"] == 0.75 and overlap["n_samples_run"] == 4

    per_sample = pd.DataFrame({"sample": [1, 2, 3], "n_cells": [10, 20, 30]})
    metrics = m.cells_per_sample(observed, per_sample, sample_map=sample_map)
    assert metrics["lin_ccc"] == pytest.approx(1.0) and metrics["n_samples_matched"] == 3
    assert metrics["total_rel_diff"] == pytest.approx(1 / 60) and metrics["median_ratio"] == pytest.approx(15 / 20)


def test_cells_total_counts_only_kept_cells(m):
    observed = pd.DataFrame({"pass_qc": [True, True, False, True]})
    metrics = m.cells_total(observed, pd.DataFrame({"n_cells": [4]}), keep="pass_qc")
    assert metrics == {"n_cells_run": 3.0, "n_cells_paper": 4.0, "rel_diff": -0.25}


def test_cluster_count_and_ari_against_author_labels(m):
    observed = pd.DataFrame({"leiden": list("aaabbbccd"), "author": list("xxxyyyzzz")})
    reference = pd.DataFrame({"level": ["major", "cluster"], "n_clusters": [2, 3]})
    metrics = m.cluster_count(observed, reference, min_cells=2, author_column="author")
    assert metrics["n_clusters_run"] == 3 and metrics["ratio"] == 1.0 and metrics["paper_level_cluster"] == 1.0
    assert 0.5 < metrics["ari_vs_author"] < 1.0


def test_marker_overlap_pools_groups_per_class(m):
    observed = pd.DataFrame(
        {
            "cell_type": ["Ast A", "Ast B", "Mic", "Mic"],
            "gene": ["GFAP", "AQP4", "P2RY12", "CX3CR1"],
            "score": [9.0, 8.0, 5.0, 4.0],
        }
    )
    reference = pd.DataFrame(
        {"cell_type": ["Astro", "Astro", "Micro"], "gene": ["gfap", "SLC1A2", "P2RY12"], "rank": [1, 2, 1]}
    )
    metrics = m.marker_overlap(
        observed,
        reference,
        label_map=LABELS,
        group="cell_type",
        gene="gene",
        rank="score",
        rank_ascending=False,
        top_k=2,
    )
    assert metrics["jaccard.Astrocyte"] == pytest.approx(1 / 3)
    assert metrics["jaccard.Microglia"] == pytest.approx(1 / 2)
    assert metrics["mean_jaccard"] == pytest.approx((1 / 3 + 1 / 2) / 2)


def test_composition_pooled_matches_published_fractions(m):
    observed = cells({"s": {"Ast A": 25, "Mic": 75}})
    reference = pd.DataFrame({"cell_type": ["Astro", "Micro"], "n_cells": [None, None], "fraction": [0.25, 0.75]})
    metrics = m.composition_pooled(observed, reference, label_map=LABELS)
    assert metrics["total_variation"] == pytest.approx(0.0, abs=1e-12)


def test_marker_overlap_reads_comma_joined_genes_per_cluster_through_the_cluster_map(m):
    observed = pd.DataFrame({"cluster": [0, 1], "names": ["GFAP, AQP4, SLC1A2", "P2RY12, CX3CR1"]})
    cluster_map = pd.DataFrame({"cluster": [0, 1], "cell_type": ["Ast A", "Mic"]})
    reference = pd.DataFrame(
        {"cell_type": ["Astro", "Astro", "Micro"], "gene": ["AQP4", "GFAP", "P2RY12"], "rank": [1, 2, 1]}
    )
    metrics = m.marker_overlap(observed, reference, label_map=LABELS, cluster_map=cluster_map, top_k=2)
    assert metrics["jaccard.Astrocyte"] == 1.0
    assert metrics["jaccard.Microglia"] == pytest.approx(1 / 2)
