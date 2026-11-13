# B2: does a piece of metadata change the AD differential-expression findings? (interim)

Agent B2 (Track B), 2026-11-13, **interim report written 14:50 UTC**, for Mrinal Joshi. Methods, sources and the decision rule (fixed before the results; two later additions are dated there): `methods.md`. Every step and job: `actions_reasons_log.txt`. Pseudobulk for other agents: `PSEUDOBULK_README.md`. Table states: `tables/README.md`.

**Not blind:** the cell-type labels are the custom team's, made with the study and diagnosis metadata in view. The 59 published claims were moved to agent B5 and are not covered here.

## 0. What is final, interim and pending

| Part | State | Jobs |
|---|---|---|
| excGSE263468 pool: 10 classes × 8 flags, full fits, nulls, study calibration | **final** | 63973892 (`exc3`), 63974217 (`exc3_studynull`) |
| ALL pool: GABAergic interneuron, astrocyte, microglial cell, endothelial cell, pericyte, fibroblast, T cell, smooth muscle cell | **final** | 63973927 (`all3_B`), part of 63973893 (`all3_A`), 63974218 (`all3_studynull`) |
| ALL pool: glutamatergic neuron, oligodendrocyte, OPC | **pending**, expected about 15:10 UTC | 63973893 (`all3_A`, running) |
| Unrestricted runs (GSE327289 controls summed over both batches) | superseded; kept only for comparison | `exc2`, `all2_*`, `exc_sex`, `all_sex`, `all_lib_*`, `exc_studynull` |

All results below are primary, that is with GSE327289 restricted to its shared sequencing batch (section 5).

## 1. Headline table: excGSE263468 pool (final)

AD against control (B1's shared condition) per broad class, donor pseudobulk, limma-voom with study as a covariate. The table first shows how well each half of the donors (A; B) reproduces the full-data log fold changes (Pearson r over the full data's FDR < 0.05 genes, or its 100 smallest P values where fewer than 20 genes reach FDR < 0.05). It shows the same for 100 random donor sets with the same AD and control counts (median and 5th percentile; P = share of random sets doing as badly or worse). Then it shows the direct test, flag × AD within studies: genes at FDR < 0.05, with the 95th percentile of the calibration null in brackets. That null is 100 within-study relabellings, or for study rows 100 random pseudo-studies of the same size. Last comes π1 of the interaction P values over the reference genes, with its permutation P. **Matters** = a subset replicates worse than random (P < 0.025 for flags with two halves, < 0.05 for a left-out study) **and** the interaction is non-null.

Rows that could be tested; the others are in the grid below.

