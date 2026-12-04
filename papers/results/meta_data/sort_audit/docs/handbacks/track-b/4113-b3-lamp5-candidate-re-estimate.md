---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4113
received: 2026-11-13T14:39Z
agent_session: ses_e2b4218cbffeJYv2Gd7gMxGD2i
state: completed
description: B3: Lamp5 candidate re-estimate
---
<subagent sessionID="ses_e2b4218cbffeJYv2Gd7gMxGD2i" state="completed" description="B3: Lamp5 candidate re-estimate">
**Verdict: B1's Lamp5 candidate is not a Lamp5 gain, and it is not a finding.** Measured against anything outside GABAergic neurons, Lamp5 stays flat while Sst, and less clearly Vip, lose ground. The data favour relative sparing of Lamp5 over a gain. The shift also depends on whose labels are used. It is in `report.md` as Addendum B, stated as post hoc, selected from about 340 tests: a donor-level re-estimate of a signal selected in these data, not a confirmation.

**What was run** (all local, no NEMO jobs; unsorted primary data, donors with ≥50 GABAergic nuclei, study as covariate):

| Labelling | Lamp5 share of GABAergic, AD − control |
|---|---|
| custom clusters (cluster 25) | +3.8 percentage points [+1.0, +6.6], p 0.010 |
| custom MapMyCells | +2.3, p 0.10 |
| fable5.1 | +2.7, p 0.07 |
| ClawBio | +0.3, p 0.81 |

- **All three teams' labels resolve Lamp5.** ClawBio's null is on largely the same nuclei: 91% of custom's Lamp5 nuclei are ClawBio LAMP5, and 85% of ClawBio's LAMP5 nuclei are custom Lamp5. A 10–15% difference at the population's boundary is enough to remove the shift.
- **Gain or loss of the others:**
  - Against glutamatergic neurons, all neurons, the six-class nuclei and a ten-part log-ratio basis, Lamp5 ranges from −0.42 to +0.06 log2, and none is positive at p < 0.05.
  - A gain as large as the within-GABAergic shift (+0.37 log2) lies outside custom's intervals against the six-class nuclei and the ten-part basis. Against all neurons it sits at the edge.
  - Sst falls in every labelling (−0.27 to −0.78 log2; p < 0.05 in 11 of 14 fits). Vip falls clearly against the six-class nuclei, less clearly against neurons. Pvalb holds against neurons.
- **Leave one study out:** custom's clusters hold in every leave-out (p ≤ 0.045). MapMyCells and fable5.1 reach p < 0.05 only without GSE263468; ClawBio never does.
- **Flags:** no flag "matters". The one candidate is that the effect is smaller in GSE263468. Categorical flags could only detect changes of 8–15 points, two to four times the effect.
- **Artefacts:**
  - Neither the donor's GABAergic count nor library quality predicts the share.
  - Region works against the effect, not for it: within a donor, V1 has a 3–6 point lower Lamp5 share than BA9, and AD donors contribute more V1 material (20% against 7%).
  - BA9 alone gives custom +3.8, the cross-study size.

**Checking B1's reviewer's points:**
- **The selection bounds reproduce:** 0.021 within custom ALL and 0.10 across five objects. My own p of 0.010, multiplied by the 35 AD tests in custom ALL, is 0.35.
- **"GSE263468 holds 65% of the nuclei" is true only with its NeuN+ sorted libraries.** In the unsorted data it holds 28% and GSE284141 holds 38%, but GSE263468 has the most donors.
- **The two-sided sign test of 0.06 is right** for custom's clusters. fable5.1 gives 4 of 5 positive studies, ClawBio 2 of 5.
- **The within-GABAergic shares match the reviewer's pattern.** Measured against references outside GABAergic neurons, they favour the sparing reading.

**What is inferred, and provisional:**
- **"Relative sparing" is a reading of ratios.** Every reference is itself a proportion and there are no absolute cell counts, so it does not show that Lamp5 cell numbers are unchanged.
- **The Sst and Vip pattern was noticed during this work.** It is descriptive, not adopted as a finding.
- **Labels are not blind,** and the four labellings share their donors.
- **I could not reproduce B1's GSE263468-alone +2.3.** I first attributed it to the sorted nuclei; refitting with them kept gives +1.4 (p 0.34), so I withdrew that and the report says the gap is unexplained.

Everything is logged in `actions_reasons_log.txt`, and `methods.md` lists the new scripts 18–20. The local and NEMO copies match by md5. Seven jobs are queued under the account, all from other tracks (B2, B4); none is from B3.

Files are in `analyses/metadata_sensitivity_composition/`:
- report.md
- methods.md
- actions_reasons_log.txt
- scripts/19_lamp5_models.R
- tables/md_lamp5_composition.md
- tables/lamp5_full.tsv
</subagent>
