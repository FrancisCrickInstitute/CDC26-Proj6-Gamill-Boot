"""Tests of the Pan-human Azimuth label-to-class table (contract C8).

Synthetic label paths with the class each should get under the C8 reading rule, plus coverage
checks against the package's own vocabulary. The run catalogue is used only to check that every
label the earlier run wrote is in the table (no counts are read).

Run: <mapper venv python> -B -m pytest -q decisions/label_to_class/tests
"""

import csv
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common import CLASSES, OUTSIDE, VALID, C8_COLUMNS, class_of, read_tsv  # noqa: E402

D = ROOT / "panhuman_azimuth"
TABLE = read_tsv(D / "label_to_class.tsv")
LOOKUP = {(r["level"], r["label"]): r["broad_class"] for r in TABLE}
CATALOGUE = ROOT.parents[1] / "code/nemo/azimuth_panhuman/combined/label_catalogue_by_level.csv"


def levels(path: str) -> list[str]:
    parts = path.split("|")
    return parts + [""] * (8 - len(parts))


CASES = [
    ("Neuron|Neuron of brain|Excitatory neuron|Cortical excitatory neuron|Upper-layer excitatory neuron|L2/3 excitatory neuron", "excitatory_neuron"),
    ("Neuron|Neuron of brain|Excitatory neuron|PLCH1 L4/5 excitatory neuron", "excitatory_neuron"),
    ("Neuron|Neuron of brain|Excitatory neuron", "excitatory_neuron"),
    ("Neuron|Neuron of brain|Inhibitory neuron|MGE-derived inhibitory neuron|SST inhibitory neuron", "inhibitory_neuron"),
    ("Neuron|Neuron of brain|Inhibitory neuron|Medium spiny neurons|D1 medium spiny neuron", "inhibitory_neuron"),
    ("Neuron|Neuron of brain|Inhibitory neuron|PVALB inhibitory neuron", "inhibitory_neuron"),
    # vague deep labels must not be forced into a class
    ("Neuron", OUTSIDE),
    ("Neuron|Neuron of brain", OUTSIDE),
    ("Neuron|Neuron of brain|Miscellaneous neuron|Splatter neuron", OUTSIDE),
    ("Neuron|Neuron of brain|Miscellaneous neuron|Mammillary body neuron", OUTSIDE),
    ("Glial cell", OUTSIDE),
    ("Glial cell|Glial cell of brain", OUTSIDE),
    ("Immune cell", OUTSIDE),
    ("Immune cell|Myeloid cell", OUTSIDE),
    ("Immune cell|Myeloid cell|Macrophage", OUTSIDE),
    ("Immune cell|Myeloid cell|Macrophage|Tissue resident macrophage", OUTSIDE),
    ("Immune cell|Myeloid cell|Macrophage|Cycling macrophage", OUTSIDE),
    ("Immune cell|Cycling immune cell", OUTSIDE),
    # the two traps named in the brief
    ("Glial cell|Glial cell of brain|Oligodendrocyte", "oligodendrocyte"),
    ("Glial cell|Glial cell of brain|Oligodendrocyte|Oligodendrocyte progenitor cell", "oligodendrocyte_precursor"),
    ("Immune cell|Myeloid cell|Macrophage|Tissue resident macrophage|Microglia", "microglia"),
    ("Immune cell|Myeloid cell|Macrophage|LYVE1 macrophage", "other_myeloid"),
    ("Immune cell|Myeloid cell|Macrophage|LYVE1 macrophage|Cycling LYVE1 macrophage", "other_myeloid"),
    ("Immune cell|Myeloid cell|Monocyte/DC|CD14 monocyte|MHCII high CD14 monocyte", "other_myeloid"),
    ("Immune cell|Myeloid cell|Dendritic cell|cDC|cDC2", "other_myeloid"),
    ("Glial cell|Glial cell of brain|Astrocyte|Fibrous astrocyte", "astrocyte"),
    ("Glial cell|Glial cell of brain|Astrocyte", "astrocyte"),
    ("Immune cell|Lymphoid cell|T/NK cell|T cell|CD8 T cell|Memory CD8 T cell|GZMK CD8 T cell|GZMK+IL7R+ CD8 T cell", "lymphoid"),
    ("Immune cell|Lymphoid cell", "lymphoid"),
    ("Endothelial cell|Capillary EC", "endothelial"),
    ("Endothelial cell", "endothelial"),
    ("Perivascular cell", "mural"),
    ("Perivascular cell|Pericyte|CYGB+ pericyte", "mural"),
    ("Perivascular cell|Vascular smooth muscle cell", "mural"),
    ("Fibroblast|CFD+MGP+ fibroblast|APOE+ fibroblast", "fibroblast"),
    # other-tissue leaves: no class of their own; the parent decides, or nothing does
    ("Endothelial cell|Endocardial cell", "endothelial"),
    ("Endothelial cell|Lymphatic EC", "endothelial"),
    ("Fibroblast|Myofibroblast", "fibroblast"),
    ("Immune cell|Lymphoid cell|B cell|B cell precursor|ProB cell|Cycling proB cell", "lymphoid"),
    ("Immune cell|Myeloid cell|Macrophage|Tissue resident macrophage|Alveolar macrophage", OUTSIDE),
    ("Immune cell|Myeloid cell|Osteoclast", OUTSIDE),
    ("Immune cell|Erythrocyte/Megakaryocyte|Red blood cell|Erythroblast", OUTSIDE),
    ("Immune cell|Hematopoietic precursor cell|HSC", OUTSIDE),
    ("Neuron|Neuron of retina|Amacrine cell", OUTSIDE),
    ("Glial cell|Muller glia", OUTSIDE),
    ("Glial cell|Glial cell of intestine|Cycling glial cell", OUTSIDE),
    ("Epithelial cell|Epithelial cell of lung|Multiciliated cell|CDC20B+ Multiciliated cell", OUTSIDE),
    ("Epithelial cell|Epithelial cell of eye|Ciliary body cell", OUTSIDE),
    ("Doublet like cell|Fibroblast/Granulosa doublet like cell", OUTSIDE),
    ("Unassigned", OUTSIDE),
]


