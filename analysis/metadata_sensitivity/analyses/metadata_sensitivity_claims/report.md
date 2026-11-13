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

| Claim | Gene, cells, comparison | Full data: registry / claim-level | Flag | Half A | Half B | Interaction, B minus A |
|---|---|---|---|---|---|---|
| farrell2025_C01 | APOE, Endothelial cell (adapted: registry: Endothelial), DSAD vs EOAD | **reproduced** / reproduced | pmi | >= 26.5 h (4/3): direction only; random 0.12, p<sub>weaker</sub> 0.48 | < 26.5 h (4/1): not assessable | not assessable (ge:case:4, lt:case:4, ge:control:3, lt:control:1) |
| farrell2025_C01 | APOE, Endothelial cell (adapted: registry: Endothelial), DSAD vs EOAD | **reproduced** / reproduced | sex | women (4/3): direction only; random 0.12, p<sub>weaker</sub> 0.09 | men (4/1): not assessable | not assessable (F:case:4, M:case:4, F:control:3, M:control:1) |
| rodriguez2025_C01 | BIN1, Oligodendrocyte, preclinical AD vs control | **reproduced** / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C03 | RELN, Inhibitory neuron, preclinical AD vs control | **reproduced** / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C09 | AQP4, Astro_s2, preclinical AD vs control | **reproduced** / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C11 | FGF1, Inh_s1, preclinical AD vs control | **reproduced** / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| chia2025_C01 | MSR1, Microglia, AD vs control | **reproduced** / reproduced | sex | women (3/2): not assessable | men (1/2): not assessable | not assessable (F:case:3, M:case:1, F:control:2, M:control:2) |
| chia2025_C02 | HSPA1A, Oligodendrocyte, AD vs control | **reproduced** / reproduced | sex | women (3/2): not assessable | men (1/2): not assessable | not assessable (F:case:3, M:case:1, F:control:2, M:control:2) |
| chia2025_C04 | HSPA1A, Oligodendrocyte, DLB vs control | **reproduced** / reproduced (qualified: striatal tissue in DLB/PDD donors, S6) | sex | women (3/2): not assessable | men (3/2): not assessable | not assessable (F:case:3, M:case:3, F:control:2, M:control:2) |
| chia2025_C05 | MSR1, Microglia, PDD vs control | **reproduced** / reproduced (qualified: striatal tissue in DLB/PDD donors, S6) | sex | women (3/2): not assessable | men (3/2): not assessable | not assessable (F:case:3, M:case:3, F:control:2, M:control:2) |
| chia2025_C06 | HSPA1A, Oligodendrocyte, PDD vs control | **reproduced** / reproduced (qualified: striatal tissue in DLB/PDD donors, S6) | sex | women (3/2): not assessable | men (3/2): not assessable | not assessable (F:case:3, M:case:3, F:control:2, M:control:2) |
| grubman2019_C04 | CX3CR1, Microglia, AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| grubman2019_C05 | P2RY12, Microglia, AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| grubman2019_C06 | P2RY13, Microglia, AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| grubman2019_C08 | CD83, Microglia, AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| grubman2019_C09 | LPAR6, Microglia, AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| grubman2019_C10 | GPR183, Microglia, AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| grubman2019_C11 | C3, a2 (adapted: authors' astrocytes), AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| grubman2019_C12 | APOE, OPC subpopulations (adapted: authors' OPCs), AD vs control | direction only / reproduced | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| farrell2025_C02 | APOE, Pericyte (adapted: registry: Mural cell), DSAD vs EOAD | direction only / reproduced | pmi | >= 26.5 h (4/3): direction only; random 0.11, p<sub>weaker</sub> 0.12 | < 26.5 h (4/1): not assessable | not assessable (ge:case:4, lt:case:4, ge:control:3, lt:control:1) |
| farrell2025_C02 | APOE, Pericyte (adapted: registry: Mural cell), DSAD vs EOAD | direction only / reproduced | sex | women (4/3): direction only; random 0.14, p<sub>weaker</sub> 0.74 | men (4/1): not assessable | not assessable (F:case:4, M:case:4, F:control:3, M:control:1) |
| rodriguez2025_C02 | FBN2, Inhibitory neuron, preclinical AD vs control | direction only / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C04 | SPRY4-AS1, Inhibitory neuron, preclinical AD vs control | direction only / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C05 | FGF1, Inhibitory neuron, preclinical AD vs control | direction only / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C06 | RELN, Excitatory neuron, preclinical AD vs control | direction only / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C07 | SNX31, Inhibitory neuron, preclinical AD vs control | direction only / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C08 | SNX31, Excitatory neuron, preclinical AD vs control | direction only / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| rodriguez2025_C10 | ENC1, Inh_s0, preclinical AD vs control | direction only / reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | not assessable (F:case:2, M:case:2, F:control:2, M:control:2) |
| chia2025_C03 | MSR1, Microglia, DLB vs control | direction only / reproduced (qualified: striatal tissue in DLB/PDD donors, S6) | sex | women (3/2): not assessable | men (3/2): not assessable | not assessable (F:case:3, M:case:3, F:control:2, M:control:2) |
| estrella2026_C01 | HSPA1A, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.01, p<sub>weaker</sub> 0.38 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C01 | HSPA1A, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.09, p<sub>weaker</sub> 0.76 | not estimable (a cell has no donor) |
| estrella2026_C01 | HSPA1A, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.95 | men (6/3): direction only; random 0.01, p<sub>weaker</sub> 0.21 | -2.12 (p 0.15); detectable >= 4.1 |
| estrella2026_C02 | HSPA1B, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.00, p<sub>weaker</sub> 0.37 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C02 | HSPA1B, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.05, p<sub>weaker</sub> 0.81 | not estimable (a cell has no donor) |
| estrella2026_C02 | HSPA1B, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.00, p<sub>weaker</sub> 0.99 | men (6/3): direction only; random 0.01, p<sub>weaker</sub> 0.13 | -2.28 (p 0.13); detectable >= 4.2 |
| estrella2026_C03 | HSPH1, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.04, p<sub>weaker</sub> 0.48 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C03 | HSPH1, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.14, p<sub>weaker</sub> 0.86 | not estimable (a cell has no donor) |
| estrella2026_C03 | HSPH1, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.03, p<sub>weaker</sub> 0.77 | men (6/3): direction only; random 0.01, p<sub>weaker</sub> 0.48 | -0.55 (p 0.66); detectable >= 3.5 |
| estrella2026_C04 | HSP90AA1, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.09, p<sub>weaker</sub> 0.31 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C04 | HSP90AA1, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.14, p<sub>weaker</sub> 0.89 | not estimable (a cell has no donor) |
| estrella2026_C04 | HSP90AA1, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.03, p<sub>weaker</sub> 0.85 | men (6/3): direction only; random 0.01, p<sub>weaker</sub> 0.15 | -1.09 (p 0.28); detectable >= 2.8 |
| estrella2026_C05 | RPS11, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.05, p<sub>weaker</sub> 0.33 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C05 | RPS11, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.04, p<sub>weaker</sub> 0.42 | not estimable (a cell has no donor) |
| estrella2026_C05 | RPS11, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.03, p<sub>weaker</sub> 0.40 | men (6/3): direction only; random 0.03, p<sub>weaker</sub> 0.54 | +0.29 (p 0.53); detectable >= 1.3 |
| estrella2026_C06 | RPS13, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.00, p<sub>weaker</sub> 0.34 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C06 | RPS13, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.01, p<sub>weaker</sub> 0.13 | not estimable (a cell has no donor) |
| estrella2026_C06 | RPS13, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.41 | men (6/3): direction only; random 0.02, p<sub>weaker</sub> 0.53 | +0.25 (p 0.69); detectable >= 1.7 |
| estrella2026_C07 | RPS27, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.04, p<sub>weaker</sub> 0.21 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C07 | RPS27, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.06, p<sub>weaker</sub> 0.19 | not estimable (a cell has no donor) |
| estrella2026_C07 | RPS27, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.69 | men (6/3): direction only; random 0.03, p<sub>weaker</sub> 0.33 | +0.13 (p 0.85); detectable >= 1.9 |
| estrella2026_C08 | RPS27A, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.00, p<sub>weaker</sub> 0.35 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C08 | RPS27A, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00, p<sub>weaker</sub> 0.23 | not estimable (a cell has no donor) |
| estrella2026_C08 | RPS27A, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.52 | men (6/3): direction only; random 0.02, p<sub>weaker</sub> 0.45 | +0.17 (p 0.78); detectable >= 1.8 |
| estrella2026_C10 | RPL9, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.02, p<sub>weaker</sub> 0.37 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C10 | RPL9, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.04, p<sub>weaker</sub> 0.17 | not estimable (a cell has no donor) |
| estrella2026_C10 | RPL9, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.35 | men (6/3): direction only; random 0.03, p<sub>weaker</sub> 0.58 | +0.21 (p 0.73); detectable >= 1.7 |
| estrella2026_C11 | RPL23A, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.01, p<sub>weaker</sub> 0.34 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C11 | RPL23A, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.04, p<sub>weaker</sub> 0.17 | not estimable (a cell has no donor) |
| estrella2026_C11 | RPL23A, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.43 | men (6/3): direction only; random 0.02, p<sub>weaker</sub> 0.49 | +0.11 (p 0.86); detectable >= 1.7 |
| estrella2026_C12 | RPL41, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.00, p<sub>weaker</sub> 0.21 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C12 | RPL41, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00, p<sub>weaker</sub> 0.18 | not estimable (a cell has no donor) |
| estrella2026_C12 | RPL41, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.70 | men (6/3): direction only; random 0.03, p<sub>weaker</sub> 0.36 | +0.01 (p 0.99); detectable >= 2.3 |
| estrella2026_C13 | HLA-B, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.00, p<sub>weaker</sub> 0.47 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C13 | HLA-B, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00, p<sub>weaker</sub> 0.26 | not estimable (a cell has no donor) |
| estrella2026_C13 | HLA-B, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.00, p<sub>weaker</sub> 0.54 | men (6/3): direction only; random 0.00, p<sub>weaker</sub> 0.51 | +0.12 (p 0.85); detectable >= 1.8 |
| estrella2026_C14 | CLDN5, Capillary EC, AD vs control | direction only / reproduced | age | >= 72 y (14/6): direction only; random 0.01, p<sub>weaker</sub> 0.21 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C14 | CLDN5, Capillary EC, AD vs control | direction only / reproduced | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00, p<sub>weaker</sub> 0.49 | not estimable (a cell has no donor) |
| estrella2026_C14 | CLDN5, Capillary EC, AD vs control | direction only / reproduced | sex | women (10/4): direction only; random 0.01, p<sub>weaker</sub> 0.73 | men (6/3): direction only; random 0.03, p<sub>weaker</sub> 0.25 | -0.31 (p 0.5); detectable >= 1.3 |
| grubman2019_C07 | CD86, Microglia, AD vs control | direction only / direction only | sex | women (1/1): not assessable | men (2/2): not assessable | not assessable (F:case:1, M:case:2, F:control:1, M:control:2) |
| farrell2025_C03 | APOE, Astrocyte (adapted: registry: Astrocyte), DSAD vs EOAD | not reproduced / not reproduced | pmi | >= 26.5 h (4/3): not reproduced; random 0.00, p<sub>weaker</sub> 0.14 | < 26.5 h (4/1): not assessable | not assessable (ge:case:4, lt:case:4, ge:control:3, lt:control:1) |
| farrell2025_C03 | APOE, Astrocyte (adapted: registry: Astrocyte), DSAD vs EOAD | not reproduced / not reproduced | sex | women (4/3): not reproduced; random 0.00, p<sub>weaker</sub> 0.29 | men (4/1): not assessable | not assessable (F:case:4, M:case:4, F:control:3, M:control:1) |
| farrell2025_C04 | APOE, Microglia (adapted: registry: Microglia/PVM), DSAD vs EOAD | direction only / direction only | pmi | >= 26.5 h (4/3): direction only; random 0.00, p<sub>weaker</sub> 0.62 | < 26.5 h (4/1): not assessable | not assessable (ge:case:4, lt:case:4, ge:control:3, lt:control:1) |
| farrell2025_C04 | APOE, Microglia (adapted: registry: Microglia/PVM), DSAD vs EOAD | direction only / direction only | sex | women (4/3): direction only; random 0.00, p<sub>weaker</sub> 0.61 | men (4/1): not assessable | not assessable (F:case:4, M:case:4, F:control:3, M:control:1) |
| farrell2025_C05 | APOE, Astrocyte (adapted: registry: Astrocyte), DSAD vs control | not reproduced / not reproduced | pmi | >= 26.5 h (4/1): not assessable | < 26.5 h (4/3): direction only; random 0.00, p<sub>weaker</sub> 0.68 | not assessable (ge:case:4, lt:case:4, ge:control:1, lt:control:3) |
| farrell2025_C05 | APOE, Astrocyte (adapted: registry: Astrocyte), DSAD vs control | not reproduced / not reproduced | sex | women (4/1): not assessable | men (4/3): direction only; random 0.00, p<sub>weaker</sub> 0.91 | not assessable (F:case:4, M:case:4, F:control:1, M:control:3) |
| estrella2026_C09 | RPL3, Capillary EC, AD vs control | direction only / direction only | age | >= 72 y (14/6): direction only; random 0.00, p<sub>weaker</sub> 0.38 | < 72 y (2/1): not assessable | not assessable (ge:case:14, lt:case:2, ge:control:6, lt:control:1) |
| estrella2026_C09 | RPL3, Capillary EC, AD vs control | direction only / direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00, p<sub>weaker</sub> 0.31 | not estimable (a cell has no donor) |
| estrella2026_C09 | RPL3, Capillary EC, AD vs control | direction only / direction only | sex | women (10/4): direction only; random 0.00, p<sub>weaker</sub> 0.32 | men (6/3): direction only; random 0.01, p<sub>weaker</sub> 0.63 | +0.27 (p 0.65); detectable >= 1.7 |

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

