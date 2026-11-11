# Background: Cell types and adult neurogenesis in the human hippocampal-entorhinal system

Source: Franjic et al. (2022), Neuron 110:452–469. DOI 10.1016/j.neuron.2021.10.036. Methods withheld.

## 1. Question and hypotheses

The hippocampal formation (dentate gyrus, DG; cornu ammonis, CA; subiculum, Sub) and the entorhinal cortex (EC) support memory and spatial and temporal integration, keep neurogenic capacity into adulthood in many mammals, and are selectively vulnerable in Alzheimer's disease. The authors asked three linked questions:

1. What cell types make up the adult human hippocampal-entorhinal system, how are they related to one another, and how do they differ between the five anatomically defined subregions (DG, CA2–CA4, CA1, Sub, EC)?
2. Is there a population of cells in the adult human DG on the granule-cell neurogenic lineage (radial glia-like cells, neural intermediate progenitors, neuroblasts, immature granule cells), as there is in rodents, pigs and non-human primates? Is the RNA of doublecortin (DCX), the marker most widely used for neuroblasts and immature neurons, specific to such cells?
3. How do the excitatory neurons, inhibitory neurons and non-neuronal cells of the three-layered allocortex (DG, CA, Sub) and of the periallocortical EC relate to those of six-layered neocortex, and which genes distinguish hippocampal excitatory neurons from those of other regions?

Hypotheses as the authors framed them before the analysis: the field is split on adult human neurogenesis. One body of work reports proliferating cells, 14C-dated granule cells and DCX-immunoreactive cells in the adult and aged human DG; another finds no progenitors or DCX-expressing neuroblasts after childhood. Separately, histological, physiological and connectional evidence suggests that allocortical projection neurons resemble those of the deep layers of neocortex.

Deliverables, phrased biologically:

- A census of the cell types of the adult human hippocampal-entorhinal system: major classes, finer types within each class, the relationships among types, and which donors and subregions each type comes from.
- Whether cells with the transcriptional identity of radial glia-like cells, neural intermediate progenitors or neuroblasts can be found in the adult human DG; if any, how many, as a count and as a fraction of DG nuclei and of granule cells. The judgement should be made against reference species in which DG neurogenesis is known to occur, using the macaque and pig data in this series (Section 5) and, if available to you, the public mouse DG dataset named there.
- Which human cell types express DCX RNA, at what frequency and level, and whether any DCX-expressing cells carry a neuroblast-like expression programme.
- Which excitatory neuron types are specific to individual subregions; how EC excitatory types relate to upper-layer versus deep-layer identities; whether inhibitory neurons and non-neuronal cells show comparable regional specialisation.
- Genes whose expression marks hippocampal excitatory neurons specifically, and, for the most specific of these, their distribution across cell types and across the species in this series.

## 2. Biological system

- Human (Homo sapiens): adult post-mortem brains of clinically unremarkable donors with no neuropathological alterations on review; age 53 ± 5 years (range 44–79); 2 female, 4 male; post-mortem interval (PMI) 9–21 h, mostly cold ischaemic (bodies typically < 4 h at room temperature before refrigeration).
- Rhesus macaque (Macaca mulatta): 3 adult females, 8.6–14.2 years, euthanised, PMI ≤ 1 h. DG only.
- Domestic pig (Sus scrofa): 9 young adult (about 3 months) females, euthanised; brains kept at room temperature (warm PMI) for 30 min, 1 h or 7 h before sampling; all hippocampal fields.
- Mouse is not profiled by the authors; the reference for robust adult DG neurogenesis is a published dataset (Section 5).

Anatomy: the DG, CA fields and Sub form a three-layered allocortex; the pre- and parasubiculum and EC form a laminated periallocortex (mesocortex) that grades into six-layered neocortex. The adult DG neurogenic lineage, characterised in mouse at single-cell resolution, runs radial glia-like (RGL) cells → neural intermediate progenitor cells (nIPCs) → neuroblasts → granule cells (Hochgerner et al., 2018). Adult neurogenesis persists in non-human primates at much lower levels than in rodents (Kornack and Rakic, 1999; Jabès et al., 2010).

## 3. Experimental design

Human: five subregions microdissected from the same 1-cm coronal slab (anterior third of the hippocampal formation; EC from the middle parahippocampal gyrus, Brodmann area 28) in three donors; DG only in three further donors, each sequenced with 7–8 technical replicate libraries to increase the number of DG nuclei, so as to have power to detect a rare neurogenic population.

