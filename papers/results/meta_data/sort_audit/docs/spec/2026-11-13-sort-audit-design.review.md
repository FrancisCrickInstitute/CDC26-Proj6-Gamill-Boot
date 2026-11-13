# Independent review of the sort-audit design spec

Reviewed: `docs/spec/2026-11-13-sort-audit-design.md` (draft of 2026-11-13, 10:02).
Reviewer: a sub-agent with no earlier exposure to the project. Written 2026-11-13.

## What I read, and what I did not

- **Read in full:** the spec; `project-context.md`; `user-requests.md` (the long message in full, not the truncated line); `nemo-facts.md`; `log.md`; R1 (the report, and the region, chemistry and class columns of its `.tsv`); R2; R4; R5; R3 except its source list, which I skimmed.
- **Searched, not read:** `docs/prompts/` (for the Azimuth output columns and the mapper version only).
- **Not opened:** NEMO, the project repository, ClawBio, any paper or web page. Every claim below about the literature or the data is taken from the reports, not checked against the original.
- **Nothing edited** except this file.

Marks: **wrong** (the spec states something its source contradicts, or a step does not do what the spec says it does), **contradictory** (two parts of the spec cannot both hold), **ambiguous** (an implementer would have to guess), **unsupported** (stated as fact, no report backs it), **missing**, **unnecessary**.

Part A holds findings I verified by reading both sides. Where a finding's conclusion is my own reasoning from verified facts, it says so. Part B holds what I suspect and could not confirm from the documents.

## Verdict

The facts in sections 3 and 4 are carried over from R1 and R5 accurately, with one wrong number (A11) and one statement made more firmly than R5 makes it (A15). Sections 9 to 11 follow R4 closely. The statistical recipes in 6 and 7 follow R2 and R3, with a set of caveats dropped and a few details changed.

The serious problems are in how the parts fit together, not in the facts:

1. The order of work in section 12 does not produce what sections 5 and 6 need at the first freeze (the second classifier is built after the freeze it must be part of).
2. The spec gives three different answers to "when are the rules fixed", and its calibration step changes thresholds after unblinding that the freeze has already hashed. For the positive test, the rules file is hashed before several of its contents can exist.
3. Both positive-control pass criteria are contradicted by R1's own table. As written, a correct pipeline would be declared wrong.
4. The "strict" blank in the calibration gives a false-positive floor of zero by construction.

None of these needs new research. All four can be fixed in the spec.

## Findings at a glance

| # | Mark | Spec sections | Finding |
|---|---|---|---|
| A1 | contradictory | 5, 6.4, 6.6, 6.7, 8, 12 | Second classifier and pool labels are needed before the first freeze but are built or run after it |
| A2 | contradictory | 2, 5, 6.2, 6.6, 6.7, 7.2, 7.8, 7.9, 7.12 | When rules are fixed; calibration after unblinding replaces hashed thresholds; positive-test rules hashed before they can be computed |
| A3 | wrong | 6.8, 7.4 | Positive-control pass criteria contradict R1's table |
| A4 | wrong | 6.6, 6.7 | Strict blank's floor is zero by construction; the floor is never defined; authors' labels are missing for part of the pool |
| A5 | contradictory | 2, 3.1, 5, 10, 12 | Blinding: unblinded judgement before the freeze, labels that already exist, agents who cannot be kept from the key |
| A6 | contradictory | 2, 3.1, 7.6 | Target sets: GSE327289 defined two ways; GSE129308's three odd libraries; key is per dataset where gates are per library |
| A7 | ambiguous | 6.2, 6.3, 6.4, 6.5 | The per-cell statuses do not partition; most thresholds have no value and no rule for deriving one |
| A8 | missing | 6.3, 7.3, 8, 9.4 | No step produces the broad-class mapping, the reference distributions or the calibration results; the classifier for subtypes is not named |
| A9 | missing | 3.2, 7.3, 7.6 | Under the spec's own matching rule, GSE327289 has no unsorted study to be compared with, and GSE268599 has none or one for three of its five regions |
| A10 | unsupported | 6.7, 7.13, 8 | "Neither reference is built from a dataset under test, as far as the research found": no report checked |
| A11 | wrong | 4.4, 6.3, 6.5, 6.7 | Section 6 against R2: one wrong number, three dropped caveats, two silent departures |
| A12 | wrong | 7.2 to 7.12 | Section 7 against R3: model changed, verdict rule blurred, multiplicity and zero handling dropped, intervals on Jaccard dropped |
| A13 | ambiguous | 10.2 | The leak scan cannot come back clean as specified |
| A14 | contradictory | 4.2, 5, 7.2, 7.3, 9.5, 12 | Seven smaller internal contradictions |
| A15 | wrong | 9, 10, 11, 13 | Sections 9 to 11 against R4, and 4 against R5: overstatements and omissions |
| B1 to B8 | (suspected) | | See Part B |