| Analysis | Tested (of 59) | Untestable | Reproduced, registry rule | of which nominal-P tier | Reproduced, claim-level rule | Direction only (registry) | Against the claim (registry) |
|---|---|---|---|---|---|---|---|
| **Primary** (registry rule; S1 = the claim-level column; C03-C06 qualified, see S6) | 45 | 14 | 10 | 6 | 40 | 33 | 2 |
| S2 Chia with sex (post hoc) | 45 | 14 | 9 | 5 | 38 | 34 | 2 |
| S3 Rodriguez-Rodriguez with DESeq2 (post hoc) | 45 | 14 | 17 | 6 | 40 | 26 | 2 |
| S4 Estrella one batch (post hoc) | 45 | 14 | 10 | 6 | 33 | 33 | 2 |
| S2+S3+S4 together (post hoc) | 45 | 14 | 16 | 5 | 32 | 27 | 2 |
| S5 2-nucleus floor (post hoc) | 59 | 0 | 13 | 6 | 46 | 43 | 3 |
| S6a Chia, striatal fraction as covariate (post hoc) | 45 | 14 | 8 | 4 | 39 | 35 | 2 |
| S6b Chia, DLB/PDD donors < 20% striatal (post hoc) | 43 | 16 | 9 | 5 | 38 | 32 | 2 |

