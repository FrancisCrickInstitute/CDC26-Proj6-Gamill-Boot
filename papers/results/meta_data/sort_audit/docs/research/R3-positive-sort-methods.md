# R3: how to test whether a sort captured the whole of its target population

Research report for the positive sort test, written 2026-11-13. It uses the terms of the draft spec (gate, target set, internal control, pool, pseudo-enriched population).

## What was read, and how

- **Literature.** 60 sources, listed in section 11 with a DOI or URL and a note of how much I read. "Read" means I retrieved the full text and read the passages that bear on the claim, not every page. "Abstract" means the abstract only. "Not opened" means I could not get the text, and the claim attached to it is unverified.
- **Our data.** NEMO was unreachable. Facts come from the project repository (the papers under `papers/results/`, and Supplementary Data 1 and 2 of the GSE263468 paper under `papers/results/papers_and_sup/GSE263468/`, which I tabulated), from `docs/context/nemo-facts.md`, and from reports R1 and R5 and the draft spec, which were written while I worked. I opened no data object.
- **What I did not find.** I searched for a published method or benchmark for testing a sorted dataset against unsorted data for completeness, and found none. Section 4 says where each part of the design comes from and where I am reasoning from the nearest established method.

## 1. Summary

**What the test can show.** A comparison of compositions cannot show that a sort "captured all" of a population. It can show whether the sort captured some subtypes less well than others. If the gate lost half of every neuronal subtype alike, the sorted composition would be unchanged. The quantity the test estimates is the *relative capture* of each subtype: its share of the target set in the sorted material divided by its share in comparable unsorted material (section 2).

**Where the evidence is strong and where it is weak.** The comparison is only as good as the unsorted comparator.

- **With an internal control it is strong.** GSE263468 has 82 donor-by-region-by-chemistry units that carry both a NeuN-sorted and an unsorted library. By the authors' description both were collected from each sample's stained suspension on the same sorter. A paired comparison inside those units removes donor, region, dissection and chemistry, and supports a formal test with donors as the unit.
- **Without one it is weak.** Against a pool, the sorted study is a single observation at the study level, and the first pool holds three unsorted frontal-cortex studies. Three studies cannot support a significance test. The published benchmark closest to this situation found that comparing against an atlas alone inflates false positives (Dann 2023). The cross-study comparison is therefore reported as the sorted study's position among the unsorted studies, with every unsorted study put through the same contrast as a placebo.

**Recommended design, in order of weight.**

1. Fix the rules before any sorted-against-unsorted contrast is computed: label levels, the rule that defines the target set, quality thresholds, the capture margin, gene lists.
2. Apply the same classifier, the same quality thresholds and the same target-set rule to both sides. Form compositions *within the target set* on both sides, per donor. Never pool cells across donors or studies.
3. Positive control: the off-target classes must come out strongly depleted in the sorted fraction. If they do not, nothing else is read.
4. Paired comparison where there is an internal control: log-ratios per donor, giving relative capture per subtype with a 95% interval, judged against a margin fixed in advance (captured, depleted, inconclusive).
5. Cross-study comparison otherwise: donor-level estimates per study, the sorted study set against the spread of the unsorted studies, a prediction interval where there are enough studies, and placebo contrasts. No p-value from fewer than about twenty unsorted studies.
6. Label-free check: differential abundance of neighbourhoods on a nearest-neighbour graph, which can see a deficit inside a subtype that labels cannot.
7. The marker: per-subtype expression of the gate's transcript in the unsorted material, recorded as a prediction before the sorted data are looked at, then tested against the measured relative capture.
8. Expression profiles (the correlation mapper): used to confirm that a label means the same thing on both sides and to describe sort-associated shifts. It is not evidence of completeness.
9. Subtype overlap (Jaccard) as a secondary summary, after rarefaction, with its directional component reported first.
10. A subtype is reported as missed by the sort only when the composition result and the label-free result agree, with the marker's prediction stated beside them. Each line of evidence fails in a different way, which is the reason for requiring agreement (Lawlor 2016).

**What the literature suggests a NeuN gate does in cortex.** Two things, pulling in opposite directions.

- *Reasons to expect uneven capture.* NeuN signal differs between neuronal types. A sorting protocol for human cortex gates VIP interneurons, PVALB interneurons and layer 4 excitatory neurons as NeuN-low, and layer 2/3 excitatory neurons and LAMP5 and RELN interneurons as NeuN-high (Pressl 2024). *RBFOX3* transcript is lower in interneurons other than LAMP5 (Ruf 2026). The laboratory that produced GSE263468 earlier found that NeuN-sorted nuclei gave two RORB excitatory subtypes lower shares than MAP2-sorted cell bodies from the same donors (Otero-Garcia 2022). NeuN staining falls with Alzheimer's pathology for reasons other than cell loss (Gabitto 2024).
- *Reasons to expect the effect to be small.* The published checks found little. Otero-Garcia 2022 called the two compositions "highly similar". Ruf 2026 judged 23% interneurons after a NeuN sort "comparable" to 28% without. SEA-AD's findings replicated in unsorted datasets. By the authors' labels in GSE263468, inhibitory neurons are 21.2% of neurons in the NeuN fraction and 23.7% in the unsorted fraction.

So the test must be able to return "captured" as a positive finding, which needs an equivalence margin, and it should ask one further question: whether capture depends on pathology.

## 2. What the comparison estimates

Let `p_k` be the share of subtype `k` among target-set nuclei in an unsorted preparation, and `e_k` the probability that a nucleus of subtype `k` passes the gate. The sorted share is

`s_k = p_k · e_k / Σ_j (p_j · e_j)`.

So `s_k / p_k = e_k / ē`, where `ē` is the average capture over the target set. Four consequences follow from the algebra alone.

1. **Uniform loss is invisible.** If every `e_k` is 0.3, the sorted composition equals the unsorted one.
2. **Only ratios are identified.** The data give `e_k` relative to the average, or relative to a reference group of subtypes. "Depleted" always means "relative to the other subtypes". Some subtypes must come out above 1 whenever some come out below.
3. **There is an upper bound on absolute capture.** Because no `e_k` exceeds 1, `e_k ≤ (s_k/p_k) / max_j (s_j/p_j)`. A subtype with half the relative capture of the best-captured subtype was captured at 50% at most.
4. **Absolute capture needs counts from the sorter** (events in and out of the gate), which no deposit contains.

This is the standard position of compositional data analysis: sequencing-style counts have "an arbitrary total imposed by the instrument" and carry relative information only (Gloor 2017), and "compositional analysis always requires a reference" (Büttner 2021).

The spec should define the estimand as relative capture, on a log2 scale, relative to a stated reference. The primary reference is the abundance-weighted median over subtypes, on the assumption that most of the target set by abundance is captured about equally. The same kind of assumption underlies the normalisation in Milo and the reference type in scCODA. It should be tested by rotating the reference, as SEA-AD did over 139 reference populations (Gabitto 2024).

## 3. Facts about our data that shape the design

**GSE263468 is a paired experiment.** "FANS was used to collect two single nuclear suspensions per sample (NeuN+ and all nuclei)" (`paper.md` L367). Both fractions passed the scatter and Hoechst gates, and only the NeuN gate differs. From Supplementary Data 1 and 2 of the paper (243 libraries; my tabulation, whose totals of 259,454 and 165,074 nuclei match `nemo-facts.md`, and whose pairing counts match R1):

