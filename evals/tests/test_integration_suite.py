"""The integration suite's graders score an integrated embedding against its labels, its batches and two controls."""

import json
import shutil
import sys
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
pd = pytest.importorskip("pandas")
ad = pytest.importorskip("anndata")
scib_metrics = pytest.importorskip("scib_metrics")

from cdc_eval.graders import load_case_graders
from tests.suite_fixtures import new_suite, read_json, run, set_variants, trial_dir

SUITE = Path(__file__).resolve().parents[1] / "suites" / "integration"
CASE = SUITE / "template"
RUN = "run"
TYPES = ["T1", "T2", "T3"]
BATCHES = ["b1", "b2", "b3"]
PER_GROUP = 60

COMMON = """\
data:
  embedding_file: objects/emb.h5ad
  obs_file: tables/cells.csv
  cell_id: cell_id
batch: sample
labels: {column: author_label, map: label_map.csv, by: study}
unintegrated: X_pre
n_cells: 10000
seed: 0
k: 30
"""


def synthetic_run(root: Path) -> None:
    """Three cell types in three batches: X_good keeps types apart and mixes batches, X_pre keeps batches apart."""
    rng = np.random.default_rng(0)
    rows, good, pre = [], [], []
    type_centres = rng.normal(0, 8, (len(TYPES), 10))
    batch_shift = rng.normal(0, 8, (len(BATCHES), 10))
    for t, cell_type in enumerate(TYPES):
        for b, batch in enumerate(BATCHES):
            noise = rng.normal(0, 1, (PER_GROUP, 10))
            good.append(type_centres[t] + noise)
            pre.append(type_centres[t] + batch_shift[b] + noise)
            for i in range(PER_GROUP):
                cell = f"{batch}:{cell_type}:{i}"
                # Clusters at r1 split each type in two, at r2 they are the types themselves.
                rows.append(
                    {
                        "cell_id": cell,
                        "sample": batch,
                        "study": "S1" if b < 2 else "S2",
                        "author_label": f"auth_{cell_type}",
                        "cell_type": cell_type,
                        "clusters_r1": f"{cell_type}{i % 2}",
                        "clusters_r2": cell_type,
                    }
                )
    rows[0]["author_label"] = "doublet"
    obs = pd.DataFrame(rows)
    n = len(obs)
    adata = ad.AnnData(obs=obs.set_index("cell_id")[["sample", "study"]])
    adata.obsm["X_good"] = np.vstack(good)
    adata.obsm["X_pre"] = np.vstack(pre)
    adata.obsm["X_noise"] = rng.normal(0, 1, (n, 10))
    (root / "objects").mkdir(parents=True)
    (root / "tables").mkdir()
    adata.write_h5ad(root / "objects" / "emb.h5ad")
    obs.to_csv(root / "tables" / "cells.csv", index=False)


def graded_case(tmp_path: Path, graders: dict[str, str]) -> Path:
    """A throwaway suite holding the integration case's Python graders and the given grader files."""
    suite = new_suite(tmp_path)
    case = suite / "cases" / "integration"
    (case / "graders").mkdir(parents=True)
    shutil.copy(CASE / "graders" / "integration.py", case / "graders" / "integration.py")
    for name, text in graders.items():
        (case / "graders" / f"{name}.md").write_text(text)
    (case / "task.md").write_text("Integrate the batches.")
    (case / "reference").mkdir()
    rows = [{"study": s, "author_label": f"auth_{t}", "label": t} for s in ("S1", "S2") for t in TYPES]
    pd.DataFrame(rows).to_csv(case / "reference" / "label_map.csv", index=False)
    synthetic_run(case / RUN)
    set_variants(case, [{"id": "baseline", "source": {"type": "artifacts", "path": RUN}, "graders": list(graders)}])
    return suite


def scib_grader(embedding: str) -> str:
    return f"---\ntype: scib\nembedding: {embedding}\n{COMMON}---\n"


def reward_of(tmp_path: Path, graders: dict[str, str]) -> dict:
    """Each grader's score as `<grader>`, and every item's value, scored or not, as `<grader>.<item>`."""
    suite = graded_case(tmp_path, graders)
    assert run(suite, tmp_path / "out") == 0
    trial = trial_dir(tmp_path / "out", "integration", "baseline", 1)
    items = [json.loads(line) for line in (trial / "scores.jsonl").read_text().splitlines()]
    return read_json(trial / "reward.json") | {f"{i['grader']}.{i['item']}": i["value"] for i in items}