Per paper, reproduced under the registry rule / under the claim-level rule:

| Paper | tested (primary) | Primary | S2 Chia with sex | S3 Rodr. with DESeq2 | S4 Estrella one batch | S2+S3+S4 together | S5 2-nucleus floor | S6a striatal covariate | S6b < 20% striatal |
|---|---|---|---|---|---|---|---|---|---|
| nguyen2020 | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 3 / 5 | 0 / 0 | 0 / 0 |
| chia2025 | 6 | 5 / 6 | 4 / 4 | 5 / 6 | 5 / 5 | 4 / 4 | 5 / 5 | 3 / 5 | 4 / 4 |
| farrell2025 | 5 | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 |
| estrella2026 | 14 | 0 / 13 | 0 / 13 | 0 / 13 | 0 / 8 | 0 / 8 | 0 / 12 | 0 / 13 | 0 / 13 |
| grubman2019 | 9 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 7 | 0 / 7 | 0 / 11 | 0 / 8 | 0 / 8 |
| rodriguez2025 | 11 | 4 / 11 | 4 / 11 | 11 / 11 | 4 / 11 | 11 / 11 | 4 / 11 | 4 / 11 | 4 / 11 |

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

| Study (paper) | Registered | Untestable | Tested (adapted) | Reproduced, registry (nominal tier) | Reproduced, claim-level | Direction only / against (registry) | Tested claims with an assessable half | Registry-reproduced with an assessable half | Holds in every half / lost by donor loss / depends on a flag |
|---|---|---|---|---|---|---|---|---|---|
| GSE243292 (nguyen2020) | 11 | 11 | 0 (0) | 0 (0) | 0 | 0 / 0 | 0 | 0 | 0 / 0 / 0 |
| GSE303823 (chia2025) | 6 | 0 | 6 (0) | 5 (5) | 6 | 1 / 0 | 0 | 0 | 0 / 0 / 0 |
| GSE284141 (farrell2025) | 5 | 0 | 5 (5) | 1 (0) | 2 | 2 / 2 | 5 | 1 | 0 / 2 / 0 |
| GSE327289 (estrella2026) | 14 | 0 | 14 (0) | 0 (0) | 13 | 14 / 0 | 14 | 0 | 0 / 0 / 0 |
| GSE138852 (grubman2019) | 12 | 3 | 9 (2) | 0 (0) | 8 | 9 / 0 | 0 | 0 | 0 / 0 / 0 |
| GSE287652 (rodriguez2025) | 11 | 0 | 11 (0) | 4 (1) | 11 | 7 / 0 | 0 | 0 | 0 / 0 / 0 |
| **All six** | 59 | 14 | 45 (7) | 10 (6) | 40 | 33 / 2 | 19 | 1 | 0 / 2 / 0 |