---

## Part A. Verified findings, most damaging first

### A1. The first freeze cannot contain what the negative test needs (contradictory)

- **Spec says.** Section 5, stage 4: "Two per-cell classifiers and the label-free evidence". Section 8: "`dataset-blinder`, `celltype-azimuth`, `cell-evidence-profiler`, `mixture-builder` and `sort-purity-audit` first, because the negative test needs them. `celltype-mapmycells` next." Section 12 puts "First real run: GSE263468, to the freeze" in wave 3, the same wave that builds `celltype-mapmycells`, and wave 4 (calibration and the negative test) depends only on "Approval to unblind".
- **But the spec also says.** 6.4, Unresolved: "the two classifiers disagree on broad class". 6.6: blanks by "strict agreement of the authors' label, both classifiers and markers". 6.7, rule 4: "the second classifier agrees on broad class for most of the confirmed cells".
- **Why it matters.** Either the second classifier's labels are added after unblinding, which 10.3 itself calls "blind only mechanically", or the first negative test runs without three of its own rules. An agent given wave 3 as written will freeze Azimuth labels alone.
- **Related gaps in section 12.**
  - Wave 5 runs "the checks of 7.12". The first of them removes cells "from one unsorted study" and runs 7.6, so it needs the pool studies labelled. No wave labels them before wave 6.
  - Wave 0 "depends on nothing", but 9.6 item 5 ("the time and memory each real rule needs") needs real rules, and R4 section 11 expects the synthetic workflow to exist for its test jobs.
  - No wave covers: assembling the answer key, writing the rules files and marker panels, the vocabulary-mapping decisions of 9.4, the loaders for the three GEO-only datasets, or the pool manifest.
- **Change.** Move `celltype-mapmycells` and its mapping decision into wave 1. State which datasets are in run 1 (both fractions of GSE263468, and the pool studies if wave 5 is to run 7.12). Add rows for the unowned work.

### A2. When the rules are fixed, and what calibration may change (contradictory)

- **Spec says, three ways.**
  - Section 2: the scoring stage "applies rules fixed before the blind stage ran".
  - 6.2: rules are "written into a rules file whose hash is recorded at the freeze (10.2)", that is, after the blind stage ran.
  - 6.7: the detection thresholds "are replaced by the measured detection limit once the spike-ins have run". Spike-ins run in stage 6, after the freeze and after the stop for unblinding. 6.7 rule 1 also depends on a floor measured then.
- **Positive test.** 7.2: "A rules file, hashed at the freeze like the one in 6.2, holds: ... the gene lists of 7.9; and the marker's predictions (7.8). Anything that needs tuning is tuned on contrasts between unsorted studies only." Each of these needs the frozen labels and the knowledge of which libraries are unsorted, so none can exist at the freeze. 7.12 then decides "whether the Drop-seq units and the finer label levels are used at all", and 7.9 keeps centring "only if it improves agreement between unsorted studies". Section 12 schedules these in wave 5, after unblinding.
- **Sources.** R3 step 0 sets a different and achievable point: "Fix the rules before any sorted-against-unsorted contrast is computed." The spec moved it to the freeze without saying so. R2 step 7: "every number in it is a convention that step 5 should replace with a measured value." R4 7.5 lists as provable afterwards that "the scoring rules were fixed before the freeze".
- **Why it matters.** The hash check ("the pipeline refuses to score a dataset against a rules file with a different hash") either blocks the replacement the spec requires, or is bypassed, and then nothing stops thresholds moving after the key is open. Stage 6 says "nothing can be tuned at this point", which is true of the classifier configuration only.
- **Also unclear.** Whether one rules hash governs all five datasets, or the rules may be revised between runs after GSE263468 has been scored.
- **Change.** Name three lock points and give each a stage record.
  1. Before stage 4: blind-stage configuration, marker panels, label-to-class mapping.
  2. At the freeze: scoring rules written as derivation rules (for example "floor = the 95th percentile across blank donors"), not as numbers.
  3. A calibration record, computed from unsorted material only and hashed before any sorted cell is scored or any sorted-against-unsorted contrast is computed. It holds the floor, the detection limit, the reference distributions and the concentration value; for the positive test, the label levels kept, gene lists, marker ranking, centring decision.

  Also move the interval simulation out of 6.6 or say plainly that it runs before the freeze (section 12 has it in wave 2; 6.6 files it under post-freeze calibration).

### A3. Both positive-control pass criteria contradict R1 (wrong)

