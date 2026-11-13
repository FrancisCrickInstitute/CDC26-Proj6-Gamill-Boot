"""Map the curated labels of the two teams whose seven-study objects the fast track uses.

custom (skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad): cell_class > cell_type > cell_state
    vocabulary: F1's harvest/vocab_to_class.tsv (every value present in the team's object); definitions:
    the team's curation log (custom_actions_log_lines_330-362.txt, STEP 7).
fable5.1 (fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad): cell_type_coarse > cell_type > cell_type_fine
    vocabulary and the team's own CL IDs: its annotation script fable_06c_annotate_final.py (R1, SUB, CL,
    EXC_SUB, INH_SUB), so labels the script can write but that did not occur are covered too.

Each team's three columns are written as levels of one C8 table (level_1 most general), so the C8 reader
classes a cell from its most specific label. No cell counts are used.

Writes ../label_to_class.tsv and ../decision.tsv (identical).
Run: <mapper venv python> -B build_table.py
"""

from __future__ import annotations

import ast
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LTC = HERE.parents[1]
PKG = LTC.parents[1]
sys.path.insert(0, str(LTC))
from common import CLASSES, OUTSIDE, C8_COLUMNS, anchors_of, check_cl, load_ontology, read_tsv, write_tsv  # noqa: E402

GLU, GABA = "CL:0000679", "CL:0000617"
SEAAD = {r["label"]: r for r in read_tsv(LTC / "seaad_mtg" / "label_to_class.tsv") if r["level"] == "level_2"}


def sub(name):
    """SEA-AD subclass name -> (cl_id, broad_class)."""
    r = SEAAD[name]
    return r["cl_id"], r["broad_class"]


# (cl_id, predicate, reason, basis); class follows from the term via the anchors unless reason != class
def C(cl, pred, basis, reason="class"):
    return (cl, pred, reason, basis)


# Reading rule for sort gates (accepted by Mrinal Joshi, 2026-11-13): neurons the team left without a
# transmitter count as on-target for a NeuN gate; their class stays outside_vocabulary.
NEURON_NO_TRANSMITTER = {
    ("team_custom", "Neuron (unresolved)"), ("team_custom", "Neuron, unresolved (study-specific)"),
    ("team_custom", "100% GSE303823, mixed subclasses (see mmc_subclass per nucleus)"),
    ("team_custom", "96% GSE303823, mixed subclasses (see mmc_subclass per nucleus)"),
    ("team_fable5.1", "Neuron (unresolved)"), ("team_fable5.1", "Neuron FOXP2+/PDE10A+ (GSE303823-specific)"),
}

GEN = lambda cl, basis: (cl, "skos:broadMatch", "general", basis)  # noqa: E731
NOT = lambda basis: ("", "sssom:NoTermFound", "not_cell_type", basis)  # noqa: E731

