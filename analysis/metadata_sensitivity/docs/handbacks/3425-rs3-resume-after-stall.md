---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3425
received: 2026-11-13T14:04Z
agent_session: ses_e2add272affeaXF4EHdzRRiUwJ
state: completed
description: RS3 resume after stall
---
<subagent sessionID="ses_e2add272affeaXF4EHdzRRiUwJ" state="completed" description="RS3 resume after stall">
I've finished `scripts/s3_structure.py`. It runs cleanly, and `assemble.py` fills section 3 with no unresolved placeholders (I ran it to check, so `report.md` was rewritten; nothing was rendered). No shared file was edited.

## Your two checks

**1. PMI verdict.** The q < 0.05 condition BR added survived the rewrite. A flag "matters" only if p < 0.05 and B1's q < 0.05 in at least one team's object. The PMI rows in B1's `covariate_ranking.tsv` (p / q):

| PMI variable | excGSE263468 custom | fable5.1 | ClawBio | ALL custom | ALL fable5.1 |
|---|---|---|---|---|---|
| Median split (the flag) | 0.014 / 0.063 | 0.053 / 0.24 | 0.026 / 0.17 | **0.009 / 0.017** | 0.031 / 0.067 |
| Numeric | 0.11 / 0.19 | 0.34 / 0.44 | 0.11 / 0.21 | 0.078 / 0.12 | 0.20 / 0.37 |

- **What follows from the rule:** PMI "matters" in ALL because of the median split in ALL custom alone. In excGSE263468 it is "no detectable effect" (p < 0.05 in two objects, but no q < 0.05).
- **B1's report doesn't contradict this.** It says numeric PMI is within its null and that the split crosses p = 0.05 in four objects; it never calls the split within its null. Age and APOE ε4 are within their nulls in every object, and the verdicts say so.
- **What the PMI verdict now says:** the per-object p and q, that numeric PMI is within its null, and that PMI is recorded for only 61 donors in two studies in ALL (GSE263468, GSE284141).

**2. The PMI cluster.** The section now says plainly that this is a GSE284141 effect, not a PMI one. One correction to your note: the cluster is not all from GSE284141. It is 60% GSE284141, and three studies contribute at least 5% each. Only its GSE284141 nuclei have a PMI value, so the "94% below the median" is computed on them alone. The text tells readers to read B1's "none by PMI" with this in mind. The "In short" bullet and the checks list say the same.

The value names the summary uses are unchanged. `s3.donor_range` now has no `%` sign, because the template adds one.

## What the section shows

- **Ranking:** donor is the largest structure (4.0–23.4% of within-class variance), then nuclear depth (7.2–13.0%). Study remains at 1.3–8.3% after integration, against 16.4–23.6% before it.
- **Flags:**
  - Chemistry and region exceed their null between libraries of the same GSE263468 donors, in ALL only; in excGSE263468 they and the sort can't be separated from study.
  - The NeuN sort doesn't move same-class nuclei within a donor.
  - Sex, APOE ε4 and age stay within their nulls.
  - AD vs control exceeds its null only in custom's objects.
- **Defined clusters:** 48 under B1's rule: 23 by one or two donors, 16 by a study, eight by a design variable and one by the PMI split. None by AD vs control, condition, sex, APOE or age. B1's readings are shown as readings, not measurements.
- **Team disagreements:** how much donor and study remain after integration; whether disease structures the embedding; which clusters exist (ARI 0.49–0.56); and region and chemistry inside GSE263468 donors (8–10 times stronger in custom).
- **Astrocytes:** custom +23 percentage points (q = 0.19), fable5.1 +13 (q = 0.046). The section notes that B3 is testing this, and that in ALL neither team splits astrocytes.
- **Also included:** a "not covered" list (ClawBio ALL, kBET, silhouette, gene-level variance partitioning) and a statement that the UMAPs are pictures only. A marked placeholder for the independent review switches automatically once `analyses/review/B1*review*.md` appears.

## Figures and tables

- **Figure 3.1:** the ranking, and each tested covariate against its permutation null.
- **Figure 3.2:** neighbourhood mixing, overall and against the null.
- **Figure 3.3** (landscape): the cluster-by-covariate heatmap for all five objects, with the 48 defined clusters marked.
- **Figure 3.4:** the three teams' excGSE263468 UMAPs, coloured by donor, study, condition and sex.
- **Table 3.1:** the ranking. **Table 3.2:** the 48 defined clusters. **Table 3.3:** agreement between the teams.
- **Other outputs:** the section text, the section's values, and `build/verdicts/B1.tsv`.

## Needed in shared files

- **`src/report_template.md`, line 192:** "sex, APOE and age do not structure any embedding" holds only for the variance test. The mixing test is below its null for sex in ALL custom (q = 0.002), for APOE and age in excGSE263468 custom, and for AD vs control in ALL fable5.1.
- **Concurrent edit:** BR's 13:41 edit of my draft was replaced by this rewrite. Its q-rule and the `structure-teams` table are kept.

## Where B1's tables disagree with its report

- **PMI cluster:** the report says no cluster is defined by PMI and that every defined cluster is a donor, a study or a design variable. The table defines excGSE263468 custom cluster 4 by the PMI split. B1's two tables also give different expected shares for it: 54% in `clusters_defined_by_metadata.tsv`, 94% in `cluster_composition_all.tsv`. With 94% it would fail the rule's 75% limit.
- **Mixing:** the report says mixing agrees with the ranking "in order and direction." The plain mixing ratio puts donor and library among the *most* mixed. Eight mixing tests are below their null where the variance test isn't; four of them have q < 0.05.
- **Donor-defined clusters:** the report gives every one's best match in another team a Jaccard ≤ 0.06. ClawBio clusters 27 and 28 reach 0.18; both lie almost wholly inside custom's GFAP-high astrocyte cluster (99% and 96%).
- **ClawBio astrocytes:** the report says one astrocyte cluster. ClawBio has one large one and three small ones.
- **Unmentioned associations:** two other AD associations at q = 0.035 in ALL custom aren't in the report: cluster 4 (low-quality/mixed) and cluster 25 (Lamp5).
- **Minor:** the report gives nuclear depth as 7.7–13.0%; the table gives 7.2–13.0%. "NeuN+ and all-nuclei mix more than chance" is more than the null predicts, but still less than chance.
</subagent>