def test_scib_ranks_a_mixed_embedding_above_the_unintegrated_and_a_random_one(tmp_path):
    reward = reward_of(
        tmp_path,
        {
            "good": scib_grader("X_good"),
            "pre": scib_grader("X_pre"),
            "noise": scib_grader("X_noise"),
        },
    )

    assert reward["good"] > reward["pre"]
    assert reward["good"] > reward["noise"]
    assert reward["good.batch_score"] > reward["pre.batch_score"]
    assert reward["good.bio_score"] > reward["noise.bio_score"]
    assert reward["good"] == pytest.approx(0.6 * reward["good.bio_score"] + 0.4 * reward["good.batch_score"])


def test_scib_reports_every_literature_metric_in_zero_one(tmp_path):
    reward = reward_of(tmp_path, {"good": scib_grader("X_good")})

    metrics = [
        "nmi_leiden",
        "ari_leiden",
        "silhouette_label",
        "isolated_labels",
        "clisi",
        "sbee",
        "ilisi",
        "pcr_comparison",
        "bras",
        "graph_connectivity",
    ]
    for metric in metrics:
        assert 0.0 <= reward[f"good.{metric}"] <= 1.0, metric


def test_cells_without_a_mapped_label_are_left_out(tmp_path):
    reward = reward_of(tmp_path, {"good": scib_grader("X_good")})

    assert reward["good.n_cells"] == len(TYPES) * len(BATCHES) * PER_GROUP - 1


def test_gates_pass_a_good_integration_and_fail_an_overcorrected_one(tmp_path):
    gate = "---\ntype: scib_gates\nembedding: EMBEDDING\nbio_retention_min: 0.9\n" + COMMON + "---\n"
    reward = reward_of(
        tmp_path,
        {
            "gate-good": gate.replace("EMBEDDING", "X_good"),
            "gate-noise": gate.replace("EMBEDDING", "X_noise"),
        },
    )

    assert reward["gate-good"] == 1.0
    assert reward["gate-noise"] < 1.0


def test_cluster_agreement_scores_the_best_resolution_and_the_annotation(tmp_path):
    grader = """---
type: cluster_agreement
obs_file: tables/cells.csv
clusters: [clusters_r1, clusters_r2]
annotated: clusters_r1
annotation: cell_type
labels: {column: author_label, map: label_map.csv, by: study}
---
"""
    reward = reward_of(tmp_path, {"clusters": grader})

    assert reward["clusters.nmi_best"] == pytest.approx(1.0)
    assert reward["clusters.ari_best"] == pytest.approx(1.0)
    assert reward["clusters.ari_annotation"] == pytest.approx(1.0)
    assert reward["clusters.ari_annotated"] < 1.0
    assert reward["clusters"] == pytest.approx(1.0)


def test_vectorised_sbee_equals_the_scib_metrics_reference():
    load_case_graders("integration-quality", CASE, SUITE)
    module = sys.modules["cdc_eval_case_integration-quality_integration"]
    rng = np.random.default_rng(1)
    n = 240
    X = rng.normal(0, 1, (n, 5))
    labels = rng.choice(["A", "B", "C"], n)
    batches = rng.choice(["x", "y", "z"], n)
    # Type C appears in one batch only, which sBEE scores as perfectly mixed.
    batches[labels == "C"] = "x"
    X[batches == "y"] += 0.7
    neighbours = module.neighbours(X, 20)

    expected = scib_metrics.sbee(neighbours, X, batches, labels)

    assert module.sbee(neighbours, X, batches, labels) == pytest.approx(expected, abs=1e-9)


def test_graders_needing_a_label_map_record_it_missing_without_ground_truth(tmp_path):
    suite = graded_case(
        tmp_path,
        {"good": scib_grader("X_good"), "own": scib_grader("X_good").replace(", map: label_map.csv, by: study", "")},
    )
    shutil.rmtree(suite / "cases" / "integration" / "reference")
    assert run(suite, tmp_path / "out") == 0

    trial = trial_dir(tmp_path / "out", "integration", "baseline", 1)
    good = [json.loads(line) for line in (trial / "scores.jsonl").read_text().splitlines() if '"good"' in line]
    assert [(s["item"], s["verdict"]) for s in good] == [("reference", "missing")]
    assert read_json(trial / "reward.json")["own"] > 0


