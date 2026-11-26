import gzip
import json
from pathlib import Path

import h5py
import pytest

from cdc_eval.cli import main
from tests.suite_fixtures import add_case, baseline, new_suite, read_json, read_scores, read_summary, run, trial_dir

COUNT_ROWS = """
import csv


@register("rows")
def rows(trial, evidence):
    with evidence.outputs["tables/composition.csv"].open(newline="") as handle:
        table = list(csv.DictReader(handle))
    expected = None
    if evidence.reference:
        expected = int((evidence.reference / "n_rows.txt").read_text())
    seen = {
        "subcase": evidence.subcase,
        "datasets": sorted({row.get("dataset", "") for row in table}),
        "n_rows": len(table),
        "notes": evidence.outputs["tables/notes.txt"].read_text(),
        "reference": evidence.reference.name if evidence.reference else None,
    }
    return [ScoreItem(item="n_rows", value=1.0 if len(table) == expected else 0.0, rationale=json.dumps(seen))]
"""

COMBINED = """\
dataset,cell_type,n
GSE1,Astrocyte,4
GSE1,Microglia,2
GSE2,Astrocyte,9
GSE3,Astrocyte,1
"""


def combined_case(tmp_path: Path, references: dict[str, int | None], table: str = COMBINED) -> tuple[Path, Path]:
    """A case over one combined run; `references` maps a dataset to its expected row count, or None for an empty dir."""
    suite = new_suite(tmp_path)
    case = add_case(
        suite, "c1", [baseline(source={"type": "artifacts", "path": "combined"}, graders=["rows"])], COUNT_ROWS
    )
    (case / "combined" / "tables").mkdir(parents=True)
    (case / "combined" / "tables" / "composition.csv").write_text(table)
    (case / "combined" / "tables" / "notes.txt").write_text("shared")
    for dataset, n_rows in references.items():
        (case / "reference" / dataset).mkdir(parents=True)
        if n_rows is not None:
            (case / "reference" / dataset / "n_rows.txt").write_text(str(n_rows))
    return suite, case


def test_combined_run_yields_one_subcase_per_dataset_with_ground_truth(tmp_path):
    suite, _ = combined_case(tmp_path, {"GSE1": 2, "GSE2": 5, "GSE3": None})
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    rows = {row["subcase"]: row for row in read_scores(trial)}
    assert set(rows) == {"GSE1", "GSE2"}
    assert json.loads(rows["GSE1"]["rationale"]) == {
        "subcase": "GSE1",
        "datasets": ["GSE1"],
        "n_rows": 2,
        "notes": "shared",
        "reference": "GSE1",
    }
    assert (rows["GSE1"]["value"], rows["GSE2"]["value"]) == (1.0, 0.0)
    assert json.loads(rows["GSE2"]["rationale"])["n_rows"] == 1
    assert read_json(trial / "reward.json") == {"GSE1/rows": 1.0, "GSE2/rows": 0.0}
    record = read_json(trial / "trial.json")
    assert (record["status"], record["subcases"], record["unscored_datasets"]) == (
        "finished",
        ["GSE1", "GSE2"],
        ["GSE3"],
    )
    summary = read_summary(out)
    assert float(summary[("c1", "baseline", "GSE1/rows")]["mean"]) == 1.0
    assert ("c1", "baseline", "GSE3/rows") not in summary


def test_combined_run_with_no_ground_truth_scores_nothing(tmp_path):
    suite, _ = combined_case(tmp_path, {})
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    assert read_scores(trial) == []
    record = read_json(trial / "trial.json")
    assert (record["subcases"], record["unscored_datasets"]) == ([], ["GSE1", "GSE2", "GSE3"])


def test_dataset_value_that_is_not_a_directory_name_is_left_unscored(tmp_path):
    table = "dataset,cell_type,n\n../GSE1,Astrocyte,4\nGSE1,Astrocyte,4\n"
    suite, _ = combined_case(tmp_path, {"GSE1": 1}, table)
    out = tmp_path / "out"

    assert run(suite, out) == 0

    record = read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")
    assert (record["subcases"], record["unscored_datasets"]) == (["GSE1"], ["../GSE1"])


