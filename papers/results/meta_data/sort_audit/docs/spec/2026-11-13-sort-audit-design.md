# Sort audit: design spec

**Status: complete draft, awaiting Mrinal's review.** Nothing in it is approved for implementation. Section 13 lists the decisions it needs from him.

**This document is sealed from the blind stage.** It says what each dataset was sorted for. No agent or rule that assigns cell types may read it (section 10). Nothing in here is approved for implementation until Mrinal has reviewed the finished draft.

Owner: Mrinal Joshi. Drafted by the orchestrating agent from Mrinal's description (`docs/context/user-requests.md`) and the research reports in `docs/research/`.

## 1. What this is

A pipeline and a set of skills that test whether a sorted single-cell brain dataset contains what its authors say it contains, by cell-typing it without knowledge of the sort.

Two tests:

- **Negative sort test (purity).** Does the dataset contain cell populations the sort was meant to exclude, how many, and how sure are we?
- **Positive sort test (completeness).** Did the sort capture its target population evenly, or did it leave some subtypes behind? Judged against unsorted material: first from the same donors where that exists, then against the same population picked out computationally from a pool of unsorted studies.

The negative test is built and run first. The positive test follows.

Neither test has a published method to follow. Both designs are assembled from neighbouring literatures and both are calibrated on our own data before any number is quoted (6.6, 7.12).

## 2. Terms

These words are used with one meaning throughout.

| Term | Meaning |
|---|---|
| Sorted dataset | A dataset whose nuclei or cells were selected by a physical sort before sequencing |
| Gate | The sort's selection rule, for example "NeuN-positive" or "NeuN-negative and OLIG2-negative" |
| Target set | The set of cell classes the gate was meant to admit, as Cell Ontology terms. For a positive selection it is one population. For a depletion it is everything except what was removed |
| Off-target | Any cell whose class is outside the target set |
| Answer key | Per dataset: the gate, the target set, and what the authors report the sorted material contains. Sealed from the cell-typing stage |
| Blind stage | Every step up to and including the freezing of per-cell labels. Nothing in it may read the answer key or anything that reveals the gate |
| Scoring stage | Every step after unblinding. It uses the answer key and applies rules fixed before the blind stage ran |
| Dataset purity | Of the cells in this deposit, the fraction that are off-target. The deposit is fully observed, so the only uncertainty is whether each cell was classified correctly |
| Protocol purity | The off-target fraction to expect if the same sort were run on another donor. Donors are a sample, so this carries donor-to-donor uncertainty |
| Internal control | Unsorted material from the same donors and preparation as a sorted dataset |
| Pool | The merged dataset of unsorted studies |
| Pseudo-enriched population | Cells of the target set picked out of the pool by their labels |
| Subtype | A class below the broad classes, for example a neuronal subclass, at whichever label level is being tested |
| Relative capture | For a subtype: its share of the target set in sorted material divided by its share in unsorted material, relative to the other subtypes. The quantity the positive test estimates (7.1) |
| Margin | The relative capture, fixed in advance, below which a subtype counts as depleted. Default one half |
| Unit | One combination of donor, region and chemistry. A paired unit has both a sorted and an unsorted library |

## 3. Datasets in scope

Thirty GEO series are on NEMO. Five were sorted for a cell population, sixteen more can only serve in an unsorted pool, and nine are excluded. The evidence for every statement here, quoted from the papers and deposits, is in `docs/research/R1-sorted-dataset-inventory.md`.

### 3.1 Sorted datasets

| Dataset | Gate | Kind | Target set | Deposit, relative to the authors' cleaning | Internal control | Size |
|---|---|---|---|---|---|---|
| GSE263468, NeuN fraction | NeuN-positive nuclei | Positive | Neurons | After: low-gene nuclei, three doublet clusters and high-mitochondrial nuclei already removed | Yes: 165,074 unsorted nuclei from 41 of the same 46 donors, through the same sorter | 259,454 nuclei, 46 donors, 128 libraries, three chemistries |
| GSE129308 | MAP2-positive cell bodies, split by a tau antibody | Positive | Neurons | Before | One donor only | 140,085 barcodes, 16 donors, 27 libraries |
| GSE268599 | NeuN-negative and OLIG2-negative nuclei | Depletion | Everything except neurons and the oligodendrocyte lineage | Before | None | 1,230,371 barcodes, 32 donors, 146 libraries |
| GSE146639 | CD45-positive, CD11B-positive live cells | Positive | Microglia and other myeloid cells | Before | None | 11,775 Smart-seq2 cells and two unfiltered 10x libraries, 14 donors, whole cells |
| GSE327289 | The GSE268599 depletion, after which the authors kept only nuclei they had labelled vascular or immune | Depletion, then selection by annotation | Vascular and immune cells | After cleaning and after the authors' selection | None | 37,265 nuclei, 71 donors |

What follows from this table:

- **The test means different things in different datasets.** For GSE129308, GSE268599 and GSE146639 the deposit predates the authors' cleaning, so the test measures the sort. For GSE263468 it measures the sort and the authors' quality control together. For GSE327289 it can only check the authors' own selection. Each report states which.
- **Two of the five are depletions.** Their target set is a complement, and the testable claim is that neurons and oligodendrocytes are few. Scoring them against "astrocytes" would call half the dataset contamination.
- **GSE263468 is the calibration dataset.** It is the only one with a real internal control, its prepared object already exists, and it is being cell-typed now. The authors' own labels imply contamination below 1%, so whether this dataset can say anything depends on the detection limit measured in 6.6.
- **Three things to settle by a first job on NEMO**, none of which the text files answer: which sorted fraction each GSE268599 library is; the chemistry of each GSE129308 library; and whether libraries are shared between series (3.4).
- **GSE129308's tangle-bearing gate is stated two ways.** The Results say MAP2-positive and AT8-positive; the Methods and GEO say AT8-positive regardless of MAP2. Under the second reading, non-neuronal cells with tau aggregates were eligible by design. The answer key records both and the report scores against both.

Order of work for the negative test: GSE263468, then GSE129308, then GSE268599 (the largest, so the most compute), then GSE146639 (whole cells, shallow, two platforms: the weakest case), then GSE327289.

### 3.2 Unsorted material

"Unsorted" has two readings in the team's own notes: no flow sorting at all, or no selection for a cell type. This spec uses the second. A sort on a DNA dye alone selects intact nuclei and no cell type, so those nuclei count as unsorted, and the fact is kept as a per-sample field.

Seventeen series qualify. Six have no caveat beyond the usual: the unsorted fraction of GSE263468, GSE243292, GSE303823, GSE284141, GSE157827 and GSE188545. Eleven have one (another brain region, another disease, cell calling still needed, donors pooled within a library).

