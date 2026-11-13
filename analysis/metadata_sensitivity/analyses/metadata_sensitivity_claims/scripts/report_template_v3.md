# B5: do the published claims hold when the data are filtered by a metadata flag?

**Version 3**, 2026-11-13, about 14:15 UTC.

- Version 2 was revised after an independent statistical review (`analyses/review/B5_claims_review.md`; verdict "sound
  with corrections").
- Version 3 adds sensitivity S6 after the reviewer's follow-up (verdict on version 2: "sound"; one new caveat, tissue
  composition in Chia's DLB and PDD donors).
- Versions 1 (13:23 UTC) and 2 (14:05 UTC) are in `superseded/`. Written by the B5 agent for Mrinal Joshi, Crick Data Challenge 2026, Project 6.

Mrinal's question: filter by a flag such as sex and see "whether or not we can recapitulate the findings of the data
set just on one filtered set". The findings here are the authors' own: the 59 claims a teammate registered from the six
studies of the excGSE263468 pool.

**Not blind.** The authors' cell labels and claims are used by design. Seven claims are **adaptations**, marked
"adapted" everywhere: the five Farrell claims use the registry's label column (the fable5.1 team's labels; the authors
deposited none), and Grubman C11 and C12 are tested on the authors' broad astrocyte and OPC classes.

## What changed in version 3

| Change | Why | Effect |
|---|---|---|
| Sensitivity S6 for Chia C03-C06 (DLB, PDD against control): S6a with each donor's striatal fraction as a covariate; S6b with only the DLB/PDD donors under 20% striatal | B3 found medium-spiny-neuron-like (striatal) nuclei in 10 of the 12 DLB/PDD donors (up to 55% of a donor's nuclei) and in none of the AD or control donors. Every donor's recorded region is prefrontal cortex | **C05 still passes both variants. C06 passes S6b only. C04 passes neither** (S6a P 0.051; S6b untestable, with only 2 low-striatal DLB donors). Registry count 10 → 8 (S6a) or 9 of 43 tested (S6b); claim-level count 40 → 39 or 38 |
| C03-C06 qualified wherever they appear; the mapping records that these donors' composition does not match their recorded region | The reviewer's follow-up | The primary count stays 10, with C04-C06 qualified |

## What changed from version 1

| Change | Why | Effect |
|---|---|---|
| Grubman C11 (C3) and C12 (APOE) tested on the authors' broad classes, as adaptations | The paper says C3 is up "in AD astrocytes ... specifically in ... a2" and APOE down "in AD OPC (O1)"; v1 misread the C3 sentence | 2 untestable claims become testable, both direction only (registry rule) |
| All five Farrell claims moved to the registry's label column (fable5.1 `cell_type_coarse`) | The registry pre-specifies it; one label source per study. v1 named the authors' clusters by Azimuth | C01 and C02 become testable. C01 (APOE, endothelial) is **reproduced**. C03 and C05 (astrocytes) change from direction only to not reproduced |
| The six claims reproduced only at the registry's nominal P shown as a separate tier | v1 did not count them apart (five Chia claims and Rodriguez-Rodriguez C03) | none |
| Interactions with a flag-by-group cell under 3 donors: **not assessable**, no longer "weak" | The context file's 3-donor rule | 14 of 64 estimated interactions remain assessable. The five v1 interactions with nominal p < 0.05 all drop out |
| B1's sex flag for GSE138852's pooled libraries (added 13:19) | B1's update | Grubman now splits by sex, into halves of 2/2 and 1/1 libraries: not assessable |
| Post hoc sensitivity analyses S1 to S5 | The review | Section "Reproduction counts" |
| Flag conclusion rewritten | The review: v1's "no claim depends on a flag" had no evidential content | Section "The flag question" |

## The flag question cannot be answered with these claims

**Plainly: these data cannot show whether any of the published claims holds, or fails, within one value of a
metadata flag.** That is a statement about the design, not a finding that the claims are robust. There are four reasons.

