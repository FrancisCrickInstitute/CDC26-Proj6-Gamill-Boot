# R2: how to test a sorted dataset for cells that should not be there

Research report for the negative sort test (purity). Written 2026-11-13 from web research and the project repository. NEMO was unreachable, so nothing here was checked against the data on the cluster; the facts I would have checked are listed in section 9.

How to read the citations: every source is listed in section 10 with its DOI or URL and how much of it I read. "Read" means I opened the full text and read the passages I rely on. "Abstract only" and "not opened" are marked as such in the text wherever a claim rests on them.

## 1. Summary

The literature contains no published method for auditing the purity of a sorted single-cell dataset. What exists is (a) the practice of the papers that made such datasets, which is cluster-level marker inspection, (b) a mature statistical literature on estimating a rare prevalence with an imperfect test, from serology, and (c) a survey-statistics literature on intervals for a rare proportion under clustering. The design below is assembled from those three. Nobody has validated it end to end, so it has to be calibrated on our own data before its numbers are quoted.

The recommended design in one paragraph: label every cell blind with per-cell (unsmoothed) calls from the three classifiers; then, in a separate unblinded scoring step with rules fixed in advance, put every cell called off-target into one of four evidence classes using canonical marker genes and quality metrics (confirmed off-target single nucleus, hybrid of on-target and off-target, unsupported classifier call, unresolved); report the contamination as a lower and an upper bound built from those classes; put a donor-clustered Korn-Graubard interval on each; measure the classifier's false-positive floor and the pipeline's detection limit on blank and spiked sets built from unsorted nuclei of the same study; and call a population "detected" only when its confirmed count clears that floor, a minimum count and a minimum number of donors.

The three places where the evidence is weakest are the transfer of classifier error rates from unsorted to sorted material, the behaviour of any interval when contamination sits in one or two donors, and the numerical thresholds in the detection rule. Each is discussed where it arises and again in section 8.

## 2. What the test estimates

Four things in the brief's framing need to be settled first, because they change what is computed.

**The target is defined by the sort logic, and for several of our datasets it is a complement.** A positive selection (NeuN-positive nuclei, CD11B+CD45+ cells) has a target population. A depletion does not. GSE268599 and GSE327289 were made by removing NeuN-positive and OLIG2-positive nuclei (Serrano-Pozo 2024; Estrella 2026, repository `paper.md`). The same strategy in Gerrits 2021 produced a fraction that was about 40% microglia and 30% astrocytes, with endothelial cells, border macrophages, lymphocytes, mural cells and fibroblasts among the rest. Microglia in an "astrocyte-enriched" dataset of this kind are on-target. The off-target populations are the ones the sort was meant to remove: neurons and oligodendrocyte-lineage cells. If the target is written as "astrocytes", the test will report a contamination of half or more and it will be wrong. The answer key must therefore record, for each dataset, the set of Cell Ontology classes the gate was meant to admit, and the scoring step must use that set.

**There are two different quantities called "the contamination fraction", and they have different uncertainty.**

- *Dataset purity*: of the barcodes in this deposit, what fraction are off-target? The deposit is a fixed, fully observed set. There is no sampling error. The only uncertainty is whether each cell was classified correctly. A confidence interval built from donors does not describe this uncertainty at all.
- *Protocol purity*: if this protocol were run on another donor, what off-target fraction would be expected? Here donors are a sample and a donor-clustered interval is the right tool. Korn and Graubard (1998) make the same distinction and state that their interval targets this "superpopulation" quantity and not the finite-population proportion.

The team's question (can these labelled cells be trusted for differential expression?) is about dataset purity. A statement about what a sort lets through in general is about protocol purity. The report should give both, labelled, and should not present a donor interval as the uncertainty of the first.

**A doublet is not simply a false alarm.** A neuron-oligodendrocyte doublet in a NeuN-sorted library can only exist if an oligodendrocyte nucleus was in the sorted suspension, so it is evidence of sort impurity, counted differently. With an off-target fraction p among loaded nuclei and a multiplet rate d, on/off doublets are about 2dp of barcodes against (1 − d)p off-target single nuclei: a ratio of roughly 2d, so 4% to 10% for multiplet rates of 2% to 5% (the GSE263468 authors report 1.7% to 2.9% detected doublets in their 10x libraries and an expected 5% for Drop-seq). Doublets can inflate an off-target population modestly; they cannot create one. The report should therefore count "barcodes that are off-target single nuclei" and "barcodes that contain an off-target nucleus" separately. Ambient RNA is a different case: off-target transcripts in an on-target barcode show that off-target material was in the suspension, not that an off-target nucleus was sorted, so a label flipped by ambient RNA is a genuine false alarm.

**What is tested is the deposit, which may already have been cleaned.** For GSE263468 the authors removed empty droplets, three doublet clusters totalling 17,442 nuclei, and nuclei above 5% mitochondrial reads before depositing 424,528 nuclei (repository `paper.md`, Methods). Blind typing of that object measures what survived the authors' cleaning. It is a lower bound on what the sort let through, and the report has to say so per dataset.

**Hard parts the brief did not list.** Each is dealt with in the step named.

