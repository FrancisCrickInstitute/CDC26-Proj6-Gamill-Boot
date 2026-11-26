# AD-focused cross-study consistency

**Latest claim panel:** [42 claims, including Farrell and Rodriguez](added_claims/README.md), with [the four-stage Sankey](results/final_sankey/ad_claim_flow.pdf).
The current Sankey uses expected direction and nominal P < 0.05 for support.
Estrella uses completed donor-level DE. New paper-specific disease and subtype
contrasts retain their sample definitions and single-study coverage.

The [expanded joint results](completion/README.md) and
[Estrella original-data audit](estrella_original/README.md) remain available.
Primary AD/control results below are a separate reference.

[Additional AD-related studies and contrasts](expanded/README.md) add Farrell and Rodriguez while preserving the original primary results.

The combined analyses are now available: [meta-analysis and joint final-dataset results](combined/README.md).

[Download the full gene-level DE tables](results/full_de/README.md).

[Earlier meta-analysis Sankey (26 claims)](results/ad_claim_layers_sankey.pdf) · [Per-claim layer assignments](results/ad_claim_layers.csv).

The Sankey follows the same 26 claims through study-specific direction agreement,
random-effects meta-analysis and the study-adjusted joint model. Its layer labels
use different criteria; ribbon width counts claims, not cells. It excludes the
stopped no-study-adjustment comparison. Run `python sankey.py` to regenerate it.

[Final four-stage Sankey](results/final_sankey/ad_claim_flow.pdf) · [Stage definitions and interpretation](results/final_sankey/README.md).

## Completed result

The corrected run used 88,806 unique AD/control cells in the requested cell
populations, forming 140 donor/pool–region–cell-type profiles. Six studies were
checked; four supplied at least one supported contrast. Seven unadjusted models
and two age/sex-adjusted models completed. Every other model has a recorded
support or metadata limitation. All downloaded result tables passed checksum
verification against the aggregate completion receipt.

Only **6 of 26 claims** have estimates from at least two studies:

| Claim | Studies | Estimated log2 fold-change range | Direction |
|---|---:|---:|---|
| HSPA1A, oligodendrocytes | 3 | +1.22 to +2.07 | Up in all three |
| CX3CR1, microglia | 2 | −2.10 to −0.45 | Down in both |
| P2RY12, microglia | 2 | −1.36 to −0.58 | Down in both |
| LPAR6, microglia | 2 | −1.42 to −0.008 | Both negative; one estimate is near zero |
| MSR1, microglia | 2 | −0.36 to +0.73 | Mixed |
| CD86, microglia | 2 | −1.39 to +0.41 | Mixed |

Four claims have matching estimated directions, but this is **not four confirmed
replications**. Intervals are often wide. HSPA1A's three intervals all include
zero. LPAR6's Chia effect is close to zero despite sharing the negative sign.
MSR1 and CD86 have mixed point-estimate signs but intervals that overlap zero;
that does not establish contradictory biological effects.

The remaining 20 claims have fewer than two study estimates. These include 14
exact Capillary EC claims with only Estrella coverage. They are not classified
as failed replication. Nguyen microglia have only one control donor meeting the
20-cell threshold, so that AD contrast is not fitted. Farrell has EOAD/DSAD,
and Rodriguez has preclinical pathology; neither is silently recoded into the
primary AD contrast.

![AD study-specific effect sizes](results/ad_cross_study_forest.png)

[PDF](results/ad_cross_study_forest.pdf) ·
[All broad-cell coverage](results/ad_claim_coverage_forest.pdf) ·
[Effects and intervals](results/claim_effects.csv) ·
[Claim coverage and exclusion reasons](results/claim_coverage.csv) ·
[Consistency summary](results/consistency.csv)

Run `python plot.py` for the six comparable claims, or `python plot.py --coverage`
for all twelve broad-cell claims. These comparisons use the same standardized
model; they are separate from exact paper-method reconstruction. Regions,
reported diagnoses, donor pooling and incomplete covariates limit interpretation.

## Prespecified analysis

Priority: estimate AD-versus-control effects separately in each study and compare
their directions and sizes. This is not a pooled cell-level significance test.

