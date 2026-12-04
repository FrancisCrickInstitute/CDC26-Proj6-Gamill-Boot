---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4001
received: 2026-11-13T14:29Z
agent_session: ses_e2b428a17ffeC8KKjgolPIO0h4
state: completed
description: B1: neighbour rule fix
---
<subagent sessionID="ses_e2b428a17ffeC8KKjgolPIO0h4" state="completed" description="B1: neighbour rule fix">
I've made both corrections. No NEMO jobs were run; everything was recomputed from p-values already in my tables. Version 3 of the report is in `analyses/metadata_structure/` and on NEMO, and version 2 is kept under `superseded/v2_2026-11-13T1425/`. I agree with all the reviewer's points now, so §8 ends with no open disagreement.

**1. Neighbour rule.** The main neighbour result is now twice the smaller of the two neighbour p-values. Requiring both statistics is still reported beside it. `design_null_neighbours.tsv` and `covariate_tests_design_fixed.tsv` have new `p_combined` and `q_combined` columns appended. I checked that all existing columns are identical to version 2. 12 of 30 donor-level tests now exceed the null, against 6 before, the same count the reviewer got.

What changed in the readings:
- **AD vs Control in neighbourhoods:** both custom objects exceed the null (excGSE263468 p 0.006, ALL p 0.002); ClawBio (0.072) and fable5.1 do not. Version 2 said "ClawBio only", which was backwards. The overall picture is now consistent: custom's lighter integration keeps a small AD signal, in the variance (ALL) and in neighbourhoods (both pools).
- **Sex in custom ALL:** a local neighbourhood signal (p 0.004), not a variance axis (variance test p 0.11).
- **APOE ε4:** exceeds the null in custom and ClawBio but no longer in fable5.1 (0.056). It remains confounded with disease.
- **Age and PMI splits:** the age split exceeds the null in both custom objects (0.032). The PMI split does in excGSE263468 custom (0.016) and ALL fable5.1 (0.006).

**2. Lamp5.** It is now called a credible candidate, not "the best-supported association", with all your qualifications stated in §2 and §5:
- After selection from about 340 tests, the corrected p is about 0.02 within custom ALL (0.007–0.06 allowing for permutation error) and about 0.1 across the five objects.
- It is weakest in GSE263468, which holds 65% of its nuclei (+2.3 points, p 0.07).
- Five of five positive studies has a sign-test p of 0.06.
- Within inhibitory neurons, Vip (−4.2) and Sst (−3.1) fall while Pvalb (+3.4) rises. The report now says Lamp5's share is higher in AD while Vip and Sst are lower, and that relative sparing is at least as likely as a gain.

**Smaller changes:**
- **PMI wording:** now "a candidate axis (two studies, q 0.055; neighbour and cluster support in fable5.1 only)".
- **Cluster 4 (custom excGSE263468):** a `classification_final` column marks it as a QC artefact from two donors (GSE284141 D03 and D06), not PMI-defined. The row is kept. Version 2's `defined_by_v2` column already carried this; the new column makes it explicit.
- **GSE327289 controls:** the reviewer's corrected count (7, not 12) changes nothing; §4 already said this.

All changes are in `actions_reasons_log.txt`, with the version 3 table at the top of `report.md` §0.
</subagent>
