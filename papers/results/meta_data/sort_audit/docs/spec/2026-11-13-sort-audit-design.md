# Sort audit: design spec

**Status: second draft, awaiting Mrinal's review.** Nothing in it is approved for implementation. Section 13 lists the decisions it needs from him.

This draft was revised after two things. An independent agent checked the first draft against the five research reports; its review is beside this file (`2026-11-13-sort-audit-design.review.md`), and the changes it led to are in `docs/log.md`. And the Pan-human Azimuth run on the first four studies finished, which settled several facts the first draft left open.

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
| Answer key | Per library: the gate, the target set, and what the authors report the sorted material contains. Per library because one dataset can hold libraries with different gates. Sealed from the blind stage |
| Blind stage | The steps that assign labels and compute per-cell evidence (stage 4 of section 5). They run on stripped copies and cannot read the answer key or anything that reveals the gate |
| Lock | A record of hashes that fixes something before the next step can see a result. There are three: configuration, before the blind stage; labels, at the freeze; measured values, before any sorted data are scored (section 5) |
| Scoring | Every step after the third lock. It uses the answer key, the rules fixed at the first lock and the values measured at the third |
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
| GSE129308 | MAP2-positive cell bodies, split by a tau antibody in the Alzheimer's donors | Positive | Neurons | Before | One donor only | 140,085 barcodes, 16 donors, 27 libraries |
| GSE268599 | NeuN-negative and OLIG2-negative nuclei | Depletion | Everything except neurons and the oligodendrocyte lineage, precursors included because OLIG2 marks them too | Before | None | 1,230,371 barcodes, 32 donors, 146 libraries |
| GSE146639 | CD45-positive, CD11B-positive live cells | Positive | By the gate: microglia and other myeloid cells. By the authors' claim: microglia only | Before | None | 11,775 Smart-seq2 cells and two unfiltered 10x libraries, 14 donors, whole cells |
| GSE327289 | The GSE268599 depletion, after which the authors kept only nuclei they had labelled vascular or immune | Depletion, then selection by annotation | What the authors selected: endothelial, mural, fibroblast, perivascular macrophage and lymphoid cells. Astrocytes and microglia were in the sorted fraction and were left out, so they are off-target here | After cleaning and after the authors' selection | None | 37,265 nuclei, 71 donors |

What follows from this table:

- **The gate belongs to the library, not the dataset**, and the answer key is kept per library.
  - GSE263468 is one deposit with 128 NeuN-sorted and 115 unsorted libraries.
  - GSE129308's 27 libraries are of three kinds: 16 from Alzheimer's donors (eight MAP2-positive and tangle-free, eight tangle-bearing); 8 MAP2-positive from control donors; and 3 from one further donor, which are MAP2-sorted cell bodies, NeuN-sorted nuclei and unsorted nuclei. The last three are scored against their own gates and reported apart: one donor supports a description, not an interval.
- **The test means different things in different datasets.** For GSE129308, GSE268599 and GSE146639 the deposit predates the authors' cleaning, so the test measures the sort. For GSE263468 it measures the sort and the authors' quality control together. For GSE327289 it can only check the authors' own selection. Each report states which.
- **GSE268599 is a depletion.** Its target set is a complement, and the testable claim is that neurons and the oligodendrocyte lineage are few. Scoring it against "astrocytes" would call half the dataset contamination. Precursors are reported separately from mature oligodendrocytes, since the sources differ on whether the authors meant both.
- **GSE146639 is scored against both target sets**, because the gate admits other myeloid cells and the authors claim there are no monocytes.
- **GSE263468 is the calibration dataset.** It is the only one with a real internal control, and its prepared object and a first set of labels already exist. The authors' own labels imply contamination below 1%, so whether this dataset can say anything depends on the detection limit measured in 6.6.
- **Two things to settle by a first job on NEMO**, which the text files do not answer: the chemistry of each GSE129308 library, and whether libraries are shared between series (3.4). A third cannot be settled that way: which sorted fraction each GSE268599 library is (10.3).
- **GSE129308's tangle-bearing gate is stated two ways.** The Results say MAP2-positive and AT8-positive; the Methods and GEO say AT8-positive regardless of MAP2. Under the second reading, non-neuronal cells with tau aggregates were eligible by design. The answer key records both and the report scores against both.

Order of work for the negative test: GSE263468, then GSE129308, then GSE268599 (the largest, so the most compute), then GSE146639 (whole cells, shallow, two platforms: the weakest case), then GSE327289.

### 3.2 Unsorted material

"Unsorted" has two readings in the team's own notes: no flow sorting at all, or no selection for a cell type. This spec uses the second. A sort on a DNA dye alone selects intact nuclei and no cell type, so those nuclei count as unsorted, and the fact is kept as a per-sample field.

Seventeen series qualify. Six have no caveat beyond the usual: the unsorted fraction of GSE263468, GSE243292, GSE303823, GSE284141, GSE157827 and GSE188545. Eleven have one (another brain region, another disease, cell calling still needed, donors pooled within a library).

The first version of the pool is the material teammates have already loaded: the unsorted fraction of GSE263468, GSE243292, GSE303823 and GSE284141, with GSE138852 and GSE287652 included and flagged. GSE157827 and GSE188545 are added when someone has loaded them. Three things to know about this pool:

- GSE303823 contains tissue that is not cortex. Two teams found a population with striatal markers and an ependymal population, almost all from this study, and the Pan-human Azimuth run labels 12.6% of its nuclei as striatal projection neurons, concentrated in 8 of its 20 samples. Its dissection also took white matter with the grey, which raises its share of oligodendrocytes. It will stand out in any comparison and is reported, not removed.
- GSE138852 pools two donors per library, so it supports no donor-level interval.
- GSE284141 is the only study loaded before its authors' quality control.
- For GSE287652, R1 and R5 read the paper differently on which samples went through a DNA-dye sort. The per-sample field is filled from the paper's methods when the pool manifest is written, with the sentence quoted.

### 3.3 Excluded

One spatial series, four organoid series, two bulk series of cultured cells, one developmental series with non-integer counts, and one of paediatric epilepsy surgery. The list is in R1.

### 3.4 Overlaps between series

Two overlaps are likely and neither is confirmed at barcode level: two libraries of one GSE129308 donor appear to be two GSE263468 samples, and 17 libraries of GSE327289 carry the names of GSE268599 libraries. Before anything is pooled, a rule compares barcodes between series and reports shared libraries. Two unrelated libraries share a few barcodes by chance (some tens, for libraries of several thousand cells drawn from one barcode list), so two libraries count as the same only when more than half the barcodes of the smaller are found in the larger. Shared libraries are counted once in a pool. They are also useful: the first pair would give one NeuN-sorted library before and after its authors' cleaning.

Consistent with the first overlap, the public CELLxGENE copy of GSE263468 flags 6,932 of its nuclei as also held in another dataset.

## 4. Inputs

What teammates' pipelines have written on NEMO, with paths, sizes, cell counts and what each object contains, is in `docs/research/R5-team-pipelines-and-pooled-dataset.md`.

### 4.1 What the pipeline starts from

One object per study with raw counts and every deposited cell.

