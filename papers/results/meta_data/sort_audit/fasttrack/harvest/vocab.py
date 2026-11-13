"""Provisional mappings of every label vocabulary to the twelve broad classes (fast-track plan, section 3).

Mapped from what each label means. A label that names a parent of several classes ("Glia",
"Neuron", "Macrophage" in Azimuth's sense, "Vascular") maps to GENERIC: the cell's class then
comes from another level of the same labelling (a finer label, else a coarser one). QC labels,
doublets, "unassigned", unknown, and labels of cell types from other organs map to OUT.
These are provisional; another agent is making the definitive ones.
"""
import re

EXC, INH = "excitatory_neuron", "inhibitory_neuron"
AST, OLI, OPC = "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor"
MIC, MYE, LYM = "microglia", "other_myeloid", "lymphoid"
END, MUR, FIB, EPE = "endothelial", "mural", "fibroblast", "ependymal"
OUT = "outside_vocabulary"
GENERIC = ""  # names no single class
CLASSES = [EXC, INH, AST, OLI, OPC, MIC, MYE, LYM, END, MUR, FIB, EPE]

# SEA-AD subclass names (used by the custom team's labels and MapMyCells)
SEAAD_EXC = {"L2/3 IT", "L4 IT", "L5 IT", "L6 IT", "L6 IT Car3", "L5 ET", "L5/6 NP", "L6 CT", "L6b"}
SEAAD_INH = {"Pvalb", "Sst", "Sst Chodl", "Vip", "Lamp5", "Lamp5 Lhx6", "Sncg", "Pax6", "Chandelier"}


def seaad_subclass(v):
    if v in SEAAD_EXC:
        return EXC, "SEA-AD glutamatergic subclass"
    if v in SEAAD_INH:
        return INH, "SEA-AD GABAergic subclass"
    m = {"Astrocyte": (AST, "astrocyte"),
         "Oligodendrocyte": (OLI, "oligodendrocyte"),
         "OPC": (OPC, "oligodendrocyte precursor"),
         "Microglia-PVM": (MIC, "SEA-AD subclass lumps microglia with perivascular macrophages and holds the Lymphocyte and Monocyte supertypes; mapped to microglia, the supertype decides where it names another class"),
         "Endothelial": (END, "endothelial"),
         "VLMC": (FIB, "vascular leptomeningeal cell, fibroblast-like; SEA-AD subclass also holds the Pericyte and SMC supertypes, the supertype decides those")}
    return m.get(v, ("UNMAPPED", "no rule"))


def seaad_supertype(sup, sub):
    """Class of one SEA-AD supertype given its subclass: deepest level that names a class."""
    if sup.startswith("Pericyte"):
        return MUR, "SEA-AD supertype Pericyte (inside subclass VLMC)"
    if sup.startswith("SMC"):
        return MUR, "SEA-AD supertype smooth muscle cell (inside subclass VLMC)"
    if sup == "Lymphocyte":
        return LYM, "SEA-AD supertype Lymphocyte (inside subclass Microglia-PVM)"
    if sup == "Monocyte":
        return MYE, "SEA-AD supertype Monocyte (inside subclass Microglia-PVM)"
    if sup.startswith("VLMC"):
        return FIB, "SEA-AD supertype VLMC: vascular leptomeningeal cell, fibroblast-like"
    c, b = seaad_subclass(sub)
    return c, f"from its subclass {sub!r}: {b}"


