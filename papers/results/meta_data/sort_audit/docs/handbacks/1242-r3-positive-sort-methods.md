---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1242
received: 2026-11-13T09:59Z
agent_session: ses_e2bf01efaffeqOK6c9PtVIRmRH
state: completed
description: R3 positive sort methods
---
<subagent sessionID="ses_e2bf01efaffeqOK6c9PtVIRmRH" state="completed" description="R3 positive sort methods">
The report is written: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R3-positive-sort-methods.md`. It is the only file I wrote in the package; scratch scripts and downloaded texts are in the OpenCode temp folder.

I found no published method or benchmark for testing a sorted dataset against unsorted data for completeness. The design is assembled from the nearest established methods, and the report marks which steps are my reasoning.

## Recommended design

1. **Estimand.** Relative capture per subtype: its share of the target set in sorted material divided by its share in unsorted material, on a log scale against a stated reference. Absolute capture is not identifiable from compositions.
2. **Rules fixed first.** Label levels, target-set rule, QC thresholds, margin and gene lists go in a rules file, tuned only on placebo contrasts between unsorted studies.
3. **Comparable sides.** Same blind classifier, QC thresholds, doublet handling and target-set rule on both sides, matched by restriction on region, chemistry and pathology.
4. **Compositions.** Formed within the target set, per donor, with study and donor kept on every count; the pool is never treated as one bag of cells.
5. **Positive control.** The off-target classes must come out strongly depleted (about a hundredfold for glia in GSE263468 by the authors' labels), or nothing else is read.
6. **Paired comparison (primary, GSE263468).** 82 donor × region × chemistry units carry both fractions; the 26 10x units (21 donors) are the primary stratum. Report donor-level paired log-ratio differences with a t interval alongside a precision-weighted mixed model (crumblr), and give a verdict only where they agree.
7. **Verdicts.** Captured, depleted or inconclusive against a margin fixed in advance; I suggest twofold.
8. **Cross-study comparison (secondary, everything else).** Show the sorted study's position among the unsorted studies with placebo contrasts, and a prediction interval only from four studies up. No significance claim: with K unsorted studies the smallest attainable p is 1/(K+1).
9. **Label-free check.** Milo on a joint embedding within a study, and reference mapping across studies; this is the only step that sees a loss inside a subtype.
10. **Marker.** Rank subtypes by *RBFOX3* in unsorted material before looking at the sorted data, then test the ranking against measured capture in GSE263468 before using it elsewhere.
11. **Correlation mapper.** Depth-matched donor pseudobulks, genes chosen from unsorted studies only, centred within study, Spearman correlation, judged against baselines from unsorted-versus-unsorted pairs. It checks that a label means the same thing on both sides; it is not evidence of completeness.
12. **Overlap and synthesis.** Jaccard only for subtype presence after rarefaction, with directional coverage reported first. "Missed by the sort" requires the composition and label-free results to agree, with the marker's prediction stated beside them.

GSE263468's internal control is used both ways: as the primary analysis for that study, and to calibrate the cross-study comparison (study effect against gate effect, a known-answer test, and expected direction).

## Where the evidence is weakest

- **Cross-study inference with three to eight unsorted studies.** The one relevant benchmark (Dann 2023) found that an atlas-only reference inflates false positives, and prediction intervals from few studies are unreliable (Partlett 2017; Bender 2018). The step is descriptive until a spike-out simulation in the pool shows what depletion it can detect, which I expect to be several-fold.
- **The marker.** Two descriptive papers support subtype-level differences in NeuN and *RBFOX3* (Pressl 2024; Ruf 2026). The only same-nucleus measurement found protein and transcript inversely related (Chung 2021: mouse, seizure model). It is a prediction to validate, not a per-nucleus gate.
- **The margin and the model.** The twofold margin is my judgement with no literature basis. crumblr is chosen for fit to a paired design; no independent benchmark of composition methods exists, and its simulations used 20 or more samples. Within-study centring in the mapper is also my own reasoning and needs checking against the unsorted baselines.

## Where I think the framing is wrong

- **"Did it capture all of it" cannot be answered from compositions.** A sort that loses half of every subtype alike leaves the composition unchanged. The answerable question is whether capture was uneven.
- **Pooling cells does not buy power.** Hundreds of thousands of cells make the pool's composition precise, but the sorted study is one observation and the deciding uncertainty is between studies.
- **"Same expression profiles" is not what a perfect sort produces.** Ambient RNA differs between sorted and unsorted preparations by design (Caglayan 2022), so the profile comparison is a label check, not a third test.
- **The Jaccard index from the concordance skill does not transfer.** There it compares two labellings of the same cells; here the two sets share none.
- **The likely answer for a NeuN gate in cortex is "mostly captured".** Published checks found little: Otero-Garcia 2022 called the compositions "highly similar", and Ruf 2026 judged 23% against 28% interneurons "comparable". In GSE263468, by the authors' labels, inhibitory neurons are 21.2% of neurons in the NeuN fraction against 23.7% unsorted. The test therefore needs an equivalence margin so that a null result is informative.
- **Two hard parts were missing.**
  - *Capture may depend on pathology.* NeuN staining falls in severely affected donors (Gabitto 2024), which matters more for an Alzheimer's-versus-control project than average completeness.
  - *The target-set rule can hide the answer.* If the classifier sends low-NeuN neurons outside "neuron" on both sides, the test passes falsely.

## Data facts to check on NEMO

- **Same-run pairing is unconfirmed.** Whether each of the 82 units is one suspension and one sorting session needs the sample sheet.
- **Drop-seq depth.** Those libraries sit at the authors' 300-gene cutoff, so their labels may be unusable until tested by thinning 10x nuclei to that depth.
- **GSE129308.** Only the eight control donors' MAP2 libraries are a plain neuron sort; the Alzheimer's donors' libraries were also split by a tau antibody.
- **Classifier reference.** I did not check what the Pan-human Azimuth reference was built from. The Allen references were built from mostly NeuN-sorted nuclei.

Of the 60 sources, the two not opened are Crawford & Howell 1998 and Hanley & Lippman-Hand 1983; the report marks these and the abstract-only ones.
</subagent>
