# Background: DAP12, SLIT2–ROBO1 and tau pathology (human spatial arm, GSE220442)

Source: Chen et al. (2025), Molecular Neurodegeneration 20:124. DOI 10.1186/s13024-025-00903-3. Methods withheld.

## 1. Question and hypotheses

The paper asks why brains that lack the microglial adaptor DAP12 (TYROBP) are protected from the functional consequences of tau pathology even though they carry more of it. The authors studied this mainly in a tauopathy mouse model, looking at microglia, neurons and oligodendrocyte-lineage cells, and at how these cell types signal to one another. That mouse work led them to one candidate pathway: the secreted ligand SLIT2 acting on its receptor ROBO1.

The human spatial transcriptomic data in GSE220442 were brought in to carry that candidate over to human Alzheimer's disease (AD). The question for these data, in the authors' words, is whether the expression of SLIT2 and ROBO1 is related to AD pathological regions, that is, to the places in the tissue where pathological tau is found.

Hypothesis the authors set out with for the human data: SLIT2 and ROBO1 expression is spatially associated with tau pathology in AD cortex.

Deliverables for an analysis of GSE220442:

- The expression of SLIT2 and of ROBO1 across the tissue of AD and control middle temporal gyrus.
- Whether, within AD cases, the expression of each gene is related to where pathological tau lies in the tissue, and how AD tissue compares with tissue from control cases, with statistical support.
- A statement of whether the human data support a spatial association between each gene and tau pathology.

The second and third deliverables need a per-position record of where pathological tau is. Section 5 says where that record sits; if it is not among the files supplied, only the first deliverable (AD against control tissue) can be attempted, and that should be said in the report.

## 2. Biological system

Human post-mortem brain, middle temporal gyrus, from AD cases and non-AD controls. The middle temporal gyrus is a neocortical region; a section through neocortex can include the grey-matter layers and the adjacent white matter.

Pathological tau is detected by the AT8 antibody, which recognises tau phosphorylated at Ser202/Thr205 (Biernat et al. 1992; Goedert et al. 1995).

SLIT2 is a secreted protein; ROBO1 is one of the ROBO receptors it binds.

For context only (these data are not in GSE220442): the mouse model is the homozygous human P301S tau transgenic line (Allen et al. 2002) crossed to Dap12-deficient mice (Bakker et al. 2000), giving four genotypes (Dap12+/+ or Dap12−/−, with or without the tau transgene), studied in females at 6 months of age, when tau pathology in entorhinal cortex and hippocampus is robust.

## 3. Experimental design

Human spatial arm (GSE220442):

| Group | Cases | Tissue | Assay |
|---|---|---|---|
| AD | 3 | Middle temporal gyrus | Spatial transcriptomics (six datasets in all across the six cases), with adjacent sections immunostained for AT8 |
| Control (non-AD) | 3 | Middle temporal gyrus | As above |

This paper gives no further per-case details (age, sex, Braak stage, post-mortem interval, slide or batch). They are in the GEO sample records of GSE220442 and in the study that generated the data, Chen S. et al. (2022), Acta Neuropathol Commun 10:188.

The design allows two kinds of comparison: between tissue positions within AD cases according to where pathological tau lies, and between AD and control cases. There are three cases per group.

Other arms of the paper (not in GSE220442): single-nucleus RNA-seq of mouse hippocampus, four genotypes with three female mice each at 6 months; bulk RNA-seq of mouse cortex from both sexes; immunostaining of human mid-frontal cortex from 8 AD and 8 non-AD donors; and cell-culture, immunoassay, western blot and lentiviral experiments in mice.

## 4. Sample preparation and sequencing

Human spatial arm: 10x Genomics Visium spatially resolved transcriptomics on sections of post-mortem middle temporal gyrus. Each capture spot on a Visium slide collects transcripts from the small patch of tissue above it, which usually holds several cells of more than one type, so a spot's profile is a mixture. Sections adjacent to the sequenced ones were immunostained with AT8, and the generating study used these to mark which spots are AT8-positive. This paper does not restate tissue handling, library preparation, sequencing depth or how the staining was mapped onto spots; those are in Chen S. et al. (2022).

