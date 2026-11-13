---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1437
received: 2026-11-13T10:20Z
agent_session: ses_e2ba40220ffetdP7Qd20g1mpwK
state: completed
description: Review sort-audit spec draft
---
<subagent sessionID="ses_e2ba40220ffetdP7Qd20g1mpwK" state="completed" description="Review sort-audit spec draft">
The review is written to `docs/spec/2026-11-13-sort-audit-design.review.md`; nothing else was touched. The spec carries the research facts over accurately, but four problems in how its parts fit together should be fixed before it is approved.

I read the spec, the context files, the log and all five reports (R3's source list skimmed). I did not open NEMO, the repository or any original source. Each finding in the file has the quotes from both sides and a proposed change.

## The four that matter most

1. **The first freeze cannot contain what the negative test needs (contradictory; sections 5, 6.4, 6.6, 6.7, 8, 12).** Section 12 freezes GSE263468 in wave 3, the same wave that builds `celltype-mapmycells`. Three rules in section 6 need the second classifier: the "Unresolved" status, the strict blanks, and detection rule 4. Wave 5's checks from 7.12 also need the pool studies labelled, and no wave labels them before wave 6.
2. **The spec gives three answers to when the rules are fixed (contradictory; sections 2, 6.2, 6.7, 7.2, 7.12).** Section 2 says before the blind stage ran, and 6.2 says the hash is recorded at the freeze. In 6.7 the detection thresholds are replaced once the spike-ins have run, which is after unblinding. The positive-test rules file is "hashed at the freeze" but holds gene lists, the marker ranking and tuned choices that cannot exist until afterwards. R3 set a different point, before the first sorted-against-unsorted contrast, and the spec moved it without saying so.
3. **Both positive-control pass criteria contradict R1 (wrong; 6.8, 7.4).**
   - 6.8 requires oligodendrocytes to be the largest off-target class in both fractions. That came from R2, written before the data could be read. R1's table has astrocytes ahead in the sorted fraction (971 against 853), and R5 agrees.
   - 7.4 expects glia depleted "about a hundredfold". By R1's table that holds only for oligodendrocytes; astrocytes are 35-fold and microglia 54-fold.
   - Both are stop conditions, so a correct pipeline would fail them.
4. **The strict blank gives a false-positive floor of zero by construction (wrong; 6.6, 6.7; my reasoning).** It contains only cells both classifiers already call on-target, and a per-cell classifier will call them the same again. The floor statistic is also never defined. Authors' labels are missing for part of the pool (GSE284141 has only cluster numbers).

## Other verified findings, in order of damage

5. **Blinding holes (contradictory; sections 2, 3.1, 5, 10, 12).**
   - GSE268599's library fractions are to be assigned "from marker counts per library" and then scored for purity, which is circular.
   - Other sealed-side judgement before the freeze has no decision record: cell calling for GSE146639, panel pruning, and the answer key itself.
   - If the regenerated Azimuth labels "reproduce them exactly", the frozen labels already exist beside `sort_fraction` before any rules are hashed.
   - Section 12 says agents running blind rules are not given the key, yet the workflow sits in the same folder as R1 and the spec.
6. **Target sets (contradictory; sections 2, 3.1, 7.6).**
   - GSE327289 is "Vascular and immune cells" in the table and "a complement" in the bullet and in 7.6; microglia are unplaced.
   - GSE129308's three donor-6b libraries have a different gate or none, and are not mentioned.
   - The key is "per dataset" where gates vary per library.
   - Precursors in GSE268599 and monocytes in GSE146639 are left open.
7. **Per-cell statuses do not partition (ambiguous; 6.2 to 6.5).** There is no precedence between "On-target" and "Unresolved", and some off-target-called cells fit no row. Most thresholds have neither a value nor a derivation rule. The marker-panel check must be per dataset but "never on the sorted dataset".
8. **Steps with no producer (missing; 6.3, 7.3, 8, 9.4).** These are the label-to-broad-class mapping, the "reference distributions" and the "calibration results". The classifier that supplies subtypes for the positive test is not named.
9. **No matched comparators (missing; 7.3, 7.6).** Under "the same cortical region", GSE327289 (BA20) has no unsorted study in the first pool. GSE268599 has none for BA20 and V2, and one for V1.
10. **"Neither reference is built from a dataset under test, as far as the research found" (unsupported; section 8).** No report checked; R2, R3 and R4 each defer it. The second classifier, offered in 7.13 as a safeguard, is the reference R3 names as 70% NeuN-sorted.
11. **Section 6 against R2 (wrong).**
    - AQP4 is 0.1% in R5, not "about 1%".
    - Dropped caveats: Korn-Graubard under-covers with unequal clusters, and the within-donor ratio does not cancel a false-positive floor and is undefined at zero counts.
    - Stratification by chemistry is missing.
    - R2 assumed three classifiers; the spec uses two without marking the change.
12. **Section 7 against R3 (wrong, missing).**
    - Random effects are "donor and region" where R3 has donor and donor-by-region.
    - "Credibly" replaces a 95% interval.
    - Dropped: Benjamini-Hochberg adjustment, the pseudocount, the prediction-interval simulation, and intervals on Jaccard.
    - The marker evidence is defined only for NeuN gates, so it is undefined for four of five datasets.
    - 7.10 borrows a detection rule that only works for off-target classes.
13. **The leak scan cannot come back clean (ambiguous; 10.2).** Marker names are gene symbols present in every object, and donor IDs are bare numbers.
14. **Smaller contradictions.**
    - 4.2 against 6.6: teammates' labels are said to build the blanks, but 6.6 uses authors' labels.
    - 9.5: "the only large files" is not true of ingest objects, environments and mixtures.
    - Section 5 against 7.7: "no dependence on integration" does not hold for the label-free check.
    - 7.3 against 7.6: "nuclei with nuclei" excludes GSE129308's somas.
    - 7.2 against 7.12: the twofold margin sits below the "several-fold" that is detectable.
15. **Sections 9 to 11 against R4, and 4 against R5 (overstated or missing).**
    - "Reproduce them exactly" is not what R4 says about TensorFlow.
    - The key's salt is dropped.
    - Pull request #8 covers only four datasets.
    - The prepared objects are known from scripts only.
    - No report says GSE263468-scale work fits on the share.
    - How code reaches NEMO, and which ClawBio commit holds the skills, are unanswered.

## Suspected, not confirmed

- From my own knowledge, the SEA-AD taxonomy has no lymphoid, pericyte or separate perivascular-macrophage class. If so, the second classifier can never agree on those cells, which hits GSE146639, GSE327289 and GSE268599.
- GSE263468's deposit carries CELLxGENE fields, and Azimuth trained on 123 CELLxGENE datasets.
- The placebo logic in 7.7 needs one embedding per held-out study.
- Correcting the joint embedding for library can erase the fraction difference.
- The barcode comparison needs a chance threshold.

## Reports that disagree

- R2 against R1 and R5 on the largest off-target class: the spec took R2, silently.
- R1 against R5 on which GSE287652 samples were dye-sorted: unresolved, and 3.2 needs it.
- R1's "Microglia" against the wider myeloid target: silent.
- Declining the teammates' seven-study object is stated; the package location is deliberate.

## Owner's requests

**Not in section 13:**
- He asked whether typing "recovers the same cell populations that the study actually says". Section 6 scores against the gate and never compares with the authors' reported composition; `celltype-concordance` is listed but called by no stage.
- Jaccard has no interval in 7.10.
- The expression-profile comparison is demoted to a label check.
- The blind agent is replaced by no agent.
- R5's inference that the six-study objects are probably "the pool" he was told about is not put to him.

**Unnecessary:**
- The RO-Crate export.
- The Rogan-Gladen interval.
- The `paper-celltype-extractor` row.
- Physically re-labelling blanks and spike-ins.

## Checked and sound

- **Section 3 against R1:** every count and every cell of the 3.1 table.
- **Section 4 against R5:** 4.1 to 4.3, 4.5, and the gene and mitochondrial figures.
- **Section 6 against R2:** purities and bounds, interval fallbacks and their numbers, spike levels, the simulation grid, the four detection rules.
- **Section 7 against R3:** the 7.1 algebra, unit and donor counts, placebo logic, the per-dataset table, 7.9's steps, 7.11, 7.13.
- **Sections 9 to 11 against R4:** 9.1 to 9.4, 9.6, 9.7, the 10.2 mechanism, 10.3, and section 11's layout.

## Not checked

- Any report against its original sources.
- R3's unit table against the paper's supplement.
- The skill list against ClawBio's rules.
- The concordance brief.
- The research briefs.
</subagent>