- **6.8 says.** "a much smaller one in the sorted nuclei, with oligodendrocytes the largest off-target class in both. If it does not, the method is wrong."
- **Source.** This sentence is from R2 section 5, written when the split by fraction "could not be read today". R1's table (authors' labels by fraction) has it the other way in the sorted fraction: astrocytes 971 (0.37%), oligodendrocytes 853 (0.33%). R5 section 5 agrees from a teammate's pipeline: "Astrocyte 972, Oligodendrocyte 822".
- **7.4 says.** Glial classes must be depleted "by about a hundredfold in GSE263468 judging by the authors' labels. If the method cannot show that, nothing else it reports is read."
- **Source.** R3 section 3 says this of oligodendrocytes only ("about one hundredth as frequent relative to neurons"); its step 3 then generalises. From R1's table, relative to neurons (my arithmetic): oligodendrocytes 103-fold, precursors 92, microglia 54, astrocytes 35, vascular 16, all non-neuronal together 66.
- **Why it matters.** These are stop conditions. A pipeline that reproduces the authors' own labels fails 6.8, and fails 7.4 for three of five classes.
- **Change.** 6.8: require a large glial fraction in unsorted nuclei and a much smaller one in sorted; drop the ordering, or state the expectation from R1 (astrocytes and oligodendrocytes about equal). 7.4: give expected factors per class and a numeric pass line well below them.

### A4. The calibration blanks do not measure what 6.6 says (wrong; the conclusion is my reasoning)

- **Spec says.** 6.6: "Blanks are assembled two ways, by the authors' label alone and by strict agreement of the authors' label, both classifiers and markers, which bracket the truth." Then "Run the blind and scoring stages. The fraction ending as 'confirmed' is the procedure's false-positive floor". Section 8: Azimuth "labels each cell independently".
- **Reasoning.** A strict blank holds only cells that both classifiers already call on-target. A per-cell classifier gives each cell the same call again. "Confirmed" requires an off-target call. So the strict blank's floor is zero whatever the truth is. It is a constant, not a bracket. R2 calls this construction "optimistic"; with per-cell classifiers it is uninformative.
- **Second consequence.** The authors'-label blank is, for the same reason, the off-diagonal of a table of authors' labels against ours in unsorted nuclei. That is what R2 ranks lower as alternative 2 ("the 'trusted' labels are themselves cluster-and-marker labels, so their errors are counted as the classifier's"). It needs no new count matrices and no classifier run. Only the synthetic doublets and ambient-loaded cells are new profiles.
- **Undefined.** 6.7 rule 1 ("exceeds the false-positive floor from the blanks") does not say which construction supplies the floor, or how per-donor floors become one number.
- **Missing input.** The pool route needs authors' labels for pool studies. For GSE284141 the deposit's label column is `seurat_clusters` and half its barcodes are not in the authors' object (`nemo-facts.md`); the teammate's harness has no answer key for GSE303823, GSE284141, GSE287652 or GSE327289 (R5 section 7).
- **Change.** Replace the strict blank with one that does not use the classifier being tested. Define the floor statistic. Compute blanks and spike-ins from the frozen label tables and keep `mixture-builder` for the artefacts, which also saves disk on a full share. Say what is done where a pool study has no usable authors' labels.

### A5. Blinding: three holes (contradictory)

- **(a) Unblinded judgement on sorted data before the freeze.**
  - Section 5 says of agent judgement: "The one kind this pipeline needs is the mapping of each label vocabulary to Cell Ontology terms."
  - But 3.1 defers to "a first job on NEMO" the question "which sorted fraction each GSE268599 library is", and R1 says how: "from marker counts per library". That assigns the gate from the composition, then scores purity against the gate. It is circular for this dataset.
  - Other judgement on the sealed side before the freeze, with no decision record: cell calling for the two unfiltered GSE146639 libraries (R1: "the 10x matrices need cell calling"), per-dataset pruning of marker panels, the pairing of GSE263468 units, and the answer key itself, which section 12 says an agent assembles.
- **(b) The labels already exist.** 10.1: "Inference with fixed weights should reproduce them exactly". If so, the frozen labels for GSE263468 are in effect already in `results/azimuth_panhuman/`, read through a filter that R4 7.1 says passes `sort_fraction`, before any rules file is hashed. Nothing in the spec stops the rules being written after those labels are tabulated by fraction.
- **(c) Agents and the key.** Section 12: "No agent that builds or runs a blind-stage rule is given the answer key." 10.3: "This repository unblinds whoever reads it". Section 11 puts the workflow in the same folder as R1 and this spec, and the agent that runs wave 3 has a shell on NEMO. R4 section 12 item 5 asked for exactly this to be settled: "The spec should separate the two and say what a blind agent is given." The log (item 7) promises "the parts a blind agent must be able to read get their own location (spec section 10)". Section 10 has no such location.
- **(d) Terms.** Section 2 defines the blind stage as "Every step up to and including the freezing" in which nothing "may read the answer key". Stages 2 and 3 are before the freeze and read it; the leak scan inside stage 5 (marked "Blind") is "a sealed-side rule" that "builds a deny-list from the key".
- **Change.** Make each sealed-side judgement before the freeze a decision record. For GSE268599, fix the assignment rule in advance and report purity as conditional on it, or leave the dataset out until the fraction is documented. Hash the rules before stage 4 and record whether the existing Azimuth output has been tabulated by fraction. Say what a blind-stage agent is given, or drop the claim in section 12 and rely on "no judgement in the blind stage". Redefine "blind stage" as stage 4.

