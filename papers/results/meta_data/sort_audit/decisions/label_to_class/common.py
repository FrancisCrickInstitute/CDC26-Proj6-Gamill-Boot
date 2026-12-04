"""Shared pieces for the label-to-class decision records (package A13).

- The twelve broad classes (contract C6) and the Cell Ontology term each is anchored to.
- A Cell Ontology loader that reuses the celltype-ontology-mapper skill's own parser
  (imported read-only from its worktree; nothing is written there).
- The contract C8 reading rule, so the tests exercise exactly what readers will do.

Run every script that imports this with the mapper worktree's interpreter and -B:
  /Users/mj/Documents/ClawBio-worktrees/celltype-ontology-mapper/.venv/bin/python -B <script>
"""

from __future__ import annotations

import csv
import hashlib
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True

MAPPER = Path("/Users/mj/Documents/ClawBio-worktrees/celltype-ontology-mapper")
CL_OBO = Path(
    os.environ.get(
        "A13_CL_OBO",
        "/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/a13/cl/cl-basic.obo",
    )
)
CL_RELEASE = "cl/releases/2026-06-08"
CL_SHA256 = "73996c6349283e7a8cbd8183367a1cb810d0077e9c291ae0c72bd31e869f8c1c"
CL_URL = "http://purl.obolibrary.org/obo/cl/releases/2026-06-08/cl-basic.obo"

OUTSIDE = "outside_vocabulary"

# Contract C6, in the order the plan gives them, with the anchor term of spec 6.2.
CLASSES = {
    "excitatory_neuron": ("CL:0000679", "glutamatergic neuron"),
    "inhibitory_neuron": ("CL:0000617", "GABAergic neuron"),
    "astrocyte": ("CL:0000127", "astrocyte"),
    "oligodendrocyte": ("CL:0000128", "oligodendrocyte"),
    "oligodendrocyte_precursor": ("CL:0002453", "oligodendrocyte precursor cell"),
    "microglia": ("CL:0000129", "microglial cell"),
    "other_myeloid": ("CL:0000766", "myeloid leukocyte"),
    "lymphoid": ("CL:0000542", "lymphocyte"),
    "endothelial": ("CL:0000115", "endothelial cell"),
    "mural": ("CL:0008034", "mural cell"),
    "fibroblast": ("CL:0000057", "fibroblast"),
    "ependymal": ("CL:0000065", "ependymal cell"),
}
VALID = set(CLASSES) | {OUTSIDE}

C8_COLUMNS = ["classifier", "level", "label", "broad_class", "cl_id", "cl_label", "basis"]


def load_ontology():
    if not CL_OBO.exists():
        raise SystemExit(f"Cell Ontology file missing: {CL_OBO} (download {CL_URL})")
    digest = hashlib.sha256(CL_OBO.read_bytes()).hexdigest()
    if digest != CL_SHA256:
        raise SystemExit(f"Cell Ontology file has sha256 {digest}, expected {CL_SHA256}")
    sys.path.insert(0, str(MAPPER))
    sys.path.insert(0, str(MAPPER / "skills" / "celltype-ontology-mapper"))
    import celltype_ontology_mapper as m  # noqa: E402

    return m.load_ontology(CL_OBO)


def anchors_of(onto, cl_id: str) -> list[str]:
    """Broad classes whose anchor term is cl_id or one of its is_a ancestors."""
    anc = set(onto.ancestors(cl_id)) | {cl_id}
    return [c for c, (a, _) in CLASSES.items() if a in anc]


def check_cl(onto, cl_id: str, cl_label: str) -> list[str]:
    """Problems with a (cl_id, cl_label) pair against the loaded release; empty list if none."""
    if not cl_id:
        return []
    t = onto.terms.get(cl_id)
    if t is None:
        return [f"{cl_id} not in {CL_RELEASE}"]
    out = []
    if t.obsolete:
        out.append(f"{cl_id} is obsolete")
    if cl_label and cl_label != t.name:
        out.append(f"{cl_id} is named '{t.name}', table says '{cl_label}'")
    return out


def class_of(levels: list[str], table: dict[tuple[str, str], str]) -> str:
    """Contract C8: most specific level first; first label mapped to one of the twelve wins.

    levels: label per level, most general first; '' (or a placeholder the table maps to
    outside_vocabulary) where the classifier gave none. table: (level, label) -> broad_class.
    A label missing from the table is an error, not a silent outside_vocabulary.
    """
    for i in range(len(levels) - 1, -1, -1):
        lab = levels[i]
        if lab == "":
            continue
        key = (f"level_{i + 1}", lab)
        if key not in table:
            raise KeyError(f"label not in table: {key}")
        if table[key] in CLASSES:
            return table[key]
    return OUTSIDE


def neun_gate_on_target(levels: list[str], table: dict[tuple[str, str], str], flags: dict[tuple[str, str], bool]) -> bool:
    """Reading rule for a NeuN gate (accepted by Mrinal Joshi, 2026-11-13).

    On-target if the C8 class is a neuronal class, or if the class is outside_vocabulary and a label on
    the path is flagged neuron_no_transmitter. The caller must already have sent unplaced cells to
    'unresolved'; this rule does not apply to them.
    """
    c = class_of(levels, table)
    if c in ("excitatory_neuron", "inhibitory_neuron"):
        return True
    if c != OUTSIDE:
        return False
    return any(flags.get((f"level_{i + 1}", lab), False) for i, lab in enumerate(levels) if lab)


def write_tsv(path: Path, header: list[str], rows: list[dict]) -> None:
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def read_tsv(path: Path) -> list[dict]:
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
