"""Map every authors' label string in the deposits to a broad class and a Cell Ontology term.

Inputs (request/):
  author_label_values_A14_provisional.tsv  the strings and the column each comes from (A14, provisional)
  cell_types_top4_with_cl.tsv, curations.tsv  PR #8: curated CL terms for the published labels of the
                                              four Tier 1 studies (celltype-ontology-mapper, CL 2026-06-08)
  tissue_context.tsv                          PR #8: dissection per Tier 1 study
  gse284141_cluster_names_from_F1.tsv         GSE284141 cluster number -> published cluster name (F1)
Decisions: the DECIDE table below, one row per string, from the label's meaning in its paper.
The broad class follows from the CL term through the class anchors (checked); exceptions are named.
No classifier output is read. Counts in the input are not used.

Writes ../author_labels.tsv and ../decision.tsv (identical).
Run: <mapper venv python> -B build_table.py
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "label_to_class"))
from common import CLASSES, OUTSIDE, anchors_of, check_cl, load_ontology, write_tsv  # noqa: E402

GLU, GABA = "CL:0000679", "CL:0000617"
PR8 = "PR #8 curation (celltype-ontology-mapper, CL 2026-06-08)"

# (accession, column, value) -> (cl_id or '', predicate, reason, basis)
# reason: class | general | not_cell_type | no_name
D = {}


def put(acc, col, val, cl, pred, reason, basis):
    D[(acc, col, val)] = (cl, pred, reason, basis)


# ------------------------------------------------------------------ GSE263468 (grey matter only: "cerebral cortex")
A = "GSE263468"
EX = {  # deposit string -> (CL term from PR #8, BICCN subclass the authors gave in Fig. 2c)
    "Ex1:[CUX2-SERPINE2-LAMP5]": ("CL:4030059", "L2/3 IT"), "Ex2:[CUX2-RORB-GLIS3-LRRC2]": ("CL:4030059", "L2/3 IT"),
    "Ex3:[CUX2-RORB-GLIS3-SV2C]": ("CL:4030059", "L2/3 IT"), "Ex4:[CUX2-RORB-COL5A2-CLMN]": ("CL:4030059", "L2/3 IT"),
    "Ex5:[RORB-CUX2-EYA4-LAMA3]": ("CL:4030063", "L4 IT"), "Ex6:[RORB-MME]": ("CL:4030063", "L4 IT"),
    "Ex7:[RORB-GABRG1]": ("CL:4030063", "L4 IT"), "Ex8:[RORB-TLL1-TMTC4]": ("CL:4030064", "L5 IT"),
    "Ex9:[RORB-TLL1-PCP4-MID1]": ("CL:4030064", "L5 IT"), "Ex10:[RORB-TLL1-PCP4-TYR]": ("CL:4030064", "L5 IT"),
    "Ex11:[RORB-ADGRL4]": ("CL:4030064", "L5 IT"), "Ex12:[THEMIS-PRRX1]": ("CL:4030065", "L6 IT"),
    "Ex13:[THEMIS-POSTN]": ("CL:4030068", "L6 IT Car3"), "Ex14:|FEZF2-HTR2C]": ("CL:4030067", "L5/6 NP"),
    "Ex15:[FEZF2-ADRA1A]": ("CL:4023041", "L5 ET"), "Ex16:[FEZF2-SYT6]": ("CL:4023042", "L6 CT"),
    "Ex17:[FEZF2-ZFHX3-SEMA3D]": ("CL:4023038", "L6b"), "Ex18:[FEZF2-ZFHX3-SCUBE1]": ("CL:4023038", "L6b"),
}
for v, (cl, sub) in EX.items():
    note = " (deposit string has '|' for '[': a typo in the deposit, kept verbatim)" if "|" in v else ""
    put(A, "author_annotation", v, cl, "skos:broadMatch", "class",
        f"Excitatory cluster the authors assign to BICCN subclass {sub} (paper Fig. 2c); {PR8}{note}.")
IN = {
    "In1:[LHX6-PVALB-CLMN]": "CL:4023018", "In2:[LHX6-PVALB-MEPE]": "CL:4023018", "In3:[LHX6-PVALB-COL15A1]": "CL:4023018",
    "In4:[LHX6-SST-MSR1]": "CL:4023017", "In5:[LHX6-SST-SPON1]": "CL:4023017", "In6:[LHX6-SST-SLC9A2]": "CL:4023017",
    "In7:[LHX6-SST-B3GAT2]": "CL:4023017", "In8:[LHX6-SST-SEL1L3]": "CL:4023017", "In9:[LHX6-SST-NPY]": "CL:4023017",
    "In10:[LHX6-ADARB2-LAMP5-HCRTR2]": "CL:4042013", "In11:[ADARB2-LAMP5-KIT]": "CL:4023011",
    "In12:[ADARB2-LAMP5-NDNF]": "CL:4023011", "In13:[ADARB2-SYT6]": "CL:0010011", "In14:[ADARB2-SEMA3C]": "CL:0010011",
    "In15:[ADARB2-VIP-DACH2]": "CL:4023016", "In16:[ADARB2-VIP-TAC3-NRP1]": "CL:4023016", "In17:[ADARB2-VIP-ABI3BP]": "CL:4023016",
    "In18:[ADARB2-VIP-EXPH5]": "CL:4023016", "In19:[ADARB2-CALB2-SCML4]": "CL:0010011",
}
for v, cl in IN.items():
    put(A, "author_annotation", v, cl, "skos:broadMatch", "class",
        f"Inhibitory cluster named by its hierarchical marker path; the subclass marker (PVALB, SST, LAMP5, VIP) selects the CL term, ADARB2-only clusters get cerebral cortex GABAergic interneuron; {PR8}. "
        "Note the deposit numbers In10 and In11 the other way round from PR #8's paper labels (In10 LHX6-ADARB2-LAMP5-HCRTR2, In11 ADARB2-LAMP5-KIT here); the term follows the marker path, not the number." if v in ("In10:[LHX6-ADARB2-LAMP5-HCRTR2]", "In11:[ADARB2-LAMP5-KIT]") else
        f"Inhibitory cluster named by its hierarchical marker path; the subclass marker (PVALB, SST, LAMP5, VIP) selects the CL term, ADARB2-only clusters get cerebral cortex GABAergic interneuron; {PR8}.")
put(A, "author_annotation", "Oligodendrocyte-OPALIN", "CL:4072003", "skos:broadMatch", "class",
    f"Oligodendrocyte state the paper calls OPALIN (myelinating); CL mature myelinating oligodendrocyte; {PR8}.")
put(A, "author_annotation", "Oligodendrocyte-COL18A1", "CL:0000128", "skos:broadMatch", "class", f"Oligodendrocyte state (COL18A1); {PR8}.")
put(A, "author_annotation", "OPC", "CL:0002453", "skos:exactMatch", "class", f"Oligodendrocyte precursor cell; {PR8}.")
for v, pr in (("Astrocyte-SLC1A2-WIF1", "SLC1A2/WIF1 (homeostatic)"), ("Astrocyte-SLC1A2-SMTN", "SLC1A2/SMTN"),
              ("Astrocyte-GFAP-VCAN", "GFAP/AQP1/VCAN (reactive)"), ("Astrocyte-GFAP-OSMR", "GFAP/CHI3L1/OSMR (reactive)")):
    put(A, "author_annotation", v, "CL:0002605", "skos:broadMatch", "class",
        f"Astrocyte state (paper: {pr}); CL has no astrocyte state terms; grey matter only, so astrocyte of the cerebral cortex; {PR8}.")
for v, pr in (("Microglia-Homeostatic-CX3CR1", "CX3CR1 (homeostatic)"), ("Microglia-Reactive-AIF1", "AIF1 (reactive)"),
              ("Microglia-Reactive-CACNA1B", "CACNA1B (reactive)")):
    put(A, "author_annotation", v, "CL:0000129", "skos:broadMatch", "class", f"Microglial state (paper: {pr}); {PR8}.")
put(A, "author_annotation", "Microglia-Reactive-CD163", "CL:0000129", "skos:broadMatch", "class",
    f"The authors call it a reactive microglial state (paper: CD163 (reactive)); {PR8}. Caveat: CD163 is a canonical perivascular-macrophage marker, "
    "so this cluster may hold perivascular macrophages (other_myeloid); mapped as the authors label it.")
put(A, "author_annotation", "Pericytes", "CL:2000043", "skos:exactMatch", "class",
    "Brain pericyte; mural. The paper pools pericytes with endothelial cells and VLMC as 'Vascular'; the deposit keeps them apart.")
put(A, "author_annotation", "Endothelial", "CL:1001602", "skos:exactMatch", "class",
    "Endothelial cell; grey matter only, so cerebral cortex endothelial cell (as the mapper skill proposed, and as PR #8 qualified this study's astrocytes).")
put(A, "author_annotation", "VLMC", "CL:4023051", "skos:exactMatch", "class", "Vascular leptomeningeal cell, under fibroblast (spec 6.2).")
for v, cl, pred, r, b in (
    ("Excitatory", GLU, "skos:closeMatch", "class", "Major class: excitatory neurons are glutamatergic."),
    ("Inhibitory", GABA, "skos:closeMatch", "class", "Major class: inhibitory neurons are GABAergic. GABAergic neuron rather than PR #8's interneuron term, because the label does not say interneuron."),
    ("Oligodendrocytes", "CL:0000128", "skos:exactMatch", "class", f"Oligodendrocyte; {PR8}."),
    ("Astrocytes", "CL:0002605", "skos:exactMatch", "class", f"Astrocyte of the cerebral cortex (grey matter only); {PR8}."),
    ("OPC", "CL:0002453", "skos:exactMatch", "class", f"Oligodendrocyte precursor cell; {PR8}."),
    ("Microglia", "CL:0000129", "skos:exactMatch", "class", f"Microglial cell; {PR8}."),
    ("Vascular", "CL:4023072", "skos:closeMatch", "general",
     "The authors pool endothelial cells, pericytes and VLMC (brain vascular cell; PR #8). Spans endothelial, mural and fibroblast; the fine label decides."),
):
    put(A, "Major_celltypes", v, cl, pred, r, b)

# ------------------------------------------------------------------ GSE243292 (grey + white matter: "forebrain")
A = "GSE243292"
for v, cl, pred, b in (
    ("Oli", "CL:0000128", "skos:exactMatch", f"Oligodendrocytes (Oli); {PR8}."),
    ("Ex", GLU, "skos:closeMatch", f"Excitatory neurons (Ex): glutamatergic; {PR8}."),
    ("Ast", "CL:0012000", "skos:exactMatch", f"Astrocytes (Ast); grey and white matter, so astrocyte of the forebrain; {PR8}."),
    ("In", GABA, "skos:closeMatch", "Inhibitory neurons (In): GABAergic neuron (the label does not say interneuron; PR #8 used GABAergic interneuron)."),
    ("Opc", "CL:0002453", "skos:exactMatch", f"Oligodendrocyte progenitor cells (Opc); {PR8}."),
    ("Mic", "CL:0000129", "skos:exactMatch", f"Microglia (Mic); {PR8}."),
    ("End", "CL:0000115", "skos:exactMatch", f"Endothelial (End); {PR8}."),
):
    put(A, "final_celltype", v, cl, pred, "class", b)

# ------------------------------------------------------------------ GSE303823 (grey + white matter)
A = "GSE303823"
for v, cl, pred, b in (
    ("Oligodendrocyte", "CL:0000128", "skos:exactMatch", f"Oligodendrocyte; {PR8}."),
    ("Inhibitory neuron", GABA, "skos:closeMatch",
     "GABAergic neuron. Not interneuron (PR #8's term): the label does not say interneuron, and this study's tissue includes striatum (spec 3.2), whose GABAergic projection neurons are not interneurons."),
    ("Excitatory neuron", GLU, "skos:closeMatch", f"Glutamatergic neuron; {PR8}."),
    ("Astrocyte", "CL:0012000", "skos:exactMatch", f"Astrocyte of the forebrain (grey and white matter); {PR8}."),
    ("OPC", "CL:0002453", "skos:exactMatch", f"Oligodendrocyte precursor cell; {PR8}."),
    ("Microglia", "CL:0000129", "skos:exactMatch", f"Microglial cell; {PR8}."),
    ("Ependymal cell", "CL:0000065", "skos:exactMatch", f"Ependymal cell; {PR8}."),
    ("Endothelial cell", "CL:0000115", "skos:exactMatch", f"Endothelial cell; {PR8}."),
):
    put(A, "cell.type", v, cl, pred, "class", b)

# ------------------------------------------------------------------ GSE327289 (vascular and immune nuclei kept by the authors)
A = "GSE327289"
for v, cl, pred, r, b in (
    ("Capillary EC", "CL:0002144", "skos:exactMatch", "class", "Capillary endothelial cell (endothelial zonation, paper step 14)."),
    ("Venous EC", "CL:0002543", "skos:exactMatch", "class", "Vein endothelial cell."),
    ("Arterial EC", "CL:1000413", "skos:exactMatch", "class", "Endothelial cell of artery."),
    ("PVM", "CL:0000881", "skos:exactMatch", "class",
     "Perivascular macrophage (markers CD163, F13A1 in the authors' code); other_myeloid by spec 6.2."),
    ("Pericytes", "CL:2000043", "skos:exactMatch", "class", "Brain pericyte (markers ABCC9, SLC6A12); mural."),
    ("SMC", "CL:0000359", "skos:closeMatch", "class",
     "Smooth muscle cell (markers MYH11, SLIT3) among the vascular nuclei the authors kept: vascular smooth muscle; mural (spec 6.2). CL asserts no is_a link from this term to mural cell."),
    ("Fibroblasts", "CL:0000057", "skos:exactMatch", "class", "Fibroblast (markers PDGFRA, FBLN1)."),
    ("CD8 T", "CL:0000625", "skos:closeMatch", "class", "CD8 T cell (Azimuth reference mapping in the authors' code); lymphoid."),
    ("CD4 T", "CL:0000624", "skos:closeMatch", "class", "CD4 T cell; lymphoid."),
    ("other T", "CL:0000084", "skos:broadMatch", "class", "T cells not CD4 or CD8 by the authors' mapping; lymphoid."),
    ("NK", "CL:0000623", "skos:exactMatch", "class", "Natural killer cell; lymphoid."),
    ("Unknown", "", "sssom:NoTermFound", "not_cell_type", "The authors' 'Unknown' (rule unspecified in paper and code); not a cell type."),
):
    put(A, "CellTypeFinalAll", v, cl, pred, r, b)
for v, cl, pred, r, b in (
    ("Endothelial", "CL:0000115", "skos:exactMatch", "class", "Endothelial cell (markers CLDN5, VWF)."),
    ("PVM", "CL:0000881", "skos:exactMatch", "class", "Perivascular macrophage; other_myeloid."),
    ("Immune", "CL:0000738", "skos:broadMatch", "general",
     "The authors' immune group (perivascular macrophages are a separate major type); 'immune' spans myeloid and lymphoid by name, so the fine label decides."),
    ("Pericytes", "CL:2000043", "skos:exactMatch", "class", "Brain pericyte; mural."),
    ("Fibroblasts", "CL:0000057", "skos:exactMatch", "class", "Fibroblast."),
    ("Unknown", "", "sssom:NoTermFound", "not_cell_type", "The authors' 'Unknown'; not a cell type."),
    ("SMC", "CL:0000359", "skos:closeMatch", "class", "Vascular smooth muscle; mural."),
):
    put(A, "MajorCellType", v, cl, pred, r, b)

# ------------------------------------------------------------------ GSE138852 (entorhinal cortex; labels per cell by BRETIGEA score)
A = "GSE138852"
for v, cl, pred, r, b in (
    ("oligo", "CL:0000128", "skos:exactMatch", "class", "Oligodendrocyte (BRETIGEA marker-set score, assigned per cell)."),
    ("astro", "CL:0000127", "skos:exactMatch", "class", "Astrocyte."),
    ("OPC", "CL:0002453", "skos:exactMatch", "class", "Oligodendrocyte precursor cell."),
    ("mg", "CL:0000129", "skos:exactMatch", "class", "Microglia."),
    ("endo", "CL:0000115", "skos:exactMatch", "class", "Endothelial cell."),
    ("neuron", "CL:0000540", "skos:exactMatch", "general",
     "The authors' single neuron type (BRETIGEA has one neuron set): spans excitatory and inhibitory, so no class. CL term neuron lets a comparison see that our excitatory and inhibitory labels are subtypes of it."),
    ("unID", "", "sssom:NoTermFound", "not_cell_type", "Unidentified: score at or below the 5th percentile for every type (paper Methods)."),
    ("doublet", "", "sssom:NoTermFound", "not_cell_type",
     "The paper's 'hybrid' cells (top two scores within 20%), deposited as 'doublet'; not a cell type."),
):
    put(A, "oupSample.cellType", v, cl, pred, r, b)

# ------------------------------------------------------------------ GSE287652: cluster numbers, no published names
for i in range(34):
    put("GSE287652", "seurat_clusters", str(i), "", "", "no_name",
        "Seurat cluster number. The paper annotates clusters to eight major types but publishes no cluster-to-type table (readable only approximately from Fig. 1b; ground_truth.md step 7), so the number names no cell type.")


def main():
    onto = load_ontology()
    pr8 = [((r["gse"], r["cell_type_label"]), r) for r in csv.DictReader(open(HERE / "cell_types_top4_with_cl.tsv"), delimiter="\t")]
    names = list(csv.DictReader(open(HERE / "gse284141_cluster_names_from_F1.tsv"), delimiter="\t"))
    vals = list(csv.DictReader(open(HERE / "author_label_values_A14_provisional.tsv"), delimiter="\t"))

    # GSE284141: the 38 published cluster names, from PR #8 (forebrain tissue)
    for (gse, lab), r in pr8:
        if gse == "GSE284141" and r["level"] == "cluster":
            cl = r["cl_id"]
            pred = r["mapping_predicate"]
            b = f"Published cluster name; {PR8} ({r['cl_label']}, {pred})."
            if cl == "CL:0000192":  # 'Smooth.musc'
                cl, pred = "CL:0000359", "skos:closeMatch"
                b = "Published cluster name 'Smooth.musc': vascular smooth muscle (PR #8 gave smooth muscle cell, CL:0000192, which CL does not place under mural). Mural (spec 6.2)."
            if cl == "CL:0011005" or lab.endswith("_Inhib") and cl == GABA:
                pass
            put("GSE284141", "cluster_name", lab, cl, pred, "class", b)
    for (gse, lab), r in pr8:
        if gse == "GSE284141" and r["level"] == "major":
            cl, pred = r["cl_id"], r["mapping_predicate"]
            b = f"Published major class of GSE284141's clusters; {PR8} ({r['cl_label']})."
            if cl == "CL:0011005":
                cl, pred, b = GABA, "skos:closeMatch", "Published major class 'Inhibitory neurons': GABAergic neuron (the label does not say interneuron; PR #8 used GABAergic interneuron)."
            if cl == "CL:0000192":
                cl, pred, b = "CL:0000359", "skos:closeMatch", "Published major class 'Smooth muscle': vascular smooth muscle (PR #8: CL:0000192, not under mural in CL); mural."
            put("GSE284141", "major_class_name", lab, cl, pred, "class", b)
    name_rows = {k[2]: v for k, v in D.items() if k[0] == "GSE284141" and k[1] == "cluster_name"}
    for r in names:
        nm = r["name"]
        cl, pred, reason, b = name_rows[nm]
        put("GSE284141", "seurat_clusters", r["seurat_cluster"], cl, pred, reason,
            f"Cluster {r['seurat_cluster']} is the published cluster '{nm}' ({r['major']}); number-to-name match recovered by F1 from the per-diagnosis cell counts in the paper's Supplementary Information 2 (status: {r['status']}). {b}")
    put("GSE284141", "seurat_clusters", "", "", "sssom:NoTermFound", "not_cell_type",
        "Empty: barcode is in the deposit's count matrix but not in the authors' annotated object.")

    rows, problems = [], []
    want = {(v["accession"], v["column"], v["value"]): v for v in vals if v["kind"] in ("cell_type",) or v["column"] in ("seurat_clusters",) and v["accession"] in ("GSE284141", "GSE287652")}
    for key, v in want.items():
        if key not in D:
            problems.append(f"no decision for {key}")
    for key, (cl, pred, reason, basis) in sorted(D.items()):
        acc, col, val = key
        cl_label = onto.terms[cl].name if cl else ""
        problems += [f"{key}: {e}" for e in check_cl(onto, cl, cl_label)]
        if reason == "class":
            hits = anchors_of(onto, cl)
            if cl in ("CL:0000359",):
                bc = "mural"
            elif len(hits) == 1:
                bc = hits[0]
            elif set(hits) == {"microglia", "other_myeloid"}:
                bc = "microglia"
            else:
                problems.append(f"{key}: {cl} reaches anchors {hits}")
                bc = OUTSIDE
        else:
            bc = OUTSIDE
        src = vals and next((x for x in vals if (x["accession"], x["column"], x["value"]) == key), None)
        rows.append({
            "accession": acc, "author_label": val, "broad_class": bc, "cl_id": cl, "cl_label": cl_label, "basis": basis,
            "column": col, "is_author_label": src["is_author_label"] if src else "false",
            "cl_predicate": pred, "reason": reason,
            "in_A14_values": "true" if src else "false",
        })
    if problems:
        raise SystemExit("problems:\n" + "\n".join(problems))
    header = ["accession", "author_label", "broad_class", "cl_id", "cl_label", "basis", "column", "is_author_label",
              "cl_predicate", "reason", "in_A14_values"]
    write_tsv(HERE.parent / "author_labels.tsv", header, rows)
    write_tsv(HERE.parent / "decision.tsv", header, rows)
    print(len(rows), "rows")
    from collections import Counter
    print(Counter((r["accession"], r["column"], r["is_author_label"]) for r in rows))
    print(Counter(r["broad_class"] for r in rows))


if __name__ == "__main__":
    main()
