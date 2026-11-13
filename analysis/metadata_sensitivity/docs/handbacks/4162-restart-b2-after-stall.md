---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4162
received: 2026-11-13T14:46Z
agent_session: ses_e2b4246c5ffeY6MLMLYv9urbTk
state: completed
description: Restart B2 after stall
---
<subagent sessionID="ses_e2b4246c5ffeY6MLMLYv9urbTk" state="completed" description="Restart B2 after stall">
**Interim hand-back.** The excGSE263468 pool is final. The ALL pool is final for 8 of its 11 tested classes. Glutamatergic neurons, oligodendrocytes and OPCs are still running in job 63973893 (`de_all3A`), expected about 15:10 UTC, and I'll hand back again when it finishes. The report is `analyses/metadata_sensitivity_de/report.md`, marked interim; table states are in `tables/README.md`.

## Headline (excGSE263468, final; all GSE327289 results batch-restricted)

| Flag | Verdict across the 10 classes |
|---|---|
| sex | does not matter detectably in all 10. No subset replicates worse than random sets of its size, and no gene has a calibrated sex × AD interaction. |
| age | does not matter detectably in Ast, Mic, End and Per (testable only inside GSE327289). Ast and Mic meet one of the two criteria: 2–3 interaction genes, P = 0.04. The other 6 classes are not assessable. |
| apoe4, pmi | not assessable in any class: no ε4-carrier controls; PMI exists only in GSE284141. |
| chemistry, region, sort | not separable from study (each is constant within every study) or not assessable. |
| leave out GSE327289 | **matters for microglia.** r = 0.95 against a random median of 0.98, P = 0.03; 11 genes have a different AD effect (C3, SPP1, NRP1, TNS3 weaker there; LYVE1 stronger), against a pseudo-study 95th percentile of 1 (P = 0.02). For End, Per and Fib, replication is worse than random but no interaction genes: lost precision, not a different effect. |
| other studies left out | does not matter detectably. A few rows meet one criterion only. |

**ALL pool, 8 classes:** sex, age, APOE ε4 and PMI do not matter detectably wherever they can be tested. Chemistry, region and sort are tested inside GSE263468 donors with a paired test; none matters detectably so far. Chemistry has 174 interaction genes in GABAergic interneurons (null 95th percentile 110), and the pending glutamatergic run shows 518 (null 9); that verdict is pending. Two "matters" verdicts: microglia without GSE327289 (25 interaction genes, null 1), and inhibitory neurons without GSE263468. The second is provisional: it cannot be calibrated, and GSE263468 holds most of the pool's inhibitory neurons.

## The two metadata facts from the B1 review

- **Condition field names:** I never take condition from an object. Every unit's condition comes from B1's `donor_flags.tsv`, joined on B1's library ID. No result changed.
- **GSE327289 batch:** I restricted it to the shared batch. All 16 AD and 7 control donors keep a library in the AD-progression batch. The 5 tauopathy-batch libraries of the 5 two-library controls are left out, so no donor is lost.
  - **Results changed.** Full-data AD genes: endothelial 624 → 201, microglia 398 → 297, pericyte 53 → 11, fibroblast 6 → 0, T cell 9 → 21. Classes without nuclei in those libraries are unchanged.
  - The microglial GSE327289 interaction fell from 107 to 11 genes but stays beyond its null.
  - Comparison: `tables/batch_restriction_effect.tsv`; the earlier runs are kept as `*_unrestricted`.

## What I ran, and what changed along the way

- **Pipeline:** donor pseudobulk from raw counts; limma-voom with study as a covariate; a within-study flag × AD interaction test; 100 random draws of the same size and 100 relabellings per flag × class.
- **Calibration of the study interaction:** I added a pseudo-study null after the first results. Relabelled data and random pseudo-studies sometimes give hundreds of nominal FDR < 0.05 interaction genes, so limma's nominal counts can't be read on their own here.
- **Two corrections before any verdict was read:**
  - ALL's library-flag interaction moved from a `duplicateCorrelation` model, whose permutation null was invalid, to a paired within-donor test.
  - The sex flag was re-run after B1 assigned sex to GSE138852's pooled libraries.
- **Decision-rule amendment:** for ALL's library flags, the replication criterion uses the depth-matched null. The amendment was written into `methods.md` before the full runs.

## Tables (local `tables/`)

- **Files:** `verdicts_`, `interactions_`, `full_de_`, `subsets_` and `crosstabs_<pool>.tsv`. The `_exc` files are final; the `_all` files are partial.
- **Column changes from the 14:05 `05_summarise.py`:**
  - new `paired_donors` (ALL library flags) and `int_null` columns;
  - on study rows, `int_perm_q95` and `int_p_nsig` now hold the pseudo-study null.
- `05_summarise.py` now takes `--set primary|unrestricted`.

## Provisional and not done

- **Provisional:** both "matters" verdicts. Study coincides with sort and region, and with GSE263468's depth in neurons.
- **Not done:** the 59 claims (moved to B5), a dream model, and a strict-control sensitivity.

`PSEUDOBULK_README.md` on NEMO now also records the GSE327289 batch exclusion for B5.
</subagent>