def test_a_single_batch_ends_the_trial_with_a_named_error(tmp_path, capsys):
    suite = graded_case(tmp_path, {"good": scib_grader("X_good").replace("batch: sample", "batch: one_batch")})
    cells_csv = suite / "cases" / "integration" / RUN / "tables" / "cells.csv"
    table = pd.read_csv(cells_csv)
    table["one_batch"] = "b"
    table.to_csv(cells_csv, index=False)

    assert run(suite, tmp_path / "out") == 1
    assert "at least two batches" in capsys.readouterr().err


def test_cells_without_a_cluster_are_left_out_of_cluster_agreement(tmp_path):
    grader = """---
type: cluster_agreement
obs_file: tables/cells.csv
clusters: [clusters_r2]
annotated: clusters_r2
annotation: cell_type
labels: {column: author_label, map: label_map.csv, by: study}
---
"""
    suite = graded_case(tmp_path, {"clusters": grader})
    cells_csv = suite / "cases" / "integration" / RUN / "tables" / "cells.csv"
    table = pd.read_csv(cells_csv)
    table.loc[table.index[1:40], "clusters_r2"] = None
    table.to_csv(cells_csv, index=False)
    assert run(suite, tmp_path / "out") == 0
    trial = trial_dir(tmp_path / "out", "integration", "baseline", 1)

    assert read_json(trial / "reward.json")["clusters"] == pytest.approx(1.0)


CLUSTERS = """---
type: cluster_agreement
obs_file: tables/cells.csv
clusters: [clusters_r1, clusters_r2]
annotated: clusters_r1
annotation: cell_type
labels: {column: author_label, map: label_map.csv, by: study}
---
"""


def test_cluster_agreement_counts_an_unannotated_cell_as_a_false_negative(tmp_path):
    suite = graded_case(tmp_path, {"clusters": CLUSTERS})
    cells_csv = suite / "cases" / "integration" / RUN / "tables" / "cells.csv"
    table = pd.read_csv(cells_csv)
    unannotated = table.index[table["author_label"] == "auth_T1"][:10]
    table.loc[unannotated, "cell_type"] = None
    table.to_csv(cells_csv, index=False)
    assert run(suite, tmp_path / "out") == 0

    reward = read_json(trial_dir(tmp_path / "out", "integration", "baseline", 1) / "reward.json")
    t1 = PER_GROUP * len(BATCHES) - 1  # the first T1 cell has an unmapped author label
    assert (reward["clusters.tp.T1"], reward["clusters.fn.T1"], reward["clusters.fp.T1"]) == (t1 - 10, 10, 0)
    assert reward["clusters.recall.T1"] == pytest.approx((t1 - 10) / t1)
    assert reward["clusters.unannotated"] == 10
    assert reward["clusters"] < 1.0


def test_cluster_agreement_with_no_mapped_label_ends_in_error_not_a_perfect_score(tmp_path):
    suite = graded_case(tmp_path, {"clusters": CLUSTERS})
    label_map = suite / "cases" / "integration" / "reference" / "label_map.csv"
    label_map.write_text(label_map.read_text().replace("S1", "s1").replace("S2", "s2"))

    assert run(suite, tmp_path / "out") == 1


def test_annotation_map_puts_the_run_labels_in_the_reference_vocabulary(tmp_path):
    grader = CLUSTERS.replace("labels:", "annotation_map: annotation_map.csv\nlabels:")
    suite = graded_case(tmp_path, {"clusters": grader})
    case = suite / "cases" / "integration"
    cells_csv = case / RUN / "tables" / "cells.csv"
    table = pd.read_csv(cells_csv)
    table["cell_type"] = "run_" + table["cell_type"]
    table.to_csv(cells_csv, index=False)
    pd.DataFrame({"cell_type": [f"run_{t}" for t in TYPES], "label": TYPES}).to_csv(
        case / "reference" / "annotation_map.csv", index=False
    )
    assert run(suite, tmp_path / "out") == 0

    trial = trial_dir(tmp_path / "out", "integration", "baseline", 1)
    [macro_f1] = [json.loads(s) for s in (trial / "scores.jsonl").read_text().splitlines() if '"macro_f1"' in s]
    assert macro_f1["value"] == pytest.approx(1.0)


def test_repeated_cell_ids_end_the_trial_in_error(tmp_path):
    suite = graded_case(tmp_path, {"good": scib_grader("X_good")})
    cells_csv = suite / "cases" / "integration" / RUN / "tables" / "cells.csv"
    table = pd.read_csv(cells_csv)
    table.loc[1, "cell_id"] = table.loc[0, "cell_id"]
    table.to_csv(cells_csv, index=False)

    assert run(suite, tmp_path / "out") == 1