| Flag | Class | Donors AD/Ctrl (A; B) | r with full data (A; B) | Random same size: median [5th pct] (A; B) | P (A; B) | Interaction genes FDR<0.05 (null 95th) | π1 interaction (perm. P) | Verdict |
|---|---|---|---|---|---|---|---|---|
| sex: female vs male | Exc | 10/3; 14/7 | 0.91; 0.96 | 0.94 [0.85]; 0.98 [0.96] | 0.25; 0.12 | 0 (3) | 0.03 (0.57) | does not matter detectably |
| sex | Inh | 11/4; 15/9 | 0.90; 0.98 | 0.96 [0.87]; 0.99 [0.96] | 0.14; 0.10 | 0 (1) | 0.20 (0.36) | does not matter detectably |
| sex | Ast | 16/8; 19/11 | 0.95; 0.98 | 0.96 [0.90]; 0.98 [0.94] | 0.33; 0.53 | 0 (1) | 0.04 (0.40) | does not matter detectably |
| sex | Oli | 11/4; 16/9 | 0.92; 0.99 | 0.95 [0.88]; 0.99 [0.96] | 0.27; 0.40 | 0 (0) | 0.00 (1.00) | does not matter detectably |
| sex | OPC | 11/4; 16/9 | 0.86; 0.98 | 0.96 [0.89]; 0.99 [0.97] | 0.030; 0.17 | 0 (1) | 0.30 (0.14) | does not matter detectably |
| sex | Mic | 21/8; 22/12 | 0.91; 0.97 | 0.94 [0.89]; 0.97 [0.94] | 0.089; 0.48 | 0 (1) | 0.11 (0.31) | does not matter detectably |
| sex | End | 19/7; 20/9 | 0.98; 0.96 | 0.97 [0.93]; 0.98 [0.95] | 0.85; 0.079 | 0 (2) | 0.04 (0.45) | does not matter detectably |
| sex | Per | 19/6; 20/9 | 0.96; 0.97 | 0.94 [0.84]; 0.97 [0.93] | 0.64; 0.43 | 1 (10) | 0.10 (0.49) | does not matter detectably |
| sex | Fib | 12/3; 15/7 | 0.92; 0.98 | 0.93 [0.53]; 0.98 [0.96] | 0.47; 0.55 | 0 (0) | 0.16 (0.17) | does not matter detectably |
| sex | T | 9/4; 6/3 | 0.97; 0.98 | 0.98 [0.95]; 0.97 [0.86] | 0.19; 0.77 | 0 (3) | 0.05 (0.56) | does not matter detectably |
| age: ≥ vs < 72 y | Ast | 6/5; 14/5 | 0.65; 0.97 | 0.87 [0.55]; 0.93 [0.81] | 0.12; 1.00 | 3 (2) | 0.01 (0.55) | does not matter detectably (interaction only) |
| age | Mic | 14/6; 14/5 | 0.86; 0.94 | 0.89 [0.78]; 0.89 [0.74] | 0.29; 0.98 | 2 (1) | 0.00 (1.00) | does not matter detectably (interaction only) |
| age | End | 14/6; 14/5 | 0.98; 0.94 | 0.95 [0.87]; 0.94 [0.81] | 0.96; 0.46 | 4 (4) | 0.13 (0.35) | does not matter detectably |
| age | Per | 14/6; 14/5 | 0.97; 0.93 | 0.94 [0.83]; 0.93 [0.78] | 0.96; 0.49 | 2 (5) | 0.10 (0.52) | does not matter detectably |
| study: leave out GSE327289 | **Mic** | 27/13 | **0.95** | 0.98 [0.95] | **0.030** | **11 (1)**, P = 0.02 | 0.19 | **matters** |
| study: leave out GSE327289 | End | 23/9 | 0.90 | 0.98 [0.96] | 0.010 | 0 | 0.00 | does not matter detectably (replication below random only) |
| study: leave out GSE327289 | Per | 23/8 | 0.90 | 0.97 [0.93] | 0.010 | 0 | 0.10 | does not matter detectably (replication below random only) |
| study: leave out GSE327289 | Fib | 13/5 | 0.77 | 0.97 [0.92] | 0.020 | 0 | 0.16 | does not matter detectably (replication below random only) |
| study: leave out GSE284141 | Inh | 14/9 | 0.97 | 0.99 [0.97] | 0.050 | 0 | 0.24 | does not matter detectably (replication below random only) |
| study: leave out GSE138852 | OPC | 24/10 | 1.00 | 1.00 [0.99] | 0.81 | 5 (0) | 0.05 | does not matter detectably (interaction only) |
| study: the other 30 leave-one-out rows | all | | 0.97–1.00 | within the random range | ≥ 0.09 | 0–1 | | does not matter detectably |

Full rows with every number: `tables/headline_exc.md` and `tables/verdicts_exc.tsv`.

Every flag × class (no = does not matter detectably; n/a = not assessable, fewer than 3 donors of a condition in a level; n.s. = not separable from study; \* = one of the two criteria met; – = the study holds no AD and control donors of that class):

| Flag | Exc | Inh | Ast | Oli | OPC | Mic | End | Per | Fib | T |
|---|---|---|---|---|---|---|---|---|---|---|
| sex | no | no | no | no | no | no | no | no | no | no |
| apoe4 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| age | n/a | n/a | no\* | n/a | n/a | no\* | no | no | n/a | n/a |
| pmi | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| chemistry | n/a | n.s. | n.s. | n.s. | n.s. | n.s. | n/a | n/a | n.s. | n/a |
| region | n/a | n/a | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n/a |
| sort | n/a | n/a | n.s. | n/a | n/a | n.s. | n.s. | n.s. | n.s. | n/a |
| study −GSE138852 | – | no | no | no | no\* | no | – | – | no | – |
| study −GSE243292 | no\* | no | no | no | no | no | no | no | no | – |
| study −GSE284141 | no | no\* | no | no | no | no | no | no | no | – |
| study −GSE303823 | no\* | no | no | no | no | no | no | no | – | – |
| study −GSE327289 | – | – | no | – | – | **MATTERS** | no\* | no\* | no\* | n/a |

## 2. What it says (excGSE263468)

**The findings** (AD against control, FDR < 0.05; `tables/full_de_exc.tsv`):

