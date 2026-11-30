# Cell Ontology Mapping Report

**Date**: 2026-11-12 14:46 UTC
**Skill**: celltype-ontology-mapper
**Version**: 0.2.1
**Ontology**: Cell Ontology cl/releases/2026-06-08/cl-basic.owl
**Labels**: 141
**Input files**:
- `mapping_input.tsv`: `44c716b099d23c4b811c144d092cc9dd39433badd44f9b4706b668876afccef6`
- `curations.tsv`: `9da3663a83f06cd6a142c66604da9602b3b2f1ec0b13b1ef8306e309da942973`

---

## Summary

| Status | Labels |
|---|---|
| auto | 17 |
| curated | 118 |
| not-a-cell-type | 6 |

| Predicate | Labels |
|---|---|
| `skos:broadMatch` | 90 |
| `skos:closeMatch` | 12 |
| `skos:exactMatch` | 33 |

Curation errors: **0** · Hierarchy issues: **0**

## Mappings

| Label | CL term | Predicate | Status | Notes |
|---|---|---|---|---|
| Excitatory neuron | CL:0000679 glutamatergic neuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Inhibitory neuron | CL:0010011 cerebral cortex GABAergic interneuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Astrocyte | CL:0002605 astrocyte of the cerebral cortex | `skos:exactMatch` | auto | tissue-refined from CL:0000127 astrocyte |
| Microglia | CL:0000129 microglial cell | `skos:exactMatch` | auto |  |
| Oligodendrocyte | CL:0000128 oligodendrocyte | `skos:exactMatch` | auto |  |
| OPC | CL:0002453 oligodendrocyte precursor cell | `skos:exactMatch` | auto |  |
| Vascular | CL:4023072 brain vascular cell | `skos:closeMatch` | curated | Authors pool endothelial (CLDN5/FLT1), pericyte (NOTCH3) and VLMC (CYP1B1/COL15A1) nuclei as one 'Vascular' class, not subclassified (Results; Methods). CL 'brain vascular cell' is the class for cells of the brain vasculature; close rather than exact because VLMCs are leptomeningeal. The lexical proposal 'vascular lymphangioblast' is unrelated. \| automatic proposal was CL:0005022 vascular lymphangioblast (skos:closeMatch) |
| Ex1 : CUX2-SERPINE2-LAMP5 | CL:4030059 L2/3 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L2/3 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex2 : CUX2-RORB-GLIS3-LRRC2 | CL:4030059 L2/3 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L2/3 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex3 : CUX2-RORB-GLIS3-SV2C | CL:4030059 L2/3 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L2/3 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex4 : CUX2-RORB-COL5A2-CLMN | CL:4030059 L2/3 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L2/3 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex5 : RORB-CUX2-EYA4-LAMA3 | CL:4030063 L4 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L4 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex6 : RORB-MME | CL:4030063 L4 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L4 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex7 : RORB-GABRG1 | CL:4030063 L4 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L4 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex8 : RORB-TLL1-TMTC4 | CL:4030064 L5 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L5 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex9 : RORB-TLL1-PCP4-MID1 | CL:4030064 L5 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L5 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex10 : RORB-TLL1-PCP4-TYR | CL:4030064 L5 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L5 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex11 : RORB-ADGRL4 | CL:4030064 L5 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L5 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex12 : THEMIS-PRRX1 | CL:4030065 L6 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L6 IT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex13 : THEMIS-POSTN | CL:4030068 L6 intratelencephalic projecting Car3 glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L6 IT Car3 (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex14 : FEZF2-HTR2C | CL:4030067 L5/6 near-projecting glutamatergic neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L5/6 NP (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex15 : FEZF2-ADRA1A | CL:4023041 L5 extratelencephalic projecting glutamatergic cortical neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L5 ET (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex16 : FEZF2-SYT6 | CL:4023042 L6 corticothalamic-projecting glutamatergic cortical neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L6 CT (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex17 : FEZF2-ZFHX3-SEMA3D | CL:4023038 L6b glutamatergic cortical neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L6b (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| Ex18 : FEZF2-ZFHX3-SCUBE1 | CL:4023038 L6b glutamatergic cortical neuron | `skos:broadMatch` | curated | Authors assign this cluster to BICCN subclass L6b (Fig. 2c); the CL term is that subclass and the marker-defined cluster is finer. |
| In1 : LHX6-PVALB-CLMN | CL:4023018 pvalb GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the pvalb subclass; the cluster is finer than the CL subclass. |
| In2 : LHX6-PVALB-MEPE | CL:4023018 pvalb GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the pvalb subclass; the cluster is finer than the CL subclass. |
| In3 : LHX6-PVALB-COL15A1 | CL:4023018 pvalb GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the pvalb subclass; the cluster is finer than the CL subclass. |
| In4 : LHX6-SST-MSR1 | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the sst subclass; the cluster is finer than the CL subclass. |
| In5 : LHX6-SST-SPON1 | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the sst subclass; the cluster is finer than the CL subclass. |
| In6 : LHX6-SST-SLC9A2 | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the sst subclass; the cluster is finer than the CL subclass. |
| In7 : LHX6-SST-B3GAT2 | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the sst subclass; the cluster is finer than the CL subclass. |
| In8 : LHX6-SST-SEL1L3 | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the sst subclass; the cluster is finer than the CL subclass. |
| In9 : LHX6-SST-NPY | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the sst subclass; the cluster is finer than the CL subclass. |
| In10 : ADARB2-LAMP5-KIT | CL:4023011 lamp5 GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the lamp5 subclass; the cluster is finer than the CL subclass. |
| In11 : LHX6-ADARB2-LAMP5-HCRTR2 | CL:4042013 Lamp5 Lhx6 neuron | `skos:broadMatch` | curated | Cluster carries LHX6 and LAMP5; CL 'Lamp5 Lhx6 neuron' is an MGE-derived GABAergic interneuron marked by both. The cluster is finer. |
| In12 : ADARB2-LAMP5-NDNF | CL:4023011 lamp5 GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the lamp5 subclass; the cluster is finer than the CL subclass. |
| In13 : ADARB2-SYT6 | CL:0010011 cerebral cortex GABAergic interneuron | `skos:broadMatch` | curated | this authors' subcluster of 'Inhibitory neuron' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| In14 : ADARB2-SEMA3C | CL:0010011 cerebral cortex GABAergic interneuron | `skos:broadMatch` | curated | this authors' subcluster of 'Inhibitory neuron' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| In15 : ADARB2-VIP-DACH2 | CL:4023016 VIP GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the VIP subclass; the cluster is finer than the CL subclass. |
| In16 : ADARB2-VIP-TAC3-NRP1 | CL:4023016 VIP GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the VIP subclass; the cluster is finer than the CL subclass. |
| In17 : ADARB2-VIP-ABI3BP | CL:4023016 VIP GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the VIP subclass; the cluster is finer than the CL subclass. |
| In18 : ADARB2-VIP-EXPH5 | CL:4023016 VIP GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the VIP subclass; the cluster is finer than the CL subclass. |
| In19 : ADARB2-CALB2-SCML4 | CL:0010011 cerebral cortex GABAergic interneuron | `skos:broadMatch` | curated | this authors' subcluster of 'Inhibitory neuron' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| SLC1A2/WIF1 (homeostatic) | CL:0002605 astrocyte of the cerebral cortex | `skos:broadMatch` | curated | the authors' homeostatic state of 'Astrocyte' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| SLC1A2/SMTN | CL:0002605 astrocyte of the cerebral cortex | `skos:broadMatch` | curated | this authors' subcluster of 'Astrocyte' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| GFAP/CHI3L1/OSMR (reactive) | CL:0002605 astrocyte of the cerebral cortex | `skos:broadMatch` | curated | the authors' reactive state of 'Astrocyte' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| GFAP/AQP1/VCAN (reactive) | CL:0002605 astrocyte of the cerebral cortex | `skos:broadMatch` | curated | the authors' reactive state of 'Astrocyte' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| CX3CR1 (homeostatic) | CL:0000129 microglial cell | `skos:broadMatch` | curated | the authors' homeostatic state of 'Microglia' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| AIF1 (reactive) | CL:0000129 microglial cell | `skos:broadMatch` | curated | the authors' reactive state of 'Microglia' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| CACNA1B (reactive) | CL:0000129 microglial cell | `skos:broadMatch` | curated | the authors' reactive state of 'Microglia' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| CD163 (reactive) | CL:0000129 microglial cell | `skos:broadMatch` | curated | the authors' reactive state of 'Microglia' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| OPALIN (myelinating) | CL:4072003 mature myelinating oligodendrocyte | `skos:broadMatch` | curated | Authors label this oligodendrocyte state 'myelinating' (Fig. 1k); CL 'mature myelinating oligodendrocyte' is defined as a fully differentiated oligodendrocyte actively engaged in myelination. The OPALIN state is narrower. \| automatic proposal was CL:0000128 oligodendrocyte (skos:broadMatch) |
| COL18A1 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | this authors' subcluster of 'Oligodendrocyte' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| Oligodendroctyes (Oli) / OLIGODENDROCYTE | CL:0000128 oligodendrocyte | `skos:exactMatch` | curated | 'Oligodendroctyes' is the authors' typo (Fig. 1b legend); Table S3 names the class OLIGODENDROCYTE. |
| Excitatory neuron (Ex) / EXCITATORY NEURON | CL:0000679 glutamatergic neuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Astrocytes (Ast) / ASTROCYTE | CL:0012000 astrocyte of the forebrain | `skos:exactMatch` | auto | tissue-refined from CL:0000127 astrocyte |
| Inhibitory neuron (In) / INHIBITORY NEURON | CL:0011005 GABAergic interneuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Oligodendrocyte progenitor cells (Opc) / OLI PROGENITOR | CL:0002453 oligodendrocyte precursor cell | `skos:exactMatch` | curated | Authors abbreviate the class 'Opc' (VCAN+; Fig. 1c). OPC is a CL synonym of oligodendrocyte precursor cell; 'progenitor' and 'precursor' name the same class here. |
| Microglia (Mic) / MICROGLIA | CL:0000129 microglial cell | `skos:exactMatch` | auto |  |
| Endothelial (End) / ENDOTHELIAL | CL:0000115 endothelial cell | `skos:exactMatch` | curated | Same class. The 'layer' flagged in the CL definition is 'the outermost layer or lining of anatomical structures', not a cortical layer, so it does not exclude brain endothelial cells. |
| motile microglia / MOTILE | CL:0000129 microglial cell | `skos:broadMatch` | curated | A named state or subpopulation of this cell class; CL has no state terms, so the class term is broader. |
| amyloid-responsive microglia (ARM) / ARM | CL:0000129 microglial cell | `skos:broadMatch` | curated | A named state or subpopulation of this cell class; CL has no state terms, so the class term is broader. |
| dystrophic microglia / DYSTROPHIC | CL:0000129 microglial cell | `skos:broadMatch` | curated | A named state or subpopulation of this cell class; CL has no state terms, so the class term is broader. |
| homeostatic microglia / HOMEOSTATIC | CL:0000129 microglial cell | `skos:broadMatch` | curated | A named state or subpopulation of this cell class; CL has no state terms, so the class term is broader. |
| Oli_microglia / OLI_MICROGLIA | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: source describes it as contaminant |
| Ex_microglia / EX_MICROGLIA | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: source describes it as contaminant |
| Ast_microglia / AST_MICROGLIA | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: source describes it as contaminant |
| NONE (unannotated nuclei) | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: label names a non-cell-type population (none) |
| protoplasmic astrocytes | CL:4042007 protoplasmic astrocyte | `skos:exactMatch` | curated | Dai et al. 2023: grey-matter astrocytes enriched for SLC1A2, SLC1A3, GLUL and GJA1. CL defines protoplasmic astrocyte as a highly branched astrocyte of neocortex layers 2-6; the definition matches. |
| fibrous astrocytes | CL:0012000 astrocyte of the forebrain | `skos:broadMatch` | curated | Dai et al. 2023: GFAP/CD44/AQP1/CPAMD8 cluster comprising white-matter, interlaminar, perivascular and subpial astrocytes, mostly white matter. CL:4042008 'fibrous astrocyte' is defined as a layer-1 neocortex cell, so the same name does not mean the same cell. Mapped to the forebrain astrocyte class (tissue: cortex with underlying white matter). \| automatic proposal was CL:4042008 fibrous astrocyte (skos:exactMatch) |
| astrocyte-neuron doublets | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: label names a non-cell-type population (doublets) |
| astrocyte-oligodendrocyte doublets | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: label names a non-cell-type population (doublets) |
| Oligodendrocyte | CL:0000128 oligodendrocyte | `skos:exactMatch` | auto |  |
| Inhibitory neuron | CL:0011005 GABAergic interneuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Excitatory neuron | CL:0000679 glutamatergic neuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Astrocyte | CL:0012000 astrocyte of the forebrain | `skos:exactMatch` | auto | tissue-refined from CL:0000127 astrocyte |
| OPC | CL:0002453 oligodendrocyte precursor cell | `skos:exactMatch` | auto |  |
| Microglia | CL:0000129 microglial cell | `skos:exactMatch` | auto |  |
| Ependymal cell | CL:0000065 ependymal cell | `skos:exactMatch` | curated | Same class (CFAP54+). The CL definition covers cells lining 'the ventricles of the brain and the central canal of the spinal cord'; the flagged word 'spinal' does not exclude brain ependymal cells. |
| Endothelial cell | CL:0000115 endothelial cell | `skos:exactMatch` | curated | Same class. The 'layer' flagged in the CL definition is 'the outermost layer or lining of anatomical structures', not a cortical layer, so it does not exclude brain endothelial cells. |
| SST IN | CL:4023017 sst GABAergic interneuron | `skos:exactMatch` | curated | Authors' BICCN-annotated SST interneuron subcluster (Results p. 8); CL lists 'SST+ IN' as a synonym of sst GABAergic interneuron. |
| SV2C IN | CL:0011005 GABAergic interneuron | `skos:broadMatch` | curated | this authors' subcluster of 'Inhibitory neuron' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| VIP IN | CL:4023016 VIP GABAergic interneuron | `skos:exactMatch` | curated | Authors' BICCN-annotated VIP interneuron subcluster (Results p. 8) is the VIP subclass itself. |
| PVALB IN | CL:4023018 pvalb GABAergic interneuron | `skos:exactMatch` | curated | Authors' BICCN-annotated PVALB interneuron subcluster (Results p. 8) is the pvalb subclass itself. |
| L2/3 EN | CL:4030059 L2/3 intratelencephalic projecting glutamatergic neuron | `skos:closeMatch` | curated | Authors annotated neuronal subclusters against the BICCN atlas (Results p. 8); the BICCN L2/3 excitatory subclass is L2/3 IT. Close, not exact: the authors name layer only, not projection class. \| automatic proposal was CL:0000679 glutamatergic neuron (skos:broadMatch) |
| L4 EN | CL:4030063 L4 intratelencephalic projecting glutamatergic neuron | `skos:closeMatch` | curated | BICCN-annotated layer 4 excitatory subcluster (Results p. 8); the BICCN L4 excitatory subclass is L4 IT. Close: layer named, projection class not. \| automatic proposal was CL:0000679 glutamatergic neuron (skos:broadMatch) |
| L4/5 EN | CL:4030062 L4/5 intratelencephalic projecting glutamatergic neuron | `skos:closeMatch` | curated | BICCN-annotated L4/5 excitatory subcluster (Results p. 8); the BICCN L4/5 excitatory subclass is L4/5 IT. Close: layer named, projection class not. \| automatic proposal was CL:0000679 glutamatergic neuron (skos:broadMatch) |
| L5/6 EN | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | this authors' subcluster of 'Excitatory neuron' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| L5/6-CC EN | CL:4023008 intratelencephalic-projecting glutamatergic cortical neuron | `skos:broadMatch` | curated | CC = cortico-cortical; cortico-cortical neurons are intratelencephalic-projecting. Layer 5/6 IT is not a single CL term, so the IT-projecting cortical neuron class is used. \| automatic proposal was CL:0000679 glutamatergic neuron (skos:broadMatch) |
| L6 EN | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | this authors' subcluster of 'Excitatory neuron' has no finer CL term (CL 2026-06-08 has no glial state classes and no class for this marker set); mapped to the parent's CL term. |
| the distinct microglia / a distinct state of microglia | CL:0000129 microglial cell | `skos:broadMatch` | curated | A named state or subpopulation of this cell class; CL has no state terms, so the class term is broader. |
| Oligodendrocytes (13 clusters) | CL:0000128 oligodendrocyte | `skos:exactMatch` | curated | Same cell class as the CL term; the stripped parenthetical is a cluster count or abbreviation, not a restriction |
| Excitatory neurons (8 clusters) | CL:0000679 glutamatergic neuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Astrocytes (4 clusters) | CL:0012000 astrocyte of the forebrain | `skos:exactMatch` | curated | Same cell class as the CL term; the stripped parenthetical is a cluster count or abbreviation, not a restriction |
| Inhibitory neurons (4 clusters) | CL:0011005 GABAergic interneuron | `skos:closeMatch` | curated | The authors' excitatory/inhibitory class is defined by marker genes (glutamate or GABA markers); CL names these glutamatergic neuron / GABAergic interneuron. Close, not exact: one is named by function, the other by transmitter. |
| Microglia (2 clusters) | CL:0000129 microglial cell | `skos:exactMatch` | curated | Same cell class as the CL term; the stripped parenthetical is a cluster count or abbreviation, not a restriction |
| OPCs (2 clusters) | CL:0002453 oligodendrocyte precursor cell | `skos:exactMatch` | curated | Same cell class as the CL term; the stripped parenthetical is a cluster count or abbreviation, not a restriction |
| Endothelial cells | CL:0000115 endothelial cell | `skos:exactMatch` | curated | Same class. The 'layer' flagged in the CL definition is 'the outermost layer or lining of anatomical structures', not a cortical layer, so it does not exclude brain endothelial cells. |
| Pericytes | CL:2000043 brain pericyte | `skos:exactMatch` | auto | tissue-refined from CL:0000669 pericyte |
| Smooth muscle | CL:0000192 smooth muscle cell | `skos:exactMatch` | curated | Authors' smooth muscle cluster (MYH11; SI2, Fig. 2k) is the smooth muscle cell class. |
| Fibroblasts | CL:0000057 fibroblast | `skos:exactMatch` | auto |  |
| T cells | CL:0000084 T cell | `skos:exactMatch` | auto |  |
| Excit_1 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Excit_2 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Excit_3 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Excit_4 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Excit_5 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Excit_6 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Excit_7 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Excit_8 | CL:0000679 glutamatergic neuron | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| VIP_Inhib | CL:4023016 VIP GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the VIP subclass; the cluster is finer than the CL subclass. |
| SST_Inhib | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the sst subclass; the cluster is finer than the CL subclass. |
| PVALB_Inhib | CL:4023018 pvalb GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the pvalb subclass; the cluster is finer than the CL subclass. |
| LAMP5_Inhib | CL:4023011 lamp5 GABAergic interneuron | `skos:broadMatch` | curated | The authors' marker name places this cluster in the lamp5 subclass; the cluster is finer than the CL subclass. |
| Astro_1 | CL:0012000 astrocyte of the forebrain | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Astro_2 | CL:0012000 astrocyte of the forebrain | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Astro_3 | CL:0012000 astrocyte of the forebrain | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Astro_4 | CL:0012000 astrocyte of the forebrain | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Micro_1 | CL:0000129 microglial cell | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Micro_2 | CL:0000129 microglial cell | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| OPC_1 | CL:0002453 oligodendrocyte precursor cell | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| OPC_2 | CL:0002453 oligodendrocyte precursor cell | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_1 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_2 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_3 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_4 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_5 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_6 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_7 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_8 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_9 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_10 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_11 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_12 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Olig_13 | CL:0000128 oligodendrocyte | `skos:broadMatch` | curated | A first-pass Louvain cluster the authors assigned to this class (Supplementary Information 2); the cluster is finer than the class. |
| Endothelial | CL:0000115 endothelial cell | `skos:exactMatch` | curated | Same class. The 'layer' flagged in the CL definition is 'the outermost layer or lining of anatomical structures', not a cortical layer, so it does not exclude brain endothelial cells. |
| Pericytes | CL:2000043 brain pericyte | `skos:exactMatch` | auto | tissue-refined from CL:0000669 pericyte |
| Smooth.musc | CL:0000192 smooth muscle cell | `skos:exactMatch` | auto |  |
| Fibroblasts | CL:0000057 fibroblast | `skos:exactMatch` | auto |  |
| T.cells | CL:0000084 T cell | `skos:exactMatch` | auto |  |

---

## Disclaimer

*ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses. Consult a healthcare professional before making any medical decisions.*
