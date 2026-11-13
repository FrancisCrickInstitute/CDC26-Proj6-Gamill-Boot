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

{{LEAD}}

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

{{BY_STUDY}}

"Hold in every assessable half", "lost by donor loss only" and "depend on a flag" are the pre-registered categories of
`methods.md` section 6. They apply only to claims reproduced in the full data, and every one of those 9 claims lacks
an assessable half, so all three columns are zero.

### Per flag

{{BY_FLAG}}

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

{{FULL}}

Against the papers' own numbers (Rodriguez-Rodriguez gives log2FC and padj): our estimates have the paper's sign
and similar or larger size for all 11 Rodriguez-Rodriguez claims; 7 miss the paper's padj < 0.05 with edgeR (FDR 0.055 to
0.19 against the paper's DESeq2 padj 1.5e-5 to 0.011). Seven Grubman microglia claims are direction only at the
registered alpha 0.01; four of them (CX3CR1, P2RY13, CD83, LPAR6) would pass FDR < 0.05.

### 4. Interactions with nominal p < 0.05 (none survives BH)

| Claim | Flag | Donors (women case/control, men case/control) | log2FC difference, men minus women | p | BH |
|---|---|---|---|---|---|
{{INTER}}

All five are weak: the Chia comparisons have 2 controls of each sex (and Chia's AD group one man); Farrell C05 has
one female control. With 51 interaction tests, about 2.6 nominal hits are expected by chance. Chia C03 (MSR1 in DLB
microglia) is borderline under every method tried: the teammate's DESeq2 with sex as a covariate gave P = 0.22 on the
deposited cells and 0.017 on the cells retained after integration, and this run, without a sex term, P = 0.087. Its
nominal sex interaction (p 0.019) rests on 3 DLB and 2 control donors per sex and cannot settle whether sex matters.

### 5. Exploratory, post hoc: Nguyen 2020 with a 3-nucleus floor

Same paired test with a 3-nucleus floor per state per donor. This was decided after seeing the per-donor counts, so it
is reported for information and counted nowhere. 6 donors enter for ARM and Motile, 4 for Dystrophic.

{{EXPLORE}}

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
