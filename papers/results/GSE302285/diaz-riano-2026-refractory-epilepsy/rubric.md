# Rubric: Single-nucleus transcriptomics of paediatric refractory epilepsy cortex in Colombia

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Per-nucleus quality filtering on gene count and mitochondrial fraction | Seurat 5 subset on nFeature and percent.mt | Any equivalent per-nucleus QC passes | 3 | step 2 |
| T2 | Tool | Doublet detection and removal per sample | scDblFinder | Any doublet detector passes | 3 | step 3 |
| T3 | Tool | Cell-class assignment against an external reference of cell-type expression profiles | Pearson correlation of raw counts to Human Protein Atlas profiles, best match (scRANGE) | Any reference-based or marker-based annotation into the six classes passes; reference correlation to HPA scores full | 3 | step 5 |
| T4 | Tool | Removal of nuclei assigned to non-brain cell types | Done | Present/absent | 1 | step 5 |
| T5 | Tool | Same annotation applied to the external control data and only cells agreeing with the original labels kept | Re-classification + consistency filter | Any harmonisation of labels between RE and controls passes | 3 | steps 9–10 |
| T6 | Tool | Aggregation to pseudobulk per sample × cell class | Sum of raw UMI counts | Any per-sample aggregation passes; single-cell tests fail this row | 5 | step 12 |
| T7 | Tool | Count-based negative-binomial DE per cell class with sample as replicate | DESeq2 Wald test | edgeR/limma-voom on pseudobulk pass | 5 | step 15 |
| T8 | Tool | Log2 fold-change shrinkage | apeglm `lfcShrink` | Any LFC shrinkage passes | 1 | step 15 |
| T9 | Tool | Batch adjustment of pseudobulk counts between datasets [paper≠code] | Paper: ComBat-seq on neuronal pseudobulk only, neuronal DE on corrected counts. Code: ComBat-seq on neurons and glia, batch identical to RE/control, called "exploratory"; DE on raw or corrected counts. Figures follow: undeterminable (> 1,000 neuronal DEGs suggests raw counts). | Any explicit handling or explicit acknowledgement that dataset and condition are confounded passes | 3 | step 14 |
| T10 | Tool | Over-representation analysis of up and down DEGs separately per class | clusterProfiler GO (BP/CC/MF), KEGG, MSigDB Hallmark | Any ORA on GO plus a pathway database passes | 3 | step 17 |
| T11 | Tool | Comparison of DEGs with a curated epilepsy-gene list by category | Zhang et al. 2024 four categories | Any curated epilepsy-gene resource passes; category breakdown scores full | 3 | step 19 |
| T12 | Tool | Low-dimensional embedding of nuclei for display | t-SNE | Any embedding passes | 1 | steps 8, 11 |
| T13 | Tool | HiFi read alignment, SNV calling, SV calling (P024 genome) | minimap2; DeepVariant; NGSEP 4.3.1 | Any long-read aligner / SNV caller / SV caller passes | 3 | steps 24–26 |
| T14 | Tool | Variant annotation with population and clinical databases | ANNOVAR + VEP (ClinVar, dbNSFP, gnomAD, 1000G, RefGene) | Any annotator with ClinVar and gnomAD passes | 1 | step 27 |
| T15 | Tool | ACMG/AMP-based prioritisation and classification | Two-tier filters then ACMG | Any ACMG-based classification passes | 3 | step 28 |
| T16 | Tool | CNV scoring | ClassifyCNV | Any ACMG CNV scoring passes | 1 | step 29 |
| T17 | Tool | Protein structure prediction for a variant isoform | AlphaFold Server + TM-align | Any structure predictor passes | 1 | step 32 |
| T18 | Tool | [code-only] Cell–cell communication inference | CellChat v2 | Score only if attempted | 1 | step 22 |
| T19 | Tool | Reference genome for snRNA quantification | GRCh38-2020-A, STARsolo 2.7.11a | Unscorable if agent starts from GEO matrices | 1 | step 1 |
| P1 | Param | Minimum genes per nucleus [paper≠code] | Paper: ≥ 100 (excludes < 100). Code: > 100. Figures follow: undeterminable (immaterial). | 100–500 or justified | 1 | step 2 |
| P2 | Param | Maximum genes per nucleus [paper≠code] | Paper: ≤ 10,000 (excludes > 10,000). Code: < 10,000. Figures follow: undeterminable (immaterial). | 6,000–12,000 or justified | 1 | step 2 |
| P3 | Param | Maximum mitochondrial fraction | < 5 % | 1–10 % or justified | 3 | step 2 |
| P4 | Param | Doublet removal settings / seed | No arguments set (UNSPECIFIED); seed 123 [code-only] | Any | 1 | step 3 |
| P5 | Param | Counts used for correlation-based annotation [paper≠code] | Paper: raw UMI counts over 19,217 protein-coding genes against HPA nTPM profiles. Code: raw UMI counts over all genes shared with HPA against the HPA "Read count" column. Figures follow: undeterminable. | Justified alternative. Either side scores full pending the user's decision. | 1 | step 5 |
| P6 | Param | Assignment rule | Highest Pearson correlation | Justified alternative | 1 | step 5 |
| P7 | Param | Neuronal controls [paper≠code] | Paper: the 9 non-epileptic Pfisterer samples only; TLE samples excluded from DE. Code: all 17 Pfisterer samples in the pseudobulk, the 8 TLE labelled "Control". Figures follow: paper for control cell counts; undeterminable for DEG counts. | Must exclude TLE samples from the control group | 5 | step 9 |
| P8 | Param | Glial controls | 5 SCNNC donors | Any non-epileptic adult cortex glial reference passes | 3 | step 10 |
| P9 | Param | Exclusion of primary visual cortex nuclei from glial controls | Excluded (16,315 nuclei) | Region-matching of controls in any form passes | 3 | step 10 |
| P10 | Param | Replicate unit [paper≠code] | Paper: sample (6 RE incl. both P010 samples vs 9 neuronal / 5 glial controls). Code: sample (6 RE vs 17 neuronal "controls", 8 of them TLE / 5 glial controls). Figures follow: undeterminable. | Donor-level (5 RE) also passes if justified. Either side scores full pending the user's decision. | 5 | steps 12, 15 |
| P11 | Param | Genes retained for pseudobulk | Genes present in all samples; [code-only] ≥ 10 counts in ≥ 2 samples per class | Any low-count filter | 1 | steps 12, 15 |
| P12 | Param | Neurons and glia analysed separately, each against its own control set | Yes | Must match | 3 | step 15 |
| P13 | Param | DE model [paper≠code] | Paper: design including group (batch) and cell type. Code: `~ Group` (RE vs control) fitted separately per class. Figures follow: code (per-class counts fit per-class contrasts). | Per-class RE-vs-control contrast passes. Either side scores full pending the user's decision. | 3 | step 15 |
| P14 | Param | Multiple-testing correction | Benjamini–Hochberg | Any FDR control | 3 | step 15 |
| P15 | Param | DEG thresholds [paper≠code] | Paper: abs(log2FC) > 1 and padj < 0.01. Code: abs(shrunken log2FC) ≥ 1 and padj < 0.05. Figures follow: undeterminable (0.01 likelier; the lncRNA script uses it). | padj 0.01–0.05 and abs(log2FC) 0.5–1 pass | 3 | step 15 |
| P16 | Param | ORA significance | BH-adjusted p ≤ 0.05 | 0.01–0.1 | 1 | step 17 |
| P17 | Param | ComBat-seq covariates [paper≠code] | Paper: neuronal pseudobulk only; covariates not stated. Code: neurons and glia; batch = dataset (identical to RE/control); group = cell class. Figures follow: undeterminable. | Justified alternative. Either side scores full pending the user's decision. | 1 | step 14 |
| P18 | Param | Phenotype-driven variant filters | gnomAD AF ≤ 3 % (coding), < 1 % and CADD > 15 (non-coding); exclude ClinVar B/LB | Similar rarity filters pass | 1 | step 28 |
| P19 | Param | Genotype-driven variant filters | ClinVar P/LP or CADD > 20 or AlphaMissense P/LP; SNV QUAL > 40 | Similar | 1 | step 28 |
| R1 | Result | Nuclei per sample after QC | 4,043 (P018) – 7,281 (P024) | ±20 % per sample | 1 | R2 |
| R2 | Result | Share of nuclei assigned to a brain class [paper≠code] | Paper: ~83.5 % (29,053) "assigned reliably"; 334 non-brain. Code: no reliability threshold; all 28,889 post-QC nuclei classified, 28,555 brain-class (~98.8 %) and 334 non-brain. Figures follow: code (composition percentages use 28,889). | ±10 percentage points. Either side scores full pending the user's decision. | 1 | R3 |
| R3 | Result | Overall composition | Oligo 27.5 %, Exc 19.1 %, Micro 15.1 %, Astro 14.8 %, Inh 12.5 %, OPC 9.8 % | Each ±5 points; oligodendrocytes largest | 3 | R4 |
| R4 | Result | Oligodendrocyte share highly variable across samples | 4.5 % (P018) – 63.5 % (P025) | P018 lowest and P025 highest | 3 | R5 |
| R5 | Result | Low astrocyte share in P024 and P025 | Present | Present/absent | 1 | R5 |
| R6 | Result | Neuron:glia ratio range | 0.19 (P020) – 0.84 (P010F) | ±0.1; extremes in same samples | 1 | R5 |
| R7 | Result | Exc:inh share of neurons | ~60:40 in RE and controls | ±10 points | 1 | R9 |
| R8 | Result | Microglia relatively more abundant in RE than in control glia | ~10 points higher in every patient | Direction must match | 3 | R11 |
| R9 | Result | Neuronal DEG count | 1,304 (1,015 up, 289 down); exc 970/271; inh 776/163 | ±30 %; up > down; exc ≥ inh | 3 | R12 |
| R10 | Result | Most neuronal DEGs shared between exc and inh | 731 up / 145 down shared | Majority shared | 1 | R12 |
| R11 | Result | Glial DEG count | 1,160 (602 up, 558 down) | ±30 % | 3 | R15 |
| R12 | Result | Astrocytes have the most class-specific glial DEGs, mostly down | 64 up / 169 down | Astrocytes top; down > up | 3 | R15 |
| R13 | Result | Neuronal up-genes enriched for homophilic cell adhesion / protocadherins in excitatory neurons | Present | Term family present | 3 | R13 |
| R14 | Result | Taste receptor (*TAS2R*) genes up in excitatory neurons and enriched (sensory perception / taste) | Present; *TAS2R14* among them | ≥ 3 *TAS2R* genes up | 3 | R13, R19 |
| R15 | Result | Glucuronidation / uronic acid metabolism down in excitatory neurons | Present | Present/absent | 1 | R13 |
| R16 | Result | Glial down-genes enriched for ion transport, neurotransmitter transport/secretion and synaptic signalling, mainly in astrocytes and oligodendrocytes | 217 terms, 206 for down; astrocytes 150 | Themes present and astrocytes dominant | 5 | R16 |
| R17 | Result | GABA-A receptor and synaptic-release genes down in glia | *GABRA1*, *GABRG2*, *GAD2*, *BAIAP3*, *CPLX1*, *GRIN1*, *RAB3A*, *SYT7*, *VGF* | ≥ 4 of these down | 3 | R19 |
| R18 | Result | Few glial up-terms; taste receptor activity in OPC; KEGG taste transduction in oligodendrocytes | 11 up terms; FE 4.94 | Present/absent | 1 | R17 |
| R19 | Result | Hallmark TNF-α/NF-κB and hedgehog in astrocytes | Present | Present/absent | 1 | R17 |
| R20 | Result | Neuronal DEGs in epilepsy-gene list | 123 (11/15/40/57 by category) | ±30 %; category 4 largest | 3 | R14 |
| R21 | Result | Glial DEGs in epilepsy-gene list | 154 (18/14/42/80); astrocytes 108, oligo 91, OPC 75, microglia 66 | ±30 %; astrocytes most | 3 | R18 |
| R22 | Result | No epilepsy gene changes in opposite directions between classes | None opposite | Must match | 1 | R14, R18 |
| R23 | Result | *HCN1*, *KCNG2*, *KSR2* down in astrocytes; *RASA4* up in neurons | Present | Each scored ¼ | 1 | R19 |
| R24 | Result | Cells group by cell type, not study, in joint embedding | Present | Present/absent | 1 | R20 |
| R25 | Result | P024 SNV count and heterozygosity | 3,537,724; 57.14 % het | ±15 % | 1 | R21 |
| R26 | Result | Prioritised SNVs | *SPEN* p.Ser1247Ile VUS; *ACADS* p.Arg46Gln likely pathogenic | Each found | 3 | R22 |
| R27 | Result | Indel/SV totals [paper≠code] | Paper: 233,302 deletions, 237,411 insertions; ~23 % het; < 1,000 events > 1 kbp. Code (FigureS7A.R): same totals; ~45–48 % het; 2,477 events ≥ 1 kbp; 36 inversions. Figures follow: code for Supp. Fig. S7A, paper for the text. | Totals ±20 %; het share not scored | 1 | R23 (steps 26, 30) |
| R28 | Result | *GPRIN1* 24 bp in-frame deletion, VUS | Present | Present/absent | 3 | R24 |
| R29 | Result | SV–DEG overlap | 501 del + 508 ins overlap 616 DEGs | ±30 % | 1 | R26 |
| R30 | Result | *RASA4* 3,169 bp het deletion removing exon 17 | Present | Present/absent | 3 | R27 |
| R31 | Result | *HCN1* 293 bp 3′UTR insertion | Present | Present/absent | 3 | R28 |
| R32 | Result | Agreement between the new class labels and the original labels of the control datasets | Neuronal 89.4–97 % (controls), 92.8–97 % (TLE); glial 80–99 % | ±10 points | 1 | R7, R10 |
| R33 | Result | Size of the control sets used [paper≠code] | Paper: 35,530 excitatory and 19,545 inhibitory control neurons (9 samples); 91,918 control glia (5 donors) after removing 16,315 primary visual cortex nuclei. Code (repository annotation tables): same neuronal counts for the 9 controls, but all 17 Pfisterer samples carried forward; 92,032 control glia. Figures follow: undeterminable for the glial count. | ±20 % | 1 | R8, R10 |
| C1 | Conclusion | Glial cells show clearer dysregulation of synaptic transmission than neurons (contrary to the neuronal expectation) | Glia > neurons for synaptic/transport terms; mostly downregulation | Direction must match | 5 | C1 |
| C2 | Conclusion | Taste-receptor upregulation in excitatory neurons linked to neuroinflammation | Up in excitatory neurons | Direction must match | 3 | C2 |
| C3 | Conclusion | Larger microglial share consistent with neuroinflammation, without cytokine/interleukin upregulation in microglia | Higher in RE | Direction must match | 3 | C3 |
| C4 | Conclusion | Some neuronal DEGs may reflect paediatric vs adult age (control confound) | Acknowledged | Any explicit discussion of the age/dataset confound passes | 3 | C4 |
| C5 | Conclusion | Long-read SVs in DE genes (*RASA4*, *HCN1*) are candidate links between genotype and expression | Present | Present/absent | 3 | C5 |
| C6 | Conclusion | Results are exploratory given public adult controls | Acknowledged | Any explicit caveat passes | 1 | C6 |

