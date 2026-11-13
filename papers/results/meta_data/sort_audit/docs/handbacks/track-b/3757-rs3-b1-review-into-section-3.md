---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3757
received: 2026-11-13T14:18Z
agent_session: ses_e2add272affeaXF4EHdzRRiUwJ
state: completed
description: RS3: B1 review into section 3
---
<subagent sessionID="ses_e2add272affeaXF4EHdzRRiUwJ" state="completed" description="RS3: B1 review into section 3">
Section 3 now carries all five of the review's corrections, and `assemble.py` fills it cleanly (full `report.md` written, no unresolved placeholders). The review placeholder is replaced by a box with the review's verdict and a list of what it changed. One summary verdict changes, and BR needs to approve it.

**Verdict change: PMI in ALL goes from "matters" to "no detectable effect".** I kept the rule we agreed: "matters" needs p < 0.05 and BH q < 0.05 within an object. The review's rerun has p-values only, so I compute BH within each object over the covariates it retested. With the design held fixed, the PMI split has p = 0.025 (custom) and 0.015 (fable5.1), but q = 0.055 in both. So it misses on q. Chemistry and region in ALL still matter (q = 0.005). The text says the split exceeds the null in both ALL objects at p < 0.05 and gives q beside it. If BR prefers p alone for the review's test, PMI in ALL goes back to "matters"; that's a one-line change.

**The five corrections**
1. **Design-fixed null.**
   - Condition stays beyond the null in two of the four objects B1 found: excGSE263468 custom (B1's DLB/PDD cluster) and ALL custom.
   - AD vs control is beyond it only in ALL custom (p = 0.007), mainly from GSE263468 (44%) and GSE284141 (26%). Age (p = 0.035) and the PMI split (p = 0.025) also exceed it there, so disease can't be separated from them.
   - Sex and APOE ε4 stay within the null everywhere.
2. **Sex and the neighbour tests.** Sex segregates neighbourhoods in ALL custom (q = 0.002). Eight neighbour tests fall below their null where the variance test doesn't, four of them at q < 0.05. The review's suspected causes (chrY/XIST genes in the variable-gene sets; mixing nulls not rerun with the design held fixed) are marked as suspicions.
3. **Astrocytes.** Now framed as a candidate, not two-team evidence:
   - the two teams' per-donor shares correlate at r = 0.55 (56 donors in both);
   - custom's version loses p < 0.05 without GSE138852, GSE284141 or GSE303823;
   - three AD donors have ≥ 98% of their astrocytes in custom's GFAP-high cluster;
   - adjusted for oligodendrocyte share, custom's shift is +15.6 points (p = 0.081) and fable5.1's +10.7 (p = 0.006);
   - in GSE263468's 28 independent donors it is −5.4 points (p = 0.53, exploratory).
4. **Chemistry and region inside GSE263468 donors** are 50–57% of B1's size once each is tested with the other held fixed. The NeuN sort's within-donor mixing is 0.83–0.94 of chance. Nuclear depth within library and the "rank orders nesting" caveat are also in.
5. **Cluster rule.** Chance gives 0–0.4 defined clusters per object, so "none defined by AD, sex or APOE" is what chance gives. The PMI cluster passes only through B1's after-the-fact exception: its own class make-up predicts 94% against 94.5% observed. Two GSE284141 donors supply 82% of it.

Figure 3.1 now uses a black ring for p < 0.05 with the design held fixed, and a dashed grey ring for p < 0.05 under B1's original null only. Batch and detailed region weren't retested, so their rings still use B1's null. Table 3.1 cells show "B1 p → design-fixed p".

**Values for the summary.** The names are unchanged; two meanings shift:
- `s3.ad_sig_teams` is still "custom", but it now means beyond the design-fixed null (ALL custom only).
- `s3.n_sex_sig` is still 0, now under the design-fixed null.
- `s3.donor_range` and `s3.n_defined` are unchanged.
- New: `s3.ad_sig_null` says which null was used ("design held fixed" or "B1's null"). `s3.n_sex_mixing_q` = 1, in case the summary should say that sex segregates neighbourhoods in ALL custom.

**When B1's corrected tables land.** The script picks them up without changes if B1 either:
- writes a TSV in its `tables/` folder with "design" in the file name and columns `object`, `covariate` and a p column (`p_design` or `p`, with optional `q`, `r2`, `null_mean`); or
- adds columns with "design" in their names to `covariate_ranking.tsv`.

Until then the text marks the design-fixed results as provisional and coming from the review. If B1 uses another name, only `b1_corrected()` in `scripts/s3_structure.py` needs changing.

**Things BR should know:**
- **Numbers from the review's prose:** three of them have no table behind them, so the script reads them from the review's text and labels them as such: the GSE263468 result (−5.4 points, p = 0.53, 28 donors), the 82% from two donors, and the review's verdict sentence.
- **BH family:** my design-fixed q-values are over 8–11 covariates per object (the review didn't retest batch or detailed region). B1's own q-values were over 9–13.
- **Sections 1, 5 and 6:** the review box points them to its metadata corrections. GSE243292's XIST is measured, not absent. In GSE327289, AD vs control isn't clean of batch. The condition field name differs between objects, so `donor_flags.tsv` should be used.
- **Concurrent build:** BR's build ran at the same time as mine twice. The second full `assemble.py` run succeeded, and the section-3 fragments contain the latest version.
</subagent>