| Class | AD / Ctrl donors (studies) | Up / down | Strongest |
|---|---|---|---|
| glutamatergic neuron | 24 / 10 (3) | 459 / 550 | up SCN7A, ADAMTS2, TRPC4; down SPTSSB, DNAJC5G |
| astrocyte | 35 / 19 (5) | 244 / 322 | up NPNT, EGF, COL27A1; down CIRBP, DIO2 |
| microglial cell | 43 / 20 (5) | 128 / 169 | up FMN1, FNDC3B, SLC1A3, FKBP5; down CDH23, CAT, NPC1 |
| endothelial cell | 39 / 16 (4) | 91 / 110 | up ARRDC2, SDCBP, SERTAD1; down CCDC18-AS1, FGGY, KLHL3 |
| oligodendrocyte | 27 / 13 (4) | 65 / 56 | down CIRBP |
| GABAergic interneuron | 26 / 13 (4) | 14 / 16 | up RGS9, NFIL3; down PDE10A, CIRBP |
| OPC | 27 / 13 (4) | 10 / 13 | down CIRBP |
| T cell | 15 / 7 (1: GSE327289) | 5 / 16 | |
| pericyte | 39 / 15 (4) | 7 / 4 | |
| fibroblast | 27 / 10 (4) | 0 | |

limma and edgeR quasi-likelihood agree on effect sizes (r = 0.90–0.96 per class); their FDR < 0.05 sets overlap with Jaccard 0.27–0.65.

**Sex does not detectably change the findings in any of the ten classes.** Each half replicates the full data as well as random donor sets of its size do (no P below 0.025). No class has a gene whose AD effect differs between women and men within studies beyond what relabelled data give. The female halves replicate a little worse everywhere, and so do random halves of their size: they hold fewer controls.