1. **The claims that reproduce cannot be split.** Under the registry's rule, 10 claims are reproduced in the full data.
   - 9 of the 10 have no assessable half. They are Chia 2025 and Rodriguez-Rodriguez 2025, with 4 to 6 donors per
     group. A sex split leaves 2 controls per half (Chia) or 2 donors per group (Rodriguez-Rodriguez), below the context
     file's 3-donor minimum. No other flag varies inside those studies: age, PMI and APOE are not recorded; chemistry,
     region and sort are constant.
   - The tenth, Farrell C01 (APOE in endothelial cells, adapted labels), has two halves of 4 against 3 donors. It is
     not reproduced in either. But matched random subsets of that size reproduce it in only 12% of draws, so failing in
     a half is what losing donors predicts (p<sub>weaker</sub> 0.09 and 0.48). It says nothing about sex or PMI.
2. **The claims that can be split mostly do not reproduce under the registry rule.**
   - 66 claim-halves are assessable: 56 from Estrella 2026's 14 claims and 10 from Farrell's 5. Every Estrella claim is
     direction only in the full data.
   - Under the reviewer's claim-level rule (sensitivity S1), 13 Estrella claims and 2 Farrell claims do reproduce. But
     a half-level verdict is not defined under that rule, because its correction set changes with every subset.
   - On the rule-free scale, the half's own evidence against matched random subsets, no half came out weaker than
     losing donors explains: the smallest p<sub>weaker</sub> is 0.09. The halves share most of their donors with the
     random subsets they are compared with, so this check can only flag a gross departure.
3. **The interaction tests cannot see a plausible flag effect.**
   - Only 14 of the 64 estimated interactions have at least 3 donors in every flag-by-group cell: Estrella's 14 claims
     by sex. None has p < 0.05.
   - The smallest difference they could detect with 80% power is 1.3 to 4.2 log2 (ribosomal genes 1.3 to 2.3,
     heat-shock genes 2.8 to 4.2; normal approximation from each estimate and its p).
   - That exceeds the full-data effect of the same gene in every case (0.4 to 2.5 log2). Only a flag that changed an
     effect by more than the whole effect could have been detected.
4. **The study with the most splittable donors has a batch present only in its controls.**
   - In Estrella 2026, five of the seven controls carry a second library from the tauopathy sub-study, and no AD donor
     does.
   - Refitting with one library per donor (sensitivity S4) shrinks the ribosomal, HLA-B and CLDN5 effects by 20% to 44%.
     The heat-shock effects shrink by 1% to 14%.
   - The halves inherit the confound. In the one-batch refit they are no more informative (smallest p<sub>weaker</sub>
     0.06; no interaction p < 0.05).

The question needs more donors in each flag-by-condition cell, for example a cross-study design that pools the
studies' donors with study as a covariate. That is a different analysis (B2's), not a re-run of this one.

## The answer, in one table

One row per tested claim and per flag that splits its study.

- **Full data:** the verdict under the registry's rule (primary) and under the reviewer's claim-level rule (S1, post hoc).
- **Each half:** its donors (case/control), its verdict under the registry rule, the share of 200 matched random
  subsets (same numbers of case and control donors, drawn regardless of the flag) that reproduce the claim, and
  p<sub>weaker</sub>, the share of those subsets whose evidence is as weak as the half's or weaker.
- **Interaction:** difference in log2 fold change, B minus A (men minus women; no APOE4 minus carriers; below minus
  at/above the median), in a model of all the claim's donors. Its p and the 80%-power detectable difference are given
  only where every flag-by-group cell has at least 3 donors; otherwise "not assessable".

Rows reproduced under the registry rule come first, then those reproduced only under the claim-level rule.

{{LEAD}}

Not in the table: the 14 untestable claims, and the flags `chemistry`, `region` and `sort`, which never vary inside a
study. `study` does not apply, because every claim is tested inside its own study.

## Reproduction counts, side by side

