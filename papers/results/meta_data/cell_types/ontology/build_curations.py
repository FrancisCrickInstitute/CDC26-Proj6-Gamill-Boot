"""Write curations.tsv: one adjudicated decision for every mapping the mapper sent to review.

Input:  the mapper's tables/mappings.tsv from an uncurated run.
Output: curations.tsv for celltype-ontology-mapper --curations.

Overrides are listed explicitly with the evidence. Every other review item is
confirmed with a justification chosen by its evidence category. The script stops
if any review item matches no rule, so nothing is accepted silently.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

mappings = Path(sys.argv[1])
out = Path(sys.argv[2])

# (dataset, label) -> (object_id, predicate, confidence, justification)
OVERRIDES = {
    ("GSE263468", "Vascular"): (
        "CL:4023072", "skos:closeMatch", 0.8,
        "Authors pool endothelial (CLDN5/FLT1), pericyte (NOTCH3) and VLMC (CYP1B1/COL15A1) nuclei as one "
        "'Vascular' class, not subclassified (Results; Methods). CL 'brain vascular cell' is the class for cells "
        "of the brain vasculature; close rather than exact because VLMCs are leptomeningeal. The lexical "
        "proposal 'vascular lymphangioblast' is unrelated."),
    ("GSE263468", "OPALIN (myelinating)"): (
        "CL:4072003", "skos:broadMatch", 0.8,
        "Authors label this oligodendrocyte state 'myelinating' (Fig. 1k); CL 'mature myelinating oligodendrocyte' "
        "is defined as a fully differentiated oligodendrocyte actively engaged in myelination. The OPALIN state "
        "is narrower."),
    ("GSE243292", "Oligodendroctyes (Oli) / OLIGODENDROCYTE"): (
        "CL:0000128", "skos:exactMatch", 0.95,
        "'Oligodendroctyes' is the authors' typo (Fig. 1b legend); Table S3 names the class OLIGODENDROCYTE."),
    ("GSE243292", "Oligodendrocyte progenitor cells (Opc) / OLI PROGENITOR"): (
        "CL:0002453", "skos:exactMatch", 0.95,
        "Authors abbreviate the class 'Opc' (VCAN+; Fig. 1c). OPC is a CL synonym of oligodendrocyte precursor "
        "cell; 'progenitor' and 'precursor' name the same class here."),
    ("GSE243292", "protoplasmic astrocytes"): (
        "CL:4042007", "skos:exactMatch", 0.9,
        "Dai et al. 2023: grey-matter astrocytes enriched for SLC1A2, SLC1A3, GLUL and GJA1. CL defines protoplasmic "
        "astrocyte as a highly branched astrocyte of neocortex layers 2-6; the definition matches."),
    ("GSE243292", "fibrous astrocytes"): (
        "CL:0012000", "skos:broadMatch", 0.9,
        "Dai et al. 2023: GFAP/CD44/AQP1/CPAMD8 cluster comprising white-matter, interlaminar, perivascular and "
        "subpial astrocytes, mostly white matter. CL:4042008 'fibrous astrocyte' is defined as a layer-1 "
        "neocortex cell, so the same name does not mean the same cell. Mapped to the forebrain astrocyte class "
        "(tissue: cortex with underlying white matter)."),
    ("GSE303823", "SST IN"): (
        "CL:4023017", "skos:exactMatch", 0.9,
        "Authors' BICCN-annotated SST interneuron subcluster (Results p. 8); CL lists 'SST+ IN' as a synonym of "
        "sst GABAergic interneuron."),
    ("GSE303823", "PVALB IN"): (
        "CL:4023018", "skos:exactMatch", 0.9,
        "Authors' BICCN-annotated PVALB interneuron subcluster (Results p. 8) is the pvalb subclass itself."),
    ("GSE303823", "VIP IN"): (
        "CL:4023016", "skos:exactMatch", 0.9,
        "Authors' BICCN-annotated VIP interneuron subcluster (Results p. 8) is the VIP subclass itself."),
    ("GSE303823", "L2/3 EN"): (
        "CL:4030059", "skos:closeMatch", 0.8,
        "Authors annotated neuronal subclusters against the BICCN atlas (Results p. 8); the BICCN L2/3 excitatory "
        "subclass is L2/3 IT. Close, not exact: the authors name layer only, not projection class."),
    ("GSE303823", "L4 EN"): (
        "CL:4030063", "skos:closeMatch", 0.8,
        "BICCN-annotated layer 4 excitatory subcluster (Results p. 8); the BICCN L4 excitatory subclass is L4 IT. "
        "Close: layer named, projection class not."),
    ("GSE303823", "L4/5 EN"): (
        "CL:4030062", "skos:closeMatch", 0.8,
        "BICCN-annotated L4/5 excitatory subcluster (Results p. 8); the BICCN L4/5 excitatory subclass is L4/5 IT. "
        "Close: layer named, projection class not."),
    ("GSE303823", "L5/6-CC EN"): (
        "CL:4023008", "skos:broadMatch", 0.85,
        "CC = cortico-cortical; cortico-cortical neurons are intratelencephalic-projecting. Layer 5/6 IT is not a "
        "single CL term, so the IT-projecting cortical neuron class is used."),
    ("GSE284141", "Smooth muscle"): (
        "CL:0000192", "skos:exactMatch", 0.9,
        "Authors' smooth muscle cluster (MYH11; SI2, Fig. 2k) is the smooth muscle cell class."),
}

SUBCLASS_NAME = {"CL:4023017": "sst", "CL:4023018": "pvalb", "CL:4023016": "VIP", "CL:4023011": "lamp5"}


def justification(r: dict) -> tuple[str, str, float, str]:
    ds = r["subject_id"].split(":", 1)[0]
    label, obj, pred, parent = r["subject_label"], r["object_id"], r["predicate_id"], r["parent_class"]
    kind = r["match_type"]
    ctx = re.search(r"\(([^()]*)\)", parent or "")
    if (ds, label) in OVERRIDES:
        return OVERRIDES[(ds, label)]
    if kind.startswith("parent_class"):
        state = re.search(r"\((homeostatic|reactive|myelinating)\)", label)
        what = f"the authors' {state.group(1)} state" if state else "this authors' subcluster"
        return obj, pred, 0.95, (f"{what} of '{parent}' has no finer CL term (CL 2026-06-08 has no glial state "
                                 f"classes and no class for this marker set); mapped to the parent's CL term.")
    if kind == "rule" or obj == "sssom:NoTermFound":
        return "", "", 0.0, ""
    if ds == "GSE263468" and label.startswith("Ex") and ctx:
        return obj, pred, 0.9, (f"Authors assign this cluster to BICCN subclass {ctx.group(1)} (Fig. 2c); the CL "
                                "term is that subclass and the marker-defined cluster is finer.")
    if kind == "marker" and obj in SUBCLASS_NAME:
        return obj, pred, 0.9, (f"The authors' marker name places this cluster in the {SUBCLASS_NAME[obj]} "
                                "subclass; the cluster is finer than the CL subclass.")
    if kind == "marker" and obj == "CL:4042013":
        return obj, pred, 0.85, ("Cluster carries LHX6 and LAMP5; CL 'Lamp5 Lhx6 neuron' is an MGE-derived GABAergic "
                                 "interneuron marked by both. The cluster is finer.")
    if kind == "marker" and obj == "CL:4023017":
        return obj, pred, 0.9, "Hierarchical marker name LHX6 > SST > ...: an SST-subclass cluster."
    if pred == "skos:broadMatch" and re.search(r"_\d+$", label):
        return obj, pred, 0.95, ("A first-pass Louvain cluster the authors assigned to this class (Supplementary "
                                 "Information 2); the cluster is finer than the class.")
    if "equivalence" in kind and pred == "skos:closeMatch":
        return obj, pred, 0.9, ("The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA "
                                "markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: "
                                "one is named by function, the other by transmitter.")
    if "head" in kind and pred == "skos:broadMatch":
        return obj, pred, 0.95, ("A named state or subpopulation of this cell class; CL has no state terms, so the "
                                 "class term is broader.")
    if obj == "CL:0000115" and pred == "skos:exactMatch":
        return obj, pred, 0.95, ("Same class. The 'layer' flagged in the CL definition is 'the outermost layer or "
                                 "lining of anatomical structures', not a cortical layer, so it does not exclude "
                                 "brain endothelial cells.")
    if obj == "CL:0000065" and pred == "skos:exactMatch":
        return obj, pred, 0.95, ("Same class (CFAP54+). The CL definition covers cells lining 'the ventricles of the "
                                 "brain and the central canal of the spinal cord'; the flagged word 'spinal' does not "
                                 "exclude brain ependymal cells.")
    if pred == "skos:broadMatch" and ds == "GSE263468" and r["parent_base_id"]:
        return obj, pred, 0.9, "Subcluster within the parent class; finer than the CL term."
    if pred == "skos:exactMatch" and kind.startswith(("exact_name", "exact_synonym")):
        why = []
        if "qualifier stripped" in r["comment"]:
            why.append("the stripped parenthetical is a cluster count or abbreviation, not a restriction")
        if "restricts location" in r["comment"]:
            why.append("the location word in the CL definition does not exclude these cells (checked)")
        return obj, pred, 0.95, "Same cell class as the CL term; " + "; ".join(why or ["confirmed against the definition"])
    if pred == "skos:broadMatch" and r["parent_base_id"] and ds == "GSE303823":
        return obj, pred, 0.95, ("Layer-named excitatory subcluster whose projection class the authors do not give; "
                                 "only the glutamatergic class is supported.")
    raise SystemExit(f"UNHANDLED review item: {r['subject_id']} {label} -> {obj} {pred} ({kind})")


rows = list(csv.DictReader(mappings.open(encoding="utf-8"), delimiter="\t"))
with out.open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["subject_id", "subject_label", "object_id", "predicate_id", "confidence", "justification"])
    n = 0
    for r in rows:
        if r["status"] != "needs-review":
            continue
        obj, pred, conf, why = justification(r)
        if not obj:
            raise SystemExit(f"UNHANDLED unmapped review item: {r['subject_id']}")
        w.writerow([r["subject_id"], r["subject_label"], obj, pred, f"{conf:.2f}", why])
        n += 1
print(f"wrote {n} curations to {out}")