The first version of the pool is the material teammates have already loaded: the unsorted fraction of GSE263468, GSE243292, GSE303823 and GSE284141, with GSE138852 and GSE287652 included and flagged. GSE157827 and GSE188545 are added when someone has loaded them. Three things to know about this pool:

- GSE303823 appears to contain tissue that is not cortex: two teams found a population with striatal markers and an ependymal population, almost all from this study. It will show up in any comparison and is reported, not removed.
- GSE138852 pools two donors per library, so it supports no donor-level interval.
- GSE284141 is the only study loaded before its authors' quality control.

### 3.3 Excluded

One spatial series, four organoid series, two bulk series of cultured cells, one developmental series with non-integer counts, and one of paediatric epilepsy surgery. The list is in R1.

### 3.4 Overlaps between series

Two overlaps are likely and neither is confirmed at barcode level: two libraries of one GSE129308 donor appear to be two GSE263468 samples, and 17 libraries of GSE327289 carry the names of GSE268599 libraries. Before anything is pooled, a rule compares barcodes between series and reports shared libraries. Shared libraries are counted once in a pool. They are also useful: the first pair would give one NeuN-sorted library before and after its authors' cleaning.

## 4. Inputs

What teammates' pipelines have written on NEMO, with paths, sizes, cell counts and what each object contains, is in `docs/research/R5-team-pipelines-and-pooled-dataset.md`.

### 4.1 What the pipeline starts from

One object per study with raw counts and every deposited cell.

- **Reused.** The custom pipeline has already written such objects for seven studies (`results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`): GSE263468, GSE243292, GSE303823, GSE284141, GSE327289, GSE138852 and GSE287652. Each names its study in the file name, the cell IDs and the metadata, and carries a sort column, so none can be given to the blind stage as it is. The pipeline's first rule makes a blinded copy (section 10).
- **Loaded by this pipeline.** No team has loaded GSE129308, GSE268599 or GSE146639. They are GEO files only, and the pipeline loads them itself.

### 4.2 What is not reused

- **Teammates' cell-type labels.** No team hid the sort from its annotation step, so none of the existing labels is blind, and most are cluster-smoothed. They are used only where this spec says so: as one construction of the blanks in 6.6.
- **Teammates' merged objects as input to the negative test.** All are after quality control, and two have deleted doublets.

### 4.3 The pool

No object on NEMO is a pool of unsorted studies. The three six-study objects finished overnight contain the depletion-sorted GSE327289, and were made by leaving out the largest dataset, not by selecting unsorted ones. So the pipeline defines the pool itself, as a manifest of studies and fractions (3.2), and builds it from the per-study objects.

One existing object holds the unsorted studies (about 400,000 nuclei) and the NeuN-sorted nuclei (about 239,000) under identical processing: `results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad`. The pipeline does not take it as input, because it is after that team's quality control and its labels were not made blind. The pipeline gets the same property its own way, by putting every per-study object through the same thresholds and the same blind stage (7.3). The object remains useful as a cross-check on counts.

### 4.4 Limits the data impose

- **Genes.** About 9,700 genes are measured in all seven loaded studies; GSE138852 ships 10,850 genes and GSE327289 ships 17,191. Any comparison of expression profiles is restricted to genes measured on both sides.
- **Marker genes in GSE263468.** Its matrix has gene-specific dropouts from the authors' quantification: SNAP25 is detected in 4% of nuclei where SYT1 is detected in 85%, PLP1 in 0.5% where MBP is in 25%, and AQP4 and GFAP in about 1%. A marker panel that leans on those genes would misjudge neurons, oligodendrocytes and astrocytes alike. Marker panels are therefore checked for detection in each dataset before they are fixed (6.2).
- **Mitochondrial genes.** GSE327289 has none in its matrix and GSE263468 has 37 where the others have 13, so a fixed percentage cap means different things in different studies. The gene set is matched before any such cap is applied.

### 4.5 The team's vocabulary and its own evaluation

A teammate's evaluation harness (`evals/tech_eval_test/technical_evals/`, created this morning) scores each pipeline's labels against the authors' labels, nucleus by nucleus, at major-class level. It fixes thirteen class names taken from the `harmonised_class` column of Mrinal's Cell Ontology mapping, and a draft marker panel. Its first results put agreement with the authors' major classes at 97.7% to 99.8%.

This overlaps with the `celltype-concordance` skill. The two differ in that the skill works through the Cell Ontology hierarchy below major class, accounts for every cell including those a pipeline dropped, and puts donor-level intervals on its numbers. This spec adopts the team's thirteen names as its broad classes where they apply, and adds the classes the sort audit needs and the harness lacks (perivascular macrophages and other myeloid cells, lymphoid cells).

## 5. Pipeline overview

One Snakemake workflow definition, run in several invocations with a person between them. Each step that does analysis is a skill (section 8); the workflow connects them and enforces the order.

| # | Stage | Side | What happens |
|---|---|---|---|
| 1 | Preflight | | Free space on the share, container image present, environments built, configuration valid, decision records present. Fails with a message saying what to do |
| 2 | Ingest | Sealed | One standard object per dataset: raw counts, every deposited cell, library and donor identifiers. Teammates' prepared objects are reused where they exist; the three GEO-only datasets are loaded. Barcodes are compared between series (3.4) |
| 3 | Blind copy | Sealed to blind | Each dataset gets a neutral code and a stripped copy (section 10). Sorted datasets and unsorted studies are coded alike, so the blind stage cannot tell which is which |
| 4 | Blind stage | Blind | Two per-cell classifiers and the label-free evidence (6.3). Fixed parameters, no judgement, no agent |
| 5 | Freeze | Blind | Leak scan, then checksums of every label and evidence table, of the blind-stage configuration and of the scoring-rules file. **The run stops here until Mrinal approves unblinding** |
| 6 | Calibration | Sealed | Blanks, spike-ins and artefact sets are built from unsorted material (6.6) and labelled by the same blind-stage rules. The pipeline refuses to label them if the blind-stage configuration differs from the frozen one, so nothing can be tuned at this point |
| 7 | Scoring | Sealed | The negative test for each sorted dataset. The positive test for each sorted dataset against the pool |
| 8 | Report and audit | Sealed | A report per dataset and a summary; an export of the cluster's job accounting; a self-check of the package |

Three points about this shape:

- **The blind stage contains no judgement.** Blinding hides what the authors claim, not the data: a dataset that is 95% neurons is plainly neuron-enriched to anyone who looks. A classifier with fixed parameters is not influenced by that, and a person or an agent would be. So nothing in stage 4 is decided by either.
- **No shared normalised dataset is needed, and none is used.** Each classifier takes raw counts and normalises them itself, as its authors specify. Expression profiles are compared on per-donor sums of raw counts, normalised inside the comparison. The tests therefore do not depend on anyone's choice of integration or batch correction. This departs from Mrinal's description, which assumed a fully normalised pool comes first.
- **Agent judgement enters only as recorded decisions** (9.4), and only outside the blind stage. The one kind this pipeline needs is the mapping of each label vocabulary to Cell Ontology terms.