# ------------------------------------------------------------------ custom team
CUSTOM = {
    ("cell_class", "Neuron (glutamatergic)"): C(GLU, "skos:exactMatch", "Glutamatergic neurons."),
    ("cell_class", "Neuron (GABAergic)"): C(GABA, "skos:exactMatch", "GABAergic neurons."),
    ("cell_class", "Glia"): GEN("CL:0000125", "Spans astrocytes, oligodendrocytes, precursors, microglia (team class); the cell_type decides."),
    ("cell_class", "Immune"): GEN("CL:0000738", "Spans microglia, perivascular macrophages and lymphocytes; the cell_type or cell_state decides."),
    ("cell_class", "Vascular"): GEN("CL:4023072", "Spans endothelial, mural and fibroblast-like cells; the cell_type decides."),
    ("cell_class", "Neuron (unresolved)"): GEN("CL:0000540", "Neurons the team could not place as glutamatergic or GABAergic."),
    ("cell_class", "Exclude (QC)"): NOT("The team's QC exclusion class (low quality, doublets)."),
    ("cell_type", "Oligodendrocyte"): C("CL:0000128", "skos:exactMatch", "Oligodendrocyte."),
    ("cell_type", "Astrocyte"): C("CL:0000127", "skos:exactMatch", "Astrocyte."),
    ("cell_type", "OPC"): C("CL:0002453", "skos:exactMatch", "Oligodendrocyte precursor cell."),
    ("cell_type", "Endothelial"): C("CL:0000115", "skos:exactMatch", "Endothelial cell."),
    ("cell_type", "Microglia-PVM"): GEN("CL:0000878",
        "SEA-AD subclass name the team gives both to microglia (cluster 17) and to perivascular macrophages (cluster 18, F13A1/COLEC12): spans microglia and other_myeloid, "
        "so the cell_state decides. CL term: central nervous system macrophage, the parent of both."),
    ("cell_type", "Pericyte"): C("CL:0000669", "skos:exactMatch", "Pericyte (SEA-AD supertype Pericyte_1, pericyte markers); mural."),
    ("cell_type", "SMC"): C("CL:0000359", "skos:closeMatch", "Smooth muscle cell of a vascular-enriched sort (SEA-AD supertype SMC); mural (spec 6.2)."),
    ("cell_type", "VLMC"): C("CL:4023051", "skos:exactMatch", "Vascular leptomeningeal cell; fibroblast (spec 6.2)."),
    ("cell_type", "Lymphocyte (T/NK)"): C("CL:0000542", "skos:broadMatch", "T and NK cells (T-cell markers; SEA-AD supertype Lymphocyte); lymphoid."),
    ("cell_type", "Ependymal-like"): C("CL:0000065", "skos:broadMatch",
        "Ependymal/choroid-plexus marker programme (team log STEP 7, cluster 12). Choroid plexus epithelial cell is_a ependymal cell in CL, so both readings are ependymal. "
        "'-like' and GFAP/FABP7-high: could be astrocyte-like; judgement call."),
    ("cell_type", "Neuron, unresolved (study-specific)"): GEN("CL:0000540",
        "GSE303823 neurons the team could not integrate or place (mixed subclasses); no transmitter named."),
    ("cell_type", "Low-quality / mixed"): NOT("QC label: low-complexity, mixed-lineage cluster."),
    ("cell_type", "Doublet (neuron-glia)"): NOT("Doublet cluster (Scrublet flag)."),
    ("cell_type", "Doublet (astro-oligo)"): NOT("Doublet cluster (Scrublet flag)."),
}
CUSTOM_STATE = {
    "Oligodendrocyte (low depth)": C("CL:0000128", "skos:broadMatch", "Oligodendrocyte, low-depth state."),
    "Oligodendrocyte": C("CL:0000128", "skos:exactMatch", "Oligodendrocyte."),
    "Oligodendrocyte (minor, 99% GSE303823)": C("CL:0000128", "skos:broadMatch", "Oligodendrocyte, study-biased cluster."),
    "Astrocyte": C("CL:0000127", "skos:exactMatch", "Astrocyte."),
    "Microglia": C("CL:0000129", "skos:exactMatch", "Microglia (the microglial cluster of cell_type Microglia-PVM)."),
    "Perivascular macrophage (F13A1/COLEC12; 100% GSE327289)": C("CL:0000881", "skos:exactMatch",
        "Perivascular macrophage by the team's own markers (F13A1, COLEC12); other_myeloid (spec 6.2)."),
    "OPC": C("CL:0002453", "skos:exactMatch", "Oligodendrocyte precursor cell."),
    "Endothelial": C("CL:0000115", "skos:exactMatch", "Endothelial cell."),
    "Low-complexity IT neurons (mixed IT subclasses, 861 genes)": C("CL:4023008", "skos:broadMatch",
        "Intratelencephalic excitatory neurons of mixed subclass (cell_type L2/3 IT)."),
    "L2-4 IT CUX2/RORB (96% GSE263468; CellTypist MTG L4 IT)": C("CL:4023040", "skos:broadMatch",
        "IT excitatory neurons spanning L2-4 (cell_type L2/3 IT); L2/3-6 IT projecting glutamatergic neuron."),
    "L2/3 IT high-depth (7.3k genes; 97% GSE287652; possible neuron doublets)": C("CL:4030059", "skos:broadMatch",
        "L2/3 IT state the team flags as possibly neuron-neuron doublets; any doublet is of neurons, so the class is unaffected."),
    "Low complexity (851 genes), mixed lineage, MapMyCells agreement 0.24": NOT("QC state (cell_type Low-quality / mixed)."),
    "Pericyte (SEA-AD subclass VLMC, supertype Pericyte_1; markers + CellTypist pericyte)": C("CL:0000669", "skos:exactMatch", "Pericyte; mural."),
    "100% GSE303823, mixed subclasses (see mmc_subclass per nucleus)": GEN("CL:0000540", "State of 'Neuron, unresolved (study-specific)'; no transmitter named."),
    "96% GSE303823, mixed subclasses (see mmc_subclass per nucleus)": GEN("CL:0000540", "State of 'Neuron, unresolved (study-specific)'; no transmitter named."),
    "T cells (CD247/SKAP1); SEA-AD subclass Microglia-PVM, supertype Lymphocyte; 95% GSE327289": C("CL:0000084", "skos:exactMatch", "T cells (CD247, SKAP1); lymphoid."),
    "Mixed neuronal + oligodendrocyte programmes, high Scrublet score (cluster flag)": NOT("Doublet state (cell_type Doublet (neuron-glia))."),
    "Astro+oligo programmes, high Scrublet score (cluster flag)": NOT("Doublet state (cell_type Doublet (astro-oligo))."),
    "VLMC / fibroblast-like": C("CL:4023051", "skos:closeMatch", "Vascular leptomeningeal cell; fibroblast."),
    "Smooth muscle cell (SEA-AD supertype SMC; astrocyte signal mixed in; 99% GSE327289)": C("CL:0000359", "skos:closeMatch",
        "Vascular smooth muscle (team notes astrocyte signal mixed in); mural."),
    "GFAP/FABP7-high, ependymal/choroid markers; MapMyCells nearest Astrocyte (no ependymal type in MTG taxonomy); 94% GSE303823": C("CL:0000065", "skos:broadMatch",
        "State of 'Ependymal-like': ependymal/choroid markers; see that row (judgement call)."),
}
SUBCLASS_PREFIX = re.compile(r"^(L2/3 IT|L4 IT|L5 IT|L6 IT Car3|L6 IT|L5 ET|L6 CT|L6b|L5/6 NP|Lamp5 Lhx6|Lamp5|Pax6|Sncg|Vip|Sst Chodl|Sst|Pvalb|Chandelier)\b")