| Donor | Sex | Age (y) | PMI (h) | Subregions | DG technical replicates | Source | Nuclei fixation |
|---|---|---|---|---|---|---|---|
| HSB628 | F | 50 | 19 | DG, CA2–CA4, CA1, Sub, EC | 1 | Yale | fresh |
| HSB231 | F | 79 | 9 | DG, CA2–CA4, CA1, Sub, EC | 1 | Yale | fresh |
| HSB237 | M | 51 | 10 | DG, CA2–CA4, CA1, Sub, EC | 1 | Yale | fresh |
| HSB179 | M | 48 | 17 | DG | 7 | UMB Brain and Tissue Bank | methanol-fixed |
| HSB181 | M | 44 | 21 | DG | 7 | UMB Brain and Tissue Bank | methanol-fixed |
| HSB282 | M | 48 | 18 | DG | 8 | Yale | methanol-fixed |

Macaque (DG): RMB1 (F, 9.9 y, 1 library), RMB2 (F, 8.6 y, 1 library), RMB3 (F, 14.2 y, 2 libraries, methanol-fixed nuclei).

Pig (hippocampus): p41, p42, p43 at 30 min PMI; p38, p39, p40 at 1 h; p26, p32, p33 at 7 h; one library each. The 30-min animals were intended as the cross-species reference; the 1-h and 7-h animals test whether post-mortem delay affects detection of neurogenic cells and of DCX.

The design supports comparisons between subregions (within the three five-region donors), between species for the DG, and between PMI groups in pig. There is no disease or age contrast.

## 4. Sample preparation and sequencing

Frozen tissue was pulverised in liquid nitrogen and nuclei isolated by detergent lysis, Dounce homogenisation and iodixanol density-gradient centrifugation, without sorting or enrichment, so all nuclear types are represented. Some DG nuclei preparations (HSB179, HSB181, HSB282, RMB3) were methanol-fixed, stored at −80 °C and rehydrated before capture. Single-nucleus RNA-seq used 10x Genomics Chromium Single Cell 3′ v3 chemistry (Chip B), targeting recovery of 10,000 nuclei per channel; cDNA was amplified for 14 cycles because of low input. Libraries were sequenced paired-end on an Illumina HiSeq 4000 to a target of about 20,000 raw reads per nucleus, with samples pooled across lanes to avoid lane bias.

## 5. Data

