---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4151
received: 2026-11-13T14:42Z
agent_session: ses_e2add272affeaXF4EHdzRRiUwJ
state: completed
description: RS3: Lamp5 verdict from B3
---
<subagent sessionID="ses_e2add272affeaXF4EHdzRRiUwJ" state="completed" description="RS3: Lamp5 verdict from B3">
I've added the note on B3's re-estimate, and `assemble.py` fills section 3 cleanly. The full `report.md` was written with no unresolved placeholders in section 3, and nothing was rendered.

The first full assemble failed on `build.*` values while BR's build was rewriting them; it succeeded on the retry.

**What changed.** B1's Lamp5 paragraph is unchanged. Straight after it, a short paragraph headed "B3's re-estimate" now says:
- **Within-GABAergic shift:** +3.8 / +2.3 / +2.7 / +0.3 points with custom clusters, custom MapMyCells, fable5.1 and ClawBio labels. With custom's clusters that is 41 AD and 32 control donors, p = 0.010.
- **After selection:** about 0.33 once multiplied by the 35 AD tests of ALL custom.
- **Outside GABAergic neurons:** against references outside GABAergic neurons (glutamatergic, all neurons, six-class nuclei, ten-part basis), Lamp5 is flat (−0.42 to +0.06 log2) while Sst falls (−0.78 to −0.27).
- **Verdict, stated as B3's:** not a Lamp5 gain and not a finding; the data favour relative sparing, and the shift depends on the labelling.
- **Two corrections to B1:**
  - In unsorted data GSE263468 holds 28% of the Lamp5 nuclei; B1's 65% counted its NeuN+ libraries.
  - B3 could not reproduce B1's GSE263468-only +2.3; it finds +1.0 points (p = 0.61; 17 AD, 11 controls).
- **Pointer:** to section 5 and its Lamp5 table (Table 5.6).

The numbers come from B3's `lamp5_full.tsv` and `lamp5_studies.tsv`. If those files are missing, the note is left out.

**One number differs slightly from B3's text.** The selection-adjusted p shows as about 0.33, not 0.35. I multiplied B3's unrounded p (0.0095) by 35; B3's report rounds p to 0.010 first. I've left it as computed.

**For BR.** No summary value or verdict changed: `s3.donor_range`, `s3.ad_sig_teams`, `s3.n_sex_sig`, `s3.n_defined` and `build/verdicts/B1.tsv` are as before. The `s3.lamp5_*` values remain B1's numbers. If the summary mentions Lamp5, it should use B3's verdict (relative sparing, label-dependent, not a finding), not B1's p.
</subagent>