@pytest.mark.parametrize("path,expected", CASES)
def test_synthetic_paths(path, expected):
    assert class_of(levels(path), LOOKUP) == expected


def test_placeholder_na_reads_as_missing():
    lv = ["Glial cell", "Glial cell of brain", "Oligodendrocyte", "NA", "NA", "NA", "NA", "NA"]
    assert class_of(lv, LOOKUP) == "oligodendrocyte"


def test_unknown_label_is_an_error_not_silently_outside():
    with pytest.raises(KeyError):
        class_of(["Neuron", "Made-up label", "", "", "", "", "", ""], LOOKUP)


def test_columns_and_values():
    assert list(TABLE[0].keys())[: len(C8_COLUMNS)] == C8_COLUMNS
    assert {r["broad_class"] for r in TABLE} <= VALID
    assert all(r["classifier"] == "panhuman_azimuth" for r in TABLE)
    assert all(r["basis"].strip() for r in TABLE)
    assert len({(r["level"], r["label"]) for r in TABLE}) == len(TABLE)


def test_whole_vocabulary_covered():
    vocab = read_tsv(D / "request" / "vocabulary_by_level.tsv")
    want = set()
    for v in vocab:
        name = v["label"].split("|")[-1]
        if name:
            want.add((f"level_{v['encoder_key']}", name))
    assert len(want) == 447
    assert want <= set(LOOKUP)


def test_every_vocabulary_path_is_classed_without_error():
    vocab = read_tsv(D / "request" / "vocabulary_by_level.tsv")
    for v in vocab:
        parts = [p for p in v["label"].split("|")]
        lv = parts + [""] * (8 - len(parts))
        assert class_of(lv, LOOKUP) in VALID


def test_class_mapped_rows_have_a_cl_term():
    for r in TABLE:
        if r["broad_class"] in CLASSES:
            assert r["cl_id"].startswith("CL:"), r["label"]


def test_every_cell_type_row_has_a_cl_term():
    # F4 compares terms; only non-cell-types may lack one
    for r in TABLE:
        if r["reason"] != "not_cell_type":
            assert r["cl_id"].startswith("CL:"), r["label"]


def test_run_catalogue_labels_are_all_in_table():
    if not CATALOGUE.exists():
        pytest.skip("run catalogue not present")
    with open(CATALOGUE, newline="") as fh:
        rows = list(csv.DictReader(fh))
    missing = []
    for r in rows:
        if r["level"].startswith("level_") and r["level"].endswith("_labels"):
            lvl = r["level"].replace("_labels", "")
            if (lvl, r["label"]) not in LOOKUP:
                missing.append((lvl, r["label"]))
        if r["level"] == "final_level_labels" and r["label"] not in {k[1] for k in LOOKUP}:
            missing.append(("final", r["label"]))
    assert not missing, missing