| Chemistry | Units with both fractions (donor × region × chemistry) | Donors | By region (BA9, BA7, BA17) | Median genes per nucleus after empty-droplet removal (median over libraries), unsorted / NeuN | Share of nuclei above 200 genes that the authors' QC kept, unsorted / NeuN |
|---|---|---|---|---|---|
| 10x v3 | 20 | 17 | 9, 7, 4 | 1,641 / 2,160 | 0.87 / 0.91 |
| 10x v2 | 6 | 6 | 6, 0, 0 | 648 / 1,108 | 0.80 / 0.88 |
| Drop-seq | 56 | 33 | 28, 9, 19 | 277 / 306 | 0.61 / 0.60 |

- 21 donors have at least one 10x pair: 7 low, 6 intermediate and 8 high pathology.
- 26 units have two or more unsorted libraries from the same donor, region and chemistry. These allow a null comparison of unsorted against unsorted.
- Whether each unit is a same-run pair (one suspension, one sorting session) is not in the files I read. It should be confirmed from the sample sheet (sequencing batch, preparation date) and the pairing defined at that level.
- Drop-seq libraries sit at the authors' 300-gene cutoff, and about 40% of their nuclei above 200 genes were removed by QC. Subtype labels at about 300 genes per nucleus are likely to be unstable (my inference, to be measured: section 9). The 10x units should be the primary stratum.
- The deposit is after the authors' QC. They note that layer 4 neurons (their Ex5) are small and have low gene counts, and they re-ran their analysis after adding back 48,849 nuclei with 200 to 300 genes (`paper.md` L151). So the QC threshold removes subtypes unequally, in the population this test examines.
- The authors analysed unspliced counts (`paper.md` L387). Which matrix was deposited is not stated (`background.md`). The matrix has gene-specific gaps: SNAP25 is detected in 4% of nuclei where SYT1 is detected in 85% (R5, quoting a teammate's log). Any marker or profile comparison with another study has to check detection per gene and per study first, *RBFOX3* included.

**A first look, which is not the test.** By the authors' own labels, summed over all cells (R1's table), inhibitory neurons are 21.2% of neurons in the NeuN fraction and 23.7% in the unsorted fraction, a ratio of 0.89. Oligodendrocytes are 0.33% of nuclei in the NeuN fraction and 21.65% in the unsorted fraction, about one hundredth as frequent relative to neurons. These figures are not blind, not paired and not donor-level. They indicate the scale: at class level any differential capture is modest, and the gate's intended exclusion is a hundredfold.

**The pool is small at the level that matters.** The first pool (draft spec 3.2) holds three unsorted frontal-cortex studies besides GSE263468's own unsorted fraction (GSE243292, GSE303823, GSE284141), and two entorhinal-cortex studies that are flagged. R1 lists others that could be loaded (GSE157827, GSE272082, GSE147528, GSE288106, GSE202210), some with caveats, for perhaps eight frontal-cortex studies. One of the first three, GSE303823, appears to include non-cortical tissue (draft spec 3.2), which is the kind of study-specific difference the test must not mistake for a sort effect.

**The other sorted datasets have no usable internal control.**

- *GSE129308 (MAP2-positive cell bodies).* One donor has unsorted, NeuN-sorted and MAP2-sorted libraries (R1). In the Alzheimer's donors the MAP2-positive population was split by a tau antibody, so the tangle-free libraries lack tangle-bearing neurons by design. A deficit of tangle-prone subtypes there reflects that second gate, not capture by MAP2. Only the eight control donors' MAP2 libraries are a plain neuron sort.
- *GSE268599 and GSE327289* are depletions. Their target set is a complement.
- *GSE146639* is whole cells, where the pool is nuclei. The Cell Ontology has no terms for microglial states (concordance brief), so a composition within the target set has few classes to compare.

**An object with both sides under identical processing exists.** The draft spec (4.3) names a teammate's object holding the unsorted studies and the NeuN-sorted nuclei processed together. That satisfies the requirement of step 1 for counts and QC. Its labels are not blind, so the labels must be ours.

## 4. What the literature offers on each hard part

### 4.1 Confounding by study

**Published comparisons mostly do not separate sort from study.** What they do instead:

- *Compare within the study.* Otero-Garcia 2022 (it is `papers/results/GSE129308/.../paper.md`) is the closest precedent to this test. To ask "whether single-soma isolation was biased toward the recovery of specific neuronal subtypes", they sorted MAP2-positive somas and NeuN-positive nuclei from the same four donors, took "the relative abundance of each neuronal subtype for each donor [...] relative to all neurons or to either excitatory or inhibitory neurons separately", and tested with beta regression and Holm correction. Compositions were "highly similar", except for two excitatory subtypes with lower shares among NeuN nuclei: 1.36% against 3.02% (Ex3), and 2.05% against 2.83% (Ex5). The paper's main text places both among its layer 4/5 RORB subtypes. This compares two sorts with each other, not a sort with unsorted material. Kamath 2022 sequenced both the positive and the negative gate from the same donors.
- *Replicate in other data and another technology.* SEA-AD state the concern of this project directly: "Severely affected donors exhibited a decrease in NeuN immunostaining, raising some concern that the use of NeuN as a neuronal marker in our FANS protocol could have biased cellular proportions across donors as a function of AD pathology if some neuronal types lost NeuN labeling disproportionately." Their answer was replication in a second region, in MERFISH, and "in publicly available datasets that did not enrich for neurons" (Gabitto 2024). Kamath 2022 checked subtype proportions against histological counts.
- *Compare descriptively with unsorted data.* Ruf 2026 noted lower *RBFOX3* in inhibitory neurons, then judged 23% interneurons in NeuN-sorted nuclei "comparable" to 28% in their unsorted data, "confirming that the sorting strategy [...] did not passively enrich excitatory neurons". There was no test. Sadick 2022 integrated sorted astrocytes with published unsorted datasets and showed cluster proportions by dataset.

**The benchmark that speaks to the pool design argues against using a pool alone.** Dann 2023 compared three designs for finding cell states that differ between a query and a reference: atlas only, matched controls only, and atlas for the embedding with matched controls for the test. "The AR design [atlas only] led to an inflated number of false positives, where significant enrichment was also detected when the fraction of unseen cells was low or 0", and "differential analysis using control datasets drastically reduced the rate of false discoveries". The pool is an atlas in their sense, and an internal control is a matched control. Their simulations planted states *enriched* in the query. A state depleted in the query is in principle the same contrast with the sign reversed, but that case was not benchmarked.

**Confounded designs are a recognised dead end.** Hicks 2018 show that technical variation between batches can be mistaken for biology and that confounded experiments intensify the problem. When sort and study coincide, no analysis of that study alone separates them. What remains is to measure how much unsorted studies differ from one another and ask whether the sorted study differs by more.

**Biology that changes composition between studies.** Neuronal subclass proportions vary between cortical areas, and the excitatory-to-inhibitory ratio is about 2:1 in most areas and 4.5:1 in primary visual cortex (Jorstad 2023). Sst interneuron types decline early in Alzheimer's pathology (Gabitto 2024). The comparison must be matched on cortical region and on pathology group.

**Use of the internal control.** Both ways: as the primary analysis for GSE263468, and as calibration for the cross-study comparison, in three respects (section 5, step 5). Its result describes that laboratory's gate. Ruf 2026 sorted "medium and high" NeuN signal, and another laboratory's gate may be stricter.

### 4.2 Comparing composition

