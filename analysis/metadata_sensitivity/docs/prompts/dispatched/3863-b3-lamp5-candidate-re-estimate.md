---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3863
dispatched: 2026-11-13T14:23Z
agent: general
description: B3: Lamp5 candidate re-estimate
background: True
follow_up_to: ses_e2b4218cbffeJYv2Gd7gMxGD2i
---
B1's version 2 (`analyses/metadata_structure/report.md`) has a new AD candidate.

**The candidate.** In custom's ALL clustering, cluster 25 (Lamp5 interneurons) is a larger share of AD donors' inhibitory neurons: +3.9 percentage points, p 0.0006, with the design held fixed. It is positive in all five studies and survives leaving out any one (p ≤ 0.006). In GSE263468 alone it is +2.3, p 0.07. It was found after the fact among about 340 cluster tests.

**The task.** Treat it as you treated the astrocytes: a donor-level re-estimate of a signal selected in these data, not a confirmation. About 30 minutes, local data only.

1. Measure the Lamp5 share of a donor's GABAergic neurons, AD against control, with study as covariate. Do this with custom's clusters, and with fable5.1's and ClawBio's if their labels resolve Lamp5 (say if they don't).
2. Test the compositional reading. Is it a Lamp5 gain, or a loss of other inhibitory types (Pvalb, Sst, Vip)? Show each subtype's share, and use a log-ratio within GABAergic neurons.
3. Run the flag sensitivity with your corrected within-study interaction and the power statement, and run leave-one-study-out.
4. Check whether it tracks anything that could produce it artificially: the donor's GABAergic count (few nuclei), library quality, or region (BA9 against BA17 in GSE263468).

Add it to your `report.md` as Addendum B. State plainly that it is post hoc, selected from about 340 tests. Hand back with a short verdict.