## 6. The negative sort test

No published method exists for auditing the purity of a sorted single-cell dataset. This design is assembled from three neighbouring literatures: how the authors of such datasets check them, how a rare prevalence is estimated with an imperfect test, and how a rare proportion is given an interval under clustering. The reasoning and every source are in `docs/research/R2-negative-sort-methods.md`. Because nobody has validated the whole procedure, section 6.6 calibrates it on our own data before any number is quoted.

### 6.1 What it reports

For each sorted dataset, for each off-target class and for all off-target classes together:

- **Dataset purity, as two bounds.** The lower bound counts cells confirmed as off-target single nuclei. The upper bound adds cells that contain off-target material or could not be placed. No donor interval is put on these, because the deposit is fully observed.
- **Protocol purity, with a donor-level interval**, where the data support one (6.5).
- **Whether each off-target population is detected** (6.7), in how many donors, and the detection limit when it is not. The report never says "absent".
- **What the deposit had already been through.** If the authors removed clusters or doublets before depositing, the test measures what survived their cleaning, which is a lower bound on what the sort let through. This comes from the answer key and is stated per dataset.

### 6.2 Rules fixed before any sorted dataset is scored

Every threshold below moves the headline number, and with a handful of datasets nothing else protects against choosing thresholds that give a preferred answer. So the following are written into a rules file whose hash is recorded at the freeze (10.2), and the pipeline refuses to score a dataset against a rules file with a different hash:

- the target set for each dataset (in the answer key);
- the broad classes: the team's thirteen class names (4.5), with perivascular macrophages and other myeloid cells, and lymphoid cells, added. Each is anchored to a Cell Ontology term taken from the loaded release. For scoring against a gate, classes are grouped as the gate requires, for example the two neuronal classes together;
- the marker panel for each broad class, taken from the marker lists the source papers themselves used and from the team's draft panel. A gene stays in a dataset's panel only if that dataset's matrix detects it at a rate comparable with the other studies (4.4), and the check is made on the unsorted reference material, never on the sorted dataset being scored;
- the confidence threshold below which a call is treated as unplaced;
- the detection thresholds (6.7) and the donor-concentration value above which a pooled interval is suppressed (6.5).

### 6.3 Blind stage