# ---------------------------------------------------------------- custom team (skills_custom/TIER1n2)
CUS_CELL_TYPE = {
    "Oligodendrocyte": (OLI, "oligodendrocyte"),
    "Astrocyte": (AST, "astrocyte"),
    "OPC": (OPC, "oligodendrocyte precursor"),
    "Microglia-PVM": (MIC, "SEA-AD subclass name; microglia with perivascular macrophages lumped"),
    "Endothelial": (END, "endothelial"),
    "Pericyte": (MUR, "pericyte"),
    "SMC": (MUR, "smooth muscle cell"),
    "VLMC": (FIB, "vascular leptomeningeal cell, fibroblast-like"),
    "Lymphocyte (T/NK)": (LYM, "T and NK cells"),
    "Ependymal-like": (EPE, "named ependymal-like by the team"),
    "Low-quality / mixed": (OUT, "QC label"),
    "Doublet (neuron-glia)": (OUT, "doublet"),
    "Doublet (astro-oligo)": (OUT, "doublet"),
    "Neuron, unresolved (study-specific)": (OUT, "neuron without excitatory/inhibitory identity; no generic neuron class among the twelve"),
}
CUS_CELL_CLASS = {
    "Neuron (glutamatergic)": (EXC, "glutamatergic"),
    "Neuron (GABAergic)": (INH, "GABAergic"),
    "Glia": (GENERIC, "parent of several classes; not used, cus_class comes from cus_cell_type"),
    "Immune": (GENERIC, "parent of several classes; not used, cus_class comes from cus_cell_type"),
    "Vascular": (GENERIC, "parent of several classes; not used, cus_class comes from cus_cell_type"),
    "Exclude (QC)": (OUT, "QC label"),
    "Neuron (unresolved)": (OUT, "neuron without excitatory/inhibitory identity"),
}
MMC_CLASS = {
    "Neuronal: Glutamatergic": (EXC, "SEA-AD class; not used, cus_mmc_broad comes from subclass/supertype"),
    "Neuronal: GABAergic": (INH, "SEA-AD class; not used, cus_mmc_broad comes from subclass/supertype"),
    "Non-neuronal and Non-neural": (GENERIC, "parent of all glial and vascular classes"),
}


def cus_cell_type(v):
    if v in SEAAD_EXC:
        return EXC, "SEA-AD glutamatergic subclass name"
    if v in SEAAD_INH:
        return INH, "SEA-AD GABAergic subclass name"
    return CUS_CELL_TYPE.get(v, ("UNMAPPED", "no rule"))


# ---------------------------------------------------------------- fable5.1 (TIER1_TIER2)
FAB = {
    "Excitatory neuron": (EXC, "excitatory neuron"),
    "Excitatory neuron (subclass unassigned)": (EXC, "excitatory neuron"),
    "Inhibitory neuron": (INH, "inhibitory neuron"),
    "Inhibitory neuron (subclass unassigned)": (INH, "inhibitory neuron"),
    "Oligodendrocyte": (OLI, "oligodendrocyte"),
    "Oligodendrocyte precursor cell": (OPC, "oligodendrocyte precursor"),
    "OPC": (OPC, "oligodendrocyte precursor"),
    "Astrocyte": (AST, "astrocyte"),
    "Astrocyte (GFAP-high)": (AST, "astrocyte, state qualifier"),
    "Microglia": (MIC, "microglia"),
    "Microglia (PVM-like, CD163+/F13A1+)": (MIC, "named microglia by the team; qualifier says PVM-like, so ambiguous with other_myeloid"),
    "Perivascular macrophage": (MYE, "perivascular macrophage"),
    "Endothelial cell": (END, "endothelial"),
    "T cell": (LYM, "T cell"),
    "T cell (T/NK not separable)": (LYM, "T and NK cells"),
    "Pericyte": (MUR, "pericyte"),
    "Mural cell": (MUR, "mural"),
    "Mural cell (pericyte/SMC mixed)": (MUR, "mural"),
    "Smooth muscle cell": (MUR, "smooth muscle cell"),
    "Vascular smooth muscle cell": (MUR, "smooth muscle cell"),
    "Fibroblast/VLMC": (FIB, "fibroblast / vascular leptomeningeal cell"),
    "Ependymal cell": (EPE, "ependymal"),
    "Low quality": (OUT, "QC label"),
    "Low quality (neuronal ambient, low genes, raised mito/stress)": (OUT, "QC label"),
    "Unresolved": (OUT, "doublet or mixed profiles (team's coarse label for them)"),
    "Neuron (unresolved)": (OUT, "neuron without excitatory/inhibitory identity"),
    "Neuron FOXP2+/PDE10A+ (GSE303823-specific)": (OUT, "neuron without excitatory/inhibitory identity (team gives CL:0000540 neuron); striatal-like population"),
    "Endothelial-astrocyte mixed": (OUT, "mixed / doublet"),
    "Endothelial-mural doublet/mixed": (OUT, "doublet"),
    "Microglia-oligodendrocyte doublet/mixed": (OUT, "doublet"),
    "Vascular-oligodendrocyte doublet/mixed": (OUT, "doublet"),
    "Ambient/mixed (oligodendrocyte-astrocyte)": (OUT, "ambient / mixed"),
}


