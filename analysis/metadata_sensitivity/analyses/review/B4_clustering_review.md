# Statistical review of B4: does the cluster structure hold when the data are filtered by a metadata flag?

Reviewer: an agent that wrote none of Track B's analyses, for Mrinal Joshi. 2026-11-13, 14:40–15:05 UTC. Material reviewed: `analyses/metadata_sensitivity_clustering/` (interim `report.md` of about 14:40, `methods.md`, the log, scripts `b4lib.py`, `02_design.py`, `04_tasks.py`, `05_aggregate.py`, the tables for `EXC_custom` and `EXC_fable`) and the brief `2266`. B4's per-run records were copied read-only from NEMO at **14:58 UTC**: 743 `EXC_custom` runs, that is the 8 halves with 85 to 99 matched draws each, against 51 to 61 in the report. The reviewer's checks are in `B4_checks/` (README there). One NEMO job of the reviewer's own (63974315, `ncpu`, 6 min) reran three halves with six new seeds each, with B4's own code. B4's folders and jobs were not touched. The ALL pool and the custom seed ceiling were still running and are not reviewed.

## Verdict

**Sound with corrections.** The design, the code and every "holds" verdict stand. The one "changes" (age < 72 y) is not a result: it has flipped twice as draws arrived, and six reruns of the same half place it at the 2nd to 46th percentile. Its tauopathy explanation is not supported.
**What "holds" can claim is narrower than the report says.** AMI's null spread is mostly seed noise, and no single population's loss moves it detectably. The null does not fix nuclei per donor or cell mix. The per-cluster screen is at chance in arm H but not in arm U. Reading arm U for age and APOE has no basis.

## What was checked, and how

| Check | Method | Result |
|---|---|---|
| Code against `methods.md` | Read `b4lib.py`, `02_design.py`, `04_tasks.py`, `05_aggregate.py` | Each does what the methods say: stratified donor draws per study × condition, the same cell cap for half and draws, the protocol rerun per subset (own HVGs, PCA, Harmony, Leiden), AMI and ARI against the reference restricted to the subset, exact kNN in both embeddings on the same cells, best-match Jaccard, p = (1 + b)/(R + 1) |
| Headline numbers | Recomputed every percentile and p from the per-run JSONs (`c1`) | Identical to B4's `headline.tsv` when restricted to B4's interim runs (64 values, largest difference 0). At the 14:58 snapshot no half "changes" in arm H. Arm U now "changes" for age < 72 y (finding 1) |
| Matching of the null | Per run: nuclei, effective donors, study shares, class mix (`c2`, `c2b`) | Halves often sit at the extremes of the null on these (finding 3) |
| Per-cluster screen | B4's rule applied to each matched draw against the others (`c3`) | About 3.9 flags expected per arm. Arm H 4, arm U 10 (finding 6) |
| age < 72 y | CBD/PiD and GSE327289 nuclei as predictors within the null (`c4`) | Neither explains the half's position (finding 1) |
| AMI sensitivity | Merging each reference cluster into a neighbour (`c5`) | No single merge moves AMI by 2 null SDs (finding 2) |
| p resolution | Clopper–Pearson intervals; the predictive chance of "changes" at R = 100 (`c6`) | Verdicts at the margin are coin flips (finding 4) |
| Seed reruns | NEMO job 63974315: `sex=female`, `age=lt_median`, `age=ge_median`, 6 seeds each, B4's `b4lib.py` (identical md5) (`c7`) | The "changes" and the Sst loss are seed events. Female kNN is consistently low (findings 1, 2, 6, 7) |
| Not re-checked | | Counts extraction and normalisation check (`01_prepare.py`). The reference's reproduction of the teams' clusterings (AMI 0.89 and 0.86). The UMAPs. fable5.1's per-cluster table. The ALL pool |

---

## Verified findings, ordered by how much they change the conclusions

### 1. The single "changes" verdict (age < 72 y) is a seed and R artefact, and the tauopathy reading is not supported (report §1 table; §2 "`age < 72 y` (interim 'changes')"; log 14:35)

**The verdict flips as draws arrive.** The p threshold allows no exceedance below R = 79 and one from R = 79 (finding 4). So with one or two draws near the half, the label changes with R:

| When | R | Draws ≤ half, arm H AMI | Verdict H | Draws ≤ half, arm U AMI | Verdict U |
|---|---|---|---|---|---|
| B4's interim (14:29) | 52 | 0 | **changes** (p 0.019) | 1 | holds (p 0.038) |
| 14:43 | 64 | 1 | holds (p 0.031) | 1 | holds (p 0.031) |
| 14:58 | 85 | 2 | holds (p 0.035) | 1 | **changes** (p 0.023) |

