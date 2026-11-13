---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4024
received: 2026-11-13T14:35Z
agent_session: ses_e2add272affeaXF4EHdzRRiUwJ
state: completed
description: RS3: take B1 version 2
---
<subagent sessionID="ses_e2add272affeaXF4EHdzRRiUwJ" state="completed" description="RS3: take B1 version 2">
Section 3 now follows B1's version 3, and `assemble.py` fills it cleanly (full `report.md` written, no unresolved placeholders; nothing rendered).

**What changed in the section**
- **Neighbour tests.** The primary result is now B1's combined p (`p_combined`, `q_combined`), with "both statistics required" given beside it. 12 of 30 donor-level tests exceed the null; 6 pass both statistics.
  - **AD vs control:** both custom objects (excGSE263468 p = 0.006, ALL p = 0.002), not ClawBio (0.072) or fable5.1. The section reads this as custom's lighter integration keeping a small AD signal.
  - **Sex in ALL custom:** a local neighbourhood signal (p = 0.004), not a variance axis.
  - **APOE ε4:** custom and ClawBio, and still confounded with disease.
  - **Age split:** both custom objects.
  - **PMI split:** excGSE263468 custom and ALL fable5.1. B1's "candidate axis" wording is used.
- **Figure 3.2** now rings a point when the combined p ≤ 0.05. A dashed grey ring marks one statistic below 0.05 without the combination (ClawBio AD, fable5.1 APOE).
- **Lamp5 (ALL custom cluster 25)** is presented as a credible post hoc candidate:
  - +3.9 points, p = 0.0006, which is about 0.02 after selection within ALL custom and about 0.10 across objects;
  - weakest in GSE263468, which holds 65% of the cluster's nuclei (+2.3 points, p = 0.073);
  - all five studies positive, sign-test p = 0.06;
  - Vip and Sst shares fall while Pvalb rises, so relative sparing is as likely as a gain.
- **Cluster 4 and Table 3.2.** Table 3.2 and Figure 3.3 classify clusters by `classification_final`, so cluster 4 shows as a two-donor QC artefact. A table note says the `defined_by` column keeps version 1's PMI label as a record.
- **Review box.** It now says the follow-up found version 2 sound with two corrections, and that version 3 makes both. It also records the reviewer's corrected GSE327289 control count (7). B1's reply now reports no remaining disagreement; the PMI point the review accepted is kept.
- **Figures.** All four are drawn by the script from B1's corrected tables, none from B1's `figures/`. Figure 3.1 panel b uses `design_null_r2.tsv`; Figure 3.2 uses `design_null_neighbours.tsv` and `neighbour_enrichment_all_edges.tsv`.

**For BR: summary values**

| Value | Value now | What changed |
|---|---|---|
| `s3.donor_range` | 4.0 to 23.4 | Nothing |
| `s3.ad_sig_teams` | custom | Same value, new basis: AD beyond the design-fixed variance null (p and q < 0.05), ALL custom only. It was both custom objects under the version-1 null |
| `s3.n_sex_sig` | 0 | Now on the design-fixed variance test |
| `s3.n_sex_mixing_q` | 1 | Now counts sex beyond the combined neighbour null (ALL custom) |
| `s3.n_defined` | 48 | Still the rows of B1's table; one of them is now classified a two-donor QC artefact |
| New | — | `s3.b1_version` (3), `s3.lamp5_diff`, `s3.lamp5_p`, `s3.lamp5_cluster`, `s3.pmi_q_all` (0.055), `s3.n_defined_qc_artefact` (1), `s3.ad_sig_null` |

**For BR: verdicts in `build/verdicts/B1.tsv`.** The categories are the same as last time: chemistry and region "matter" in ALL, and PMI in ALL is "no detectable effect" on variance (p 0.025 and 0.015, q 0.055). The details now carry the combined neighbour results. Sex (ALL custom), APOE, the age split and PMI therefore show neighbourhood signals inside "no detectable effect" cells.

**For BR: template wording.** Any summary wording that says sex "is not a structure at all" or "does not structure any embedding" should now say that sex explains no variance but is a local neighbourhood signal in ALL custom.

I found no new disagreement between B1's version-3 report and its tables. The only difference is rounding: fable5.1 ALL depth within library is 11.1% in the table against the 11.2% in B1's text.
</subagent>
