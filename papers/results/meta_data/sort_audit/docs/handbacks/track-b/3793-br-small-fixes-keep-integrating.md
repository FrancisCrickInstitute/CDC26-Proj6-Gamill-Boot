---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3793
received: 2026-11-13T14:21Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: small fixes, keep integrating
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: small fixes, keep integrating">
The report is rebuilt with B3 version 2, B5 version 3, B3's astrocyte re-test and RS3's section 3 with the B1 review. The last build ran clean after one full rebuild and passed every check.

- **Files:** `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/report/report.html` (3.5 MB) and `report.pdf` (54 pages). The change log is `analyses/report/CHANGES.md`.
- **HTML:** copied alone to an empty folder and opened offline, every figure loads and nothing outside the file is referenced.
- **PDF:** every figure and table caption is present, every page is numbered, the contents page is there, and nothing runs into the margins.
- **Plotted values:** every plotted value matches its source table. The check now covers B3 version 2, B5 version 3, and is ready for B2's section.

**What changed in the summary:**
- **B1 bullet:** "AD exceeds the null with custom's integration" now carries the review's qualification. With the library design held fixed, AD is beyond its null only in custom's ALL object, where age and the PMI split are too. Sex shows no effect on the variance test, but the neighbour test finds it segregating in ALL custom (q 0.002). B1's rule would produce 0.0 to 0.4 clusters per object and covariate by chance, so "none defined by AD or sex" carries little weight. The PMI-defined cluster is 60% GSE284141, and only those nuclei have a PMI value.
- **Composition:**
  - Lower GABAergic (−0.89 to −0.58 log2) and higher microglia (+0.50 to +1.09), q ≤ 0.034 with every labelling in both pools. This holds for these donors but is not established across studies: with study as random, 0 of 12 intervals exclude zero.
  - No flag robustly modifies the finding; only large modifications could have been detected.
  - The GSE327289 microglia/astrocyte result cannot be separated from that study and depends on whose labels are used.
  - The astrocyte shift is a candidate, not a finding.
- **Claims:** the flag question cannot be answered, and the bullet now leads with the reasons. 10 of 45 reproduce under the registry's rule (6 only at the uncorrected threshold) and 40 under the reviewer's claim-level rule. The S6 rows are in the sensitivity table, and C03–C06 carry †S6 wherever reproduced claims are listed.
- **Matrix:**
  - B3's two "matters" verdicts are custom-only and one fails leave-one-donor-out, so they show as "candidate". This follows B3's and the reviewer's own reading.
  - B5 shows "not assessable" wherever a flag splits a study.
  - B1 uses RS3's design-fixed verdicts, so PMI in ALL is "no detectable effect" under the p and q < 0.05 rule.
- **Section 1:** the three metadata facts are corrected and computed from B1's tables. The section 5 and 7 review boxes say "sound" and list the points that remain.

**Where the tables disagree with what I was sent (the report follows the tables):**
- **GSE327289 controls:** the tables have 7 control donors, 5 of whom also have a library in the tauopathy batch. Your note said "5 of 12 controls"; 12 counts donor–batch pairs, not donors.
- **Design-fixed condition test:** exceeds its null in 2 of 5 objects in the review's table, not 2 of 4.
- **Astrocyte leave-one-study-out:** p ≤ 0.044 across both teams. B3's "≤ 0.039" is custom's clusters alone.
- **GSE243292's sex:** the tables show XIST is measured there, at about 0.03% of nuclei. B1's first report said the deposit had no XIST counts; the report now follows the tables and the review.
- **GSE138852 glutamatergic:** my earlier caption said it fails leave-one-donor-out. It does not (q < 0.05 in 96% of leave-outs); it is set aside because it rests on one labelling and few nuclei. Now corrected.
- **Natural-log units:** most of B3's version-2 tables (`corr_full`, `corr_meta`, `corr_labelling`, `corr_gse327289`, `astro_*`) are in natural-log units with no label. Only `corr_verdicts` and a few others are log2. The report converts to log2 and checks the convention at every build.

**Still running:** B2 and B4. RS4's and RS6's scripts are in place and show the "running" placeholders. B2's flag goes on when you say it has handed back.

**Not done:**
- No synthetic-data tests for sections 3, 5 and 7. Those sections are tested against the real tables instead, which the plotted-value check covers.
- The "8. Synthesis" figure and robust-findings table I had reserved are not built yet; the synthesis points to the summary matrix for now.
</subagent>
