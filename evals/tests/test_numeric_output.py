"""The `numeric_output` grader type: data frames from `.h5ad` `obs` and ground-truth tables, cut to the subcase."""

import shutil
from pathlib import Path

import h5py
import pytest

from cdc_eval.frames import read_obs, read_table
from tests.suite_fixtures import add_case, baseline, new_suite, read_json, read_scores, run, trial_dir

COUNT_METHOD = """
from cdc_eval.graders import method


@method("count_types")
def count_types(observed, reference, label_map=None, scale=1.0):
    seen = set(observed["cell_type"])
    if label_map is not None:
        seen = {dict(zip(label_map["label"], label_map["major"]))[t] for t in seen}
    truth = set(reference["cell_type"])
    return {
        "jaccard": scale * len(seen & truth) / len(seen | truth),
        "n_cells": float(len(observed)),
        "has_label_map": float(label_map is not None),
    }
"""

COMBINED = """\
---
type: numeric_output
method: count_types
observed: {output: objects/final.obs.h5ad, obs: [cell_type]}
reference: {file: types.csv}
extra: {label_map: label_map.csv}
---
"""


def write_obs(path: Path, columns: dict[str, list]) -> None:
    """A minimal AnnData `obs`: string columns as categoricals, others as plain datasets."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with h5py.File(path, "w") as handle:
        obs = handle.create_group("obs")
        obs.attrs["column-order"] = list(columns)
        for name, values in columns.items():
            if isinstance(values[0], str):
                categories = sorted(set(values))
                group = obs.create_group(name)
                group.create_dataset("categories", data=categories, dtype=h5py.string_dtype())
                group.create_dataset("codes", data=[categories.index(v) for v in values], dtype="int8")
            else:
                obs.create_dataset(name, data=values)


def combined_case(tmp_path: Path, grader: str = COMBINED) -> tuple[Path, Path]:
    suite = new_suite(tmp_path)
    source = {"type": "artifacts", "path": "run", "split_by": "study"}
    case = add_case(suite, "c1", [baseline(source=source, graders=["types"])], COUNT_METHOD)
    (case / "graders" / "types.md").write_text(grader)
    write_obs(
        case / "run" / "objects" / "final.obs.h5ad",
        {"study": ["GSE1", "GSE1", "GSE1", "GSE2", "GSE3"], "cell_type": ["Ast", "Mic", "Mic", "Oli", "Ast"]},
    )
    for dataset, types in {"GSE1": "Astrocyte\nMicroglia\nNeuron\n", "GSE2": "Oligodendrocyte\n"}.items():
        (case / "reference" / dataset).mkdir(parents=True)
        (case / "reference" / dataset / "types.csv").write_text("cell_type\n" + types)
    (case / "reference" / "GSE1" / "label_map.csv").write_text("label,major\nAst,Astrocyte\nMic,Microglia\n")
    return suite, case


def test_h5ad_obs_is_cut_to_each_subcase_and_extra_files_reach_the_method(tmp_path):
    suite, case = combined_case(tmp_path)
    (case / "reference" / "GSE2" / "label_map.csv").write_text("label,major\nOli,Oligodendrocyte\n")
    out = tmp_path / "out"

    assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    assert read_json(trial / "trial.json")["unscored_datasets"] == ["GSE3"]
    assert read_json(trial / "reward.json") == pytest.approx(
        {
            "GSE1/types.jaccard": 2 / 3,
            "GSE1/types.n_cells": 3.0,
            "GSE1/types.has_label_map": 1.0,
            "GSE2/types.jaccard": 1.0,
            "GSE2/types.n_cells": 1.0,
            "GSE2/types.has_label_map": 1.0,
        }
    )


def test_missing_extra_file_is_passed_as_none(tmp_path):
    suite, _ = combined_case(tmp_path, COMBINED.replace("extra: {label_map: label_map.csv}\n", ""))
    out = tmp_path / "out"

    assert run(suite, out) == 0
    reward = read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json")
    assert reward["GSE2/types.has_label_map"] == 0.0
    assert reward["GSE2/types.jaccard"] == 0.0


def test_dataset_without_the_reference_file_is_reported_missing_not_an_error(tmp_path):
    suite, case = combined_case(tmp_path)
    (case / "reference" / "GSE2" / "types.csv").rename(case / "reference" / "GSE2" / "other.csv")
    out = tmp_path / "out"

    assert run(suite, out) == 0
    scores = [s for s in read_scores(trial_dir(out, "c1", "baseline", 1)) if s["subcase"] == "GSE2"]
    assert [(s["item"], s["value"], s["verdict"]) for s in scores] == [("reference", None, "missing")]


def test_subcase_placeholder_picks_a_per_dataset_object_read_whole(tmp_path):
    grader = COMBINED.replace("objects/final.obs.h5ad", '"objects/raw/{subcase}.obs.h5ad"').replace(
        "extra: {label_map: label_map.csv}\n", ""
    )
    suite, case = combined_case(tmp_path, grader)
    write_obs(case / "run" / "objects" / "raw" / "GSE2.obs.h5ad", {"cell_type": ["Oligodendrocyte"] * 4})
    out = tmp_path / "out"

    assert run(suite, out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    reward = read_json(trial / "reward.json")
    assert reward["GSE2/types.n_cells"] == 4.0 and reward["GSE2/types.jaccard"] == 1.0
    [gse1] = [s for s in read_scores(trial) if s["subcase"] == "GSE1"]
    assert (gse1["verdict"], gse1["rationale"]) == ("missing", "the run wrote no output objects/raw/GSE1.obs.h5ad")


def test_h5ad_without_obs_columns_is_a_trial_error(tmp_path):
    suite, _ = combined_case(tmp_path, COMBINED.replace(", obs: [cell_type]", ""))
    out = tmp_path / "out"

    assert run(suite, out) == 1
    assert "obs: [...]" in read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")["note"]


def test_read_obs_decodes_categoricals_strings_numbers_and_nullable_values(tmp_path):
    path = tmp_path / "x.h5ad"
    write_obs(path, {"study": ["A", "B", "A"], "n_genes": [10, 20, 30]})
    with h5py.File(path, "a") as handle:
        handle["obs"].create_dataset("sample", data=["s1", "s2", "s3"], dtype=h5py.string_dtype())
        flag = handle["obs"].create_group("kept")
        flag.create_dataset("values", data=[True, False, True])
        flag.create_dataset("mask", data=[False, False, True])
        handle["obs/study/codes"][1] = -1

    frame = read_obs(path, ["sample", "n_genes", "kept", "study"])
    assert frame[["sample", "n_genes", "kept"]].to_dict("list") == {
        "sample": ["s1", "s2", "s3"],
        "n_genes": [10, 20, 30],
        "kept": [True, False, None],
    }
    assert frame["study"].isna().tolist() == [False, True, False]
    assert read_obs(path, ["sample"], ("study", "A"))["sample"].tolist() == ["s1", "s3"]
    with pytest.raises(ValueError, match="no column 'absent'"):
        read_obs(path, ["absent"])


def test_read_table_reads_csv_tsv_and_xlsx_sheets(tmp_path):
    (tmp_path / "a.tsv").write_text("x\ty\n1\t2\n")
    assert read_table(tmp_path / "a.tsv", ["y"]).to_dict("list") == {"y": [2]}
    pandas = pytest.importorskip("pandas")
    pytest.importorskip("openpyxl")
    with pandas.ExcelWriter(tmp_path / "b.xlsx") as writer:
        pandas.DataFrame([["Table S3"], ["x"], [5]]).to_excel(writer, sheet_name="S3", index=False, header=False)
    assert read_table(tmp_path / "b.xlsx", sheet="S3", skiprows=1).to_dict("list") == {"x": [5]}
    with pytest.raises(ValueError, match="a table must be"):
        read_table(tmp_path / "c.json")


def test_observed_extra_passes_a_run_table_to_the_method(tmp_path):
    grader = COMBINED.replace("extra: {label_map: label_map.csv}", "observed_extra: {label_map: tables/labels.csv}")
    suite, case = combined_case(tmp_path, grader)
    (case / "run" / "tables").mkdir()
    (case / "run" / "tables" / "labels.csv").write_text(
        "label,major\nAst,Astrocyte\nMic,Microglia\nOli,Oligodendrocyte\n"
    )
    out = tmp_path / "out"

    assert run(suite, out) == 0
    reward = read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json")
    assert reward["GSE1/types.jaccard"] == pytest.approx(2 / 3)
    assert reward["GSE2/types.has_label_map"] == 1.0


def test_a_keyword_named_twice_is_a_harness_error(tmp_path):
    grader = COMBINED.replace("extra: {label_map: label_map.csv}", "extra: {scale: x.csv}\nparams: {scale: 2}")
    suite, _ = combined_case(tmp_path, grader)

    assert run(suite, tmp_path / "out") == 2


def test_unsplit_run_without_any_ground_truth_is_reported_missing_not_an_error(tmp_path):
    suite, case = combined_case(tmp_path)
    shutil.rmtree(case / "reference")
    write_obs(case / "run" / "objects" / "final.obs.h5ad", {"cell_type": ["Ast", "Mic"]})
    out = tmp_path / "out"

    assert run(suite, out) == 0
    scores = read_scores(trial_dir(out, "c1", "baseline", 1))
    assert [(s["item"], s["value"], s["verdict"]) for s in scores] == [("reference", None, "missing")]