### A6. Target sets and the answer key (contradictory, ambiguous)

- **GSE327289.** The 3.1 table gives its target set as "Vascular and immune cells". The bullet below says "Two of the five are depletions. Their target set is a complement", and 7.6 repeats that for this dataset. These score astrocytes oppositely. "Immune" does not say whether microglia are in; R1 notes that astrocytes and microglia "existed upstream and were left out".
- **GSE129308.** The table gives one gate for 27 libraries. R1: 16 are MAP2 or AT8 libraries from Alzheimer's donors, 8 are control MAP2 libraries, and 3 are from donor 6b: MAP2 somas, NeuN-sorted nuclei and unsorted nuclei. The last two have a different gate and no gate. The spec never says what happens to them.
- **Granularity.** Section 2: the answer key is "Per dataset". In GSE263468 and GSE129308 the gate varies by library. The spec also does not say whether GSE263468 is one coded dataset or two.
- **GSE268599.** Target set: "Everything except neurons and the oligodendrocyte lineage". Same bullet: "neurons and oligodendrocytes are few". Whether precursors are off-target is left open. R2 section 2 says "oligodendrocyte-lineage cells"; R1 says "oligodendrocytes".
- **GSE146639.** Target set "Microglia and other myeloid cells". R1 has "Sorted for: Microglia", and the authors claim no "circulating monocytes (CCR2)". The wider set follows R2's class name and is defensible from the gate, but it is a silent choice and it cannot test the authors' monocyte claim.
- **Change.** Make the key per library. Add rows or a note for the three 6b libraries. Pick one target set for GSE327289 and say where microglia fall. Decide on precursors. For GSE146639, score against both sets, as the spec already does for GSE129308's two gate readings.

### A7. The per-cell statuses and their thresholds (ambiguous)

6.4 says "every cell gets exactly one status, and the statuses sum to the deposit's total". The table does not deliver that.

