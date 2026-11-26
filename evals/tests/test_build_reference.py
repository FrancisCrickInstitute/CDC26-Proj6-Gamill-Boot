"""The paper-numeric reference builder keeps the files written by hand beside the ones it writes."""

import importlib.util
from pathlib import Path

import pytest

pd = pytest.importorskip("pandas")
pytest.importorskip("openpyxl")

TOOL = Path(__file__).parents[1] / "suites" / "paper-numeric" / "tools" / "build_reference.py"


@pytest.fixture(scope="module")
def br():
    spec = importlib.util.spec_from_file_location("build_reference", TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dataset(br, labels: dict[str, str]):
    ds = br.Dataset("GSE1", "Test")
    ds.add("composition_total.csv", pd.DataFrame({"cell_type": ["Astro", "Micro"], "n_cells": [1, 2]}))
    ds.labels(labels)
    return ds


def test_rerun_keeps_agent_rows_and_sample_map_and_drops_stale_tables(tmp_path, br):
    out = tmp_path / "GSE1"
    out.mkdir()
    (out / "label_map.csv").write_text("side,label,major_class\npaper,Old,Astrocyte\nagent,Ast,Astrocyte\n")
    (out / "sample_map.csv").write_text("agent_sample,paper_sample\nS1,1\n")
    (out / "markers.csv").write_text("cell_type,gene,rank\n")

    dataset(br, {"Astro": "Astrocyte", "Micro": "Microglia"}).write(tmp_path)

    label_map = pd.read_csv(out / "label_map.csv")
    assert set(zip(label_map["side"], label_map["label"])) == {("paper", "Astro"), ("paper", "Micro"), ("agent", "Ast")}
    assert (out / "sample_map.csv").is_file()
    assert not (out / "markers.csv").exists()


def test_a_failed_check_changes_nothing(tmp_path, br):
    out = tmp_path / "GSE1"
    out.mkdir()
    (out / "composition_total.csv").write_text("kept\n")

    with pytest.raises(ValueError, match="without a major class"):
        dataset(br, {"Astro": "Astrocyte"}).write(tmp_path)

    assert (out / "composition_total.csv").read_text() == "kept\n"