- Cluster-smoothed labels hide scattered contaminants and relabel small mixed clusters (step 2).
- Quality filters tuned on neurons remove glia preferentially (step 1).
- The classifiers abstain in three different ways, and one cannot abstain at all (step 2).
- The confidence value is calibrated on clean reference cells and, for Azimuth, describes the finest label, not the broad class the test uses (step 2).
- The classifiers share training data, so their agreement is not independent evidence (step 7).
- Blind labelling and unblinded scoring have to be separate stages with the rules fixed in between, or the thresholds will be tuned to the answer (step 0).
- Off-target nuclei that get through a gate are a selected subset, so error rates measured on ordinary nuclei of that type may not apply to them (section 6, alternative 2; section 8, item 7).
- A study can mix chemistries, and classifier error differs between them (section 7).

## 3. Recommended design

Each step gives what is done, why, and the source. Steps 0 to 3 are blind. Steps 4 to 8 use the sealed answer key and must be run only after the outputs of steps 1 to 3 are frozen.

### Step 0. Fix every rule before any sorted dataset is scored

Record in the spec, before looking at results: the target set for each dataset; the broad classes used (neuron, astrocyte, oligodendrocyte, oligodendrocyte precursor, microglia and other myeloid, lymphoid, endothelial, mural, fibroblast); the marker panels; the confidence thresholds; the detection thresholds. *Why:* every threshold below moves the headline number, and with a handful of datasets there is no protection against choosing thresholds that give a preferred answer. This is ordinary practice for diagnostic-accuracy work and I cite no single source for it.

### Step 1. Start from the least-filtered counts and keep libraries separate

Use the least-processed count matrix the deposit offers, keep library and donor identifiers, and record what cleaning the deposit has already had. Compute everything on two denominators: all deposited barcodes, and barcodes passing our quality control. *Why:* glial nuclei carry fewer transcripts than neuronal nuclei (Caglayan 2022, citing earlier work), so quality thresholds tuned on a neuron-rich library remove glia preferentially and make a neuron sort look cleaner than it is. This is my inference from that fact; I found no paper that measures the effect.

### Step 2. Blind per-cell labels from each classifier, with no cluster smoothing

Take per-cell calls and each tool's own confidence measure. Do not use cluster-majority labels for this test.

- *Why per-cell:* CellTypist's majority voting replaces each cell's call with the majority call of its over-cluster (CellTypist README), and the custom pipeline's `cell_type_auto` is a cluster majority. A few oligodendrocytes scattered through neuron clusters disappear under such smoothing, and a small mixed cluster is relabelled wholesale. Either way the false-positive behaviour of the classifier, which the test needs to measure, is destroyed.
- *Why record how each tool abstains:* the three tools differ. Pan-human Azimuth has a trained "Unassigned" class (about 145,000 empty-droplet and simulated ambient profiles were included as negatives) and a "blank" output that lets it stop at a coarser level (Sarkar 2026). MapMyCells cannot abstain: its authors write that "every cell must be assigned to a cell type in the taxonomy" and point to its average-correlation metric as the signal for out-of-reference cells (Daniel 2026). CellTypist forces the best match by default and returns "Unassigned" only in probability-match mode, default cutoff 0.5 (README).
- *Why not trust the confidence value as a probability:* Azimuth's confidence is temperature-scaled on a held-out part of its own training corpus, from which cells with annotation confidence below 0.75 had been removed (Sarkar 2026). That is calibration on clean, in-distribution cells. A large benchmark found post-hoc calibration of this kind degrades under dataset shift (Ovadia 2019, abstract only), and the single-cell benchmark of 22 classifiers concluded that "the implementation of this rejection option remains challenging" (Abdelaal 2019). The Azimuth preprint does not mention doublets, so hybrid profiles are outside what it was trained and calibrated on. The tutorial also shows the confidence returned is for the finest label assigned, not for the broad class, which is the level this test works at; whether per-level confidences can be exported needs checking.
- Map every label to a broad class through the Cell Ontology, reusing the concordance skill's anchors. *Why broad class:* this is where reference classifiers are most accurate. MapMyCells reports macro-F1 of 0.90 to 0.99 at the top levels of its taxonomies (Daniel 2026; measured by mapping the data each taxonomy was built from back onto it, so an optimistic figure), and Abdelaal 2019 found all classifiers above 0.99 median F1 on a three-class brain task (mouse, within-dataset cross-validation, so an optimistic figure).

### Step 3. Label-free evidence for every cell

Compute, without using any label: total counts, genes detected, mitochondrial fraction; a doublet score per library; and, for each broad class, the fraction of the cell's counts that fall on a fixed panel of canonical markers. Panels should be taken from the marker lists the source papers themselves used (for example SNAP25, SYT1, RBFOX3, SLC17A7, GAD1 for neurons; PLP1, MOG, MOBP for oligodendrocytes; AQP4, GFAP, ALDH1L1 for astrocytes; CSF1R, CX3CR1, P2RY12 for microglia; CLDN5 for endothelium), and fixed in step 0.

