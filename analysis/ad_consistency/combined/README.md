# Combined AD effects: two analyses

**Updated comparison plot:** [ad_meta_vs_joint.pdf](results/ad_meta_vs_joint.pdf) now has two pages, each with 11 comparable claims: AD + EOAD + preclinical/control, then AD + DSAD + preclinical/control. It uses matching scenario definitions for meta and joint models, shared axes, 95% intervals and nominal-P support colours. [Plot details and coverage](results/METHOD_COMPARISON.md). The clinical AD/control results below remain a separate reference.

Both primary analyses are complete and use only the approved final Fable
`TIER1_TIER2_nobig` data. Diagnoses are exactly AD and Control. No clustering,
reintegration, downsampling or gene-set scoring was needed.

## Results

The random-effects meta-analysis has six eligible claims. All six 95% intervals
include zero, and none passes the BH threshold across those six claims. The
other 20 claims have fewer than two usable study estimates; they are not failures.

The joint final-dataset model estimates all 26 claims. Twelve broad-cell claims
use three studies each; 14 exact Capillary EC claims still use Estrella alone.
Some associations have nominal P < 0.05, but none passes BH FDR < 0.05 across the
full expressed-gene set within its cell-type model. For example:

| Claim | Joint log2 fold change | 95% interval | Nominal P | Full-gene FDR |
|---|---:|---:|---:|---:|
| CX3CR1, microglia | -1.27 | -2.10 to -0.44 | 0.0043 | 0.171 |
| P2RY12, microglia | -0.86 | -1.49 to -0.23 | 0.0098 | 0.234 |
| LPAR6, microglia | -0.77 | -1.33 to -0.20 | 0.0097 | 0.233 |
| HSPA1A, oligodendrocytes | +1.62 | +0.10 to +3.14 | 0.0378 | 0.273 |

The two methods have different uncertainty and coverage. Nguyen microglia have
only one eligible control profile. They contribute to the joint model but fail
the minimum support rule for a separate study estimate. The joint model can also
retain genes that fail individual-study expression filters. Thus differences
between methods cannot be attributed only to the statistical model.

![Comparison](results/ad_meta_vs_joint.png)

[PDF](results/ad_meta_vs_joint.pdf) · [Meta-analysis](results/meta_effects.csv) ·
[Joint effects and study sensitivity](results/joint_summary.csv) ·
[Meta-analysis study sensitivity](results/meta_leave_one_out.csv)

## Methods fixed before these fits

**Meta-analysis:** inverse-variance random-effects estimates, with heterogeneity
variance estimated by restricted maximum likelihood (REML). Modified
Hartung–Knapp intervals use t(k-1) and a variance scale bounded below by one.
This avoids narrowing intervals below the unadjusted variance estimate. See the
[metafor method documentation](https://wviechtb.github.io/metafor/reference/rma.uni.html).
The local Python implementation was checked against the analytic two-study
REML solution, permutation invariance and known BH values. With two or three
studies, heterogeneity and mean-effect inference remain weak. Q, I2, tau2 and
study weights are retained. I2 is a descriptive estimate, not a precise measure
with so few studies. Prediction intervals are not reported.

Leave-one-study-out meta-analysis is fitted when at least two estimates remain.
When only one remains, the table reports that study's original effect and interval,
explicitly labelled `single_study_only`; it is not another meta-analysis.

**Joint final-dataset analysis:** the same raw donor/pool count sums used by the
study-specific analysis, with at least 20 cells per profile. Only study-region
strata containing both AD and Control contribute. The primary design is
`~ stratum + group`, with `stratum` omitted if only one stratum exists. Models
require six profiles overall, two per diagnosis overall and three residual
degrees of freedom. Each gene must be measured in every contributing study.
TMM, expression filtering and robust limma-voom inference are applied to all
eligible genes. FDR is calculated across those genes in each model, not only the
claim panel. Repeated donors across regions trigger an error rather than being
treated as independent. Study-prefixed donor IDs avoid accidental ID collisions;
they do not establish that cohorts are independent.

Age/sex complete-case sensitivity and its matched unadjusted baseline are saved
where identifiable. These sensitivities cover Estrella endothelial populations;
there is no age/sex-adjusted multi-study result. Joint leave-one-study-out fits
are also saved. A single remaining study is explicitly identified by `k=1`.

Raw counts are used for inference; corrected embeddings are not expression
measurements. Brain region is confounded with study in these data. Grubman
profiles represent deposited donor pools. Possible cross-study donor overlap
is unresolved. Neither pooled significance nor consistent estimated signs
establish independent replication.

## Reproduction and provenance

Run `python meta.py`, `python test_meta.py`, then `python report.py` in an
environment with NumPy, SciPy, pandas and matplotlib. These scripts resolve
paths relative to their own location. Meta inputs are checked against the prior
completion receipt. `META_RECEIPT.json` records source, code and result hashes.

The joint job is NEMO job 63972730. Its files are in the prior run's
`ad_v2/joint_code` and `ad_v2/joint_results` directories. For a fresh run, copy
`joint.R`, `run_joint.py`, `../fit.R` and `../claims.csv` to a new code directory,
then run `python run_joint.py <ad_v2-equivalent-root> <code-directory>` on a compute
node with the recorded R packages. The root must contain the verified `ad_inputs`
and must not already contain `joint_results`. The existing input receipt and
raw-count hashes are recorded in `../results/COMPLETE.json`.

`joint/VERIFIED_OUTPUTS.json` records frozen code, input receipt and output
hashes. Downloaded summaries and runtime versions were checked against it.
Primary and age/sex full differential-expression tables are now published in
[the full DE directory](../results/full_de/README.md). Full leave-one-study-out
DE tables and donor inclusion records remain on NEMO; the local inclusion copy
is excluded from Git. Submission details are in
`../../claims_production/run_state.json`.