- **Precedence.** "On-target: Primary classifier's broad class is in the target set" and "Unresolved: ... the two classifiers disagree on broad class" both apply to a cell the primary calls on-target and the second does not.
- **Gaps.** A cell called off-target fits none of the three off-target rows if, for example, its markers are in range but its counts are atypical, or its off-target markers are between background and range.
- **Complement target sets.** "On-target marker fraction" is undefined when on-target is several classes.
- **"The range seen in real cells".** No quantiles, and no statement of how "real cells" are identified in the reference (by blind label, by authors' label).
- **One "confidence threshold" for two classifiers.** R2 step 2: Azimuth's value "is for the finest label assigned, not for the broad class", and MapMyCells "cannot abstain". Neither caveat is in the spec, and no value is given.
- **Not in 6.2's list though they move the headline:** our quality-control thresholds (one of the two denominators), the doublet tool (R2 suggests scDblFinder with between-cluster simulation), and cell calling for GSE146639, which contradicts "Filter nothing out".
- **Marker-panel check.** 4.4: panels are "checked for detection in each dataset". 6.2: "the check is made on the unsorted reference material, never on the sorted dataset being scored". Four of the five sorted datasets have no unsorted material of their own, so a dataset-specific gap (GSE327289 ships 17,191 pre-filtered genes) cannot be seen without looking at the dataset. "Comparable" has no number.
- **Change.** Write 6.4 as a decision table with an evaluation order and a final catch-all row. Give every threshold in 6.2 a default or a derivation rule.

### A8. Steps that depend on something no step produces (missing)

- **Label to broad class.** 6.3 step 2: "Each label is mapped to a broad class through the Cell Ontology, using the concordance skill's anchors." No skill in section 8 has this task. `sort-purity-audit` takes "Frozen labels and evidence, target set, reference distributions, calibration results, rules file". `celltype-concordance` is "Being built" and is not a dependency of anything in section 12.
- **"Reference distributions".** An input of `sort-purity-audit`; no rule or skill makes them.
- **"Calibration results".** An input of `sort-purity-audit`, produced by running the scoring stage on blanks, that is, by the same skill. It needs two modes and the spec describes one.
- **Which classifier supplies subtypes for the positive test.** 7.3 says "The same classifier" without naming it. Section 8 implies MapMyCells. Azimuth also has finer levels (the dispatched Azimuth prompt lists `azimuth_medium` and `azimuth_fine`). R5 9.2 item 5: neither vocabulary is mapped to Cell Ontology terms below major class.
- **Vocabulary decisions.** The stage table has no stop for requests; R4 6.4 asks for one ("`snakemake requests`, then judgement, then `snakemake all`"). The spec should also say the mapping is made on each classifier's whole vocabulary, never on the labels seen in a dataset, or the mapping agent sees the composition.
- **Broad classes.** "The team's thirteen class names" are not a partition: R5 section 7 says four of them roll up to `brain vascular cell`. The spec adds "lymphoid cells" beside the existing `T cell`.
- **Pathology group.** 7.3 matches on it; no harmonised pathology variable across studies is defined.

### A9. The cross-study comparison has nothing to compare with for two datasets (missing; my tabulation from R1's `.tsv`)

- **Spec says.** 7.3: "Matching by restriction: the same cortical region, chemistry family and pathology group, nuclei with nuclei." 7.6: "GSE268599, GSE327289 | Comparison between studies only."
- **Regions (R1 `.tsv`).** First pool: GSE243292 dorsolateral prefrontal; GSE303823 prefrontal, grey and white; GSE284141 frontal; GSE138852 and GSE287652 entorhinal; GSE263468 unsorted BA9, BA7, BA17. Sorted: GSE327289 is BA20 only. GSE268599 is entorhinal, BA20, BA46, V2, V1.
- **Result.** GSE327289: no matched unsorted study. GSE268599: four for BA46 (counting GSE263468's unsorted BA9 nuclei), two flagged ones for entorhinal cortex (one without donor-level intervals), none for BA20 or V2, one for V1. The known-answer test on GSE263468 has three.
- **Change.** Define "same region". Add a table of the number of matched unsorted studies per sorted dataset. Say that GSE327289's positive test waits for a temporal-cortex study (GSE188545, GSE293791).

### A10. The training-data claim (unsupported)

- **Spec says.** Section 8: "Neither reference is built from a dataset under test, as far as the research found; the pipeline records this check per classifier and per dataset." 6.7: "The pipeline also checks that no dataset under test is in a classifier's training data".
- **Sources.** No report looked. R2 step 7: "It also has to be checked". R3 section 8: "I did not check what the Pan-human Azimuth reference was built from". R4 7.6: "That is a question for R2". R2 does say Azimuth's "corpus includes 123 CELLxGENE datasets".
- **Why it matters.** "As far as the research found" reads as a negative result. It is an unasked question. A pipeline cannot check it; it is a person's or an agent's finding and belongs in a decision record.
- **Two neighbours.**
  - Section 8: MapMyCells' "reference files are already on NEMO". No report gives a path. If they sit in a teammate's run folder they are outside what a blind-stage container can see (10.2 item 3).
  - 7.13 offers "a second classifier is used" as a safeguard against references built from NeuN-sorted nuclei. The second classifier is the one R3 names as built that way ("SEA-AD 70%").

### A11. Section 6 against R2 (wrong, unsupported)

| Spec | Source | Note |
|---|---|---|
| 4.4: "AQP4 and GFAP in about 1%" | R5 9.1: "AQP4 0.1%; GFAP 1.1%" | Tenfold off for AQP4 |
| 6.5: Korn-Graubard "is the conservative choice" | R2 step 6: "with unequal cluster sizes and strong between-cluster variation, every method they tried, theirs included, missed more often than nominal. Our libraries are unequal in size." | Caveat dropped. The simulation in 6.6 covers it; the sentence should not promise it |
| 6.5: "a classifier's sensitivity cancels in it" | R2 step 6: "A false-positive floor does not, so the ratio is pulled towards 1 when the sorted fraction is close to that floor" | Caveat dropped. Also, by the authors' labels the sorted fraction holds 222 microglia and 24 vascular nuclei over 128 libraries (R1), so many donors have none and the logarithm is undefined. No rule is given |
| Section 6 has no stratification by chemistry | R2 section 7: "Stratify by chemistry (GSE263468 mixes Drop-seq and two 10x versions)" | Missing. 132,305 of the nuclei are Drop-seq (R1), which 7.5 treats as doubtful at "about 300 genes per nucleus" |
| Two classifiers throughout | R2 section 1: "per-cell (unsmoothed) calls from the three classifiers"; blanks by "all classifiers" | Silent departure. Section 8 says why these two, not that R2 assumed CellTypist as well |
| 6.7: "borrowed from rare-event flow cytometry" | R2 step 7: "Arroz 2016, abstract only; the event counts are my arithmetic" | Stated more firmly than the source |
| 6.2: the team's thirteen names plus two | R2 step 0: nine classes, with "microglia and other myeloid" as one and "mural" as one | Departure is explained in 4.5 but not marked as differing from R2 |

Sound against R2: the two purities and their bounds, the two interval fallbacks and their numbers (18% and 6%), the within-donor ratio, the spike-in levels, the artefact loads, the simulation grid, the four detection rules, and 6.9.

### A12. Section 7 against R3 (wrong, missing)

| Spec | Source | Note |
|---|---|---|
| 7.5: "random effects for donor and region (the crumblr method)" | R3 step 4: "random effects of donor and of donor-by-region" | A different model. Region has three levels |
| 7.2: "credibly above one half" | R3 step 4: "*captured* if the interval lies above it", with "a 95% interval" | "Credibly" has no definition |
| No multiplicity adjustment | R3 step 4: "Benjamini-Hochberg adjustment within a level" | Dropped silently |
| 7.2 rules list | R3 step 0 also lists "the pseudocount for zeros" | Dropped. The simple estimator is undefined at zero |
| 7.6: prediction interval "only with four or more unsorted studies" | R3 step 5: "state that its coverage is unverified at this size"; "none from the interval until the simulation of section 9 supports it" | Caveat dropped, and 7.12 omits that simulation (R3 section 9 item 2) |
| 7.5: the null "shows how much two libraries differ when no gate does" | R3 section 8: "the null from replicate unsorted libraries does *not* cover this, which is a stated limit" (ambient RNA differing between fractions) | Limit dropped |
| 7.3: "The same quality thresholds"; 7.11: "a stricter quality threshold" | R3 step 1: the authors' rules, "300 genes ... and repeat at 500 genes" | Numbers dropped |
| 7.3: "the same doublet handling" | R3 section 8: "doublet-flagged cells excluded from compositions on both sides" | Unstated, and 6.3 says the score is "never used as a filter" |
| 7.8: evidence "for other NeuN-sorted datasets" | R3 step 8, "Other gates": reversed logic for depletions; *MAP2*, *ITGAM*, *PTPRC* untested | There is no other NeuN-sorted dataset in scope except one library. The marker column of 7.11 is undefined for four of five datasets |
| 7.10: Jaccard with no interval | R3 step 7: "Intervals by leaving out one donor at a time on the sorted side, and by placebo contrasts" | Dropped; see D |
| 7.10: present "by the detection rule of 6.7" | R3 step 7 says the same | Inherited, but not implementable: 6.7 needs a blank floor, the "confirmed" status and separation from on-target cells, all defined for off-target broad classes |
| 7.6 has no whole-composition summary | R3 step 5: distance in log-ratio space, "abundance-weighted Jaccard ... for readers who expect one" | Dropped |

Sound against R3: the algebra of 7.1 and its four consequences, 21.2% against 23.7%, the unit counts (82; 26 units and 21 donors on 10x; 56 Drop-seq; 7, 6 and 8 donors), the placebo logic and 1/(K+1), the three uses of GSE263468 as calibration, the per-dataset table, 7.8's limit on per-nucleus gating, the six steps of 7.9, 7.11 and 7.13.

### A13. The leak scan cannot come back clean (ambiguous)

- **Spec says.** 10.2 item 4: a deny-list of "accessions, author names, gate and marker words, original sample and donor IDs", scanned over "file names, text files, text fields inside each object, and logs". "The freeze depends on a clean report."
- **Problem.** The gates' markers are gene symbols (*RBFOX3*, *MAP2*, *OLIG2*). They are in every blinded object's gene index (10.2 item 2) and in the marker panels the blind stage reads (R2 step 3 puts RBFOX3 in the neuronal panel). GSE263468's donor IDs are bare numbers ("Donors 33, 108, 111, 117 and 123", R1). `blind/` also holds the environments and skill code.
- **Change.** State the scan's scope (which subtrees), its matching rule (whole token, minimum length), and what is exempt (gene tables, panels, package files).

### A14. Smaller internal contradictions

1. **4.2 against 6.6.** 4.2: teammates' labels are used "as one construction of the blanks in 6.6". 6.6 builds blanks from the authors' labels and our classifiers. Teammates' labels do not appear.
2. **9.5 against the rest.** "Blinded copies are the only large files the pipeline writes." Stage 2 writes an object for each of three GEO-only datasets (GSE268599 has 1.2 million barcodes); 9.3 builds environments (3 to 4 GB each, R4 2.1); `mixture-builder` writes count matrices; 7.7 writes embeddings. Copies "removed once a dataset's blind-stage outputs are frozen" are needed again by calibration.
3. **Section 5 against 7.7.** "The tests therefore do not depend on anyone's choice of integration or batch correction." 7.7 builds integrated embeddings and asks whether a result "survives a second integration method", and 7.11 requires the label-free check to agree before anything is called missed.
4. **7.3 against 7.6.** "nuclei with nuclei", yet GSE129308's MAP2 somas are compared with a pool of nuclei. The spec applies the rule to GSE146639 only. R3 section 10 item 10 names both.
5. **7.2 against 7.12.** "Twofold is about the smallest effect the comparison between studies could ever detect" against "only a several-fold depletion is detectable". If the second holds, every cross-study verdict at a twofold margin is "inconclusive". R3 section 9 item 7 says the margin "should not be finer than that"; the spec fixes it at the freeze.
6. **9.5.** "the copy is made and consumed inside one job" on node-local disk is not in R4. It conflicts with one job per rule, with the two bind roots, and with a leak scan of the object. R4 7.6 also notes "`/tmp` is shared with other jobs on the node", a limit 10.3 leaves out.
7. **Section 8 table.** `paper-celltype-extractor` and `celltype-concordance` are listed but no stage uses them.

### A15. Sections 9 to 11 against R4, and section 4 against R5 (wrong, unsupported, missing)

- **10.1, "should reproduce them exactly".** R4 8.6 lists as not guaranteed "Byte-identical results. scVI and TensorFlow are stochastic, and thread count can change floating-point results". Azimuth runs on TensorFlow 2.17 (R4 5.2). The blinded copy also changes the gene namespace and the cell order. Say "agreement is reported", not "exactly".
- **9.2, "nodes reserved for the data challenge".** R4 3.1: "reserved for a list of accounts that includes `u_datachallenge`". The same row says "the partition must be given explicitly"; worth carrying.
- **10.2 item 7.** R4 7.2 item 7 adds: "The key file includes a random line, so the hash cannot be reversed by trying candidate keys." Dropped.
- **9.4, "the authors' labels (done, in pull request #8)".** The pull request maps the 141 labels of "the top four datasets" (`project-context.md`), and the concordance brief warns that deposit strings "often differ from the strings in the paper that PR #8 mapped". GSE327289, GSE138852 and GSE287652 are not covered.
- **4.1, "has already written such objects".** Stated as fact. R5 section 11 item 3: for "all `checkpoints/` and per-study prepared objects ... I have the scripts only". The GSE327289 object is 37,265 × 17,176 against 17,191 genes in the deposit (R5 3.3). Add an ingest check against the deposit.
- **13 item 1, "only work on the scale of GSE263468 fits".** R4 2.1 measured 42 GB free "and falling by about 9 GB in a quarter of an hour". No report says anything fits.
- **Missing from 9 and 13.** How the code reaches NEMO (R4 8.1: "undecided"). Which single ClawBio commit holds all the skills (R4 section 11, question 3), when 9.3 records "the ClawBio commit" and section 12 builds each skill in its own worktree.
- **8, crumblr "which the project's container can run".** R4 confirms R 4.6.0 in the image, not this package. R packages are also outside the `uv` lock files of 9.3.

Sound against R4: 9.1; versions and the controller in 9.2; 9.3; 9.4's record and gates; 9.6; 9.7; the seven items of 10.2 apart from the two noted; 10.3; the layout, the self-check, the re-run statement and the RO-Crate position in 11.
Sound against R5: 4.1's path and seven studies; 4.2; 4.3 (including the stated refusal of the seven-study object, which both R5 and R3 favour); the gene and mitochondrial figures in 4.4; 4.5.
Sound against R1: every count in section 3 (30 = 5 + 16 + 9; 17 unsorted, 6 and 11); every cell of the 3.1 table for size, donors, libraries, cleaning and internal control; 3.3; 3.4.

---

## Part B. Suspected, not confirmed from the documents

Ordered by likely damage.

- **B1. The second classifier cannot name several of the spec's classes.** From my own knowledge, not the reports: the SEA-AD taxonomy has 24 subclasses, of which the non-neuronal ones are astrocyte, oligodendrocyte, precursor, microglia with perivascular macrophages as one class, endothelial and VLMC. R5 4.3 is consistent (27 values: subclasses plus three QC labels). If so, for lymphoid cells, pericytes, smooth muscle and separate perivascular macrophages the second classifier can never agree. Under 6.4 those cells become "Unresolved" and 6.7 rule 4 cannot pass. This hits the on-target cells of GSE146639, GSE327289 and GSE268599. Check the taxonomy's class list, and add a rule for classes a reference cannot represent.
- **B2. Per-cell independence.** A4 assumes a cell's label does not depend on the other cells in the object. Section 8 says so for Azimuth; I assume it for MapMyCells. A five-minute test (label a subset and the whole, compare) settles it.
- **B3. GSE263468 may be in Azimuth's training corpus.** R1 lists "the CELLxGENE fields `cell_type` and `cell_type_ontology_term_id`" in its deposit, and R2 says the corpus includes 123 CELLxGENE datasets. Suggestive only.
- **B4. The placebo logic of 7.7 needs one embedding per held-out study.** If each unsorted "placebo" study is mapped onto an embedding it helped to train, it will map better than the sorted study, which was not in the training set. That manufactures a difference. R3 step 6 is equally loose.
- **B5. The joint embedding in 7.7.** R3 step 6 uses "library as the batch covariate". Each library is one fraction (R5 section 6), so correcting for library can remove the difference between fractions that the step exists to find. The spec names no covariate.
- **B6. The upper bound on absolute capture** (7.1) divides by the largest relative capture among subtypes. The largest of many noisy estimates is biased upward, so the bound is biased downward and overstates loss. Not raised in R3.
- **B7. The barcode comparison of 3.4 needs a threshold.** 10x v2 barcodes come from a list of 737,280 (the figure R1 gives for the unfiltered libraries). Two unrelated libraries of 7,125 and 3,555 cells share about 34 barcodes by chance (my arithmetic). GSE263468 was also re-quantified, so counts will not match exactly.
- **B8. R3's two 26s.** R3 gives 26 paired units on 10x and, separately, 26 units with two or more unsorted libraries. Both are carried into 7.5. I could not tell from R1 whether the second is right or which chemistry those units are; if they are mostly Drop-seq the null does not describe the primary stratum.

Not confirmable from the reports: section 11's "a copy under `SKILLS/skills_clawbio/` ... as pull request #8 already does for the first two".

---

## Part C. Where the reports disagree and the spec picked a side

| Disagreement | Spec's side | Said so? |
|---|---|---|
| R2 section 5 (oligodendrocytes largest off-target class in both fractions, written without the data) against R1 and R5 (astrocytes larger in the sorted fraction) | R2 | No. See A3 |
| R2 (three classifiers) against R3 ("a second classifier") | Two | Reasons given for the two; departure from R2 not marked |
| R1 (GSE287652: C1 to C3 and AD1 to AD3 sorted on a DNA dye; AD2 and AD3 re-runs not stated) against R5 section 8 (C1 to C3 and AD1 sorted; AD2b and AD3b "loaded unsorted") | Neither | No. 3.2 keeps this "as a per-sample field" and needs a source for it |
| R1 ("Sorted for: Microglia") against R2's class "microglia and other myeloid" | R2 | No. See A6 |
| R2's nine broad classes against R5's thirteen team names | R5, plus two | Explained in 4.5 |
| R5 and R3 (use the teammate's seven-study object for counts and quality control) against building from per-study objects | Own build | Yes, 4.3 and decision 5 |
| R3 step 0 (fix rules before the first contrast) against "hashed at the freeze" | Freeze | No. See A2 |
| R1 (GSE303823 has "no caveat beyond the usual", but "grey and white" matter) against R5 (non-cortical tissue) | R5 | Yes for the non-cortical tissue; white matter is not mentioned, and it raises the oligodendrocyte share of a pool study |
| R4 (`sort-audit/`) against `papers/results/meta_data/sort_audit/` | New location | Yes (known to you) |

---

## Part D. What the owner asked for

**Not delivered, or delivered differently, and not in section 13:**

1. **"if it recovers the same cell populations that the study actually says. And if so, with what confidence?"** Section 6 scores against the gate's target set. The authors' reported composition is stored in the answer key and never compared with ours in 6.1's outputs. R2 section 9 calls the authors' implied contamination "the first number the test should be compared with". For GSE263468 the per-cell comparison is what `celltype-concordance` does; no stage calls it.
2. **Jaccard with a confidence interval.** `project-context.md`: "Overlap measures such as the Jaccard index, with honest confidence intervals, are part of the answer." 7.10 gives a Jaccard index with no interval, and R3's intervals and its abundance-weighted variant were dropped (A12). The demotion is argued well in 7.10 but is not put to Mrinal in section 13.
3. **Expression profiles as a test.** He asked to "compare their gene expression profiles" and "are those populations identical?". 7.9 makes this a check on labels, not a test. Well argued; not in section 13.
4. **A blind agent.** He asked to run cell typing "without giving an agent any information". The spec removes the agent from the blind stage. Stated in section 5; not in section 13.
5. **"Need you to keep checking for that"** (the pool). The spec builds its own. It does not tell him R5's inference, that the six-study objects are probably what he was told to expect and that they contain a sorted dataset, or ask who is building the pool. Decision 5 is close.

Delivered as asked: the skills and their running on any subset; Snakemake on NEMO; the documentation package with prompts and context; spec, then plan, then build; the "correlation mapper" as a skill.

**In the spec, not asked for, and not needed by either test (unnecessary):**

- The RO-Crate export (11). The spec itself says "Nothing depends on it".
- Building and re-labelling physical blank and spike-in matrices, if B2 holds (A4).
- The Rogan-Gladen correction with its interval (6.5). R2 keeps it as a sensitivity analysis but says its coverage "for our case is unproven", and it brings an R dependency into `sort-purity-audit`.
- The `paper-celltype-extractor` row in section 8.

A judgement call, not an error: mount isolation and the leak scan protect a stage that, by design, contains no judgement. They cost an environment and a code copy per classifier under `blind/` on a share with 42 GB free. The cheap parts (codes, the kept-list copy, the hashes) carry most of the value.

---

## Part E. What I did not check

- Any statement in the reports against its original source (papers, documentation, the cluster, the repository).
- R3's table of units against the paper's supplementary data.
- The spec's skill list against ClawBio's rules (`AGENTS.md`, the template).
- The `celltype-concordance` brief, on which 6.5 leans for "the concordance design".
- The research briefs in `docs/prompts/research/`, so I cannot say whether a report answered a different question from the one it was set.
