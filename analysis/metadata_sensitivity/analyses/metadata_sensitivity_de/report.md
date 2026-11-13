# B2: does a piece of metadata change the AD differential-expression findings?

Agent B2 (Track B), 2026-11-13, for Mrinal Joshi. Methods, sources and the decision rule (fixed before the results): `methods.md`. Log of every step and job: `actions_reasons_log.txt`. Pseudobulk for other agents: `PSEUDOBULK_README.md`.

**Status at hand-back (about 14:15 UTC).** excGSE263468 pool: complete. ALL pool: see section 3; parts still running are marked *pending*. The 59 published claims were moved to agent B5 and are not covered here. **Not blind:** the cell-type labels are the custom team's, made with the study and diagnosis metadata in view.

## 1. Headline table: excGSE263468 pool (six studies)

AD against control (B1's shared condition) per broad class, donor pseudobulk, limma-voom with study as a covariate. For each flag: how well each half of the donors (A; B) reproduces the full-data log fold changes (Pearson r over the full data's FDR < 0.05 genes), the same for random donor sets of the same AD and control numbers (median and 5th percentile of 100 draws; P = share of random sets doing as badly or worse), and the direct test, a flag × AD interaction within studies (genes at FDR < 0.05, with the 95th percentile of 100 within-study relabellings in brackets; π1 of the interaction P values over the full data's DE genes, with its permutation P). Verdict rule: methods.md section 6. "Matters" needs both a subset replicating worse than random (P < 0.025) and a non-null interaction.

Only rows that could be tested are listed; the rest are in the grid below it.

| Flag | Class | Donors AD/Ctrl (A; B) | r with full data (A; B) | Random same size: median [5th pct] (A; B) | P (A; B) | Interaction: genes FDR<0.05 (perm. 95th) | π1 interaction (perm. P) | Verdict |
|---|---|---|---|---|---|---|---|---|
| sex: female vs male | Exc | 10/3; 14/7 | 0.91; 0.96 | 0.94 [0.85]; 0.98 [0.96] | 0.25; 0.12 | 0 (3) | 0.03 (0.57) | does not matter detectably |
| sex: female vs male | Inh | 11/4; 15/9 | 0.90; 0.98 | 0.96 [0.87]; 0.99 [0.96] | 0.14; 0.10 | 0 (1) | 0.20 (0.36) | does not matter detectably |
| sex: female vs male | Ast | 16/8; 19/11 | 0.95; 0.98 | 0.96 [0.90]; 0.98 [0.94] | 0.33; 0.53 | 0 (1) | 0.04 (0.40) | does not matter detectably |
| sex: female vs male | Oli | 11/4; 16/9 | 0.92; 0.99 | 0.95 [0.88]; 0.99 [0.96] | 0.27; 0.40 | 0 (0) | 0.00 (1.00) | does not matter detectably |
| sex: female vs male | OPC | 11/4; 16/9 | 0.86; 0.98 | 0.96 [0.89]; 0.99 [0.97] | 0.030; 0.17 | 0 (1) | 0.30 (0.14) | does not matter detectably |
| sex: female vs male | Mic | 21/8; 22/12 | 0.92; 0.96 | 0.95 [0.88]; 0.97 [0.94] | 0.15; 0.34 | 0 (1) | 0.11 (0.26) | does not matter detectably |
| sex: female vs male | End | 19/7; 20/9 | 0.97; 0.95 | 0.96 [0.89]; 0.97 [0.93] | 0.79; 0.10 | 0 (5) | 0.00 (1.00) | does not matter detectably |
| sex: female vs male | Per | 19/6; 20/9 | 0.98; 0.98 | 0.96 [0.89]; 0.98 [0.96] | 0.94; 0.76 | 0 (23) | 0.02 (0.67) | does not matter detectably |
| sex: female vs male | Fib | 12/4; 15/7 | 0.94; 0.97 | 0.94 [0.80]; 0.97 [0.95] | 0.56; 0.34 | 0 (1) | 0.00 (1.00) | does not matter detectably |
| sex: female vs male | T | 9/4; 6/3 | 0.95; 0.97 | 0.98 [0.93]; 0.95 [0.86] | 0.16; 0.75 | 2 (2) | 0.00 (1.00) | does not matter detectably |
| age: ≥ vs < median (72 y) | Ast | 6/5; 14/5 | 0.65; 0.97 | 0.87 [0.55]; 0.93 [0.81] | 0.12; 1.00 | 3 (2) | 0.01 (0.55) | does not matter detectably (interaction only) |
| age | Mic | 14/6; 14/5 | 0.90; 0.92 | 0.90 [0.77]; 0.89 [0.75] | 0.53; 0.74 | 1 (3) | 0.00 (1.00) | does not matter detectably |
| age | End | 14/6; 14/5 | 0.98; 0.90 | 0.95 [0.86]; 0.93 [0.77] | 1.00; 0.27 | 4 (6) | 0.00 (1.00) | does not matter detectably |
| age | Per | 14/6; 14/5 | 0.98; 0.91 | 0.96 [0.89]; 0.95 [0.82] | 0.98; 0.21 | 1 (6) | 0.28 (0.35) | does not matter detectably |
| study: leave out GSE327289 | **Mic** | 27/13 | **0.91** | 0.98 [0.96] | **0.010** | **107** (calibration pending) | 0.38 | **matters** |
| study: leave out GSE327289 | End | 23/9 | 0.87 | 0.97 [0.94] | 0.010 | 0 | 0.10 | does not matter detectably (replication below random only) |
| study: leave out GSE327289 | Per | 23/8 | 0.91 | 0.98 [0.95] | 0.020 | 0 | 0.25 | does not matter detectably (replication below random only) |
| study: leave out GSE327289 | Fib | 13/5 | 0.78 | 0.95 [0.90] | 0.010 | 0 | 0.00 | does not matter detectably (replication below random only) |
| study: leave out GSE327289 | Ast | 27/13 | 0.99 | 0.99 [0.98] | 0.98 | 0 | 0.17 | does not matter detectably |
| study: leave out GSE284141 | Inh | 14/9 | 0.97 | 0.99 [0.97] | 0.050 | 0 | 0.24 | does not matter detectably (replication below random only) |
| study: leave out GSE138852 | OPC | 24/10 | 1.00 | 1.00 [0.99] | 0.81 | 5 | 0.05 | does not matter detectably (interaction only) |
| study: leave out GSE243292 | Exc | 16/8 | 0.99 | 0.99 [0.98] | 0.61 | 1 | 0.00 | does not matter detectably (interaction only) |
| study: leave out GSE303823 | Exc | 20/6 | 0.99 | 0.98 [0.97] | 0.79 | 1 | 0.00 | does not matter detectably (interaction only) |
| study: the other 26 leave-one-out rows | all | | 0.97–1.00 | within the random range | ≥ 0.089 | 0 | ≤ 0.27 | does not matter detectably |

Every flag × class (no = does not matter detectably; n/a = not assessable, fewer than 3 donors of a condition in a level; n.s. = not separable from study; \* = one of the two criteria met; – = the study holds no AD and control donors of that class):

| Flag | Exc | Inh | Ast | Oli | OPC | Mic | End | Per | Fib | T |
|---|---|---|---|---|---|---|---|---|---|---|
| sex | no | no | no | no | no | no | no | no | no | no |
| apoe4 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| age | n/a | n/a | no\* | n/a | n/a | no | no | no | n/a | n/a |
| pmi | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| chemistry | n/a | n.s. | n.s. | n.s. | n.s. | n.s. | n/a | n/a | n.s. | n/a |
| region | n/a | n/a | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n/a |
| sort | n/a | n/a | n.s. | n/a | n/a | n.s. | n.s. | n.s. | n.s. | n/a |
| study −GSE138852 | – | no | no | no | no\* | no | – | – | no | – |
| study −GSE243292 | no\* | no | no | no | no | no | no | no | no | – |
| study −GSE284141 | no | no\* | no | no | no | no | no | no | no | – |
| study −GSE303823 | no\* | no | no | no | no | no | no | no | – | – |
| study −GSE327289 | – | – | no | – | – | **MATTERS** | no\* | no\* | no\* | n/a |

Ependymal cells have no AD or control donor with 10 nuclei and are not tested. GSE287652 has no AD donor and does not enter the contrast.

## 2. What it says (excGSE263468)

**The findings.** AD against control, FDR < 0.05 (`tables/full_de_exc.tsv`, `figures/full_de_counts_exc.png`):

| Class | AD / Ctrl donors (studies) | Genes up / down | Strongest (log2 FC) |
|---|---|---|---|
| glutamatergic neuron | 24 / 10 (3) | 459 / 550 | up SCN7A, ADAMTS2, TRPC4; down SPTSSB, DNAJC5G |
| endothelial cell | 39 / 16 (4) | 324 / 300 | up SERTAD1, ARRDC2, SDCBP; down KLHL3, FGGY, ARNT2 |
| astrocyte | 35 / 19 (5) | 244 / 322 | up NPNT, EGF, COL27A1, LAMA5; down CIRBP, DIO2, PREX2 |
| microglial cell | 43 / 20 (5) | 193 / 205 | up FKBP5, BST2, CTSD, SLC1A3; down SLC4A8, CAT, NPC1 |
| oligodendrocyte | 27 / 13 (4) | 65 / 56 | up KCNMB4, SHKBP1; down CIRBP |
| pericyte | 39 / 15 (4) | 28 / 25 | up CEBPB, DNAJA1, PGAM1 |
| GABAergic interneuron | 26 / 13 (4) | 14 / 16 | up RGS9, NFIL3; down CIRBP, PDE10A |
| OPC | 27 / 13 (4) | 10 / 13 | up BCL6, NFKBIZ; down CIRBP |
| fibroblast, T cell | 27/11 (4); 15/7 (1) | 6; 9 | too few for a reference set: the 100 smallest P values are used |

CIRBP (cold-inducible RNA-binding protein) is down in AD in five classes. limma and edgeR quasi-likelihood agree on effect sizes (r = 0.93–0.96 per class); their FDR < 0.05 sets overlap with Jaccard 0.26–0.65, so the gene lists at the margin depend on the method.

**Sex does not detectably change the findings, in any of the ten classes.** Each half reproduces the full-data effects about as well as random donor sets of its size (all P ≥ 0.03; none below the 0.025 threshold), the halves agree with each other (female against male r = 0.74–0.93), and no class has a gene whose AD effect differs between women and men at FDR < 0.05 within studies (T cells: 2 genes, as many as relabelled data give). The female halves replicate a little worse than the male halves everywhere; random halves of the same size show the same shortfall, because the female halves hold fewer controls (3–8 against 3–12).

**Age (at or above 72 years) does not detectably matter** in the four classes where it can be tested; it can be tested only inside GSE327289, because GSE284141's donors are all younger. In astrocytes, 3 genes differ in AD effect by age where relabelled data give at most 2 (P = 0.04), but the age halves replicate as well as random halves: one criterion of two, reported as not detectable.

**APOE ε4 and PMI cannot be tested in this pool.** No ε4 carrier is a control in any study; PMI is recorded only for GSE284141, whose above-median group holds one control (B1's finding 4).

**Chemistry, region and sort cannot be separated from study in this pool.** Each is constant inside every study (10x v3 against v2 by study, with GSE243292 counted as v2 as B1 found; frontal against entorhinal/temporal by study; sorted = GSE327289 alone). Their subsets do differ from random ones in places (for example the sorted half for microglia, endothelial cells and fibroblasts), but these are the same contrasts as leaving studies out, and they are reported under study, not as an effect of the flag.

**One study changes the microglial findings: GSE327289.** Without it, the microglial AD effects correlate 0.91 with the full data, against 0.96–0.99 for random sets of the same size (P = 0.01); only 77 of the 398 full-data genes stay significant. In the direct test, 107 genes have a different AD effect in GSE327289 than in the other four studies, mostly weaker: SPP1 (interaction log2 FC −3.1), GPNMB (−2.9), CORO1C, TNS3, PIK3AP1, with LYVE1 the other way (+2.1). Three things make this hard to read as biology alone, and they are why it is provisional:

1. GSE327289 is the NeuN−/OLIG2− sort (vascular and immune enriched) of the inferior temporal gyrus. Its "microglial cell" class (custom label Microglia/PVM) holds perivascular macrophages too (LYVE1 is their marker), so the class's makeup there differs from the other studies. Study, sort and region coincide in this pool and cannot be told apart.
2. B1 found that GSE327289's AD donors were all sequenced in one batch and its controls in both, so its AD contrast is partly a batch contrast.
3. The study interaction has no permutation null; a pseudo-study null (random donor groups of GSE327289's size from the other studies) is running, see section 4.

For endothelial cells, pericytes and fibroblasts, leaving GSE327289 out also replicates worse than random, but no gene's AD effect differs there. GSE327289 holds most of these nuclei (it was sorted for them), so leaving it out removes more information than leaving out random donors with fewer nuclei each. That is a loss of precision, not a different effect.

**The direct test needs calibration.** In relabelled data, limma's interaction test sometimes calls many genes significant (95th percentile up to 23 genes in exc pericytes; in ALL up to hundreds for flags that vary inside donors). Nominal interaction FDRs from these designs should not be read without the permutation reference.

## 3. ALL pool (seven studies, with GSE263468)

*Pending at hand-back, will appear in `tables/verdicts_all.tsv` and below:* the library flags (chemistry, region, sort), which vary inside GSE263468 donors and are tested with a paired within-donor test (job 63973807), and the last class of the main run (job 63973355). Section filled in below when they finish.

## 4. Still running or provisional

- **Pending:** ALL library flags (job 63973807); ALL main run, last class (63973355); calibration of the study interactions by pseudo-studies, exc (63973861) and ALL (not yet submitted).
- **Provisional:** the one "matters" verdict (microglia, GSE327289) until its interaction is calibrated; the age result in astrocytes rests on one study.
- **Not done:** the 59 published claims (moved to B5); a dream (per-gene random effect) model; a sensitivity analysis with strict controls (diagnosed Control only, B1's `control_strict`), which would change GSE263468 and GSE287652 only.

## 5. B1's four findings: checked

| B1 finding | Checked | Effect on B2 |
|---|---|---|
| Condition field is `ad_path_stage`, not `ad_pathology_stage` | B2 took condition only from B1's `donor_flags.tsv` | none |
| GSE327289's 21 low/intermediate tauopathy donors are non-AD dementia; AD aligned with batch | B2's GSE327289 units: 16 AD, 7 Control; all 48 tauopathy donors excluded | none to the numbers; the batch alignment is a caveat on the GSE327289 result (section 2) |
| GSE243292 is 10x v2; male-only, from chrY alone | B2 used B1's `chemistry_flag` (GSE243292 already "other") and `sex_flag` | none |
| Thin flags in excGSE263468 (PMI one study; no ε4 controls; one control above median PMI) | come out as "not assessable" under the pre-set rule | none |
| (found by B2 when re-copying B1's tables) GSE138852's six pooled libraries now have a sex | sex re-run on the 13:18 tables (jobs 63973546, 63973547) | sex rows replaced; full fits and other flags unaffected |

## 6. Files

Local (`analyses/metadata_sensitivity_de/`): `tables/verdicts_<pool>.tsv` (one row per flag × class with all metrics and the verdict), `tables/{full_de,subsets,interactions,crosstabs}_<pool>.tsv`, `tables/headline_<pool>.md`, `tables/flag_by_study_by_condition_donors.tsv` (donors per flag level, study and condition), `figures/verdicts_<pool>.png`, `figures/replication_vs_null_<pool>.png`, `figures/full_de_counts_<pool>.png`, `scripts/`.

NEMO (`results/sort_audit/analyses/metadata_sensitivity_de/`): `pseudobulk/` (matrices, see `PSEUDOBULK_README.md`); `results/exc2`, `results/all2_A`, `results/all2_B` (main runs), `results/exc_sex`, `results/all_sex` (sex re-runs), `results/all_lib_A`, `results/all_lib_B` (ALL library flags), each with `full/<class>.tsv.gz` (every gene of the full fit, limma and edgeR), `flags/` (every subset and interaction fit, every gene), `null/` (every random draw and permutation), and the summary tables. `results/failed_1314/` keeps the outputs of the first, failed runs.
