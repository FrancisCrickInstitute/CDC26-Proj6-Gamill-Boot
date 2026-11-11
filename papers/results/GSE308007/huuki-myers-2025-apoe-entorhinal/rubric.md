# Rubric: APOE risk genotype and single-nucleus transcription in the human entorhinal cortex

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Empty-droplet calling on unfiltered matrices | DropletUtils `emptyDrops` with knee-based lower bound | Any statistical empty-droplet method passes; a fixed UMI cut alone scores 0.5 | 3 | step 1 |
| T2 | Tool | Doublet detection | scDblFinder, per sample | Any doublet-scoring method passes | 3 | step 2 |
| T3 | Tool | Per-sample adaptive QC | MAD-based outlier calls per sample on mito %, library size, genes detected | Adaptive per-sample thresholds pass; fixed global thresholds score 0.5 | 3 | step 3 |
| T4 | Tool | Feature selection / reduction | Deviance feature selection + binomial deviance residual PCA (GLM-PCA approximation) | HVG + PCA passes; exact scores full | 1 | step 5 |
| T5 | Tool | Correction for donor/sample effects in the embedding | harmony on sample_id | Any integration across samples passes | 3 | step 6 |
| T6 | Tool | Graph clustering | SNN graph + walktrap | Any graph-based community clustering passes | 1 | steps 7, 11 |
| T7 | Tool | Cluster-level QC to remove low-quality/doublet clusters | Cluster medians against class-specific cutoffs, then re-processing | Any cluster-level removal of low-quality or doublet-driven clusters followed by re-embedding passes | 3 | steps 9–10 |
| T8 | Tool | Two-level annotation | Broad types, then per-type subclustering of glia | Any hierarchical (broad then fine) annotation passes | 3 | steps 12–13 |
| T9 | Tool | Composition test | crumblr CLR + dream with covariates | Any compositional test at donor level with covariates passes; per-cell chi-square fails | 3 | step 18 |
| T10 | Tool | DE unit and method | Donor × cluster pseudobulk, edgeR/limma `voomLmFit` with sample weights and blocking | Donor-level pseudobulk with a negative-binomial or limma-voom model passes; cell-level tests score 0 | 5 | steps 19–20 |
| T11 | Tool | Functional enrichment | GO over-representation (clusterProfiler `compareCluster`/`enrichGO`) for up and down sets separately | Any GO/pathway ORA or GSEA passes | 3 | step 23 |
| T12 | Tool | Maturation ordering | TSCAN MST on subcluster centroids | Any trajectory or pseudotime method on the Oligo+OPC lineage passes | 3 | step 24 |
| T13 | Tool | Overlap with external AD DEGs [paper≠code] | Paper: one-sided Fisher's exact test, overlaps called at FDR < 0.05 (Results §2.7). Code: one-sided Fisher's exact test, raw p-values only, no adjustment (`DE_gene_set_enrichment.R:54`). Figures follow: undeterminable (Fig S46–S47, Table S15 not supplied). | Any over-representation test passes | 1 | step 25 |
| T14 | Tool | Cell–cell communication [paper≠code] | Paper: LIANA+ rank aggregate per sample, `use_raw=True` (Methods §Cell-cell communication). Code: LIANA+ rank aggregate per sample, `use_raw=False` (`04_liana_mofa_run.py:52`). Figures follow: undeterminable (Fig S43, Table S16 not supplied). | Any LR inference by sample passes | 1 | step 26 |
| T15 | Tool | Relationship among subpopulations | Hierarchical clustering (ward.D2) of subcluster pseudobulk log-CPM profiles; tree reused for the composition tree test | Any hierarchical ordering of subpopulations passes | 1 | step 16 |
| P1 | Param | Empty-drop lower bound | barcodeRanks knee + 100 (206–984 UMI); manual 200 for 6 low-quality curves | Data-driven lower bound per sample | 1 | step 1 |
| P2 | Param | Empty-drop FDR | ≤ 0.001 [code-only] | 0.001–0.01 | 1 | step 1 |
| P3 | Param | Per-sample MAD cutoff | 3 MAD; mito higher; sum and detected lower on log scale | 2.5–5 MAD | 1 | step 3 |
| P4 | Param | Doublets at nucleus level [paper≠code] | Paper: scored with scDblFinder and 10,820 doublets removed per nucleus, leaving 149,923 (Methods §droplet QC). Code: scored but not removed per nucleus; used via cluster median doublet score > 0.5 at cluster QC (`02_droplet_QC.R:313,443`; `09_cluster_QC.R:68`). Figures follow: code (140,119 post-QC count includes doublets). | Either removing doublets or flagging them passes; ignoring doublets entirely scores 0 | 1 | steps 2, 9 |
| P5 | Param | Number of selected genes (main) | 2,000 | 1,000–5,000 | 1 | step 5 |
| P6 | Param | Number of PCs | 100 | 30–100 or justified | 1 | step 5 |
| P7 | Param | Integration batch key | sample_id (= donor) | Donor or sample; round-only scores 0.5 | 3 | step 6 |
| P8 | Param | Clustering resolution selection | k swept 10–30, chosen by mean silhouette (k = 13) | Any principled resolution sweep | 1 | step 11 |
| P9 | Param | Cluster QC cutoffs [paper≠code] | Paper: class-specific (neuron vs glia) median + 3 MAD for sum, detected and mito %; doublet score median 0.5 (Methods §preliminary clustering). Code: class-specific; median − 1 MAD lower bound for sum and detected, median + 3 MAD for mito %, doublet score median 0.5 (`09_cluster_QC.R:68-70`). Figures follow: code (the paper's reported cutoffs are lower bounds). | Class-aware cutoffs score full; global cutoffs 0.5. Either side scores full pending the user's decision. | 1 | step 9 |
| P10 | Param | Subclustering features [paper≠code] | Paper: "similarly to the preliminary clustering", i.e. top 2,000 deviance genes, k = 10 (Methods §secondary clustering). Code: top 5,000 deviance genes, k = 10 (`25_sn_cluster_subtype.R:87`). Figures follow: code. | Any per-type re-selection of features | 1 | step 13 |
| P11 | Param | Br1289 handled | Detected sex-gene expression inconsistent with recorded sex; excluded from APOE analyses | Must detect and exclude or justify; including silently scores 0 | 3 | step 17 |
| P12 | Param | Composition model covariates | APOE carrier + Sex + Anc_Afr + Age + exp_round | Carrier plus at least sex, age and ancestry | 1 | step 18 |
| P13 | Param | Minimum nuclei per pseudobulk sample | 10 | 5–20 | 1 | step 19 |
| P14 | Param | Cluster eligibility for DE | ≥ 2 donors per carrier group | Any minimum-donor rule | 1 | step 19 |
| P15 | Param | DE covariates | Sex, Age, Anc_Afr (continuous), mito ratio of pseudobulk | Sex, age and ancestry required; mito covariate optional | 5 | steps 0a, 20 |
| P16 | Param | Batch handling in DE | exp_round as random block | exp_round as block or fixed covariate | 3 | step 20 |
| P17 | Param | Carrier contrast definition [paper≠code] | Paper: "E2+ vs. E4+" on a genotype-level model `~0 + APOE_syn + …`, contrast weights not given (Methods §DE). Code: mean of E3/E4, E4/E4 minus mean of E2/E2, E2/E3 (`01_Clusterwise_voomLmFit.R:92`). Figures follow: code. | Two-level carrier factor also passes | 3 | step 20 |
| P18 | Param | Significance threshold | BH FDR < 0.05 per cluster | FDR 0.05–0.1 | 3 | step 20 |
| P19 | Param | Gene filtering before DE | `filterByExpr` with design | Any expression filter | 1 | step 20 |
| P20 | Param | Ancestry-stratified model | carrier × ancestry groups, contrasts E4 vs E2 within AA and within EA, adjusted for sex, age | Within-ancestry carrier contrasts from a joint or stratified model | 3 | step 21 |
| P21 | Param | Sex-stratified model [paper≠code] | Paper: `~0 + carrier_Sex + Sex + Age + chrM ratio`; X/Y genes removed (Methods §DE). Code: `~0 + carrier_Sex + Age + chrM ratio`; X/Y genes removed (`05_Clusterwise_voomLmFit_Sex.R:74`). Figures follow: undeterminable (the designs give identical fits). | Within-sex contrasts; X/Y removal 0.5 credit alone | 1 | step 22 |
| P22 | Param | GO universe | All genes tested | Tested-gene background required for full score | 1 | step 23 |
| P23 | Param | Trajectory input | Oligo + OPC subset, re-embedded and integrated | Lineage subset required | 1 | step 24 |
| P24 | Param | Recurrent LR filter | magnitude_rank < 0.05 in ≥ 20/30 donors | Any cross-donor recurrence filter | 1 | step 26 |
| P25 | Param | Donor-composition check on clusters [paper≠code] | Paper: no donor-composition check described (Methods §preliminary clustering). Code: cluster removed if it holds nuclei from ≤ 5 donors or one donor contributes ≥ 50 % (`09_cluster_QC.R:283-297,350`). Figures follow: code (125,771 nuclei; 125,815 without the check). | Any check for donor-specific clusters passes. Either side scores full pending the user's decision. | 1 | step 9 |
| P26 | Param | Expression shown for selected DEGs | Covariate-adjusted pseudobulk expression (`cleaningY`, genotype terms protected, P = 4) [code-only] | Any covariate-adjusted or raw per-donor expression display passes | 1 | step 20a |
| R1 | Result | Nuclei after QC [paper≠code] | Paper: ~122,000 nuclei in final annotated set; 149,923 after doublet removal, then 140,119 after per-nucleus QC (Methods §droplet QC). Code: ~122,000 final; 140,119 after per-nucleus QC with doublets kept (`02_droplet_QC.R:443`). Figures follow: code. | ±20 %. Either side scores full pending the user's decision. | 1 | C R1, R4 |
| R2 | Result | Broad types found | Astro, Oligo, OPC, Micro, Macro, Vasc (Endo, PC, VLMC), Excit, Inhib | All of Astro, Oligo, OPC, Micro, Excit, Inhib, vascular present; Macro separate scores full | 3 | C R4 |
| R3 | Result | Number of fine subpopulations | 38 (Astro 5, Micro 5, Oligo 5, OPC 5, Macro 1, Vasc 3, Excit 8, Inhib 7) | 30–46, with ≥ 3 Oligo subpopulations | 3 | C R4 |
| R4 | Result | *APOE* expression highest in astrocytes | Astro (Astro.1) highest; lower in Micro/Macro/pericytes | Present/absent | 1 | C R6 |
| R5 | Result | Oligo subpopulations lower in E4+ | Oligo.1 and Oligo.2 (mature) decreased in E4+ | Direction for mature Oligo populations | 1 | C R7 |
| R6 | Result | Broad-type DEG ranking | Oligo most (178), then Astro (75), Excit (72), Inhib (22); Micro very few | Oligo ranked first; counts ±50 % | 5 | C R9 |
| R7 | Result | Fine-level DEG concentration | One oligodendrocyte subpopulation holds most DEGs (Oligo.3: 679 up, 343 down; 1,022 of 1,245) | One Oligo subpopulation with > 50 % of fine DEGs | 5 | C R11 |
| R8 | Result | Down genes in that subpopulation | *PLP1*, *MAG*, *MAL*, *MBP*, *SOX10*, *OPALIN*, *MAPT* | ≥ 3 named myelination genes down | 3 | C R12 |
| R9 | Result | Up genes in that subpopulation | *FOS*, *TLR2*, *STAT1*, *STAT4*, *LRRK2* | ≥ 2 named, or inflammatory/calcium-response theme | 3 | C R13 |
| R10 | Result | GO themes | Down: myelination, axon ensheathment, oligodendrocyte differentiation; up: response to calcium ion, synaptic/extracellular matrix | Myelination theme for down set required | 3 | C R12–R14 |
| R11 | Result | Astrocyte subpopulation shares down signature | Astro.3 down DEGs and myelination GO terms; *OPALIN* top | Present/absent | 1 | C R14 |
| R12 | Result | Lineage position | Affected Oligo subpopulation closest to OPC (OPC.5), non-myelinating; Oligo.1/2 most mature | Affected population placed between OPC and mature Oligo | 3 | C R15 |
| R13 | Result | Shared broad-type gene | *NPTXR* up in E4+ in Astro, Oligo, Excit | Present in ≥ 2 types | 1 | C R10 |
| R14 | Result | Ancestry-specific DEGs | Many AA-specific Astro DEGs (98); *JUP*, *RIPK2*; Oligo.3 AA/EA DEGs largely non-overlapping, some opposite | Non-overlapping AA vs EA DEG sets reported | 3 | C R16 |
| R15 | Result | Sex-specific DEGs | Many in males (948 broad; 1,830 in Oligo.3), ~none in females; *PRKCH* and *ITPA3* trend in opposite directions by sex | Male ≫ female, with caveat on female n | 1 | C R17 |
| R16 | Result | Overlap with Grubman 2019 [paper≠code] | Paper: down Oligo.3 E4+ genes enriched in AD-down Oligo genes at FDR < 0.05; up not enriched; AA-specific Oligo.3 down genes also enriched; Oligo.3 correlates best with Grubman Oligo o4 (Results §2.7). Code: same overlaps judged on raw one-sided Fisher p-values, no adjustment (`DE_gene_set_enrichment.R:54`). Figures follow: undeterminable (Fig S46–S47 not supplied). | Direction-specific overlap for down set. Either side scores full pending the user's decision. | 1 | C R18 |
| R17 | Result | Overlap with Blanchard 2022 [paper≠code] | Paper: down overlap (*PLP1*, *OPALIN*) called significant at FDR < 0.05; up set enriched in opposite-direction sets; no cholesterol genes (Results §2.7). Code: same overlaps judged on raw one-sided Fisher p-values, no adjustment (`DE_gene_set_enrichment.R:54`). Figures follow: undeterminable (Fig S46C not supplied). | Down-set overlap present. Either side scores full pending the user's decision. | 1 | C R19 |
| R18 | Result | Oligo.3 recurrent LR partner [paper≠code] | Paper: Oligo.3 source 115 / target 111; Excit.L2 frequent; 11 DEG-involved LR all with Oligo.3, from LIANA+ with `use_raw=True` (Results; Methods §Cell-cell communication). Code: same analysis with `use_raw=False` (`04_liana_mofa_run.py:52`). Figures follow: undeterminable (Fig S43, Table S16 not supplied). | Oligo.3 among DEG-involved LR pairs. Either side scores full pending the user's decision. | 1 | C R20 |
| R19 | Result | Analysed cohort | 30 donors after excluding Br1289: 14 E2+, 16 E4+; 21 M, 9 F; 14 AA, 16 EA | Exact counts if Br1289 excluded; ±1 donor otherwise | 1 | C R23 |
| C1 | Conclusion | *APOE* E4 effects converge on one immature/non-myelinating oligodendrocyte subpopulation | Oligo lineage, OPC-proximal subpopulation | Population class and direction must match | 5 | C C1 |
| C2 | Conclusion | E4 associated with reduced myelination/differentiation and an immune-reactive state in that subpopulation | Myelination down, inflammatory up | Direction must match | 5 | C C2 |
| C3 | Conclusion | Oligodendrocytes are the most affected broad type; microglia little affected | Oligo top | Direction must match | 3 | C C3 |
| C4 | Conclusion | Ancestry modifies the *APOE* effect | Distinct AA vs EA DEGs | Must report ancestry-dependent differences | 3 | C C4 |
| C5 | Conclusion | E4 myelination signature resembles AD oligodendrocyte changes in published data | Down-set concordance | Direction must match | 1 | C C5 |
| C6 | Conclusion | Effect likely indirect (low *APOE* in Oligo; astrocyte involvement) | Astrocyte-mediated hypothesis | Present/absent | 1 | C C6 |

Notes:
- Assumed starting layer for the agent under test: unfiltered per-library count matrices from GSE308007 (after Cell Ranger, before cell calling). Step 0 (Cell Ranger alignment and counting) is `[upstream]` and has no row. All rows above can be attempted with GSE308007 plus the donor table in background §3 and the public external datasets listed there.
- Rows an agent holding only GSE308007 cannot attempt: none in this table. Visium-dependent findings (ground_truth C R21, R22; steps 27–31: spatial domains, spatial DE, spatial registration, deconvolution, MOFA, spatial LR scoring) have no rows because they need GSE307990.
- Rows that also need public external data: T13, R16, R17, C5 (Grubman GSE138852 and its Oligo subcluster tables, and Blanchard 2022 supplementary DEG lists). Mark unscorable, not failed, if the agent did not obtain those data.
- Items marked `[code-only]` were not recoverable from the paper text and the paper does not contradict them: P2, P26. The values formerly marked code-only in P4, P10, P17 and P25 are now rows tagged `[paper≠code]` (next bullet).
- Paper-versus-code rows: T13, T14, P4, P9, P10, P17, P21, P25, R1, R16, R17, R18. Each states both sides; the user has still to decide which side the marker follows.
- Paper-versus-code steps with no rubric row (none added): step 0 (Cell Ranger reference 2020-A in paper, 2024-A in code; `[upstream]`); step 13 neuron subcluster names (preprint names in paper, renamed at code HEAD; rows match by markers); step 20a sex-plot adjustment model (code adds Ancestry, paper says ancestry not considered; Fig S38 branch, unscored).
- Rows sourced from branch steps are scored only if the agent attempted that branch and never count against the trunk score: T9, P12, R5 (step 18, Fig S33); P21, R15 (step 22, Fig S38); T13, R16, R17, C5 (steps 25 and 25a, Fig S46–S47); T14, P24, R18 (step 26, Fig S43).
- R-row numbers use the preprint's subcluster names (from Tables S6, S11, S13); the agent's own labels will differ, so match populations by marker genes and lineage, not by name.
- P11: the agent cannot know the true donor age; credit detection of the sex inconsistency and a reasoned decision.
- Weights reflect how much the conclusions depend on the item.
