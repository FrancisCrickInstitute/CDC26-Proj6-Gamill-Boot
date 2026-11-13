"""Tests of the authors' label table: coverage of every author-label value, columns, and key decisions."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common import CLASSES, OUTSIDE, VALID, read_tsv  # noqa: E402

D = ROOT.parent / "author_labels"
TABLE = read_tsv(D / "author_labels.tsv")
KEY = {(r["accession"], r["column"], r["author_label"]): r for r in TABLE}
VALUES = read_tsv(D / "request" / "author_label_values_A14_provisional.tsv")


def test_required_columns_first():
    assert list(TABLE[0].keys())[:6] == ["accession", "author_label", "broad_class", "cl_id", "cl_label", "basis"]


def test_every_author_label_value_is_mapped():
    for v in VALUES:
        if v["is_author_label"] == "true" or v["kind"] == "cell_type":
            assert (v["accession"], v["column"], v["value"]) in KEY, v


def test_gse284141_and_gse287652_clusters_covered():
    for v in VALUES:
        if v["accession"] in ("GSE284141", "GSE287652") and v["column"] == "seurat_clusters":
            assert (v["accession"], v["column"], v["value"]) in KEY, v


def test_values_and_basis():
    assert {r["broad_class"] for r in TABLE} <= VALID
    for r in TABLE:
        assert r["basis"].strip()
        if r["broad_class"] in CLASSES:
            assert r["cl_id"].startswith("CL:")


def test_key_decisions():
    c = lambda a, col, v: KEY[(a, col, v)]["broad_class"]  # noqa: E731
    assert c("GSE263468", "author_annotation", "VLMC") == "fibroblast"
    assert c("GSE263468", "author_annotation", "Pericytes") == "mural"
    assert c("GSE263468", "Major_celltypes", "Vascular") == OUTSIDE
    assert c("GSE327289", "CellTypeFinalAll", "PVM") == "other_myeloid"
    assert c("GSE327289", "CellTypeFinalAll", "SMC") == "mural"
    assert c("GSE327289", "CellTypeFinalAll", "Unknown") == OUTSIDE
    assert c("GSE327289", "MajorCellType", "Immune") == OUTSIDE
    assert c("GSE138852", "oupSample.cellType", "neuron") == OUTSIDE
    assert c("GSE138852", "oupSample.cellType", "doublet") == OUTSIDE
    assert c("GSE303823", "cell.type", "Ependymal cell") == "ependymal"
    assert c("GSE303823", "cell.type", "Inhibitory neuron") == "inhibitory_neuron"
    assert c("GSE287652", "seurat_clusters", "0") == OUTSIDE
    assert c("GSE284141", "seurat_clusters", "") == OUTSIDE
    assert c("GSE263468", "author_annotation", "Microglia-Reactive-CD163") == "microglia"


def test_gse284141_numbers_follow_names():
    names = {r["author_label"]: r for r in TABLE if r["accession"] == "GSE284141" and r["column"] == "cluster_name"}
    for r in TABLE:
        if r["accession"] == "GSE284141" and r["column"] == "seurat_clusters" and r["author_label"]:
            nm = r["basis"].split("published cluster '")[1].split("'")[0]
            assert r["broad_class"] == names[nm]["broad_class"] and r["cl_id"] == names[nm]["cl_id"]