**Primary:** the registry's pre-specified rule. The claim gene must have the claimed direction, p below the claim's
alpha and abs(log2FC) above its floor. p is the genome-wide BH-adjusted p, except the registry's nominal criterion for
Chia 2025 and Rodriguez-Rodriguez C03.

**All the rest were chosen after the results and the review were seen (post hoc):**

- S1: the reviewer's claim-level rule. The claim gene's one-sided p in the claimed direction, BH across all tested
  claims of the analysis, at the claim's alpha and floor.
- S2: Chia with sex in the model, as the paper's stated model.
- S3: Rodriguez-Rodriguez with DESeq2, the paper's method.
- S4: Estrella with one library per donor.
- S5: a 2-nucleus floor wherever the 10-nucleus floor binds (Nguyen, Grubman endothelial).

{{COUNTS}}

Per paper, reproduced under the registry rule / under the claim-level rule:

{{BYPAPER}}

How to read it:

- **The primary count depends on the threshold more than on the data.** 10 of 45 tested claims reproduce under the
  registry rule, against 40 of 45 under the claim-level rule. Six of the 10 pass only at the registry's nominal P (Chia
  C01, C02, C04, C05, C06; Rodriguez-Rodriguez C03); none of the six passes a genome-wide correction. The four that
  pass genome-wide are Rodriguez-Rodriguez C01 (BIN1), C09 (AQP4), C11 (FGF1) and Farrell C01 (APOE, endothelial,
  adapted).
- **The correction method and the claim set matter too.** Under the claim-level rule with Holm instead of BH, 21 of
  45 pass. Adding S5's 14 low-floor claims to the BH set moves Chia C03 and Estrella C13 (HLA-B) back above alpha.
- **Of 59 registered claims:** 45 tested (38 on the authors' labels, 7 adapted), 14 untestable (Nguyen 11, Grubman
  endothelial 3), as the registry's contract asks to be shown.
- **Paper methods.** The Rodriguez-Rodriguez paper's own DESeq2 reproduces all 11 of its claims on the same donor
  pseudobulks (S3); edgeR's quasi-likelihood test gives 4. Both are donor-level; the gap is the test, not the unit.
  Adding sex to Chia (S2) removes C02 (HSPA1A in AD oligodendrocytes: P 0.037 → 0.26; the AD group is 3 women and 1
  man).
- **Estrella's batch** (S4) does not change the registry count, which is zero for Estrella either way. Under the
  claim-level rule it lowers Estrella from 13 to 8: RPS13, RPS27A, RPL41, HLA-B and CLDN5 drop out.
- **Chia's tissue confound** (S6, version 3) affects C03-C06, the DLB and PDD comparisons. With the striatal fraction
  as a covariate (S6a), the HSPA1A fold changes in oligodendrocytes fall from +2.95 to +1.96 (DLB, C04) and from +2.90
  to +1.85 (PDD, C06). Both then miss P < 0.05 (0.051, 0.11).
  - MSR1 in microglia is not reduced: C05 goes from +1.76 to +2.23 (P 0.002), and C03 stays direction only.
  - Using only the DLB/PDD donors under 20% striatal (S6b) leaves 2 DLB donors, too few, so C03 and C04 are
    untestable. Among the 4 PDD donors, C05 (+2.00, P 0.008) and C06 (+2.22, P 0.023) are reproduced.
  - So the HSPA1A claims hold in direction but their size depends on how the tissue is handled. **C04 is reproduced
    only without the tissue adjustment.**
- **The low floor** (S5) makes all 59 testable. Nguyen CD163 (ARM), FTL and FTH1 (dystrophic) are reproduced with 7 and
  4 donors. The 2-nucleus pseudobulks are fragile (Grubman endothelial: 74 genes pass the filter).

## Summary per study

Categories are those of `methods.md` section 6, under the registry rule.

{{BY_STUDY}}

## Summary per flag

{{BY_FLAG}}

## Details

### 1. Where each claim sits in the data

`tables/claim_mapping.tsv` gives the cells, comparison, unit of analysis, threshold and status for every claim.