def main():
    onto = load_ontology()
    f1 = read_tsv(PKG / "fasttrack/harvest/vocab_to_class.tsv")
    rows, problems = [], []

    def emit(team, lvl, col, label, dec, team_cl=""):
        cl, pred, reason, basis = dec
        cl_label = onto.terms[cl].name if cl else ""
        problems.extend(f"{team} {col} {label}: {e}" for e in check_cl(onto, cl, cl_label))
        if reason == "class":
            hits = anchors_of(onto, cl)
            if cl == "CL:0000359":
                bc = "mural"
            elif set(hits) == {"microglia", "other_myeloid"}:
                bc = "microglia"
            elif len(hits) == 1:
                bc = hits[0]
            else:
                problems.append(f"{team} {col} {label}: {cl} reaches {hits}")
                bc = OUTSIDE
        else:
            bc = OUTSIDE
        rows.append({"classifier": team, "level": lvl, "label": label, "broad_class": bc, "cl_id": cl, "cl_label": cl_label,
                     "basis": basis, "column": col, "cl_predicate": pred, "reason": reason, "team_cl_id": team_cl,
                     "neuron_no_transmitter": "true" if (team, label) in NEURON_NO_TRANSMITTER else "false"})

    # custom: vocabulary from F1's harvest (values present in the team object)
    cols = {"cell_class": "level_1", "cell_type": "level_2", "cell_state": "level_3"}
    for r in f1:
        if r["source"] != "custom" or r["column"] not in cols:
            continue
        col, val = r["column"], r["value"]
        if col == "cell_state":
            dec = CUSTOM_STATE.get(val)
        else:
            dec = CUSTOM.get((col, val))
        if dec is None:
            m = SUBCLASS_PREFIX.match(val)
            if m:
                cl, bc = sub(m.group(1))
                exact = val == m.group(1)
                dec = C(cl, "skos:exactMatch" if exact else "skos:broadMatch",
                        f"SEA-AD subclass name {m.group(1)} (term as in the SEA-AD table)" + ("" if exact else "; the state text qualifies it") + ".")
        if dec is None:
            problems.append(f"custom {col} {val}: no decision")
            continue
        emit("team_custom", cols[col], col, val, dec)

    # fable5.1: vocabulary and the team's CL IDs from its own script
    src = (HERE / "fable_06c_annotate_final.py").read_text()
    tree = ast.parse(src)
    team_cl, labels = {}, set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "CL":
            team_cl = ast.literal_eval(node.value)
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ("EXC_SUB", "INH_SUB"):
            labels |= {("fine_sub", x) for x in ast.literal_eval(node.value)}
        if isinstance(node, ast.Tuple) and len(node.elts) == 3 and all(isinstance(e, (ast.Constant, ast.Name)) for e in node.elts):
            vals = []
            for e in node.elts:
                vals.append(e.value if isinstance(e, ast.Constant) else {"EXC": "Excitatory neuron", "INH": "Inhibitory neuron"}.get(e.id))
            if all(isinstance(v, str) for v in vals) and vals[2] in ("ok", "low_complexity", "stress_high", "ambient_high", "study_specific_unresolved", "doublet_or_mixed", "low_quality"):
                labels.add(("coarse", vals[0]))
                labels.add(("medium", vals[1]))
    labels |= {("fine_unassigned", "Excitatory neuron (subclass unassigned)"), ("fine_unassigned", "Inhibitory neuron (subclass unassigned)")}
    FAB = {
        "Excitatory neuron": C(GLU, "skos:exactMatch", "Excitatory neuron (team CL:0000679)."),
        "Inhibitory neuron": C(GABA, "skos:exactMatch", "Inhibitory neuron (team CL:0000617)."),
        "Neuron (unresolved)": GEN("CL:0000540", "Team's unresolved neurons (team CL:0000540 neuron); no transmitter named."),
        "Neuron FOXP2+/PDE10A+ (GSE303823-specific)": GEN("CL:0000540",
            "Study-specific neurons the team left unresolved (team CL:0000540). FOXP2 and PDE10A are striatal medium-spiny-neuron markers, so these are probably GABAergic, "
            "but the team did not say so; kept outside as the team defined it. Judgement call."),
        "Oligodendrocyte": C("CL:0000128", "skos:exactMatch", "Oligodendrocyte."),
        "OPC": C("CL:0002453", "skos:exactMatch", "Oligodendrocyte precursor cell."),
        "Oligodendrocyte precursor cell": C("CL:0002453", "skos:exactMatch", "Oligodendrocyte precursor cell."),
        "Astrocyte": C("CL:0000127", "skos:exactMatch", "Astrocyte."),
        "Astrocyte (GFAP-high)": C("CL:0000127", "skos:broadMatch", "Astrocyte, GFAP-high state."),
        "Ependymal cell": C("CL:0000065", "skos:exactMatch", "Ependymal cell."),
        "Low quality": NOT("QC class."),
        "Low quality (neuronal ambient, low genes, raised mito/stress)": NOT("QC label."),
        "Endothelial cell": C("CL:0000115", "skos:exactMatch", "Endothelial cell."),
        "Mural cell": C("CL:0008034", "skos:exactMatch", "Mural cell."),
        "Mural cell (pericyte/SMC mixed)": C("CL:0008034", "skos:exactMatch", "Pericytes and smooth muscle together: both mural."),
        "Pericyte": C("CL:0000669", "skos:exactMatch", "Pericyte."),
        "Smooth muscle cell": C("CL:0000359", "skos:closeMatch", "Team term CL:0000359 vascular associated smooth muscle cell; mural (spec 6.2)."),
        "Vascular smooth muscle cell": C("CL:0000359", "skos:exactMatch", "Vascular smooth muscle; mural."),
        "Fibroblast/VLMC": C("CL:0000057", "skos:exactMatch", "Fibroblasts with VLMC; fibroblast (spec 6.2)."),
        "Unresolved": NOT("Team's class for doublet or mixed clusters."),
        "Mixed vascular/astrocyte (doublet-enriched)": NOT("Doublet-enriched mixed cluster."),
        "Endothelial-mural doublet/mixed": NOT("Doublet or mixed."),
        "Vascular-oligodendrocyte doublet/mixed": NOT("Doublet or mixed."),
        "Endothelial-astrocyte mixed": NOT("Doublet or mixed."),
        "Ambient/mixed (oligodendrocyte-astrocyte)": NOT("Ambient or mixed."),
        "Microglia-oligodendrocyte doublet/mixed": NOT("Doublet or mixed."),
        "Microglia": C("CL:0000129", "skos:exactMatch", "Microglia."),
        "Microglia (PVM-like, CD163+/F13A1+)": GEN("CL:0000878",
            "Named microglia by the team but defined by perivascular-macrophage markers (CD163, F13A1), and kept apart from the team's 'Perivascular macrophage' subclusters: "
            "spans microglia and other_myeloid. CL term: central nervous system macrophage. Under C8 a cell with this label takes its coarse label's class (Microglia)."),
        "Perivascular macrophage": C("CL:0000881", "skos:exactMatch", "Perivascular macrophage; other_myeloid."),
        "T cell": C("CL:0000084", "skos:exactMatch", "T cell; lymphoid."),
        "T cell (T/NK not separable)": C("CL:0000542", "skos:broadMatch", "T and NK cells not separated: lymphocyte; lymphoid."),
        "Excitatory neuron (subclass unassigned)": C(GLU, "skos:exactMatch", "Excitatory neuron without a consistent MTG subclass."),
        "Inhibitory neuron (subclass unassigned)": C(GABA, "skos:exactMatch", "Inhibitory neuron without a consistent MTG subclass."),
    }
    lvl_of = {"coarse": ("level_1", "cell_type_coarse"), "medium": ("level_2", "cell_type"),
              "fine_sub": ("level_3", "cell_type_fine"), "fine_unassigned": ("level_3", "cell_type_fine")}
    # fine = medium for non-neuronal cells and for neurons the subclass step did not reach
    for kind, val in sorted(labels):
        if kind == "medium":
            labels_fine = ("level_3", "cell_type_fine")
            emit("team_fable5.1", "level_2", "cell_type", val, FAB[val], team_cl.get(val, ""))
            emit("team_fable5.1", *labels_fine, val, FAB[val], team_cl.get(val, ""))
        elif kind == "coarse":
            emit("team_fable5.1", "level_1", "cell_type_coarse", val, FAB[val], team_cl.get(val, ""))
        elif kind == "fine_sub":
            cl, bc = sub(val)
            emit("team_fable5.1", "level_3", "cell_type_fine", val,
                 C(cl, "skos:exactMatch", f"Allen MTG subclass name (CellTypist Adult_Human_MTG majority); term as in the SEA-AD table."))
        else:
            emit("team_fable5.1", "level_3", "cell_type_fine", val, FAB[val])
    # dedupe (a medium label that is also a fine label is written once per level)
    seen, out = set(), []
    for r in rows:
        k = (r["classifier"], r["level"], r["label"])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    # every fable value F1 saw must be covered
    fcol = {"cell_type_coarse": "level_1", "cell_type": "level_2", "cell_type_fine": "level_3"}
    have = {(r["classifier"], r["level"], r["label"]) for r in out}
    for r in f1:
        if r["source"] == "fable" and r["column"] in fcol and ("team_fable5.1", fcol[r["column"]], r["value"]) not in have:
            problems.append(f"fable {r['column']} {r['value']} not covered")
    if problems:
        raise SystemExit("problems:\n" + "\n".join(problems))
    header = C8_COLUMNS + ["column", "cl_predicate", "reason", "team_cl_id", "neuron_no_transmitter"]
    write_tsv(HERE.parent / "label_to_class.tsv", header, out)
    write_tsv(HERE.parent / "decision.tsv", header, out)
    from collections import Counter
    print(len(out), "rows", Counter((r["classifier"], r["column"]) for r in out))
    for r in out:
        if r["team_cl_id"] and r["team_cl_id"] != r["cl_id"]:
            print("team CL differs:", r["classifier"], r["column"], r["label"], r["team_cl_id"], "->", r["cl_id"])


if __name__ == "__main__":
    main()