- *Why markers at all:* they are the one line of evidence that does not come from a reference atlas. They are also what the field uses: Hodge 2019 removed clusters that "were NeuN+ but did not express the pan-neuronal marker SNAP25"; Nguyen 2020 identified microglia subclusters enriched for oligodendrocyte, astrocyte and excitatory-neuron markers and treated them as contaminated; Alsema 2020 checked sorted microglia for RBFOX3, MOG, GFAP, CCR2 and HBA1.
- *Why a doublet score is recorded but not used as a filter:* the best detector in the standard benchmark reached a mean area under the precision-recall curve of 0.537 on 16 real datasets (Xi and Li 2021). Detectors work by simulating doublets from random pairs of cells; in a library that is 98% on-target, 96% of random pairs are on-target with on-target, so the simulated set contains few of the hybrids that matter here. Published sorted datasets show the consequence: Serrano-Pozo 2024 found astrocyte subclusters carrying neuronal and microglial genes that "were considered hybrids or doublets (although their estimated doublet score was very low)", and Olah 2020 found a cluster expressing myeloid markers with GFAP, MBP and SNAP25 that "could consist of cell doublets, but we cannot unambiguously call them as such based on numbers of genes or UMIs". Removing called doublets before counting would also discard barcodes that are evidence of an off-target nucleus (section 2). scDblFinder's option to simulate doublets between clusters instead of at random (Germain 2021) is the better setting for an enriched library.
- *Why no ambient-RNA correction before labelling:* the tools that work best need the empty droplets, which most deposits do not include. More importantly, the one benchmark with a genotype-based ground truth found that "classification using an external reference is rather robust. Even with high levels of background noise, background removal improves classification only for a handful of cells" (Janssen 2023; mouse kidney, background 3% to 35% of counts per cell). One study in another tissue is thin support, so step 5 tests it directly.

### Step 4. Give every cell exactly one status

After unblinding, each cell called on-target by the primary classifier is "on-target". Each cell called off-target goes into one of four classes. Every cell that the classifier would not place (Unassigned, blank at the broad level, below the confidence threshold, or the classifiers disagree at broad-class level) is "unresolved". The statuses must sum to the deposit's total, as in the concordance skill.

| Status | Rule | What it is taken to be |
|---|---|---|
| Confirmed off-target single nucleus | Off-target marker fraction in the range seen in genuine cells of that class; on-target marker fraction no higher than ambient would give; counts and genes typical of that class | A real off-target cell |
| Hybrid | Off-target and on-target marker fractions both in the range of genuine cells; usually high total counts | Doublet, or an off-target nucleus stuck to on-target material |
| Unsupported call | Off-target label but off-target markers at background and on-target markers present | Classifier false positive |
| Unresolved | No confident broad-class call, or very low counts with no marker support for any class | Low-quality nucleus, or a state outside the reference |

"The range seen in genuine cells" needs a reference distribution. Where the same study has unsorted nuclei from the same protocol, take it from there. GSE263468 has 165,074 "All nuclei" from the same donors and tissue samples, and those were also passed through the sorter (gated on Hoechst alone), so they show what an oligodendrocyte nucleus looks like in this preparation, including the neuronal ambient RNA it carries. That last point matters. Caglayan 2022 showed that ambient RNA in cortical nuclei preparations is predominantly neuronal and that in one mouse dataset more than 75% of oligodendrocyte nuclei contained reads from three neuronal markers that in-situ hybridisation showed they do not express. A rule requiring neuronal markers to be absent would therefore reject real glia. The threshold has to be "no higher than in genuine glia from the same preparation". The same paper implies the reverse direction is the minor one in grey matter: in a neuron-rich library the ambient pool is neuronal, so a neuron mislabelled because of ambient oligodendrocyte RNA should be uncommon. In a neuron-depleted library the ambient pool is glial and the argument reverses.

Where a study has no unsorted fraction, reference distributions have to come from another study, and the status is correspondingly less secure. Say so in the output.

Cells outside the reference are handled by this table and never dropped: they are counted as unresolved, reported with their own interval, clustered among themselves, and described by their top differentially expressed genes against the on-target cells so that a reader can see whether they are debris, a known cell type the classifier missed, or a state such as the dissociation-induced microglial signature (Marsh 2022, abstract and introduction read).

### Step 5. Measure the false-positive floor and the detection limit on our own data

Borrow the vocabulary of assay validation (Armbruster and Pry 2008): the limit of blank is the highest apparent signal expected from samples containing none of the analyte, and the limit of detection is the lowest true level reliably distinguished from it.

Build semi-synthetic libraries from unsorted nuclei of the same study, per donor:

1. *Blanks.* On-target nuclei only, assembled two ways: by the authors' label alone, and by the strict agreement of the authors' label, all classifiers and markers. Run steps 2 to 4. The fraction ending as "unsupported call" is the classifier's false-positive rate for each off-target class; the fraction ending as "confirmed" is the false-positive rate of the whole procedure. The two constructions bracket the truth: the first counts the authors' labelling errors as classifier errors, the second removes exactly the difficult cells and is optimistic.
2. *Spike-ins.* Blanks plus known numbers of off-target nuclei at 0.1%, 0.5%, 1%, 2% and 5%. The recovered fraction is the sensitivity of the whole procedure.
3. *Artefacts.* Synthetic on/off doublets (summed counts); and on-target nuclei with off-target counts added at 5%, 15% and 35% of their total, the range Janssen 2023 measured for background. Record what label and what status each receives.

