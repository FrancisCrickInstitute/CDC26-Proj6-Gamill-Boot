Latest completed AD analysis: [joint scenarios](../ad_consistency/completion/README.md), [Estrella original-data audit](../ad_consistency/estrella_original/README.md), and [final Sankey](../ad_consistency/results/final_sankey/README.md). Historical run details below retain their original scope.

# Production claims validation, 13 November 2026

**Current priority: [AD-only cross-study consistency](../ad_consistency/README.md).**
The mixed-disease results below are retained as historical work; no new DLB or
PDD evaluations are part of the priority analysis.

Independent jobs run in parallel on NEMO. Each analysis waits for its own
preparation and frozen-input checks. Progress is read from output files, never
from scheduler polling. `run_state.json` records submitted jobs and dependencies;
a submitted job is not evidence of completion.

The first verified results are available in `verification/`:

| Paper | Original data | Six-study integration, same-study cells |
|---|---|---|
| Nguyen | 11 reproduced | 11 reproduced |
| Grubman | 7 reproduced, 3 direction-only, 2 untestable | 7 reproduced, 3 direction-only, 2 untestable |
| Chia | 4 reproduced, 2 direction-only | 5 reproduced, 1 direction-only |

These are within-study paper-method reconstructions, not independent replication.
Nguyen's deposited marker-defined states make marker recovery partly circular.
Grubman's cell-level model does not establish donor independence. The two
Grubman unavailable contrasts retain the registered reasons.

Chia original and retained analyses completed and passed verification. MSR1 in
DLB microglia changes from direction-only (nominal P=0.216) to reproduced
(nominal P=0.0166) on retained cells under the registered article criterion.
This comparison does not isolate the causal effect of a particular QC choice.
Farrell and Estrella retained runs passed output verification and record 5 and
14 untestable claims, respectively, due to the known primary-method limitations. Rodriguez
is held for diagnosis and exact subtype review. Pooled analyses are deferred
under the user's 30-minute deadline. No clustering, reintegration or gene-set
scoring is launched by this workflow.

## Inputs and frozen code

- `code/` in the remote run is the original-data validation snapshot.
- `code_integrated/` is the snapshot with explicit `__index__` gene-symbol support.
  The inspected no-big object stores symbols in its var index, not a gene_symbol
  column. Separate code snapshots prevent editing an already frozen run.
- All integrated runs use the canonical Fable `TIER1_TIER2_nobig` object.
- Original inputs retain raw deposited counts and author labels. Chia and
  Grubman exports retain the target populations needed by their registered tests.
- `NGUYEN_REVIEW.md` records supporting transcriptomic Results sections and
  limitations. Chia provenance cites the article's abstract and discussion for
  MSR1/HSPA1A across AD, DLB and PDD.

Every preparation writes source hashes, conversion hashes and mapping provenance.
`verify_one.py` validates one completed paper and writes a separate verification
record only after the frozen inputs, all outputs and claim coverage pass checks.
The verification record contains the scored rows and source/receipt hashes.
Original production files and full gene-level tables remain on NEMO.

An early verification submission with a dependency on an already completed,
expired scheduler job was rejected. No analysis was repeated. Verification was
submitted directly after its COMPLETE file had been observed.

The saved scripts are implementation and provenance records. Do not re-run
`remote.py` against an existing state file or duplicate submissions blindly.

## Verified claim flow

![Verified claim-layer Sankey](results/claim_layers_sankey.png)

`results/claim_layers.csv` contains all 59 claims across three layers. Unrun
comparisons remain `not_run`; they are not scored as failed. Rebuild the figure
and summary with `python report.py` after collecting verified receipts.

## Why the Chia MSR1 claim changes category

![MSR1 effect size and statistical evidence](results/chia_msr1_dlb.png)

For DLB versus control microglia, the estimated log2 fold change increases from
0.877 to 1.150 (about 1.84-fold to 2.22-fold), while the standard error falls from
0.708 to 0.480. The approximate 95% Wald interval includes zero in the original
input and excludes zero in the retained input. Both analyses use six DLB donors
and four control donors, with 1,712 and 1,146 microglia respectively.

Nominal P changes from 0.2156 to 0.01656. This crosses the registered nominal
P<0.05 criterion, which changes the verdict. The adjusted P-values are 0.9999
and 0.6095: neither passes FDR<0.05. This is a within-study sensitivity result,
not independent replication or evidence that filtering necessarily improves
biological validity. Recreate the figure with `python plot_msr1.py`.
