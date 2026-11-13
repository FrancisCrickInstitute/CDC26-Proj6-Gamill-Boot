---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2078
dispatched: 2026-11-13T11:42Z
agent: general
description: F5 positive sort test
background: True
follow_up_to: 
---
You are agent F5 of a six-agent fast track for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job is the second scientific answer he is waiting for: **did the NeuN sort of GSE263468 capture all kinds of neuron evenly, or did it leave some subtypes behind?** First within the study, then against a pool of unsorted studies.

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full. Then `docs/context/project-context.md`, `docs/spec/2026-11-13-sort-audit-design.md` section 7 in full (the positive test as designed) and sections 2 and 3, and `docs/research/R3-positive-sort-methods.md` (the research behind it: the algebra of what can and cannot be estimated, the sources, the reasons). Work as a careful statistician of compositional data.

## What to compute

Your input is the table F1 is writing (brief section 3). Write and test your code on a synthetic table in that format while you wait for `harvest/READY`. Subtype labels: the custom team's per-cell MapMyCells subclasses (`cus_mmc_subclass`) for the first pass, because they exist for all seven studies and were made the same way everywhere. When F2's labels appear (`results/sort_audit/fasttrack/mmc_gse263468/READY`), repeat the paired analysis with them; they cover every GSE263468 nucleus, not only those that passed the custom team's quality control.

1. **The estimand** is relative capture per neuronal subtype (spec 7.1): its share of neurons in the sorted fraction divided by its share in the unsorted fraction, on a log2 scale, re-centred on the abundance-weighted median over subtypes, with the upper bound on absolute capture beside it and its caveat. Rotate the reference to show the result does not depend on it.
2. **Positive control first** (spec 7.4): on the full composition, oligodendrocytes, their precursors, microglia and astrocytes must each come out depleted at least tenfold relative to neurons. If not, stop and report.
3. **Paired comparison** (spec 7.5): units are donor × region × chemistry with both fractions. Primary stratum 10x; Drop-seq reported beside it. The simple estimator (per donor, mean over that donor's units of the difference in centred log-ratio share, then a t interval across donors) and the delete-one-donor jackknife interval. The mixed model (crumblr, in R) only if R and the package are available in the project container; do not install into anyone else's library; if absent, say so and report the simple estimator alone. Verdicts against the twofold margin from the 95% interval, Benjamini-Hochberg within a label level. Fix the half-count for zero cells before you start.
4. **The null** (spec 7.5): the same estimator on pairs of unsorted libraries from one donor, region and chemistry, where they exist. Say how many and which chemistry.
5. **By pathology group**, as an estimate.
6. **Against the pool** (spec 7.6): the neurons of the unsorted studies (the pseudo-enriched population), study by study, matched by region group and chemistry family as far as the data allow. Per subtype, the sorted fraction's centred log-ratio share among the unsorted studies' values, with donor-level intervals; placebo contrasts with each unsorted study in turn in the "sorted" role; the rank and the smallest attainable p-value 1/(K+1). The known-answer test of 7.6: run the pool comparison on the sorted fraction with the study's own unsorted fraction withheld, and set it against the paired result.
7. **Which subtypes are present** (spec 7.10): coverage first, then subtypes on one side only, then the Jaccard index of the two subtype lists, each with a leave-one-donor-out interval.
8. **The marker prediction** (spec 7.8) needs expression; leave it to F6, who is computing per-subtype profiles, and say so.

## Rules

Everything the spec says is fixed in advance (the margin, the minimum cells per unit and per subtype, the half-count, the quality threshold, the reference) is written at the top of your report before you compute. The authors' labels show inhibitory neurons at 21.2% of neurons sorted against 23.7% unsorted (R1): that is known and is not your result. Run the real analysis as jobs on NEMO in `results/sort_audit/fasttrack/positive/`; keep scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/positive/`; write `REPORT.md` there and on NEMO, tables beside it.

Your final message leads with the positive control's result, then a table of relative capture per subtype (estimate, interval, verdict) from the paired comparison, then what the pool comparison adds and how far it agrees with the paired result, then what you ran, what you inferred, and what was left out.
