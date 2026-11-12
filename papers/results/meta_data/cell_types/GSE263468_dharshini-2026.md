# GSE263468 — Dharshini et al. 2026

**Molecular signatures of resilience to Alzheimer's disease in neocortical layer 4 neurons.**
*Nature Communications* (2026) 17:2223. doi:10.1038/s41467-026-68920-4

Source: [`papers/results/GSE263468/dharshini-2026-layer4-resilience/`](../../GSE263468/dharshini-2026-layer4-resilience/)

## Study design

| | |
|---|---|
| Regions | BA9 (prefrontal, early-affected), BA7 (precuneus, early-affected), BA17 (primary visual, late-affected) |
| Donors | 46 (42 BA9, 15 BA7, 24 BA17; cohorts only partially overlap) |
| Samples | 243 (184 Drop-seq, 59 10x), 37 batches, NeuN FANS |
| Pathology groups | Low 18 donors, Intermediate 10, High 18; Braak 0–VI, ABC/NIA-AA + CERAD |
| Nuclei post-QC | **424,528** (362,224 neuronal, 62,304 non-neuronal) |
| Per region | BA9 288,030 · BA7 72,088 · BA17 64,410 |
| Spatial | Xenium 765,992 cells post-QC (16 sections, 4 AD + 4 control); Visium 16 sections |
| Annotation | Leiden (correlation distance) + Harmony; subtypes kept only at silhouette ≥ 0.8; **manual naming** from canonical subclass marker + 1–3 top markers |
| Reference atlases | SEA-AD DLPFC (Gabitto 2024) with BICCN subclass/supertype labels; scANVI projection onto SEA-AD, Green 2024, Mathys 2023, Jorstad 2023 |
| Composition stats | scCODA 0.1.9 (credible at PIP > 0.95, shown if abs(log2FC) > 0.1) and GLMM (glmmTMB), **BA9 and BA17 only** |
| DGE | MAST + lme4 mixed model, bootstrap, pyDESeq2 pseudobulk, hdWGCNA. 986 high-confidence genes at cluster level, 962 at BICCN subclass level, 460 overlapping |

> **Per-cluster nuclei counts are not published.** Fig. 5b and Supp. Fig. 9a plot them, but no values are printed. The sole exception is Ex5 in BA9. Counts per cluster exist only inside Supplementary Data 4.

## Major cell classes

