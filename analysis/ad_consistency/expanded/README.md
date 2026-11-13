# Additional AD-related study contrasts

This expansion adds Farrell (GSE284141) and Rodriguez (GSE287652) to the AD claim
validation within the existing six-study `TIER1_TIER2_nobig` dataset. It does not
add GSE263468 or other external datasets. The original primary AD/control results
remain unchanged.

New contrasts are explicitly separated:

- Farrell EOAD versus Control: early-onset AD.
- Farrell DSAD versus Control: Down syndrome-associated AD.
- Rodriguez Preclinical AD neuropathology versus Control.

DLB, PDD, PSP, CBD, PiD and pathological ageing are excluded. The same 26 gene/
cell-type claims are evaluated; this expands dataset coverage, not the claim
registry. These comparisons test whether the original AD patterns extend to
other AD contexts, rather than reconstructing every new paper's original claims.

## Completed results

Both additional studies now contribute estimates. Seven unadjusted cell-type
models and four age/sex sensitivity models completed. Farrell contributes
oligodendrocyte and endothelial comparisons; Rodriguez contributes microglia,
oligodendrocyte and endothelial comparisons. Farrell microglia remain unsupported
under the unchanged author-label requirement. Exact capillary labels are absent
from both additional studies.

| Meta-analysis scenario | Claims with at least two study estimates | FDR < 0.05 |
|---|---:|---:|
| Original primary AD | 6 | 0 |
| AD plus EOAD | 9 | 0 |
| AD plus EOAD and preclinical pathology | 11 | 0 |
| AD plus DSAD and preclinical pathology | 11 | 0 |

These are sensitivity scenarios, not independent discoveries. The original
primary meta-analysis was checked and is numerically unchanged. Original joint
AD/control results are also unchanged. Expanded joint models are now complete
and documented in [the completion report](../completion/README.md).

HSPA1A in oligodendrocytes is positive in the added contrasts: EOAD +1.75,
DSAD +1.46 and preclinical pathology +1.58 log2 fold change. Only the EOAD
unadjusted estimate has nominal P < 0.05 (0.0044), and its full-gene FDR is 0.101.
This supports directional consistency, not confirmed replication.

[Study forest plot](results/expanded_study_forest.pdf) ·
[All study effects](results/six_study_effects.csv) ·
[Meta-analysis sensitivities](results/meta_sensitivity.csv) ·
[Coverage and exclusion reasons](results/claim_coverage.csv)

## Methods

Raw counts from the same verified final H5AD are summed by study, donor, region
and cell type. The source diagnosis labels are retained. Cell mappings and
minimum support rules are unchanged from the primary analysis. Microglia require
both the final Microglia/PVM category and an exact author microglia label; missing
Farrell author labels are not inferred from the claim genes. Exact Capillary EC
labels are required for the capillary claims. Missing support is recorded as
untested, not failed replication.

Each new contrast uses TMM/limma-voom with robust variance moderation. FDR uses all
expressed measured genes in that model. Primary secondary-contrast estimates are
unadjusted within study; age/sex sensitivities are fitted separately where
identifiable. Analyses run on NEMO compute nodes.

The sensitivity meta-analyses use the existing REML/modified Hartung-Knapp
implementation. Scenarios are primary AD alone, AD plus EOAD, AD plus EOAD and
preclinical pathology, and AD plus DSAD and preclinical pathology. Each scenario
contains at most one contrast per study. Farrell EOAD and DSAD share controls,
so they never appear together as independent estimates. Pooled effects in the
expanded scenarios describe a broader AD context and do not replace primary
clinical AD effects. BH correction is across estimable panel claims within each
scenario. Study heterogeneity and possible cohort overlap remain limitations.

## Files and reproduction

`prepare.py` creates the new count sums; `analyse.R` and `run_study.py` fit each
labelled contrast. `summarize.py` verifies receipts before collecting claim
estimates. `compare.py` combines the primary and new study estimates, computes
secondary meta-analyses and draws the forest plot. Shared `../fit.R` and
`../claims.csv` are copied into the frozen remote code directory.

Remote outputs are under the existing production run's `ad_related_v1` directory:
`ad_code`, `ad_inputs`, `ad_results/{farrell_eoad,farrell_dsad,rodriguez_preclinical}`
and `ad_summary`. Job IDs are in `../../claims_production/run_state.json`.
Preparation uses the original validation reader and contract from the production
run's `code` directory. Input hashes and output receipts identify exact artifacts.
The prior outputs are preserved.

The 11 completed full-gene DE tables and original worker checksum receipts are
in `results/full_de/ad_results`, grouped by labelled contrast. Local source and
result hashes match the frozen remote receipts. The primary meta-analysis
estimates and P values were verified unchanged after the expansion.