The one "lost by donor loss" claim is Farrell C01 (adapted), counted once per flag (sex, PMI) in `claim_flag_categories.tsv`.

## Summary per flag

| Flag | Studies it splits (tested claims) | Tested claims with an assessable half | Half verdicts (registry rule) | Registry-reproduced / claim-level-reproduced with an assessable half | Smallest p<sub>weaker</sub> | Interactions estimated / assessable / p < 0.05 | Detectable difference (log2, assessable) |
|---|---|---|---|---|---|---|---|
| sex | GSE138852(9), GSE284141(5), GSE287652(11), GSE303823(6), GSE327289(14) | 19 | direction_only:32, not_reproduced:1 | 1 / 15 | 0.09 | 45 / 14 / 0 | 1.3-4.2 |
| apoe4 | GSE327289(14) | 14 | direction_only:14 | 0 / 13 | 0.13 | 0 / 0 / 0 |  |
| age | GSE327289(14) | 14 | direction_only:14 | 0 / 13 | 0.21 | 14 / 0 / 0 |  |
| pmi | GSE284141(5) | 5 | direction_only:4, not_reproduced:1 | 1 / 2 | 0.12 | 5 / 0 / 0 |  |
| chemistry | none (constant within every study) | 0 |  | 0 / 0 |  | 0 / 0 / 0 |  |
| region | none (constant within every study) | 0 |  | 0 / 0 |  | 0 / 0 / 0 |  |
| sort | none (constant within every study) | 0 |  | 0 / 0 |  | 0 / 0 / 0 |  |
| study | not applicable: every claim is tested inside its own study | | | | | | |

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