**Age does not detectably matter** in the four classes where it can be tested, and only inside GSE327289 (GSE284141's donors are all younger than the 72-year median). Astrocytes and microglia show 2–3 interaction genes, just above relabelled data (P = 0.04), but their age halves replicate as well as random halves. One criterion of two is met, which is not enough.

**APOE ε4 and PMI cannot be tested in this pool**: no ε4 carrier is a control, and PMI exists for GSE284141 only, with one control above the median.

**Chemistry, region and sort cannot be separated from study in this pool:** each is constant within every study. Their contrasts are the leave-one-study-out rows.

**GSE327289 changes the microglial findings, after batch restriction too.** Without it, microglial AD effects correlate 0.95 with the full data against 0.98 for random sets (P = 0.03), and 11 genes have a different AD effect in GSE327289 than elsewhere, where random pseudo-studies of its size give at most 1 at the 95th percentile (P = 0.02): TNS3, C3, CORO1C, ASAP1, IFNAR2, NRP1, SPP1 (all weaker AD effects there), LYVE1 (stronger). Before the batch restriction the same comparison gave 107 genes. Most of that heterogeneity was GSE327289's batch, not its biology. What remains cannot be pinned on one cause: GSE327289 is at once a NeuN−/OLIG2− sort, the only inferior temporal gyrus study, and a study whose "microglial cell" class includes perivascular macrophages (LYVE1).

For endothelial cells, pericytes and fibroblasts, leaving GSE327289 out replicates worse than random, but no gene's AD effect differs. GSE327289 holds most of their nuclei, by its sort, so this is lost precision, not a different effect.

**Calibration matters for the direct test.** Relabelled data and random pseudo-studies sometimes yield many FDR < 0.05 interaction genes: the null's maximum reaches hundreds to over a thousand when a pseudo-study is small. Nominal interaction FDRs from limma should not be read without these references.

## 3. ALL pool (seven studies, with GSE263468): interim

Final for eight classes; glutamatergic neurons, oligodendrocytes and OPCs pending (job 63973893, about 15:10 UTC). Full rows: `tables/headline_all.md`.

| Flag | Inh | Ast | Mic | End | Per | Fib | T | SMC | Exc, Oli, OPC |
|---|---|---|---|---|---|---|---|---|---|
| sex | no | no | no | no | no | n/a | no | n/a | pending |
| apoe4 | no | no | n/a | n/a | n/a | n/a | n/a | n/a | pending |
| age | no | no | no | no | no | n/a | no | n/a | pending |
| pmi | no | no | no | n/a | n/a | n/a | n/a | n/a | pending |
| chemistry | no\* | n/a | n/a | n/a | n.s. | n/a | n/a | n/a | pending |
| region | no | no | no | n.s. | n.s. | n/a | n.s. | n/a | pending |
| sort | no | no\* | n/a | n.s. | n.s. | n/a | n.s. | n/a | pending |
| study −GSE263468 | **MATTERS** (provisional) | no | no | – | – | – | – | – | pending |
| study −GSE327289 | – | no | **MATTERS** | no\* | no\* | n/a | no\* | n/a | pending |
| other studies left out | no (OPC/Per/Mic: one criterion in places) | | | | | | | | pending |

- With GSE263468, APOE ε4, age and PMI become testable (inside GSE263468), and so do chemistry, region and sort (inside GSE263468 donors, by a paired within-donor test). None of them matters detectably in the eight finished classes.
- **Chemistry in GABAergic interneurons:** 174 genes have a different AD effect between 10x v3 and other (mostly Drop-seq) libraries of the same GSE263468 donors, against 110 at the 95th percentile of the permutation null (P = 0.04). The chemistry halves replicate as well as random halves, so the rule says "does not matter detectably", with the interaction noted. In the glutamatergic neurons, the pending run shows 518 interaction genes against a null 95th percentile of 9 (verdict pending).
- **Leaving out GSE263468 changes the inhibitory-neuron findings** (r 0.83 against random 0.96, P = 0.04; 2 interaction genes, which cannot be calibrated: GSE263468 is larger than the donors outside it). GSE263468 holds most of the inhibitory neurons of the pool (NeuN sort), so this is mostly the precision it brings. Provisional.
- **Microglia and GSE327289:** as in the excGSE263468 pool (25 interaction genes against a pseudo-study 95th percentile of 1).
- Full-data findings: astrocyte 1,064 genes, GABAergic interneuron 1,374, microglial cell 341 (CX3CR1 down), endothelial cell 156, pericyte 29.

## 4. Still running, provisional, not done

- **Pending:** ALL glutamatergic neuron, oligodendrocyte, OPC (job 63973893, about 15:10 UTC). Once it finishes: `tables/*_all.tsv` complete, this section updated, second hand-back.
- **Provisional:** both "matters" verdicts rest on study, which coincides with sort, region and, for GSE263468, with its depth in neurons. The GSE263468 leave-out interaction has no calibration.
- **Not done:** the 59 claims (B5); dream (per-gene random effects); a strict-control sensitivity (B1's `control_strict`).

## 5. B1's metadata facts and the review's corrections: how they were handled

| Fact | What B2 did | Did a result change? |
|---|---|---|
| Condition field names differ by object (`ad_path_stage` in the custom ALL object, `ad_stage` in its excGSE263468 object, `disease_group` in fable5.1's) | B2 never takes condition from an object. Every unit gets its condition from B1's `donor_flags.tsv` (built from `ad_path_stage` in the harmonised tables), joined by B1's library ID | No |
| **GSE327289: every AD donor is in one sequencing batch (AD progression); 5 of its 7 control donors also have a library in the other (tauopathy) batch** | **Restricted GSE327289 to the shared batch:** the 5 tauopathy-batch control libraries are left out (`ref/exclude_gse327289_tauopathy_batch_controls.txt`); all 16 AD and 7 control donors remain, each with one AD-progression library. Batch is not a covariate (it would absorb AD). Everything was re-run; the earlier runs are kept as "unrestricted" | **Yes.** Full-data genes (exc): endothelial 624 → 201, microglial 398 → 297, pericyte 53 → 11, fibroblast 6 → 0, T cell 9 → 21. Classes with no GSE327289 nuclei in those libraries are unchanged. Effect sizes of the genes kept correlate 0.99. The microglial GSE327289 heterogeneity fell from 107 to 11 genes but remains beyond its null. `tables/batch_restriction_effect.tsv` |
| GSE327289's tauopathy donors are non-AD dementia | B1's condition puts all 48 (CBD, PSP, PiD) outside the contrast | No |
| GSE243292 is 10x v2; male-only from chrY alone | B1's `chemistry_flag` already "other"; sex as B1 calls it | No |
| Thin flags (PMI one study; no ε4 controls; one control above median PMI) | "Not assessable" by the pre-set rule | No |
| GSE138852's pooled libraries got a sex (B1, 13:18) | Sex re-run with B1's new tables; the primary runs use them | Sex rows only; still "does not matter detectably" |

## 6. Files

Local: `tables/` (see its `README.md`), `figures/verdicts_<pool>.png`, `figures/replication_vs_null_<pool>.png`, `figures/full_de_counts_<pool>.png` (and `*_unrestricted.png`), `scripts/`.

NEMO (`results/sort_audit/analyses/metadata_sensitivity_de/`): `pseudobulk/`; `results/exc3`, `results/all3_A`, `results/all3_B` (primary), each with `full/<class>.tsv.gz` (every gene, limma and edgeR), `flags/` (every subset and interaction fit), `null/` (every random draw and permutation) and summary tables; `results/exc3_studynull`, `results/all3_studynull`; the unrestricted runs; `results/failed_1314/`.