Input is only the approved Fable `TIER1_TIER2_nobig` final object. Use all final
cells with diagnosis exactly AD or Control, without downsampling. DLB, PDD, EOAD,
DSAD, preclinical neuropathology and pathological ageing are not recoded as AD.
Studies without an eligible AD/control contrast receive an explicit status.

The panel has 26 registered AD-versus-control gene/cell-type claims. Thirty-three
other registry entries are excluded: other diseases, state comparisons, subtype
contrasts without an exact mapping, and distinct AD-related diagnostic contrasts.
The 14 Capillary EC claims require that exact author label; broad endothelial
cells are not substituted. They may have only one eligible study and therefore
cannot establish across-study consistency.

Sum raw counts by study, donor (or deposited pool), region and cell type. Broad
cell types use final harmonized cell_type_coarse labels. Endothelial maps to
Endothelial cell. The mixed Microglia/PVM category is intersected with deposited
Mic, Microglia, mg or Micro author labels; PVM-only cells are excluded. Capillary
EC uses exact held-out author annotations. Keep brain regions separate. Grubman units are
pooled libraries, not individually resolved donors.

Fit each study independently using TMM normalization and limma-voom with robust
empirical Bayes variance moderation. Test all measured genes passing filterByExpr,
not only claimed genes. Save log2 fold changes, moderated standard errors,
95% intervals, nominal P and BH-adjusted P. Require at least 20 cells per profile,
six replicate units overall, two in each condition, and three residual degrees
of freedom. Counts, metadata and selected cells are retained with hashes.

The primary descriptive comparison uses unadjusted study-specific AD effects.
Age/sex adjustment is a separate sensitivity analysis where complete metadata
and an identifiable design are available. Also fit an unadjusted model on those
same complete-case donors. Missing covariates never cause silent model changes.
A study term is not needed inside a single-study fit. Do not mix adjusted and
unadjusted estimates in one agreement calculation.

Compare directions and effect sizes rather than requiring every study to cross
a significance threshold. Mark absent or filtered genes as untested. Report the
number of contributing studies per claim, distinguish its originating study,
and identify brain-region differences. Unknown cohort overlap and different
regions prevent treating directional agreement as proven independent replication.

A first mapping probe found that literal Microglia and Endothelial cell labels
were absent from the final coarse annotation. Those preliminary outputs are
retained remotely for audit and are superseded by the corrected ad_v2 run.
No cell subtype was inferred from the tested genes.

## Run provenance

The corrected production run is on NEMO at:

```text
/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/claims_production_20261113T114044Z/ad_v2
```

`ad_code` holds the frozen analysis scripts, `ad_inputs` holds count sums and
selection provenance, `ad_results` holds full study-level differential-expression
tables and receipts, and `ad_summary` holds the verified combined results.
Submission receipts are recorded in `../claims_production/run_state.json`.
The local `results/COMPLETE.json` records source and result checksums.

## Original strict-label coverage audit

All six studies in the approved final object were screened. The primary AD/Control
definition remains unchanged. Broader AD-related contrasts are now evaluated
separately, following the clarified scope. No dataset outside the six-study scope
is added. [Verified coverage counts](results/available_support.csv)
include all final cells before claim-cell-type and donor-support filters.

| Study | Contribution under strict AD/Control |
|---|---|
| GSE138852, Grubman | Microglia and oligodendrocytes |
| GSE243292, Nguyen | Oligodendrocytes separately; microglia and endothelium also contribute to the joint model |
| GSE303823, Chia | Microglia and oligodendrocytes separately; endothelium also contributes to the joint model |
| GSE327289, Estrella | Endothelium and exact Capillary EC |
| GSE284141, Farrell | Controls present; cases labelled EOAD/DSAD, excluded under the strict definition |
| GSE287652, Rodriguez | Controls present; cases labelled preclinical AD neuropathology, excluded under the strict definition |

This describes the original primary analysis. The subsequent AD-related expansion
adds separate EOAD, DSAD and preclinical contrasts as documented below. Control-only
strata are not added to the original joint disease contrast. GSE263468 remains excluded.

[Final meta-analysis forest plot](results/final_meta/ad_meta_forest.pdf) uses the same style and nominal-support colours as the 42-claim Sankey. [Coverage and interpretation](results/final_meta/README.md) explain why only 11 claims have multi-study estimates in the expanded scenarios.
