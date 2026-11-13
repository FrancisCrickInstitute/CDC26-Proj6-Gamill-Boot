"""Tests of the SEA-AD MTG label-to-class table (contract C8): synthetic paths and coverage."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common import CLASSES, OUTSIDE, VALID, C8_COLUMNS, class_of, read_tsv  # noqa: E402

D = ROOT / "seaad_mtg"
TABLE = read_tsv(D / "label_to_class.tsv")
LOOKUP = {(r["level"], r["label"]): r["broad_class"] for r in TABLE}
TAX = read_tsv(D / "request" / "taxonomy_sea_ad_mtg.tsv")
NN = "Non-neuronal and Non-neural"

CASES = [
    (("Neuronal: GABAergic", "Sst", "Sst_3"), "inhibitory_neuron"),
    (("Neuronal: GABAergic", "Chandelier", "Chandelier_1"), "inhibitory_neuron"),
    (("Neuronal: Glutamatergic", "L5 ET", "L5 ET_2"), "excitatory_neuron"),
    (("Neuronal: Glutamatergic", "", ""), "excitatory_neuron"),
    ((NN, "Astrocyte", "Astro_6-SEAAD"), "astrocyte"),
    ((NN, "Oligodendrocyte", "Oligo_2_1-SEAAD"), "oligodendrocyte"),
    ((NN, "OPC", "OPC_2_2-SEAAD"), "oligodendrocyte_precursor"),
    ((NN, "Endothelial", "Endo_3"), "endothelial"),
    # the rare types inside VLMC and Microglia-PVM are classed by their supertype
    ((NN, "VLMC", "VLMC_1"), "fibroblast"),
    ((NN, "VLMC", "Pericyte_1"), "mural"),
    ((NN, "VLMC", "Pericyte_2-SEAAD"), "mural"),
    ((NN, "VLMC", "SMC-SEAAD"), "mural"),
    ((NN, "Microglia-PVM", "Micro-PVM_2"), "microglia"),
    ((NN, "Microglia-PVM", "Micro-PVM_3-SEAAD"), "microglia"),
    ((NN, "Microglia-PVM", "Micro-PVM_1"), "other_myeloid"),
    ((NN, "Microglia-PVM", "Monocyte"), "other_myeloid"),
    ((NN, "Microglia-PVM", "Lymphocyte"), "lymphoid"),
    # general labels with nothing below them are not forced into a class
    ((NN, "VLMC", ""), OUTSIDE),
    ((NN, "Microglia-PVM", ""), OUTSIDE),
    ((NN, "", ""), OUTSIDE),
]


@pytest.mark.parametrize("path,expected", CASES)
def test_synthetic_paths(path, expected):
    assert class_of(list(path), LOOKUP) == expected


def test_columns_values_and_basis():
    assert list(TABLE[0].keys())[: len(C8_COLUMNS)] == C8_COLUMNS
    assert {r["broad_class"] for r in TABLE} <= VALID
    assert all(r["basis"].strip() and r["cl_id"].startswith("CL:") for r in TABLE)
    assert len({(r["level"], r["label"]) for r in TABLE}) == len(TABLE) == 3 + 24 + 139


def test_every_taxonomy_path_gets_a_class_from_its_supertype():
    for r in TAX:
        path = [r["CCN20230505_CLAS_name"], r["CCN20230505_SUBC_name"], r["CCN20230505_SUPT_name"]]
        assert class_of(path, LOOKUP) in CLASSES, path


def test_supertype_class_agrees_with_subclass_where_subclass_has_one():
    sub = {r["label"]: r["broad_class"] for r in TABLE if r["level"] == "level_2"}
    for r in TABLE:
        if r["level"] == "level_3" and sub[r["parent_label"]] in CLASSES:
            assert r["broad_class"] == sub[r["parent_label"]], r["label"]


def test_ependymal_has_no_label():
    assert "ependymal" not in {r["broad_class"] for r in TABLE}