*Why this and not error rates read from a confusion matrix on unsorted data:* see alternatives 2 and 3 in section 6. In short, at low prevalence the estimate is governed by the specificity, specificity differs between settings, and a blank run measures it in the setting that matters.

### Step 6. Estimates and their intervals

For each off-target class and for all off-target classes together, report per dataset:

- **Lower bound**: confirmed off-target single nuclei ÷ all barcodes.
- **Upper bound**: (confirmed + hybrid + unresolved cells that are not marker-supported on-target) ÷ all barcodes.
- The unsupported calls and the unresolved fraction, separately.
- The same for each classifier, so the spread across classifiers is visible.

This pair of bounds is the honest statement of dataset purity. It does not depend on donors.

For protocol purity, put a donor-clustered interval on each bound. The concordance skill's design carries over with two changes.

*What carries over.* The donor is the unit: cells from one individual are pseudoreplicates (Zimmerman 2021; Squair 2021, abstracts and introductions read), and here each library is additionally one run of the sorter. The fraction is a ratio estimator over donors, x = Σxᵢ confirmed cells over n = Σnᵢ cells, with variance from the donor-level residuals. The Wald interval must not be used: Franco 2019 conclude it "should not be used", and it under-covers badly for small proportions.

*Change 1: near zero, lead with the Korn-Graubard interval.* Korn and Graubard 1998 is the paper written for exactly this case, "proportions with small expected number of positive counts" under cluster sampling. Their interval is Clopper-Pearson computed on a degrees-of-freedom-adjusted effective sample size, n\* = p̂(1 − p̂)/var(p̂), multiplied by the squared ratio of the t quantile on n − 1 to the t quantile on (donors − 1), truncated at n, with effective count p̂ times that. In their simulations (32 clusters, proportions down to 0.0025, eight expected positives) it held its nominal level where the Wald and logit intervals did not, and with only 8 clusters it stayed valid where the Poisson interval, its closest competitor, did not. One of their tables is a warning for us: with unequal cluster sizes and strong between-cluster variation, every method they tried, theirs included, missed more often than nominal. Our libraries are unequal in size. Report the Wilson interval on the same effective sample size beside it for continuity with the concordance skill. Franco 2019 found Wilson and Jeffreys shorter and closer to nominal on average, and Clopper-Pearson "much longer", to be used "if conservative coverage is paramount". For a decision about whether a contaminant exists, conservative is the right side to err on, so any protocol-level claim in step 7 should rest on the Korn-Graubard bound.

*Change 2: this family of intervals fails in the two situations the brief asks about, and the report must switch to donor-level statements there.*

- *Zero observed.* With no positives the variance estimate is zero and the effective sample size is undefined. Korn and Graubard set it to n, which gives the ordinary binomial bound, and then show in their own discussion that this can under-cover seriously: if 10% of clusters are entirely positive and ten clusters are sampled, no positives are seen 35% of the time and the upper limit is then far below the truth. Franco 2019 simply excluded zero-variance samples from their simulations. The defensible statement with zero confirmed cells in D donors is at donor level: the one-sided 95% upper bound on the fraction of donors (sorts) that would show the contaminant is 1 − 0.05^(1/D), which is 18% for 15 donors, 17% for 16, 14% for 20 and 6% for 46. The cell-level binomial bound may be shown, labelled as assuming contamination is spread evenly across donors.
- *Present in few donors.* Sort failures are plausibly all-or-nothing by library, which is the Korn-Graubard counterexample. Franco 2019 found every interval under-covers when the effective expected number of positives is small. When most of the confirmed cells come from one or two donors, the pooled fraction and its interval describe those donors, not the protocol. Report instead the per-donor fractions (median, range), the number of donors above a stated fraction with an exact binomial interval on D, and the pooled estimate with each donor left out in turn. State a concentration measure (share of confirmed cells contributed by the top donor) and fix in step 0 the value above which the pooled interval is suppressed.

*Misclassification.* The bounds already carry it for dataset purity. As a sensitivity analysis, where blanks and spike-ins exist, correct the apparent fraction with the Rogan-Gladen formula, π = (q − f)/(s − f), with q the apparent fraction, f the false-positive rate and s the sensitivity, and interval it with the melding method of Bayer, Fay and Graubard 2023 (R package `asht`). Their "WprevSeSp Binomial" variant is built on the Korn-Graubard interval for the apparent prevalence and confidence distributions for f and s from control samples, which is our structure. Two cautions from that paper: ignoring an imperfect assay gave "approximately 0% coverage" in their low-prevalence simulations whenever specificity was below 1, and they did not study multistage cluster designs, so its coverage for our case is unproven. The effective number of control cells must also be computed at donor level, not taken as the raw count.