| Study (paper) | Cells used | Comparison | Donors (case/control) |
|---|---|---|---|
| GSE243292 (Nguyen 2020) | the authors' microglial states, from the deposited microglia object | ARM, Motile, Dystrophic against Homeostatic, within donors | 2 (ARM, Motile) or 1 (Dystrophic) donors with at least 10 nuclei in both states: untestable. S5: 7 and 4 |
| GSE303823 (Chia 2025) | sidecar `cell.type`: Microglia, Oligodendrocyte. **Caveat (v3):** every donor is recorded as prefrontal cortex, but 10 of the 12 DLB/PDD donors hold striatal-like nuclei (B3); see S6 | AD, DLB, PDD against Control | 4/4, 6/4, 6/4 |
| GSE284141 (Farrell 2025) | **adapted**: registry label column `cell_type_coarse` (fable5.1): Endothelial, Mural cell (for "Pericyte", absent from that column), Astrocyte, Microglia/PVM | DSAD against EOAD; DSAD against Control | 8/4; 8/4 |
| GSE327289 (Estrella 2026) | sidecar `CellTypeFinalAll`: Capillary EC | AD against Control | 16/7 |
| GSE138852 (Grubman 2019) | sidecar `oupSample.cellType`: mg, endo; **adapted**: astro (C11), OPC (C12). Units: pooled libraries of two donors | AD against Control | 3/3; endothelial 1/3 at the 10-nucleus floor: untestable. S5: 3/3 |
| GSE287652 (Rodriguez-Rodriguez 2025) | the authors' deposited subset objects: Oligo, Inh, Exc, Astro_s2, Inh_s0, Inh_s1 | ADN2-ADN5 against C1-C4 | 4/4 |

### 2. Untestable (14 claims), and why

- **Nguyen C01-C11.** Homeostatic microglia number 229, 173 of them from one control donor. Only 2 donors (1 for
  Dystrophic) have at least 10 nuclei in both states. The paper's cell-level result is largely a contrast between
  donors. S5 tests them with a 2-nucleus floor.
- **Grubman C01-C03 (endothelial).** 98 endothelial nuclei over 6 pooled libraries; only 1 AD library has at least 10.
  S5 tests them.

### 3. Full-data results, every claim, both rules

The registry rule's p is genome-wide BH unless marked nominal. The claim-level q is BH over the 45 tested claims'
one-sided p.

{{FULL}}

### 4. Sensitivity analyses, in detail (all post hoc)

**S2, Chia with sex (edgeR quasi-likelihood, `~ sex + condition`).**

{{S2}}

**S3, Rodriguez-Rodriguez with DESeq2 (Wald, `~ condition`).**

{{S3}}

**S6, Chia with the striatal confound (version 3; post hoc).**

- **Striatal fraction.** Each donor's share of nuclei in the custom team's "MSN-like" (medium-spiny-neuron-like) state,
  from B3's `tables/gse303823_neuron_check.tsv` (copied here as `tables/gse303823_neuron_check_from_B3.tsv`).
  - DLB: DLB_2 0.32, DLB_4 0.00, DLB_5 0.35, DLB_6 0.01, DLB_7 0.54, DLB_8 0.41.
  - PDD: PDD_1 0.08, PDD_2 0.12, PDD_4 0.09, PDD_5 0.34, PDD_7 0.50, PDD_9 0.00.
  - Every AD and control donor: 0. C01 and C02 (AD against control) are therefore unaffected.
- **S6a.** The primary edgeR test with design `~ striatal fraction + condition`. The condition effect is estimated at
  a striatal fraction of 0, which is a linear extrapolation.
