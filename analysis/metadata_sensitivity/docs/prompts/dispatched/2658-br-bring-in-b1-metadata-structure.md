---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2658
dispatched: 2026-11-13T13:34Z
agent: general
description: BR: bring in B1 metadata structure
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
The third analysis has finished: **B1, which metadata structures the pooled data**, in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/` (`report.md`, `methods.md`, `README.md`, `tables/`, `figures/`). It is the first question of the report (section 3 in the plan). Bring it in after B3 and B5. Its tables were extended at 13:19 UTC (additions only); if section 1 uses them, rebuild it.

Points from its author's hand-back that the section must carry, each checked against the tables first:

- **The ranking of covariates by variance explained within cell class**, with its null, which shuffles donors within study or libraries within donor. Covariates that never vary within a study get no null and are "not separable from study". In short: donor or library first (4% to 23% depending on team), then nuclear depth, then within-study batch, study and region; AD against control explains 0.1% to 1.3% and is beyond the null in one team only; sex is beyond the null in none.
- **Clusters defined by one metadata value:** 48 by its rule (90% one value, not explained by the cluster's cell types). None is defined by AD, control, sex, APOE, age or post-mortem interval. Show the author's reading of each as a reading (artefact, biology, not separable from study), not as a measurement: the author marks the readings as inferred.
- **Where the three teams disagree:** how much donor structure remains (4%, 19%, 23%), whether AD shows in the embedding, and the clusters themselves (ARI 0.49 to 0.56, though broad class agrees on 96% to 99% of nuclei).
- **The astrocyte finding**: AD donors put more astrocytes in a GFAP-high cluster in two teams' clusterings. B3 is now testing it with the composition design; its result will follow as an addendum to B3's report.
- **Not covered:** the ClawBio team's ALL object, which had not been produced; kBET, silhouette by covariate and gene-level variance partitioning (reasons in its `methods.md`).
- **Metadata facts that affect every analysis:** GSE243292 is 10x v2 and male-only (from chrY alone); in GSE327289 condition coincides with sequencing batch for the tauopathies; the PMI and APOE flags are thin in the excGSE263468 pool. These belong in section 1 as well.

Good figures for this section: the covariate ranking per team with the null; the cluster-by-covariate heatmap with the metadata-defined clusters marked; UMAPs coloured by donor, study, condition and sex, side by side for the three teams.