| Method | What it does | Assumes | Fit to this test |
|---|---|---|---|
| propeller (Phipson 2022) | Linear model on logit or arcsine-square-root proportions per sample, variances moderated across cell types | Replicate samples; proportions approximately normal after transformation | Design matrix allows pairing. Does not model counts, so rare subtypes rely on an offset. Suitable cross-check |
| scCODA (Büttner 2021) | Bayesian Dirichlet-multinomial; spike-and-slab prior; effects relative to a reference type | A reference type that does not change; log-linear effects | Returns inclusion probabilities, and "credible changes [...] have to be interpreted in relation to the selected reference". The paper describes no random effects, so pairing would need a fixed term per donor. The prior shrinks small effects to zero, and "no credible effect" is not evidence of capture. Cross-check, with the reference rotated |
| sccomp (Mangiola 2023; README) | Sum-constrained beta-binomial; models variability; random intercepts and slopes | A relation between mean and variability across groups | Models counts and pairing. Heavier to run. Good cross-check |
| crumblr (Hoffman 2026) | Centred log-ratio of counts with precision weights from the count variance, then linear mixed models; tests along the label hierarchy | Normal approximation to the Dirichlet-multinomial, shown to hold "when at least two counts are observed" | Handles donor as a random effect and a paired fraction effect, gives estimates with intervals, and tests several hierarchy levels. Recommended as the model. Its simulations used 20 samples or more |
| DCATS (Lin 2023) | Beta-binomial regression after correcting counts with a misclassification matrix | The matrix is known. The authors say "in most cases, the true similarity matrix or confusion matrix is unknown" and estimate it heuristically | Sensitivity analysis for label error |
| Milo (Dann 2022) | Negative-binomial model on counts in overlapping neighbourhoods of a nearest-neighbour graph | The embedding is free of batch structure; most neighbourhoods unchanged | Label-free. See 4.3 |

Three points apply to all of them.

- **Cells are not the unit.** Tests that ignore variability between samples "frequently find significant differences between the two groups when there are none" (Phipson 2022).
- **None of them handles denominators that differ by design.** A NeuN sort changes the share of every class. The published remedy is to restrict the composition to the sorted population on both sides. SEA-AD: "We conducted tests for neuronal and nonneuronal cells separately as we sorted these populations separately" (Gabitto 2024). Otero-Garcia 2022 did the same. After that restriction any log-ratio method applies.
- **There is no independent benchmark.** "Methods for compositional analysis lack an independent benchmark" (Heumos 2023). The choice of crumblr rests on its fit to a paired, multi-level design, not on a demonstrated advantage in accuracy.

**Label error.** If the classifier confuses subtypes at the same rates on both sides, the observed composition is the same linear transformation of the true one on both sides. Equal compositions stay equal, and a real depletion is attenuated and partly reassigned to the subtypes it is confused with. If the confusion rates differ between sides, a difference can be created from nothing. Depth, chemistry and ambient RNA can all change them, and ambient RNA differs between a sorted and an unsorted library even within a pair (4.4). This is my reasoning, not a citation. It is the reason for matching depth and for step 6.

### 4.3 Comparing without trusting the labels

**Approaches.** Map both sets into one embedding and compare local density. Milo tests counts per neighbourhood with a design matrix and donors as replicates (Dann 2022). Reference mapping (Symphony, Kang 2021; scArches, Lotfollahi 2022) places new cells in an embedding trained without them. Mapping tools provide a per-cell distance or uncertainty to flag cells the reference does not represent (Kang 2021; Sikkema 2023).

**Known failure modes.**

- *Residual batch structure creates false differences.* "Uncorrected or incompletely corrected batch effects may lead to false discoveries in differential abundance analysis" (Dann 2022). In a benchmark of six methods "all DA methods exhibited poorer performance when batch effects were present", and Milo was the most robust (Yi 2024). Dann 2023 attribute false positives to "residual batch effects in the latent space".
- *Correction can distort real structure.* Of eight batch-correction methods tested, many are "poorly calibrated in the sense that the process of correction creates measurable artifacts in the data", and only Harmony performed consistently well (Antonsson 2025). Integration methods trade batch removal against conservation of biological variation (Luecken 2022).
- *Mapping is weakest for states close to the reference.* Symphony's "first assumption [...] is that the reference is comprehensive". Its metrics detect very different missing types well, but "in situations where the novel cell types are very similar to an existing reference cell state, the metrics may have more difficulty".
- *Neighbourhood size is a free parameter.* It is Milo's only one (Yi 2024), so results should be shown at two values.

The direction of the question helps. Completeness asks which regions occupied by unsorted cells lack sorted cells. Forcing a sorted cell onto the nearest reference state cannot fill a region the sorted set does not reach, although a wrongly mapped cell can.

**Why it is needed.** A gate on a continuous signal can remove the low-NeuN part of every subtype. Composition by label then looks complete. Only an analysis below the label can see this.

### 4.4 Comparing expression profiles

- **Aggregate per donor.** Methods that ignore variation between biological replicates "are biased and prone to false discoveries" (Squair 2021), and pseudobulk methods had the lowest type 1 error when the comparison was re-run correctly (Murphy 2022).
- **Correlate over informative genes, between cluster averages.** The Allen Institute's "correlation mapping", which I take to be the origin of the name, selects "the cluster of the minimal distance to the query data using pre-calculated marker genes with correlation as distance metric" (MapMyCells documentation). Bakken 2018 assigned clusters to published types "based on highly correlated (r > 0.85) expression of hundreds of marker genes". MetaNeighbor (Crow 2018) scores whether a cell type's profile replicates across datasets, using Spearman correlation over highly variable genes and cross-dataset validation, and treats reciprocal best matches and AUROC above 0.95 as high confidence.
- **Depth changes correlation.** In Bakken 2018 the most similar pair of cells correlated at 0.92 and the most similar pair of nuclei at 0.76, "due to fewer gene dropouts in cells". A correlation between two profiles is not interpretable without a baseline at the same depth.
- **Which measure.** Across 17 measures of association in single-cell data, proportionality measures were "consistently among the best-performing" (Skinnider 2019), and correlation of relative data can mislead (Lovell 2015). Both concern association between cells or between genes, not subtype profiles between studies, so they justify a sensitivity analysis and not a choice.
- **A perfect sort still changes profiles, and so does any flow sorting.** Caglayan 2022 showed two kinds of ambient RNA in brain nuclei data. Sorting on a DNA dye "effectively removes non-nuclear ambient RNA; however, nuclei sorting cannot remove nuclear ambient RNA". Glia carry neuronal ambient transcripts unless neurons are physically removed. Two consequences for us. First, a NeuN-sorted library and an unsorted one differ in ambient RNA by design. Second, pool studies that used no sorter at all carry cytoplasmic ambient RNA (ribosomal, mitochondrial and synaptic transcripts) that both fractions of GSE263468 lack. They also found that removing ambient RNA "consistently increased overall correlations" between datasets, which shows that ambient RNA moves these correlations.

I found no published null for how similar two independent samples of the same subtype normally are. It has to be measured in the pool (section 6).

### 4.5 The marker itself

**Protein signal differs by neuronal type.**