- **S6b.** `~ condition` on the DLB/PDD donors under 20% only (the reviewer's cut). The 3-donor rule applies.

{{S6}}

**S4, Estrella with one library per donor.** The five "...MG" tauopathy-batch libraries of controls D1669, D1703,
D2018, D2068 and D2097 were dropped. The same halves, random subsets and interactions were rerun.

{{S4}}

**S5, 2-nucleus floor (Nguyen, Grubman endothelial).** This one rule replaces v1's 3-nucleus Nguyen exploratory run.

- Nguyen: 7 donors enter for ARM and Motile, 4 for Dystrophic. CD163 (ARM), FTL and FTH1 (Dystrophic) are reproduced;
  the eight Motile markers are not.
- The APOE4 halves (3 carriers, 4 non-carriers) are assessable for ARM and Motile. CD163 is direction only in both,
  and matched random subsets reproduce it in 20% to 26% of draws (p<sub>weaker</sub> 0.49, 0.25): that is donor loss.
  The APOE4 interaction for CD163 is +2.65 log2, p 0.28.
- FTL and FTH1 are reproduced in the carrier half (3 donors). The non-carrier half has 1 donor.
- Grubman endothelial: all six libraries enter, log2FC +2.2 to +2.4. FDR 0.011 to 0.017 misses the registry's 0.01,
  so the verdict is direction only; the claim-level rule passes them.

### 5. Comparison with the teammate's production runs (corrected)

The teammate's verified runs reproduced Nguyen 11 of 11, Grubman 7 of 12 and Chia 4 or 5 of 6, each with its paper's
method.

- **Nguyen and Grubman.** Here the gap is the unit of replication: cell-level tests treat nuclei as replicates, and
  the donor-level reference is thin.
- **Chia.** The counts already agree (5 of 6 here). With the paper's sex term (S2) the count is 4, as in the
  teammate's run on the deposited data.
- **Rodriguez-Rodriguez** was not in the teammate's set. For it, the gap between this run's 4 and the paper's 11 is
  the test (edgeR quasi-likelihood against DESeq2 Wald, both donor-level), not the unit of replication (S3).

### 6. Limitations and what is provisional

- **Power.** With 3 to 16 donors per group, half-level tests and interactions can detect only effects larger than
  those claimed (see "The flag question").
- **Flags.** Sex is inferred from XIST/chrY for GSE243292, GSE287652 and the GSE138852 libraries (B1). GSE243292's
  call rests on chrY alone. Age and PMI are split at the pool medians (72 years, 26.5 h), per the context file.
- **One method throughout:** edgeR quasi-likelihood, no covariates. The papers' choices are tested only as S2 and S3.
- **Adaptations.** The seven adapted claims test broad classes, not the papers' subtypes. Farrell's labels are the
  fable5.1 team's, not the authors'.
- **Chia DLB/PDD (v3).** The DLB and PDD donors' nuclear composition does not match their recorded region. C04-C06
  are counted as reproduced under the registry rule with that qualification; see S6.
- **Estrella.** The primary keeps the summed libraries, as instructed; S4 removes the batch. The ribosomal, HLA-B and
  CLDN5 results lean partly on the batch.
- **Gene filter.** `filterByExpr` is redone in every subset, so the genome-wide BH set changes slightly between
  analyses.
- **Not done, as instructed:** no effect-size agreement analysis between halves and full data. Nothing pushed to
  GitHub.

### 7. Files

The same paths are used locally (`analyses/metadata_sensitivity_claims/`) and on NEMO
(`results/sort_audit/analyses/metadata_sensitivity_claims/`, with assembled tables in `tables/local_copies/`).

- **`report.md`, `methods.md`, `actions_reasons_log.txt`:** this report, the methods (section 8 for v2), and the step
  log with job IDs.
- **`tables/README.md`:** every table, current version (v2) under unversioned names.
- **`superseded/v1_2026-11-13T1323/`, `superseded/v2_2026-11-13T1405/`:** v1 and v2 report, methods and tables.
- **`scripts/`:** v1 steps 00-06, plus v2 `03b`, `05_report_v2.py`, `06_write_report_v2.py`, `07_paper_method_checks.R`
  and `00b_install_deseq2.R`; v3 `08_chia_striatal.R`.

## Reply to the review

The review's findings are accepted except where noted. The review file is unchanged.

1. **Nominal tier (1a).** Agreed. Six of the reproduced claims pass only at the nominal P, now shown as a tier. Version
   1 named Rodriguez-Rodriguez C03 as nominal but did not count the six together.
2. **Claim-level rule (1a).** Reported as S1, post hoc, beside the registry rule, which stays primary as instructed.
   Reproducing the review's figure from v1's p-values gives 36 of 41. The rule depends on the correction: with Holm
   instead of BH it gives 17 of 41 (v2: 21 of 45). So the claim-level count is also a choice, not a property of the
   data.
3. **Rodriguez-Rodriguez (1b).** The DESeq2 result is reproduced (S3: 11 of 11). One correction to the review: v1's
   §6 did not attribute the Rodriguez-Rodriguez gap to the unit of replication. Rodriguez-Rodriguez was not in the
   teammate's runs, and v1 §3 attributed its seven misses to edgeR against DESeq2. v1's §6 sentence was too broad for
   Chia, though, and is corrected.
4. **Chia sex (1c).** Agreed, and reproduced (S2: C02 P 0.26).
5. **Estrella batch (2).** Agreed, and reproduced (S4). Because the batch sits only in controls, the one-batch fit is
   the cleaner estimate. It is kept as a sensitivity on instruction, and the Estrella rows carry that caveat. The
   shrinkage is 20% to 44% here (the review says 30% to 45%); RPS27 and RPL23A shrink by about 20%.
6. **Grubman C11, C12 (3).** Agreed; the v1 reading of the C3 sentence was wrong. Both are now tested as adaptations.
7. **Grubman C01-C03 floor (3, 5). Partly disagree.** The review keeps Nguyen untestable at the 10-nucleus floor but
   tests Grubman endothelial at a 2-nucleus floor. That uses two floors for one rule. A 2-nucleus floor also makes
   Nguyen testable (7 donors for ARM). So the primary keeps one floor (10), and S5 applies 2 to every unit where the
   floor binds. At 2 nuclei Grubman MEF2C and NFKBIA have FDR 0.017 and 0.011, not below 0.01 as the review reports.
   The genome-wide BH set here is only 74 genes, and forcing claim genes in one at a time, as the review's check did,
   changes it.
8. **Farrell via the registry column (3).** Done. Two caveats: that column has no "Pericyte" label ("Mural cell" was
   used), and the label source changes the answer. With the registry's labels, C01 (endothelial) is reproduced; with
   v1's Azimuth-named clusters, the astrocyte claims were direction only and are now opposite in sign, near zero.
9. **Flag conclusion (4).** Agreed; rewritten. "Direction is stable" is dropped as a conclusion. Interactions with a
   cell under 3 donors are now "not assessable". The review's minimum detectable difference of about 4 log2 holds for
   the heat-shock genes. For the ribosomal genes it is 1.3 to 2.3 log2, still larger than their effects.
10. **Within-study age and PMI splits (4). Not done.** The context file defines the age and PMI flags by the pool
    median, and B2 to B4 use the same definition. A within-study split would be a different flag. It would only add
    an Estrella age half, whose interactions are already underpowered, so it could not change the conclusion.
11. **Follow-up, Chia tissue composition (addendum, point 3).** Accepted. It is added as S6 with both of the
    reviewer's options (covariate; low-striatal donors only). The result matches the reviewer's indicative check:
    - MSR1 is not explained by striatal content: C05 passes both variants.
    - The HSPA1A fold changes shrink by about 1 log2 with the covariate: C04 and C06 fall to P 0.051 and 0.11.
    - C06 passes on the low-striatal PDD donors; C04 cannot be tested there.
    The primary count is unchanged at 10, with C03-C06 qualified, as instructed.
12. **Follow-up, detectable differences (addendum, point 4).** Agreed that the model's own standard error would be
    better than abs(estimate) / z(p). Not redone in this pass; the conclusion does not depend on it.
