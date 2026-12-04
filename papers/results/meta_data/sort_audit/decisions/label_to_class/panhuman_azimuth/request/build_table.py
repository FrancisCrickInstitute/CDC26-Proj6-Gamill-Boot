"""Build the Pan-human Azimuth label-to-class table (contract C8) from the package's own vocabulary.

Inputs (all under request/):
  vocabulary_by_level.tsv          every class of the eight level encoders (extract_vocabulary.py)
  package_files/cell_ontology_map.csv   the package's own label -> CL map
Decisions: the RULES below, one entry per subtree or label, each with its basis. Nothing here
reads any dataset's labels or counts.

Writes ../label_to_class.tsv and ../decision.tsv (identical; C8 names the first, C16 the second).

Run: <mapper venv python> -B build_table.py
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import CLASSES, OUTSIDE, C8_COLUMNS, check_cl, anchors_of, load_ontology, write_tsv  # noqa: E402

CLASSIFIER = "panhuman_azimuth"

# Reason codes (extra column `reason`):
#   class          the label denotes one of the twelve classes
#   general        a label that spans two or more of the twelve, or names no transmitter or lineage
#                  that would decide between them; mapping it would force vague calls into a class
#   other_tissue   a cell type whose name or CL definition ties it to an organ, compartment or
#                  developmental stage a sample of adult cerebral cortex does not contain
#   no_class       a cell type a brain sample can contain that is none of the twelve
#   not_cell_type  doublets, Unassigned, and the 'NA' placeholder
#
# outside_vocabulary on a deep label does not veto: under contract C8 the reader moves on to the
# label's parent. So an other-tissue leaf under a class-mapped parent (e.g. Endocardial cell under
# Endothelial cell) still gives the parent's class.

# (label, broad_class, reason, cl_id or None to keep the package's term, basis)
# A subtree rule applies to the label and every descendant unless a more specific rule overrides it.
SUBTREE = [
    # ---------------------------------------------------------------- not cell types
    ("Unassigned", OUTSIDE, "not_cell_type", "", "Package placeholder for a cell it declined to label; not a cell type."),
    ("Doublet like cell", OUTSIDE, "not_cell_type", "", "Doublet-like profile, not a cell type (package maps it to CL:0000000 'cell')."),
    # ---------------------------------------------------------------- other organs, whole lineages
    ("Adipocyte", OUTSIDE, "other_tissue", None, "Adipose cell; adult cerebral cortex contains none."),
    ("Embryonic cell", OUTSIDE, "other_tissue", None, "Embryonic/placental lineage (mesoderm, trophoblast); not present in adult brain."),
    ("Epithelial cell", OUTSIDE, "other_tissue", None,
     "Every child is an organ epithelium (adrenal, bladder, breast, eye, gingiva, intestine, kidney, liver, lung, ovary, pancreas, skin, stomach, testis, thymus) or mesothelium. "
     "None is ependyma or choroid plexus epithelium; 'Multiciliated cell' sits under lung epithelium and is defined as lung multiciliated epithelial cell (CL:1000271), so it is not ependymal."),
    ("Germ cell", OUTSIDE, "other_tissue", None, "Germline cell (oocyte, spermatocyte, primordial germ cell); not in brain."),
    ("Muscle cell", OUTSIDE, "other_tissue", None,
     "Cardiac and skeletal muscle only. Vascular smooth muscle is under 'Perivascular cell' in this model, not here."),
    # ---------------------------------------------------------------- neurons
    ("Neuron", OUTSIDE, "general", "CL:0000540",
     "Spans excitatory and inhibitory neurons (and retinal neurons). Mapping it would force a neuron of unknown transmitter into one class."),
    ("Neuron of brain", OUTSIDE, "general", "CL:0000540",
     "Spans the model's excitatory, inhibitory and miscellaneous brain neurons; names no transmitter."),
    ("Excitatory neuron", "excitatory_neuron", "class", "CL:0000679",
     "Model's excitatory branch of brain neurons; excitatory cortical neurons are glutamatergic (anchor CL:0000679). Package gives only CL:0000540 neuron."),
    ("Inhibitory neuron", "inhibitory_neuron", "class", "CL:0000617",
     "Model's inhibitory branch of brain neurons; inhibitory neurons of the forebrain are GABAergic (anchor CL:0000617). Package gives only CL:0000540 neuron."),
    ("Miscellaneous neuron", OUTSIDE, "general", "CL:0000540",
     "The model's catch-all neuron branch (rhombic-lip-derived, splatter, mammillary body); neither the name nor a CL definition fixes a transmitter."),
    ("Neuron of retina", OUTSIDE, "other_tissue", None, "Retinal neurons (amacrine, bipolar, cone, ganglion, horizontal, rod); the retina is not part of a brain sample."),
    # ---------------------------------------------------------------- glia
    ("Glial cell", OUTSIDE, "general", None, "Spans astrocytes, oligodendrocytes, precursors, enteric glia and Mueller glia."),
    ("Glial cell of brain", OUTSIDE, "general", "CL:0000125",
     "Spans astrocyte, oligodendrocyte and oligodendrocyte precursor (its children); mapping it would force an unrefined glial call into one class."),
    ("Astrocyte", "astrocyte", "class", "CL:0000127", "Brain astrocyte (package: astrocyte, brain)."),
    ("Oligodendrocyte", "oligodendrocyte", "class", "CL:0000128",
     "In the model this node is the parent of 'Oligodendrocyte progenitor cell', so a precursor's path passes through it; but C8 reads the deepest label first, so a precursor is classed by its level-4 label. "
     "A path that ends here means every deeper head chose the terminal (not the precursor), i.e. a mature oligodendrocyte call. "
     "There is no deeper label for mature oligodendrocytes, so mapping this node to outside_vocabulary would leave every mature oligodendrocyte unclassed."),
    ("Oligodendrocyte progenitor cell", "oligodendrocyte_precursor", "class", "CL:0002453", "Exact: oligodendrocyte precursor cell (package exactMatch)."),
    ("Glial cell of intestine", OUTSIDE, "other_tissue", None, "Enteric glia; not in brain."),
    ("Muller glia", OUTSIDE, "other_tissue", None, "Mueller cell (CL:0000636) is a retinal glial cell; the retina is not part of a brain sample."),
    # ---------------------------------------------------------------- vascular
    ("Endothelial cell", "endothelial", "class", "CL:0000115",
     "Endothelial cell (anchor). Multi-tissue type present in every brain sample's vessels; the label names no organ."),
    ("Endocardial cell", OUTSIDE, "other_tissue", None, "Endocardium lines the heart (CL:0002350). Parent 'Endothelial cell' still gives endothelial."),
    ("Lymphatic EC", OUTSIDE, "other_tissue", None,
     "Lymphatic endothelium (CL:0002138). The brain parenchyma and leptomeninges have no lymphatic vessels; meningeal lymphatics are in the dura, which a cortical dissection removes. Parent gives endothelial."),
    ("Fetal MHC- arterial EC", OUTSIDE, "other_tissue", None, "Defined as part of a fetus (CL:4047006); donors are adults. Parent gives endothelial."),
    ("Fetal MHC- capillary EC", OUTSIDE, "other_tissue", None, "Fetal-stage type (package: capillary endothelial cell, MHC- fetal); donors are adults. Parent gives endothelial."),
    ("Fetal MHC- venous EC", OUTSIDE, "other_tissue", None, "Defined as part of a fetus (CL:4047011); donors are adults. Parent gives endothelial."),
    ("Perivascular cell", "mural", "class", "CL:0008034",
     "In this model 'Perivascular cell' has only pericyte, vascular smooth muscle and cycling-perivascular children (macrophages and fibroblasts sit elsewhere), i.e. the mural cells of CL:0008034. "
     "The package's own term, CL:4033054 perivascular cell, is broader (it includes perivascular macrophages), so it is not used."),
    ("Pericyte", "mural", "class", "CL:0000669", "Pericyte, under mural cell (CL:0008034) in CL."),
    ("Vascular smooth muscle cell", "mural", "class", "CL:0000359",
     "Vascular smooth muscle; spec 6.2 defines mural as pericyte and smooth muscle and CL:0008034's definition names vSMCs (CL asserts no is_a link)."),
    ("Cycling perivascular cell", "mural", "class", "CL:0008034", "Cycling member of the model's mural-only perivascular branch."),
    # ---------------------------------------------------------------- fibroblast
    ("Fibroblast", "fibroblast", "class", "CL:0000057",
     "Fibroblast (anchor); the class includes perivascular and meningeal fibroblasts (VLMC, CL:4023051 is_a fibroblast). Multi-tissue type; the label names no organ."),
    ("Adipose ITLN1 fibroblast", OUTSIDE, "other_tissue", None, "Named for adipose tissue. Parent 'Fibroblast' still gives fibroblast."),
    ("Mesenchymal stromal cell", OUTSIDE, "general", None,
     "Package term CL:0008019 mesenchymal cell is a migratory precursor-like cell, not a fibroblast by definition, and stromal cells span fibroblast and mural. Parent gives fibroblast."),
    ("Myofibroblast", OUTSIDE, "general", None,
     "CL:0000186 is defined as having characteristics of both a fibroblast and a smooth muscle cell, so it spans fibroblast and mural. Parent gives fibroblast."),
    # ---------------------------------------------------------------- immune
    ("Immune cell", OUTSIDE, "general", None, "Leukocyte: spans microglia, other myeloid and lymphoid."),
    ("Cycling immune cell", OUTSIDE, "general", None, "Cycling leukocyte of unspecified lineage; spans myeloid and lymphoid."),
    ("Erythrocyte/Megakaryocyte", OUTSIDE, "no_class", None,
     "Erythroid and megakaryocyte lineage (incl. erythroblasts, platelets). Not leukocytes; none of the twelve classes covers them, and their precursors are marrow cells."),
    ("Hematopoietic precursor cell", OUTSIDE, "other_tissue", None,
     "Haematopoietic stem and progenitor cells (HSC, MPP, CLP, GMP, MEP, MkP, pre-DC); bone-marrow cells with no class among the twelve."),
    ("Lymphoid cell", "lymphoid", "class", "CL:0000542", "Lymphocyte (anchor): all its children are lymphoid."),
    ("B cell", "lymphoid", "class", None, "B cell is_a lymphocyte."),
    ("B cell precursor", OUTSIDE, "other_tissue", None,
     "Precursor B cells (pre-pro-B, pro-B, pre-B) develop in bone marrow. Parent 'B cell' still gives lymphoid."),
    ("Germinal center B cell", OUTSIDE, "other_tissue", None,
     "CL:0000844 is defined as located in germinal centres of lymph nodes. Parent 'B cell' still gives lymphoid."),
    ("T/NK cell", "lymphoid", "class", None, "T and NK cells are both lymphocytes."),
    ("Agonist T cell", OUTSIDE, "other_tissue", None,
     "Agonist-selected T cells are a thymic population (thymus atlas nomenclature). Parent 'T cell' still gives lymphoid."),
    ("Tfh cell", OUTSIDE, "other_tissue", None,
     "CL:0002038 is defined as located in follicles of secondary lymph nodes. Parent 'CD4 T cell' still gives lymphoid."),
    ("Cycling DN/DP T cell", OUTSIDE, "other_tissue", None, "Double-negative/double-positive thymocytes develop in the thymus. Parent 'T cell' gives lymphoid."),
    ("Double negative T cell", OUTSIDE, "other_tissue", None, "Package maps it to CL:0002489 double negative thymocyte, a thymus cell. Parent 'T cell' gives lymphoid."),
    ("Double positive T cell", OUTSIDE, "other_tissue", None, "CL:0000809 double-positive thymocyte, a thymus cell. Parent 'T cell' gives lymphoid."),
    ("abT (entry) cell", OUTSIDE, "other_tissue", None, "Thymic entry-stage alpha-beta T cell (thymus atlas nomenclature). Parent 'T cell' gives lymphoid."),
    ("Myeloid cell", OUTSIDE, "general", None, "Spans microglia and other myeloid cells (microglia is under this node via Macrophage)."),
    ("Cycling myeloid cell", OUTSIDE, "general", None, "Cycling myeloid cell of unspecified type; proliferating microglia fit it as well as other myeloid cells."),
    ("Dendritic cell", "other_myeloid", "class", None,
     "Dendritic cells are mononuclear phagocytes of the myeloid compartment, not microglia; present in meninges, choroid plexus and perivascular spaces. "
     "CL 2026-06-08 asserts no is_a link to myeloid leukocyte, so this rests on the class definition (myeloid cells other than microglia), not on the CL graph."),
    ("Granulocyte", "other_myeloid", "class", None, "Granulocyte is_a myeloid leukocyte; blood-borne, so present in brain vessels."),
    ("Neutrophil precursor", OUTSIDE, "other_tissue", None, "Neutrophil progenitors are bone-marrow cells. Parent 'Neutrophil' still gives other_myeloid."),
    ("Macrophage", OUTSIDE, "general", None,
     "Spans microglia (a CNS macrophage; its own label 'Microglia' is two levels deeper) and other macrophages. A path ending here was not refined to microglia or to a non-microglial type."),
    ("Cycling macrophage", OUTSIDE, "general", None, "Proliferating macrophage (CL:4033076); proliferating microglia fit it as well as other macrophages."),
    ("DIAPH3+ macrophage", OUTSIDE, "general", None,
     "Marker-defined macrophage (DIAPH3 marks proliferating cells); nothing in the name or the package's term (macrophage) excludes microglia."),
    ("LYVE1 macrophage", "other_myeloid", "class", None,
     "LYVE1 marks perivascular/border-associated macrophages, which are not microglia (microglia lack LYVE1). Perivascular macrophage is in the other_myeloid class (spec 6.2)."),
    ("M1 macrophage", "other_myeloid", "class", None,
     "Package term CL:0000863 M1 macrophage is defined as an elicited macrophage recruited into tissue in an inflammatory response, i.e. not a resident microglial cell; is_a myeloid leukocyte."),
    ("Tissue resident macrophage", OUTSIDE, "general", None,
     "Spans microglia (its child 'Microglia') and other resident macrophages (alveolar, Hofbauer, and brain border-associated macrophages)."),
    ("Alveolar macrophage", OUTSIDE, "other_tissue", None, "Lung alveolar macrophage."),
    ("Hofbauer cell", OUTSIDE, "other_tissue", None, "Placental macrophage."),
    ("Microglia", "microglia", "class", None, "Exact: microglial cell (package exactMatch)."),
    ("Monocyte", "other_myeloid", "class", None, "Monocyte is_a myeloid leukocyte; named in spec 6.2 as other myeloid."),
    ("Monocyte/DC", "other_myeloid", "class", None, "Monocyte-derived dendritic cell (CL:0011031) is_a myeloid leukocyte; children are monocytes."),
    ("Placenta CAMP+ monocyte", OUTSIDE, "other_tissue", None, "Named for placenta. Parent 'Monocyte/DC' still gives other_myeloid."),
    ("Placenta defensin+ monocyte", OUTSIDE, "other_tissue", None, "Named for placenta. Parent 'Monocyte/DC' still gives other_myeloid."),
    ("Osteoclast", OUTSIDE, "other_tissue", None, "Bone-resorbing cell of bone; not in brain (and no ancestor of it maps to a class)."),
]

# Labels that keep their parent's class but need their own basis (no change of class).
LEAF_NOTES = {
    "Amygdala excitatory neuron": "Glutamatergic by CL definition (CL:4023039 is_a glutamatergic neuron); a brain region, not another organ.",
    "Thalamic excitatory neuron": "Glutamatergic by CL definition (CL:4023068 is_a glutamatergic neuron); a brain region, not another organ.",
    "Pyramidal neuron": "Under the model's excitatory branch; pyramidal neurons of cortex, hippocampus and amygdala are glutamatergic projection neurons (CL:0000598 asserts no transmitter).",
    "Hippocampal excitatory neurons": "Under the model's excitatory branch; hippocampal principal neurons are glutamatergic. A brain region, not another organ.",
    "Medium spiny neurons": "CL:1001474: an inhibitory GABAergic projection neuron of the striatum; the inhibitory class is anchored on GABAergic neuron, not interneuron, so projection neurons are included.",
    "D1 medium spiny neuron": "Medium spiny neuron, GABAergic. The handback of the run already done notes the D1/D2 names look swapped; that does not change the class.",
    "D2 medium spiny neuron": "Medium spiny neuron, GABAergic. The handback of the run already done notes the D1/D2 names look swapped; that does not change the class.",
    "Eccentric medium spiny neuron": "CL:4030057 eccentric medium spiny neuron is_a GABAergic neuron.",
    "Midbrain-derived inhibitory neuron": "CL:4023079 is defined as a GABAergic inhibitory neuron (no is_a link asserted).",
    "Cerebellar inhibitory neuron": "Cerebellar GABAergic neurons; under the model's inhibitory branch. A brain region, not another organ.",
    "Fibrous astrocyte": "Astrocyte subtype. CL:4042008 defines fibrous astrocyte as a layer-1 neocortex cell, which may not be what the model means; the class is astrocyte either way.",
    "Protoplasmic astrocyte": "Astrocyte subtype (CL:4042007 is_a astrocyte).",
    "Plasma cell": "Plasma cell is_a lymphocyte (B lineage); found in meninges and perivascular infiltrates.",
    "Plasma cell precursor": "Plasmablast (CL:0000980) is_a lymphocyte; circulates in blood.",
    "ILC": "Innate lymphoid cell is_a lymphocyte.",
    "pDC": "Plasmacytoid DC: placed with the dendritic cells. Its lineage is debated (lymphoid and myeloid progenitors both reported); kept with its parent so the dendritic branch is classed one way.",
    "Mast cell": "Mast cell is_a myeloid leukocyte (CL definition of myeloid leukocyte names the mast cell lineage).",
    "Neutrophil": "Neutrophil is_a myeloid leukocyte; blood-borne.",
    "Cycling LYVE1 macrophage": "Cycling member of the LYVE1 (perivascular-type) macrophages; not microglia.",
    "Endothelial‑mesenchymal transition EC": "An endothelial cell in a transitional state (package: endothelial cell); names no organ.",
    "Tip EC": "Endothelial tip cell (CL:0000704) of sprouting vessels; occurs in any vascularised tissue.",
    "Cycling EC": "Cycling endothelial cell; names no organ.",
    "CXCL13 exhausted CD8 T cell": "A CD8 T-cell state; names no organ.",
    "Tissue-resident NK cell": "NK cell resident in tissue; names no organ.",
}

PRIMARY_CLASS_TERM = {c: a for c, (a, _) in CLASSES.items()}

# Reading rule for sort gates (accepted by Mrinal Joshi, 2026-11-13): a placed cell whose C8 class is
# outside_vocabulary and whose path contains one of these labels counts as on-target for a NeuN gate.
NEURON_NO_TRANSMITTER = {
    "Neuron", "Neuron of brain", "Miscellaneous neuron", "Lower rhombic lip-derived neuron",
    "Upper rhombic lip-derived neuron", "Splatter neuron", "Mammillary body neuron",
}

# The Cell Ontology term on each row stands for the label itself (F4 compares terms to decide
# same / subtype / different), so it must not be broader than the label's class. Where the package's
# own term is broader than the class anchor (it gives plain CL:0000540 'neuron' to most brain
# neurons), a better term is set here. Predicates follow SSSOM: broadMatch = the CL term is broader
# than the label; closeMatch = near-equivalent, worded differently.
TERM_OVERRIDE = {
    # label: (cl_id, predicate, why)
    "PVALB inhibitory neuron": ("CL:4023018", "skos:closeMatch", "pvalb GABAergic interneuron; package gave only 'neuron'."),
    "CXCL14 inhibitory neuron": ("CL:0000617", "skos:broadMatch", "No CL term for a CXCL14 type; GABAergic neuron. Package gave only 'neuron'."),
    "Cerebellar inhibitory neuron": ("CL:0000617", "skos:broadMatch", "Package gave only 'neuron'."),
    "PAX2 inhibitory neuron": ("CL:0000617", "skos:broadMatch", "Package gave only 'neuron'."),
    "SCGN inhibitory neuron": ("CL:0000617", "skos:broadMatch", "Package gave only 'neuron'."),
    "LYVE1 macrophage": ("CL:4042003", "skos:closeMatch",
                         "border associated macrophage, the brain's LYVE1+ macrophages; a sibling of microglia under CNS macrophage. Package gave 'macrophage', which is an ancestor of microglia and would make the two look compatible."),
    "Cycling LYVE1 macrophage": ("CL:4042003", "skos:broadMatch", "As 'LYVE1 macrophage', cycling."),
    "Fibrous astrocyte": ("CL:0000127", "skos:broadMatch",
                          "astrocyte. CL:4042008 'fibrous astrocyte' is defined as a layer-1 neocortex cell, not the classical white-matter fibrous astrocyte the label most likely means (the mapper skill's documented trap), so the package's term is not used."),
    "Protoplasmic astrocyte": ("CL:0000127", "skos:broadMatch",
                               "astrocyte. CL:4042007 'protoplasmic astrocyte' is defined by neocortex layers 2-6, a location restriction the label does not carry."),
    "CD8 T cell": ("CL:0000625", "skos:closeMatch", "CD8-positive, alpha-beta T cell; package gave only 'T cell'."),
}
# Class-mapped labels whose correct CL term is not linked to the class anchor by is_a in CL
# 2026-06-08; the term is kept and the class rests on the definition cited in the basis.
OFF_GRAPH_OK = {
    "Pyramidal neuron", "Vascular smooth muscle cell", "CREB+MT1A+ vascular smooth muscle cell",
    "Metallothionein+ smooth muscle cell", "PCP4+ vascular smooth muscle cell", "Midbrain-derived inhibitory neuron",
    "Dendritic cell", "ASDC", "cDC", "cDC1", "cDC2", "mregDC", "pDC",
}
# Predicate where a rule sets the term itself (otherwise derived from the package's match).
RULE_PRED = {
    "Neuron": "skos:exactMatch", "Neuron of brain": "skos:broadMatch", "Miscellaneous neuron": "skos:broadMatch",
    "Excitatory neuron": "skos:closeMatch", "Inhibitory neuron": "skos:closeMatch",
    "Glial cell of brain": "skos:broadMatch", "Astrocyte": "skos:exactMatch", "Oligodendrocyte": "skos:exactMatch",
    "Oligodendrocyte progenitor cell": "skos:exactMatch", "Endothelial cell": "skos:exactMatch",
    "Perivascular cell": "skos:closeMatch", "Pericyte": "skos:exactMatch", "Vascular smooth muscle cell": "skos:exactMatch",
    "Cycling perivascular cell": "skos:broadMatch", "Fibroblast": "skos:exactMatch", "Lymphoid cell": "skos:exactMatch",
}
# The package writes 'narrowMatch' where the label is narrower than its CL term; in SSSOM/SKOS that
# relation is broadMatch (object broader than subject). Translated here; the package's own value is
# kept in package_cl_match.
PKG_PRED = {"skos:exactMatch": "skos:exactMatch", "skos:narrowMatch": "skos:broadMatch", "skos:broadMatch": "skos:relatedMatch"}


def main() -> None:
    onto = load_ontology()
    vocab = list(csv.DictReader(open(HERE / "vocabulary_by_level.tsv"), delimiter="\t"))
    pkg = {r["Annotation_Label"]: r for r in csv.DictReader(open(HERE / "package_files" / "cell_ontology_map.csv"))}
    rules = {r[0]: r for r in SUBTREE}
    assert len(rules) == len(SUBTREE), "duplicate rule"

    nodes = {}  # name -> (level, path, parent)
    for v in vocab:
        lvl = int(v["encoder_key"])
        parts = v["label"].split("|")
        name = parts[-1]
        if not name:
            continue
        parent = ""
        for p in reversed(parts[:-1]):
            if p:
                parent = p
                break
        nodes[name] = (lvl, "|".join(parts), parent)

    unused = set(rules) - set(nodes)
    assert not unused, f"rules for labels not in the vocabulary: {unused}"
    unused_notes = set(LEAF_NOTES) - set(nodes)
    assert not unused_notes, f"notes for labels not in the vocabulary: {unused_notes}"

    def governing(name):
        cur = name
        while cur:
            if cur in rules:
                return rules[cur], cur
            cur = nodes[cur][2]
        raise SystemExit(f"no rule covers {name}")

    rows, problems = [], []
    for name, (lvl, path, parent) in sorted(nodes.items(), key=lambda x: (x[1][0], x[1][1])):
        (rname, bc, reason, cl_rule, basis), via = governing(name)
        p = pkg.get(name, {})
        pkg_id, pkg_label = p.get("CL_ID", ""), p.get("CL_Label", "")
        if via == name:
            cl_id = pkg_id if cl_rule is None else cl_rule
            text = basis
        else:
            # Inherits its class from the nearest ancestor with a rule; its own CL term is the package's.
            cl_id = pkg_id
            note = LEAF_NOTES.get(name)
            if bc == OUTSIDE:
                text = f"Under '{via}' ({reason}): {basis}"
            elif note:
                text = note
            else:
                text = f"Child of '{via}' in the model's tree; inherits {bc}. Name and package term ({pkg_label}) name no organ and no other class."
            if note and bc == OUTSIDE:
                text = note + " " + text
        if name in LEAF_NOTES and via == name:
            text = basis + " " + LEAF_NOTES[name]
        if cl_id in ("CL:0000000",):
            cl_id = ""
        # predicate for the term
        if name in TERM_OVERRIDE:
            cl_id, pred, why = TERM_OVERRIDE[name]
            text = f"{text} CL term: {why}"
        elif via == name and cl_rule is not None and cl_id != pkg_id:
            pred = RULE_PRED.get(name, "skos:broadMatch")
        elif via == name and name in RULE_PRED:
            pred = RULE_PRED[name]
        else:
            pred = PKG_PRED.get(p.get("CL_Match", ""), "") if cl_id else ""
        if bc in CLASSES and cl_id and name not in OFF_GRAPH_OK and bc not in anchors_of(onto, cl_id):
            # package term broader than the label's class: fall back to the class anchor
            old = cl_id
            cl_id, pred = PRIMARY_CLASS_TERM[bc], "skos:broadMatch"
            if bc == "excitatory_neuron":
                text = f"{text} CL term: glutamatergic neuron, because the package gave only {old} ({onto.terms[old].name}); the model's layer names are not BICCN projection classes, so no finer term is claimed."
            else:
                text = f"{text} CL term: the class anchor, because the package's term {old} ({onto.terms[old].name}) is broader than the class."
        if not cl_id:
            pred = "sssom:NoTermFound" if reason == "not_cell_type" else ""
        cl_label = onto.terms[cl_id].name if cl_id and cl_id in onto.terms else ""
        problems += [f"{name}: {e}" for e in check_cl(onto, cl_id, cl_label)]
        if bc in CLASSES and cl_id:
            hits = anchors_of(onto, cl_id)
            graph_ok = bc in hits
            if not graph_ok and name not in OFF_GRAPH_OK:
                problems.append(f"{name}: {cl_id} does not reach the {bc} anchor")
        else:
            graph_ok = None
        rows.append(
            {
                "classifier": CLASSIFIER,
                "level": f"level_{lvl}",
                "label": name,
                "broad_class": bc,
                "cl_id": cl_id,
                "cl_label": cl_label,
                "basis": text,
                "cl_predicate": pred,
                "reason": reason if via == name else ("class" if bc in CLASSES else reason),
                "rule_from": via,
                "level_index": lvl,
                "parent_label": parent,
                "path": path,
                "package_cl_id": pkg_id,
                "package_cl_label": pkg_label,
                "package_cl_match": p.get("CL_Match", ""),
                "cl_graph_reaches_anchor": "" if graph_ok is None else ("true" if graph_ok else "false"),
                "neuron_no_transmitter": "true" if name in NEURON_NO_TRANSMITTER else "false",
            }
        )
    # Placeholders the package writes where a path does not reach a level.
    for lvl in range(1, 9):
        rows.append(
            {
                "classifier": CLASSIFIER, "level": f"level_{lvl}", "label": "NA", "broad_class": OUTSIDE,
                "cl_id": "", "cl_label": "",
                "basis": "Placeholder the package writes when a cell's path does not reach this level; not a label. Readers that write empty instead never look it up.",
                "cl_predicate": "sssom:NoTermFound", "reason": "not_cell_type", "rule_from": "", "level_index": lvl, "parent_label": "", "path": "",
                "package_cl_id": "", "package_cl_label": "", "package_cl_match": "", "cl_graph_reaches_anchor": "",
                "neuron_no_transmitter": "false",
            }
        )
    if problems:
        raise SystemExit("CL problems:\n" + "\n".join(problems))
    header = C8_COLUMNS + [
        "cl_predicate", "reason", "rule_from", "level_index", "parent_label", "path",
        "package_cl_id", "package_cl_label", "package_cl_match", "cl_graph_reaches_anchor", "neuron_no_transmitter",
    ]
    out = HERE.parent
    write_tsv(out / "label_to_class.tsv", header, rows)
    write_tsv(out / "decision.tsv", header, rows)
    n = {}
    for r in rows:
        n[r["broad_class"]] = n.get(r["broad_class"], 0) + 1
    print(f"{len(rows)} rows ({len(nodes)} labels + 8 placeholders)")
    for k in list(CLASSES) + [OUTSIDE]:
        print(f"  {k}: {n.get(k, 0)}")
    missing = [c for c in CLASSES if c not in n]
    print("classes with no label:", missing)
    off_graph = [(r["label"], r["broad_class"], r["cl_id"]) for r in rows if r["cl_graph_reaches_anchor"] == "false"]
    print("class-mapped labels whose CL term does not reach the anchor in the CL graph:")
    for x in off_graph:
        print("  ", x)


if __name__ == "__main__":
    main()