def fab_label(v):
    if v in SEAAD_EXC:
        return EXC, "SEA-AD glutamatergic subclass name"
    if v in SEAAD_INH:
        return INH, "SEA-AD GABAergic subclass name"
    return FAB.get(v, ("UNMAPPED", "no rule"))


# ---------------------------------------------------------------- clawbio (TIER1_TIER2)
CLA_MAJOR = {
    "Exc": (EXC, "excitatory"), "Inh": (INH, "inhibitory"), "Astro": (AST, "astrocyte"),
    "Oligo": (OLI, "oligodendrocyte"), "OPC": (OPC, "oligodendrocyte precursor"),
    "Micro": (MIC, "microglia"), "PVM": (MYE, "perivascular macrophage"),
    "T_NK": (LYM, "T and NK cells"), "B": (LYM, "B cells"), "Endo": (END, "endothelial"),
    "Pericyte": (MUR, "pericyte"), "SMC": (MUR, "smooth muscle cell"),
    "Fibro": (FIB, "fibroblast"), "Ependymal": (EPE, "ependymal"),
}


# ---------------------------------------------------------------- CellTypist models (per-cell labels the teams stored)
def ct_mtg(v):
    """CellTypist Adult_Human_MTG: SEA-AD supertype names (e.g. 'L2/3 IT_1', 'Micro-PVM_2', 'Lamp5_Lhx6_1')."""
    if v == "":
        return GENERIC, "no label"
    sup = re.sub(r"-SEAAD$", "", v)
    if sup.startswith("Pericyte"):
        return MUR, "SEA-AD supertype Pericyte"
    if sup.startswith("SMC"):
        return MUR, "SEA-AD supertype smooth muscle cell"
    if sup == "Lymphocyte":
        return LYM, "SEA-AD supertype Lymphocyte"
    if sup == "Monocyte":
        return MYE, "SEA-AD supertype Monocyte"
    base = re.sub(r"(_\d+)+$", "", sup).replace("_", " ")
    m = {"Astro": (AST, "astrocyte"), "Oligo": (OLI, "oligodendrocyte"), "OPC": (OPC, "OPC"),
         "Micro-PVM": (MIC, "SEA-AD Micro-PVM supertype: microglia with perivascular macrophages lumped"),
         "Endo": (END, "endothelial"), "VLMC": (FIB, "vascular leptomeningeal cell, fibroblast-like")}
    if base in m:
        return m[base]
    if base in SEAAD_EXC:
        return EXC, "SEA-AD glutamatergic supertype"
    if base in SEAAD_INH:
        return INH, "SEA-AD GABAergic supertype"
    return "UNMAPPED", "no rule"


def ct_pfc(v):
    """CellTypist Adult_Human_PrefrontalCortex labels (e.g. 'L2-3 CUX2 ACVR1C THSD7A', 'InN PVALB ANOS1')."""
    if v == "":
        return GENERIC, "no label"
    first = v.split(" ")[0]
    if re.match(r"^L\d", first):
        return EXC, "layer-named excitatory neuron type of the PFC model"
    m = {"InN": (INH, "inhibitory neuron"), "Astro": (AST, "astrocyte"), "Oligo": (OLI, "oligodendrocyte"),
         "OPC": (OPC, "OPC"), "Micro": (MIC, "microglia"),
         "Macro": (MYE, "macrophage (F13A1/COLEC12: perivascular / border-associated)"),
         "Myeloid": (MYE, "non-microglial myeloid cell"), "Mono": (MYE, "monocyte"),
         "Mast": (MYE, "mast cell"), "Endo": (END, "endothelial"), "PC": (MUR, "pericyte"),
         "SMC": (MUR, "smooth muscle cell"), "VLMC": (FIB, "vascular leptomeningeal cell, fibroblast-like"),
         "T": (LYM, "T cell"), "B": (LYM, "B cell"), "NK": (LYM, "NK cell"),
         "Plasma": (LYM, "plasma cell"), "RBC": (OUT, "erythrocyte"), "Ery": (OUT, "erythrocyte"),
         "RB": (OUT, "red blood cell (HBA1, HBB)"),
         "COP": (OPC, "committed oligodendrocyte precursor (GPR17): a precursor stage, so oligodendrocyte_precursor; between OPC and oligodendrocyte, ambiguous")}
    return m.get(first, ("UNMAPPED", "no rule"))