Notes:
- Assumed starting layer for the agent under test: per-sample count matrices from GEO GSE302285 (already mapped and cell-called by the authors). T19 is for an `[upstream]` step and is unscorable, not failed, for an agent that started from the matrices. Whether the GEO matrices are pre- or post-filtering was not verified; if they turn out to be post-QC, R1 and P1–P4 become unscorable too.
- Rows an agent holding only GSE302285 can attempt: T1, T2, T3, T4, T12, P1–P6, R1–R6, R24 (RE part only). Every DE, enrichment and epilepsy-gene row (T5–T11, P7–P17, R7–R23, R32–R33, C1–C4) needs the public control datasets (Pfisterer et al. 2020; HCA SCNNC), the epilepsy-gene list (Zhang et al. 2024) and a cell-type reference; mark them unscorable if the agent had no access to these. Genome rows (T13–T17, P18–P19, R25–R31, C5) need the HiFi reads from SRA PRJNA1291721, which are not in the GEO supplementary files, and R29–R31 and C5 also need the DE results.
- Items marked `[code-only]` were not recoverable from the paper text (P4 seed, P11 second filter, T18).
- Rows sourced from branch steps (T12, T17, T18, R24) are scored only if the agent attempted that branch and never count against the trunk score.
- P15 and T9: paper and code disagree (padj 0.01 vs 0.05; ComBat-seq on neurons only vs both, with DE input unresolved). Accept either value; see review_log.md.
- R27: the paper's heterozygous percentages and the counts hard-coded in FigureS7A.R disagree (ground_truth step 30); only the totals are scored.
- R14 of ground_truth C (class-specific neuronal epilepsy genes) is not scored because the paper and the repository table disagree on which class has 24 vs 5.
- Paper-versus-code rows: T9, P1, P2, P5, P7, P10, P13, P15, P17, R2, R27, R33. Each states both sides; the user has still to decide which side the marker follows.
- Of these, P7 already follows the paper (TLE samples must be excluded, so an agent copying the code's 17-sample control set fails it); R27 already scores only the totals, on which both sides agree. The others accept either side.
- Paper-versus-code differences with no rubric row (none added): step 19, class-specific neuronal epilepsy DEGs (paper 5 excitatory-only / 24 inhibitory-only; repository table the reverse); step 9, TLE excitatory neuron count (22,464 vs 24,427); step 14, the glial ComBat-seq parser that would merge microglia into OPC. Code-only branches (steps 4, 18, 21–23) keep their `[code-only]` tag and are not tagged `[paper≠code]`, as they do not change the trunk score.
- Result rows R9–R23 and C1–C4 depend on the unresolved DE settings (P7, P10, P13, P15, T9/P17) but state only the published numbers, so they are not tagged.
- Weights reflect how much the conclusions depend on the item.