def test_dataset_must_match_its_reference_directory_name_exactly(tmp_path):
    table = "dataset,cell_type,n\nGSE1,Astrocyte,4\ngse1,Microglia,9\n"
    suite, _ = combined_case(tmp_path, {"GSE1": 1}, table)
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    assert (record["subcases"], record["unscored_datasets"]) == (["GSE1"], ["gse1"])
    assert read_json(trial / "reward.json") == {"GSE1/rows": 1.0}


def test_score_regrades_a_trial_recorded_before_subcases_existed(tmp_path):
    suite, _ = combined_case(tmp_path, {"GSE1": 2})
    out = tmp_path / "out"
    assert run(suite, out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    for key in ("subcases", "unscored_datasets"):
        del record[key]
    del record["source"]["fetch"]
    (trial / "trial.json").write_text(json.dumps(record))

    assert main(["score", str(trial)]) == 0

    assert read_json(trial / "trial.json")["subcases"] == ["GSE1"]


WHICH_OBJECT = """
@register("object")
def which_object(trial, evidence):
    seen = {"subcase": evidence.subcase, "object": str(evidence.outputs["objects/combined.h5ad"])}
    return [ScoreItem(item="object", value=1.0, rationale=json.dumps(seen))]
"""


def write_categorical(obs: h5py.Group) -> None:
    column = obs.create_group("dataset")
    column.create_dataset("categories", data=["GSE1", "GSE2", "GSE9"], dtype=h5py.string_dtype())
    column.create_dataset("codes", data=[0, 0, 1], dtype="int8")


def write_strings(obs: h5py.Group) -> None:
    obs.create_dataset("dataset", data=["GSE1", "GSE1", "GSE2"], dtype=h5py.string_dtype())


@pytest.mark.parametrize("write_column", [write_categorical, write_strings], ids=["categorical", "strings"])
def test_combined_h5ad_is_split_by_its_obs_dataset_column_without_being_copied(tmp_path, write_column):
    suite = new_suite(tmp_path)
    source = {"type": "artifacts", "path": "combined"}
    case = add_case(suite, "c1", [baseline(source=source, graders=["object"])], WHICH_OBJECT)
    combined = case / "combined" / "objects" / "combined.h5ad"
    combined.parent.mkdir(parents=True)
    with h5py.File(combined, "w") as handle:
        write_column(handle.create_group("obs"))
    (case / "reference" / "GSE1").mkdir(parents=True)
    (case / "reference" / "GSE1" / "truth.xlsx").write_bytes(b"opaque to the harness")
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    assert (record["subcases"], record["unscored_datasets"]) == (["GSE1"], ["GSE2"])
    [row] = read_scores(trial)
    assert json.loads(row["rationale"]) == {"subcase": "GSE1", "object": str(combined.resolve())}


def test_run_without_a_dataset_column_is_graded_whole_against_the_case_reference(tmp_path):
    suite, case = combined_case(tmp_path, {}, "cell_type,n\nAstrocyte,4\nMicroglia,2\n")
    (case / "reference").mkdir()
    (case / "reference" / "n_rows.txt").write_text("2")
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    [row] = read_scores(trial)
    assert (row["subcase"], row["value"]) == ("", 1.0)
    assert json.loads(row["rationale"])["reference"] == "reference"
    assert read_json(trial / "reward.json") == {"rows": 1.0}
    assert read_json(trial / "trial.json")["subcases"] == []


def test_score_regrades_every_subcase(tmp_path):
    suite, case = combined_case(tmp_path, {"GSE1": 2, "GSE2": 5})
    out = tmp_path / "out"
    assert run(suite, out) == 0
    (case / "reference" / "GSE2" / "n_rows.txt").write_text("1")
    trial = trial_dir(out, "c1", "baseline", 1)

    assert main(["score", str(trial)]) == 0

    assert read_json(trial / "reward.json") == {"GSE1/rows": 1.0, "GSE2/rows": 1.0}


def test_source_may_name_the_column_that_holds_the_dataset(tmp_path):
    suite = new_suite(tmp_path)
    source = {"type": "artifacts", "path": "combined", "split_by": "study"}
    case = add_case(suite, "c1", [baseline(source=source, graders=["object"])], WHICH_OBJECT)
    combined = case / "combined" / "objects" / "combined.h5ad"
    combined.parent.mkdir(parents=True)
    with h5py.File(combined, "w") as handle:
        obs = handle.create_group("obs")
        obs.create_dataset("study", data=["GSE1", "GSE2"], dtype=h5py.string_dtype())
        obs.create_dataset("dataset", data=["ignored", "ignored"], dtype=h5py.string_dtype())
    (case / "combined" / "tables").mkdir()
    (case / "combined" / "tables" / "counts.csv").write_text("study,n\nGSE1,4\nGSE3,1\n")
    (case / "reference" / "GSE1").mkdir(parents=True)
    (case / "reference" / "GSE1" / "truth.xlsx").write_bytes(b"opaque")
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    record = read_json(trial / "trial.json")
    assert (record["subcases"], record["unscored_datasets"]) == (["GSE1"], ["GSE2", "GSE3"])
    assert (trial / "subcases" / "GSE1" / "tables" / "counts.csv").read_text().splitlines() == ["study,n", "GSE1,4"]
    assert main(["score", str(trial)]) == 0
    assert read_json(trial / "trial.json")["subcases"] == ["GSE1"]


LIST_COLUMNS = """
@register("columns")
def columns(trial, evidence):
    return [ScoreItem(item="columns", value=1.0, rationale=json.dumps(evidence.columns))]
"""


def test_evidence_and_trial_list_the_columns_each_output_could_be_split_by(tmp_path):
    suite = new_suite(tmp_path)
    case = add_case(
        suite, "c1", [baseline(source={"type": "artifacts", "path": "run"}, graders=["columns"])], LIST_COLUMNS
    )
    run_dir = case / "run"
    (run_dir / "objects").mkdir(parents=True)
    (run_dir / "tables").mkdir()
    with h5py.File(run_dir / "objects" / "final.h5ad", "w") as handle:
        obs = handle.create_group("obs")
        for name in ("sex", "study", "pmi_hours"):
            obs.create_dataset(name, data=["a", "b"], dtype=h5py.string_dtype())
        obs.create_group("_index")
        obs.attrs["column-order"] = ["study", "sex", "pmi_hours"]
    (run_dir / "tables" / "per_sample.csv").write_text("sample,condition,age\nS01,AD,80\n")
    with gzip.open(run_dir / "tables" / "per_cell.csv.gz", "wt") as handle:
        handle.write(",label,conf\nc1,Ast,0.9\n")
    (run_dir / "report.html").write_text("<html></html>")
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    expected = {
        "objects/final.h5ad": ["study", "sex", "pmi_hours"],
        "tables/per_cell.csv.gz": ["", "label", "conf"],
        "tables/per_sample.csv": ["sample", "condition", "age"],
    }
    [row] = read_scores(trial)
    assert json.loads(row["rationale"]) == expected
    assert read_json(trial / "columns.json") == expected


def test_compressed_table_names_the_datasets_without_being_cut_down(tmp_path):
    suite, case = combined_case(tmp_path, {"GSE1": 1}, table="cell_type,n\nAstrocyte,4\n")
    with gzip.open(case / "combined" / "tables" / "per_cell.csv.gz", "wt") as handle:
        handle.write("cell,dataset\nc1,GSE1\nc2,GSE2\n")
    out = tmp_path / "out"

    assert run(suite, out) == 0

    record = read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")
    assert (record["subcases"], record["unscored_datasets"]) == (["GSE1"], ["GSE2"])
