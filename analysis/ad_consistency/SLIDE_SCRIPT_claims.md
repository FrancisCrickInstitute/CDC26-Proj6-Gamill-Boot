# Speaking script: the two claims slides

Deck: https://claude.ai/artifact/Ld8s5oE2r2BWQBujyHfWLF
Slides 14 and 15 as of 13 Nov 2026. About 75 seconds each at a normal pace.

---

## Slide 14 · Result: do the claims hold when pooled?

**Say**

We wanted to know whether published findings survive once the studies are pooled.

First, what we mean by a claim. A claim is one gene, in one cell type, going one direction, in one comparison.

The examples are on the right. NFKBIA is up in endothelial cells in AD. P2RY12 is down in microglia in AD. HSPA1A is up in capillaries in AD. RELN is down in neurons in preclinical AD. And APOE is up in pericytes in Down syndrome AD against early-onset AD.

We collected 42 of these from five papers. Twenty-six compare AD with control. Eleven compare preclinical AD with control. Five are Down syndrome AD contrasts.

We did not extract or test these by hand. We wrote a claims-to-code skill. The agent reads the paper, pulls out the claims, reruns the authors' code or mirrors their method where there is no code, and scores every claim.

The Sankey follows each claim through three tests. Read it left to right.

On the left are the claims by paper. The second column tests each claim in its own study, on the original data: 35 of 42 are supported. The third column repeats that on the cells kept after integration: 34. The last column is the final integrated dataset: 31.

Green means the expected direction with a nominal P below 0.05. Blue means the direction is right but the test is not significant. No claim flips direction.

One caution. This is support within a study, not independent replication. Sixteen of these claims can only be tested in the study they came from.

**Numbers to have ready**

| Stage | Supported | Direction only |
|---|---|---|
| Within study, original data | 35 | 7 |
| Within study, integrated data | 34 | 8 |
| Final integrated data | 31 | 11 |

n = 42 claims: Chia 2, Grubman 10, Estrella 14, Farrell 5, Rodriguez 11. Source: `results/final_sankey/stage_counts.json`.

**Example claims on the slide**

| Claim | Paper | Outcome |
|---|---|---|
| NFKBIA up, endothelium, AD / control | Grubman 2019 | Supported at every stage |
| P2RY12 down, microglia, AD / control | Grubman 2019 | Supported at every stage |
| HSPA1A up, capillary endothelium, AD / control | Estrella 2026 | Supported at every stage |
| RELN down, inhibitory and excitatory neurons, preclinical AD / control | Rodriguez 2025 | Supported at every stage |
| APOE up, pericytes, DSAD / EOAD | Farrell 2025 | Supported at every stage |

Source: `added_claims/claims.csv` and `results/final_sankey/claim_transitions.csv`.

**If asked**

- *Do all the examples hold?* The five on the slide do. Two that lose nominal support in the final integrated data are MSR1 up in microglia (Chia 2025) and CD86 down in microglia (Grubman 2019). Both keep the right direction.
- *Why nominal P and not FDR?* These are targeted checks of named claims. FDR is in the tables but does not gate the plot.
- *Which claims are single-study?* The 16 Farrell and Rodriguez claims, and the 14 Estrella capillary claims.
- *Is the method the same across papers?* No. Each paper's own DE method is mirrored: MAST, edgeR, Wilcoxon or pseudobulk DESeq2.
- *Which data?* Tier 1 and Tier 2 without GSE263468: six studies, 396,375 nuclei.

---

## Slide 15 · Result: six claims where the methods differ

**Say**

Supported in one study is a weak test. So we asked a harder question: does a claim hold across studies? There are two ways to ask it, and they disagree.

The first is a meta-analysis. Each study is fitted on its own, and the study estimates are then combined with random effects. Only two or three studies can contribute to each claim.

The second is a joint model. It is one model over the donors of every study, adjusted for study and region. Four or five studies contribute.

The plot shows the six claims where the two disagree. The scenario is AD, early-onset AD and preclinical AD against control. Diamonds are the meta-analysis. Circles are the joint model.

Look at NFKBIA at the top. The two estimates sit almost on top of each other. The difference is the interval. The meta-analysis interval crosses zero, with a P of 0.26. The joint interval is tight, with a P of 0.0003.

The same holds for all five microglial genes below it: similar effect, very different certainty.

So the count of hits changes with the method. Of the eleven claims both methods can estimate, one is nominally significant in the meta-analysis and seven in the joint model. After correction it is none against one, and that one is NFKBIA.

Neither answer is wrong. They answer different questions. The meta-analysis asks whether separate studies agree, and with two or three studies it has little power. The joint model has more power, but it is one model, so it is not independent replication.

One line on what comes next. Run across every cell type, the joint model finds about 3,700 significant genes, and almost all are outside our claim list. They are new to our analysis. We have not yet checked them against the literature, so we call them exploratory. The first to check are BST2 in microglia, NEK3 in endothelium, and NPNT and PIK3C2A in astrocytes.

**Numbers to have ready**

| Claim | Meta P (studies) | Joint P (studies) |
|---|---|---|
| NFKBIA · Endothelium | 0.263 (3) | 0.0003 (5) |
| CX3CR1 · Microglia | 0.165 (3) | 0.019 (4) |
| P2RY12 · Microglia | 0.066 (3) | 0.007 (4) |
| P2RY13 · Microglia | 0.545 (2) | 0.012 (4) |
| LPAR6 · Microglia | 0.319 (3) | 0.009 (4) |
| GPR183 · Microglia | 0.538 (2) | 0.040 (4) |

Scenario: AD + EOAD + preclinical / control. Source: `expanded/results/meta_sensitivity.csv` and `completion/results/scenario_comparison.csv`.

| Hits among the 11 claims both methods estimate | Meta-analysis | Joint model |
|---|---|---|
| Expected direction, nominal P < 0.05 | 1 | 7 |
| FDR < 0.05 | 0 | 1 |

**If asked**

- *Why are the meta-analysis intervals so wide?* Random effects with two or three studies, using Hartung–Knapp intervals. Arrowheads mark intervals that run past ±3.
- *Are the two FDRs comparable?* Not directly. The meta-analysis corrects across the claim panel. The joint model corrects across all expressed genes.
- *How robust is NFKBIA?* It is sensitive to study composition. Removing Estrella takes its FDR to 0.55 in the all-AD-related model.
- *Did you adjust for age and sex?* Not in the primary models. Too many studies lack those covariates.
- *How many exploratory hits?* 4,849 gene and cell-type hits across 3,675 genes, at FDR < 0.05 within each model. 385 survive every study removal.