Mouse single-nucleus arm (not in GSE220442), for context: nuclei were isolated from frozen hippocampus by Dounce homogenisation in a commercial nuclei lysis buffer, filtered at 35 µm, washed, stained with DAPI and sorted by FACS to remove debris; libraries were made with Chromium Single Cell 3′ Reagent Kits v3 and sequenced on a NovaSeq 6000 with 100 cycles. Mouse bulk RNA-seq: RNA from flash-frozen cortex, sequenced on a NovaSeq.

## 5. Data

What is in GSE220442:

- Six 10x Visium spatial transcriptomic datasets of human middle temporal gyrus, three from AD cases and three from controls, generated and deposited by Chen S. et al. (2022). This paper re-uses them; it did not generate them.
- The inspection notes for this collection (`data_readme.md`) record only that the series is Visium spatial data of AD middle temporal gyrus and not single-cell data. They do not itemise the files, so the formats, the number of spots and genes, and whether tissue images, spot coordinates, raw counts or processed objects are included must be established from the deposit itself. Start from the least processed spot-level layer the deposit offers.
- If the deposit includes processed objects that carry cluster, cortical-layer, region or cell-type assignments, those are the generating authors' output and are not to be used.

What is not in GSE220442:

- The AT8-positive spot annotations and the Loupe (`.cloupe`) files for the six datasets. This paper's data-availability statement places them on the generating study's web resource (bmbls.bmi.osumc.edu/scread/stofad-2), not on GEO. The AT8 annotation is a record of an immunostaining measurement on adjacent sections; it is an input, not an analysis result, and may be used if supplied.
- The mouse hippocampal single-nucleus RNA-seq: GEO GSE246090.
- The mouse cortex bulk RNA-seq: no accession is given in the paper.
- The human mid-frontal cortex tissue used for immunostaining: not sequencing data.

Only the human spatial question in section 1 can be addressed from GSE220442.

## 6. Known structure and caveats in the data

- Three AD and three control cases, six datasets in all; each dataset holds many spots. Spots from one dataset share a donor and a tissue block.
- The six datasets come from different donors and capture areas, so technical differences between datasets may be present alongside the biological ones.
- Tau pathology was stained on adjacent sections, not on the sequenced sections themselves, so the assignment of pathology to a spot carries registration uncertainty.
- Control cases are non-AD. Whether any AT8-positive spots are annotated in them is not stated in this paper.
- A spot is a mixture of cells. Grey and white matter differ strongly in cell composition, and pathology is not evenly distributed across them.
- Transcripts of any single gene are detected in only a fraction of spots.
- The generating study describes a subset of spots as noise.

## 7. Prior knowledge

- Accumulation of pathological tau correlates with synapse loss, impaired neuronal function and cognitive decline in AD and other tauopathies (refs 1–5 of the paper).
- Microglia contribute to tau-driven neurodegeneration: they express many AD risk genes, and depleting them in tau mouse models reduces tau seeding, neuroinflammation and neurodegeneration (refs 6–9).
- DAP12 (TYROBP) is an ITAM-containing adaptor selectively expressed by microglia. It pairs with receptors such as TREM2 and drives phagocytosis, proliferation and cytokine regulation (refs 11–13); some variants are linked to early-onset AD (ref. 10); network analyses place it as a key driver in late-onset AD (ref. 14); it is required for the transition of microglia to the disease-associated state (Deczkowska et al. 2018; ref. 15).
- In amyloid and tauopathy mouse models, loss of DAP12 worsens plaque-associated or tau pathology, yet normalises aberrant microglial signalling and improves electrophysiological and cognitive measures (refs 16–20). This is the paradox the paper sets out from.
- Canonical marker genes of the main brain cell types, as generally used in the field (the paper gives no citation for them): neurons SNAP25; excitatory neurons SLC17A7; inhibitory neurons GAD1, GAD2; oligodendrocytes PLP1, MBP, MOBP; astrocytes AQP4; microglia CX3CR1, P2RY12, CSF1R; oligodendrocyte precursors PDGFRA, VCAN; vascular cells FLT1.
- Chen S. et al. (2022) is the published description of the six human spatial datasets and of their AT8 staining.

## 8. Reporting conventions

- For every group of spots compared, give the number of spots and the number of cases it comes from, and say what the unit of each statistical comparison is.
- Report each gene separately.