Given 1 of 85, the chance that arm U still reads "changes" at R = 100 is about 0.72 (beta-binomial predictive, `c6`). The 95% interval for the half's tail probability is [0.000, 0.064] in arm U and [0.003, 0.082] in arm H. The data cannot place it on either side of 0.025.

**The half's own run was a low draw.** The half was run once. Six reruns of the same half with new seeds (same protocol, same code, new cell subsample and algorithm seed), placed in B4's null:

| Measure | Original run (percentile) | Six reruns (percentiles) | Median of reruns |
|---|---|---|---|
| AMI, arm H | 2.4 | 2, 2, 11, 14, 39, 46 | 12 |
| AMI, arm U | 1.2 | 0, 11, 26, 46, 48, 54 | 36 |
| kNN, arm H | 25.9 | 5, 6, 15, 21, 26, 27 | 18 |

The half does sit a little low in arm H: all 7 runs are below the null median, with a mean shift of −1.3 null SDs. That is well short of the threshold, and no single run can resolve it (finding 2).

**The tauopathy explanation does not hold up.**

- **B4's counts are right.** 10 of the 24 younger tauopathy donors are CBD or PiD, against 5 of the 24 older ones.
- **The enrichment is weak.** Against random draws of 24 from 48 (15 CBD/PiD), P(≥ 10) = 0.11; the expected count is 7.5. Fisher's test of 10/24 against 5/24 gives p = 0.21.
- **Within the null, the CBD/PiD count does not predict the measure.** The matched draws hold 3 to 11 CBD/PiD donors, a wider range than the half's difference. Their CBD/PiD count does not predict AMI (Spearman ρ −0.08 in H, −0.09 in U). Adjusting for it leaves the half at the 2.4th (H) and 3.5th (U) percentile.
- **Nor does GSE327289's nuclei count explain it.** The half has fewer GSE327289 nuclei than about 98% of its draws (10,657 against a median of 12,076). Adjusting for that moves it only to about the 6th percentile.

So "confounded with tauopathy subtype" and "probably not about age" are not shown. What the flag tests here should also be said plainly:

