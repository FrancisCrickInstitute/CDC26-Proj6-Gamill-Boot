# B5: do the published claims hold when the data are filtered by a metadata flag?

For Mrinal Joshi, Crick Data Challenge 2026, Project 6. Written by the B5 agent, 2026-11-13 (runs finished about
13:20 UTC). Question, in Mrinal's words: filter by a flag such as sex and see "whether or not we can recapitulate the
findings of the data set just on one filtered set". Here the findings are the authors' own: the 59 claims a teammate
registered from the six studies of the excGSE263468 pool.

**Not blind.** The authors' own cell labels and claims are used throughout, by design. Three Farrell claims use an
adaptation (the authors' clusters named by our Pan-human Azimuth labels) and are marked "adapted" everywhere.

## The answer in one table

One row per tested claim and per flag that splits that claim's study into two halves. Each half shows its donors
(case/control), the claim's verdict in that half, the share of 200 **matched random subsets** (same numbers of case
and control donors, drawn from all of the claim's donors regardless of the flag) in which the claim is reproduced,
and p<sub>weaker</sub>, the share of those random subsets whose evidence for the claim is as weak as the half's or
weaker (a small value would mean the half did worse than losing donors explains). The interaction is the difference
in log2 fold change between the halves (B minus A: men minus women; no APOE4 minus carriers; below minus at/above the
median), tested in a model of all the claim's donors; p is nominal, BH is over the 51 estimable interaction tests;
"weak" means a flag-by-group cell has fewer than 3 donors. "Not assessable": fewer than 3 donors of a group in that
half (the context file's rule). Rows with a claim reproduced in the full data come first.

| Claim | Gene, cells, comparison | Full data | Flag | Half A | Half B | Interaction log2FC, B minus A (p; BH) |
|---|---|---|---|---|---|---|
| rodriguez2025_C01 | BIN1, Oligodendrocyte, preclinical AD vs control | reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | -0.09 (p 0.8; BH 0.95), weak |
| rodriguez2025_C03 | RELN, Inhibitory neuron, preclinical AD vs control | reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | +0.74 (p 0.27; BH 0.94), weak |
| rodriguez2025_C09 | AQP4, Astro_s2, preclinical AD vs control | reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | +0.36 (p 0.44; BH 0.95), weak |
| rodriguez2025_C11 | FGF1, Inh_s1, preclinical AD vs control | reproduced | sex | women (2/2): not assessable | men (2/2): not assessable | -0.41 (p 0.59; BH 0.95), weak |
| chia2025_C01 | MSR1, Microglia, AD vs control | reproduced | sex | women (3/2): not assessable | men (1/2): not assessable | +2.20 (p 0.027; BH 0.37), weak |
| chia2025_C02 | HSPA1A, Oligodendrocyte, AD vs control | reproduced | sex | women (3/2): not assessable | men (1/2): not assessable | -3.57 (p 0.0015; BH 0.08), weak |
| chia2025_C04 | HSPA1A, Oligodendrocyte, DLB vs control | reproduced | sex | women (3/2): not assessable | men (3/2): not assessable | -0.82 (p 0.53; BH 0.95), weak |
| chia2025_C05 | MSR1, Microglia, PDD vs control | reproduced | sex | women (3/2): not assessable | men (3/2): not assessable | +1.89 (p 0.037; BH 0.37), weak |
| chia2025_C06 | HSPA1A, Oligodendrocyte, PDD vs control | reproduced | sex | women (3/2): not assessable | men (3/2): not assessable | -2.25 (p 0.14; BH 0.68), weak |
| rodriguez2025_C02 | FBN2, Inhibitory neuron, preclinical AD vs control | direction only | sex | women (2/2): not assessable | men (2/2): not assessable | -0.06 (p 0.91; BH 0.96), weak |
| rodriguez2025_C04 | SPRY4-AS1, Inhibitory neuron, preclinical AD vs control | direction only | sex | women (2/2): not assessable | men (2/2): not assessable | +0.13 (p 0.87; BH 0.95), weak |
| rodriguez2025_C05 | FGF1, Inhibitory neuron, preclinical AD vs control | direction only | sex | women (2/2): not assessable | men (2/2): not assessable | -1.00 (p 0.073; BH 0.53), weak |
| rodriguez2025_C06 | RELN, Excitatory neuron, preclinical AD vs control | direction only | sex | women (2/2): not assessable | men (2/2): not assessable | +0.43 (p 0.83; BH 0.95), weak |
| rodriguez2025_C07 | SNX31, Inhibitory neuron, preclinical AD vs control | direction only | sex | women (2/2): not assessable | men (2/2): not assessable | -0.19 (p 0.86; BH 0.95), weak |
| rodriguez2025_C08 | SNX31, Excitatory neuron, preclinical AD vs control | direction only | sex | women (2/2): not assessable | men (2/2): not assessable | -0.17 (p 0.86; BH 0.95), weak |
| rodriguez2025_C10 | ENC1, Inh_s0, preclinical AD vs control | direction only | sex | women (2/2): not assessable | men (2/2): not assessable | -1.00 (p 0.072; BH 0.53), weak |
| chia2025_C03 | MSR1, Microglia, DLB vs control | direction only | sex | women (3/2): not assessable | men (3/2): not assessable | -3.08 (p 0.019; BH 0.37), weak |
| estrella2026_C01 | HSPA1A, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.38 | < 72 y (2/1): not assessable | +2.83 (p 0.31; BH 0.94), weak |
| estrella2026_C01 | HSPA1A, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.09 reproduce, p<sub>weaker</sub> 0.76 | not estimable (no donor in a cell) |
| estrella2026_C01 | HSPA1A, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.95 | men (6/3): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.21 | -2.12 (p 0.15; BH 0.68) |
| estrella2026_C02 | HSPA1B, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.37 | < 72 y (2/1): not assessable | +3.03 (p 0.3; BH 0.94), weak |
| estrella2026_C02 | HSPA1B, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.05 reproduce, p<sub>weaker</sub> 0.81 | not estimable (no donor in a cell) |
| estrella2026_C02 | HSPA1B, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.99 | men (6/3): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.13 | -2.28 (p 0.13; BH 0.68) |
| estrella2026_C03 | HSPH1, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.04 reproduce, p<sub>weaker</sub> 0.48 | < 72 y (2/1): not assessable | +1.47 (p 0.49; BH 0.95), weak |
| estrella2026_C03 | HSPH1, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.14 reproduce, p<sub>weaker</sub> 0.86 | not estimable (no donor in a cell) |
| estrella2026_C03 | HSPH1, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.77 | men (6/3): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.48 | -0.55 (p 0.66; BH 0.95) |
| estrella2026_C04 | HSP90AA1, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.09 reproduce, p<sub>weaker</sub> 0.31 | < 72 y (2/1): not assessable | +1.06 (p 0.52; BH 0.95), weak |
| estrella2026_C04 | HSP90AA1, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.14 reproduce, p<sub>weaker</sub> 0.89 | not estimable (no donor in a cell) |
| estrella2026_C04 | HSP90AA1, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.85 | men (6/3): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.15 | -1.09 (p 0.28; BH 0.94) |
| estrella2026_C05 | RPS11, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.05 reproduce, p<sub>weaker</sub> 0.33 | < 72 y (2/1): not assessable | +0.04 (p 0.95; BH 0.97), weak |
| estrella2026_C05 | RPS11, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.04 reproduce, p<sub>weaker</sub> 0.42 | not estimable (no donor in a cell) |
| estrella2026_C05 | RPS11, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.40 | men (6/3): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.54 | +0.29 (p 0.53; BH 0.95) |
| estrella2026_C06 | RPS13, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.34 | < 72 y (2/1): not assessable | +0.41 (p 0.64; BH 0.95), weak |
| estrella2026_C06 | RPS13, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.13 | not estimable (no donor in a cell) |
| estrella2026_C06 | RPS13, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.41 | men (6/3): direction only; random 0.02 reproduce, p<sub>weaker</sub> 0.53 | +0.25 (p 0.69; BH 0.95) |
| estrella2026_C07 | RPS27, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.04 reproduce, p<sub>weaker</sub> 0.21 | < 72 y (2/1): not assessable | +0.51 (p 0.61; BH 0.95), weak |
| estrella2026_C07 | RPS27, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.06 reproduce, p<sub>weaker</sub> 0.19 | not estimable (no donor in a cell) |
| estrella2026_C07 | RPS27, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.69 | men (6/3): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.33 | +0.13 (p 0.85; BH 0.95) |
| estrella2026_C08 | RPS27A, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.35 | < 72 y (2/1): not assessable | +0.34 (p 0.71; BH 0.95), weak |
| estrella2026_C08 | RPS27A, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.23 | not estimable (no donor in a cell) |
| estrella2026_C08 | RPS27A, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.52 | men (6/3): direction only; random 0.02 reproduce, p<sub>weaker</sub> 0.45 | +0.17 (p 0.78; BH 0.95) |
| estrella2026_C09 | RPL3, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.38 | < 72 y (2/1): not assessable | +0.22 (p 0.8; BH 0.95), weak |
| estrella2026_C09 | RPL3, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.31 | not estimable (no donor in a cell) |
| estrella2026_C09 | RPL3, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.32 | men (6/3): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.63 | +0.27 (p 0.65; BH 0.95) |
| estrella2026_C10 | RPL9, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.02 reproduce, p<sub>weaker</sub> 0.37 | < 72 y (2/1): not assessable | +0.23 (p 0.79; BH 0.95), weak |
| estrella2026_C10 | RPL9, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.04 reproduce, p<sub>weaker</sub> 0.17 | not estimable (no donor in a cell) |
| estrella2026_C10 | RPL9, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.35 | men (6/3): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.58 | +0.21 (p 0.73; BH 0.95) |
| estrella2026_C11 | RPL23A, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.34 | < 72 y (2/1): not assessable | +0.61 (p 0.49; BH 0.95), weak |
| estrella2026_C11 | RPL23A, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.04 reproduce, p<sub>weaker</sub> 0.17 | not estimable (no donor in a cell) |
| estrella2026_C11 | RPL23A, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.43 | men (6/3): direction only; random 0.02 reproduce, p<sub>weaker</sub> 0.49 | +0.11 (p 0.86; BH 0.95) |
| estrella2026_C12 | RPL41, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.21 | < 72 y (2/1): not assessable | +1.34 (p 0.29; BH 0.94), weak |
| estrella2026_C12 | RPL41, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.18 | not estimable (no donor in a cell) |
| estrella2026_C12 | RPL41, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.70 | men (6/3): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.36 | +0.01 (p 0.99; BH 0.99) |
| estrella2026_C13 | HLA-B, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.47 | < 72 y (2/1): not assessable | +0.05 (p 0.95; BH 0.97), weak |
| estrella2026_C13 | HLA-B, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.26 | not estimable (no donor in a cell) |
| estrella2026_C13 | HLA-B, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.54 | men (6/3): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.51 | +0.12 (p 0.85; BH 0.95) |
| estrella2026_C14 | CLDN5, Capillary EC, AD vs control | direction only | age | >= 72 y (14/6): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.21 | < 72 y (2/1): not assessable | +0.82 (p 0.21; BH 0.89), weak |
| estrella2026_C14 | CLDN5, Capillary EC, AD vs control | direction only | apoe4 | APOE4 carriers (7/0): not assessable | no APOE4 (9/7): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.49 | not estimable (no donor in a cell) |
| estrella2026_C14 | CLDN5, Capillary EC, AD vs control | direction only | sex | women (10/4): direction only; random 0.01 reproduce, p<sub>weaker</sub> 0.73 | men (6/3): direction only; random 0.03 reproduce, p<sub>weaker</sub> 0.25 | -0.31 (p 0.5; BH 0.95) |
| farrell2025_C03 | APOE, Astrocyte (adapted), DSAD vs EOAD | direction only | pmi | >= 26.5 h (4/3): not reproduced; random 0.00 reproduce, p<sub>weaker</sub> 0.08 | < 26.5 h (4/1): not assessable | +1.64 (p 0.1; BH 0.64), weak |
| farrell2025_C03 | APOE, Astrocyte (adapted), DSAD vs EOAD | direction only | sex | women (4/3): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.36 | men (4/1): not assessable | +0.19 (p 0.82; BH 0.95), weak |
| farrell2025_C04 | APOE, Microglia (adapted), DSAD vs EOAD | direction only | pmi | >= 26.5 h (4/3): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.69 | < 26.5 h (4/1): not assessable | +0.39 (p 0.55; BH 0.95), weak |
| farrell2025_C04 | APOE, Microglia (adapted), DSAD vs EOAD | direction only | sex | women (4/3): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.47 | men (4/1): not assessable | +0.21 (p 0.78; BH 0.95), weak |
| farrell2025_C05 | APOE, Astrocyte (adapted), DSAD vs control | direction only | pmi | >= 26.5 h (4/1): not assessable | < 26.5 h (4/3): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.63 | -0.55 (p 0.45; BH 0.95), weak |
| farrell2025_C05 | APOE, Astrocyte (adapted), DSAD vs control | direction only | sex | women (4/1): not assessable | men (4/3): direction only; random 0.00 reproduce, p<sub>weaker</sub> 0.91 | +1.70 (p 0.032; BH 0.37), weak |

Not in the table: Grubman 2019's 7 tested claims (no flag splits its 6 pooled libraries: sex is not assigned to a
pooled pair, and age, PMI and APOE are not recorded), and the 18 untestable claims (below). The flags `chemistry`,
`region` and `sort` never vary inside one study, and `study` does not apply because every claim is tested inside its
own study; filtering on them keeps or drops a whole study, so each claim is then either tested exactly as in the full
data or not at all.

## Summary

**Ran:** every claim tested in its own study with one fixed method (donor pseudobulk, edgeR quasi-likelihood; paired
within donors for subtype-against-reference claims), in each assessable flag half, in 200 matched random subsets per
half, and with a flag-by-condition interaction for every claim and flag where it was estimable. Methods and the
pre-registered rules: `methods.md`.

- **59 claims: 41 tested, 18 untestable.** 38 tested on the authors' own labels, 3 on the Farrell adaptation.
- **Full data: 9 reproduced, 32 direction only, none not reproduced, none contradicted.** All 41 tested claims point
  the way the paper says. Reproduced: Chia 2025 C01, C02, C04, C05, C06 (MSR1 in microglia, HSPA1A in
  oligodendrocytes; at the registered nominal P < 0.05, none passes a BH correction) and Rodriguez-Rodriguez 2025 C01
  (BIN1, oligodendrocytes), C03 (RELN, inhibitory neurons, nominal P), C09 (AQP4, Astro_s2), C11 (FGF1, Inh_s1).
- **Holding in every assessable half: none can be shown.** None of the 9 reproduced claims has an assessable half:
  splitting Chia's or Rodriguez-Rodriguez's donors by sex leaves 2 controls (Chia) or 2 donors per group
  (Rodriguez-Rodriguez) in each half, and no other flag varies inside those studies.
- **Depending on a flag beyond what matched random subsets explain: none.** No assessable half did worse than
  matched random subsets (smallest p<sub>weaker</sub> 0.08), and no interaction survives the BH correction: 5 of 51
  have nominal p < 0.05 (about 2.6 expected by chance), all of them weak (fewer than 3 donors in a cell).
- **Direction is stable.** In 61 of the 62 assessable claim-halves the claimed direction held; the exception
  (Farrell C03, APOE in astrocytes, PMI at or above 26.5 h, adapted labels) is within what matched random subsets
  give (p<sub>weaker</sub> 0.08).
- **What the halves can and cannot say.** The claims that have assessable halves (Estrella 2026, 14 claims; the 3
  adapted Farrell claims) are not reproduced in the full data either: matched random subsets of a half's size reproduce
  them in 0% to 14% of draws, so a half was never expected to reproduce them. Their directions held in every half.

### Per study

| Study (paper) | Claims | Untestable | Tested | Reproduced (full data) | Direction only | Not reproduced / contradicted | Reproduced claims with an assessable half | Tested claims with an assessable half | Flags splitting the study (assessable halves) |
|---|---|---|---|---|---|---|---|---|---|
| GSE243292 (nguyen2020) | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | none |
| GSE303823 (chia2025) | 6 | 0 | 6 | 5 | 1 | 0 | 0 | 0 | sex (none) |
| GSE284141 (farrell2025) | 5 | 2 | 3 | 0 | 3 | 0 | 0 | 3 | pmi (ge_median, lt_median); sex (female, male) |
| GSE327289 (estrella2026) | 14 | 0 | 14 | 0 | 14 | 0 | 0 | 14 | age (ge_median); apoe4 (no_e4); sex (female, male) |
| GSE138852 (grubman2019) | 12 | 5 | 7 | 0 | 7 | 0 | 0 | 0 | none |
| GSE287652 (rodriguez2025) | 11 | 0 | 11 | 4 | 7 | 0 | 0 | 0 | sex (none) |
| **All six** | 59 | 18 | 41 | 9 | 32 | 0 | 0 | 17 | |

"Hold in every assessable half", "lost by donor loss only" and "depend on a flag" are the pre-registered categories of
`methods.md` section 6. They apply only to claims reproduced in the full data, and every one of those 9 claims lacks
an assessable half, so all three columns are zero.

### Per flag

| Flag | Studies it splits (tested claims) | Tested claims with an assessable half | Verdicts in assessable halves | Reproduced in full data and assessable | Hold in every assessable half | Lost, explained by donor loss | Depend on the flag | Interactions estimable / nominal p < 0.05 / BH < 0.05 |
|---|---|---|---|---|---|---|---|---|
| sex | GSE284141 (3), GSE287652 (11), GSE303823 (6), GSE327289 (14) | 17 | direction only 31 | 0 | 0 | 0 | 0 | 34 / 5 / 0 |
| apoe4 | GSE327289 (14) | 14 | direction only 14 | 0 | 0 | 0 | 0 | 0 / 0 / 0 |
| age | GSE327289 (14) | 14 | direction only 14 | 0 | 0 | 0 | 0 | 14 / 0 / 0 |
| pmi | GSE284141 (3) | 3 | direction only 2, not reproduced 1 | 0 | 0 | 0 | 0 | 3 / 0 / 0 |
| chemistry | none (constant within every study) | 0 |  | 0 | 0 | 0 | 0 | 0 / 0 / 0 |
| region | none (constant within every study) | 0 |  | 0 | 0 | 0 | 0 | 0 / 0 / 0 |
| sort | none (constant within every study) | 0 |  | 0 | 0 | 0 | 0 | 0 / 0 / 0 |
| study | not applicable: every claim is tested inside its own study | | | | | | | |

## Details

### 1. Where each claim sits in the data

`tables/claim_mapping.tsv` gives, for every claim, the cells, the comparison, the unit of analysis, the threshold and
the reason when untestable. In short:

| Study (paper) | Cells used (the authors' own labels unless stated) | Comparison | Donors entering (case/control) |
|---|---|---|---|
| GSE243292 (Nguyen 2020) | microglial states from the deposited microglia object (ARM 1,119; Motile 1,147; Dystrophic 278; Homeostatic 229 nuclei) | each state against Homeostatic, within donors | 2 donors (ARM, Motile) or 1 (Dystrophic) with at least 10 nuclei in both states: untestable |
| GSE303823 (Chia 2025) | sidecar `cell.type`: Microglia, Oligodendrocyte | AD, DLB, PDD against Control | 4/4, 6/4, 6/4 |
| GSE284141 (Farrell 2025) | adapted: the authors' clusters named by Azimuth majority (astrocyte: clusters 4, 11, 22, 28; microglia: cluster 10) | DSAD against EOAD; DSAD against Control | 8/4; 8/4 |
| GSE327289 (Estrella 2026) | sidecar `CellTypeFinalAll`: Capillary EC | AD against Control | 16/7 |
| GSE138852 (Grubman 2019) | sidecar `oupSample.cellType`: mg, endo (units: pooled libraries of two donors) | AD against Control | microglia 3/3; endothelial 1/3: untestable |
| GSE287652 (Rodriguez-Rodriguez 2025) | the authors' deposited subset objects: Oligo, Inh, Exc, Astro_s2, Inh_s0, Inh_s1 | ADN2-ADN5 against C1-C4 (C5 and AD1 excluded, as in the paper) | 4/4 |

### 2. What is untestable, and why (18 claims)

| Claims | Reason |
|---|---|
| Nguyen 2020 C01-C11 (all 11) | The reference state is too thin for a donor-level test. Homeostatic microglia number 229, of which 173 come from one donor (D1, a control); only 3 donors have at least 10, and only 2 of them also have at least 10 ARM or Motile nuclei (1 for Dystrophic). The paper's cell-level Wilcoxon compares, in effect, one donor's homeostatic cells with other donors' ARM cells. A post hoc run with a 3-nucleus floor is in section 5 and is not counted. |
| Grubman 2019 C01-C03 (HLA-E, MEF2C, NFKBIA in endothelial cells) | 98 endothelial nuclei over 6 pooled libraries; only 1 AD library has at least 10. |
| Grubman 2019 C11 (C3 in a2) | a2 is the authors' AD-specific astrocyte subcluster: 213 of its 219 nuclei are from one AD library and 3 from controls, so AD against control within a2 cannot be formed. The paper's result is a2 against other astrocytes, a different comparison; not substituted. |
| Grubman 2019 C12 (APOE in OPC subpopulations) | The registry leaves the subpopulation unmapped; the paper's APOE result is O1 against the rest of the OPCs, not AD against control. Not substituted. |
| Farrell 2025 C01, C02 (APOE in endothelial cells, pericytes) | The authors deposited no cell-type labels. No author cluster reached the 70% Azimuth majority fixed in advance for these classes (endothelial cluster 7: 61%; pericyte cluster 24: 62%). |

### 3. Full-data results, every claim

p is BH-adjusted unless marked nominal (the registry's criterion for Chia 2025 and Rodriguez-Rodriguez C03). Donors:
case/control; for Nguyen, donors with both states.

| Claim | Gene | Cells (claim) | Comparison | Donors | log2FC | p | Verdict |
|---|---|---|---|---|---|---|---|
| grubman2019_C01 | HLA-E | Endothelial | AD vs control | 1/3 |  |  | untestable |
| grubman2019_C02 | MEF2C | Endothelial | AD vs control | 1/3 |  |  | untestable |
| grubman2019_C03 | NFKBIA | Endothelial | AD vs control | 1/3 |  |  | untestable |
| grubman2019_C04 | CX3CR1 | Microglia | AD vs control | 3/3 | -2.45 | 0.026 | direction only |
| grubman2019_C05 | P2RY12 | Microglia | AD vs control | 3/3 | -1.69 | 0.1 | direction only |
| grubman2019_C06 | P2RY13 | Microglia | AD vs control | 3/3 | -2.64 | 0.05 | direction only |
| grubman2019_C07 | CD86 | Microglia | AD vs control | 3/3 | -1.59 | 0.29 | direction only |
| grubman2019_C08 | CD83 | Microglia | AD vs control | 3/3 | -4.12 | 0.037 | direction only |
| grubman2019_C09 | LPAR6 | Microglia | AD vs control | 3/3 | -1.63 | 0.043 | direction only |
| grubman2019_C10 | GPR183 | Microglia | AD vs control | 3/3 | -1.91 | 0.24 | direction only |
| grubman2019_C11 | C3 | a2 | AD vs control |  |  |  | untestable |
| grubman2019_C12 | APOE | OPC subpopulations | AD vs control |  |  |  | untestable |
| nguyen2020_C01 | CD163 | ARM | ARM vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C02 | ARHGAP15 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C03 | ARHGAP24 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C04 | BMP2K | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C05 | CSGALNACT1 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C06 | FGD4 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C07 | FOXP1 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C08 | N4BP2L2 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C09 | USP39 | Motile | Motile vs homeostatic | 2 with both states |  |  | untestable |
| nguyen2020_C10 | FTL | Dystrophic | Dystrophic vs homeostatic | 1 with both states |  |  | untestable |
| nguyen2020_C11 | FTH1 | Dystrophic | Dystrophic vs homeostatic | 1 with both states |  |  | untestable |
| farrell2025_C01 | APOE | Endothelial cell | DSAD vs EOAD |  |  |  | untestable |
| farrell2025_C02 | APOE | Pericyte | DSAD vs EOAD |  |  |  | untestable |
| farrell2025_C03 | APOE | Astrocyte (adapted) | DSAD vs EOAD | 8/4 | +0.23 | 0.86 | direction only |
| farrell2025_C04 | APOE | Microglia (adapted) | DSAD vs EOAD | 8/4 | -0.22 | 0.75 | direction only |
| farrell2025_C05 | APOE | Astrocyte (adapted) | DSAD vs control | 8/4 | +0.02 | 0.99 | direction only |
| rodriguez2025_C01 | BIN1 | Oligodendrocyte | preclinical AD vs control | 4/4 | +0.67 | 0.029 | **reproduced** |
| rodriguez2025_C02 | FBN2 | Inhibitory neuron | preclinical AD vs control | 4/4 | +1.39 | 0.059 | direction only |
| rodriguez2025_C03 | RELN | Inhibitory neuron | preclinical AD vs control | 4/4 | -1.05 | 0.0075 (nominal) | **reproduced** |
| rodriguez2025_C04 | SPRY4-AS1 | Inhibitory neuron | preclinical AD vs control | 4/4 | -1.69 | 0.074 | direction only |
| rodriguez2025_C05 | FGF1 | Inhibitory neuron | preclinical AD vs control | 4/4 | -1.18 | 0.074 | direction only |
| rodriguez2025_C06 | RELN | Excitatory neuron | preclinical AD vs control | 4/4 | -4.43 | 0.065 | direction only |
| rodriguez2025_C07 | SNX31 | Inhibitory neuron | preclinical AD vs control | 4/4 | +2.20 | 0.066 | direction only |
| rodriguez2025_C08 | SNX31 | Excitatory neuron | preclinical AD vs control | 4/4 | +2.49 | 0.055 | direction only |
| rodriguez2025_C09 | AQP4 | Astro_s2 | preclinical AD vs control | 4/4 | +1.28 | 0.019 | **reproduced** |
| rodriguez2025_C10 | ENC1 | Inh_s0 | preclinical AD vs control | 4/4 | +1.42 | 0.19 | direction only |
| rodriguez2025_C11 | FGF1 | Inh_s1 | preclinical AD vs control | 4/4 | -2.11 | 0.0086 | **reproduced** |
| chia2025_C01 | MSR1 | Microglia | AD vs control | 4/4 | +1.40 | 0.035 (nominal) | **reproduced** |
| chia2025_C02 | HSPA1A | Oligodendrocyte | AD vs control | 4/4 | +1.88 | 0.037 (nominal) | **reproduced** |
| chia2025_C03 | MSR1 | Microglia | DLB vs control | 6/4 | +1.72 | 0.087 (nominal) | direction only |
| chia2025_C04 | HSPA1A | Oligodendrocyte | DLB vs control | 6/4 | +2.95 | 0.0035 (nominal) | **reproduced** |
| chia2025_C05 | MSR1 | Microglia | PDD vs control | 6/4 | +1.76 | 0.0064 (nominal) | **reproduced** |
| chia2025_C06 | HSPA1A | Oligodendrocyte | PDD vs control | 6/4 | +2.90 | 0.017 (nominal) | **reproduced** |
| estrella2026_C01 | HSPA1A | Capillary EC | AD vs control | 16/7 | +2.53 | 0.1 | direction only |
| estrella2026_C02 | HSPA1B | Capillary EC | AD vs control | 16/7 | +2.35 | 0.13 | direction only |
| estrella2026_C03 | HSPH1 | Capillary EC | AD vs control | 16/7 | +2.28 | 0.076 | direction only |
| estrella2026_C04 | HSP90AA1 | Capillary EC | AD vs control | 16/7 | +1.91 | 0.065 | direction only |
| estrella2026_C05 | RPS11 | Capillary EC | AD vs control | 16/7 | +0.74 | 0.08 | direction only |
| estrella2026_C06 | RPS13 | Capillary EC | AD vs control | 16/7 | +0.75 | 0.15 | direction only |
| estrella2026_C07 | RPS27 | Capillary EC | AD vs control | 16/7 | +1.07 | 0.085 | direction only |
| estrella2026_C08 | RPS27A | Capillary EC | AD vs control | 16/7 | +0.71 | 0.18 | direction only |
| estrella2026_C09 | RPL3 | Capillary EC | AD vs control | 16/7 | +0.40 | 0.43 | direction only |
| estrella2026_C10 | RPL9 | Capillary EC | AD vs control | 16/7 | +0.86 | 0.099 | direction only |
| estrella2026_C11 | RPL23A | Capillary EC | AD vs control | 16/7 | +0.83 | 0.11 | direction only |
| estrella2026_C12 | RPL41 | Capillary EC | AD vs control | 16/7 | +0.84 | 0.22 | direction only |
| estrella2026_C13 | HLA-B | Capillary EC | AD vs control | 16/7 | +0.56 | 0.28 | direction only |
| estrella2026_C14 | CLDN5 | Capillary EC | AD vs control | 16/7 | +0.53 | 0.17 | direction only |

Against the papers' own numbers (Rodriguez-Rodriguez gives log2FC and padj): our estimates have the paper's sign
and similar or larger size for all 11 Rodriguez-Rodriguez claims; 7 miss the paper's padj < 0.05 with edgeR (FDR 0.055 to
0.19 against the paper's DESeq2 padj 1.5e-5 to 0.011). Seven Grubman microglia claims are direction only at the
registered alpha 0.01; four of them (CX3CR1, P2RY13, CD83, LPAR6) would pass FDR < 0.05.

### 4. Interactions with nominal p < 0.05 (none survives BH)

| Claim | Flag | Donors (women case/control, men case/control) | log2FC difference, men minus women | p | BH |
|---|---|---|---|---|---|
| chia2025_C02 (HSPA1A, Oligodendrocyte, AD vs control) | sex | 3/2, 1/2 | -3.57 | 0.0015 | 0.08 |
| chia2025_C03 (MSR1, Microglia, DLB vs control) | sex | 3/2, 3/2 | -3.08 | 0.019 | 0.37 |
| chia2025_C01 (MSR1, Microglia, AD vs control) | sex | 3/2, 1/2 | +2.20 | 0.027 | 0.37 |
| farrell2025_C05 (APOE, Astrocyte, DSAD vs control) | sex | 4/1, 4/3 | +1.70 | 0.032 | 0.37 |
| chia2025_C05 (MSR1, Microglia, PDD vs control) | sex | 3/2, 3/2 | +1.89 | 0.037 | 0.37 |

All five are weak: the Chia comparisons have 2 controls of each sex (and Chia's AD group one man); Farrell C05 has
one female control. With 51 interaction tests, about 2.6 nominal hits are expected by chance. Chia C03 (MSR1 in DLB
microglia) is borderline under every method tried: the teammate's DESeq2 with sex as a covariate gave P = 0.22 on the
deposited cells and 0.017 on the cells retained after integration, and this run, without a sex term, P = 0.087. Its
nominal sex interaction (p 0.019) rests on 3 DLB and 2 control donors per sex and cannot settle whether sex matters.

### 5. Exploratory, post hoc: Nguyen 2020 with a 3-nucleus floor

Same paired test with a 3-nucleus floor per state per donor. This was decided after seeing the per-donor counts, so it
is reported for information and counted nowhere. 6 donors enter for ARM and Motile, 4 for Dystrophic.

| Claim | Gene | State vs Homeostatic | Donors | log2FC | FDR | Verdict | APOE4 carriers (3 donors) | No APOE4 (3 donors) | Interaction (p) |
|---|---|---|---|---|---|---|---|---|---|
| nguyen2020_C01 | CD163 | ARM | 6 | +5.64 | 2.7e-08 | **reproduced** | direction only; random 0.25, p<sub>weaker</sub> 0.38 | **reproduced**; random 0.25, p<sub>weaker</sub> 0.86 | +3.72 (0.1) |
| nguyen2020_C02 | ARHGAP15 | Motile | 6 | +0.65 | 0.34 | direction only | direction only; random 0.00, p<sub>weaker</sub> 0.43 | direction only; random 0.00, p<sub>weaker</sub> 0.81 | +0.12 (0.84) |
| nguyen2020_C03 | ARHGAP24 | Motile | 6 | +0.51 | 0.17 | direction only | direction only; random 0.05, p<sub>weaker</sub> 0.38 | direction only; random 0.05, p<sub>weaker</sub> 0.95 | +0.31 (0.48) |
| nguyen2020_C04 | BMP2K | Motile | 6 | +0.47 | 0.63 | direction only | direction only; random 0.00, p<sub>weaker</sub> 0.95 | direction only; random 0.00, p<sub>weaker</sub> 0.19 | -0.84 (0.21) |
| nguyen2020_C05 | CSGALNACT1 | Motile | 6 | +1.07 | 0.11 | direction only | direction only; random 0.00, p<sub>weaker</sub> 0.90 | direction only; random 0.00, p<sub>weaker</sub> 0.43 | -1.33 (0.17) |
| nguyen2020_C06 | FGD4 | Motile | 6 | +0.23 | 0.81 | direction only | not reproduced; random 0.00, p<sub>weaker</sub> 0.29 | direction only; random 0.00, p<sub>weaker</sub> 0.95 | +0.74 (0.28) |
| nguyen2020_C07 | FOXP1 | Motile | 6 | +0.25 | 0.79 | direction only | not reproduced; random 0.00, p<sub>weaker</sub> 0.14 | direction only; random 0.00, p<sub>weaker</sub> 1.00 | +0.65 (0.35) |
| nguyen2020_C08 | N4BP2L2 | Motile | 6 | +0.48 | 0.63 | direction only | direction only; random 0.00, p<sub>weaker</sub> 0.81 | direction only; random 0.00, p<sub>weaker</sub> 0.52 | -0.63 (0.39) |
| nguyen2020_C09 | USP39 | Motile | 6 | +0.75 | 0.39 | direction only | direction only; random 0.00, p<sub>weaker</sub> 0.24 | direction only; random 0.00, p<sub>weaker</sub> 0.95 | +0.63 (0.46) |
| nguyen2020_C10 | FTL | Dystrophic | 4 | +2.35 | 1.8e-06 | **reproduced** | **reproduced**; random 1.00, p<sub>weaker</sub> 0.60 | not assessable | +1.73 (0.0053) weak |
| nguyen2020_C11 | FTH1 | Dystrophic | 4 | +1.96 | 7.5e-05 | **reproduced** | **reproduced**; random 0.75, p<sub>weaker</sub> 0.60 | not assessable | +0.08 (0.91) weak |

CD163 in ARM microglia and FTL/FTH1 in dystrophic microglia are reproduced at the donor level with these few donors;
the 8 Motile markers keep their direction but none passes FDR. FTL/FTH1 were used by the authors to describe the
dystrophic state, so those two are partly circular. The APOE4 split (3 carriers, 3 non-carriers) is relevant to the
paper's own statement that ARM are depleted in APOE4 carriers: CD163 is reproduced in non-carriers and only in the
claimed direction in carriers, but 25% of matched random 3-donor subsets also reproduce it, p<sub>weaker</sub> is 0.38,
and the interaction p is 0.10. That pattern is what losing donors gives; it is not evidence of an APOE4 effect.

### 6. How this compares with the teammate's production runs

The teammate's verified runs (branch `jay/claims-reproducibility-20261113`, `analysis/claims_production/README.md`)
reproduced Nguyen 11 of 11, Grubman 7 of 12 and Chia 4 or 5 of 6, using each paper's own cell-level or pseudobulk
method. Here, with one donor-level method for all: Nguyen untestable (the homeostatic reference sits mostly in one
donor), Grubman 0 reproduced (7 direction only at alpha 0.01; endothelial claims lack donors), Chia 5 of 6. The gap is
the unit of replication: cell-level tests treat nuclei as replicates (Squair et al. 2021; Murphy, Fancy and Skene
2023), and with 3 to 16 donors per group the donor-level tests have far less power. In the teammate's set, Estrella
was recorded untestable (its published fixed-donor MAST design is confounded with diagnosis) and Rodriguez-Rodriguez
was held for review, so there is nothing to compare for them.

### 7. Limitations and what is provisional

- **Power, above all.** Five of the six studies have 3 to 8 donors per group, and only Estrella 2026 has more (16/7).
  Under the context file's 3-donor rule only Estrella 2026 (sex, APOE4, age) and the adapted Farrell claims (sex, PMI)
  have assessable halves. The matched random subsets show that these claims, not reproduced in the full data, would
  rarely reach significance in a half of that size whatever the flag.
- Sex is inferred from XIST/chrY (by the custom team, as recorded in B1's flags) for GSE243292 (all men) and
  GSE287652; it is recorded elsewhere. Age and PMI halves use the medians of the excGSE263468 pool (72 years, 26.5 h),
  not each study's, as the context file defines them; all Farrell donors are below 72.
- One method for all claims: no covariates (Chia's paper adjusted for sex), edgeR instead of DESeq2 for
  Rodriguez-Rodriguez, pseudobulk instead of cell-level tests for Nguyen, Grubman and Estrella.
- GSE327289: five controls have a second library from the tauopathy sub-study (no shared barcodes, so not duplicate
  uploads); both libraries were summed, as the paper used all nuclei. The tauopathy batch therefore appears only
  among controls.
- The Farrell adaptation tests broad classes with labels that are not the authors'; the paper's claims are for
  subtypes.
- Gene filtering is redone in every subset (`filterByExpr`), with the claim genes forced in when they have at least
  10 counts; so the BH denominator changes slightly between subsets.
- Untested here: B2's broad-class pseudobulk (its `PSEUDOBULK_README.md` was absent at 13:01, and it would not carry
  the authors' subtypes). Nothing was pushed to GitHub.

### 8. Files

Local `analyses/metadata_sensitivity_claims/` and NEMO `results/sort_audit/analyses/metadata_sensitivity_claims/`
(on NEMO the step-04 outputs sit directly in `tables/`, and the assembled tables below in `tables/local_copies/`;
files tagged `_test_` are the smoke test and are not results):

| File | What |
|---|---|
| `report.md`, `methods.md`, `actions_reasons_log.txt` | this report, the methods (pre-registered sections 1-6), the step log with job IDs |
| `tables/claim_mapping.tsv` | the claim-to-data mapping with reasons (plus `claim_mapping_exploratory.tsv`) |
| `tables/claims_full_data.tsv` | full-data estimate and verdict for all 59 claims |
| `tables/claims_by_half.tsv` | every claim x flag half: donors, assessable, estimate, verdict, matched-random shares, p<sub>weaker</sub> and its upper-tail twin, interaction |
| `tables/claims_interactions.tsv` | every claim x flag interaction, with BH |
| `tables/claim_flag_categories.tsv`, `summary_by_study.tsv`, `summary_by_flag.tsv` | the section-6 categories and summaries |
| `tables/donors.tsv` | donors of the six studies with the claim diagnosis and flags (from B1's `donor_flags.tsv`) |
| `tables/nemo/` | raw outputs of step 04, including `random_draws_*.tsv.gz` (every random subset's estimate) |
| `scripts/` | `00_map_claims.py`, `01_inspect.py`, `02_labels_rodriguez.R`, `03_pseudobulk.py`, `04_test_claims.R`, `05_report.py`, launcher scripts |
| NEMO only: `work/pb/` | the sample x cell-group pseudobulk matrices; `work/de/` full gene tables of every full-data fit; `work/labels/` |
