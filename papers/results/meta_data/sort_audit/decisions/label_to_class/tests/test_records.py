"""Record-level checks: decision.tsv (C16) stays byte-identical to the table readers use, and the
NeuN-gate reading rule (accepted 2026-11-13) behaves as written."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common import OUTSIDE, neun_gate_on_target, read_tsv  # noqa: E402

DEC = ROOT.parent
PAIRS = [
    (ROOT / "panhuman_azimuth", "label_to_class.tsv"),
    (ROOT / "seaad_mtg", "label_to_class.tsv"),
    (ROOT / "team_labels", "label_to_class.tsv"),
    (DEC / "author_labels", "author_labels.tsv"),
    (DEC / "training_data", "training_data.tsv"),
]


@pytest.mark.parametrize("folder,name", PAIRS, ids=[p[0].name for p in PAIRS])
def test_decision_tsv_is_byte_identical(folder, name):
    assert (folder / "decision.tsv").read_bytes() == (folder / name).read_bytes()


def _load(path, classifier=None):
    rows = [r for r in read_tsv(path) if classifier is None or r["classifier"] == classifier]
    table = {(r["level"], r["label"]): r["broad_class"] for r in rows}
    flags = {(r["level"], r["label"]): r["neuron_no_transmitter"] == "true" for r in rows}
    return rows, table, flags


AZ_ROWS, AZ, AZF = _load(ROOT / "panhuman_azimuth" / "label_to_class.tsv")


def lv(path):
    parts = path.split("|")
    return parts + [""] * (8 - len(parts))


@pytest.mark.parametrize("path,expected", [
    ("Neuron", True),
    ("Neuron|Neuron of brain", True),
    ("Neuron|Neuron of brain|Miscellaneous neuron|Splatter neuron", True),
    ("Neuron|Neuron of brain|Excitatory neuron|Cortical excitatory neuron", True),
    ("Neuron|Neuron of retina|Amacrine cell", True),  # no veto: the parent 'Neuron' decides
    ("Glial cell|Glial cell of brain", False),
    ("Glial cell|Glial cell of brain|Oligodendrocyte", False),
    ("Immune cell|Myeloid cell|Macrophage", False),
    ("Unassigned", False),
])
def test_neun_gate_azimuth(path, expected):
    assert neun_gate_on_target(lv(path), AZ, AZF) is expected


def test_flagged_labels_stay_outside_vocabulary():
    for path in (ROOT / "panhuman_azimuth" / "label_to_class.tsv", ROOT / "team_labels" / "label_to_class.tsv"):
        for r in read_tsv(path):
            if r["neuron_no_transmitter"] == "true":
                assert r["broad_class"] == OUTSIDE, r


def test_neun_gate_teams():
    _, cus, cusf = _load(ROOT / "team_labels" / "label_to_class.tsv", "team_custom")
    _, fab, fabf = _load(ROOT / "team_labels" / "label_to_class.tsv", "team_fable5.1")
    assert neun_gate_on_target(["Neuron (unresolved)", "Neuron, unresolved (study-specific)",
                                "100% GSE303823, mixed subclasses (see mmc_subclass per nucleus)"], cus, cusf)
    assert not neun_gate_on_target(["Exclude (QC)", "Doublet (neuron-glia)",
                                    "Mixed neuronal + oligodendrocyte programmes, high Scrublet score (cluster flag)"], cus, cusf)
    n = "Neuron FOXP2+/PDE10A+ (GSE303823-specific)"
    assert neun_gate_on_target(["Neuron (unresolved)", n, n], fab, fabf)
    assert not neun_gate_on_target(["Microglia", "Microglia", "Microglia"], fab, fabf)
