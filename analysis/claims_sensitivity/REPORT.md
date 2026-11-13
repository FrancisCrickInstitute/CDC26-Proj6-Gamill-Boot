# How sensitive are the registered AD claims to metadata, artefacts and pipeline choices?

13 November 2026. Covers the Tier 1 + Tier 2 pool, the same pool without GSE263468, and the three
skill arms. Methods and rerun instructions are in [README.md](README.md); every table named here
is in `results/deliverables/`. Statements are marked **confirmed** (computed and checked) or
**suspected** (consistent with the data, cause not established).

## The answer

1. **The pipeline is not what makes claims fragile (confirmed).** Across 154 re-tests that used
   only the cells each of the six runs kept, no estimate changed sign and three verdicts changed,
   all from direction-only to reproduced. At donor level, 36 of 38 testable claims have the same
   sign in every run. Including GSE263468 changed which cells of the other six studies two arms
   kept (80–96% overlap), yet the median shift in a claim's log2 fold change was 0.03.
2. **Single donors are (confirmed).** Of 27 testable claims from the three verified papers, 12
   depend on one donor or pooled library and 4 more lose significance without one; 9 are robust.
3. **Cell-level significance does not carry to donors (confirmed).** No Nguyen or Grubman claim
   meets its paper's threshold when donors or pools are the replicates. Most keep their direction.
4. **Heat-shock and ribosomal claims are donor-wide, not cell-type-specific (confirmed
   observation; cause suspected).** In the claiming studies these genes are raised in every cell
   type tested, by a similar amount.
5. **Studies agree on direction more often than not, never on size (confirmed).** For 12 claims
   testable elsewhere, 14 of 23 other-study estimates share the claimed direction and 2 have an
   interval that excludes zero.
6. **The pool cannot test sorting, chemistry or region, except inside GSE263468 (confirmed).**
   There, chemistry moves the claimed genes most.

## What the pool can and cannot answer

![Design matrix](results/deliverables/figures/fig1_design_matrix.png)

In six of seven studies, sorting, chemistry, quantification, sequencer and region each have one
value. They are aliased with "study" and cannot be separated from one another. Tissue state does
not vary at all: six studies state frozen post-mortem nuclei and Grubman does not say. No study
describes ambient RNA correction.

What can be conditioned on within a study: sex (Chia, Farrell, Estrella), age and PMI (Farrell;
age in Estrella), APOE (Nguyen, Estrella), TREM2 (Nguyen), batch (Farrell, Estrella). Grubman
records only diagnosis, and Rodriguez only the pathology scores that define it. RIN is recorded only for GSE263468, although the Estrella
and Farrell papers report that it differs by diagnosis.

GSE263468 is the one natural experiment: the same donors were run sorted and unsorted, on three
chemistries, in three regions. With donor fixed effects, for the nine claimed gene × cell-type
pairs testable there, 10x v3 versus Drop-seq shifts expression by a median 0.55 log2 units (up to
2.2 for RELN in excitatory neurons; 5 of 9 significant), visual versus prefrontal cortex by 0.59
(4 of 9), and NeuN sorting by 0.08 in neurons (none significant). Removing this dataset removes
the only place those questions can be asked (fig. 5; table `technical_effects_GSE263468.csv` in the
NEMO run directory).

## Paper by paper

![Claim sensitivity](results/deliverables/figures/fig2_claim_sensitivity.png)

| Paper | Verified baseline | What changes it |
|---|---|---|
| **Nguyen 2020**, 11 state markers | All reproduced, in all six cell sets | 173 of 229 homeostatic reference cells come from one control donor. Without it 8 of 11 lose significance (CD163 5.1 → 2.9). Only 2 donors have 10 cells in both states; with 5 cells, 3–4 donors: 10 same direction, none significant |
| **Grubman 2019**, 10 testable | 7 reproduced, 3 direction-only | Microglia: stable across cell sets; CX3CR1 and LPAR6 pass 5% FDR with pools as replicates (3 vs 3) but not the paper's 1%. Endothelial: 30 of 37 AD cells are from one pool; without it HLA-E falls 1.77 → 0.14 |
| **Chia 2025**, 6 | 4 reproduced, 2 direction-only | Only HSPA1A in DLB oligodendrocytes is stable. MSR1 in AD microglia ranges 0.52–2.29 (P < 0.001 to 0.41) leaving one donor out. MSR1 in DLB crosses P = 0.05 with the cell set used and is negative in men |
| **Farrell 2025**, broad labels only | Not reproducible as published | APOE is higher in DSAD than EOAD in endothelial (1.2–1.6) and mural cells (1.6–2.7) in all six runs, and stays so after age, sex, PMI, batch and quality adjustment. No difference in astrocytes; microglia lower but not significant |
| **Estrella 2026**, broad and author labels | Paper model untestable | All 14 genes are raised in AD endothelial cells in every run, and to a similar degree in astrocytes, microglia and mural cells. All 16 AD donors are in one batch; the paper reports RIN 6.0 in controls against 4.7 in AD |
| **Rodriguez 2025**, provisional | Held | 8 claims keep their direction in all runs and under three case definitions; 4 cross P = 0.05 depending on the definition |

The Farrell, Estrella and Rodriguez rows are donor-level adaptations, not reproductions.

## Metadata the arms disagree on

- **Rodriguez cases.** Two donors with a single pathology are coded three ways: 6 vs 4, 5 vs 5
  (Braak II vs 0, the paper's contrast) or 4 vs 4.
- **ClawBio** merges DSAD and EOAD into "AD", and keeps 8 of 20 Chia donors and 23 of 71 Estrella
  donors, so it cannot test the DLB and PDD claims.
- **Nguyen.** A 2023 correction says three pairs of sample labels were transposed in QC tables. We
  could not tell whether the deposit reflects it; it bears on the APOE and TREM2 strata.

Full list: `results/design/metadata_discrepancies.csv`.

## Limits

- Claims registered as untestable stay untestable. GSE263468's own KCNIP4 claim was not run.
- Donor numbers are small (3 vs 3 to 16 vs 7), so "not significant" here is weak evidence.
- Study-level factors are described, never tested; no pooled cross-study model was fitted.
- Paper-method details come from a curated table of verbatim quotes
  (`curated/study_methods_curated.csv`); three were spot-checked against the text.
- The Rodriguez results use broad labels and remain provisional until the team's review.