| Claim | Gene | Cells (claim) | Comparison | Donors | log2FC | p (registry) | Registry rule | q (claim-level) | Claim-level rule |
|---|---|---|---|---|---|---|---|---|---|
| grubman2019_C01 | HLA-E | Endothelial | AD vs control | 1/3 |  |  | untestable |  | untestable |
| grubman2019_C02 | MEF2C | Endothelial | AD vs control | 1/3 |  |  | untestable |  | untestable |
| grubman2019_C03 | NFKBIA | Endothelial | AD vs control | 1/3 |  |  | untestable |  | untestable |
| grubman2019_C04 | CX3CR1 | Microglia | AD vs control | 3/3 | -2.45 | 0.026 | direction only | 0.00093 | reproduced |
| grubman2019_C05 | P2RY12 | Microglia | AD vs control | 3/3 | -1.69 | 0.1 | direction only | 0.0034 | reproduced |
| grubman2019_C06 | P2RY13 | Microglia | AD vs control | 3/3 | -2.64 | 0.05 | direction only | 0.0015 | reproduced |
| grubman2019_C07 | CD86 | Microglia | AD vs control | 3/3 | -1.59 | 0.29 | direction only | 0.014 | direction only |
| grubman2019_C08 | CD83 | Microglia | AD vs control | 3/3 | -4.12 | 0.037 | direction only | 0.0011 | reproduced |
| grubman2019_C09 | LPAR6 | Microglia | AD vs control | 3/3 | -1.63 | 0.043 | direction only | 0.0014 | reproduced |
| grubman2019_C10 | GPR183 | Microglia | AD vs control | 3/3 | -1.91 | 0.24 | direction only | 0.009 | reproduced |
| grubman2019_C11 | C3 | a2 (adapted: authors' astrocytes) | AD vs control | 3/3 | +2.85 | 0.03 | direction only | 0.0011 | reproduced |
| grubman2019_C12 | APOE | OPC subpopulations (adapted: authors' OPCs) | AD vs control | 3/3 | -1.58 | 0.046 | direction only | 0.0011 | reproduced |
| nguyen2020_C01 | CD163 | ARM | ARM vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C02 | ARHGAP15 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C03 | ARHGAP24 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C04 | BMP2K | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C05 | CSGALNACT1 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C06 | FGD4 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C07 | FOXP1 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C08 | N4BP2L2 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C09 | USP39 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |  | untestable |
| nguyen2020_C10 | FTL | Dystrophic | Dystrophic vs homeostatic | 1 with both states |  |  | untestable |  | untestable |
| nguyen2020_C11 | FTH1 | Dystrophic | Dystrophic vs homeostatic | 1 with both states |  |  | untestable |  | untestable |
| farrell2025_C01 | APOE | Endothelial cell (adapted: registry: Endothelial) | DSAD vs EOAD | 8/4 | +1.65 | 0.046 | **reproduced** | 0.0016 | reproduced |
| farrell2025_C02 | APOE | Pericyte (adapted: registry: Mural cell) | DSAD vs EOAD | 8/4 | +1.57 | 0.06 | direction only | 0.0034 | reproduced |
| farrell2025_C03 | APOE | Astrocyte (adapted: registry: Astrocyte) | DSAD vs EOAD | 8/4 | -0.03 | 0.98 | not reproduced | 0.54 | not reproduced |
| farrell2025_C04 | APOE | Microglia (adapted: registry: Microglia/PVM) | DSAD vs EOAD | 8/4 | -0.15 | 0.84 | direction only | 0.34 | direction only |
| farrell2025_C05 | APOE | Astrocyte (adapted: registry: Astrocyte) | DSAD vs control | 8/4 | -0.06 | 0.97 | not reproduced | 0.55 | not reproduced |
| rodriguez2025_C01 | BIN1 | Oligodendrocyte | preclinical AD vs control | 4/4 | +0.67 | 0.029 | **reproduced** | 0.0016 | reproduced |
| rodriguez2025_C02 | FBN2 | Inhibitory neuron | preclinical AD vs control | 4/4 | +1.39 | 0.059 | direction only | 0.0006 | reproduced |
| rodriguez2025_C03 | RELN | Inhibitory neuron | preclinical AD vs control | 4/4 | -1.05 | 0.0075 (nominal) | **reproduced** | 0.006 | reproduced |
| rodriguez2025_C04 | SPRY4-AS1 | Inhibitory neuron | preclinical AD vs control | 4/4 | -1.69 | 0.074 | direction only | 0.0018 | reproduced |
| rodriguez2025_C05 | FGF1 | Inhibitory neuron | preclinical AD vs control | 4/4 | -1.18 | 0.074 | direction only | 0.0018 | reproduced |
| rodriguez2025_C06 | RELN | Excitatory neuron | preclinical AD vs control | 4/4 | -4.43 | 0.065 | direction only | 0.0016 | reproduced |
| rodriguez2025_C07 | SNX31 | Inhibitory neuron | preclinical AD vs control | 4/4 | +2.20 | 0.066 | direction only | 0.0014 | reproduced |
| rodriguez2025_C08 | SNX31 | Excitatory neuron | preclinical AD vs control | 4/4 | +2.49 | 0.055 | direction only | 0.0011 | reproduced |
| rodriguez2025_C09 | AQP4 | Astro_s2 | preclinical AD vs control | 4/4 | +1.28 | 0.019 | **reproduced** | 0.0006 | reproduced |
| rodriguez2025_C10 | ENC1 | Inh_s0 | preclinical AD vs control | 4/4 | +1.42 | 0.19 | direction only | 0.00093 | reproduced |
| rodriguez2025_C11 | FGF1 | Inh_s1 | preclinical AD vs control | 4/4 | -2.11 | 0.0086 | **reproduced** | 0.0006 | reproduced |
| chia2025_C01 | MSR1 | Microglia | AD vs control | 4/4 | +1.40 | 0.035 (nominal) | **reproduced** | 0.021 | reproduced |
| chia2025_C02 | HSPA1A | Oligodendrocyte | AD vs control | 4/4 | +1.88 | 0.037 (nominal) | **reproduced** | 0.022 | reproduced |
| chia2025_C03 | MSR1 | Microglia | DLB vs control | 6/4 | +1.72 | 0.087 (nominal) | direction only (qualified: striatal tissue in DLB/PDD donors, S6) | 0.048 | reproduced |
| chia2025_C04 | HSPA1A | Oligodendrocyte | DLB vs control | 6/4 | +2.95 | 0.0035 (nominal) | **reproduced** (qualified: striatal tissue in DLB/PDD donors, S6) | 0.0034 | reproduced |
| chia2025_C05 | MSR1 | Microglia | PDD vs control | 6/4 | +1.76 | 0.0064 (nominal) | **reproduced** (qualified: striatal tissue in DLB/PDD donors, S6) | 0.0057 | reproduced |
| chia2025_C06 | HSPA1A | Oligodendrocyte | PDD vs control | 6/4 | +2.90 | 0.017 (nominal) | **reproduced** (qualified: striatal tissue in DLB/PDD donors, S6) | 0.012 | reproduced |
| estrella2026_C01 | HSPA1A | Capillary EC | AD vs control | 16/7 | +2.53 | 0.1 | direction only | 0.006 | reproduced |
| estrella2026_C02 | HSPA1B | Capillary EC | AD vs control | 16/7 | +2.35 | 0.13 | direction only | 0.0097 | reproduced |
| estrella2026_C03 | HSPH1 | Capillary EC | AD vs control | 16/7 | +2.28 | 0.076 | direction only | 0.0034 | reproduced |
| estrella2026_C04 | HSP90AA1 | Capillary EC | AD vs control | 16/7 | +1.91 | 0.065 | direction only | 0.0024 | reproduced |
| estrella2026_C05 | RPS11 | Capillary EC | AD vs control | 16/7 | +0.74 | 0.08 | direction only | 0.0034 | reproduced |
| estrella2026_C06 | RPS13 | Capillary EC | AD vs control | 16/7 | +0.75 | 0.15 | direction only | 0.014 | reproduced |
| estrella2026_C07 | RPS27 | Capillary EC | AD vs control | 16/7 | +1.07 | 0.085 | direction only | 0.0042 | reproduced |
| estrella2026_C08 | RPS27A | Capillary EC | AD vs control | 16/7 | +0.71 | 0.18 | direction only | 0.019 | reproduced |
| estrella2026_C09 | RPL3 | Capillary EC | AD vs control | 16/7 | +0.40 | 0.43 | direction only | 0.1 | direction only |
| estrella2026_C10 | RPL9 | Capillary EC | AD vs control | 16/7 | +0.86 | 0.099 | direction only | 0.006 | reproduced |
| estrella2026_C11 | RPL23A | Capillary EC | AD vs control | 16/7 | +0.83 | 0.11 | direction only | 0.0078 | reproduced |
| estrella2026_C12 | RPL41 | Capillary EC | AD vs control | 16/7 | +0.84 | 0.22 | direction only | 0.03 | reproduced |
| estrella2026_C13 | HLA-B | Capillary EC | AD vs control | 16/7 | +0.56 | 0.28 | direction only | 0.047 | reproduced |
| estrella2026_C14 | CLDN5 | Capillary EC | AD vs control | 16/7 | +0.53 | 0.17 | direction only | 0.017 | reproduced |

### 4. Sensitivity analyses, in detail (all post hoc)

**S2, Chia with sex (edgeR quasi-likelihood, `~ sex + condition`).**

| Claim | Gene | Primary log2FC, p | Sensitivity log2FC, p | Registry rule: primary → sensitivity | Claim-level rule: primary → sensitivity |
|---|---|---|---|---|---|
| chia2025_C01 | MSR1 | +1.40, 0.035 | +1.32, 0.03 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C02 | HSPA1A | +1.88, 0.037 | +0.89, 0.26 | reproduced → direction only | reproduced → direction only |
| chia2025_C03 | MSR1 | +1.72, 0.087 | +0.85, 0.31 | direction only → direction only | reproduced → direction only |
| chia2025_C04 | HSPA1A | +2.95, 0.0035 | +2.76, 0.0022 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C05 | MSR1 | +1.76, 0.0064 | +1.47, 0.0094 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C06 | HSPA1A | +2.90, 0.017 | +2.21, 0.022 | reproduced → reproduced | reproduced → reproduced |

p is nominal (the registry's criterion for Chia). Donors: AD 3 women, 1 man; DLB and PDD 3 and 3; controls 2 and 2.

**S3, Rodriguez-Rodriguez with DESeq2 (Wald, `~ condition`).**

| Claim | Gene | Primary log2FC, p | Sensitivity log2FC, p | Registry rule: primary → sensitivity | Claim-level rule: primary → sensitivity |
|---|---|---|---|---|---|
| rodriguez2025_C01 | BIN1 | +0.67, 0.029 | +0.68, 0.0039 | reproduced → reproduced | reproduced → reproduced |
| rodriguez2025_C02 | FBN2 | +1.39, 0.059 | +1.44, 1.4e-05 | direction only → reproduced | reproduced → reproduced |
| rodriguez2025_C03 | RELN | -1.05, 0.0075 | -1.01, 0.0024 | reproduced → reproduced | reproduced → reproduced |
| rodriguez2025_C04 | SPRY4-AS1 | -1.69, 0.074 | -1.64, 0.0039 | direction only → reproduced | reproduced → reproduced |
| rodriguez2025_C05 | FGF1 | -1.18, 0.074 | -1.11, 0.015 | direction only → reproduced | reproduced → reproduced |
| rodriguez2025_C06 | RELN | -4.43, 0.065 | -4.35, 0.00083 | direction only → reproduced | reproduced → reproduced |
| rodriguez2025_C07 | SNX31 | +2.20, 0.066 | +2.22, 0.00069 | direction only → reproduced | reproduced → reproduced |
| rodriguez2025_C08 | SNX31 | +2.49, 0.055 | +2.64, 4.7e-05 | direction only → reproduced | reproduced → reproduced |
| rodriguez2025_C09 | AQP4 | +1.28, 0.019 | +1.29, 4.2e-06 | reproduced → reproduced | reproduced → reproduced |
| rodriguez2025_C10 | ENC1 | +1.42, 0.19 | +1.44, 0.0027 | direction only → reproduced | reproduced → reproduced |
| rodriguez2025_C11 | FGF1 | -2.11, 0.0086 | -2.04, 0.0011 | reproduced → reproduced | reproduced → reproduced |

p is DESeq2's BH padj (nominal for C03).

**S6, Chia with the striatal confound (version 3; post hoc).**

- **Striatal fraction.** Each donor's share of nuclei in the custom team's "MSN-like" (medium-spiny-neuron-like) state,
  from B3's `tables/gse303823_neuron_check.tsv` (copied here as `tables/gse303823_neuron_check_from_B3.tsv`).
  - DLB: DLB_2 0.32, DLB_4 0.00, DLB_5 0.35, DLB_6 0.01, DLB_7 0.54, DLB_8 0.41.
  - PDD: PDD_1 0.08, PDD_2 0.12, PDD_4 0.09, PDD_5 0.34, PDD_7 0.50, PDD_9 0.00.
  - Every AD and control donor: 0. C01 and C02 (AD against control) are therefore unaffected.
- **S6a.** The primary edgeR test with design `~ striatal fraction + condition`. The condition effect is estimated at
  a striatal fraction of 0, which is a linear extrapolation.
- **S6b.** `~ condition` on the DLB/PDD donors under 20% only (the reviewer's cut). The 3-donor rule applies.

| Claim | Gene | Primary log2FC, p | S6a log2FC, p | Registry rule: primary → sensitivity | Claim-level rule: primary → sensitivity |
|---|---|---|---|---|---|
| chia2025_C01 | MSR1 | +1.40, 0.035 | +1.40, 0.035 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C02 | HSPA1A | +1.88, 0.037 | +1.88, 0.037 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C03 | MSR1 | +1.72, 0.087 | +2.15, 0.087 | direction only → direction only | reproduced → reproduced |
| chia2025_C04 | HSPA1A | +2.95, 0.0035 | +1.96, 0.051 | reproduced → direction only | reproduced → reproduced |
| chia2025_C05 | MSR1 | +1.76, 0.0064 | +2.23, 0.0021 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C06 | HSPA1A | +2.90, 0.017 | +1.85, 0.11 | reproduced → direction only | reproduced → direction only |

| Claim | Gene | Primary log2FC, p | S6b log2FC, p | Registry rule: primary → sensitivity | Claim-level rule: primary → sensitivity |
|---|---|---|---|---|---|
| chia2025_C01 | MSR1 | +1.40, 0.035 | +1.40, 0.035 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C02 | HSPA1A | +1.88, 0.037 | +1.88, 0.037 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C05 | MSR1 | +1.76, 0.0064 | +2.00, 0.0079 | reproduced → reproduced | reproduced → reproduced |
| chia2025_C06 | HSPA1A | +2.90, 0.017 | +2.22, 0.023 | reproduced → reproduced | reproduced → reproduced |

p is nominal (the registry's criterion for Chia). C01 and C02 (AD against control) are unchanged: every AD and control donor has a striatal fraction of 0. S6b leaves DLB_4 and DLB_6 as the only DLB donors under 20%, so C03 and C04 are untestable there (2 < 3 donors); PDD keeps PDD_1, PDD_2, PDD_4 and PDD_9 against the 4 controls.

**S4, Estrella with one library per donor.** The five "...MG" tauopathy-batch libraries of controls D1669, D1703,
D2018, D2068 and D2097 were dropped. The same halves, random subsets and interactions were rerun.

| Claim | Gene | Primary log2FC, p | Sensitivity log2FC, p | Registry rule: primary → sensitivity | Claim-level rule: primary → sensitivity |
|---|---|---|---|---|---|
| estrella2026_C01 | HSPA1A | +2.53, 0.1 | +2.35, 0.18 | direction only → direction only | reproduced → reproduced |
| estrella2026_C02 | HSPA1B | +2.35, 0.13 | +2.01, 0.27 | direction only → direction only | reproduced → reproduced |
| estrella2026_C03 | HSPH1 | +2.28, 0.076 | +2.26, 0.14 | direction only → direction only | reproduced → reproduced |
| estrella2026_C04 | HSP90AA1 | +1.91, 0.065 | +1.76, 0.14 | direction only → direction only | reproduced → reproduced |
| estrella2026_C05 | RPS11 | +0.74, 0.08 | +0.48, 0.26 | direction only → direction only | reproduced → reproduced |
| estrella2026_C06 | RPS13 | +0.75, 0.15 | +0.48, 0.39 | direction only → direction only | reproduced → direction only |
| estrella2026_C07 | RPS27 | +1.07, 0.085 | +0.86, 0.21 | direction only → direction only | reproduced → reproduced |
| estrella2026_C08 | RPS27A | +0.71, 0.18 | +0.47, 0.43 | direction only → direction only | reproduced → direction only |
| estrella2026_C09 | RPL3 | +0.40, 0.43 | +0.22, 0.71 | direction only → direction only | direction only → direction only |
| estrella2026_C10 | RPL9 | +0.86, 0.099 | +0.60, 0.3 | direction only → direction only | reproduced → reproduced |
| estrella2026_C11 | RPL23A | +0.83, 0.11 | +0.66, 0.27 | direction only → direction only | reproduced → reproduced |
| estrella2026_C12 | RPL41 | +0.84, 0.22 | +0.62, 0.43 | direction only → direction only | reproduced → direction only |
| estrella2026_C13 | HLA-B | +0.56, 0.28 | +0.34, 0.56 | direction only → direction only | reproduced → direction only |
| estrella2026_C14 | CLDN5 | +0.53, 0.17 | +0.33, 0.43 | direction only → direction only | reproduced → direction only |

Halves in the one-batch fit: 56 assessable claim-halves, verdicts {'direction_only': 56}; matched random subsets reproduce the claims in 0% to 7% of draws; smallest p<sub>weaker</sub> 0.06. Sex interactions: 14 assessable, smallest p 0.11; detectable difference 1.2 to 4.4 log2.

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