- Hodge 2019 index-sorted 571 nuclei and report "significant variability" in NeuN fluorescence intensity "across clusters".
- Pressl 2024 is a sorting protocol for human cortex. All its neuronal gates are NeuN-positive, and it separates them by level: VIP interneurons, PVALB interneurons and layer 4 (RORB) excitatory neurons in NeuN-low gates; CUX2 layer 2/3 excitatory neurons and LAMP5 and RELN interneurons in NeuN-high gates. Whether a NeuN-positive gate loses the low populations therefore depends on where a laboratory draws it.
- Some neurons do not stain at all: Cajal-Retzius cells of the neocortex, Purkinje cells and others (Mullen 1992; Gusel'nikova 2015). In rat substantia nigra, dopamine neurons stain weakly or not at all (Cannon 2009).

**Transcript level at subtype level points the same way.** *RBFOX3* is "expressed in all excitatory neurons and in LAMP5-interneurons (high expression) and in all other interneurons (lower expression)" (Ruf 2026, human motor cortex, 58,278 nuclei).

**Limits of inferring sorting from transcripts.**

- *Within nuclei the relation has been measured once and was inverse.* inCITE-seq measured NeuN protein and RNA in the same mouse hippocampal nuclei. Among nuclei with detected transcript, those with high NeuN protein had less: "NeuN and its encoding transcript Rbfox3 were inversely associated (P < 0.01)", which the authors relate to RNA-binding proteins that "negatively regulate their own expression via intron retention" (Chung 2021). One study, in mouse, in a seizure model. It rules out using a nucleus's own *RBFOX3* count as its NeuN signal.
- *The antibody reads phosphorylation as well as amount.* "Enzymatic dephosphorylation abolishes NeuN immunoreactivity" (Lind 2005).
- *Staining falls with injury without loss of protein or cells.* After mild ischaemia in mouse, NeuN labelling was lost while "NeuN protein levels were not decreased" (Ünal-Çevik 2004). In SEA-AD the most affected donors "had a pronounced reduction in NeuN-ir that was not due entirely to cell loss" (Gabitto 2024).
- *The gate is set per laboratory and per run*, against controls.
- *Counts in single nuclei are sparse*, and GSE263468's quantification drops some genes almost entirely (section 3).

The defensible use is at subtype level, as a prediction: rank subtypes by *RBFOX3* in the unsorted material before looking at the sorted data, then ask whether relative capture follows the ranking. The evidence that it will is two descriptive papers against one contrary single-nucleus result, so the internal control has to confirm it before it is used on any other dataset.

### 4.6 Uncertainty

**Within a study**, donors are the unit, as in the concordance design (whose sources I did not re-read). A paired analysis gives each donor's difference in log-ratio, and the interval comes from the spread across donors.

**Across studies**, the sorted study is one observation, and the unsorted studies supply the only estimate of how much studies differ. Three literatures address one case against a few controls.

- *Meta-analysis.* The prediction interval for a new study is `μ ± t(K−2) · sqrt(τ² + SE(μ)²)`, with K the number of studies. The K−2 "allows application of methods for as few as three studies" (Higgins 2009). With few studies its coverage is unreliable: "researchers should be cautious in deriving 95% prediction intervals following a frequentist random-effects meta-analysis" (Partlett 2017), and the standard interval's "validity strongly depends on a large sample approximation" (Nagashima 2019). With two to four studies "heterogeneity cannot be reliably estimated" and methods that account for this have "very low power" (Bender 2018).
- *Single-case comparison.* Comparing one case with a small control sample by z-score inflates type 1 error. The Crawford-Howell test treats the control mean and standard deviation as estimates and uses t on K−1 degrees of freedom (Crawford 1998, not opened; described in Crawford 2009 and on Howell's page). In our terms, with 3, 4, 5 and 6 unsorted studies, the sorted study must lie 5.0, 3.6, 3.0 and 2.8 between-study standard deviations from their mean to reach two-sided 5% (my arithmetic from the t distribution).
- *One treated unit, few controls.* Abadie 2010 apply the same analysis to every control unit as a placebo and ask whether the treated unit's effect is extreme among them. The inference is exact but "becomes more informative if the number of potential comparison regions is large": their 19 controls gave a smallest attainable p of 5%. With K unsorted studies the smallest p is 1/(K+1): 0.25 for three studies, 0.14 for six. Conley 2011 reach valid inference with few treated groups only by letting the number of control groups grow large.

All three rest on an assumption that cannot be tested: apart from the sort, the sorted study is a draw from the same population of studies as the unsorted ones. A finding from the cross-study comparison is therefore "the sort, or something else particular to that study".

**Claiming completeness is an equivalence claim.** Researchers "often incorrectly conclude an effect is absent" from a non-significant result. The remedy is to fix bounds from the smallest effect of interest and show that the interval lies inside them (Lakens 2017). No source gives a bound for sort completeness. It has to be chosen and declared.

### 4.7 Where set overlap belongs

- **The Jaccard index of the concordance skill does not carry over.** There it compares two labellings of the same cells. Here the two sets share no cells. Only sets of subtypes, genes or neighbourhoods can overlap.
- **Presence depends on sampling effort.** Observed richness "is very sensitive to the number of individuals". Comparison between samples needs standardisation to a common size or coverage. The classic Jaccard and Sørensen indices "do not consider species abundance; abundant and rare species are treated equally", and "if species abundances can be measured, they should be used" (Gotelli 2024). Unseen shared species bias incidence-based indices, and abundance-based estimators reduce that bias (Chao 2006). The single-cell equivalent is on record: in studies with fewer nuclei per donor, "roughly 30% of supertypes were missing in at least a quarter of donors compared to only 4% in SEA-AD" (Gabitto 2024).
- **The question is directional.** Completeness asks what fraction of the subtypes present in the unsorted set are found in the sorted set. The Jaccard index is symmetric and also falls when the sorted set contains something the unsorted set lacks, which is a purity or labelling matter.
- **It will sit near its ceiling.** With a few dozen subtypes, nearly all present on both sides, the index is close to 1 and moves only when a subtype is wholly absent.

So: use overlap for the set of subtypes present after rarefaction, report coverage (the directional part) first and the Jaccard index as its summary, and use an abundance-weighted overlap or a log-ratio distance for composition as a whole. Do not use it as the test of proportions. For marker genes, overlap of top-N lists depends on N and on depth. A threshold-free rank comparison over the whole list (Plaisier 2010) or the correlation in section 6 is better.

### 4.8 Evidence against the approach or its premise

Collected in one place, because each item limits what the spec may claim.

| Finding | Source | Consequence |
|---|---|---|
| Published checks of NeuN sorting in cortex found compositions similar to the comparator | Otero-Garcia 2022; Ruf 2026; Gabitto 2024 | Expect small effects at class and subclass level. The test needs an equivalence margin, and a null result must not be reported as a failure of the method |
| An atlas-only reference inflates false positives | Dann 2023 | The pool cannot be the only comparator where an internal control exists, and without one a difference is not attributable to the sort |
| NeuN protein and *Rbfox3* transcript were inversely related within nuclei | Chung 2021 | No per-nucleus gate in silico. The marker is used at subtype level and validated first |
| Batch correction creates artefacts, and every differential-abundance method degrades with batch structure | Antonsson 2025; Yi 2024 | The label-free check is trusted within a study, and treated as supporting evidence across studies |
| Prediction intervals from few studies are unreliable | Partlett 2017; Bender 2018 | No formal interval below four studies, and none relied on before simulation |
| Ambient RNA differs between sorted and unsorted preparations and moves correlations | Caglayan 2022 | Profile similarity is not a test of completeness |
| Presence-based overlap depends on sampling effort | Gotelli 2024 | Jaccard only after rarefaction, and never as the headline |

## 5. Recommended design, step by step

### Step 0. Fix the rules before any sorted-against-unsorted contrast is computed

- **What.** A rules file holding: the label levels to test and the primary level; the rule that places a cell in the target set; quality thresholds; the minimum counts for a unit and for a subtype to be assessable; the pseudocount for zeros; the capture margin; the reference for relative capture; the gene lists of section 6; the predictions from the marker (step 8). All tuning is done on placebo contrasts between unsorted studies.
- **Why.** The scoring stage has many free choices, and the sorted study is a single case. The cross-study analysis can also be run with every study, sorted or not, put through the same contrast, so that the code never needs to know which one was sorted.
- **Source.** Equivalence bounds must be prespecified (Lakens 2017). Negative controls as a routine check on confounding (Lipsitch 2010).

### Step 1. Make the two sides comparable before counting

- **Same classifier, same version, same reference, run blind**, per cell, with no smoothing over clusters.
- **Same quality thresholds on both sides.** For comparisons with GSE263468, apply its authors' rules (300 genes, and their mitochondrial rule on a matched gene set) to every other study, and repeat at 500 genes.
- **Same doublet handling on both sides.**
- **One rule for the target set**, applied to both sides: the classifier's broad class with a fixed confidence threshold. The rule must not rest on the gate's own marker. As a check that does not come from the classifier, look among nuclei *outside* the target set in the unsorted material for groups expressing pan-neuronal genes other than *RBFOX3*. If the classifier sends low-NeuN neurons outside the target set, the pseudo-enriched population lacks the very cells the sort would miss, and the test passes falsely.
- **Match by restriction**: same cortical region, same chemistry family, same pathology group, nuclei with nuclei. With few studies there are no degrees of freedom to adjust for these in a model.
- **Output.** One count table: study, donor, region, chemistry, library, fraction, and label at each level, including "outside the target set" and "unassigned". Every later step except 6 and 9 reads only this table.
- **Why.** Each item is a route by which a study difference or a processing difference becomes an apparent sort effect (4.1, 4.2).

### Step 2. Form compositions within the target set, per donor

- **What.** For each unit (donor × region × chemistry × fraction), counts of each subtype among target-set cells. Units below a minimum number of target-set cells are set aside and counted.
- **Why.** The sort changes the denominators by design, and restricting to the target set removes that (Gabitto 2024; Otero-Garcia 2022). Donor-level compositions respect the unit of replication (Phipson 2022).

### Step 3. Positive control: the gate's intended exclusion

- **What.** Run the estimator of step 4 or 5 on the full composition, all classes. For a NeuN gate, glial classes must be depleted relative to neurons by a large factor, around a hundredfold in GSE263468 by the authors' labels.
- **Why.** It is a known answer in real data. If the cross-study comparison cannot flag a hundredfold depletion, it has no power for a twofold one, and its output should not be read.

### Step 4. Paired comparison within a study (where there is an internal control)

- **Two estimators, both reported.**
  1. *The simple one.* For each donor, the difference between fractions in the centred log-ratio of each subtype, averaged over that donor's paired units. Then the mean over donors with a t interval on donors minus one. It makes few assumptions and anyone can verify it.
  2. *The model.* Centred log-ratio of each unit's counts, with precision weights from the counts, in a linear mixed model with a fixed effect of fraction and random effects of donor and of donor-by-region (crumblr). It weights rare subtypes properly and uses every unit.
  In both, the fraction effect for subtype `k`, re-centred on the weighted median over subtypes, is the log relative capture. A verdict is given only where the two agree.
- **Strata.** 10x units are primary (26 units, 21 donors). Drop-seq units (56 units, 33 donors) are reported beside them, and the strata are combined only if they agree.
- **Report per subtype, at each label level.** Relative capture with a 95% interval; the upper bound on absolute capture (section 2); Benjamini-Hochberg adjustment within a level; a verdict against the margin: *captured* if the interval lies above it, *depleted* if below, *inconclusive* otherwise.
- **Margin.** I suggest 0.5, a twofold loss, as the default. There is no literature basis for any value. The reasons are practical: below twofold, the subtype still supplies at least half the cells per donor for downstream work, and twofold is about the smallest effect the cross-study comparison could ever detect.
- **Cross-checks.** sccomp with a donor random effect; scCODA with the reference rotated; DCATS with a confusion matrix estimated from the classifier, for label error.
- **Null.** The same estimators on pairs of unsorted libraries from one donor, region and chemistry (26 units). This gives the library-to-library spread when no gate differs.
- **Pathology.** Add the interaction of fraction with pathology group and report capture by group. With 7, 6 and 8 donors on 10x this is an estimate, not a test.
- **Why this is primary.** Pairs cancel donor, region, dissection depth and chemistry, and both fractions passed the same sorter, so what remains is the gate. It follows the matched-control design Dann 2023 recommend, and Otero-Garcia 2022 likewise compared fractions from the same donors.
- **Scope.** The result describes that study's gate.

### Step 5. Cross-study comparison (where there is no internal control)

- **Estimates.** For each study and subtype, the donor-level mean centred log-ratio with its standard error, from the model of step 4 without the fraction term.
- **Display.** Per subtype, the sorted study and every unsorted study with donor-level intervals, on one axis.
- **Interval.** The prediction interval for a new unsorted study (Higgins 2009), widened by the sorted study's own standard error. Report it only with four or more unsorted studies (my threshold; the formula exists for three), and state that its coverage is unverified at this size (Partlett 2017).
- **Placebo contrasts.** Treat each unsorted study in turn as if it were the sorted one and compute the same deviation from the rest. Report the sorted study's rank among them and the smallest p that rank could reach, 1/(K+1) (Abadie 2010).
- **Wording.** "Outside the range of the unsorted studies and beyond the margin", or "within". No significance claim with fewer than about twenty unsorted studies for the placebo, and none from the interval until the simulation of section 9 supports it.
- **Whole-composition summary.** The distance between the sorted study's composition and the centre of the unsorted studies, in log-ratio space, placed in the placebo distribution. An abundance-weighted Jaccard index can be shown beside it for readers who expect one.
- **Calibration from GSE263468**, in three respects:
  1. *Size of the study effect against the size of the gate effect.* The deviation of its unsorted fraction from the other unsorted studies is a pure study effect. The paired result of step 4 is a pure gate effect. If study effects are routinely larger, the cross-study comparison cannot see a gate effect of that size in any dataset, and the spec should say so.
  2. *Known-answer test.* Run the cross-study comparison on its NeuN fraction against the other unsorted studies, withholding its own unsorted fraction, and score the verdicts against step 4.
  3. *Direction.* The subtypes its gate depletes are the prior expectation for another NeuN-sorted dataset.
- **Why second.** It is the atlas-only design, with documented false positives (Dann 2023), and K is small (4.6).

### Step 6. Label-free check

- **Within a study.** Embed the two fractions of the study together, with library as the batch covariate, and build the neighbour graph on those cells only. Test neighbourhood counts with Milo, with the donor unit as a blocking factor and fraction as the effect. Report the depleted neighbourhoods, the labels of their cells, and whether each lies inside one subtype.
- **Across studies.** Map the sorted study onto an embedding trained on the unsorted studies, count cells per neighbourhood per study, and apply the placebo logic of step 5.
- **Diagnostics.** Before reading any result: mixing of the unsorted studies with one another in the embedding; the fraction of cells with poor mapping scores on each side; stability of the result across two integration methods and two neighbourhood sizes.
- **Why.** It is the only step that can see a deficit inside a subtype (4.3), and it does not inherit label error.
- **A departure from the literature.** Dann 2023 prefer an embedding trained on the atlas. For GSE263468 I recommend the joint embedding of its own two fractions as primary, because its quantification differs from every pool study (section 3) and a pool-trained embedding would have to absorb that. Dann 2023 found the joint embedding "satisfactory" but sensitive to gene selection. Run both; agreement is the check.

### Step 7. Subtypes present on each side

- **What.** Rarefy every donor to the same number of target-set cells, repeatedly. Call a subtype present by the detection rule of the negative test. Report coverage (the share of subtypes present in the unsorted set that are present in the sorted set), the list of subtypes found on one side only, and the Jaccard index. Intervals by leaving out one donor at a time on the sorted side, and by placebo contrasts for study-level spread.
- **Zero counts.** A subtype with no cells is "absent" only if the upper limit of its relative capture is below the margin. With n independent cells and none observed, the upper 95% limit of a share is about 3/n (Hanley 1983, not opened), and clustering by donor makes the effective n smaller. Below the assessable count the verdict is "not assessable".
- **Why.** 4.7.

### Step 8. The marker

- **Prediction, recorded before the sorted data are examined.** In the unsorted material only, compute per-subtype *RBFOX3* expression from donor pseudobulks, after confirming the gene is adequately detected in each study. Record the ranking, and beside it the published expectations (NeuN-low: VIP, PVALB, layer 4 excitatory; NeuN-high: layer 2/3 excitatory, LAMP5).
- **Test.** Rank correlation, across subtypes, between the marker ranking and relative capture from step 4, with a leave-one-donor-out interval. In GSE263468 this is a validation of the marker as a predictor. Only if it holds there is it used as supporting evidence for other NeuN-sorted datasets.
- **Within subtype.** Compare the distribution of depth-adjusted *RBFOX3* among sorted and unsorted nuclei of the same subtype. Treat it as exploratory, given Chung 2021.
- **Other gates.** For the depletions (GSE268599, GSE327289) the logic runs on the transcripts of the depletion markers (*RBFOX3*, *OLIG2*) within the target set: target cells carrying a depletion marker are the ones a depletion would lose. Whether any human cortical astrocytes carry OLIG2 is a hypothesis; the nearest evidence I read is lineage tracing in mouse (Tatsumi 2018). For MAP2 and for the microglia gate the same logic would use *MAP2*, *ITGAM* and *PTPRC*. I read nothing that tests it for those markers.
- **Why.** It is the one line of evidence with a mechanism, and it fails differently from the composition comparison (4.5).

### Step 9. Expression profiles

The correlation mapper, section 6. It runs before the composition results are interpreted, because a subtype whose profile does not match across the two sides is not the same subtype, and its relative capture means nothing.

### Step 10. Synthesis

- **Per subtype, one row:** relative capture and verdict (step 4 or 5); the label-free result; whether the marker predicted it; whether the profile matches; whether the result holds at the parent label; whether it holds at 500 genes.
- **Rule.** "Missed by the sort" requires a *depleted* verdict from a paired comparison, or a position outside the unsorted range beyond the margin in a cross-study comparison, together with agreement from the label-free check. Marker agreement raises confidence and its absence is stated. Anything less is reported as a difference of unknown cause.
- **Why.** Each line has a different main bias: labels for composition, the embedding for neighbourhoods, protein-transcript discordance for the marker. Agreement between approaches with unrelated biases is the standard argument for confidence in observational work (Lawlor 2016).

## 6. The correlation mapper: what it should compute and report

**Purpose.** Two questions. Does the label mean the same thing on both sides? Is there a shift in a subtype's profile larger than unsorted studies show among themselves? It does not test completeness: a shift can come from ambient RNA, depth or quantification as easily as from selection (4.4).

**Inputs.** Two sets of cells with raw counts, and per cell a study, donor and label at a chosen level.

**Computation.**

1. **Pseudobulk** per study, donor and subtype: sum of raw counts. Drop and count pseudobulks below a minimum number of cells.
2. **Equalise depth.** Thin every pseudobulk to the same total count by binomial sampling, repeated, and average the results (binomial thinning is the operation of Gerard 2020, used here to match depth). Pseudobulks below the target are dropped and counted.
3. **Genes.** Start from genes measured in every study involved (about 9,700 across the seven loaded studies, draft spec 4.4) and detected above a floor in each. Remove mitochondrial and ribosomal genes, sex-chromosome genes, the gate's marker, and genes that mark off-target classes, which is where ambient RNA shows. From the rest, select subtype-discriminating genes *using the unsorted studies only*: the union of the top markers of each subtype, chosen with one study left out in turn so that no study selects its own genes. Keep "all remaining genes" as a secondary set.
4. **Centre within study.** For each study and gene, subtract the mean of log expression over the subtypes common to both sides. A gene-specific bias shared by all subtypes of a study (chemistry, intron counting, quantification gaps, and to first order ambient RNA) cancels. This step is my reasoning, not a published procedure, and it is checked in item 6.
5. **Similarity.** Spearman correlation of centred profiles over the gene set, between every subtype on one side and every subtype on the other. Pearson correlation and a proportionality measure as sensitivity analyses.
6. **Baselines, from the unsorted studies alone.**
   - Ceiling: split one study's donors in two at random, and correlate the same subtype between halves.
   - Normal cross-study similarity: the same subtype between every pair of unsorted studies.
   - Floor: different subtypes, within and between studies.
   Centring is kept only if it raises same-subtype similarity between unsorted studies relative to the floor.
7. **Donor-level values.** For each donor, the correlation of its subtype profile with the other side's mean profile. The spread across donors gives the interval.
8. **Genes that differ.** For each matched subtype, the log fold change between sides per gene, flagged when it exceeds the range seen between unsorted studies, and annotated by category: nuclear ambient (neuronal), non-nuclear ambient (ribosomal, mitochondrial, synaptic), stress or immediate-early, the gate's marker, sex-linked.

**Report.**

- The similarity matrix, with the best match for each subtype, whether the match is reciprocal, and the gap to the second-best match.
- For each matched pair: similarity, its donor interval, its position between floor and ceiling, and its percentile among cross-study pairs of unsorted studies.
- A verdict per subtype: *matches* (reciprocal best match, within the unsorted range); *matches with a shift* (reciprocal best match, below the range); *does not match*.
- The flagged genes by category, and the counts of pseudobulks dropped at each step.
- With an internal control, the same outputs for sorted against unsorted nuclei of the same donor. This is the cleanest estimate of what a gate alone does to a profile.

MetaNeighbor can be run beside it as a published cross-check on the first question.

## 7. Alternatives considered

| Alternative | Why it ranks lower |
|---|---|
| Pool as the only comparator for every dataset, internal control ignored | The atlas-only design, with inflated false positives (Dann 2023). Discards the one comparison in which the gate is the only difference |
| Internal control only, no cross-study comparison | Leaves four of five sorted datasets untested. The cross-study comparison is kept, with its limits stated |
| Tests on pooled cell counts (chi-square, Fisher) | Treat cells as independent; false positives (Phipson 2022; Squair 2021) |
| scCODA as primary | Gives inclusion calls, not intervals; a null call is not evidence of capture; depends on the reference; no random effects described (Büttner 2021) |
| propeller or sccomp as the model | Either would serve. crumblr is preferred for the paired, multi-level design and tests along the hierarchy. Both kept as cross-checks |
| Neighbourhood analysis as primary | Depends on the embedding, and every method degrades with batch structure (Yi 2024). Strongest inside one study, where it is used |
| Other label-free methods (DA-seq, MELD, CNA, Cydar) | In the one benchmark, DA-seq and MELD lost performance as batch effects grew, and CNA and Cydar "were the weakest methods for handling batch effects" (Yi 2024) |
| A hierarchical Bayesian model across studies | With few studies it needs an informative prior on between-study heterogeneity, for which "reliable information on the prior distribution [...] is required" (Bender 2018). I know of none for cell-type composition across brain studies. A possible refinement once K is larger |
| Jaccard index of subtype sets as the headline | Near its ceiling, dependent on depth, symmetric where the question is directional (4.7) |
| Cell-level two-sample tests in an embedding | Reject at any realistic cell count; ignore donors and studies |
| Thresholding each nucleus on its *RBFOX3* count, as a gate in silico | Protein and transcript were inversely related within nuclei (Chung 2021); sparse counts; the antibody reads phosphorylation (Lind 2005) |
| Profile correlation as evidence of completeness | Ambient RNA and quantification move it (Caglayan 2022); it cannot show that cells are missing |

## 8. Failure modes and how the design detects each

| Failure | Detected or limited by |
|---|---|
| A study difference (region, chemistry, donors, dissection) read as a sort effect | Paired comparison; matching by restriction; placebo contrasts; calibration on GSE263468 (steps 4, 5) |
| Too few unsorted studies to judge one sorted study | Smallest attainable p stated; prediction interval withheld below four studies; wording limited to position in the range (step 5) |
| The classifier behaves differently at different depth or quantification, shifting labels on one side | Paired units share both; depth-matched re-typing (section 9); label-free check (step 6) |
| Ambient RNA differs between the fractions of a pair and shifts labels | Classifier confidence compared between fractions, subtype by subtype; label-free check; the null from replicate unsorted libraries does *not* cover this, which is a stated limit |
| Sibling subtypes confused, so one looks depleted and its sibling enriched | Test at the parent label; DCATS sensitivity; reciprocal match in the correlation mapper |
| The target-set rule excludes low-marker cells on both sides, hiding what the sort missed | Search outside the target set for cells with pan-neuronal expression (step 1) |
| The classifier's reference was built from NeuN-sorted nuclei, so a type the gate loses is thin in it. True of the Allen references: Hodge 2019 sorted 90% NeuN-positive and SEA-AD 70%. I did not check what the Pan-human Azimuth reference was built from | Unassigned and low-confidence fractions compared between sides; a second classifier; label-free check |
| QC thresholds remove small-nucleus subtypes unequally | Same thresholds both sides; repeat at 500 genes; the authors' own low-gene sensitivity analysis as a reference point |
| Capture depends on pathology, so one number per study misleads | Fraction-by-pathology interaction (step 4) |
| A second gate changes composition (the tau split in GSE129308) | Sorted side restricted to libraries with one gate (section 3) |
| One large enrichment makes every other subtype look depleted | Median reference; rotated reference; results worded as relative |
| Rare subtypes and zero counts | Precision weights; assessable-count rule; rarefaction; "not assessable" in place of "absent" |
| The gate removes part of every subtype | Neighbourhood analysis within subtype (step 6); within-subtype marker distribution (step 8) |
| Ambient RNA or quantification differences read as a profile change | Within-study centring; gene exclusions; baselines from unsorted studies (section 6) |
| The embedding hides a real gap or invents one | Two integration methods; mixing diagnostics on unsorted studies; within-study joint embedding |
| Different doublet rates and kinds between fractions | Same doublet handling; doublet-flagged cells excluded from compositions on both sides |
| Many subtypes and levels tested | Adjustment within level; one primary level fixed in advance |
| Choices made after seeing results | Rules file; tuning on placebo contrasts only; symmetric run over all studies (step 0) |
| The pipeline cannot detect anything | Off-target positive control (step 3); known-answer test on GSE263468 (step 5) |

## 9. What remains unproven

Each item needs a simulation or a control experiment in our own data before its result is relied on.

1. **Power and false-positive rate of the cross-study comparison.** Take one unsorted study, remove a chosen fraction of one subtype's nuclei (uniformly, or with probability depending on *RBFOX3*), and run step 5 against the other unsorted studies. Repeat over subtypes, fractions and numbers of studies. This gives the smallest depletion the pool can detect, which I expect to be several-fold. Dann 2023 built their simulations the same way, by removing labelled populations.
2. **Coverage of the prediction interval** with three to eight studies, simulated from the between-study variance estimated in the pool.
3. **Whether the within-study null is tight**: the unsorted-against-unsorted comparison in the 26 units with replicate libraries.
4. **Label stability at low depth.** Thin 10x v3 nuclei to Drop-seq depth, re-type them, and compare labels and compositions with the originals. This decides whether Drop-seq units and the finer label levels can be used at all.
5. **Whether subtype-level *RBFOX3* predicts capture** (step 8 in GSE263468). If not, the marker line is dropped for other datasets.
6. **Whether within-study centring does what I claim** in the correlation mapper (section 6, item 6).
7. **The margin.** Twofold is a judgement. Items 1 and 3 show what the data can resolve, and the margin should not be finer than that.
8. **Whether capture differs by pathology group.** GSE263468 can estimate it but, with 21 donors on 10x, cannot settle it.
9. **Whether the unsorted fraction of GSE263468 is a typical unsorted study.** It passed a sorter on a DNA dye and scatter gates, and its counts were quantified differently from the pool's. Its position among the other unsorted studies (step 5) will show this.
10. **Depletions.** Nothing I read tests whether a NeuN and OLIG2 depletion loses part of its target set. For GSE268599 and GSE327289 the test rests on the cross-study comparison alone.
11. **Whether the paired units are same-run pairs** (section 3).

## 10. Hard parts the brief did not list, and points of framing

1. **"Did it capture all of it" is not answerable from compositions.** The answerable question is whether capture was uneven across subtypes (section 2).
2. **Cells in the pool do not buy power.** The pool makes its own composition precise. The uncertainty that decides the cross-study comparison is between studies, and there are three to eight of them.
3. **The pool should never be one bag of cells.** Pooled proportions are weighted by study size and hide the between-study spread that serves as the null. Keep study and donor on every count.
4. **"The same expression profiles" is not the expected result of a perfect sort**, because ambient RNA differs by design. The profile comparison is a check on label equivalence, not a third test of completeness.
5. **The unsorted comparator has its own selection.** Nuclei isolation and QC favour RNA-rich nuclei: about half of NeuN-negative nuclei failed QC in Hodge 2019, and the unsorted fraction of GSE263468 is 64% neurons by the authors' labels. Relative capture is measured against another preparation, not against tissue.
6. **Capture may depend on disease.** If NeuN staining falls with pathology in some neuronal types (Gabitto 2024), a NeuN sort biases the comparison of Alzheimer's with control tissue. For this project that matters more than average completeness.
7. **The likely answer is "mostly captured".** The published checks found little (4.8). A design that can only detect failure would return a list of inconclusive results. The margin and the *captured* verdict are what make a null informative.
8. **Blindness.** The cell typing can be blind. The scoring cannot, but it can be symmetric and fixed in advance (step 0). The classifier's reference is not independent of the sort (section 8).
9. **Depletions reverse the marker logic** (step 8), and their target set is a complement, so "all of the population" covers several classes with separate answers.
10. **Whole cells against nuclei** (GSE146639, and MAP2 somas in GSE129308) add a modality difference to the study difference. For those datasets the cross-study comparison is weaker still. For GSE146639 I would report a description and no verdicts.
11. **Within-subtype loss** is the case a label-based test passes wrongly. It is the main reason step 6 is in the design.

## 11. Sources

Read = full text retrieved and the relevant passages read. Abstract = abstract only. Not opened = text not obtained; claim unverified.

**Sorting, NeuN and brain datasets**

| Source | Identifier | Read |
|---|---|---|
| Otero-Garcia et al. 2022, Neuron | doi:10.1016/j.neuron.2022.06.021 | Read (repository `paper.md`) |
| Dharshini et al. 2026, Nat Commun (GSE263468) | doi:10.1038/s41467-026-68920-4 | Read (repository `paper.md`, Supplementary Data 1 and 2) |
| Gabitto et al. 2024, Nat Neurosci (SEA-AD) | doi:10.1038/s41593-024-01774-5 | Read |
| Ruf et al. 2026, Nat Commun | doi:10.1038/s41467-026-69944-6 | Read |
| Pressl et al. 2024, Curr Protoc | doi:10.1002/cpz1.70067 | Read |
| Hodge et al. 2019, Nature | doi:10.1038/s41586-019-1506-7 | Read |
| Jorstad et al. 2023, Science | doi:10.1126/science.adf6812 | Read |
| Kamath et al. 2022, Nat Neurosci | doi:10.1038/s41593-022-01061-1 | Read |
| Sadick et al. 2022, Neuron | doi:10.1016/j.neuron.2022.03.008 | Read |
| Caglayan et al. 2022, Neuron | doi:10.1016/j.neuron.2022.09.010 | Read |
| Chung et al. 2021, Nat Methods (inCITE-seq) | doi:10.1038/s41592-021-01278-1 | Read |
| Gusel'nikova & Korzhevskiy 2015, Acta Naturae | doi:10.32607/20758251-2015-7-2-42-47 | Read |
| Mullen et al. 1992, Development | doi:10.1242/dev.116.1.201 | Abstract |
| Kim et al. 2009, J Biol Chem (NeuN is the RBFOX3 product) | doi:10.1074/jbc.M109.052969 | Abstract |
| Lind et al. 2005, J Neurosci Res | doi:10.1002/jnr.20354 | Abstract |
| Ünal-Çevik et al. 2004, Brain Res | doi:10.1016/j.brainres.2004.04.032 | Abstract |
| Cannon & Greenamyre 2009, Neurosci Lett | doi:10.1016/j.neulet.2009.08.023 | Abstract |
| Tatsumi et al. 2018, Front Neuroanat | doi:10.3389/fnana.2018.00008 | Abstract |
| Bakken et al. 2018, PLoS One | doi:10.1371/journal.pone.0209648 | Read |

**Composition and differential abundance**

| Source | Identifier | Read |
|---|---|---|
| Dann et al. 2023, Nat Genet | doi:10.1038/s41588-023-01523-7 | Read (main text; supplementary notes not opened) |
| Dann et al. 2022, Nat Biotechnol (Milo) | doi:10.1038/s41587-021-01033-z | Read |
| miloR mixed-model vignette | github.com/MarioniLab/miloR, `vignettes/milo_glmm.Rmd` | Read |
| Yi et al. 2024, Genome Biol | doi:10.1186/s13059-023-03143-0 | Read |
| Phipson et al. 2022, Bioinformatics (propeller) | doi:10.1093/bioinformatics/btac582 | Read |
| Büttner et al. 2021, Nat Commun (scCODA) | doi:10.1038/s41467-021-27150-6 | Read |
| Mangiola et al. 2023, PNAS (sccomp) | doi:10.1073/pnas.2203828120 | Read |
| sccomp README (random effects) | github.com/MangiolaLaboratory/sccomp | Read |
| Hoffman & Roussos 2026, Nat Commun (crumblr) | doi:10.1038/s41467-026-75681-7 | Read |
| Lin et al. 2023, Genome Biol (DCATS) | doi:10.1186/s13059-023-02980-3 | Read |
| Heumos et al. 2023, Nat Rev Genet | doi:10.1038/s41576-023-00586-w | Read |
| Gloor et al. 2017, Front Microbiol | doi:10.3389/fmicb.2017.02224 | Read |
| Hicks et al. 2018, Biostatistics | doi:10.1093/biostatistics/kxx053 | Abstract |

**Embedding, mapping and integration**

| Source | Identifier | Read |
|---|---|---|
| Kang et al. 2021, Nat Commun (Symphony) | doi:10.1038/s41467-021-25957-x | Read |
| Lotfollahi et al. 2022, Nat Biotechnol (scArches) | doi:10.1038/s41587-021-01001-7 | Read |
| Sikkema et al. 2023, Nat Med | doi:10.1038/s41591-023-02327-2 | Read |
| Luecken et al. 2022, Nat Methods | doi:10.1038/s41592-021-01336-8 | Read |
| Antonsson & Melsted 2025, Genome Res | doi:10.1101/gr.279886.124 | Abstract |

**Expression profiles**

| Source | Identifier | Read |
|---|---|---|
| Crow et al. 2018, Nat Commun (MetaNeighbor) | doi:10.1038/s41467-018-03282-0 | Read |
| Allen Institute, MapMyCells algorithms | portal.brain-map.org/atlases-and-data/bkp/mapmycells/algorithms | Read |
| Squair et al. 2021, Nat Commun | doi:10.1038/s41467-021-25960-2 | Read (abstract and summary passages) |
| Murphy & Skene 2022, Nat Commun | doi:10.1038/s41467-022-35519-4 | Read |
| Skinnider et al. 2019, Nat Methods | doi:10.1038/s41592-019-0372-4 | Abstract |
| Lovell et al. 2015, PLoS Comput Biol | doi:10.1371/journal.pcbi.1004075 | Abstract |
| Gerard 2020, BMC Bioinformatics | doi:10.1186/s12859-020-3450-9 | Abstract |
| Plaisier et al. 2010, Nucleic Acids Res | doi:10.1093/nar/gkq636 | Read (abstract and introduction) |

**Uncertainty, single-case inference and study design**

| Source | Identifier | Read |
|---|---|---|
| Higgins, Thompson & Spiegelhalter 2009, J R Stat Soc A | doi:10.1111/j.1467-985X.2008.00552.x | Read |
| Partlett & Riley 2017, Stat Med | doi:10.1002/sim.7140 | Read (abstract and conclusions; coverage tables not examined) |
| Nagashima, Noma & Furukawa 2019, Stat Methods Med Res | doi:10.1177/0962280218773520 | Abstract |
| Bender et al. 2018, Res Synth Methods | doi:10.1002/jrsm.1297 | Read |
| Crawford & Howell 1998, Clin Neuropsychol | doi:10.1076/clin.12.4.482.7241 | Not opened |
| Crawford, Garthwaite & Howell 2009, Neuropsychologia | doi:10.1016/j.neuropsychologia.2009.04.011 | Abstract |
| Howell, "Single-case methodology in neuropsychology" | uvm.edu/~statdhtx/StatPages (Special Topics) | Read |
| Abadie, Diamond & Hainmueller 2010, J Am Stat Assoc | doi:10.1198/jasa.2009.ap08746 | Read (NBER working paper 12831) |
| Conley & Taber 2011, Rev Econ Stat | doi:10.1162/REST_a_00049 | Read (NBER technical working paper 312, abstract and introduction) |
| Lakens 2017, Soc Psychol Personal Sci | doi:10.1177/1948550617697177 | Read |
| Lipsitch, Tchetgen Tchetgen & Cohen 2010, Epidemiology | doi:10.1097/EDE.0b013e3181d61eeb | Read (abstract and worked examples) |
| Lawlor, Tilling & Davey Smith 2016, Int J Epidemiol | doi:10.1093/ije/dyw314 | Abstract |
| Hanley & Lippman-Hand 1983, JAMA | doi:10.1001/jama.1983.03330370053031 | Not opened |

**Set overlap**

| Source | Identifier | Read |
|---|---|---|
| Gotelli, Chao & Colwell 2024, Encyclopedia of Biodiversity, 3rd edn | doi:10.1016/B978-0-12-822562-2.00104-3 | Read |
| Chao et al. 2006, Biometrics | doi:10.1111/j.1541-0420.2005.00489.x | Abstract |

Sources I looked for and do not rely on: Siletti et al. 2023 (Science; from the preprint I could confirm only that NeuN-positive and NeuN-negative nuclei were sorted separately and pooled); Chao et al. 2005 and Gotelli & Colwell 2001 (both Ecology Letters), not opened, replaced by the two sources above; Schuirmann 1987, the original paper on two one-sided tests, not opened, replaced by Lakens 2017.