# ---------------------------------------------------------------- authors
# harmonised_class (cell_types_top4_with_cl.tsv) -> broad class
HARMONISED = {
    "glutamatergic neuron": EXC, "GABAergic interneuron": INH, "astrocyte": AST,
    "oligodendrocyte": OLI, "oligodendrocyte precursor cell": OPC, "microglial cell": MIC,
    "endothelial cell": END, "pericyte": MUR, "smooth muscle cell": MUR, "fibroblast": FIB,
    "T cell": LYM, "ependymal cell": EPE, "brain vascular cell": GENERIC,
}
# value -> (top4 row it corresponds to, or None, fallback class, basis)
AUTHOR_TOP4 = {
    ("GSE263468", "Major_celltypes"): {
        "Excitatory": "Excitatory neuron", "Inhibitory": "Inhibitory neuron", "Astrocytes": "Astrocyte",
        "Microglia": "Microglia", "Oligodendrocytes": "Oligodendrocyte", "OPC": "OPC", "Vascular": "Vascular"},
    ("GSE243292", "final_celltype"): {
        "Oli": "Oligodendroctyes (Oli) / OLIGODENDROCYTE", "Ex": "Excitatory neuron (Ex) / EXCITATORY NEURON",
        "Ast": "Astrocytes (Ast) / ASTROCYTE", "In": "Inhibitory neuron (In) / INHIBITORY NEURON",
        "Opc": "Oligodendrocyte progenitor cells (Opc) / OLI PROGENITOR", "Mic": "Microglia (Mic) / MICROGLIA",
        "End": "Endothelial (End) / ENDOTHELIAL"},
    ("GSE303823", "cell.type"): {v: v for v in [
        "Oligodendrocyte", "Inhibitory neuron", "Excitatory neuron", "Astrocyte", "OPC", "Microglia",
        "Ependymal cell", "Endothelial cell"]},
}


