---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4498
received: 2026-11-13T15:56Z
agent_session: ses_e2aa0278bffeb8PKnBvi77K502
state: completed
description: BS2 resume after stall
---
<subagent sessionID="ses_e2aa0278bffeb8PKnBvi77K502" state="completed" description="BS2 resume after stall">
**Verdict on B2 version 2: sound.** Every finding from my review has been dealt with and the new rules are valid. No verdict changes. Four things still need correcting, two of them only in wording. The one that matters most: the perivascular macrophages' 6 AD genes are reported more firmly than the data allow.

The addendum is at the end of `analyses/review/B2_de_review.md`. I reran four pieces locally on copies of B2's version 2 runs; nothing ran on NEMO and nothing in B2's folders was touched. The scripts are in `analyses/review/B2_checks/` (`r4_pvm.R`, `r5_opc.R`, `p_followup.py`).

**Finding by finding:** my findings 1, 2, 3, 4, 6 and 7 are fully addressed. Finding 5 (calibration) is partly addressed: a robust gene-level model, 1,000 permutations and a smoother statistic were not done, and B2 says so. B2 now gives the timing of each change plainly and calls version 2's rule corrected, not pre-registered.

**The new rules:**
- **Half against half, tested against relabelled halves:** valid. One leftover concern, from the large depth gap between sorted and unsorted units, touches a single row (astrocyte × sort), and nothing depends on it.
- **Study rows decided against pseudo-studies, labelled post hoc:** valid within the limits B2 now states. Rows where no null can be drawn are "not assessable". With 100 draws, OPC × GSE138852's P of 0.04 rests on 3 draws.
- **SAM-style FDR:** a useful warning, but no verdict uses it. It is biased low by construction (I saw this in the code; it can't be measured because the null p-values aren't stored). Single extreme draws dominate it, and four rows show values above 1 (up to 25.8). Cap it at 1 and give the median beside the mean.
- **Expected chance calls:** the method for two-level rows is sound (0.23 and 0.54; methods says 0.51 for ALL, a small mismatch). For study rows, "0.05 × rows" overstates it: B2's own method on the pseudo-study draws gives 0.9 and 1.2, not 1.5 and 1.75. One call per pool is still chance level. The two pools share donors, so it is really one observation.

**The two new items:**
- **Region in ALL as not separable: correct.** The paired controls' frontal units hold 28–44% less Drop-seq material than their other-region units; AD donors differ by 0–2%. This corrects my own review: the −0.35 correlation I reported between the region interaction and the chemistry contrast is the footprint this imbalance predicts. I wrote that region "does not track" chemistry, and that was wrong. No verdict depends on it: every region row in ALL would otherwise have been "does not matter detectably".
- **OPC without GSE138852 as chance level: right, and the data make the case stronger.** Leaving out one library (AD1_AD2 or Ct1_Ct2) removes all 5 genes in the exc pool. CNDP2 and ZMIZ2 have almost no counts in control library Ct1_Ct2, which holds 89 OPC nuclei. The grids still print "MATTERS" in capitals; that cell should carry a mark and a footnote.

**Microglia handling:**
- **Removing GSE327289 rather than splitting by markers: correct.** A marker split would choose nuclei on the genes being tested. The microglia result now rests on four studies (194 and 170 genes) and agrees with edgeR. Some macrophages remain in the class in every study, so homeostatic-marker decreases can't be fully separated from a ratio shift; that is a caveat, not a fix.
- **The macrophages' 6 genes are weaker than reported:**
  - All 6 sit at FDR 0.047–0.049, and edgeR finds none.
  - 5 of the 6 track the microglia left in the class, which falls in AD donors (P = 0.12). Adjusting for that, none of the 6 remains significant. C3's decrease fits fewer residual microglia.
  - Using the authors' own PVM label on the same donors, effects correlate 0.93 with B2's, but only LYVE1 is shared among the significant genes.
  - Report it as a small, borderline signal found by limma only, and drop the gene names, or keep LYVE1 alone. `methods.md` also implies I checked these 6 genes for stability; I checked only the macrophage-against-microglia genes.
</subagent>