*Where there is an unsorted fraction from the same donors*, also report the per-donor ratio of off-target fraction in sorted to unsorted material, with a t interval on its logarithm across donors. It answers "how much did the sort deplete" within donor. A classifier sensitivity common to both fractions cancels in the ratio. A false-positive floor does not, so the ratio is pulled towards 1 when the sorted fraction is close to that floor, and it should be read beside the blank runs.

### Step 7. What counts as detected

I found no published, justified rule for declaring a contaminating population present in single-cell data. Papers use judgement at cluster level. The rule below is assembled from adjacent practice and every number in it is a convention that step 5 should replace with a measured value.

A population is **detected** in a dataset when all of the following hold:

1. The confirmed fraction exceeds the limit of blank from step 5 (the procedure's false-positive floor across blank donors).
2. At least 30 confirmed cells. The nearest precedent is rare-event flow cytometry: the myeloma residual-disease consensus sets the detection limit at 0.001% of 3 million cells and the quantification limit at 0.001% of 5 million, which is 30 and 50 events (Arroz 2016, abstract only; the event counts are my arithmetic). The reasoning is Poisson: 30 events have a coefficient of variation of 18%, 50 of 14%. Hodge 2019 used 16 nuclei as the number needed to discriminate two closely related neuron types. Report a fraction as a number only above 50 confirmed cells; between 30 and 50 say "detected, not quantified".
3. The confirmed cells are distinguishable as a group: clustered with the unresolved and hybrid cells, they separate from on-target cells and their differential expression against on-target cells returns the canonical markers of the class.
4. The primary classifier and at least one other agree at broad-class level for the majority of the confirmed cells.

Then qualify it by donors: "in k of D donors". Presence in a single donor is still a true finding about the dataset (one failed sort contaminates the deposit); it is not evidence about the protocol. I suggest "reproducible across donors" for three or more, with no source beyond the general requirement for replication. A protocol-level claim ("this sort admits this population") needs more: the lower Korn-Graubard limit of the confirmed fraction must exceed the limit of blank, and the pooled interval must not have been suppressed for donor concentration (step 6).

On criterion 4: popV showed that agreement among classifiers tracks accuracy, with more than 90% exact matches at six or more of eight methods agreeing and under 50% at three or fewer (Ergen 2024). But popV's eight methods share one reference, and ours overlap too: Azimuth's brain labels derive from the Human Brain Cell Atlas, its corpus includes 123 CELLxGENE datasets, and MapMyCells uses Allen taxonomies. Agreement between them is weaker evidence than agreement between independent tests, which is why criterion 3 stands separately. It also has to be checked that no study under test is in a classifier's training data.

When a population is not detected, report the upper bound and the detection limit, never "absent".

### Step 8. Positive controls and sensitivity analyses

Run the whole procedure on material where the answer is known (section 5), and report how the headline moves under: each classifier in turn; confidence threshold halved and doubled in its distance from 1; marker thresholds loosened and tightened; our quality filter on and off.

## 4. Why this ordering of evidence

The design rests on one judgement: at contamination levels of a few percent, a classifier's label is a screening test, and a screening test at low prevalence produces mostly false positives unless its specificity is very high. Gelman and Carpenter 2020 work through the case of 50 positives in 3,330 tests, where a specificity estimated from 401 known negatives left the data "consistent with prevalences as low as 0% and as high as 2%". Our analogue: an apparent 2% oligodendrocytes with sensitivity 0.95 corresponds to a true 1.6% if specificity is 0.995, 1.1% if 0.990, 0.5% if 0.985 and zero if 0.980. Pinning specificity to ±0.2 percentage points needs on the order of 9,500 effectively independent known-negative cells, and it must hold in the sorted library, not merely on average. The marker classes in step 4 sidestep this by asking, for each positive call, whether independent evidence supports it, and the blanks in step 5 measure specificity where it is used.

## 5. What the sorts are known to let through

These tell us what a correct method should find. Purity figures for antibody-based nuclear sorting were hard to find in primary sources; where I give no number, I found none.

| Sort | What the literature says it admits or misses | Source |
|---|---|---|
| NeuN-positive nuclei | The authors of GSE263468 kept 62,304 non-neuronal nuclei in the deposit (oligodendrocytes 36,589; astrocytes 14,691; precursors 5,770; microglia 5,071; vascular 183) alongside 362,224 neurons. How these split between the NeuN-positive (259,454) and all-nuclei (165,074) fractions is in the per-cell sidecar and could not be read today. Arithmetic alone says at least 102,770 neurons, 62% of the all-nuclei fraction, came from unsorted material | Repository `paper.md`; `nemo-facts.md` |
| | NeuN-positive nuclei that lack neuronal transcripts occur often enough that Hodge 2019 had a rule to remove such clusters; no count given in the text | Hodge 2019 |
| | Neurons that NeuN does not label: Cajal-Retzius cells of the neocortex, Purkinje cells, inferior olive neurons, retinal inner nuclear layer, γ-motor neurons, sympathetic ganglion cells; substantia nigra disputed. Immunoreactivity also falls after injury and depends on phosphorylation. Relevant to the positive test | Gusel'nikova 2015 |
| | The antibody labels cultured astrocytes, though not astrocytes in tissue sections | Darlington 2008 (abstract only) |
| | Sorting clears cytoplasmic ambient RNA; what remains is nuclear and mostly neuronal | Caglayan 2022 |
| NeuN/OLIG2 depletion | Yields a mixture: about 40% microglia, 30% astrocytes, then endothelial, border macrophages, lymphocytes, mural cells, fibroblasts, one unidentified cluster. The types itemised in the text account for 369,615 of 482,472 nuclei; I could not see the rest (supplementary table) | Gerrits 2021 |
| | Authors report "low numbers of neuronal and oligodendroglial nuclei" (figure, no count in text) and two small hybrid astrocyte subclusters with neuronal and microglial genes | Serrano-Pozo 2024 |
| LHX2-positive, NeuN-negative | Enriches astrocytes, depletes neurons, and keeps oligodendrocytes at their usual numbers: an "astrocyte sort" that contains oligodendrocytes by design. SOX9 sorting failed, attributed to antibody non-specificity | Sadick 2022 |
| CD11B+CD45+ live cells | 99.25% of 16,242 cells in myeloid clusters. The remainder: a T-cell cluster, a B-cell cluster, 15 probable erythrocytes, and a hybrid cluster with GFAP, MBP and SNAP25. One myeloid cluster is not microglia | Olah 2020 |
| | Enzymatic dissociation induces an artefactual expression state, strongest in microglia, that a reference built from nuclei may not contain | Marsh 2022 |
| MAP2-positive somas | MAP2 separates neuronal somas from non-neuronal cells and bare nuclei. A keyword search of the main text found no purity figure and no mention of removed glial clusters | Otero-Garcia 2022 |

The strongest positive control available to us is internal: the all-nuclei fraction of GSE263468, same donors, same protocol, same sorter. The method must find a large glial fraction there (at most 38%, the figure if every non-neuronal nucleus in the deposit came from it) and a much smaller one in the NeuN-positive fraction, with oligodendrocytes the largest off-target class in both.

## 6. Alternatives considered

| # | Alternative | Why ranked lower |
|---|---|---|
| 1 | Classifier's off-target fraction with a cell-level binomial interval | Ignores misclassification and clustering. Bayer 2023 report near-zero coverage when an imperfect test is treated as perfect at low prevalence |
| 2 | Rogan-Gladen correction as the primary estimate, with sensitivity and specificity from unsorted data where labels are trusted (the brief's proposal) | Three problems. The estimate is dominated by specificity when prevalence is near the false-positive rate, and goes negative below it (Gelman and Carpenter 2020). Error rates are not constants: across 23 meta-analyses, sensitivity and specificity shifted by up to 40 percentage points with prevalence, through differences in case mix (Leeflang 2013, abstract only), and off-target nuclei that pass a NeuN gate are by construction not typical glia. And the "trusted" labels are themselves cluster-and-marker labels, so their errors are counted as the classifier's. Kept as a sensitivity analysis in step 6 |
| 3 | The multi-class version: invert the confusion matrix (black-box shift estimation) | Requires that the expression profile of each class is the same in calibration and target data, with only class proportions changing (Lipton 2018, abstract only). Same objection as 2. Unstable for rare classes |
| 4 | Full Bayesian hierarchical model: donor-level prevalence, error rates varying by study | The most coherent single model, and Gelman and Carpenter's recommendation for this problem. Ranked second because the answer "depends strongly on the priors" for between-study variation (their words) when there are few calibration studies, and it is hard to audit inside a pipeline. Worth fitting for GSE263468 as a cross-check |
| 5 | Latent-class analysis with no gold standard (Hui and Walter 1980, abstract only): two or three classifiers, sorted and unsorted populations | Needs the classifiers' errors to be independent given the truth and constant across populations. Ours share input and training data, and doublets fool all of them together |
| 6 | Audit a random sample of cells by hand and combine with classifier output (prediction-powered inference, Angelopoulos 2023, abstract only) | Assumption-light and attractive, but the "gold" label would be marker review of the same data, and the reviewer cannot be blind to the sort. Useful as a validation of step 4 on a few hundred cells |
| 7 | Unsupervised clustering and marker annotation only (what dataset authors do) | Works at cluster level, so scattered contaminants are invisible, and it needs judgement that an automated blind step cannot supply. Kept as detection criterion 3 |
| 8 | Remove doublets and correct ambient RNA first, then count | Discards barcodes that are evidence of contamination; detectors are weak in enriched libraries; correction tools need data we mostly lack (step 3) |
| 9 | Conformal prediction sets around each label | Guarantees hold only if query and calibration cells are exchangeable; the authors of the single-cell method state that novel populations break the guarantee (López-De-Castro 2025). Sorted libraries are not exchangeable with a reference |

## 7. Failure modes and how the design detects each

| Failure | Effect on the answer | How it shows |
|---|---|---|
| Classifier false positives | Contamination overstated | "Unsupported call" class; blank runs in step 5 |
| On/off doublets called off-target | Off-target single nuclei overstated (by a factor near twice the multiplet rate at most) | "Hybrid" class; synthetic doublets in step 5 show how they are labelled |
| On/off doublets called on-target | Barcodes containing an off-target nucleus understated | Synthetic doublets in step 5; on-target cells with high off-target marker fraction can be counted |
| Ambient RNA flips a label | Either direction | Ambient-loaded cells in step 5; expected to be rare (Janssen 2023) |
| Ambient RNA makes real glia look like hybrids | Confirmed count understated | Thresholds taken from genuine glia of the same preparation; visible as a large hybrid class with low total counts |
| Low-quality nuclei given arbitrary labels | Either direction | "Unresolved" class; results on both denominators |
| State outside the reference forced into a class | Either direction | MapMyCells average correlation, Azimuth Unassigned or shallow depth, classifier disagreement; unresolved cells clustered and described |
| Cluster smoothing hides scattered cells | Contamination understated | Prevented by step 2; compare smoothed and unsmoothed totals as a check |
| Our quality filter removes glia preferentially | Contamination understated | Two denominators |
| Authors already cleaned the deposit | Sort contamination understated | Cannot be detected from the data; recorded per dataset from the inventory |
| Target set mis-specified for a depletion sort | Contamination grossly overstated | Target set written from the gate logic in the answer key |
| Contamination confined to one donor | Pooled interval misleading | Concentration measure; donor-level reporting |
| Reference includes the study under test | Agreement and confidence inflated | Check training corpora; flag |
| Different chemistries within a study | Error rates differ by library | Stratify by chemistry (GSE263468 mixes Drop-seq and two 10x versions) |

## 8. What remains unproven

These need a simulation or a control run before any real number is quoted. All can be done on the donor-by-status count table or on the semi-synthetic libraries of step 5.

1. **Interval coverage near zero.** Extend the concordance skill's simulation to true fractions of 0.1% to 5%, with 8, 15, 20 and 46 donors, unequal library sizes, and contamination concentrated in one, two or a quarter of donors. Report coverage and width for Korn-Graubard, Wilson and the donor-level fallbacks, and the concentration value at which the pooled interval stops covering. No paper covers this regime with so few clusters.
2. **Coverage of the melded interval under clustering.** Bayer 2023 did not study cluster designs.
3. **How each classifier labels doublets and ambient-loaded cells, and with what confidence.** I found no published measurement for any of the three tools.
4. **Whether false-positive rates transfer between studies and chemistries.** Measure the between-donor and between-study spread on blanks. If the spread is comparable to the contamination being estimated, only the bounds can be reported.
5. **The detection limit.** From spike-ins, per dataset. It replaces the 30-cell convention.
6. **Whether marker thresholds separate confirmed from hybrid cells at the ambient level of each preparation.** Checked on spike-ins and synthetic doublets.
7. **Whether off-target nuclei in a sorted library resemble those in unsorted material.** This is the assumption nothing above can test from expression data alone. Compare the confirmed off-target cells' profiles with the same class in the unsorted fraction; a systematic difference is itself a finding.

## 9. Facts about our data I could not check today

- The split of the authors' own non-neuronal labels between the NeuN-positive and all-nuclei fractions of GSE263468 (in `author_labels_sidecar.csv.gz`). It gives the authors' implied contamination and is the first number the test should be compared with.
- Whether the Azimuth run applied the confidence calibration step and saved per-level confidences or only the final-level value.
- The MapMyCells `bootstrap_factor` teammates used. A developer post on the Allen forum (seen as a search extract, not opened) says that at 0.9 nearly every cell scores above 0.9 whether or not it is correct.
- Which CellTypist model was used and whether majority voting was on.
- Which deposits include unfiltered matrices with empty droplets.

## 10. Sources

Read (full text opened; the passages relied on were read):

- Korn EL, Graubard BI (1998). Confidence intervals for proportions with small expected number of positive counts estimated from survey data. *Survey Methodology* 24(2):193-201. https://www150.statcan.gc.ca/n1/pub/12-001-x/1998002/article/4356-eng.pdf. Read in full.
- Franco C, Little RJA, Louis TA, Slud EV (2019). *J Surv Stat Methodol* 7:334-364. doi:10.1093/jssam/smy019. Introduction, interval definitions, results 5.1, conclusions.
- Bayer DM, Fay MP, Graubard BI (2023). *Stat Med* 42:1822-1867. doi:10.1002/sim.9701. Main text.
- Gelman A, Carpenter B (2020). *J R Stat Soc C* 69:1269-1283. doi:10.1111/rssc.12435. Sections 2, 3, 6, 7.
- Caglayan E, Liu Y, Konopka G (2022). *Neuron* 110:4043-4056. doi:10.1016/j.neuron.2022.09.010. Main text.
- Janssen P et al. (2023). *Genome Biol*. doi:10.1186/s13059-023-02978-x. Abstract, method comparison, classification results, discussion.
- Xi NM, Li JJ (2021). *Cell Syst*. doi:10.1016/j.cels.2020.11.008. Summary and results.
- Germain PL et al. (2021). *F1000Research*. doi:10.12688/f1000research.73600.2. Introduction and method overview.
- Abdelaal T et al. (2019). *Genome Biol*. doi:10.1186/s13059-019-1795-z. Brain results and rejection experiments.
- Ergen C et al. (2024). *Nat Genet*. doi:10.1038/s41588-024-01993-3. Consensus-score results.
- Sarkar S et al. (2026). Organism-scale annotation with Pan-human Azimuth. bioRxiv. doi:10.64898/2026.07.16.738997. Preprint, not peer reviewed. Main text and methods; also the `panhumanpy` README (github.com/satijalab/panhumanpy) and tutorial (satijalab.org/pan_human_azimuth/python/tutorial_panhumanpy).
- Daniel SF et al. (2026). MapMyCells. bioRxiv. doi:10.64898/2026.03.06.710160. Preprint. Section 2.2 and quality-metric methods.
- CellTypist README, github.com/Teichlab/celltypist. Sections on prediction modes and majority voting.
- Hodge RD et al. (2019). *Nature*. doi:10.1038/s41586-019-1506-7. Sorting and quality-control methods.
- Gerrits E et al. (2021). *Acta Neuropathol*. doi:10.1007/s00401-021-02263-w. Results on the depleted fraction; supplementary figure legend.
- Serrano-Pozo A et al. (2024). *Nat Neurosci*. doi:10.1038/s41593-024-01791-4. Enrichment results, subcluster results, methods.
- Sadick JS et al. (2022). *Neuron*. doi:10.1016/j.neuron.2022.03.008. Enrichment results and sorting methods.
- Olah M et al. (2020). *Nat Commun*. doi:10.1038/s41467-020-19737-2. Cluster results.
- Alsema AM et al. (2020). *Front Mol Neurosci*. doi:10.3389/fnmol.2020.00134. Sorting methods and figure legends.
- Otero-Garcia M et al. (2022). *Neuron*. doi:10.1016/j.neuron.2022.06.021. Sorting results and methods.
- Gusel'nikova VV, Korzhevskiy DE (2015). *Acta Naturae*. doi:10.32607/20758251-2015-7-2-42-47. Sections on distribution and interpretation.
- Armbruster DA, Pry T (2008). *Clin Biochem Rev* 29(Suppl 1):S49-52. PMC2556583. Definitions.
- López-De-Castro M et al. (2025). *Bioinformatics*. doi:10.1093/bioinformatics/btaf521. Introduction and problem statement.
- Project repository, `papers/results/<GSE>/<slug>/paper.md` for GSE263468 (Dharshini 2026; Methods read), GSE327289 (Estrella 2026; sample preparation only) and GSE243292 (Nguyen 2020; one Methods passage).

Abstract and introduction only: Zimmerman KD et al. (2021) *Nat Commun* doi:10.1038/s41467-021-21038-1; Squair JW et al. (2021) *Nat Commun* doi:10.1038/s41467-021-25960-2; Marsh SE et al. (2022) *Nat Neurosci* doi:10.1038/s41593-022-01022-8.

Abstract only: Lang Z, Reiczigel J (2014) *Prev Vet Med* doi:10.1016/j.prevetmed.2013.09.015 (its formula is reproduced in Bayer 2023, which finds it close to nominal for simple random samples); Rogan WJ, Gladen B (1978) *Am J Epidemiol* doi:10.1093/oxfordjournals.aje.a112510 (formula as given in Gelman and Carpenter 2020 and Bayer 2023); Leeflang MM et al. (2013) *CMAJ* doi:10.1503/cmaj.121286; Hui SL, Walter SD (1980) *Biometrics* doi:10.2307/2530508; Arroz M et al. (2016) *Cytometry B* doi:10.1002/cyto.b.21228; Darlington PJ et al. (2008) *J Neurochem* doi:10.1111/j.1471-4159.2007.05043.x; Lipton ZC et al. (2018) arXiv:1802.03916; Ovadia Y et al. (2019) arXiv:1906.02530; Angelopoulos AN et al. (2023) *Science* doi:10.1126/science.adi6000 (arXiv:2301.09633); DiCiccio TJ et al. (2022) arXiv:2103.15018, which reports erratic coverage of Wald and percentile-bootstrap intervals for this problem and supports avoiding both; Theunissen L et al. (2025) *Brief Bioinform* doi:10.1093/bib/bbaf239, which reports that dedicated out-of-distribution methods can identify novel cell types, a more favourable result than Abdelaal 2019, for methods none of our three classifiers use.

Not opened: Dean N, Pagano M (2015) *J Surv Stat Methodol* doi:10.1093/jssam/smv024 (publisher blocked access; described here only as Franco 2019 and Bayer 2023 describe it, namely that it recommends Clopper-Pearson for extreme proportions under heavy clustering and shows Wald coverage below 85% under 2% prevalence). The sources behind the donor-as-unit and jackknife choices in the concordance brief (Field and Welsh 2007; Maier-Hein 2024; Severiano 2011; Ukoumunne 2003) were not re-read. Nott 2019 (*Science*, doi:10.1126/science.aay0793) was opened but its purity data are in a supplement I could not reach. The Allen forum posts on `bootstrap_factor` were seen only as search extracts.

Searches that found nothing usable: a quantitative purity figure for NeuN-based nuclear sorting in a primary source; any paper proposing or validating a purity audit for sorted single-cell data; any measurement of how reference classifiers label doublets.