- GSE284141 (92% of the half's nuclei) is identical in every draw.
- Of the 27 GSE327289 donors that vary, 24 are tauopathy donors.
- So in this pool, age is effectively age within GSE327289's tauopathy donors.

**Fix.**

- Report age < 72 y as **holds**, with "a small, consistent AMI shortfall in arm H (about −1.3 null SD over 7 seeds), below the threshold, cause not identified".
- Do not bold a verdict that depends on R.
- Drop the tauopathy reading, or give it as one untested possibility with the 0.11 enrichment probability.

### 2. One run per half, against a null whose AMI spread is mostly seed noise; and AMI cannot see a single population (report §1–2 "holds"; §7)

**AMI's null spread is seed noise.** For the three rerun halves, the half's own seed-to-seed SD compares with the whole matched-null SD as follows:

| Measure | Half SD / null SD | What it means |
|---|---|---|
| AMI | 0.96–0.99 (age halves, arm H); 0.61–1.07 elsewhere | The null spread of AMI is almost entirely Leiden and subsample noise; donor choice adds little |
| kNN preservation | 0.00–0.45 | kNN is stable within a half; its null spread is mostly about which donors are drawn |

So the AMI test is valid but weak: its null is mostly the seed noise of a single run, and a real shift in AMI must exceed about 2.3 seed SDs to be called from one run. kNN preservation is the informative measure of the two. The seed ceiling job (pending) will give the same figure for the full data.

**AMI is blind to the loss of any one population.** In a 50,000-nucleus sample of the female half, merging each reference cluster (arm H) into its nearest same-class cluster gives these AMI drops (`c5`):

| Cluster merged | AMI drop | In null SDs (0.0139) |
|---|---|---|
| Sst (1.4% of nuclei) | 0.005 | 0.39 |
| Pvalb (2.4%) | 0.0075 | 0.54 |
| Protoplasmic astrocytes (5.6%) | 0.017 | 1.24 |
| Largest oligodendrocyte subcluster (11%) | 0.024 | 1.72 |
| Any single cluster | — | none reaches 2 SDs |

**What "holds" can mean.** "Structure holds" on AMI means only that no change spanning several large populations occurred. It says nothing about any one population. That rests on the per-cluster screen alone, and in arm H the screen flags no more pairs than chance would (finding 6).

**Fix.**

- Run each half with K ≥ 5 seeds and report the spread of its runs. Better, run every draw with the same K and compare means; the null then shrinks to its donor component. The cost is K× the run time. Rerunning only the clustering step may capture most of it: in the age ≥ 72 y half, arm U uses the same cells and PCA in every rerun (its kNN value is identical across seeds), yet AMI still varied at 0.6 of the null SD.
- Say in the headline that "holds" means "no detectable change in the overall partition or in neighbourhoods".
- Give the detectable size, for example from the merge table above.

### 3. The matched null fixes donors per study × condition, but not nuclei per donor or cell mix, and the halves sit at the extremes of both (methods 1.5; report §1 "removes size and study composition")

**The matching leaves nuclei free.** Matching on donor counts leaves free how many nuclei each donor brings, and so each study's share of the 50,000-nucleus sample. It also leaves free the cell-type mix that results. Percentile of each half among its own matched draws (`c2`):

| Half | Covariate on which the half is extreme |
|---|---|
| age < 72 y | nuclei available 2.4; GSE327289 nuclei 2.4; glial share 97.6; vascular share 3.5 |
| age ≥ 72 y | cells actually used 98 (95 of 99 draws used fewer); glial share 0.0 |
| APOE ε4 carrier | nuclei available 0.0; GSE243292 nuclei 0.5 |
| no ε4 | nuclei available 100; GSE243292 nuclei 98.2 |
| female | effective donors 2.0; GSE287652 nuclei 4.0 |
| male | effective donors 97.6; GSE287652 nuclei 97.6 |
| pmi ≥ 26.5 h | glial share 98.0; immune share 3.1; unresolved 0.0 |

For APOE the reason is visible in GSE243292: its two no-ε4 AD donors are its two largest AD libraries (12,580 and 10,464 nuclei). The ε4 half takes the other six of the eight AD donors, while 27 of every 28 random draws of six include at least one of the two.

**The measures depend on these.** Within the null, nuclei and class mix explain R² = 0.02–0.74 of a measure's variance. The largest values are for the PMI halves (0.56–0.74) and APOE's kNN (0.53–0.57).

**Adjusting moves the borderline percentiles, in both directions** (leave-one-out residuals, `c2`, `c2b`):

| Half, measure | Raw percentile | Technical covariates only | With class mix |
|---|---|---|---|
| age ≥ 72 y, kNN H / U | 2.0 / 3.0 | 4.0 / 9.1 | 22 / 31 |
| age < 72 y, AMI H / U | 2.4 / 1.2 | 12 / 15 | 1.2 / 4.7 |
| female, kNN H / U | 9.1 / 6.1 | 18 / 20 | 26 / 23 |
| male, kNN H / U | 48 / 47 | 18 / 11 | 11 / 12 |
| pmi ≥ 26.5 h, kNN U | 5.1 | 1.0 | 17 |

These fits use 85 to 99 draws and 3 to 8 covariates, so they are rough. The point is that verdicts at the margin depend on things the matching was meant to remove.

**One case is clear: the age ≥ 72 y kNN "borderline" is a cell-number artefact.**

- **The cap does not equalise cells here.** This half has 26,278 nuclei, under the 50,000 cap, so its n_target is all of them. Draws with fewer nuclei use all of theirs: 95 of 99 ran on fewer cells than the half (median 24,798).
- **kNN falls with cell number** (Spearman ρ −0.45 in H, −0.52 in U).
- **Among comparable draws the half is not extreme.** Among the 12 draws that used ≥ 26,000 cells, the half sits at the 17th percentile.

The report's explanation ("the cell types it holds are a small, fine-grained part of the reference") accounts for the absolute value, not the percentile.

**Fix.**

- **Match nuclei, not only donors.** For each draw, sample per study × condition stratum the same number of nuclei the half has there. This holds study and condition shares in the 50,000 fixed.
- **Equalise N for halves under the cap.** Subsample the half and every draw to a common N, for example the smallest draw's nuclei count.
- **Report the half's percentile on these covariates beside each verdict.** Class mix is arguably part of what a flag does; if it is not matched, say so in the report.

### 4. The p-value: valid, but too coarse for a binary rule at 0.025, and the rule's level changes with R (methods 1.7)

**Valid.** p = (b + 1)/(R + 1) is a valid Monte Carlo permutation p-value (Phipson & Smyth 2010, *Stat Appl Genet Mol Biol* 9:39), provided the half is exchangeable with within-stratum random draws under the null. Finding 3 shows the half often differs from its draws in nuclei and cell mix. So a rejection says "these donors differ", not "this flag changes the structure".

**Resolution.**

- The smallest attainable p is 1/(R + 1), that is 0.010 to 0.019 for R = 51 to 100.
- p ≤ 0.025 means b = 0 for R ≤ 78 and b ≤ 1 for R ≥ 79. The rule's actual size per measure therefore moves with R, from 1/79 = 0.013 at R = 78 to 2/80 = 0.025 at R = 79 (0.020 at R = 100), and a borderline verdict flips with R (finding 1).
- **Where the uncertainty sits.** Every borderline case has a 95% interval for its tail probability spanning about [0.00, 0.06–0.09]. These are age < 72 y AMI in both arms, and age ≥ 72 y kNN in both arms.
- **Monte Carlo and Gaussian tails disagree.** A Gaussian tail from the null's mean and SD gives p = 0.011 for age < 72 y AMI H (empirical 0.035), and 0.020 for pmi ≥ 26.5 h kNN U (empirical 0.061).

**Bonferroni over the two measures** is valid. It costs little: AMI and kNN are only weakly correlated within the nulls (Spearman −0.42 to +0.51). A min-p combination over the same draws would be exact, but this is not where the problem lies.

**Multiplicity across halves is not stated**, although methods 1.7 promises it.

- With 8 testable halves in arm H, each at size ≤ about 0.04, about 0.3 chance "changes" are expected; P(at least one) ≈ 0.28.
- ALL adds 14 halves, and arm U doubles the count again.

**Fix.**

- Report verdicts only at the final R.
- Give the Clopper–Pearson interval with each p.
- Where the interval straddles 0.025, add draws sequentially (Besag & Clifford 1991, *Biometrika* 78:301) or label the half "unresolved".
- State the expected number of chance "changes" for each pool.
- A flag-level test would also help: random splits of the same strata into two groups of the halves' sizes, both re-clustered, with a statistic over both halves. It halves the number of tests and uses the complementary half instead of ignoring it.

### 5. Reading arm U for age and APOE is not justified, and was chosen after arm H's result (report §5 last bullet; §2)

**The batch facts in this object** (`cells.parquet`, per library):

- GSE327289's "AD Progression" batch holds all 16 AD donors and all 7 control donors.
- Its "Tauopathy" batch holds the 48 tauopathy donors, and a second library from 5 of the 7 controls.
- So the "12 controls split 7/5" are 12 libraries from 7 donors, 5 of whom bridge the two batches.

**What Harmony on batch removes.** Harmony on `batch` removes the difference between the batches, which is mostly tauopathy against AD-plus-control. It does not touch AD against control, which share a batch. So "(and part of AD from control)" is not right.

**Why that does not affect the flag tests.**

- The matched draws fix condition, so every flag contrast inside GSE327289 is a contrast within condition:
  - age among tauopathy donors (one batch);
  - age or APOE among AD donors (one batch);
  - age among controls (all 7 GSE327289 controls are non-carriers, so for APOE they are the same in every draw).
- Batch correction does not remove within-batch variation. So arm H is not blind to age or APOE structure, and "arm U is the one to read for those" has no basis.
- Arm U keeps the between-batch, between-condition structure. That structure is held fixed by the matching in both arms anyway.

**Arm H is the pre-specified primary arm** (methods 1.7). Moving to arm U after arm H gave "changes" is a forking path. As it turned out, the two arms behave alike for age < 72 y: both are near the 1st to 2nd percentile in the original run, and their rerun medians are at the 12th (H) and 36th (U) percentile.

**Integrating within each half is right.** It is the analogue of re-analysing filtered data, and the draws integrate the same way, so it does not bias the half-against-null comparison. Two small batch imbalances remain:

- GSE284141's two batches are not strata. They happen to be balanced 4 : 4 for the PMI halves.
- The bridging controls: the age < 72 y half's one control has no Tauopathy-batch library, while 5 of the 7 controls its draws pick from do.

**Fix.**

- Keep arm H as primary and report arm U beside it.
- Delete the sentence directing readers to arm U, and correct the batch facts.

### 6. Per-cluster screen: the right reading in arm H, the wrong one in arm U; the Sst loss is a seed event (report §3)

**Expected count under the null.** The rule ("J ≤ 0.5, below the null's 5th percentile, null median > 0.5") was applied to each matched draw as if it were the half, against the remaining draws. That gives the rule's realised false-positive rate per pair. Summed over the assessable pairs, it is **3.9 expected flags in each arm**. That is not "a 5% screen on 156 pairs expects up to about 8": the J ≤ 0.5 condition makes the screen stricter than 5%.

**What the arms show.**

- **Arm H.** 4 flagged against 3.9 expected (P(≥ 4) ≈ 0.54). Chance, as B4 says.
- **Arm U.** 10 flagged against 3.9 expected (P(≥ 10) ≈ 0.006 if pairs were independent). The flags are concentrated in `sex=female` (4) and the PMI halves (5), so "also at chance level" is wrong. Several of them are artefacts of comparing unlike counts: the half holds few of the cluster's cells while the draws hold many.
  - U10 L2/3 IT in the female half: 36 cells against a draw median of 602.
  - U3 neuron+glia in pmi ≥ 26.5 h: 583 against 4,962.
  - U8 T/NK in pmi ≥ 26.5 h: 30 against 58.

**The Sst merge in the female half is a seed event** (six reruns):

| Cluster | Original | Six reruns |
|---|---|---|
| H20 Sst | 0.39 | 0.38, 0.82, 0.86, 0.88, 0.90, 0.90 |
| U4 Sst | 0.39 | 0.86–0.93 |
| H7 Pvalb | 0.49 | 0.48, 0.73–0.86 |

**Not tested at all.** Clusters with fewer than 30 cells in a half but present in most of its draws are not tested. One example is U42 ependymal in the male half: 28 cells, while 57 of its 85 draws hold 30 or more. These are flag-linked absences (composition), and they should be counted.

**Fix.**

- Compare a half's J only with draws that hold a similar number of the cluster's cells, or require the half's count to be within the draws' 10th–90th percentile.
- State the expected count from the null as above.
- Rerun the half for any flagged pair before reporting it.
- Word the conclusion as "no population was detectably lost", not "no population depends on a flag".

### 7. Sex holds, but in the custom object the female half's neighbourhoods are consistently low (report §2 "Sex does not change the structure ... the clearest answer")

**The female half's kNN preservation is consistently low.** In arm H it sits at the 9.1st percentile (p 0.10) and in arm U at the 6.1st (p 0.07). Over seven runs it is at the 1st–9th percentile in H and the 2nd–7th in U. All seven runs fall below the null median, about −1.8 to −1.9 null SDs.

**What that is.** It is a stable property of the half, below the threshold. Part of it is that the female half has fewer effective donors than 98% of its draws (a few large-library donors dominate its 50,000 nuclei). Adjusting for that and for study shares moves it to the 18th–20th percentile (23rd–26th with class mix). The fable5.1 object does not show it (70th and 28th).

**Fix.** "Holds" stands. Say that the fable5.1 result is the clean one. Say that in the custom object the female half keeps neighbourhoods consistently a little worse, partly because fewer donors dominate its nuclei.

### 8. Statements the tables do not support (smaller)

- **"The sex halves sit inside that range" (fable5.1 ceiling).** The female half's AMI H (0.829) is below all 10 cell-subsample runs (0.836–0.852). Both halves' kNN H (0.356, 0.334) are below all of them (0.357–0.375). The comparison is also the wrong one, since those runs keep every donor.
- **"Arm U gives higher AMI and kNN preservation for every subset."** True for kNN (all 743 runs). For AMI it holds in 87% of runs. It holds in 24% of the age ≥ 72 y runs, and not in that half's own run or in the pmi ≥ 26.5 h half's.
- **The age ≥ 72 y explanation, and the "up to about 8" chance count.** Both are corrected in findings 3 and 6.
- **The expected number of chance "changes"** is promised in methods 1.7 but missing from the report.
- **"12 controls split 7/5" and "part of AD from control".** Both are wrong (finding 5).

---

## Suspected findings (not verified; the ALL pool was still running)

**S1. In ALL, the library-level flags will "change" by construction.**

- **What the halves contain.** Chemistry, region and sort split GSE263468's libraries:
  - NeuN+ libraries hold neurons only;
  - V1 and BA9 differ in neuron subtypes;
  - Drop-seq and 10x differ in depth.
- **Why random draws cannot match them.** Random library draws within study × condition mix library types. So the halves differ from their draws in cell content by design.
- **What a verdict would show.** A "changes" verdict would show only that the libraries hold different cells.
- **A mislabelled half.** `sort=sorted` also includes all of GSE327289 (wholly in that half), as in the B3 review's finding 1b/1d.
- **Fix.** Stratify library draws by library type, compare the NeuN+ half with neuron-restricted draws, and name the half "NeuN+ (GSE263468)".

**S2. In ALL, donor-level draws will not hold library type, region or chemistry.**

- **Why.** GSE263468 donors' units mix All-nuclei and NeuN+ libraries, several regions and three chemistries. Donor-level draws will not hold any of these fixed.
- **Age.** In GSE263468, age is nearly collinear with condition (B3 review, finding 6).
- **What to expect.** The null will be matched worse than in excGSE263468. Run `c2` on ALL before reading any ALL verdict.

**S3. The female kNN shortfall may come from the custom team's integration.** It is present in the custom object only. That may follow from the donor structure the custom integration leaves (B1: donor explains 23% of within-class variance, against 4% for fable5.1). With more donor structure, neighbourhoods depend more on which donors dominate a 50,000-nucleus sample. Not tested.

---

## The questions asked, answered briefly

1. **The matched null.**
   - The right comparison in kind: a within-stratum permutation of donors, which removes size, study and condition.
   - As implemented, it does not hold nuclei per donor, study shares within the cap, cell number below the cap, or cell-type mix. Halves sit at the extremes of these (finding 3). Chemistry and region are constant within study in this pool, so they are held.
   - The p is well defined but coarse. Its threshold changes from b = 0 to b ≤ 1 at R = 79, so borderline verdicts flip.
   - Bonferroni over two weakly correlated measures is fine; multiplicity across halves is the gap (finding 4).
2. **The two arms.**
   - Harmony on batch does not remove within-condition flag structure in GSE327289, so reading arm U for age and APOE has no basis, and it was post hoc.
   - Integrating within each half is correct and is mirrored in the draws (finding 5).
3. **The measures.**
   - **AMI.** A sensible summary of the dominant partition. It is dominated by seed noise and blind to any single population (finding 2).
   - **kNN.** Computed on comparable spaces: the same cells, exact search, the same k, each subset's own embedding against the reference embedding restricted to the subset. Its seed noise is small, so it is the more informative measure. But it depends on the number of cells (finding 3).
   - **The per-cluster split into flag, size and donor or study absence** is sensible in design, but the rule does not condition on the cluster's cell count.
   - **"4 of 156 is about chance."** Right for arm H, for the wrong reason (3.9 expected, not "up to 8"). Wrong for arm U, with 10 against 3.9 (finding 6).
4. **The "changes" verdict.**
   - Not stable: it has flipped twice. It is not robust to the seed. It is not explained by tauopathy subtype, nor by the half's GSE327289 nuclei (finding 1).
5. **Overstatements.**
   - The bold interim verdict.
   - "Probably not about age" and the tauopathy confound.
   - "No population depends on a flag".
   - "U also at chance".
   - "The clearest answer" for sex without the female kNN caveat.
   - The fable5.1 ceiling sentence.
   - "Every subset" (findings 1, 6, 7, 8).

## What would change in the report

| Statement | Change |
|---|---|
| `age < 72 y`: **changes** (interim); "confounded with tauopathy subtype … probably not about age" | Holds. The verdict flipped with R (H: changes at R = 52, holds at 64 and 85; U: changes at R = 85). Six reruns put AMI at the 2nd–46th percentile (H). A small, consistent AMI shortfall in arm H, cause not identified. The CBD/PiD enrichment has P = 0.11 under random draws and does not predict AMI within the null |
| `age ≥ 72 y` borderline on kNN; "low because the cell types … are a small, fine-grained part of the reference" | The percentile is a cell-number artefact. The half ran on more cells than 95 of 99 draws, and kNN falls with cell number; among comparable draws it is at the 17th percentile |
| "Arm U is the one to read for those" (age, APOE) | Delete. Arm H is primary as pre-specified. Harmony on batch does not remove within-condition flag structure. Correct "12 controls split 7/5" to 12 libraries from 7 donors, 5 bridging |
| "Sex does not change the structure … the clearest answer" | Keep for fable5.1. Custom: holds, but the female half's kNN is at the 1st–9th percentile in all seven runs (below threshold), partly from fewer effective donors |
| "4 of 156 … no more than chance (up to about 8)"; "Arm U … also at chance level"; "no population depends on a flag" | About 3.9 expected per arm. Arm H 4 (chance); arm U 10, partly from comparing a half holding few of a cluster's cells with draws holding many. The Sst merge does not recur in reruns. "No population was detectably lost" |
| "The sex halves sit inside that range" (fable5.1 ceiling) | Female AMI H and both kNN H values are below all 10 cell-subsample runs; that baseline is not the right comparison |
| "Structure holds" (headline) | Add what it can detect. AMI cannot see the loss of any one population (≤ 1.7 null SDs for any single merge), and its null spread is mostly seed noise. State the expected number of chance "changes" |

---

## Addendum: follow-up check of version 3 (2026-11-13, about 16:55–17:15 UTC)

I read `report.md` version 3 in full, including section 9, `methods.md` §1.8 and §4, and the new or changed scripts (`02b_design_libmatch.py`, `07_null_covariates.py`, the Clopper–Pearson code in `05_aggregate.py`, `compare_within` in `b4lib.py`). I checked the new tables against the report: `tables/ALL_custom/headline_libmatch.tsv`, `null_covariates.tsv`, `adjusted_percentiles.tsv`, `run_covariates.tsv`, `cluster_recovery_libmatch.tsv`, and `tables/EXC_custom/headline.tsv`. §1.8 predates the ALL library-flag results: the superseded copy that contains it is timestamped 15:06, and the library-matched job was submitted after it.

I ran one small NEMO job (63979122, `ncpu`, 5 min, B4's current `b4lib.py`, writing only to `review/b4/share_matched/`). It reran the two ALL "changes" halves with each study's share of the 50,000 nuclei set to the median of their draws, 3 seeds each. Scripts: `B4_checks/c8_share_matched_summary.py`, `c9_libmatch_details.py` and `nemo/share_matched/`.

### Verdict on version 3

**Sound, with small corrections.** Every finding is addressed, the nuclei-matched null being a stated and costed limitation. The two ALL library-level departures are real departures from their null. They also survive matching each study's share of the sample, which version 3 could not test.
**Three statements still need changing.** Region "other"'s neighbourhood shortfall does not disappear when shares are matched; its T-cell "loss" is a study-weighting artefact; and age ≥ 72 y is only partly a cell-number effect. That last overstatement was mine. Chemistry is technical, but chemistry and donor set are not separated.

### 1. Status of each finding

| Finding | Status | Where in version 3 |
|---|---|---|
| 1. age < 72 y "changes" | **Addressed** | §2. "holds (unresolved), not a result"; the tauopathy reading is withdrawn |
| 2. One run per half; AMI blind to single populations | **Addressed** | §1 header and §8. The ALL library halves have 5 seeds; the excGSE263468 halves keep one run (stated) |
| 3. Null not matched on nuclei or cell mix | **Partly** | The covariate percentiles and post-hoc adjustment are added; the nuclei-matched null was not run (§6: stated and costed). Two corrections are below (point 4) |
| 4. p resolution; multiplicity | **Addressed** | Clopper–Pearson intervals, the "unresolved" label and the chance count (about 0.3 per arm). One property of the label is unstated (point 4) |
| 5. Arm U for age and APOE; batch facts | **Addressed** | §5 |
| 6. Per-cluster screen | **Addressed** | §3. Arm U's flags are not rerun (stated) |
| 7. The female half's neighbourhoods | **Addressed** | §2 |
| 8. Smaller statements | **Addressed** | §4 and §5 |
| S1. Library flags "change" by construction | **Addressed** in advance | §1.8. The draws are stratified by the other two library attributes; sort is judged within neurons; the sorted half is relabelled |
| S2. Donor draws do not hold library mix | **Addressed** | Covariate percentiles are given beside each donor-level ALL verdict |
| S3. The female shortfall and the custom integration | Noted as untested | §2 |

### 2. Is the library-type-stratified null sound?

**In principle, yes.** Libraries are drawn within study × condition × the two *other* library attributes, so only the flag's own attribute varies between half and draws. Under the null, libraries are exchangeable within those strata, and the permutation logic holds. Three properties stay free.

1. **Library size.** Every library-level half sits at the 0th or 100th percentile of its draws on nuclei and on each study's share of the 50,000 (`null_covariates.tsv`). For chemistry "other", GSE263468 makes up 0.58 of the sample, against 0.67–0.72 in every draw. **My share-matched reruns remove this difference, and the departures remain** (`c8`):

   | Half | Measure (arm H) | Draws: median (SD) | B4's 5 reruns | Share-matched, 3 seeds | Percentile among draws | Gap closed |
   |---|---|---|---|---|---|---|
   | chemistry "other" | AMI | 0.852 (0.010) | 0.813–0.827 | 0.804–0.821 | 0, 0, 0 | none (widened) |
   | | kNN | 0.406 (0.006) | 0.316–0.321 | 0.309–0.311 | 0, 0, 0 | none (widened) |
   | | kNN within neurons | 0.602 (0.007) | 0.526–0.530 | 0.504–0.513 | 0, 0, 0 | none (widened) |
   | region "other" | AMI | 0.827 (0.009) | 0.775–0.797 | 0.784–0.792 | 0, 0, 0 | 9% |
   | | kNN | 0.455 (0.010) | 0.417–0.423 | 0.426–0.432 | 0, 0, 0 | 27% |
   | | AMI within neurons | 0.803 (0.016) | 0.713–0.739 | 0.729–0.745 | 0, 0, 0 | 16% |

   Arm U behaves the same way: all share-matched runs are at the 0th percentile, z −2.3 to −19. One exception is chemistry's within-neuron AMI: one share-matched run sits at the 12th percentile. Library size, through study weighting, is not what makes these halves depart.

2. **Donors.** In GSE263468, 28 of 46 donors were profiled with a single chemistry. So the chemistry "other" half holds fewer effective donors than every one of its draws (36 against more; 0th percentile). Region "other" is matched on this (44th).

3. **How far the draws are from the half.** The chemistry draws share 83% (80–86%) of the half's 198 GSE263468 libraries; region draws share 48% (`c9`). The chemistry null is therefore "the half with about a sixth of its GSE263468 libraries swapped for 10x v3 ones", and the half is the end point of that continuum. That is a valid test. But the null's spread reflects small perturbations, so very large z values (−13 to −19 on kNN) say little about the size of the effect next to other flags.

**Fix.** Keep the design. State the two unmatched properties beside the verdicts, donors as well as size. The share-matched result can be quoted from here.

### 3. The two ALL "changes": is chemistry technical and region biological?

**Both are robust departures** over 8 runs (B4's five reruns and my three share-matched ones):

| Half | Measure | Draws at or below each run |
|---|---|---|
| region "other" | Every measure, both arms, whole and within neurons | None, in all 8 runs |
| chemistry "other" | kNN, whole and within neurons, both arms | None, in all 8 runs |
| chemistry "other" | Whole-structure AMI | At most 1 of 50 |
| chemistry "other" | Within-neuron AMI | 0–6 of 50 |

"Unresolved" reflects only R = 50 (point 4), and the report should say so beside the label. For example: "below every draw, or all but one or two, in all 8 runs; unresolved only because R = 50".

**Chemistry "other": technical. I agree.** Nothing biological follows chemistry. But two things remain open:

- **Chemistry is not separated from donor set.** The half has fewer effective donors than every draw, so chemistry or depth and the donor set are not separated. "Chemistry together with depth and the donors run on each" is the right wording.
- **"The deeper 10x v3 libraries shape the pooled clustering more than the rest" is not shown.** The share-matched runs show it is not about how many nuclei those libraries contribute; it is about which libraries they are.

The Chandelier "loss" depends on the seed. In the share-matched runs the best Jaccard is 0.08, 0.08 and 0.90, against a draws' median of 0.96. So "not resolved without 10x v3" should read "lost in most runs".

**Region "other": biological, in the sense of cortical area. I agree, with two corrections.**

- **The neuron losses persist with shares matched:**

  | Cluster | Share-matched J | Draws' median |
  |---|---|---|
  | H31 L4 IT | 0.10, 0.11, 0.29 | 0.70 |
  | H26 L6b | 0.29–0.33 | 0.89 |
  | H11 L2/3 IT | 0.21–0.52 | 0.69 |

  These are B1's area-defined populations.
- **Correction 1: the T-cell loss is study weighting.** H37 T cells (95% GSE327289, a study identical in half and draws) go from J 0.29 in B4's half to 0.82–0.83 with shares matched, equal to the draws' median. The report calls this "unexplained". It is an artefact of GSE327289's larger share in the half, and should be listed with the count artefacts.
- **Correction 2: the kNN shortfall does not disappear.** §1.3 and §2 say region "other"'s kNN shortfall "disappears after the post-hoc covariate adjustment (86th–94th)". With shares actually matched, kNN stays below every draw (z −2.6 in H, −2.3 in U). The adjustment extrapolated beyond the draws' range and got the wrong answer. Delete that sentence and the 86th–94th figure.
- **What the verdict means.** Like sort, region changes which neurons are present by design: BA7 and BA17 hold area-specific types. So "structure changes" for region is the expected consequence of different neuron content, consistent with B1. It does not show that the clustering is unstable. Say that beside the verdict.

### 4. The post-hoc adjustment and the Clopper–Pearson labels

**`07_null_covariates.py` is implemented correctly.**

- **The model.** OLS within the null, with the half's residual placed among leave-one-out residuals. Only the half's first run (`halflib` rep 0) is used, and covariates constant in the null are dropped. It is the same model as my `c2`/`c2b`, with study shares added to the technical set.
- **Where it can be trusted.** In ALL it uses up to 9–11 covariates on 50 draws, so its percentiles are noisy. For the library-level halves it extrapolates. §1.3 says so, but §2 then uses it, and the direct test contradicts it (point 3). Use it only for donor-level halves, where the half lies inside the draws' covariate range.

**age ≥ 72 y: I overstated finding 3.** I wrote "One case is clear: … a cell-number artefact". B4's adjustment puts the half at the 3rd percentile (technical covariates) or the 10th (with class mix). My comparison among the 12 draws with as many cells gave the 17th. The right wording is "partly cell number; still low after allowing for it (3rd to 17th percentile), below the threshold either way". The report's "the kNN borderline is about cell number" took my wording and should change with it.

**The Clopper–Pearson computation is correct.** It uses beta quantiles; for 0 of 50 the upper end is 0.071.

**One property of the label is not stated for excGSE263468.**

- **Why it cannot say "changes".** "Changes" needs the upper end at or below 0.025. With no draw below the half, that requires R ≥ 146, since 1 − 0.025^(1/R) ≤ 0.025 only from R = 146. At R = 100, 0 of 100 gives an upper end of 0.036. So in excGSE263468 too, every half can only be "holds" or "unresolved"; §1.3 states this for ALL only.
- **Make the table consistent.** The age < 72 y arm U entry ("changes by the rule; not a result") should show its label, "unresolved", as `headline.tsv` does.
- **What the interval measures.** It covers only Monte Carlo error in the p. For the library halves the larger questions are what the null leaves unmatched (point 2) and the seed (answered by the reruns).

### What still changes a conclusion

1. **region "other".** The neighbourhood shortfall stands with shares matched. Delete "disappears after adjustment". The T-cell loss is a study-weighting artefact, not an unexplained region effect. The verdict reflects area-specific neuron content by design.
2. **chemistry "other".** Technical, but not separated from donor set. The v3-depth mechanism is a hypothesis. The Chandelier loss is seed-dependent.
3. **age ≥ 72 y.** "Partly cell number", not "about cell number". The error was mine in the first review.

The rest is wording: state that the Clopper–Pearson label cannot return "changes" below R = 146, and describe the two ALL departures as "below every draw, or all but one or two, in all 8 runs".