def author_label_class(study, column, value, top4):
    """(class, basis) for one authors' label value. top4: dict (gse, label) -> harmonised_class."""
    if value == "":
        return GENERIC, "no label"
    key = (study, column)
    if key in AUTHOR_TOP4 and value in AUTHOR_TOP4[key]:
        row = AUTHOR_TOP4[key][value]
        h = top4.get((study, row))
        if h is not None:
            c = HARMONISED.get(h, "UNMAPPED")
            if c == GENERIC:
                return GENERIC, f"top4 row {row!r}: harmonised_class {h!r} is a parent of several classes; the finer label decides"
            return c, f"top4 row {row!r}: harmonised_class {h!r}"
    if study == "GSE263468" and column == "author_annotation":
        if re.match(r"^Ex\d+", value):
            return EXC, "Ex<n> subtype; top4 harmonised_class 'glutamatergic neuron'"
        if re.match(r"^In\d+", value):
            return INH, "In<n> subtype; top4 harmonised_class 'GABAergic interneuron'"
        if value.startswith("Oligodendrocyte-"):
            return OLI, "oligodendrocyte state; top4 harmonised_class 'oligodendrocyte'"
        if value.startswith("Astrocyte-"):
            return AST, "astrocyte state; top4 harmonised_class 'astrocyte'"
        if value.startswith("Microglia-"):
            return MIC, "microglia state; top4 harmonised_class 'microglial cell'"
        m = {"OPC": (OPC, "top4 harmonised_class 'oligodendrocyte precursor cell'"),
             "Pericytes": (MUR, "pericyte (inside the authors' 'Vascular' major class)"),
             "Endothelial": (END, "endothelial (inside the authors' 'Vascular' major class)"),
             "VLMC": (FIB, "vascular leptomeningeal cell, fibroblast-like (inside 'Vascular'); the team's evaluation README asks whether VLMC is fibroblast")}
        if value in m:
            return m[value]
    if study == "GSE284141":
        # value is the cluster name recovered from cell_types_top4.tsv, or its parent class
        h = top4.get((study, value))
        if h is not None:
            return HARMONISED.get(h, "UNMAPPED"), f"top4 row {value!r}: harmonised_class {h!r}"
    if study == "GSE327289":
        m = {"Capillary EC": (END, "endothelial"), "Venous EC": (END, "endothelial"),
             "Arterial EC": (END, "endothelial"), "Endothelial": (END, "endothelial"),
             "PVM": (MYE, "perivascular macrophage"), "Pericytes": (MUR, "pericyte"),
             "SMC": (MUR, "smooth muscle cell"), "Fibroblasts": (FIB, "fibroblast"),
             "CD8 T": (LYM, "T cell"), "CD4 T": (LYM, "T cell"), "other T": (LYM, "T cell"),
             "NK": (LYM, "NK cell"),
             "Immune": (GENERIC, "authors' major class; holds only T and NK cells here, the finer label decides"),
             "Unknown": (OUT, "authors' 'Unknown'")}
        if value in m:
            return m[value]
    if study == "GSE138852":
        m = {"oligo": (OLI, "oligodendrocyte"), "astro": (AST, "astrocyte"), "OPC": (OPC, "OPC"),
             "mg": (MIC, "microglia"), "endo": (END, "endothelial"),
             "neuron": (OUT, "neuron without excitatory/inhibitory identity; no generic neuron class among the twelve"),
             "unID": (OUT, "authors' unidentified"), "doublet": (OUT, "doublet")}
        if value in m:
            return m[value]
    return "UNMAPPED", "no rule"


# ---------------------------------------------------------------- Azimuth (Pan-human, per level)
AZ = {}
for _v in ["Excitatory neuron", "Cortical excitatory neuron", "PLCH1 L4/5 excitatory neuron", "Pyramidal neuron",
           "Hippocampal excitatory neurons", "Amygdala excitatory neuron", "Thalamic excitatory neuron",
           "Deep-layer excitatory neuron", "Upper-layer excitatory neuron", "Hippocampal CA1-3 neuron",
           "Hippocampal CA4 neuron", "Hippocampal dentate gyrus neuron", "L2/3 excitatory neuron",
           "TSHZ2 L4/5 excitatory neuron", "L4 excitatory neuron", "L5/6 excitatory neuron",
           "L6 excitatory neuron", "L5 excitatory neuron", "L5b excitatory neuron"]:
    AZ[_v] = (EXC, "excitatory (glutamatergic) neuron")
for _v in ["Inhibitory neuron", "CGE-derived inhibitory neuron", "PVALB inhibitory neuron",
           "MGE-derived inhibitory neuron", "CXCL14 inhibitory neuron", "Medium spiny neurons",
           "Cerebellar inhibitory neuron", "Midbrain-derived inhibitory neuron", "VIP inhibitory neuron",
           "SST inhibitory neuron", "SV2C inhibitory neuron", "D2 medium spiny neuron", "D1 medium spiny neuron",
           "Eccentric medium spiny neuron", "PAX2 inhibitory neuron", "SCGN inhibitory neuron"]:
    AZ[_v] = (INH, "inhibitory (GABAergic) neuron; medium spiny neurons are GABAergic")
for _v in ["Astrocyte", "Fibrous astrocyte", "Protoplasmic astrocyte"]:
    AZ[_v] = (AST, "astrocyte")
