"""Tests of the team-label tables (custom and fable5.1) under the C8 reading rule."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common import CLASSES, OUTSIDE, VALID, C8_COLUMNS, class_of, read_tsv  # noqa: E402

TABLE = read_tsv(ROOT / "team_labels" / "label_to_class.tsv")
LK = {t: {(r["level"], r["label"]): r["broad_class"] for r in TABLE if r["classifier"] == t} for t in ("team_custom", "team_fable5.1")}
F1 = read_tsv(ROOT.parents[1] / "fasttrack/harvest/vocab_to_class.tsv")

CASES = [
    ("team_custom", ("Immune", "Microglia-PVM", "Perivascular macrophage (F13A1/COLEC12; 100% GSE327289)"), "other_myeloid"),
    ("team_custom", ("Immune", "Microglia-PVM", "Microglia"), "microglia"),
    ("team_custom", ("Immune", "Microglia-PVM", ""), OUTSIDE),
    ("team_custom", ("Immune", "Lymphocyte (T/NK)", "T cells (CD247/SKAP1); SEA-AD subclass Microglia-PVM, supertype Lymphocyte; 95% GSE327289"), "lymphoid"),
    ("team_custom", ("Neuron (glutamatergic)", "L2/3 IT", "L2/3 IT (sample-biased: GSE263468 10x v3 / GSE284141)"), "excitatory_neuron"),
    ("team_custom", ("Neuron (GABAergic)", "Chandelier", "Chandelier"), "inhibitory_neuron"),
    ("team_custom", ("Neuron (unresolved)", "Neuron, unresolved (study-specific)", "100% GSE303823, mixed subclasses (see mmc_subclass per nucleus)"), OUTSIDE),
    ("team_custom", ("Vascular", "VLMC", "VLMC / fibroblast-like"), "fibroblast"),
    ("team_custom", ("Vascular", "SMC", "Smooth muscle cell (SEA-AD supertype SMC; astrocyte signal mixed in; 99% GSE327289)"), "mural"),
    ("team_custom", ("Exclude (QC)", "Doublet (astro-oligo)", "Astro+oligo programmes, high Scrublet score (cluster flag)"), OUTSIDE),
    ("team_fable5.1", ("Microglia", "Microglia (PVM-like, CD163+/F13A1+)", "Microglia (PVM-like, CD163+/F13A1+)"), "microglia"),
    ("team_fable5.1", ("Perivascular macrophage", "Perivascular macrophage", "Perivascular macrophage"), "other_myeloid"),
    ("team_fable5.1", ("Neuron (unresolved)", "Neuron FOXP2+/PDE10A+ (GSE303823-specific)", "Neuron FOXP2+/PDE10A+ (GSE303823-specific)"), OUTSIDE),
    ("team_fable5.1", ("Inhibitory neuron", "Inhibitory neuron", "Sst Chodl"), "inhibitory_neuron"),
    ("team_fable5.1", ("Excitatory neuron", "Excitatory neuron", "Excitatory neuron (subclass unassigned)"), "excitatory_neuron"),
    ("team_fable5.1", ("Mural cell", "Mural cell (pericyte/SMC mixed)", "Mural cell (pericyte/SMC mixed)"), "mural"),
    ("team_fable5.1", ("T cell", "T cell (T/NK not separable)", "T cell (T/NK not separable)"), "lymphoid"),
    ("team_fable5.1", ("Unresolved", "Endothelial-mural doublet/mixed", "Endothelial-mural doublet/mixed"), OUTSIDE),
    ("team_fable5.1", ("Ependymal cell", "Ependymal cell", "Ependymal cell"), "ependymal"),
]


@pytest.mark.parametrize("team,path,expected", CASES)
def test_paths(team, path, expected):
    assert class_of(list(path), LK[team]) == expected


def test_columns_values():
    assert list(TABLE[0].keys())[: len(C8_COLUMNS)] == C8_COLUMNS
    assert {r["broad_class"] for r in TABLE} <= VALID
    for r in TABLE:
        assert r["basis"].strip()
        if r["reason"] != "not_cell_type":
            assert r["cl_id"].startswith("CL:"), r


def test_every_f1_team_value_covered():
    cols = {("custom", "cell_class"): ("team_custom", "level_1"), ("custom", "cell_type"): ("team_custom", "level_2"),
            ("custom", "cell_state"): ("team_custom", "level_3"), ("fable", "cell_type_coarse"): ("team_fable5.1", "level_1"),
            ("fable", "cell_type"): ("team_fable5.1", "level_2"), ("fable", "cell_type_fine"): ("team_fable5.1", "level_3")}
    for r in F1:
        k = cols.get((r["source"], r["column"]))
        if k:
            assert (k[1], r["value"]) in LK[k[0]], r