- **Reused.** The custom pipeline has written such objects for seven studies (`results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`): GSE263468, GSE243292, GSE303823, GSE284141, GSE327289, GSE138852 and GSE287652. The four of the first run were opened and checked by the Pan-human Azimuth run (cell counts, integer counts, unique IDs; for GSE263468, equality with the authors' counts on a sample of nuclei). The other three are known from that team's scripts and summaries only. So ingest checks every reused object against its deposit before using it. Each names its study in the file name, the cell IDs and the metadata, and carries a sort column, so none can be given to the blind stage as it is. The pipeline makes a stripped copy (section 10).
- **Loaded by this pipeline.** No team has loaded GSE129308, GSE268599 or GSE146639. They are GEO files only, and the pipeline loads them itself.

### 4.2 What is not reused

- **Teammates' cell-type labels.** No team hid the sort from its annotation step, so none of the existing labels is blind, and most are cluster-smoothed. They are not used.
- **Teammates' merged objects as input to the negative test.** All are after quality control, and two have deleted doublets.

### 4.3 The pool

No object on NEMO is a pool of unsorted studies. The three six-study objects finished overnight contain the depletion-sorted GSE327289, and were made by leaving out the largest dataset, not by selecting unsorted ones. So the pipeline defines the pool itself, as a manifest of studies and fractions (3.2), and builds it from the per-study objects.

One existing object holds the unsorted studies (about 400,000 nuclei) and the NeuN-sorted nuclei (about 239,000) under identical processing: `results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad`. The pipeline does not take it as input, because it is after that team's quality control and its labels were not made blind. The pipeline gets the same property its own way, by putting every per-study object through the same thresholds and the same blind stage (7.3). The object remains useful as a cross-check on counts.

### 4.4 Limits the data impose

- **Genes.** About 9,700 genes are measured in all seven loaded studies; GSE138852 ships 10,850 genes and GSE327289 ships 17,191. Any comparison of expression profiles is restricted to genes measured on both sides.
- **Marker genes in GSE263468.** Its matrix has gene-specific gaps: SNAP25 is detected in 4% of nuclei where SYT1 is detected in 85%, PLP1 in 0.5% where MBP is in 25%, AQP4 in 0.1% and GFAP in 1.1%. The Pan-human Azimuth run traced the cause: the authors' counts are spliced plus unspliced reads, and for these genes the unspliced part is empty. About 3% of the genes that classifier commonly relies on are depleted more than tenfold, and the deposit holds no fuller matrix. Two consequences. A marker panel that leans on those genes would misjudge neurons, oligodendrocytes and astrocytes alike, so each dataset's panel is pruned by the rule in 6.2. And this study's labels rest on weaker input than the others': a few percent of its nuclei receive labels from other organs, which the status rules of 6.4 send to "unresolved".
- **Depth.** GSE263468's Drop-seq libraries sit at about 300 genes per nucleus, and Pan-human Azimuth labels them much less confidently than its 10x libraries (median confidence 0.77 against 0.97 to 0.99; 30% below 0.5 against about 10%). Results are given by chemistry throughout.
- **Mitochondrial genes.** GSE327289 has none in its matrix and GSE263468 has 37 where the others have 13, so a fixed percentage cap means different things in different studies. The gene set is matched before any such cap is applied.

### 4.5 The team's vocabulary and its own evaluation

A teammate's evaluation harness (`evals/tech_eval_test/technical_evals/`, created this morning) scores each pipeline's labels against the authors' labels, nucleus by nucleus, at major-class level. It fixes thirteen class names taken from the `harmonised_class` column of Mrinal's Cell Ontology mapping, and a draft marker panel. Its first results put agreement with the authors' major classes at 97.7% to 99.8%.

This overlaps with the `celltype-concordance` skill. The two differ in that the skill works through the Cell Ontology hierarchy below major class, accounts for every cell including those a pipeline dropped, and puts donor-level intervals on its numbers. This spec's twelve broad classes (6.2) are built on the team's thirteen names. They differ where the team's names overlap one another (its "brain vascular cell" is the parent of three others) and where the sort audit needs a class the harness lacks (perivascular macrophages and other myeloid cells; lymphoid cells beyond T cells).

## 5. Pipeline overview

One Snakemake workflow definition, run in three invocations with a person between them. Each step that does analysis is a skill (section 8); the workflow connects them and enforces the order.

| # | Stage | Reads the key | What happens |
|---|---|---|---|
| 1 | Preflight | No | Free space on the share, container image present, environments built, configuration valid, decision records present. Fails with a message saying what to do |
| 2 | Ingest | Yes | One standard object per dataset: raw counts, every deposited cell, library and donor identifiers. Teammates' prepared objects are reused where they exist and checked against the deposit (cell count, gene count, integer counts); the three GEO-only datasets are loaded. Barcodes are compared between series (3.4) |
| 3 | Blind copy | Yes | Each dataset gets a neutral code and a stripped copy (section 10). Sorted datasets and unsorted studies are coded alike |
| | **Lock 1: configuration** | | A record of hashes: classifier versions and parameters, marker panels, the tables that map each classifier's labels to broad classes, and both rules files (6.2, 7.2). Written before any blind-stage job runs |
| 4 | Blind stage | No | Two per-cell classifiers and the label-free evidence (6.3), on the stripped copies. Fixed parameters, no judgement, no agent |
| 5 | Freeze. **Lock 2: labels** | Leak scan only | Leak scan, then checksums of every label and evidence table. **The run stops here until Mrinal approves unblinding** |
| 6 | Calibration. **Lock 3: measured values** | Yes, to select unsorted material | Everything the scoring rules need that has to be measured, measured on unsorted material only (6.6, 7.12), written to one calibration record and hashed. No sorted cell is scored, and no sorted-against-unsorted contrast is computed, before this record exists |
| 7 | Scoring | Yes | The negative test for each sorted dataset, the comparison with the authors' own labels, and the positive test |
| 8 | Report and audit | Yes | A report per dataset and a summary; an export of the cluster's job accounting; a self-check of the package |

The three invocations: build the decision requests and stop; run to the freeze and stop; calibrate and score. Each lock writes a record holding the hash of the one before (10.2).

**The first run** holds the six studies the team calls `TIER1+TIER2_excGSE263468`, as Mrinal instructed on 2026-11-13: GSE243292, GSE303823, GSE284141, GSE327289, GSE138852 and GSE287652. It is the one set that all three team pipelines have finished, so our labels can be set beside theirs. One of the six holds sorted material (GSE327289); the other five are the unsorted reference for calibration and the pool for the positive test, cut out by the answer key (3.2). **The second run** is GSE263468, both fractions as one coded dataset: the only dataset with sorted and unsorted nuclei from the same donors, and so the one the NeuN tests need. Later runs add the three datasets that still have to be loaded. The rules of lock 1 are not changed between runs except by a new version with its reason recorded, and every result states the version it was scored under.

Four points about this shape:

- **The blind stage contains no judgement.** Blinding hides what the authors claim, not the data: a dataset that is 95% neurons is plainly neuron-enriched to anyone who looks. A classifier with fixed parameters is not influenced by that, and a person or an agent would be. So nothing in stage 4 is decided by either. Mrinal described an agent doing the cell typing without being told what is in the dataset; this replaces the uninformed agent with no agent.
- **Rules are fixed in two steps, on purpose.** What can be decided without data is fixed at lock 1, as values or as rules for deriving a value ("the floor is the 95th percentile across reference donors"). What has to be measured is measured at lock 3, from unsorted material, before any sorted data are scored.
- **No shared normalised dataset is needed.** Each classifier takes raw counts and normalises them itself, as its authors specify. Expression profiles are compared on per-donor sums of raw counts. The one exception is the label-free check of the positive test (7.7), which needs a joint embedding and is therefore run with two integration methods. This departs from Mrinal's description, which assumed a fully normalised pool comes first.
- **Judgement enters only as recorded decisions** (9.4), never inside the blind stage. This pipeline needs four kinds: the answer key (gate and target set per library, assembled from R1's inventory); the mapping of each classifier's whole vocabulary to broad classes; the mapping of the authors' label strings to Cell Ontology terms; and the check of whether a dataset under test is in a classifier's training data.

## 6. The negative sort test

No published method exists for auditing the purity of a sorted single-cell dataset. This design is assembled from three neighbouring literatures: how the authors of such datasets check them, how a rare prevalence is estimated with an imperfect test, and how a rare proportion is given an interval under clustering. The reasoning and every source are in `docs/research/R2-negative-sort-methods.md`. Because nobody has validated the whole procedure, 6.6 calibrates it on our own data before any number is quoted.

### 6.1 What it reports

For each sorted dataset, for each off-target class and for all off-target classes together, by chemistry where a dataset mixes them:

- **Dataset purity, as two bounds.** The lower bound counts cells confirmed as off-target single nuclei. The upper bound adds cells that contain off-target material or could not be placed. No donor interval is put on these, because the deposit is fully observed.
- **Protocol purity, with a donor-level interval**, where the data support one (6.5).
- **Whether each off-target population is detected** (6.7), in how many donors, and the detection limit when it is not. The report never says "absent".
- **The comparison with the authors' own account.** Where the deposit carries the authors' per-cell labels, the `celltype-concordance` skill compares them with ours cell by cell: what each cell was called by each side, and per-class Jaccard with donor-level intervals. Our off-target fraction is set beside the one the authors' labels imply. This answers Mrinal's question of whether blind cell typing recovers the populations the study says are there, and with what confidence.
- **What the deposit had already been through.** If the authors removed clusters or doublets before depositing, the test measures what survived their cleaning, which is a lower bound on what the sort let through.

### 6.2 What is fixed at lock 1

Every choice below moves the headline number, and with a handful of datasets nothing else protects against choosing values that give a preferred answer. Each is written into the rules file, as a value or as a rule for deriving one, and hashed before the blind stage runs.

- **The answer key, per library**: the gate and the target set (3.1).
- **The broad classes.** Twelve, each anchored to a Cell Ontology term taken from the loaded release: excitatory neuron, inhibitory neuron, astrocyte, oligodendrocyte, oligodendrocyte precursor, microglia, other myeloid cell (perivascular macrophage, monocyte), lymphoid cell, endothelial cell, mural cell (pericyte, smooth muscle), fibroblast (including the vascular leptomeningeal cell), ependymal cell. They partition the cells a classifier can place. The team's thirteen names (4.5) map onto them: its "brain vascular cell" is the parent of three of these, and its "T cell" falls under lymphoid. For scoring against a gate, classes are grouped as the gate requires, for example the two neuronal classes together.
- **The mapping from each classifier's labels to a broad class.** A table made on the classifier's whole vocabulary, never on the labels seen in a dataset, and recorded as a decision (9.4). A label from another organ, or one with no place under any anchor, maps to "outside the vocabulary". For Pan-human Azimuth the class is read from the hierarchical label, taking the most specific level that maps to a broad class. Its three "refined" label columns are not used: the run already done shows them unreliable for brain (`code/README.md`).
- **The marker panel for each broad class**, taken from the marker lists the source papers themselves used and from the team's draft panel. A gene is dropped from a dataset's panel when its detection rate in that dataset is less than a tenth of the median detection rate of the other genes in the same panel. This rule needs no labels, and it catches the gene-specific gaps of 4.4.
- **When a call counts as unplaced.** For Pan-human Azimuth: the label is "Unassigned", or its levels do not form one path down to a broad class, or its confidence is below 0.5. That confidence describes the finest label and not the broad class, so the threshold is a convention and 6.8 varies it. MapMyCells cannot decline to label a cell; its correlation measure is recorded and used only in 6.7.
- **The status rules of 6.4**, with their quantiles.
- **Our quality filter**, which defines the second denominator: at least 300 genes, and at most 5% of counts on the thirteen protein-coding mitochondrial genes.
- **The doublet score**: Scrublet, run per library, recorded and never used as a filter in this test.
- **Cell calling**, for the deposits that hold unfiltered droplets (two libraries of GSE146639): one stated rule, applied at ingest. This is the one exception to "filter nothing out".
- **The interval methods and the detection rule** (6.5, 6.7), including how the floor and the detection limit are derived from the calibration, and the donor-concentration value above which a pooled interval is suppressed. That value comes from a simulation that needs no data (6.6), so it is run before lock 1.

### 6.3 Blind stage

1. **Counts.** Start from the least-processed count matrix the deposit offers. Keep library and donor identifiers. Filter nothing out. Every result is later given on two denominators: all deposited cells, and cells passing our quality filter. Glial nuclei carry fewer transcripts than neuronal nuclei, so a quality filter tuned on a neuron-rich library removes glia preferentially and makes a neuron sort look cleaner than it is.
2. **Per-cell labels, unsmoothed.** The primary classifier is Pan-human Azimuth; the second is MapMyCells against the SEA-AD taxonomy (section 8). Cluster-majority labels are not used anywhere in this test: a few oligodendrocytes scattered through neuron clusters disappear under smoothing, and a small mixed cluster is relabelled wholesale. R2 assumed three classifiers, with CellTypist as the third. This spec uses two; the only CellTypist labels that exist are teammates', which are smoothed over clusters and were not made blind. A per-cell CellTypist run can be added later as a third.
3. **Label-free evidence for every cell.** Total counts, genes detected, mitochondrial fraction, the doublet score, and for each broad class the fraction of the cell's counts that fall on that class's marker panel. No ambient-RNA correction is applied before labelling: most deposits lack the empty droplets the good tools need, and the one benchmark with ground truth found reference classification robust to it. That is thin evidence, so 6.6 tests it directly.
4. **Freeze.** The per-cell label and evidence tables are written, checksummed and recorded.

Each classifier labels a cell from that cell's counts alone. For Pan-human Azimuth this is confirmed: 87,470 nuclei labelled in chunks and in one pass received identical labels. It is checked for MapMyCells in the same way before 6.6 relies on it.

### 6.4 Scoring: one status per cell

After unblinding, every cell gets exactly one status. The rules are applied in this order and the first that fits decides, so the statuses partition the deposit.

| Order | Condition | Status | Taken to be |
|---|---|---|---|
| 1 | The primary classifier's call is unplaced (6.2) or maps outside the vocabulary | Unresolved | A low-quality nucleus, or a state the reference has never seen |
| 2 | The primary classifier's broad class is in the target set | On-target | A cell the sort was meant to admit |
| 3 | Off-target call; off-target markers in range; on-target markers not above range | Confirmed off-target single nucleus | A real off-target cell |
| 4 | Off-target call; off-target markers in range; on-target markers above range | Hybrid | A doublet, or an off-target nucleus stuck to on-target material |
| 5 | Off-target call; off-target markers below range; on-target markers present | Unsupported call | A classifier false positive |
| 6 | Any other off-target call | Unresolved | As rule 1 |

The terms in that table:

- **Off-target markers in range**: the cell's marker fraction for the class it was called is at or above the 5th percentile of that fraction among reference cells of the class.
- **On-target markers above range**: its marker fraction for the on-target classes (the largest of them, where the target set has several) is above the 95th percentile of the same fraction among reference cells of the off-target class. Real glia carry some neuronal transcripts, because stray RNA in cortical preparations is mostly neuronal. So the test is "no more than real glia carry", not "none".
- **On-target markers present**: at or above the 5th percentile among reference on-target cells.
- **Reference cells of a class**: cells that both classifiers place in that class, in unsorted material of the same chemistry. Taken, in order of preference, from the dataset's internal control and then from the pool; the report says which. A status resting on another study's distribution is less secure and is flagged. These distributions are measured at lock 3.

Two flags are recorded beside the status and do not change it: the second classifier disagrees on broad class; and an on-target cell carries off-target markers in range, which is how a doublet called on-target shows.

The 5th and 95th percentiles are conventions. 6.8 repeats the scoring at the 1st and 99th, and at the 10th and 90th.

Unresolved cells are never dropped. They are counted, clustered among themselves and described by the genes that distinguish them from on-target cells, so that a reader can see whether they are debris, a known type the classifier missed, or something new.

### 6.5 Estimates and intervals

**Dataset purity.** Lower bound: confirmed off-target single nuclei over all cells. Upper bound: confirmed, hybrid and unresolved cells over all cells. Unsupported calls and the unresolved fraction are reported separately. The same is given for each classifier taken as primary, so the spread between them is visible, on both denominators, and by chemistry.

**Protocol purity.** The donor is the unit, as in the concordance skill, and here each library is also one run of the sorter. The fraction is a ratio over donors with variance from donor-level residuals. Two changes from the concordance design, both because the fraction is near zero:

- The primary interval is Korn-Graubard: Clopper-Pearson on the effective sample size adjusted for the design degrees of freedom. It is the interval written for small expected counts under clustering. It is not guaranteed conservative for us: its own authors found that every method they tried, theirs included, missed more often than nominal when clusters were unequal in size and varied strongly, and our libraries are unequal. The simulation of 6.6 measures this. The Wilson interval on the same effective sample size is reported beside it.
- This family of intervals fails in two situations, and the report switches to donor-level statements in both:
  - *No off-target cells observed.* The variance estimate is zero. The honest statement is about donors: with none seen in D donors, the one-sided 95% upper bound on the fraction of sorts that would show the contaminant is 1 − 0.05^(1/D), which is 18% for 15 donors and 6% for 46.
  - *Off-target cells concentrated in a few donors.* A sort plausibly fails for a whole library at once. When the top donor contributes more than the share fixed at lock 1, the pooled interval is suppressed. The report gives per-donor fractions, the number of donors above a stated fraction with an exact binomial interval, and the pooled estimate with each donor left out in turn.

**Sorted against unsorted, within donor.** Where a dataset has an internal control, the per-donor ratio of the off-target fraction in sorted to unsorted material is reported, with a t interval on its logarithm across donors. It answers "how much did the sort deplete this class". A classifier's sensitivity cancels in it. Its false-positive floor does not, so the ratio is pulled towards 1 when the sorted fraction is close to that floor, and it is read beside the floor. A class with fewer than 30 confirmed cells in the sorted fraction gets no ratio; half a cell is added to both counts of a donor with none.

A correction of the fraction for classifier error (the Rogan-Gladen estimate) is not included. R2 kept it as a sensitivity analysis and noted that its interval is unproven for clustered data. At low prevalence it is governed by the classifier's specificity, which differs between settings.

### 6.6 Calibration: what is measured at lock 3

All of it comes from unsorted material: the dataset's internal control where there is one, otherwise the pool.

1. **Reference distributions** for the status rules of 6.4, per class and chemistry.
2. **The false-positive floor.** Among nuclei the authors labelled as an on-target class, per donor, the fraction that the procedure ends up calling "confirmed" for each off-target class. The floor for a class is the 95th percentile of that fraction across reference donors (the largest value, with fewer than twenty). It needs no new classification: it is read from the frozen tables. It counts the authors' labelling errors as ours, so it is an upper estimate. A study without usable authors' labels does not contribute.
3. **Sensitivity and the detection limit.** Also from the frozen tables, by resampling: nuclei the authors labelled on-target and off-target, from the same donor, are mixed at 0.1%, 0.5%, 1%, 2% and 5%. The detection limit of a class is the smallest true fraction at which the rule of 6.7 is met in 95% of resamples.
4. **Artefacts.** These are new profiles, so they are built (`mixture-builder`) and labelled by the blind-stage rules under the lock 1 configuration: synthetic doublets of an on-target and an off-target nucleus, and on-target nuclei loaded with off-target counts at 5%, 15% and 35% of their total. The report gives the label and status each receives. This is the direct test of how doublets and stray RNA affect the result.

An earlier draft built blank and spike-in count matrices and labelled them again. That is unnecessary, because each classifier labels a cell from its own counts (6.3): the labels would be the same. It also proposed a "strict" blank of cells that both classifiers call on-target, which would have given a floor of zero by construction.

**The interval simulation** needs no data, so it runs before lock 1. On a table of counts by donor and status it extends the concordance skill's coverage study to this regime: true fractions of 0.1% to 5%; 8, 15, 20 and 46 donors; unequal library sizes; contamination spread evenly or concentrated in one, two or a quarter of donors. It reports the coverage and width of each interval and sets the concentration value used in 6.5.

### 6.7 When a population counts as detected

All of:

1. the confirmed fraction exceeds the false-positive floor of 6.6;
2. the confirmed count is at least the detection limit of 6.6, and in any case at least 30 cells, with at least 50 before a fraction is quoted as a number. The 30 and 50 are conventions: R2 took them from a rare-event flow cytometry guideline it read only in abstract;
3. the confirmed cells form a group: clustered with the hybrid and unresolved cells, they separate from on-target cells, and the genes distinguishing them are the class's known markers;
4. the second classifier agrees on broad class for most of the confirmed cells. This rule is skipped, and the report says so, for a class the second classifier's reference does not contain. The SEA-AD taxonomy is believed to lack lymphoid cells, pericytes and smooth muscle as classes of their own; its class list is checked when the mapping of 6.2 is made.

The finding is then qualified by donors: "in k of D donors". Presence in one donor is a true finding about the dataset and no evidence about the protocol. A protocol-level claim needs the lower Korn-Graubard limit to exceed the false-positive floor, with the pooled interval not suppressed.

Classifier agreement is the weakest of the four. The classifiers' references overlap, so marker evidence (rule 3) is the independent line.

### 6.8 Controls

- **Positive control.** GSE263468 has NeuN-sorted and unsorted nuclei from the same donors, through the same sorter. By the authors' labels its unsorted nuclei are 36.4% non-neuronal and its sorted nuclei 0.86%, with astrocytes and oligodendrocytes about equal in the sorted fraction (971 and 853 nuclei). The pass line: the off-target fraction in the sorted nuclei must be at least ten times lower than in the unsorted nuclei of the same donors. If it is not, the method is wrong. This line is not blind: the Pan-human Azimuth run already done has been tabulated by fraction (34.0% and 1.6% of nuclei not called neurons), so it is known in advance that the classifier's raw calls pass. What is not known is how the status rules, the second classifier and the floor change the picture.
- **Sensitivity analyses.** The headline under each classifier taken as primary; the confidence threshold at 0.3 and 0.7; the status quantiles of 6.4 moved in both directions; our quality filter on and off; Drop-seq libraries in and out.

### 6.9 What this test cannot do

- It cannot tell whether off-target nuclei that passed a gate resemble ordinary nuclei of their type. It compares the two and reports any systematic difference as a finding.
- It cannot see cells the authors removed before depositing.
- Its false-positive floor rests on the authors' labels of unsorted material, which are not ground truth.
- Its detection counts are conventions until the calibration replaces them.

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

The positive test has its own rules file, fixed in the same two steps as the negative test's (section 5).

- **Fixed at lock 1**, because they need no data: the label levels tested and which is primary (8); the rule that places a cell in the target set; the quality thresholds (at least 300 genes, the rule the authors of GSE263468 used, with every analysis repeated at 500); the smallest unit and the smallest subtype that can be assessed; the half-count added where a subtype has no cells in a unit; the margin; the reference for relative capture; how genes are chosen in 7.9; and the adjustment for testing many subtypes (Benjamini-Hochberg, within a label level).
- **Measured at lock 3**, from unsorted material only, before any sorted-against-unsorted contrast is computed: which label levels and which chemistries are stable enough to use (7.12); the gene lists of 7.9 and whether its centring step is kept; the marker's ranking (7.8); and the smallest depletion the comparison between studies can detect.

The scoring code puts every study through the same contrast, sorted or not.

The margin is Mrinal's parameter. The default is twofold: a subtype is "captured" if the 95% interval of its relative capture lies above one half, "depleted" if it lies below, and "inconclusive" otherwise. No literature supports any particular value; above twofold a subtype still supplies at least half its cells. For the comparison between studies the margin is the larger of twofold and the smallest depletion that comparison can detect (7.12), since a margin finer than the data can resolve would make every verdict inconclusive.

### 7.3 Making the two sides comparable

Each item below is a route by which a difference between studies, or in processing, becomes an apparent effect of the sort.

- The same classifier, version and reference on both sides, per cell, from the blind stage: MapMyCells for subtypes (section 8).
- The same quality thresholds on both sides.
- The same doublet handling on both sides: cells above the doublet threshold are left out of the compositions on both. This differs from the negative test, where a doublet is evidence and nothing is removed.
- One rule for the target set, which must not rest on the gate's own marker. As a check that does not come from the classifier, the pipeline looks among cells *outside* the target set in the unsorted material for groups expressing pan-neuronal genes. If the classifier sends low-NeuN neurons outside "neuron" on both sides, the test would pass falsely.
- Matching by restriction, since with so few studies nothing can be adjusted for in a model:
  - *Region*, in five groups: frontal (BA9, BA46, prefrontal and frontal cortex), parietal (BA7), occipital (BA17, V1, V2), temporal (BA20, middle temporal gyrus) and entorhinal.
  - *Chemistry family*: 10x with 10x, Drop-seq with Drop-seq.
  - *Pathology*, in three groups from each study's own donor table (low, intermediate, high). The comparison is run on all donors and on low-pathology donors alone.
  - *Nuclei with nuclei.* Where the sorted side is whole cells or cell bodies (GSE146639, GSE129308), the difference in what was sequenced is added to the difference between studies, and 7.6 limits what is said.

The output is one count table: study, donor, region, chemistry, library, fraction, and the label at each level. Compositions are formed within the target set, per donor.

### 7.4 Positive control

The same estimator is run on the full composition. For a NeuN gate the glial classes must come out strongly depleted relative to neurons. By the authors' labels in GSE263468 the factors are about 100 for oligodendrocytes, 90 for their precursors, 55 for microglia and 35 for astrocytes. The pass line: each of those four classes depleted at least tenfold. If the method cannot show that, nothing else it reports is read.

### 7.5 Paired comparison within a study (primary)

GSE263468 is a paired experiment: for 82 combinations of donor, region and chemistry, both the sorted and the unsorted fraction were sequenced, and both passed the same sorter, so the gate is the only difference. This is the primary analysis.

- **Strata.** The 26 units on 10x chemistry (21 donors) are primary. The 56 Drop-seq units are reported beside them and combined only if they agree: those libraries sit at about 300 genes per nucleus, and whether subtype labels are stable at that depth is measured first (7.12).
- **Two estimators, both reported.** A simple one: per donor, the difference between fractions in each subtype's log-ratio share, then the mean over donors with a t interval. And a model: the same quantity in a mixed model with precision weights from the counts and random effects for donor and for donor-by-region (the crumblr method). A verdict is given only where the two agree.
- **Per subtype, at each label level:** relative capture with its 95% interval, adjusted for the number of subtypes tested; the upper bound on absolute capture; and the verdict against the margin. The upper bound divides by the best-captured subtype, and the largest of many noisy estimates runs high, so the bound overstates loss; it is given with that caveat.
- **The null.** The same estimators on pairs of unsorted libraries from one donor, region and chemistry. R3 counted 26 such units; which chemistry they are is checked first, because a null drawn mostly from Drop-seq would not describe the primary stratum. This shows how much two libraries differ when no gate does. It does not cover one thing a gate changes besides composition: the stray RNA in the two fractions differs, which can shift labels. That is checked separately, by comparing classifier confidence between fractions, subtype by subtype.
- **By pathology group.** With 7, 6 and 8 donors on 10x this is an estimate, not a test.

Whether each unit is one suspension and one sorting session is not yet confirmed and is checked against the paper's sample sheet. The result describes this study's gate.

### 7.6 Comparison between studies (secondary)

For a sorted dataset without an internal control, the only comparison is with other studies. It is weaker, and the report says so in its wording.

- **Display.** Per subtype, the sorted study and every unsorted study on one axis, each with a donor-level interval.
- **Placebo contrasts.** Each unsorted study in turn is treated as if it were the sorted one. The sorted study's deviation is placed among those. With K unsorted studies the smallest p-value this can reach is 1/(K+1), so no significance is claimed.
- **Wording.** "Outside the range of the unsorted studies and beyond the margin", or "within it". A prediction interval is given only with four or more unsorted studies, and only once the simulation of 7.12 has shown what its coverage is at that size; until then its coverage is stated as unverified.
- **The whole composition.** The distance between the sorted study's composition and the centre of the unsorted studies, in log-ratio space, placed among the same distances for the placebo contrasts. An abundance-weighted Jaccard index is shown beside it.
- **Calibrated by GSE263468** in three ways: how large a pure study effect is (its unsorted fraction against the other unsorted studies) beside a pure gate effect (7.5); a known-answer test (its sorted fraction against the other studies, with its own unsorted fraction withheld, scored against 7.5); and which subtypes to expect depleted in another NeuN-sorted dataset.

What this means per dataset:

| Dataset | Unsorted studies of the same region among those loaded | What the positive test can say |
|---|---|---|
| GSE263468 | Its own unsorted fraction; for the known-answer test, three frontal studies | The paired comparison, in full |
| GSE129308 | Four frontal (three studies and the unsorted frontal nuclei of GSE263468) | Comparison between studies, on the eight control donors' libraries only, and flagged as cell bodies against nuclei. In the Alzheimer's donors a second gate (the tau antibody) changes the composition by design |
| GSE268599 | Frontal: four. Entorhinal: two, both flagged. Occipital: one. Temporal: none | Comparison between studies, region by region where a comparator exists. Its target set is a complement, so there is a separate answer for each class in it |
| GSE327289 | Temporal: none | Nothing yet. It waits for an unsorted temporal-cortex study to be loaded (GSE188545 is the nearest) |
| GSE146639 | Not applicable | A description and no verdicts. It is whole cells against a pool of nuclei, and the Cell Ontology has no terms for microglial states |

### 7.7 A check that does not use the labels

If the classifier mislabels a subtype, every result above inherits the error, and a loss inside a subtype is invisible to all of them. So within a study the two fractions are embedded together and neighbourhoods of cells are tested for a difference in abundance between fractions (the Milo method, with donor as a blocking factor). Across studies, the sorted dataset is mapped onto an embedding built from the unsorted studies and the placebo logic of 7.6 is applied. Before any result is read, the report shows how well the unsorted studies mix with one another, how many cells map poorly on each side, and whether the result survives a second integration method.

Two details decide whether this step can work at all. Within a study, the embedding is corrected for donor and not for library: each library is one fraction, so correcting for library would remove the very difference the step looks for. Across studies, each placebo study is mapped onto an embedding built without it, as the sorted study is; otherwise a study that helped build the embedding maps better than one that did not, and a difference is manufactured.

### 7.8 The gate's marker

One line of evidence has a mechanism: subtypes that express little of the gate's marker should be the ones the sort loses. Before the sorted data are examined, the pipeline records each subtype's expression of the marker's transcript (*RBFOX3* for NeuN) in the unsorted material, as a ranking. That ranking is then tested against measured relative capture in GSE263468. Only if it predicts capture there is it used as supporting evidence for other NeuN-sorted datasets.

It is a prediction about subtypes and not a way to gate individual nuclei: the one study that measured protein and transcript in the same nuclei found them inversely related. The transcript's detection in each dataset is checked first (4.4).

For the other gates this line of evidence is weaker or untested. In a depletion the logic reverses: target cells that carry a depletion marker's transcript (*RBFOX3*, *OLIG2*) are the ones the gate would lose. For the MAP2 and microglia gates the same logic would use *MAP2*, *ITGAM* and *PTPRC*, and R3 found nothing that tests it. So the marker column of 7.11 is filled for NeuN gates only once validated, marked "untested" for depletions, and left out elsewhere.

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

Every donor is thinned to the same number of target-set cells, repeatedly. A subtype counts as present on a side when it has at least ten cells in each of at least three donors after thinning; both numbers are conventions fixed at lock 1. The report gives coverage first (the share of subtypes present in the unsorted material that are present in the sorted material), then the subtypes found on one side only, then the Jaccard index of the two subtype lists. Each carries an interval from leaving out one donor of the sorted side at a time, and its place among the placebo contrasts. A subtype with no cells is "absent" only if the upper limit of its relative capture is below the margin; otherwise it is "not assessable".

The per-class Jaccard index of the `celltype-concordance` skill does not carry over to this test. There it compares two labellings of the same cells. Here the two sets share no cells, so the only sets that can overlap are lists of subtypes.

### 7.11 Putting it together

One row per subtype: relative capture and verdict; the label-free result; whether the marker predicted it; whether the profile matches; whether the result holds at the parent label and at a stricter quality threshold.

"Missed by the sort" is said only when a subtype is depleted in a paired comparison, or outside the range of the unsorted studies and beyond the margin, **and** the label-free check agrees. Whether the marker predicted it is stated beside the finding. Anything less is reported as a difference of unknown cause.

### 7.12 What is measured before any result is relied on

The first five use unsorted material only and belong to lock 3. The sixth needs the paired result and is reported with it.

- **What the comparison between studies can detect.** Remove a chosen fraction of one subtype from one unsorted study and see whether 7.6 finds it. The expectation is that only a several-fold depletion is detectable. This sets the margin for that comparison (7.2).
- **What the prediction interval's coverage is** with as few studies as we have, simulated from the spread between the unsorted studies.
- **Whether labels are stable at low depth.** Thin 10x nuclei to Drop-seq depth, label them again, and compare. This decides whether the Drop-seq units and the finer label levels are used at all.
- **How tight the null is** (the unsorted pairs of 7.5).
- **Whether centring within study helps** (7.9).
- **Whether the marker predicts capture** (7.8).

### 7.13 What this test cannot do

- It cannot see a loss that is the same in every subtype.
- It measures capture against another preparation, not against tissue. Unsorted nuclei have their own selection: isolation and quality control favour nuclei rich in RNA.
- The classifiers' references are not independent of the sort. The Allen references, the SEA-AD taxonomy among them, were built mostly from NeuN-sorted nuclei, so a type the gate loses is thin in the reference too. A second classifier does not cure this. The low-confidence fraction is compared between sides, and the label-free check of 7.7 is the safeguard.

## 8. Skills

Each skill does one task, follows the ClawBio rules (`AGENTS.md` in the ClawBio repository: the template, tests written first, synthetic demo data, `--input`, `--output`, `--demo`, a report, a machine-readable result and a reproducibility bundle), and contains nothing specific to this project or to the Crick. Every skill that works on cells accepts a table of cell IDs, so it can be run on any subset.

| Skill | Task | Takes | Gives | Used in | State |
|---|---|---|---|---|---|
| `paper-celltype-extractor` | Record what a study's authors published about their cell types | Paper, supplements, deposit metadata | Table of cell types with counts and sources | The answer key's account of what the authors report | Exists |
| `celltype-ontology-mapper` | Map cell-type labels to Cell Ontology terms | Label table, ontology release, curations | Mapping set with review status | The label-to-class tables of 6.2; the authors' label strings | Exists (0.2.2) |
| `celltype-concordance` | Compare two labellings of the same cells | Two per-cell label tables, mappings, donor per cell | Per-cell comparison, per-class Jaccard with donor-level intervals | Stage 7: ours against the authors' (6.1) | Being built |
| `dataset-blinder` | Make a stripped, coded copy of a dataset and a sealed key; scan a folder for leaks | Counts object, list of what identifies it | Blinded copy, ID map, key commitment, leak report | Stages 3 and 5 | New |
| `celltype-azimuth` | Label every cell with Pan-human Azimuth | Raw counts | Per-cell labels at each level, confidence, Cell Ontology terms | Stage 4 | New. The scripts of the run already done are its starting point |
| `celltype-mapmycells` | Label every cell with Allen MapMyCells against a named taxonomy | Raw counts, taxonomy files | Per-cell labels at each level, the tool's quality measures | Stage 4 | New. A teammate's skill already wraps the tool; this one is per cell with no cluster smoothing |
| `cell-evidence-profiler` | Label-free evidence for every cell | Raw counts, marker panels, library per cell | Counts, genes, mitochondrial fraction, doublet score, marker fraction per class | Stage 4 | New |
| `mixture-builder` | Build count profiles of known composition | Counts, a cell selection, a recipe | Synthetic doublets and cells loaded with foreign counts, with a truth table | Stage 6 (6.6, item 4) | New |
| `sort-purity-audit` | The negative sort test (section 6). Two modes: *calibrate* measures the reference distributions, floor and detection limit from unsorted material; *score* applies them | Frozen labels and evidence, label-to-class tables, the key, the rules file; for *score*, the calibration record | Calibration record; per-cell status, both purities with bounds and intervals, detection calls | Stages 6 and 7 | New |
| `expression-profile-correlator` | Compare expression profiles of matching cell groups (Mrinal's "correlation mapper", 7.9) | Raw counts; study, donor and group per cell | Per-donor profiles, similarity between groups, baselines, a verdict per group, the genes that differ | Stages 6 and 7 | New |
| `neighbourhood-abundance` | Test for a difference in abundance between two sets of cells without using labels (7.7) | An embedding of both sets, donor and set per cell | Neighbourhoods that differ, the cells in them, mixing diagnostics | Stage 7 | New. The embedding comes from the existing ClawBio skill `scrna-embedding` |
| `sort-completeness-audit` | The positive sort test (section 7). Two modes, as above | The count table of 7.3, the key, the rules file, the outputs of the two skills above | Calibration record; relative capture per subtype with intervals and verdicts, the positive control, the null, the marker test, subtype presence, the synthesis table | Stages 6 and 7 | New |

**Two classifiers, and what each is for.**

- *Pan-human Azimuth* is the primary for broad classes. No team has used it, it labels each cell independently, and it ships its own mapping to the Cell Ontology. It does not resolve cortical neurons into subtypes on the ontology: in the run already done, 57% of nuclei map to plain "neuron" at its finest level.
- *MapMyCells against the SEA-AD taxonomy* is the second opinion for broad classes, and the source of subtypes for the positive test: its subclass level (24 subclasses) is the primary subtype level, and its supertype level is used only if 7.12 shows it stable. Both sides of every comparison in section 7 carry labels from this one classifier, so they are compared by name and need no ontology mapping. Its reference file is on NEMO in a teammate's run folder (263 MB); the pipeline takes its own copy, with a checksum, because the blind-stage container cannot see that folder.

**Whether a dataset under test is in a classifier's training data** inflates agreement, and no pipeline can check it. It is a recorded decision per classifier and dataset (9.4). What is known so far: for Pan-human Azimuth, the agent that ran it found none of the four studies of the first run in the training corpus, verifying part and inferring the rest from dates; the same search found that GSE129308 is in the public collection the corpus drew on, so overlap is possible there. For SEA-AD, the reference is a different cohort, but it was built mostly from NeuN-sorted nuclei, so it is not an independent safeguard against a type the gate loses (7.13).

**What is not a skill:** loading each GEO deposit (specific to each deposit, so it lives in the workflow), the barcode comparison between series, and the locks, approval and audit steps (which are about the order of events).

**Order of building:** `dataset-blinder`, `celltype-azimuth`, `celltype-mapmycells`, `cell-evidence-profiler`, `mixture-builder` and `sort-purity-audit` first, because the negative test needs all six. The three positive-test skills next.

`sort-completeness-audit` fits its model with an R package (crumblr). The project's container has R; whether it has this package is checked in the first test jobs (9.6). Where it is not available the skill reports the simple estimator alone and says so. R packages are pinned by their own lock file, beside the Python ones.

The skills are built on separate branches of the local ClawBio repository and brought together on one integration branch. The workflow pins that branch's commit, and every receipt records it.

## 9. Workflow and execution on NEMO

The reasoning, the cluster facts and what was tested are in `docs/research/R4-workflow-and-reproducibility.md`. Nothing in this section has run on NEMO yet. Section 9.6 lists what a first set of small test jobs must settle.

### 9.1 Two things that constrain everything

- **The project share can fill up.** It was completely full on the morning of 2026-11-13 (42 GB free of 7.0 TB at 09:39 UTC) and had been cleared by about 10:15 (3.6 TB free). A write that hits the limit leaves a truncated file. The pipeline checks free space before it starts and before each large write, verifies what it wrote, and keeps its own footprint small (9.5).
- **The cluster is down for maintenance on Monday 16 November, 10:00 to 18:00.** A job whose time limit crosses Monday 10:00 will not start until that evening.

### 9.2 How it runs

- **Snakemake is installed by us**, version 9.27.1 with the Slurm executor plugin 2.8.0, pinned in a lock file. NEMO's own modules stop at version 7.
- **The controlling process is one small Slurm job**, started by a script `run_on_nemo.sh`. It runs on the host, because the project's container has no Slurm commands. It is not run on a login node.
- **Each rule is its own Slurm job, and the rule's command calls the project's container launcher.** Each step asks for what it needs, and each leaves its own record in the cluster's accounting. Jobs of six hours or less on the `ncpu` partition are moved to a set of nodes reserved for a list of accounts that includes ours, provided the partition is named explicitly. So rules name it, and are kept under six hours wherever that is honest.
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

The decisions this pipeline needs:

- the answer key, per library (10.3);
- the table from each classifier's whole vocabulary to broad classes (6.2), for Pan-human Azimuth and for the SEA-AD taxonomy;
- the mapping of the authors' label strings to Cell Ontology terms, for the comparison of 6.1. Pull request #8 holds it for the labels printed in the papers of the four Tier 1 studies. The strings in the deposits often differ from those, and the Tier 2 studies are not covered, so the remainder is still to do;
- for each classifier and dataset, whether the dataset is in the classifier's training data (section 8).

### 9.5 Keeping the footprint small

- The large things the pipeline writes are: a stripped copy of each dataset (about the size of its counts, 0.6 to 4.3 GB for the first seven); an ingest object for each dataset it has to load itself; one software environment per classifier (about 3 GB each) and the SEA-AD reference file (263 MB); the artefact profiles of 6.6, which are small; and the embeddings of 7.7.
- Stripped copies are kept until calibration has run, because the artefact profiles are built from them, and are then removed.
- Label and evidence tables are compressed tables, not copies of the expression data. The run already done produced under 20 MB of label tables for 813,010 nuclei.
- No private download cache is kept.
- The team's rule that nothing on the share is deleted needs one stated exception: Snakemake removes its own incomplete outputs. That is confined to this pipeline's run folder.

### 9.6 What the first test jobs must settle

Small jobs, a few minutes each, before anything is built on the answers:

1. Whether a job on a compute node can submit jobs. This decides between per-rule jobs and one allocation.
2. Whether, with the container restricted to the blind folder, the raw data and the key are really out of its reach. This decides whether the blinding design holds as written.
3. Whether the launcher works inside a job submitted by the Slurm plugin, and what thread count the container then sees.
4. Whether the controller environment builds on the host.
5. Whether the container's R has the crumblr package, or can install it.

The time and memory each rule needs are measured when the whole graph first runs on NEMO on synthetic data and on the smallest dataset. A starting point exists: Pan-human Azimuth labelled 424,528 nuclei in 12 minutes with 8 CPUs and under 13 GB.

### 9.7 Testing without real data

Format and lint checks; a dry run on a test configuration; dry-run tests of each gate (a missing decision stops the run, a stale decision is refused, unblinding without approval is refused, a planted accession is caught by the leak scan); unit tests of helper code; the scoring rules run on fixture label tables with a planted answer; then the whole graph on a small synthetic dataset, on a laptop and on NEMO. The synthetic dataset has three small "studies", one of them "sorted" with a known number of off-target cells planted.

A mock classifier is not added: it would test a path the real run never takes. Whether the real classifiers label synthetic profiles sensibly is unknown, so the whole-graph test asserts on plumbing for the cell-typing rules and on numbers only for the scoring rules.

## 10. Blinding

### 10.1 What is hidden, and from what

The answer key holds, per library: which accession a code stands for, the gate, the target set, and what the authors report. The blind stage (stage 4 of section 5: the classifiers and the evidence profiler) must be unable to read it or anything that reveals it. Stages 2 and 3, the leak scan, and everything from calibration on read the key; they are deterministic rules and none of them assigns a cell type.

Instruction alone has already been shown not to be enough here. No team hid the sort from its annotation step. The Pan-human Azimuth run already done read its inputs through a filter that lets the sort column through, its agent was told one dataset's gate, and its summaries are broken down by sort fraction. Its labels cannot have been affected, because the classifier takes no metadata and its parameters were not tuned. But two honest consequences follow:

- The pipeline regenerates those labels under the mechanism below, and reports how far the two sets agree. They should agree almost everywhere; they may not be identical, because the stripped copy changes cell order and gene naming and the classifier's arithmetic can vary with thread count.
- The rules of lock 1 are being written by people who have already seen that run's broad result for GSE263468 (6.8). The lock still does its job for everything not yet seen: the status rules, the second classifier, the calibration, and every other dataset.

### 10.2 Mechanism

1. **Neutral codes.** Datasets are `D01`, `D02` and so on, assigned in a random order from a recorded seed. Codes are the only dataset identifier in rule names, file paths, logs and job names on the blind side. A dataset whose libraries differ in gate, such as GSE263468, is one code: the blind stage cannot tell its fractions apart.
2. **A stripped copy built from a list of what is kept**, not of what is removed. It holds raw counts; gene identifiers in one common namespace; cell IDs rewritten as code plus a running number, in shuffled order; and library and donor identifiers recoded to opaque values, which the blind stage needs for per-library doublet scores. Nothing else: no other metadata, no embeddings, no stored colours, no extra layers.
3. **The container cannot see the rest.** The run folder has a `blind/` tree and a `sealed/` tree. Blind-stage rules start the container with only `blind/` visible. The original data, teammates' results and `sealed/` are outside it. Everything a blind-stage job needs (environments, skill code, reference files, scripts) therefore lives under `blind/`. Whether this holds on NEMO as designed is the second question of 9.6.
4. **A leak scan**, with a stated scope so that it can pass. It covers the names of files and folders under `blind/in` and `blind/out`, the text fields inside each stripped object other than its gene table, and the blind-stage logs and receipts. It does not cover environments, skill code, reference files or marker panels. It looks for whole tokens, without regard to case: accessions, the authors' surnames, the original sample and library identifiers of four characters or more, and words for the sort ("NeuN", "FANS", "sorted" and the like). Gene symbols are not on the list, because the gates' markers are genes present in every object. Bare numbers are not on it either; that the original donor numbers are gone is covered by a test of the recoding.
5. **Three locks** (section 5), each a record holding the hash of the one before: configuration, before the blind stage runs; labels, at the freeze; measured values, before any sorted data are scored. The frozen tables are write-protected.
6. **Unblinding needs Mrinal's recorded approval**, which quotes the hash of the labels lock. If the hash differs from what is on disk, calibration and scoring refuse to start. Scoring re-verifies the frozen files before using them.
7. **A commitment to the key.** The key's hash is recorded when the stripped copies are made, so anyone can later check that the key revealed is the key that was used. The key file carries a random line, so the hash cannot be reversed by trying candidate keys.

The lock records, the cluster's own job accounting and the Git history together show that things happened in that order.

### 10.3 Judgement on the sealed side before the freeze

Some choices have to be made with the key in hand before the labels are frozen. Each is either a mechanical rule fixed at lock 1 or a recorded decision (9.4), so that none can be shaped by a result:

- **The answer key itself**, assembled from R1's inventory: a decision record, reviewed by Mrinal.
- **Cell calling** for unfiltered deposits, and **the pruning of marker panels**: rules fixed at lock 1 (6.2).
- **Which sorted fraction each GSE268599 library is.** No file records it. Assigning it from each library's composition and then scoring purity against that assignment would be circular. So the dataset is scored on the team's stated assumption that all 146 libraries are the depleted fraction, the result is reported as conditional on that assumption, and libraries that look like the other fraction are listed as a finding and not removed. The better fix is to ask the authors (section 13).

### 10.4 What this cannot guarantee

- A dataset can be recognised without its name: by its cell count, its gene list, or the expression values themselves.
- The composition is visible to anything that looks at the data. That is why the blind stage has no judgement in it.
- Compute nodes can reach the internet, node-local temporary space is shared with other jobs, and anyone running as the same user on NEMO can read the original data. The mechanism binds the pipeline's jobs, not a person or an agent with a shell.
- This repository unblinds whoever reads it: the research reports, this spec and the log name every dataset and its gate. So no claim is made that the agents who build or operate the pipeline are blind. The claim is narrower: the cell-typing computation ran on stripped copies, under a configuration fixed beforehand, and nothing in it was chosen by anyone who knew the answer.
- Mrinal and the orchestrating agent are not blind.
- A re-run after unblinding is blind only mechanically.

## 11. The documentation package

One folder holds everything needed to understand, check and re-run the work: `papers/results/meta_data/sort_audit/` in the project repository. It sits there because the team's sandbox settings keep its analysis agents out of `papers/results/`, and this package says what each dataset was sorted for.

| Part | Holds |
|---|---|
| `README.md`, `docs/START_HERE.md`, `docs/HOW_TO_RUN.md` | What this is and what state it is in; the reading order for a newcomer; how to run the smoke test and a real run, what to do at each stop, how to resume, how to add a dataset |
| `docs/context/` | What every agent was told about the project, what was observed on NEMO, and Mrinal's requests as made |
| `docs/prompts/`, `docs/handbacks/` | Every brief and every message sent to an agent, and every agent's final message, verbatim, regenerated from the session record by `tools/archive_prompts.py` |
| `docs/research/`, `docs/spec/`, `docs/plan/` | The research reports; this spec and the independent review of its first draft; the implementation plan |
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

A formal provenance export (RO-Crate) is not part of this design. R4 found a Snakemake plugin for it that is days old; the plain files above carry the audit trail, and an export can be added later if the package is to be deposited somewhere that asks for one.

## 12. How the work is divided between agents

After Mrinal approves this spec, an implementation plan is written (one task per row below, with the files, tests and checks for each), and he reviews that too. The division it will follow:

| Wave | Agents | Work | Depends on |
|---|---|---|---|
| 0 | One | The first four test jobs of 9.6 on NEMO, and the controller environment | Nothing |
| 0 | One, reviewed by Mrinal | The answer key, per library, as a decision record. The two rules files, the marker panels and the pool manifest | Nothing |
| 1 | One per skill, in parallel, each on its own branch of the local ClawBio repository | `dataset-blinder`, `celltype-azimuth`, `celltype-mapmycells`, `cell-evidence-profiler`, `mixture-builder`, `sort-purity-audit` | Nothing. Each is built and tested against synthetic data and the input and output formats fixed in the plan |
| 1 | One | The workflow skeleton on the synthetic dataset: preflight, the ingest checks, the stripped copy, the three locks, the approval, and the tests of each gate | Nothing |
| 2 | One | The label-to-class tables for both classifiers and the training-data checks, as decision records | The classifiers' vocabularies, from the wave 1 skills |
| 2 | One | The interval simulation for fractions near zero (6.6) | The statistics module of `sort-purity-audit` |
| 2 | One | Connect the skills into the workflow. Whole graph on synthetic data, on a laptop and then on NEMO, where the time and memory of each rule are measured | Waves 0 and 1 |
| 3 | One | The first run, to the freeze: lock 1, the blind stage and the freeze for the six studies of `TIER1+TIER2_excGSE263468`. Stops for approval. GSE263468 follows as the second run | Wave 2 |
| 3 | One per skill | `expression-profile-correlator`, `neighbourhood-abundance`, `sort-completeness-audit` | Nothing; built against synthetic data |
| 4 | One | Calibration, then the negative test and the comparison with the authors' labels for GSE263468 and GSE327289; the report | Approval to unblind |
| 5 | One | The positive test for GSE263468: the measurements of 7.12, then the paired comparison | Wave 4 and the wave 3 skills |
| 6 | As needed | Loaders for GSE129308, GSE268599 and GSE146639; later runs in the order of 3.1; the comparison between studies | Wave 5 |

Rules for every agent:

- Its brief, every later message to it, and its final message are archived verbatim.
- It writes tests first, and its report separates what it ran from what it inferred.
- Each skill is reviewed by a second agent that did not write it, and the statistics of `sort-purity-audit` and `sort-completeness-audit` by one briefed as a statistician. Reviews are archived with the code.
- On NEMO it writes only inside the run folder, keeps to stated job sizes, checks free space, and never touches another team's files or jobs.
- Code reaches NEMO as an archive of one commit, with its hash recorded and checked on arrival. Nothing is pasted over a terminal.
- The agents that build skills work from synthetic data and are not given the answer key. The agents that assemble the key and that operate the pipeline on NEMO know it; blindness is a property of the computation (10.4), and those agents choose nothing inside the blind stage.

## 13. Decisions for Mrinal

Each has a default, which is what the spec above assumes. The first eight change what you asked for; the rest are choices.

| # | Question | Default in this spec |
|---|---|---|
| 1 | **The positive test answers "was capture uneven across subtypes", not "did the sort capture every neuron"** (7.1). The second cannot be answered from sequencing data. Is the first what you need? | Yes |
| 2 | **The primary positive analysis is GSE263468's own paired fractions.** The comparison with a pool of other studies is secondary and descriptive, because one sorted study against three to eight unsorted ones cannot support a significance claim (7.6). You described the pool as the main route | Paired first, pool second |
| 3 | **"The pool."** You have said to use `TIER1+TIER2_excGSE263468` first, and the first run holds those six studies, with GSE263468 as the second run. No object on NEMO is a pool of unsorted studies: the six-study objects teammates finished overnight include a sorted dataset (GSE327289) and leave out GSE263468. So this pipeline starts from the per-study objects and cuts the unsorted reference out of them with the answer key, with "unsorted" meaning no selection for a cell type (3.2) | As stated |
| 4 | **No normalised pool comes first** (section 5) | As stated |
| 5 | **No agent does the cell typing.** You described an agent typing each dataset without being told what is in it. The spec uses fixed classifiers on stripped copies instead, because an agent can see that a dataset is mostly neurons however little it is told (section 5) | No agent in the blind stage |
| 6 | **The expression-profile comparison is a check that a label means the same on both sides, not a test of completeness** (7.9). A perfect sort still shifts profiles | As stated |
| 7 | **Where the Jaccard index is used.** With donor-level intervals, in the comparison of our labels with the authors' on the same cells (6.1). In the positive test only for lists of subtypes, with intervals from leaving out one donor at a time (7.10), because the two sets there share no cells | As stated |
| 8 | **The margin** for calling a subtype captured or depleted (7.2) | Twofold |
| 9 | **Two classifiers**: Pan-human Azimuth for broad classes, MapMyCells against SEA-AD as second opinion and for subtypes (section 8) | As stated |
| 10 | **Order of datasets** (3.1): GSE263468, GSE129308, GSE268599, GSE146639, GSE327289 | As stated |
| 11 | **GSE268599.** Nothing records which sorted fraction its 146 deposited libraries are. Will you ask the authors? | Score it on the assumption that all are the depleted fraction, and say so (10.3) |
| 12 | **Where the controlling process runs on NEMO** (9.2): one small, long-running Slurm job. If compute nodes cannot submit jobs, one allocation. A controller on a login node is not used unless you agree to it | As stated |
| 13 | **You approve the answer key, and each unblinding** by a signed record that quotes the hash of the frozen labels (10.2) | As stated |
| 14 | **Publishing the skills.** They are written for ClawBio, which is public. So far everything is on local branches, with copies in the project repository | Copies in the project repository now; pull requests to ClawBio when you say |
| 15 | **The teammate's evaluation harness** (4.5) overlaps with `celltype-concordance`. Should the two be lined up with its author? | Adopt its class names where they fit, as done here, and raise it with the team |
| 16 | **Space on the share.** It filled completely overnight and had been cleared by mid-morning on 2026-11-13. Nobody is known to own it | Keep this pipeline's footprint small and check before each large write (9.5) |
