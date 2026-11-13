# Sort audit: design spec

**Status: draft in progress, not yet reviewed.** Sections 1 to 4 and 6 are written. The others wait on research reports R3 and R4 and are marked "pending".

**This document is sealed from the blind stage.** It says what each dataset was sorted for. No agent or rule that assigns cell types may read it (section 10). Nothing in here is approved for implementation until Mrinal has reviewed the finished draft.

Owner: Mrinal Joshi. Drafted by the orchestrating agent from Mrinal's description (`docs/context/user-requests.md`) and the research reports in `docs/research/`.

## 1. What this is

A pipeline and a set of skills that test whether a sorted single-cell brain dataset contains what its authors say it contains, by cell-typing it without knowledge of the sort.

Two tests:

- **Negative sort test (purity).** Does the dataset contain cell populations the sort was meant to exclude, how many, and how sure are we?
- **Positive sort test (completeness).** Did the sort capture the whole of its target population, judged against the same population picked out computationally from a pool of unsorted studies?

The negative test is built and run first, on the sorted datasets already on NEMO. The positive test follows once the pooled unsorted dataset exists.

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

One existing object is still valuable for the positive test: `results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` holds the unsorted studies (about 400,000 nuclei) and the NeuN-sorted nuclei (about 239,000) under identical processing. Section 7 says how it is used.

### 4.4 Limits the data impose

- **Genes.** About 9,700 genes are measured in all seven loaded studies; GSE138852 ships 10,850 genes and GSE327289 ships 17,191. Any comparison of expression profiles is restricted to genes measured on both sides.
- **Marker genes in GSE263468.** Its matrix has gene-specific dropouts from the authors' quantification: SNAP25 is detected in 4% of nuclei where SYT1 is detected in 85%, PLP1 in 0.5% where MBP is in 25%, and AQP4 and GFAP in about 1%. A marker panel that leans on those genes would misjudge neurons, oligodendrocytes and astrocytes alike. Marker panels are therefore checked for detection in each dataset before they are fixed (6.2).
- **Mitochondrial genes.** GSE327289 has none in its matrix and GSE263468 has 37 where the others have 13, so a fixed percentage cap means different things in different studies. The gene set is matched before any such cap is applied.

### 4.5 The team's vocabulary and its own evaluation

A teammate's evaluation harness (`evals/tech_eval_test/technical_evals/`, created this morning) scores each pipeline's labels against the authors' labels, nucleus by nucleus, at major-class level. It fixes thirteen class names taken from the `harmonised_class` column of Mrinal's Cell Ontology mapping, and a draft marker panel. Its first results put agreement with the authors' major classes at 97.7% to 99.8%.

This overlaps with the `celltype-concordance` skill. The two differ in that the skill works through the Cell Ontology hierarchy below major class, accounts for every cell including those a pipeline dropped, and puts donor-level intervals on its numbers. This spec adopts the team's thirteen names as its broad classes where they apply, and adds the classes the sort audit needs and the harness lacks (perivascular macrophages and other myeloid cells, lymphoid cells).

## 5. Pipeline overview

Pending R4 and R5.

## 6. The negative sort test

No published method exists for auditing the purity of a sorted single-cell dataset. This design is assembled from three neighbouring literatures: how the authors of such datasets check them, how a rare prevalence is estimated with an imperfect test, and how a rare proportion is given an interval under clustering. The reasoning and every source are in `docs/research/R2-negative-sort-methods.md`. Because nobody has validated the whole procedure, section 6.6 calibrates it on our own data before any number is quoted.

### 6.1 What it reports

For each sorted dataset, for each off-target class and for all off-target classes together:

- **Dataset purity, as two bounds.** The lower bound counts cells confirmed as off-target single nuclei. The upper bound adds cells that contain off-target material or could not be placed. No donor interval is put on these, because the deposit is fully observed.
- **Protocol purity, with a donor-level interval**, where the data support one (6.5).
- **Whether each off-target population is detected** (6.7), in how many donors, and the detection limit when it is not. The report never says "absent".
- **What the deposit had already been through.** If the authors removed clusters or doublets before depositing, the test measures what survived their cleaning, which is a lower bound on what the sort let through. This comes from the answer key and is stated per dataset.

### 6.2 Rules fixed before any sorted dataset is scored

Every threshold below moves the headline number, and with a handful of datasets nothing else protects against choosing thresholds that give a preferred answer. So the following are written into a versioned rules file, and the pipeline refuses to score a dataset whose labels were frozen before that file's current version:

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

Pending R3.

## 8. Skills

Pending R4 and R5.

## 9. Workflow and execution on NEMO

Pending R4.

## 10. Blinding

Pending R4.

## 11. The documentation package

Pending R4.

## 12. How the work is divided between agents

Pending the sections above.

## 13. Open questions for Mrinal

Collected as the sections are written.