1. **Counts.** Start from the least-processed count matrix the deposit offers. Keep library and donor identifiers. Filter nothing out. Every result is later given on two denominators: all deposited cells, and cells passing our quality control. Glial nuclei carry fewer transcripts than neuronal nuclei, so a quality filter tuned on a neuron-rich library removes glia preferentially and makes a neuron sort look cleaner than it is.
2. **Per-cell labels, unsmoothed.** The primary classifier is Pan-human Azimuth. A second classifier with a different reference is run on the same cells in per-cell mode. Cluster-majority labels are not used anywhere in this test: a few oligodendrocytes scattered through neuron clusters disappear under smoothing, and a small mixed cluster is relabelled wholesale. Each label is mapped to a broad class through the Cell Ontology, using the concordance skill's anchors. Each classifier's way of declining to answer is recorded as such (Azimuth's "Unassigned" and its stopping at a coarser level; a low-confidence call from the second classifier).
3. **Label-free evidence for every cell.** Total counts, genes detected, mitochondrial fraction, a doublet score per library, and for each broad class the fraction of the cell's counts that fall on that class's marker panel. The doublet score is recorded and never used as a filter: detectors are weak in a library that is nearly all one population, and a neuron-oligodendrocyte doublet is itself evidence that an oligodendrocyte nucleus was in the sorted tube. No ambient-RNA correction is applied before labelling. Most deposits lack the empty droplets the good tools need, and the one benchmark with ground truth found reference classification robust to it. That is thin evidence, so 6.6 tests it directly.
4. **Freeze.** The per-cell label table and evidence table are written, checksummed and recorded. Only then can the scoring stage start.

### 6.4 Scoring stage: one status per cell

After unblinding, every cell gets exactly one status, and the statuses sum to the deposit's total.

| Status | Rule | Taken to be |
|---|---|---|
| On-target | Primary classifier's broad class is in the target set | A cell the sort was meant to admit |
| Confirmed off-target single nucleus | Called off-target; off-target marker fraction in the range seen in real cells of that class; on-target marker fraction no higher than real cells of that class carry; counts and genes typical of that class | A real off-target cell |
| Hybrid | Called off-target; off-target and on-target marker fractions both in the range of real cells | A doublet, or an off-target nucleus stuck to on-target material |
| Unsupported call | Called off-target; off-target markers at background; on-target markers present | A classifier false positive |
| Unresolved | No confident broad-class call, or the two classifiers disagree on broad class, or very low counts with no marker support for any class | A low-quality nucleus, or a state the reference has never seen |

"The range seen in real cells" needs a reference distribution, and where it comes from matters. Ambient RNA in cortical nuclei preparations is mostly neuronal, so real glia carry some neuronal transcripts. A rule requiring neuronal markers to be absent would reject real glia. The reference is therefore taken, in order of preference, from the dataset's internal control, then from the pool, and the report says which was used. A status resting on another study's distribution is less secure and is flagged.

Unresolved cells are never dropped. They are counted, clustered among themselves and described by the genes that distinguish them from on-target cells, so that a reader can see whether they are debris, a known type the classifier missed, or something new.

### 6.5 Estimates and intervals

**Dataset purity.** Lower bound: confirmed off-target single nuclei over all cells. Upper bound: confirmed, hybrid and unresolved cells without on-target marker support, over all cells. Unsupported calls and the unresolved fraction are reported separately. The same is given for each classifier so the spread between them is visible, and on both denominators.

**Protocol purity.** The donor is the unit, as in the concordance skill, and here each library is also one run of the sorter. The fraction is a ratio over donors with variance from donor-level residuals. Two changes from the concordance design, both because the fraction is near zero:

- The primary interval is Korn-Graubard: Clopper-Pearson on the effective sample size adjusted for the design degrees of freedom. It is the interval written for small expected counts under clustering, and it is the conservative choice, which is the right side to err on when deciding whether a contaminant exists. The Wilson interval on the same effective sample size is reported beside it.
- This family of intervals fails in two situations, and the report switches to donor-level statements in both:
  - *No off-target cells observed.* The variance estimate is zero. The honest statement is about donors: with none seen in D donors, the one-sided 95% upper bound on the fraction of sorts that would show the contaminant is 1 − 0.05^(1/D), which is 18% for 15 donors and 6% for 46.
  - *Off-target cells concentrated in a few donors.* A sort plausibly fails for a whole library at once. When the top donor contributes more than the share fixed in the rules file, the pooled interval is suppressed. The report gives per-donor fractions, the number of donors above a stated fraction with an exact binomial interval, and the pooled estimate with each donor left out in turn.

**Sorted against unsorted, within donor.** Where a dataset has an internal control, the per-donor ratio of the off-target fraction in sorted to unsorted material is reported with a t interval on its logarithm across donors. It answers "how much did the sort deplete this class" and a classifier's sensitivity cancels in it.

**Correction for classifier error** (the Rogan-Gladen estimate with the Bayer-Fay-Graubard interval) is reported as a sensitivity analysis only. At low prevalence the corrected value is governed by the classifier's specificity, which differs between settings, and off-target nuclei that got through a gate are not typical cells of their type.

### 6.6 Calibration on our own data

From the unsorted nuclei of the same study where there is an internal control, otherwise from the pool, build per donor:

1. **Blanks.** On-target nuclei only. Run the blind and scoring stages. The fraction ending as "confirmed" is the procedure's false-positive floor (the limit of blank). Blanks are assembled two ways, by the authors' label alone and by strict agreement of the authors' label, both classifiers and markers, which bracket the truth.
2. **Spike-ins.** Blanks plus known numbers of off-target nuclei at 0.1%, 0.5%, 1%, 2% and 5%. The recovered fraction gives the sensitivity and the detection limit.
3. **Artefacts.** Synthetic doublets of an on-target and an off-target nucleus, and on-target nuclei loaded with off-target counts at 5%, 15% and 35% of their total. Record the label and status each receives.

A simulation on the donor-by-status count table extends the concordance skill's coverage study to this regime: true fractions of 0.1% to 5%; 8, 15, 20 and 46 donors; unequal library sizes; contamination spread evenly or concentrated in one, two or a quarter of donors. It reports the coverage and width of each interval and sets the concentration value used in 6.5.

### 6.7 When a population counts as detected

All of:

1. the confirmed fraction exceeds the false-positive floor from the blanks;
2. at least 30 confirmed cells, and at least 50 before a fraction is quoted as a number. These are borrowed from rare-event flow cytometry and are replaced by the measured detection limit once the spike-ins have run;
3. the confirmed cells form a group: clustered with the hybrid and unresolved cells, they separate from on-target cells, and the genes distinguishing them are the class's known markers;
4. the second classifier agrees on broad class for most of the confirmed cells.

The finding is then qualified by donors: "in k of D donors". Presence in one donor is a true finding about the dataset and no evidence about the protocol. A protocol-level claim needs the lower Korn-Graubard limit to exceed the false-positive floor, with the pooled interval not suppressed.

Classifier agreement is the weakest of the four. The classifiers share training data, so marker evidence (rule 3) is the independent line. The pipeline also checks that no dataset under test is in a classifier's training data and flags it if so.

### 6.8 Controls

- **Positive control.** GSE263468 has NeuN-sorted and unsorted nuclei from the same donors, through the same sorter. The method must find a large glial fraction in the unsorted nuclei and a much smaller one in the sorted nuclei, with oligodendrocytes the largest off-target class in both. If it does not, the method is wrong.
- **Sensitivity analyses.** The headline under each classifier in turn, the confidence threshold moved in both directions, the marker thresholds loosened and tightened, and our quality filter on and off.

### 6.9 What this test cannot do

- It cannot tell whether off-target nuclei that passed a gate resemble ordinary nuclei of their type. It compares the two and reports any systematic difference as a finding.
- It cannot see cells the authors removed before depositing.
- Its detection thresholds are conventions until the spike-ins replace them.

## 7. The positive sort test

No published method or benchmark exists for testing a sorted dataset against unsorted data for completeness. This design is assembled from the nearest established methods: differential abundance of cell types, comparison of one case with a few controls, and mapping onto a reference. The reasoning and every source are in `docs/research/R3-positive-sort-methods.md`, which also marks the steps that are the researcher's own reasoning.

### 7.1 What can be answered

Among cells of the target set, a subtype's share in the sorted material equals its share in unsorted material, times the probability that the gate passes it, divided by the average of that probability over the target set. Four things follow from that alone.

- **A uniform loss is invisible.** A sort that loses half of every subtype leaves the composition unchanged.
- **Only relative capture can be measured**: each subtype's capture relative to the others. "Depleted" always means relative to the rest of the target set.
- **There is an upper bound on absolute capture.** A subtype with half the relative capture of the best-captured subtype was captured at 50% at most.
- **Absolute capture would need the sorter's event counts**, which no deposit contains.

So the test does not answer "did the sort capture all of the population". It answers "was capture uneven across subtypes, for which ones, and by how much". It reports relative capture per subtype on a log scale, against the abundance-weighted median over subtypes, and repeats the analysis with other references to show the result does not depend on that choice.

Three more points that shape the design:

- **Pooling cells does not buy power.** Hundreds of thousands of cells make the pool's composition precise, but the sorted study is one observation, and the uncertainty that decides the comparison is between studies. There are three to eight unsorted studies. The pool is therefore never treated as one bag of cells: study and donor stay on every count.
- **The likely answer for a NeuN gate in cortex is "mostly captured".** Published checks found little difference, and by the authors' own labels in GSE263468 inhibitory neurons are 21.2% of neurons in the sorted fraction against 23.7% in the unsorted one. A design that can only detect failure would return a list of inconclusive results. So the test has a margin fixed in advance and a verdict of "captured", which make a null result informative.
- **Capture may depend on disease.** NeuN staining is reported to fall in severely affected donors. For a project comparing Alzheimer's with control tissue, that matters more than average completeness, so capture is also reported by pathology group.

### 7.2 Rules fixed in advance

A rules file, hashed at the freeze like the one in 6.2, holds: the label levels tested and which is primary; the rule that places a cell in the target set; the quality thresholds; the smallest unit and the smallest subtype that can be assessed; the margin; the reference for relative capture; the gene lists of 7.9; and the marker's predictions (7.8). Anything that needs tuning is tuned on contrasts between unsorted studies only. The scoring code puts every study through the same contrast, sorted or not.

The margin is Mrinal's parameter. The default is twofold: a subtype is "captured" if its relative capture is credibly above one half, "depleted" if credibly below, and "inconclusive" otherwise. No literature supports any particular value. Twofold is about the smallest effect the comparison between studies could ever detect, and above it a subtype still supplies at least half its cells.

### 7.3 Making the two sides comparable

Each item below is a route by which a difference between studies, or in processing, becomes an apparent effect of the sort.

- The same classifier, version and reference on both sides, per cell, from the blind stage.
- The same quality thresholds and the same doublet handling on both sides.
- One rule for the target set, which must not rest on the gate's own marker. As a check that does not come from the classifier, the pipeline looks among cells *outside* the target set in the unsorted material for groups expressing pan-neuronal genes. If the classifier sends low-NeuN neurons outside "neuron" on both sides, the test would pass falsely.
- Matching by restriction: the same cortical region, chemistry family and pathology group, nuclei with nuclei. With so few studies nothing can be adjusted for in a model.

The output is one count table: study, donor, region, chemistry, library, fraction, and the label at each level. Compositions are formed within the target set, per donor.

### 7.4 Positive control

The same estimator is run on the full composition. For a NeuN gate the glial classes must come out strongly depleted relative to neurons, by about a hundredfold in GSE263468 judging by the authors' labels. If the method cannot show that, nothing else it reports is read.

### 7.5 Paired comparison within a study (primary)

GSE263468 is a paired experiment: for 82 combinations of donor, region and chemistry, both the sorted and the unsorted fraction were sequenced, and both passed the same sorter, so the gate is the only difference. This is the primary analysis.

- **Strata.** The 26 units on 10x chemistry (21 donors) are primary. The 56 Drop-seq units are reported beside them and combined only if they agree: those libraries sit at about 300 genes per nucleus, and whether subtype labels are stable at that depth is measured first (7.12).
- **Two estimators, both reported.** A simple one: per donor, the difference between fractions in each subtype's log-ratio share, then the mean over donors with a t interval. And a model: the same quantity in a mixed model with precision weights from the counts and random effects for donor and region (the crumblr method). A verdict is given only where the two agree.
- **Per subtype, at each label level:** relative capture with its interval, the upper bound on absolute capture, and the verdict against the margin.
- **The null.** The same estimators on pairs of unsorted libraries from one donor, region and chemistry (26 such units exist). This shows how much two libraries differ when no gate does.
- **By pathology group.** With 7, 6 and 8 donors on 10x this is an estimate, not a test.

Whether each unit is one suspension and one sorting session is not yet confirmed and is checked against the paper's sample sheet. The result describes this study's gate.

### 7.6 Comparison between studies (secondary)

For a sorted dataset without an internal control, the only comparison is with other studies. It is weaker, and the report says so in its wording.

- **Display.** Per subtype, the sorted study and every unsorted study on one axis, each with a donor-level interval.
- **Placebo contrasts.** Each unsorted study in turn is treated as if it were the sorted one. The sorted study's deviation is placed among those. With K unsorted studies the smallest p-value this can reach is 1/(K+1), so no significance is claimed.
- **Wording.** "Outside the range of the unsorted studies and beyond the margin", or "within it". A prediction interval is given only with four or more unsorted studies.
- **Calibrated by GSE263468** in three ways: how large a pure study effect is (its unsorted fraction against the other unsorted studies) beside a pure gate effect (7.5); a known-answer test (its sorted fraction against the other studies, with its own unsorted fraction withheld, scored against 7.5); and which subtypes to expect depleted in another NeuN-sorted dataset.

What this means per dataset:

| Dataset | What the positive test can say |
|---|---|
| GSE263468 | The paired comparison, in full |
| GSE129308 | Comparison between studies, on the eight control donors' libraries only. In the Alzheimer's donors a second gate (the tau antibody) changes the composition by design |
| GSE268599, GSE327289 | Comparison between studies only. Their target set is a complement, so there is a separate answer for each class in it |
| GSE146639 | A description and no verdicts. It is whole cells against a pool of nuclei, and the Cell Ontology has no terms for microglial states |

### 7.7 A check that does not use the labels

If the classifier mislabels a subtype, every result above inherits the error, and a loss inside a subtype is invisible to all of them. So within a study the two fractions are embedded together and neighbourhoods of cells are tested for a difference in abundance between fractions (the Milo method, with donor as a blocking factor). Across studies, the sorted dataset is mapped onto an embedding built from the unsorted studies and the placebo logic of 7.6 is applied. Before any result is read, the report shows how well the unsorted studies mix with one another, how many cells map poorly on each side, and whether the result survives a second integration method.

### 7.8 The gate's marker

One line of evidence has a mechanism: subtypes that express little of the gate's marker should be the ones the sort loses. Before the sorted data are examined, the pipeline records each subtype's expression of the marker's transcript (*RBFOX3* for NeuN) in the unsorted material, as a ranking. That ranking is then tested against measured relative capture in GSE263468. Only if it predicts capture there is it used as supporting evidence for other NeuN-sorted datasets.

It is a prediction about subtypes and not a way to gate individual nuclei: the one study that measured protein and transcript in the same nuclei found them inversely related. The transcript's detection in each dataset is checked first (4.4).

### 7.9 Expression profiles: the correlation mapper

This step answers two questions. Does a label mean the same thing on both sides? And is there a shift in a subtype's profile larger than unsorted studies show among themselves? It runs before the composition results are interpreted, because a subtype whose profile does not match across the two sides is not the same subtype and its relative capture means nothing.

It is not a third test of completeness. A perfect sort does not produce identical profiles: the stray RNA in a sorted preparation differs from that in an unsorted one by design.

What it computes:

1. Sums of raw counts per study, donor and subtype.
2. Depth made equal by thinning every sum to the same total.
3. Genes measured in every study involved, minus mitochondrial, ribosomal and sex-linked genes, the gate's marker, and genes marking off-target classes (where stray RNA shows). Subtype-discriminating genes are chosen from the unsorted studies only.
4. Each gene centred within its study, so that a bias shared by all subtypes of a study cancels. This step is the researcher's own reasoning and is kept only if it improves agreement between unsorted studies.
5. Rank correlation between every subtype on one side and every subtype on the other.
6. Baselines from the unsorted studies alone: the same subtype between two halves of one study (the ceiling), the same subtype between two studies (the normal range), and different subtypes (the floor).

It reports, per subtype: the best match and whether it is mutual; where the similarity sits between floor and ceiling; a verdict (matches, matches with a shift, does not match); and the genes that differ, grouped by likely cause.

### 7.10 Which subtypes are present, and where the Jaccard index belongs

Every donor is thinned to the same number of target-set cells, repeatedly, and a subtype is called present by the detection rule of 6.7. The report gives coverage first (the share of subtypes present in the unsorted material that are present in the sorted material), then the subtypes found on one side only, then the Jaccard index of the two subtype lists. A subtype with no cells is "absent" only if the upper limit of its relative capture is below the margin; otherwise it is "not assessable".

The per-class Jaccard index of the `celltype-concordance` skill does not carry over to this test. There it compares two labellings of the same cells. Here the two sets share no cells, so the only sets that can overlap are lists of subtypes.

### 7.11 Putting it together

One row per subtype: relative capture and verdict; the label-free result; whether the marker predicted it; whether the profile matches; whether the result holds at the parent label and at a stricter quality threshold.

"Missed by the sort" is said only when a subtype is depleted in a paired comparison, or outside the range of the unsorted studies and beyond the margin, **and** the label-free check agrees. Whether the marker predicted it is stated beside the finding. Anything less is reported as a difference of unknown cause.

### 7.12 What is measured before any result is relied on

- **What the comparison between studies can detect.** Remove a chosen fraction of one subtype from one unsorted study and see whether 7.6 finds it. The expectation is that only a several-fold depletion is detectable.
- **Whether labels are stable at low depth.** Thin 10x nuclei to Drop-seq depth, label them again, and compare. This decides whether the Drop-seq units and the finer label levels are used at all.
- **How tight the null is** (the unsorted pairs of 7.5).
- **Whether the marker predicts capture** (7.8).
- **Whether centring within study helps** (7.9).

### 7.13 What this test cannot do

- It cannot see a loss that is the same in every subtype.
- It measures capture against another preparation, not against tissue. Unsorted nuclei have their own selection: isolation and quality control favour nuclei rich in RNA.
- The classifiers' references are not independent of the sort. The Allen references were built mostly from NeuN-sorted nuclei, so a type the gate loses is thin in the reference too. The low-confidence fraction is compared between sides, a second classifier is used, and the label-free check is the safeguard.

## 8. Skills

Each skill does one task, follows the ClawBio rules (`AGENTS.md` in the ClawBio repository: the template, tests written first, synthetic demo data, `--input`, `--output`, `--demo`, a report, a machine-readable result and a reproducibility bundle), and contains nothing specific to this project or to the Crick. Every skill that works on cells accepts a table of cell IDs, so it can be run on any subset.

| Skill | Task | Takes | Gives | State |
|---|---|---|---|---|
| `paper-celltype-extractor` | Record what a study's authors published about their cell types | Paper, supplements, deposit metadata | Table of cell types with counts and sources | Exists |
| `celltype-ontology-mapper` | Map cell-type labels to Cell Ontology terms | Label table, ontology release, curations | Mapping set with review status | Exists (0.2.2) |
| `celltype-concordance` | Compare two labellings of the same cells | Two per-cell label tables, mappings, donor per cell | Per-cell comparison, per-class Jaccard with donor-level intervals | Being built |
| `dataset-blinder` | Make a stripped, coded copy of a dataset and a sealed key; scan a folder for leaks | Counts object, list of what identifies it | Blinded copy, ID map, key commitment, leak report | New |
| `celltype-azimuth` | Label every cell with Pan-human Azimuth | Raw counts | Per-cell labels at each level, confidence, Cell Ontology terms | New. The scripts of the current run on NEMO are its starting point |
| `celltype-mapmycells` | Label every cell with Allen MapMyCells against a named taxonomy | Raw counts, taxonomy files | Per-cell labels at each level, the tool's quality measures | New. A teammate's skill already wraps the tool; this one is per cell with no cluster smoothing |
| `cell-evidence-profiler` | Label-free evidence for every cell | Raw counts, marker panels, library per cell | Counts, genes, mitochondrial fraction, doublet score, marker fraction per class | New |
| `mixture-builder` | Build count matrices with a known composition | Counts, a cell selection, a recipe | Blanks, spike-ins, synthetic doublets, ambient-loaded cells, with a truth table | New |
| `sort-purity-audit` | The negative sort test (section 6) | Frozen labels and evidence, target set, reference distributions, calibration results, rules file | Per-cell status, both purities with bounds and intervals, detection calls | New |
| `expression-profile-correlator` | Compare expression profiles of matching cell groups (Mrinal's "correlation mapper", 7.9) | Raw counts; study, donor and group per cell | Per-donor profiles, similarity between groups, baselines, a verdict per group, the genes that differ | New |
| `neighbourhood-abundance` | Test for a difference in abundance between two sets of cells without using labels (7.7) | An embedding of both sets, donor and set per cell | Neighbourhoods that differ, the cells in them, mixing diagnostics | New. The embedding comes from the existing ClawBio skill `scrna-embedding` |
| `sort-completeness-audit` | The positive sort test (section 7) | The count table of 7.3, target set, rules file, the outputs of the two skills above | Relative capture per subtype with intervals and verdicts, the positive control, the null, the marker test, subtype presence, the synthesis table | New |

Two classifiers, and why these two. Pan-human Azimuth is the primary: no team has used it, it labels each cell independently, and it ships its own mapping to the Cell Ontology. MapMyCells against the SEA-AD taxonomy is the second: its reference is a different atlas, it resolves cortical neurons into subclasses and supertypes (which the positive test needs and the team's vocabulary lacks), and its reference files are already on NEMO. Neither reference is built from a dataset under test, as far as the research found; the pipeline records this check per classifier and per dataset. MapMyCells cannot decline to label a cell, so its correlation measure is recorded as its abstention signal.

What is not a skill: loading each GEO deposit (specific to each deposit, so it lives in the workflow), the barcode comparison between series, and the freeze, approval and audit steps (which are about the order of events, so they belong to the workflow).

Order of building: `dataset-blinder`, `celltype-azimuth`, `cell-evidence-profiler`, `mixture-builder` and `sort-purity-audit` first, because the negative test needs them. `celltype-mapmycells` next. The three positive-test skills last.

`sort-completeness-audit` fits its model with an R package (crumblr), which the project's container can run. Where R is not available the skill reports the simple estimator alone and says so.

## 9. Workflow and execution on NEMO

The reasoning, the cluster facts and what was tested are in `docs/research/R4-workflow-and-reproducibility.md`. Nothing in this section has run on NEMO yet. Section 9.6 lists what a first set of small test jobs must settle.

### 9.1 Two things that constrain everything

- **The project share is full.** 7.0 TB of 7.0 TB used, about 42 GB free on the morning of 2026-11-13 and falling. A write that hits the limit leaves a truncated file. The pipeline checks free space before it starts and before each large write, and its own footprint is kept small (9.5). Someone on the team has to free space or have the limit raised before the larger datasets can be processed. This is not something the pipeline can solve.
- **The cluster is down for maintenance on Monday 16 November, 10:00 to 18:00.** A job whose time limit crosses Monday 10:00 will not start until that evening.

### 9.2 How it runs

- **Snakemake is installed by us**, version 9.27.1 with the Slurm executor plugin 2.8.0, pinned in a lock file. NEMO's own modules stop at version 7.
- **The controlling process is one small Slurm job**, started by a script `run_on_nemo.sh`. It runs on the host, because the project's container has no Slurm commands. It is not run on a login node.
- **Each rule is its own Slurm job, and the rule's command calls the project's container launcher.** Each step asks for what it needs, and each leaves its own record in the cluster's accounting. Jobs of six hours or less on the `ncpu` partition go to nodes reserved for the data challenge, so rules are kept under six hours wherever that is honest.
- **Fallback: one allocation.** The same rules and the same commands under a second profile, with Snakemake running everything inside one job. It is used for the smoke test, and for real runs if a compute node turns out not to be allowed to submit jobs.
- **One wrapper script holds everything that knows about the launcher**: which folder the container may see, the thread count, where caches and temporary files go. Rules then read as one line each.

### 9.3 A skill as a rule

A rule runs one skill. Its output is the skill's whole output folder plus a small receipt file. The receipt is written only after the skill's contract has been checked (report, result file and checksums present, checksums verified), and holds content hashes, the skill version, the ClawBio commit and the hash of the configuration. Later rules depend on the receipt.

Each software environment is a folder holding a lock file, built by its own rule. More than one is needed: Pan-human Azimuth pins older numerical libraries than the ClawBio single-cell stack.

Rules are written to be read: one file per stage, a sentence on every rule saying what it does and which stage it belongs to, no logic hidden in helper functions beyond one shared file, and a picture of the rule graph with a document that walks through it.

### 9.4 Decisions made by an agent or a person

No rule calls a language model. A judgement enters as a decision record, written outside the pipeline, committed, and read like any other input:

- the decision itself, in a table the pipeline validates;
- the request exactly as it was given (prompt and evidence files, each with its hash);
- the response as it came back;
- who or what made it (model, version, session), and who accepted it and when.

The pipeline stops before any job starts when a decision is missing, and says which file is missing and how to build the request. It refuses a decision whose evidence has changed since it was made, and one that was edited after acceptance.

The decisions this pipeline needs are the mappings of each label vocabulary to Cell Ontology terms: the authors' labels (done, in pull request #8), the MapMyCells taxonomy, and a check of the mapping Pan-human Azimuth ships.

### 9.5 Keeping the footprint small

- Blinded copies are the only large files the pipeline writes. They are marked temporary and removed once a dataset's blind-stage outputs are frozen. Where node-local disk can be used, the copy is made and consumed inside one job and never touches the share.
- Label and evidence tables are compressed tables, not copies of the expression data.
- One environment per classifier, with no private download cache kept.
- The team's rule that nothing on the share is deleted needs one stated exception: Snakemake removes its own incomplete outputs. That is confined to this pipeline's run folder.

### 9.6 What the first test jobs must settle

Small jobs, a few minutes each, before anything is built on the answers:

1. Whether a job on a compute node can submit jobs. This decides between per-rule jobs and one allocation.
2. Whether, with the container restricted to the blind folder, the raw data and the key are really out of its reach. This decides whether the blinding design holds as written.
3. Whether the launcher works inside a job submitted by the Slurm plugin, and what thread count the container then sees.
4. Whether the controller environment builds on the host.
5. The time and memory each real rule needs on the smallest dataset.

### 9.7 Testing without real data

Format and lint checks; a dry run on a test configuration; dry-run tests of each gate (a missing decision stops the run, a stale decision is refused, unblinding without approval is refused, a planted accession is caught by the leak scan); unit tests of helper code; the scoring rules run on fixture label tables with a planted answer; then the whole graph on a small synthetic dataset, on a laptop and on NEMO. The synthetic dataset has three small "studies", one of them "sorted" with a known number of off-target cells planted.

A mock classifier is not added: it would test a path the real run never takes. Whether the real classifiers label synthetic profiles sensibly is unknown, so the whole-graph test asserts on plumbing for the cell-typing rules and on numbers only for the scoring rules.

## 10. Blinding

### 10.1 What is hidden, and from what

The answer key holds, per dataset: which accession a code stands for, the gate, the target set, and what the authors report. The pipeline's blind-stage jobs must be unable to read it or anything that reveals it.

Instruction alone has already been shown not to be enough here. No team hid the sort from its annotation step. The Pan-human Azimuth run now in progress reads its inputs through a filter that lets the sort column through, and its agent was told one dataset's gate. Its labels cannot have been affected, because the classifier takes no metadata and its parameters were not tuned, but the run is not blind in this spec's sense. The pipeline regenerates those labels under the mechanism below. Inference with fixed weights should reproduce them exactly, and the comparison is reported.

### 10.2 Mechanism

1. **Neutral codes.** Datasets are `D01`, `D02` and so on, assigned in a random order from a recorded seed. Codes are the only dataset identifier in rule names, file paths, logs and job names on the blind side.
2. **A blinded copy built from a list of what is kept**, not of what is removed. It holds raw counts; gene identifiers in one common namespace; cell IDs rewritten as code plus a running number, in shuffled order; and library and donor identifiers recoded to opaque values, which the blind stage needs for per-library doublet scores. Nothing else: no other metadata, no embeddings, no stored colours, no extra layers.
3. **The container cannot see the rest.** The run folder has a `blind/` tree and a `sealed/` tree. Blind-stage rules start the container with only `blind/` visible. The original data, teammates' results and `sealed/` are outside it. Everything a blind-stage job needs (environments, skill code, scripts) therefore lives under `blind/`.
4. **A leak scan.** A sealed-side rule builds a deny-list from the key (accessions, author names, gate and marker words, original sample and donor IDs) and scans the blind tree: file names, text files, text fields inside each object, and logs. The freeze depends on a clean report.
5. **Freeze.** Every blind-stage output is checksummed into a manifest, with the hashes of the blind-stage configuration and of the scoring-rules file. The frozen tables are write-protected.
6. **Unblinding needs Mrinal's recorded approval**, which quotes the freeze manifest's hash. If the hash differs from what is on disk, unblinding fails. Scoring re-verifies the frozen files before using them.
7. **A commitment to the key.** The key's hash is recorded when the blinded copies are made, so anyone can later check that the key revealed is the key that was used.

Three chained records (blinded, frozen, unblinded), each holding the hash of the one before, together with the cluster's own job accounting and the Git history, show that things happened in that order.

### 10.3 What this cannot guarantee

- A dataset can be recognised without its name: by its cell count, its gene list, or the expression values themselves.
- The composition is visible to anything that looks at the data. That is why the blind stage has no judgement in it.
- Compute nodes can reach the internet, and anyone running as the same user on NEMO can read the original data. The mechanism binds the pipeline's jobs, not a person or an agent with a shell.
- This repository unblinds whoever reads it: the research reports, this spec and the log name every dataset and its gate.
- Mrinal and the orchestrating agent are not blind. What is protected is the cell-typing computation.
- A re-run after unblinding is blind only mechanically.

## 11. The documentation package

One folder holds everything needed to understand, check and re-run the work: `papers/results/meta_data/sort_audit/` in the project repository. It sits there because the team's sandbox settings keep its analysis agents out of `papers/results/`, and this package says what each dataset was sorted for.

| Part | Holds |
|---|---|
| `README.md`, `docs/START_HERE.md`, `docs/HOW_TO_RUN.md` | What this is and what state it is in; the reading order for a newcomer; how to run the smoke test and a real run, what to do at each stop, how to resume, how to add a dataset |
| `docs/context/` | What every agent was told about the project, what was observed on NEMO, and Mrinal's requests as made |
| `docs/prompts/` | Every brief and every message sent to an agent, verbatim, regenerated from the session record by `tools/archive_prompts.py` |
| `docs/research/`, `docs/spec/`, `docs/plan/` | The research reports, this spec, the implementation plan |
| `docs/log.md` | What was done, in order, and why |
| `workflow/` | The Snakemake workflow: rules, scripts, environments, schemas, the rule graph and a walk-through. Nothing specific to the Crick or to this project |
| `config/` | Parameters, skill versions, the coded dataset table, the scoring-rules file. The answer key is added only after unblinding |
| `profiles/` | The NEMO settings (per-rule jobs, and one allocation) and a laptop profile |
| `decisions/` | Each decision record (9.4), including the approval to unblind |
| `runs/<run>/` | Small files only: the three stage records, the freeze manifest, receipts, the accounting export, the report |
| `.test/` | The synthetic dataset's generator, the test configuration and the expected values |

Each skill lives in ClawBio, with a copy under `SKILLS/skills_clawbio/` in the project repository as pull request #8 already does for the first two.

A self-check, run as one command, verifies the package without data: every decision has its request and response; every hash matches; the stage records chain; every prompt named exists.

What "anyone can re-run it" will honestly mean: anyone with access to the project share can re-run it as it ran. Anyone else can re-run the workflow from its lock files on data they fetch themselves, and should expect small numerical differences. The container image needs Crick credentials to pull.

A formal provenance export (RO-Crate) is produced at the end of a run if the new Snakemake plugin for it works on the synthetic run. Nothing depends on it.

## 12. How the work is divided between agents

After Mrinal approves this spec, an implementation plan is written (one task per row below, with the files, tests and checks for each), and he reviews that too. The division it will follow:

| Wave | Agents | Work | Depends on |
|---|---|---|---|
| 0 | One | The test jobs of 9.6 on NEMO, and a controller environment | Nothing |
| 1 | One per skill, in parallel, each in its own ClawBio worktree | `dataset-blinder`, `celltype-azimuth`, `cell-evidence-profiler`, `mixture-builder`, `sort-purity-audit` | Nothing. Each is built and tested against synthetic data and the fixed input and output formats in the plan |
| 1 | One | The workflow skeleton: preflight, blind copy, freeze, approval, unblinding, the stage records, the gates and their tests, on the synthetic dataset | Nothing |
| 2 | One | Connect the skills into the workflow; whole graph on synthetic data, on a laptop then on NEMO | Waves 0 and 1 |
| 2 | One | The interval simulation for fractions near zero (6.6) | `sort-purity-audit`'s statistics module |
| 3 | One | First real run: GSE263468, to the freeze. Stops for approval | Wave 2, and space on the share |
| 3 | One per skill | `celltype-mapmycells`, then `expression-profile-correlator`, `neighbourhood-abundance` and `sort-completeness-audit` | Nothing; built against synthetic data |
| 4 | One | Calibration and the negative test for GSE263468; the report | Approval to unblind |
| 5 | One | The positive test for GSE263468: the checks of 7.12, then the paired comparison | Wave 4 and the wave 3 skills |
| 6 | As needed | The other sorted datasets, in the order of 3.1, and the comparison between studies | Wave 5, and space on the share |

Rules for every agent:

- Its brief, and every later message to it, is archived verbatim.
- It writes tests first, and its report separates what it ran from what it inferred.
- Each skill is reviewed by a second agent that did not write it, and the statistics of `sort-purity-audit` and `sort-completeness-audit` by one briefed as a statistician. Reviews are archived with the code.
- On NEMO it writes only inside the run folder, keeps to stated job sizes, checks free space, and never touches another team's files or jobs.
- No agent that builds or runs a blind-stage rule is given the answer key. The agents that build the scoring skills work from synthetic data and do not need it either. Only the agent that assembles the key from R1's inventory, and the one that runs the scoring stage, see it.

## 13. Decisions for Mrinal

Each has a default, which is what the spec above assumes. The first is a blocker; the rest are choices.

| # | Question | Default in this spec |
|---|---|---|
| 1 | **The project share is full.** Who can free space or have the limit raised? | None. Until it is resolved, only work on the scale of GSE263468 fits, and GSE268599 (1.2 million barcodes) cannot be processed |
| 2 | **The positive test answers "was capture uneven across subtypes", not "did the sort capture every neuron"** (7.1). The second cannot be answered from sequencing data. Is the first what you need? | Yes |
| 3 | **The margin** for calling a subtype captured or depleted (7.2) | Twofold |
| 4 | **The primary positive analysis is GSE263468's own paired fractions.** The comparison with a pool of other studies is secondary and descriptive, because one sorted study against three to eight unsorted ones cannot support a significance claim (7.6). You described the pool as the main route | Paired first, pool second |
| 5 | **The pool is built by this pipeline** from per-study objects, with "unsorted" meaning no selection for a cell type (3.2). No teammate's merged object is used as input | As stated |
| 6 | **No normalised pool comes first** (section 5) | As stated |
| 7 | **The second classifier is MapMyCells against the SEA-AD taxonomy** (section 8) | As stated |
| 8 | **Order of datasets for the negative test** (3.1): GSE263468, GSE129308, GSE268599, GSE146639, GSE327289 | As stated |
| 9 | **Where the controlling process runs on NEMO** (9.2): one small, long-running Slurm job. If compute nodes cannot submit jobs, one allocation. A controller on a login node is not used unless you agree to it | As stated |
| 10 | **You approve each unblinding**, by a signed record that quotes the freeze hash (10.2) | As stated |
| 11 | **Publishing the skills.** They are written for ClawBio, which is public. So far everything is on local branches, with copies in the project repository | Copies in the project repository now; pull requests to ClawBio when you say |
| 12 | **The teammate's evaluation harness** (4.5) overlaps with `celltype-concordance`. Should the two be lined up with its author? | Adopt its class names, as done here, and raise it with the team |
