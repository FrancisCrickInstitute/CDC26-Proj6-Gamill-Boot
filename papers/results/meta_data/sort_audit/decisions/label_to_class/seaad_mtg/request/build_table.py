"""Build the SEA-AD MTG taxonomy label-to-class table (contract C8) from the taxonomy itself.

Input: taxonomy_sea_ad_mtg.tsv (3 classes, 24 subclasses, 139 supertypes, CCN20230505), read from
precomputed_stats.20231120.sea_ad.MTG.h5 by agent F2's precheck job and checked here against the
Allen Institute's published supertype table (published_supertype_page.html; identical).
No dataset labels or counts are read.

Writes ../label_to_class.tsv and ../decision.tsv (identical).
Run: <mapper venv python> -B build_table.py
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import CLASSES, OUTSIDE, C8_COLUMNS, check_cl, anchors_of, load_ontology, write_tsv  # noqa: E402

CLASSIFIER = "mapmycells_seaad_mtg"
LEVELS = {"CLAS": ("level_1", "class"), "SUBC": ("level_2", "subclass"), "SUPT": ("level_3", "supertype")}

# ---------------------------------------------------------------- class level
CLASS_RULES = {
    "Neuronal: GABAergic": ("inhibitory_neuron", "class", "CL:0000617", "skos:exactMatch",
                            "Taxonomy class of GABAergic neurons; the inhibitory class is anchored on GABAergic neuron (CL:0000617)."),
    "Neuronal: Glutamatergic": ("excitatory_neuron", "class", "CL:0000679", "skos:exactMatch",
                                "Taxonomy class of glutamatergic neurons; anchor CL:0000679."),
    "Non-neuronal and Non-neural": (OUTSIDE, "general", "CL:0000000", "skos:broadMatch",
                                    "Every non-neuronal cell (glia, vascular, immune): spans nine of the twelve classes. No narrower CL term covers it, so the row carries the root term 'cell'."),
}

# ---------------------------------------------------------------- subclass level
# (broad_class, reason, cl_id, predicate, basis)
SUBCLASS_RULES = {
    "Lamp5 Lhx6": ("inhibitory_neuron", "class", "CL:4042013", "skos:exactMatch", "Lamp5 Lhx6 neuron (is_a lamp5 GABAergic interneuron)."),
    "Lamp5": ("inhibitory_neuron", "class", "CL:4023011", "skos:exactMatch", "lamp5 GABAergic interneuron."),
    "Pax6": ("inhibitory_neuron", "class", "CL:4042032", "skos:exactMatch", "PAX6 GABAergic interneuron."),
    "Sncg": ("inhibitory_neuron", "class", "CL:4023015", "skos:exactMatch", "sncg GABAergic interneuron."),
    "Vip": ("inhibitory_neuron", "class", "CL:4023016", "skos:exactMatch", "VIP GABAergic interneuron."),
    "Sst Chodl": ("inhibitory_neuron", "class", "CL:4023121", "skos:exactMatch", "sst chodl GABAergic interneuron."),
    "Sst": ("inhibitory_neuron", "class", "CL:4023017", "skos:exactMatch", "sst GABAergic interneuron."),
    "Pvalb": ("inhibitory_neuron", "class", "CL:4023018", "skos:exactMatch", "pvalb GABAergic interneuron."),
    "Chandelier": ("inhibitory_neuron", "class", "CL:4023036", "skos:closeMatch", "pvalb chandelier GABAergic interneuron (the taxonomy's Chandelier subclass)."),
    "L2/3 IT": ("excitatory_neuron", "class", "CL:4030059", "skos:exactMatch", "L2/3 intratelencephalic projecting glutamatergic neuron."),
    "L4 IT": ("excitatory_neuron", "class", "CL:4030063", "skos:exactMatch", "L4 intratelencephalic projecting glutamatergic neuron."),
    "L5 IT": ("excitatory_neuron", "class", "CL:4030064", "skos:exactMatch", "L5 intratelencephalic projecting glutamatergic neuron."),
    "L6 IT": ("excitatory_neuron", "class", "CL:4030065", "skos:exactMatch", "L6 intratelencephalic projecting glutamatergic neuron."),
    "L6 IT Car3": ("excitatory_neuron", "class", "CL:4030068", "skos:exactMatch", "L6 intratelencephalic projecting Car3 glutamatergic neuron."),
    "L5 ET": ("excitatory_neuron", "class", "CL:4023041", "skos:exactMatch", "L5 extratelencephalic projecting glutamatergic cortical neuron."),
    "L6 CT": ("excitatory_neuron", "class", "CL:4023042", "skos:exactMatch", "L6 corticothalamic-projecting glutamatergic cortical neuron."),
    "L6b": ("excitatory_neuron", "class", "CL:4023038", "skos:exactMatch", "L6b glutamatergic cortical neuron."),
    "L5/6 NP": ("excitatory_neuron", "class", "CL:4030067", "skos:exactMatch", "L5/6 near-projecting glutamatergic neuron."),
    "Astrocyte": ("astrocyte", "class", "CL:0000127", "skos:exactMatch", "Astrocyte. The species- and region-neutral term is used; the subclass covers grey and white matter astrocytes."),
    "OPC": ("oligodendrocyte_precursor", "class", "CL:0002453", "skos:exactMatch", "Oligodendrocyte precursor cell."),
    "Oligodendrocyte": ("oligodendrocyte", "class", "CL:0000128", "skos:exactMatch", "Oligodendrocyte. In this taxonomy precursors are a separate subclass (OPC), so this label does not span the two."),
    "Endothelial": ("endothelial", "class", "CL:0000115", "skos:exactMatch", "Endothelial cell; its three supertypes are all endothelial."),
    "VLMC": (OUTSIDE, "general", "CL:4023051", "skos:relatedMatch",
             "Named after vascular leptomeningeal cells, but in this taxonomy it holds four supertypes of two classes: VLMC_1 (fibroblast) and Pericyte_1, Pericyte_2-SEAAD, SMC-SEAAD (mural). "
             "So it spans fibroblast and mural; a cell is classed by its supertype. The CL term is the name's (VLMC) and is marked relatedMatch: do not read it as equivalent to, or broader than, this subclass."),
    "Microglia-PVM": (OUTSIDE, "general", "CL:0000738", "skos:broadMatch",
                      "Holds microglia, perivascular macrophages, monocytes (supertype Monocyte) and lymphocytes (supertype Lymphocyte): spans microglia, other_myeloid and lymphoid. "
                      "A cell is classed by its supertype. CL term: leukocyte, the narrowest term covering all four."),
}

# ---------------------------------------------------------------- supertype level
# Default: the supertype takes its subclass's class and CL term (broadMatch: the supertype is finer).
SUPERTYPE_RULES = {
    "VLMC_1": ("fibroblast", "class", "CL:4023051", "skos:closeMatch",
               "Vascular leptomeningeal cell (CL:4023051 is_a mesothelial fibroblast of the leptomeninx, under fibroblast); spec 6.2 puts VLMC in fibroblast."),
    "Pericyte_1": ("mural", "class", "CL:0000669", "skos:broadMatch", "Pericyte, a mural cell (CL:0008034 is defined as pericytes and vascular smooth muscle)."),
    "Pericyte_2-SEAAD": ("mural", "class", "CL:0000669", "skos:broadMatch",
                         "Pericyte (an SEA-AD-specific supertype added to the reference taxonomy); mural."),
    "SMC-SEAAD": ("mural", "class", "CL:0000359", "skos:closeMatch",
                  "Smooth muscle cell of the vasculature (SEA-AD-specific supertype); spec 6.2 defines mural as pericyte and smooth muscle."),
    "Monocyte": ("other_myeloid", "class", "CL:0000576", "skos:exactMatch", "Monocyte is_a myeloid leukocyte; spec 6.2 names monocytes as other myeloid."),
    "Lymphocyte": ("lymphoid", "class", "CL:0000542", "skos:exactMatch", "Lymphocyte (anchor of lymphoid)."),
    "Micro-PVM_1": ("other_myeloid", "class", "CL:0000881", "skos:closeMatch",
                    "Described in a published analysis of this taxonomy as the rare F13A1+ state (0.43 per mille of the reference; Genome Biology 2025, doi:10.1186/s13059-025-03638-y). "
                    "F13A1, with CD163 and MRC1, marks perivascular/border-associated macrophages, not microglia; perivascular macrophage is in other_myeloid (spec 6.2). "
                    "Contrary evidence: the HuBMAP ASCT+B brain table maps Micro-PVM_1 to microglial cell. Judgement call."),
    "Micro-PVM_2": ("microglia", "class", "CL:0000129", "skos:broadMatch",
                    "A microglial supertype (the taxonomy's main microglia). The taxonomy does not separate perivascular macrophages from microglia except as in Micro-PVM_1, so any PVM placed here is counted as microglia."),
    "Micro-PVM_2_1-SEAAD": ("microglia", "class", "CL:0000129", "skos:broadMatch", "SEA-AD-specific microglial state split from Micro-PVM_2."),
    "Micro-PVM_2_3-SEAAD": ("microglia", "class", "CL:0000129", "skos:broadMatch", "SEA-AD-specific microglial state split from Micro-PVM_2."),
    "Micro-PVM_3-SEAAD": ("microglia", "class", "CL:0000129", "skos:broadMatch",
                          "SEA-AD-specific disease-associated microglial state (the published DAM-enriched supertype)."),
    "Micro-PVM_4-SEAAD": ("microglia", "class", "CL:0000129", "skos:broadMatch",
                          "SEA-AD-specific rare antigen-presenting microglial state; nothing published places it outside microglia."),
}


def main() -> None:
    onto = load_ontology()
    tax = list(csv.DictReader(open(HERE / "taxonomy_sea_ad_mtg.tsv"), delimiter="\t"))
    assert len(tax) == 139

    # check against the Allen Institute's published table
    h = (HERE / "published_supertype_page.html").read_text()
    cells = [re.sub("<[^>]+>", "", c).replace("[-]", "").strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", h, flags=re.S)]
    pub = {tuple(cells[i:i + 3]) for i in range(0, len(cells), 4)}
    ref = {(r["CCN20230505_CLAS_name"], r["CCN20230505_SUBC_name"], r["CCN20230505_SUPT_name"]) for r in tax}
    assert pub == ref, "reference taxonomy differs from the published table"

    nodes = {}  # (lvl, name) -> dict
    for r in tax:
        chain = []
        for key in ("CLAS", "SUBC", "SUPT"):
            name, nid = r[f"CCN20230505_{key}_name"], r[f"CCN20230505_{key}_label"]
            lvl, lname = LEVELS[key]
            parent = chain[-1] if chain else ""
            k = (lvl, name)
            if k in nodes:
                assert nodes[k]["parent_label"] == parent and nodes[k]["node_id"] == nid
            else:
                nodes[k] = {"level": lvl, "level_name": lname, "label": name, "node_id": nid, "parent_label": parent}
            chain.append(name)
    names = [k[1] for k in nodes]
    assert len(names) == len(set(names)), "a name occurs at two levels"
    assert {k[1] for k in nodes if k[0] == "level_1"} == set(CLASS_RULES)
    assert {k[1] for k in nodes if k[0] == "level_2"} == set(SUBCLASS_RULES)
    assert set(SUPERTYPE_RULES) <= {k[1] for k in nodes if k[0] == "level_3"}

    rows, problems = [], []
    for k, n in sorted(nodes.items(), key=lambda x: (x[0][0], x[1]["node_id"])):
        lvl, name = k
        if lvl == "level_1":
            bc, reason, cl_id, pred, basis = CLASS_RULES[name]
        elif lvl == "level_2":
            bc, reason, cl_id, pred, basis = SUBCLASS_RULES[name]
        elif name in SUPERTYPE_RULES:
            bc, reason, cl_id, pred, basis = SUPERTYPE_RULES[name]
        else:
            sbc, sreason, scl, _, _ = SUBCLASS_RULES[n["parent_label"]]
            assert sbc in CLASSES, f"supertype {name} under a general subclass needs its own rule"
            bc, reason, cl_id, pred = sbc, "class", scl, "skos:broadMatch"
            basis = f"Supertype of subclass '{n['parent_label']}', which is {sbc}; the supertype is a finer division of it."
        cl_label = onto.terms[cl_id].name
        problems += [f"{name}: {e}" for e in check_cl(onto, cl_id, cl_label)]
        graph = ""
        if bc in CLASSES:
            graph = "true" if bc in anchors_of(onto, cl_id) else "false"
        rows.append({
            "classifier": CLASSIFIER, "level": lvl, "label": name, "broad_class": bc,
            "cl_id": cl_id, "cl_label": cl_label, "basis": basis, "cl_predicate": pred, "reason": reason,
            "level_name": n["level_name"], "node_id": n["node_id"], "parent_label": n["parent_label"],
            "cl_graph_reaches_anchor": graph,
        })
    if problems:
        raise SystemExit("CL problems:\n" + "\n".join(problems))
    header = C8_COLUMNS + ["cl_predicate", "reason", "level_name", "node_id", "parent_label", "cl_graph_reaches_anchor"]
    write_tsv(HERE.parent / "label_to_class.tsv", header, rows)
    write_tsv(HERE.parent / "decision.tsv", header, rows)
    cnt = {}
    for r in rows:
        cnt[(r["level_name"], r["broad_class"])] = cnt.get((r["level_name"], r["broad_class"]), 0) + 1
    print(f"{len(rows)} rows")
    for key in sorted(cnt):
        print("  ", key, cnt[key])
    supt = {r["broad_class"] for r in rows if r["level"] == "level_3"}
    subc = {r["broad_class"] for r in rows if r["level"] == "level_2"}
    print("classes with no label at any level:", [c for c in CLASSES if c not in supt | subc])
    print("classes with no subclass of their own:", [c for c in CLASSES if c not in subc])
    print("off-graph:", [(r["label"], r["cl_id"]) for r in rows if r["cl_graph_reaches_anchor"] == "false"])


if __name__ == "__main__":
    main()