GEO series GSE186538 (this benchmark's deposit). From inspection of the downloaded files for this collection:

- Human: 219,058 single-nucleus profiles from the six donors and five subregions, with integer UMI counts and a per-nucleus metadata table (donor, subregion, library or technical replicate, and the authors' cell-type labels). The nuclei in the deposit are those the authors retained after their own quality filtering, so damaged nuclei and the doublets they identified are not present. The counts were generated against human GRCh38 (Ensembl release 98) with intronic reads counted, as is usual for nuclei.
- The collection's inspection notes list macaque and pig data in the same series. Their format, and whether they carry labels, was not confirmed when this file was written; check the files before relying on them. The paper's data-availability statement gives the RNA-seq data as deposited at NCBI GEO GSE186538 and also at PsychENCODE (psychencode.org) and BICCN (biccn.org/data); its key resources table describes the GEO series as human adult hippocampus snRNA-seq, so macaque and pig files may need to be obtained from the other two portals. Macaque counts were generated against Mmul10 and pig against susScr11, each with NCBI RefSeq annotation.
- The cell-type labels and any cluster assignments, embeddings or class columns in the deposit are the authors' output. Do not use them for any deliverable; derive cell identities yourself from the counts.

Public datasets that are not in this deposit and are not supplied with this task (use only if you can obtain them):

- Mouse DG single-cell RNA-seq (Hochgerner et al., 2018), GEO GSE95753: dataset A (juvenile, P12–P35) and dataset C (young adult, P120–P132), with the authors' published lineage labels (RGL, nIPC, neuroblast, granule cell).
- Fetal human hippocampus single-cell RNA-seq (Zhong et al., 2020), GEO GSE131258.
- Adult human hippocampus single-nucleus data: Habib et al. (2017), Broad Single Cell Portal; Ayhan et al. (2021), UCSC Cell Browser (human-hippo-axis).
- Human neocortex single-nucleus data: middle temporal gyrus (Hodge et al., 2019) and dorsolateral prefrontal cortex (Li et al., 2018, PsychENCODE).
- Bulk-tissue developmental transcriptomes of human brain regions (PsychENCODE/BrainSpan; Kang et al., 2011; Li et al., 2018).
- Middle temporal gyrus snRNA-seq from Alzheimer's disease and control donors (GSE188545).

## 6. Known structure and caveats in the data

- Unbalanced sampling: three donors contributed all five subregions and three contributed DG only, with many technical replicates. Donor and subregion are therefore confounded for CA, Sub and EC, and DG nuclei far outnumber those of other subregions.
- Fixation and source batch: the three DG-only donors (methanol-fixed nuclei, two from a different brain bank) differ systematically in handling from the three five-region donors.
- PMI differs by species: human PMIs are long (9–21 h, mostly cold); macaque PMIs are ≤ 1 h; pig PMIs are 0.5, 1 or 7 h, warm.
- Sequencing depth per nucleus differs between species and laboratories, which affects detection of lowly expressed genes such as DCX.
- The CA1/CA2 border is hard to dissect reliably, so CA1 samples may contain some CA2 tissue and vice versa; the deep hilus was taken with CA2–CA4 rather than with DG; Sub and EC samples include some superficial white matter.
- Very rare populations are expected: published DCX immunostaining and 14C-incorporation estimates in adult human DG imply neuroblasts at roughly 0.09 %–3.8 % of granule cells, varying widely between studies.
- Mitochondrial and ribosomal transcript content marks damaged nuclei; some vascular cell types are known to carry high mitochondrial content (Velmeshev et al., 2019).

## 7. Prior knowledge

Major classes (field-standard markers): excitatory neurons SLC17A7; inhibitory neurons GAD1, GAD2; astrocytes AQP4; oligodendrocyte lineage SOX10, with OPCs PDGFRA, committed OPCs GPR17, oligodendrocytes MOBP; immune cells PTPRC, microglia C1QB and P2RY12; endothelial and mural cells CLDN5, RGS5, with smooth muscle ACTA2 and vascular-leptomeningeal cells COL1A1/COL1A2 (Vanlandewijck et al., 2018).

Hippocampal excitatory neurons: DG granule cells PROX1; mossy cells in the hilus; CA3, CA2 and CA1 pyramidal neurons and subicular neurons have molecular profiles that vary along the proximodistal and dorsoventral axes (Cembrowski et al., 2016a, 2016b, 2018).

Inhibitory neurons: major classes PVALB, SST, VIP and LAMP5; LHX6 marks medial ganglionic eminence-derived and NR2F2 caudal ganglionic eminence-derived interneurons; MEIS2-expressing interneurons reside in white matter (Frazer et al., 2017; Tasic et al., 2018); Cajal–Retzius cells express RELN and NDNF.

Adult DG neurogenic lineage (Hochgerner et al., 2018; Berg et al., 2019): RGL cells share many astrocyte markers (GFAP, HOPX, NES) and are transcriptionally close to astrocytes; nIPCs express cell-cycle genes (MKI67, TOP2A, CENPF) with EOMES and NEUROG2; neuroblasts and immature granule cells express DCX, CALB2, SOX11, NEUROD1 and IGFBPL1 together with PROX1. In mouse, juvenile and adult neuroblasts are transcriptionally similar to developmental ones. PSA-NCAM is a further immunohistochemical marker of neuroblasts in rodents (Seki, 2002).

DCX: widely adopted marker of neuroblasts and immature neurons; bulk RNA-seq detects DCX in adult and aged human hippocampus at much lower levels than in developing human or adult macaque hippocampus (Kang et al., 2011; Sousa et al., 2017; Zhu et al., 2018). Reports of DCX-immunoreactive cells in the adult human DG disagree (Knoth et al., 2010; Boldrini et al., 2018; Moreno-Jiménez et al., 2019; Tobin et al., 2019; Sorrells et al., 2018; Cipriani et al., 2018).

Existing human hippocampal single-nucleus studies (Habib et al., 2017; Grubman et al., 2019; Ayhan et al., 2021; Leng et al., 2021) did not dissect subregions selectively.

## 8. Reporting conventions

- Report rare-population findings as counts and as fractions of the relevant parent population (all DG nuclei; granule cells), per species.
- Report cell-type composition with its donor and subregion breakdown, since sampling is unequal across donors and subregions.