| Cell type (authors' label) | N nuclei | Changes identified | Source |
|---|---|---|---|
| Neurons (aggregate) | 362,224 | NeuN-enriched; ~85% of post-QC nuclei | Results §1; Fig. 1b |
| **Excitatory neuron** (*SLC17A7*) | 282,930 | Cluster abundances differ between association cortices and BA17; more DE genes in BA9 than BA17, and in 'late' than 'early' | Results §1, §4; Fig. 1c,e,h; Fig. 5b,c |
| **Inhibitory neuron** (*GAD1*) | 79,294 | "All inhibitory clusters were well represented across the three regions"; specific SST clusters vulnerable (In4, In6) | Results §1, §3; Fig. 1c,e,i; Fig. 4a |
| **Astrocyte** (*FGFR3, AQP4, GFAP*) | 14,691 | no change reported | Results §1; Fig. 1c,e |
| **Microglia** (*CSF1R, CX3CR1, CD163*) | 5,071 | no change reported | Results §1; Fig. 1c,e |
| **Oligodendrocyte** (*PLP1, MOG*) | 36,589 | no change reported | Results §1; Fig. 1c,e |
| **OPCs** (*PDGFRA, CSPG4*) | 5,770 | no compositional change reported; express *KCNIP4* | Results §1; Fig. 1c,e, 7a |
| **Vascular** (*CLDN5/FLT1*, *NOTCH3*, *CYP1B1/COL15A1*) | 183 | no change reported; **not subclassified further** "due to their relatively low nucleus numbers" | Results §1; Fig. 1c; Methods |

## Excitatory neuron subtypes (18)

Layer assignment in brackets is the authors' BICCN-based mapping (Fig. 2c). No N reported for any cluster except Ex5.

| Cell type (authors' label) | Layer | N | Changes identified | Source |
|---|---|---|---|---|
| **Ex1 : CUX2-SERPINE2-LAMP5** | L2/3 IT | not reported | One of the L2/3 IT clusters "previously identified as vulnerable" with more DE genes across regions and stages; 15–27% of high-confidence DE genes shared across ≥2 conditions. Discussion notes only "trends but not robust changes" in L2/3 IT | Fig. 5b,d; Discussion |
| **Ex2 : CUX2-RORB-GLIS3-LRRC2** | L2/3 IT | not reported | **Prototype vulnerable subtype.** Majority of BA17 DE genes upregulated, especially early; *CSMD1, GRIN2A, PTPRT* up early in BA17. ***KCNIP4* downregulated during stages of cell death.** KCNIP4 protein intensity **lower** in supragranular L2/3 neurons at intermediate and high stages vs control (n = 6/group, ANOVA + Tukey). hdWGCNA modules Ex2-M1–M6 | Results §4–6; Fig. 5b,d; 6a–c; 7b–d |
| **Ex3 : CUX2-RORB-GLIS3-SV2C** | L2/3 IT | not reported | **Vulnerable in BA9.** Deep L3 *SV2C* neurons; scCODA high vs low **log2FC −0.48, PIP 0.99**. Authors caution the change is "less robust and consistent across the analyses" | Results §3; Fig. 4a; Supp. Data 5 |
| **Ex4 : CUX2-RORB-COL5A2-CLMN** | L2/3 IT | not reported | no change reported | Fig. 1f,j |
| **Ex5 : RORB-CUX2-EYA4-LAMA3** | L4 IT | **7,943 (4.36%) of 182,140 excitatory cells in BA9** | **The resilient population — see below** | Results §1–6 |
| **Ex6 : RORB-MME** | L4 IT | not reported | **Regional, not disease.** Overrepresented in BA9, "rare in BA17"; sits at the L4/L3 boundary. RNAscope validated; "*MME*-expressing excitatory neurons were not identified in BA17". Maps to SEA-AD L4 IT_4 | Results §2,3; Fig. 3a,b,e,f |
| **Ex7 : RORB-GABRG1** | L4 IT | not reported | **Regional, not disease.** Overrepresented in BA9, more abundant there than Ex6; underrepresented in BA17. RNAscope validated. Maps to SEA-AD L4 IT_2 | Results §2,3; Fig. 3a,b,e |
| **Ex8 : RORB-TLL1-TMTC4** | L5 IT | not reported | Reduced relative abundance in BA17, GLMM **p = 0.02** (not significant after FDR) | Fig. 4b; Results §3 |
| **Ex9 : RORB-TLL1-PCP4-MID1** | L5 IT | not reported | no change reported | Fig. 1f,j |
| **Ex10 : RORB-TLL1-PCP4-TYR** | L5 IT | not reported | no change reported | Fig. 1f,j |
| **Ex11 : RORB-ADGRL4** | L5 IT | not reported | Reduced relative abundance in BA17, GLMM **p = 0.01** (n.s. after FDR) | Fig. 4b |
| **Ex12 : THEMIS-PRRX1** | L6 IT | not reported | Reduced relative abundance in BA17, GLMM **p = 0.01** (n.s. after FDR); 15–27% of high-confidence DE genes shared across ≥2 conditions | Fig. 4b; Fig. 5d |
| **Ex13 : THEMIS-POSTN** | L6 IT Car3 | not reported | Reduced relative abundance in BA17, GLMM **p = 0.05** (n.s. after FDR) | Fig. 4b |
| **Ex14 : FEZF2-HTR2C** | L5/6 NP | not reported | No disease change. The **only excitatory cluster that does not express *KCNIP4*** | Results §6; Fig. 7a |
| **Ex15 : FEZF2-ADRA1A** | L5 ET | not reported | no change reported | Fig. 1f,j |
| **Ex16 : FEZF2-SYT6** | L6 CT | not reported | No compositional change; has its own shared-DE-gene panel | Fig. 5d |
| **Ex17 : FEZF2-ZFHX3-SEMA3D** | L6b | not reported | no change reported | Fig. 1f,j |
| **Ex18 : FEZF2-ZFHX3-SCUBE1** | L6b | not reported | no change reported | Fig. 1f,j |

### Ex5 — the resilience finding in full

| Finding | Values as printed |
|---|---|
| Markers | *CUX2*+ *RORB*+ with high *CUX1*; top markers **EYA4, KCNH8, LAMA3, VAV3, KCNIP1, TRPC3** |
| Distribution | Overrepresented in BA17, underrepresented in BA9; in BA17 L4 forms a density gradient, denser deep with a sharp L5 boundary |
| **scCODA, high vs low pathology** | **BA9 log2FC 1.75; BA17 log2FC 0.46** (both PIP 1.0); BA9 Int vs Low log2FC 0.81 |
| **GLMM** | **BA9 FDR 0.008** (estimate 1.28, p 0.0014); **BA17 p = 0.06** (estimate 0.70) |
| Robustness (≥500 genes, BICCN labels) | L4 IT still relatively increased: BA9 log2FC 0.21, BA17 log2FC 0.33 |
| Robustness (small-cell bias) | 62,498 nuclei with 200–300 genes; 48,849 (78%) reassigned at 0.99 probability; "the relative preservation of Ex5 neurons remained statistically significant" |
| DE direction | In BA9 "most DE genes were downregulated, **except for Ex5, where over 50% were upregulated in the 'early' stages**" |
| Shared DE genes BA9↔BA17 | 19 at early stages, 9 at late |
| Genes up early in both regions | *CSMD1, GRIN2A, GRM7, PTPRT, KCNIP4, SLC24A2, UBE2E2, LINGO2, TAFA1, TAFA2, AUTS2*; plus *NRG3, FGF14, NCAM2* |
| hdWGCNA resilience modules | BA17 **M2** (hubs *KCNIP4, CADM2, NRG3, ADGRB3, NRXN1, NALF1, NEGR1, FGF14, TENM2, CUX1*) and **M3** (*PTPRD, LRRC4C, CNTN5, RORA, ANKS1B, NLGN1, RALYL, IQCJ−SCHIP1, SNTG1, RIMS2*); BA9 M2, M3, M4 |
| *KCNIP4* | Consistently increased as disease progressed (BA9 early logFC 1.28, BA17 early 0.28; late negative) |
| Protein validation | KCNIP4 intensity **higher** in L4 EYA4+ neurons at intermediate stages vs control in BA17 (n = 6 donors/group, ~250 neurons per case) |
| Cross-dataset frequency (scANVI) | Jorstad BA17 63,870 (34.42%) of 185,565; SEA-AD DLPFC 2,152 (0.33%) of 660,751; Green 19,360 (3.03%) of 637,968; Mathys 3,361 (3%) of 112,143 |
| Conclusion | "the Ex5 subtype is particularly resilient, becoming increasingly prominent as neighboring neurons degenerate" |

## Inhibitory neuron subtypes (19)

No N reported for any cluster.

| Cell type (authors' label) | Changes identified | Source |
|---|---|---|
| **In1 : LHX6-PVALB-CLMN** | no change reported | Fig. 1g,j |
| **In2 : LHX6-PVALB-MEPE** | no change reported | Fig. 1g,j |
| **In3 : LHX6-PVALB-COL15A1** | no change reported | Fig. 1g,j |
| **In4 : LHX6-SST-MSR1** | **Vulnerable in BA9.** Authors note the change is "less robust and consistent across the analyses and annotation methods" | Results §3; Fig. 4a |
| **In5 : LHX6-SST-SPON1** | no change reported | Fig. 1g,j |
| **In6 : LHX6-SST-SLC9A2** | **Vulnerable in BA17.** Same robustness caveat | Results §3; Fig. 4a |
| **In7 : LHX6-SST-B3GAT2** | no change reported | Fig. 1g,j |
| **In8 : LHX6-SST-SEL1L3** | no change reported | Fig. 1g,j |
| **In9 : LHX6-SST-NPY** | no change reported | Fig. 1g,j |
| **In10 : ADARB2-LAMP5-KIT** | no change reported | Fig. 1g,j |
| **In11 : LHX6-ADARB2-LAMP5-HCRTR2** | no change reported in text | Fig. 1g,j |
| **In12 : ADARB2-LAMP5-NDNF** | No disease change reported here. Spatially restricted to L1. (L1 NDNF/RELN vulnerability in the Introduction is cited from other studies) | Supp. Fig. 4a |
| **In13 : ADARB2-SYT6** | no change reported in text | Fig. 1g,j |
| **In14 : ADARB2-SEMA3C** | no change reported | Fig. 1g,j |
| **In15 : ADARB2-VIP-DACH2** | no change reported | Fig. 1g,j |
| **In16 : ADARB2-VIP-TAC3-NRP1** (Supp. Data 3: `In16:[ADARB2-VIP-TAC3]`) | no change reported | Fig. 1j |
| **In17 : ADARB2-VIP-ABI3BP** | no change reported | Fig. 1g,j |
| **In18 : ADARB2-VIP-EXPH5** | no change reported | Fig. 1g,j |
| **In19 : ADARB2-CALB2-SCML4** | no change reported | Fig. 1g,j |

## Glial states (10)

Main-text and figure names differ slightly; both given. No N reported.

| Cell type (authors' label) | Parent | Changes identified | Source |
|---|---|---|---|
| **SLC1A2/WIF1 (homeostatic)** — Fig. 1k `SLC1A2-WIF1` | Astrocyte | no change reported. "Glial cell states closely matched those from previous studies" | Results §1; Fig. 1k |
| **SLC1A2/SMTN** — `SLC1A2-SMTN` | Astrocyte | no change reported | Fig. 1k |
| **GFAP/CHI3L1/OSMR (reactive)** — `GFAP-OSMR` / `Astro-GFAP-OSMR` | Astrocyte | no change reported | Fig. 1k |
| **GFAP/AQP1/VCAN (reactive)** — `GFAP-VCAN` | Astrocyte | no change reported | Fig. 1k |
| **CX3CR1 (homeostatic)** | Microglia | no change reported | Fig. 1k |
| **AIF1 (reactive)** | Microglia | no change reported | Fig. 1k |
| **CACNA1B (reactive)** / `Microglia-Reactive-CACNA1B` | Microglia | No disease change. The one microglial state expressing *KCNIP4*, "characterized by high expression of synapse-related genes" | Results §6; Fig. 7a |
| **CD163 (reactive)** | Microglia | no change reported | Fig. 1k |
| **OPALIN (myelinating)** | Oligodendrocyte | no change reported | Fig. 1k |
| **COL18A1** | Oligodendrocyte | no change reported | Fig. 1k |

## BICCN subclass labels applied to the authors' own nuclei

A parallel annotation layer (nuclei with ≥500 genes). These are BICCN/SEA-AD names, not names these authors coined, but the authors assigned and analysed them. No N reported.

| Subclass | Changes identified | Source |
|---|---|---|
| **L4 IT** | **Relatively increased in high-pathology cases in both regions**: scCODA BA9 log2FC 0.21, BA17 0.33. GLMM BA9 p 0.03, FDR 0.09; BA17 p 0.08 | Supp. Fig. 7a,b |
| **L2/3 IT** | No credible compositional change. Most high-confidence DE genes of any subclass | Supp. Figs 7, 10 |
| **L5 IT** | **Vulnerable in BA9**; in BA17 decreased, GLMM p 0.040 (n.s. after correction) | Results §3; Supp. Fig. 7a,b |
| **L6 IT** | Decreased in BA17, GLMM p 0.018 (n.s. after correction) | Supp. Fig. 7b |
| **L6 IT Car3** | Decreased in BA17, GLMM p 0.054 (n.s. after correction) | Supp. Fig. 7b |
| **Pax6** | Decreased in BA17, GLMM p 0.009 (n.s. after correction) | Supp. Fig. 7b |
| L5/6 NP, L5 ET, L6 CT, L6b | no change reported | Supp. Figs 7, 10 |
| Pvalb, Chandelier, Sst, Sst Chodl, Lamp5, Lamp5 Lhx6, Sncg, Vip | no change reported | Supp. Fig. 7 |

## Discrepancies and caveats

- **Total nuclei profiled: 655,407 vs 665,407.** Results §1 and Fig. 1a/b say 655,407; Methods says 665,407 after empty-droplet removal. Post-QC 424,528 is consistent throughout.
- **Label variants.** Fig. 1j prints `In16 :ADARB2-VIP-TAC3-NRP1`; Supp. Data 3 writes `In16:[ADARB2-VIP-TAC3]`. Astrocyte states are named three different ways across text, Fig. 1k and Supp. Data 3. Supp. Data 7 contains the typo `Ex14:/FEZF2-HTR2C]`.
- **Donor counts entering Fig. 4** differ between the figure legend (BA9 17/10/15, BA17 7/5/12) and Supplementary Data 4 (BA9 15/10/15, BA17 4/5/12, after excluding donor-region combinations with <500 nuclei).
- **Supp. Fig. 7b L4 IT statistics**: the quoted p = 0.03 / FDR = 0.09 correspond to the High vs Intermediate coefficient in Supp. Data 6; High vs Low is p = 0.015, FDR = 0.25.
- **Supplementary Data 7 `BA17_Late_subclass`** duplicates `BA9_Late_subclass` with reversed signs and BA9 column headers — an apparent copying error, so BA17 late subclass-level DE results may not be usable.
- **All composition results are relative.** The authors frame Ex5 as "relatively increased… as other neuronal subtypes are lost", not as an absolute increase. No absolute density or stereological quantification is given.
- **No glial disease changes are reported at all** — no composition test, no DGE, no vulnerability finding for astrocytes, microglia, oligodendrocytes, OPCs or vascular cells.
- **BA7 has no disease analysis.** It contributes nuclei but no scCODA, GLMM or DGE comparison.
- Asterisk-to-cluster mapping in Fig. 4a could not be resolved from the converted figure, so only clusters named in prose or in the Fig. 4b legend are listed as changed.

## Excluded — not this study's own cell types

SEA-AD, Jorstad, Green and Mathys supertype labels (L4 IT_1–8, L2/3 IT_x, Pvalb_x, Vip_x …); the mouse L4/5 IT cluster (Fig. 3c); Allen Human Brain Atlas ISH (Fig. 3g,h); and the L1 NDNF/RELN and L2/3 CUX2/COL5A2 vulnerability statements in the Introduction, which are cited from refs 2, 7, 8. These were used to validate the authors' labels, not to define them.