AZ["Oligodendrocyte"] = (OLI, "level 3 lumps OPCs with oligodendrocytes; OPCs are split off at level 4 ('Oligodendrocyte progenitor cell'), so a level-3-only 'Oligodendrocyte' is taken as oligodendrocyte")
AZ["Oligodendrocyte progenitor cell"] = (OPC, "oligodendrocyte precursor")
AZ["Microglia"] = (MIC, "microglia (level 5, under Tissue resident macrophage)")
for _v in ["Myeloid cell", "Macrophage", "Tissue resident macrophage"]:
    AZ[_v] = (MYE, "myeloid / macrophage without a microglia call; a parent of microglia, taken literally as other_myeloid when no deeper level says Microglia (ambiguous)")
for _v in ["LYVE1 macrophage", "M1 macrophage", "DIAPH3+ macrophage", "Cycling macrophage", "Dendritic cell",
           "cDC", "cDC1", "cDC2", "mregDC", "Monocyte", "CD16 monocyte", "CD14 monocyte",
           "MHCII low CD14 monocyte", "Granulocyte", "Neutrophil", "Mast cell"]:
    AZ[_v] = (MYE, "non-microglial myeloid cell")
for _v in ["Lymphoid cell", "B cell", "T/NK cell", "T cell", "NK cell", "ILC", "Plasma cell", "Naive B cell",
           "Cycling B", "Cycling T/NK cell", "CD4 T cell", "CD8 T cell", "SLAMF1-XCL+ ILC", "SLAMF1+XCL- ILC",
           "CD56 NK cell", "CD16 NK cell", "Tissue-resident NK cell", "Agonist T cell", "INF-activated T cell",
           "Memory CD8 T cell", "Memory CD4 T cell", "Naive CD4 T cell", "Naive CD8 T cell", "GZMK NK cell",
           "Treg cell", "GZMK cytotoxic CD4 T cell", "KLRB1 cytotoxic CD4 T", "CD8aa+ T cell",
           "GZMB CD8 T cell", "GZMK CD8 T cell", "KLRB1 CD8 T cell"]:
    AZ[_v] = (LYM, "lymphocyte")
for _v in ["Endothelial cell", "Arterial EC", "Capillary EC", "Venous EC", "Tip EC",
           "Endothelial\u2011mesenchymal transition EC", "Endothelial-mesenchymal transition EC",
           "ACTA2+ arterial EC", "SRGN+ arterial EC", "Lymphatic EC", "Fetal MHC- capillary EC",
           "Fetal MHC- venous EC", "Fetal MHC- Collagen+ arterial EC", "Fetal MHC- Collagen+ venous EC"]:
    AZ[_v] = (END, "endothelial cell")
for _v in ["Perivascular cell", "Pericyte", "Vascular smooth muscle cell", "PCP4+ vascular smooth muscle cell",
           "CREB+MT1A+ vascular smooth muscle cell", "Metallothionein+ smooth muscle cell"]:
    AZ[_v] = (MUR, "pericyte / vascular smooth muscle")
AZ["Fibroblast"] = (FIB, "fibroblast")
AZ["Myofibroblast"] = (FIB, "fibroblast")
AZ_GENERIC = {"Neuron", "Glial cell", "Neuron of brain", "Glial cell of brain", "Immune cell", "Epithelial cell",
              "Miscellaneous neuron", "Splatter neuron", "Upper rhombic lip-derived neuron",
              "Lower rhombic lip-derived neuron", "Mammillary body neuron", "NA", ""}
AZ_ORGAN_FIBRO = {"Adipose ITLN1 fibroblast"}


def az_label(v):
    """(class, basis) for one Azimuth label at any level; GENERIC defers to another level."""
    if v in AZ:
        return AZ[v]
    if v in AZ_GENERIC:
        return GENERIC, "names no single class (neuron or glia of unspecified class, or a lineage root); another level decides"
    if v == "Unassigned":
        return OUT, "model's own class for low-quality profiles"
    if v.endswith(" fibroblast") and v not in AZ_ORGAN_FIBRO:
        return FIB, "fibroblast"
    return OUT, "cell type of another organ or lineage not among the twelve (retina, eye, kidney, blood, epithelia, muscle, germ line ...)"


def az_cell_class(levels):
    """Deepest level whose label maps to a class (or to OUT); OUT if none does."""
    for v in reversed(levels):
        c, _ = az_label(v)
        if c != GENERIC:
            return c
    return OUT
