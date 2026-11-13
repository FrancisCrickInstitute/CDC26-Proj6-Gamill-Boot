# Statistical review of B1: which metadata structure the pooled embeddings and clusterings

Reviewer: an agent that wrote none of Track B's analyses, for Mrinal Joshi. 2026-11-13.

**Material reviewed**

- `analyses/metadata_structure/`: report, methods, README, log, scripts 00–07, tables, `results/`.
- The brief `2095`.
- B1's extracted `obs`. The local copies are md5-identical to NEMO's `work/`.

**How the checks ran**

- On NEMO, through B1's own Python environment, read-only: B1's embeddings (jobs 63973615–17, `ncpu`).
- Locally, on the `obs` copies: everything else.
- Code and outputs are in `B1_checks/` (see its README).

**Not re-checked**

- The extraction (step 00).
- The cross-team barcode matching (04).
- The PR #542 cross-check.
- The figures, apart from the star rule of Fig 1 panel b.

## Verdict

**Sound with corrections, two of them major.** The variance decomposition is computed as described. Every R² and permutation p in B1's tables reproduces exactly. The inventory and flags are usable, and "donor is the largest structure, and the NeuN sort does not move same-class nuclei" holds.
**The disease-related conclusions are stated more strongly than the numbers allow.**

- The donor-level null ignores within-study batch and library design. Respecting it removes three of five "condition exceeds the null" results and the AD signal in excGSE263468. It leaves the PMI split exceeding the null in both ALL objects. The report's text calls PMI null by quoting the numeric slope, while its own figure stars the split in four objects on raw p, the same criterion the text uses to promote AD.
- The astrocyte AD shift is one test of the same donors measured twice. It is fragile in the custom team's version and absent in the only independent donors.
- Four metadata statements need correcting: the GSE243292 XIST claim, "AD vs Control is clean" in GSE327289, the condition field names, and sex "structures no embedding".
- The one cluster B1's table calls PMI-defined is a two-donor doublet/ambient artefact. It reaches the table only through an exception added after the results were seen, and the report's text says no PMI cluster exists.

## What was checked, and how

| Check | Method | Result |
|---|---|---|
| PCR = trace R² | Read `02_structure_metrics.py`; B1's `pcr_check.json` | Correct. All dimensions of the graph embedding are used: 50 for custom Harmony, 30 for fable5.1 Harmony, 30 for ClawBio scVI. Each dimension is weighted by its variance and each nucleus counts once. The within-class R² pools classes by their within-class sum of squares. B1's check agrees with explicit scIB PCR to about 1e-15 |
| `r2_within_unit` and its null | Re-implemented independently (`rv_perm.py`) on the five embeddings, same strata, same permutation scheme and seed | Every R² and p identical to `covariate_ranking.tsv`. For example, ALL custom AD vs Control is 0.0202, p 0.004; EXC custom 0.0267, p 0.030; ALL custom chemistry within donor 0.0163; sort 0.0033, p 1.0 |
| The same tests with the design held fixed | Strata of study × batch × chemistry × region × sort. Donors permuted within study, or within study × batch where every donor sits in one batch. Library-level covariates each tested with the other two held fixed | Findings 1 and 4 |
| Nuclear depth | Slope of the embedding on log genes within class, within class × study, and within class × library | Finding 5 |
| Cluster rule | Re-implemented on the `obs`. The counts of donor-defined clusters match B1 (8 / 5 / 2 / 4 / 4). Simulated the rule under donor values permuted within study | Finding 6 |
| Astrocyte test | Recomputed from the `obs` (4,999 permutations). Added batch blocks, leave-one-study-out, an oligodendrocyte-share adjustment and the cross-team correlation, plus a test in GSE263468's donors from the ALL custom object | Finding 2 |
| Metadata facts | Barcode, sex-gene and flag tables; condition fields read from each object's `obs` | Finding 7 |
| Report against tables and figure | Every number in report §1–§4; the star rule of Fig 1 panel b (`05_figures.py`); the parent-group exception in `03_summarise.py` | Findings 1 (PMI criteria), 3, 6 and 8 |

## Findings, ordered by how much they change the conclusions

### 1. The donor-level null treats donors as exchangeable within study when batch and library design differ by group (report §1 rows 6, 10, 13; §3 "whether disease structures the embedding")

*Verified by rerun* (`rv_perm_all_objects.tsv`).

**The problem.** B1 permutes a donor-level covariate across all donors of a study. That is valid only if, under the null, every donor of the study is exchangeable. Three studies break this:

- **GSE327289.** Every AD donor is in the "AD Progression" sequencing batch, and all 48 non-AD-dementia donors are in "Tauopathy". *(Corrected in the addendum: there are 7 controls, not 12. All 7 are in AD Progression, and 5 of them also have Tauopathy libraries.)*
- **GSE284141.** It has two batches (balanced, 6 AD / 2 controls each). Batch adds variance that a donor permutation spreads across groups.
- **GSE263468 (ALL).** Donors' libraries differ in chemistry, region and sort mix, and the mix differs by condition. B3's review found controls 70% BA9 against 52% for AD, and 10x v2 at 18% of control nuclei against 2% of AD. A donor permutation keeps each donor's design mix, so any condition-correlated mix leaks into the statistic.

This is Winkler et al.'s own point: the exchangeability blocks must follow the design.

**Refitted with the design held fixed.** The covariate's sum of squares is computed inside study × batch × chemistry × region × sort cells, and donors are permuted within study × batch where each donor sits in one batch. In excGSE263468 this amounts to study × batch.

| Object | Covariate | B1's p | Design strata | Design strata + batch blocks |
|---|---|---|---|---|
| EXC custom | AD vs Control | 0.030 | 0.052 | 0.058 |
| EXC ClawBio | AD vs Control | 0.058 | 0.12 | 0.105 |
| ALL custom | AD vs Control | 0.004 | 0.011 | 0.007 |
| EXC / ALL fable5.1 | AD vs Control | 0.10 / 0.40 | 0.22 / 0.66 | 0.21 / 0.68 |
| EXC ClawBio | condition (4 levels) | 0.037 | 0.11 | 0.135 |
| ALL fable5.1 | condition | **0.003** | **0.44** | **0.38** |
| EXC custom / ALL custom | condition | 0.001 / 0.001 | 0.001 / 0.005 | 0.001 / 0.006 |
| EXC custom / fable5.1 / ClawBio | PMI split | 0.014 / 0.053 / 0.026 | 0.16 / 0.11 / 0.14 | 0.14 / 0.12 / 0.10 |
| ALL custom / fable5.1 | **PMI split** | 0.009 / 0.031 | **0.024 / 0.030** | **0.025 / 0.015** |
| ALL custom | age (numeric) | 0.21 | 0.034 | 0.035 |
| all five | sex, APOE ε4 | ≥ 0.18 | ≥ 0.11 | ≥ 0.11 |

(B1's column: B1's 999 permutations. The reviewer's columns: 999 permutations, except ClawBio, 199, run locally. The reviewer's rerun of B1's own scheme gave ClawBio p 0.055 / 0.035 / 0.030 at 199 permutations, within Monte Carlo error.)

**What changes.**

- **"Condition exceeds the null in four objects"** becomes two: EXC custom and ALL custom. The EXC custom result is the GSE303823 DLB/PDD cluster, a study × condition artefact the report already identifies. The fable5.1 ALL result was design.
- **"AD vs Control exceeds the donor null in custom (both pools)"** becomes ALL custom only. In excGSE263468 the custom result was already q = 0.09, and is p ≈ 0.05–0.06 with batch respected.
- **ALL custom's AD signal comes mainly from GSE263468** (45% of its sum of squares with design strata) and GSE284141 (26%). In ALL custom, age and the PMI split also exceed the null once the design is held fixed. In GSE263468, age is nearly collinear with condition (B3 review, finding 6). So "disease structures the custom embedding" cannot be separated from age and PMI there.
- **The PMI split exceeds the null in both ALL objects** once the design is held fixed; AD vs Control does so only in ALL custom.

**PMI: the figure, the table and the text use different criteria.** *Verified against `05_figures.py` and `covariate_ranking.tsv`.*

- **The figure and the verdict column use raw p.** Fig 1 panel b stars a cell when the raw permutation p ≤ 0.05 (`p_r2`, lines 28–39). The verdict column of `covariate_ranking.tsv` also says "exceeds" on raw p and prints the BH q beside it.
- **On that criterion the PMI median split exceeds the null in four of five objects:**
  - EXC custom: p 0.014, q 0.063;
  - ClawBio: p 0.026, q 0.17;
  - ALL custom: p 0.009, **q 0.017**;
  - ALL fable5.1: p 0.031, q 0.067;
  - only EXC fable5.1 misses (p 0.053).
- **The text calls PMI "within null (p ≥ 0.08)".** That figure is the numeric slope, a different covariate. The split gets a clause ("crosses p = 0.05 in four objects") and no conclusion.
- **Age (numeric and split) and APOE ε4 are consistent** across figure, table and text: no p below 0.08 anywhere. So the discrepancy concerns PMI only.
- **The text applies its criterion unevenly.**
  - It promotes AD vs Control in EXC custom on raw p (0.03, q 0.09) and condition in ClawBio (0.037, q 0.17).
  - It does not promote the PMI split on the same footing.
  - On BH q < 0.05 within object, the PMI split passes in ALL custom (q 0.017), the same object where AD passes (q 0.009). AD then fails in EXC custom (q 0.09).
- **What the text should do.** Say which criterion it uses and apply it to every covariate. It should also report the split and the numeric PMI as separate rows. With the design held fixed (table above), the split remains beyond the null in both ALL objects and in no excGSE263468 object.

**Weighting (suspected, not run).** The statistic is cell-weighted. Big donors dominate: in EXC custom, GSE243292 and GSE284141 give two-thirds of the AD sum of squares. A donor-weighted version (each donor's class mean counted once, the pseudobulk analogue) is the more natural test of a donor-level covariate. It could move these p-values either way.

**Fix.**

- Use study × batch (× library design cell in ALL) as strata and exchangeability blocks, and re-derive the verdicts.
- Report the PMI split, age and AD together in ALL as a GSE263468-driven donor axis that cannot be separated.
- Add a donor-weighted variant.

### 2. The astrocyte AD shift: one test of the same donors, fragile in custom, not replicated in independent donors (report §2 last paragraph; §3)

*Verified by rerun* (`astro.py`, `astro_all2.py`).

**Reproduced.**

- Custom: GFAP-high share +23.4 pp in AD, p = 0.027.
- fable5.1: +13.4 pp, p = 0.002.
- Blocking GSE327289 by batch changes nothing (p 0.023 and 0.002).
- The GFAP-high reading is right for custom. Cluster 8 is exactly the custom team's `cell_state` "Astrocyte GFAP-high", with a reactive-astrocyte score of 0.87 against 0.16. It was not checked for fable5.1 (no marker columns), which rests on Jaccard 0.42 with custom 8.

**The agreement between teams is not independent evidence.**

- Both tests use the same 46–54 donors and largely the same nuclei.
- The per-donor GFAP-high shares of the two teams correlate at r = 0.55 (Spearman 0.67; 56 donors in both).
- It shows the shift survives a change of clustering, not that it replicates. The evidence is roughly fable5.1's test alone: p 0.002, q 0.047 within its 31 AD tests.
- That test sits among about 340 cluster tests (5 objects × 34–39 clusters × 2 covariates).
- The astrocyte pair was singled out after the fact, because two teams happened to split the class.

**Custom's version is fragile.**

- **Leave one study out.** p rises to 0.11 without GSE138852 (three against three pooled libraries, which contribute +58 pp). It is 0.12 without GSE284141 and 0.10 without GSE303823. fable5.1's version stays ≤ 0.017 throughout.
- **Leave one donor out.** Removing any single donor keeps p below 0.05 in both teams: custom at worst 0.049, fable5.1 at worst 0.006 (`astro_lodo.py`).
- **GSE243292.** The sign is negative there in both teams (8 AD, 2 controls).
- **Custom's GFAP-high cluster absorbs whole donors.**
  - Three AD donors have 98–100% of their astrocytes in it: GSE303823 ADD_5 (951 astrocytes), GSE138852 AD1_AD2, and GSE284141 D04 (1,251).
  - For D04, fable5.1 puts only 37% in its GFAP-high cluster, below its study's median of 41%.
  - ClawBio's two donor-defined astrocyte clusters (27: D04 and one other donor; 28: GSE243292 D3) lie 99% and 96% inside custom's cluster 8.
  - So part of custom's "GFAP-high" cluster is donor-specific astrocyte structure, not a shared state. That also explains why custom's effect (+23 pp) is larger than fable5.1's (+13 pp).
- **ClawBio's clustering.** The report says ClawBio "keeps one astrocyte cluster". It has four: one large (cluster 3, 30,677 nuclei) and three small (26, 27, 28; 1,792–1,902 each). Two of the small ones are donor-defined, and none shows an AD shift (p ≥ 0.13).

**Tissue composition, a partial confounder.**

- The donor's oligodendrocyte share, a white-matter or dissection proxy, strongly predicts the GFAP-high share (p ≤ 0.001 in both teams). Fibrous astrocytes are GFAP-high.
- That share is higher in AD donors: +6 to +9 pp, p 0.07–0.14.
- Adjusted for it (OLS with study fixed effects):
  - custom +15.6 pp, p = 0.08;
  - fable5.1 +10.7 pp, p = 0.006.
- Oligodendrocyte share may itself rise with AD neuron loss, so this is a sensitivity analysis, not a correction.

**The only independent test is null.**

- Neither ALL clustering splits astrocytes at resolution 1, which the report does not say.
- At resolution 1.5, ALL custom does split them (cluster 3: 15,506 nuclei, reactive score 0.84 against −0.01).
- That split reproduces the shift in the excGSE263468 studies (+20.8 pp).
- In GSE263468's 28 donors (17 AD, 11 controls, All-nuclei fraction) it is **−5.4 pp, p = 0.53**.
- This is exploratory: it uses a non-annotation resolution, and GSE263468's region and chemistry mix differs by condition. It is still the only test in donors not used to find the effect.

**Fix.** Report a candidate, seen in one set of donors with two clusterings, not replicated in GSE263468, and partly tracking tissue composition. Give the per-study and leave-one-out numbers. B3 can test it properly as a within-astrocyte composition contrast.

### 3. B1's own neighbour statistic contradicts "sex, age and APOE structure no embedding" (report §1 row 14, §1 paragraph after the table, §3)

*Verified against `covariate_ranking.tsv`.*

**What the report says.** The mixing and cNMI statistics "agree with the ranking in order and direction".

**What the table holds.** They do not, for:

| Object | Covariate | Mixing within unit (null mean) | p, q (mixing) | p (R²) |
|---|---|---|---|---|
| ALL custom | **sex** | 0.538 (0.601) | 0.001, **0.002** | 0.18 |
| EXC custom | APOE ε4 | 0.554 (0.657) | 0.010, 0.023 | 0.11 |
| EXC custom | age split | 0.764 (0.811) | 0.027, 0.038 | 0.20 |
| ALL fable5.1 | AD vs Control | 0.838 (0.882) | 0.018, 0.033 | 0.40 |

These four are the ones with q < 0.05. **Eight** mixing tests in all fall below their null where the R² test does not. The other four are age split and APOE in ClawBio, and APOE and the PMI split in EXC fable5.1 (q 0.05–0.09).

**The plain mixing ratio disagrees with the variance ranking in order too.**

- Within class over all edges (Fig 1 panel c), donor and library are among the *most* mixed covariates:
  - 0.69 in EXC custom, above sex (0.63) and AD vs Control (0.52);
  - 0.93–0.94 in ALL fable5.1, the highest of all.
- Yet they explain the most variance.
- The cause is the ratio (1 − observed) / (1 − expected), which compresses covariates with many levels. Same-donor neighbours are 10.6 times their chance rate in EXC custom (33% against 3%) and 4.4 times in ALL fable5.1. Two-level covariates sit at 1.1–1.6 times. Because chance is only 2–3%, the ratio still comes out near 0.7–0.9.
- The ratio is therefore not comparable across covariates with different numbers of levels. An enrichment of same-value neighbours (observed / expected) is.

**What follows.**

- "Sex does not structure any embedding" is not supported for ALL custom. Sex segregates local neighbourhoods there while explaining little variance.
- *Suspected cause:* chrY and XIST genes among the highly variable genes (B1's own `hvg_sex_genes.tsv`). They would separate the sexes along a few low-variance directions that kNN graphs see and PCR does not.
- "fable5.1's integration leaves no disease signal" likewise holds for R² only.
- *Suspected:* the mixing null has the same exchangeability problem as finding 1, so some of these may weaken with design blocks. Not rerun; it needs the graphs on NEMO, about 30 minutes.

**Fix.**

- Report the neighbour statistic beside R² and say where they disagree.
- Use the enrichment of same-value neighbours to compare across covariates.
- Rerun the mixing nulls with design blocks.
- Drop "agree with the ranking in order and direction".

### 4. Library-level tests: chemistry and region overlap, and "mix more than chance" is wrong (report §1 rows 7, 9, 11; §3, §5)

*Verified by rerun.*

**Chemistry and region overlap inside GSE263468 donors.** In GSE263468, chemistry, region and sort vary together inside donors. B1 permutes each over all of a donor's libraries, so each test also picks up the others. Holding the other two fixed (31 and 41 informative donor blocks):

| Object | Covariate | B1: R² within donor (null) | Other two fixed: R² (null), p |
|---|---|---|---|
| ALL custom | chemistry | 1.63% (0.58%) | 0.82% (0.56%), 0.001 |
| ALL custom | region | 1.78% (0.67%) | 0.99% (0.74%), 0.001 |
| ALL fable5.1 | chemistry / region | 0.22% / 0.19% | 0.12% / 0.10%, both 0.001 |
| ALL custom / fable5.1 | sort | 0.33% / 0.12% | 0.37% (0.55%), p 1.0 / 0.14% (0.13%), p 0.16 |

**What changes.**

- Both effects are real, but each is about half the stated size, and the two stated figures overlap.
- The sort conclusion holds.
- "Same-class nuclei of a donor's NeuN+ and All-nuclei libraries mix *more* than chance" is wrong. Within-donor mixing is 0.83 (custom) and 0.94 (fable5.1), below chance (1). It only exceeds the permutation null (0.62, 0.77), because random library splits pick up region and chemistry.
- The sort test concerns GSE263468's NeuN+ fraction only. GSE327289's selection is study-level and untestable here.

**Fix.** Report the partial effects, and say "about as mixed as chance, less segregated than region or chemistry".

### 5. The ranking statistic orders nested quantities, not strength (report §1 table, "Rank" column; `covariate_ranking_wide.tsv`)

*Verified from the tables and by rerun.*

**The ranking statistic includes every coarser level.** `r2_within_class` contains every level above the covariate. Three examples:

- **Within-study batch** (rank 3) is 8.7% in ClawBio, of which 0.45% is within study. Most of the 8.7% is study.
- **Chemistry, region and sort** in excGSE263468 are study-level, so their 1–4% are slices of study's variance.
- **Age** at 4.3% in ClawBio is study, as the report notes.

**The denominators differ.** Each covariate's R² is computed on the nuclei with a recorded value. PMI in excGSE263468 is GSE284141 alone, so its R² is a share of a different variance.

**What the order reflects.** The order of the table is therefore mostly the nesting (library ⊇ donor ⊇ study ⊇ study-level design), plus the denominators. The covariates are also tested under different nulls (donors within study against libraries within donor), so their p-values cannot be ranked against each other.

**Nuclear depth (rank 2).** The within-class slope mixes depth differences between libraries and studies with per-nucleus depth. Within class × library it explains:

- 6.7% (EXC custom);
- **14.1%** (EXC fable5.1);
- **3.8%** (ClawBio);
- 12.3% (ALL custom);
- 11.2% (ALL fable5.1).

So in fable5.1 per-nucleus depth exceeds donor (4.0% and 6.8%), not "nearly as large". In ClawBio it is under half the stated 8.3%. *Suspected:* within a broad class, gene count also tracks subtype (L2/3 IT against L5/6 neurons), so "per-nucleus quality" overstates the technical share.

**Comparisons across teams.** Statements such as "ten times more in custom than fable5.1" compare trace R² on embeddings of different size and construction (50 against 30 dimensions; Harmony against scVI). They describe; they do not calibrate.

**Fix.**

- Present the ranking by level.
- Within each level, use the excess over the null (`r2_within_unit` − null mean).
- Report study-level covariates as parts of study.
- Report depth within library.

### 6. The cluster rule: chance calibration, post-hoc changes, and table–report mismatches (report §2; `clusters_defined_by_metadata.tsv`; `03_summarise.py`)

*Verified by simulation and against the tables* (`cluster_rule_null.tsv`).

**The expected share.** Σ_c p(class | cluster) · p(value | class) over the pool is a sensible correction for broad-class make-up. It is too coarse for subtype clusters, whose abundance legitimately differs by area. The "region" readings of ALL custom 22 (BA17 L2/3 IT) and 28 (frontal L4 IT) rest on a broad-class expectation. 92% against 73% expected is a modest excess.

**What chance gives.** Sex, condition and APOE values were permuted across donors within study:

- **Before nesting**, the rule fires about as often under permutation as on the real data:
  - EXC custom: sex 7 against 6.9 expected; condition 10 against 7.6.
  - ALL fable5.1: condition 1 against 2.3.
  - Every such hit is inherited from a donor- or study-specific cluster, which is why the nesting is needed.
- **After nesting**, chance gives 0 to 0.4 clusters per object (P(at least one) ≤ 0.38, ClawBio sex).

So "no cluster is defined by AD, sex, APOE, age or PMI" is exactly what chance gives. The rule can detect only a near-exclusive state. It says nothing about weaker associations; the donor-level test (F) does that.

**The donor rule.**

- Sampling alone cannot make a cluster of 96 or more nuclei 90% one donor. Donor clusters are real embedding structure, as B1 says.
- But "none has a counterpart in another team (Jaccard ≤ 0.06)" is wrong for ClawBio 27 and 28.
  - Their best match is custom's GFAP-high astrocyte cluster 8, at Jaccard 0.18.
  - 99% and 96% of their nuclei lie inside it.
  - ClawBio splits off as donor clusters what custom absorbs into a shared state cluster (finding 2).
- The rule has no minimum size: ALL fable5.1 clusters 14 and 23 hold 24 and 26 nuclei.
- It has no expectation check. The ependymal class is itself 81% DLB_6, so its cluster is "donor-defined" trivially.

**Post-hoc changes.** The rule was tightened twice after the results were seen (log 13:22–13:35). One change, the parent-group expectation, was added because the original rule "hid the GSE303823 DLB/PDD neuron cluster". The reason is sound; the report should say the thresholds were tuned on these data.

**The table and the report disagree on four clusters.**

| Cluster | Table | Report |
|---|---|---|
| EXC fable5.1 5 (11,569 nuclei) | chemistry 10x v3 (0.99; expected 0.69) | GSE303823 DLB/PDD (87% study, 86% non-AD dementia) |
| ALL custom 22 | study | region |
| EXC custom 4 (13,861 nuclei) | defined by a donor-level covariate: PMI split below the median, 0.945 | QC artefact. The headline says "no cluster … is defined by … PMI across studies" |
| ClawBio 33 | region | GSE327289 (89%) |

The report's readings are the better ones, but a reader of the table gets different answers.

**The PMI-defined cluster (EXC custom 4)** is a product of the rule's after-the-fact exception, not a PMI effect. The table and the report's headline sentence contradict each other; only "across studies" lets the sentence stand. In detail:

- **Composition.** The custom team labels it doublet/ambient.
  - It is 60% GSE284141 (8,305 nuclei). The rest is GSE287652 (23%), GSE243292 (14%) and others, none of which has a PMI.
  - Coverage is therefore 0.60, just above the 0.5 floor.
  - The 94.5% "below median" refers to the GSE284141 nuclei only.
- **Why it passes.** Its majority class (`QC_unresolved`) is one of the classes B1 added to the parent-group exception at 13:22–13:35.
  - The expectation was therefore taken over all nuclei: 0.54.
  - The cluster's own class make-up gives **0.94** (`cluster_composition_all.tsv`, `pmi_flag_expected_share`), against an observed 0.945.
  - Under the original rule the cluster would have gone to "dominated by composition".
- **Which donors.** Inside GSE284141, two short-PMI donors supply 82% of its nuclei: D03 (PMI 13 h; 4,193 nuclei, 41% of all D03's nuclei) and D06 (9 h; 2,647). So it is a two-donor QC artefact that happens to fall below the PMI median. The donor rule misses it because the other studies dilute it: top donor 30%, 21 donors to reach 90%.
- **How to report it.** As a QC artefact concentrated in two GSE284141 donors. Neither a PMI-defined cluster nor "no PMI cluster".

**Fix.**

- State the chance expectation.
- Add a minimum cluster size and an expectation for the donor rule.
- Record the threshold history.
- Show which clusters the parent-group exception moved.
- Make the table's `defined_by` match the report.

### 7. Metadata facts other analyses rely on (report §4; README "Definitions")

*Verified from B1's tables and the objects' `obs`.*

**GSE243292 chemistry.** Verified, with a caveat.

- All 15 libraries have 100% of barcodes in the `737K-august-2016` list. 9–11% fall in the v3 list, as for GSE138852 (recorded v2: 9–11%).
- But `737K-august-2016` is also the 10x 5′ (v1/v2) whitelist. The barcodes prove a v2-generation 10x kit, most likely 3′ v2, not 3′ v2 specifically. The R1 read length in SRA (26 nt against 28 nt) would settle it.
- The flag (`other`) is unaffected.

**GSE243292 male-only.** Verified, and stronger than stated.

- chrY genes (RPS4Y1, DDX3Y, UTY, KDM5D, EIF1AY) are detected in 36–55% of nuclei per library, one donor per library. Recorded males elsewhere: 44–90%. Recorded females: 0–2.5%.
- **XIST is not absent.** It is detected in 41 of 122,606 nuclei (0.00–0.12% per library). That is the male range of recorded donors (0–0.9%); females run 48–98%.
- The README's "0 of 122,606 nuclei" and "the call rests on chrY alone" are wrong. Both markers say male.

**GSE327289 condition and batch.**

- Partly verified: every non-AD-dementia donor is in the Tauopathy batch (0 AD, 5 controls, 48 non-AD dementia). The AD Progression batch holds 16 AD and 7 controls.
- **"AD vs Control is clean there" is wrong.** Every AD donor has libraries only in AD Progression, while 5 of the 7 controls also have Tauopathy libraries. *(Corrected in the addendum; the original said "5 of 12 controls in the other".)*
- In the embedding test this matters little: GSE327289 gives about 0.1–0.2% of the AD sum of squares.
- For B2 and B3, the contrast should be made within the AD Progression batch, or with batch in the model.

**Which field holds the condition.**

- B1's flags come from the harmonised sample tables and are right.
- In the objects:
  - `ad_path_stage` exists **only in ALL custom**.
  - **EXC custom** carries `ad_stage` (AD / Control / Early AD pathology / Other neurodegeneration). Its "Control" is 25 of B1's 30 controls. "Early AD pathology" holds 5 of B1's controls and 5 Intermediate donors.
  - EXC fable5.1: `ad_pathology_stage` ("1_Control" is 24 of 30).
  - **ALL fable5.1 has no `ad_pathology_stage`.** Its `disease_group` puts 3 of B1's controls in "AD" and 9 in "Non-AD neurodegeneration".
  - ClawBio: `diagnosis_harmonised`.
- The context file's correction ("in the custom team's objects that field is `ad_path_stage`") is wrong for the excGSE263468 object. An agent that reads the condition from the objects, rather than from `donor_flags.tsv`, gets different groups.

### 8. Smaller statements stronger than the numbers

*Verified against the tables.*

- **Two AD associations are missing from the report.** Both are in ALL custom, and both have a lower q than custom's astrocyte result (0.19), which the report features:
  - **cluster 4**, "Low-quality / mixed": 22,917 nuclei, 38% GSE263468; AD donors +12.6 pp of their QC nuclei, p 0.001, **q 0.035**;
  - **cluster 25**, Lamp5: 16,566 nuclei, 65% GSE263468; AD donors +4.5 pp of their inhibitory neurons, p 0.002, **q 0.035**.
  - The report's "No cluster is defined by AD, but one AD shift is consistent across two teams" omits them.
  - *Suspected, not run:* both are GSE263468-led and inherit the exchangeability problem of finding 1. A QC cluster that tracks condition is more likely chemistry or library quality than biology.
  - The same direction appears for an inhibitory cluster in each excGSE263468 object: custom 22, +7.8 pp; fable5.1 26, +5.2 pp; q 0.11 each. Whether these are the same Lamp5 population was not checked.
- **ClawBio "condition exceeds the null" (p = 0.037)** has q = 0.17. "Exceeds" needs the q.
- **"No cluster shows a sex association at q < 0.15"** is true by a margin of 0.002 (minimum q 0.152).
- **Correct as stated:**
  - study before integration 16.4–23.6%;
  - broad-class agreement 96.5–99.3%;
  - ARI 0.49–0.56 and NMI 0.77–0.78;
  - the donor-cluster counts per object;
  - the cross-team cluster overlaps quoted.

## Questions asked, answered briefly

1. **Variance within class and its null.**
   - Computed as described, on all embedding dimensions, variance-weighted, cell-weighted, classes pooled by sum of squares.
   - The library-within-donor permutation is valid but not specific: chemistry, region and sort overlap (4).
   - The donor-within-study permutation ignores batch and library design, which changes five verdicts (1).
   - Per-cell covariates rightly get no null, but their effect sizes mix levels (5).
   - Ranking covariates by `r2_within_class` across different nulls and denominators mostly ranks the nesting (5).
2. **The cluster rule.**
   - The expected share is sensible for broad classes and coarse for subtypes.
   - After nesting, chance gives 0–0.4 "defined" clusters per object, so the null result is the chance result.
   - Before nesting, chance matches the observed counts.
   - Donor clusters cannot arise by sampling, but the rule lacks a size floor and a donor expectation (6).
   - The one "PMI-defined" cluster exists only because of the after-the-fact parent-group exception (6).
3. **The astrocyte finding.**
   - The donor-level test is right and reproduces.
   - The two teams' agreement is the same donors measured twice (r = 0.55).
   - Custom's version depends on single studies, and its cluster absorbs whole donors' astrocytes.
   - Both versions partly track oligodendrocyte share.
   - The one independent test, in GSE263468's donors, is null (2).
4. **Metadata facts.**
   - v2 chemistry: verified, with a 5′ caveat.
   - Male-only: verified, but XIST is measured and agrees.
   - GSE327289: non-AD dementia coincides with batch, as stated, but AD vs Control is not clean.
   - The condition field names in the objects are wrong for EXC custom and ALL fable5.1 (7).
5. **Stronger than the numbers.**
   - Sex "structures no embedding" (3).
   - Disease "exceeds the null in custom, both pools" (1).
   - PMI "within null", while the figure stars the PMI split in four objects on raw p and the text uses raw p for AD (1).
   - "No cluster defined by PMI" against a table that lists one (6).
   - "Mix more than chance" (4).
   - Mixing "agrees with the ranking", one ClawBio astrocyte cluster, one-donor clusters without counterparts, and two omitted AD associations at q 0.035 (3, 2, 6, 8).
   - Depth "nearly as large as donor" (5).
   - The astrocyte "consistent across two teams" (2).

## What would change in the report

| Statement | Change |
|---|---|
| Condition exceeds the donor null in EXC custom, ClawBio, ALL custom, ALL fable5.1 | With batch and library design respected: EXC custom (the GSE303823 DLB/PDD study × condition cluster) and ALL custom only |
| AD vs Control exceeds the null in custom, both pools | ALL custom only (p 0.007–0.011), mostly from GSE263468 and GSE284141, where age and the PMI split also exceed the null. EXC custom p ≈ 0.05–0.06 |
| PMI: within null | Report the numeric PMI and the split separately, and state the criterion. On raw p (the figure's and the verdict column's criterion) the split exceeds the null in 4 of 5 objects; on q < 0.05, in ALL custom (q 0.017). With the design held fixed, in both ALL objects (p 0.015–0.030) and no excGSE263468 object. Not separable from age and condition in GSE263468 |
| Sex does not structure any embedding | Sex explains little variance, but segregates neighbourhoods in ALL custom (mixing q 0.002). Possibly chrY/XIST among the highly variable genes |
| Chemistry 1.6% and region 1.8% inside donors | 0.8% and 1.0% (custom), 0.12% and 0.10% (fable5.1), each with the other held fixed; both still exceed their nulls |
| NeuN+ and All-nuclei nuclei "mix more than chance" | Mix at 0.83–0.94 of chance; no sort effect beyond region and chemistry |
| Nuclear depth "nearly as large as donor in fable5.1" | Within library: 14% (EXC) and 11% (ALL) in fable5.1, above donor; 3.8% in ClawBio |
| Astrocyte GFAP-high shift "consistent across two teams" | One set of donors, two clusterings (per-donor r = 0.55). Custom's version is not robust to leaving out one study, and its cluster absorbs whole donors (three AD donors at 98–100%). Not seen in GSE263468's 28 donors (−5 pp, p 0.53). A candidate for B3 |
| ClawBio "keeps one astrocyte cluster" | One large and three small; two of the small ones are donor-defined and lie inside custom's GFAP-high cluster |
| One-donor clusters: "none has a counterpart in another team (Jaccard ≤ 0.06)" | Except ClawBio 27 and 28: Jaccard 0.18 with custom's GFAP-high cluster 8, 99% and 96% inside it |
| Mixing and cluster statistics "agree with the ranking in order and direction" | They do not. The plain ratio puts donor and library among the most mixed, because it compresses many-level covariates; use same-value neighbour enrichment. Eight mixing tests fall below their null where R² does not, four with q < 0.05 (sex ALL custom; APOE and age split EXC custom; AD vs Control ALL fable5.1) |
| "No cluster is defined by AD"; only the astrocyte AD shift reported | Add ALL custom clusters 4 (low-quality/mixed, +12.6 pp) and 25 (Lamp5, +4.5 pp), both q 0.035, with the design caveat of finding 1 |
| "No cluster is defined by AD, sex…" | Add: chance gives the same; the rule detects only near-exclusive states |
| No cluster is defined by PMI (while the table lists EXC custom 4 as PMI-defined) | EXC custom 4 is a doublet/ambient cluster, 60% GSE284141, 82% of that from two short-PMI donors. It passes only through the parent-group exception (class expectation 0.94 against 0.945 observed). Report it as a two-donor QC artefact, and make the table agree |
| GSE243292 has no XIST counts; male call on chrY alone | XIST is measured (41 nuclei) and male-like; chrY agrees |
| GSE327289: AD vs Control is clean | AD donors only in AD Progression; 5 of the 7 controls also in Tauopathy (corrected in the addendum); contrast within the AD Progression batch |
| The condition field is `ad_path_stage` | Only in ALL custom (and the sample tables). EXC custom: `ad_stage`; ALL fable5.1: `disease_group`; use `donor_flags.tsv` |

---

## Addendum: follow-up on report version 2 (2026-11-13, about 14:40 UTC)

**Material reviewed**

- `report.md` version 2 (§0 changes, §8 reply).
- `scripts/08_mixing_design_null.py` and `09_cluster_ad_design.py`.
- `tables/design_null_neighbours.tsv`, `design_null_r2.tsv`, `cluster_ad_design_check_ALL_custom.tsv`, `cluster_donor_level_tests_all.tsv`.
- The new columns of `donor_flags.tsv` and `library_flags.tsv`.

Everything was checked from the code and tables. Nothing was rerun on NEMO.

### Verdict on version 2

**Sound, with two corrections still to make.** Every finding of the review is addressed, and the corrected tests are the right ones. Two things still change a conclusion:

- **The "both neighbour statistics" rule** decides which team shows disease in neighbourhoods, and whether sex does. A valid combination of the two statistics reverses both answers.
- **The Lamp5 reading.** "A Lamp5 gain" is not separable from a loss of Vip and Sst interneurons. Its strength after selection is moderate (family-wise p ≈ 0.02 within the object, ≈ 0.1 across objects), not "the best-supported association" without qualification.

**A correction to my own review.** GSE327289 has **7** controls, not 12.

- All 7 are in the AD Progression batch, and 5 of them also have Tauopathy libraries. No control is in Tauopathy alone. B1's version-2 wording (§4) is right; findings 1 and 7 above now carry a correction note.
- My "batch blocks" never split GSE327289, because those 5 donors span both batches. Batch there was handled by the design strata (which include batch per library), not by the blocks. The same holds for the astrocyte batch check, which therefore changed nothing by construction.
- No result in the table of finding 1 changes. GSE327289 contributes about 0.1–0.2% of the AD sum of squares.

### 1. Is each finding addressed?

| Review finding | Version 2 | Status |
|---|---|---|
| 1. Null ignores batch and library design | Adopts the design-fixed R² as the corrected result. Condition 2 of 5 objects; AD vs Control ALL custom only, not separable from age; PMI split in both ALL objects | Addressed. Donor-weighted R² not run, as stated |
| 2. Astrocyte shift | Downgraded to "a weak candidate; not replicated", with all the review's numbers. ClawBio's four astrocyte clusters stated | Addressed |
| 3. Neighbour statistics | Rerun with the design fixed (step 08); enrichment used for comparisons; "agree with the ranking" withdrawn | Addressed, but the new decision rule is a problem (point 2 below) |
| 4. Library-level overlap; sort wording | Partial effects reported; sort mixes at 0.84 / 0.95 of chance | Addressed |
| 5. Ranking by nesting; depth | Presented by level, with excess over the null; depth within library | Addressed. Fig 1 still carries version-1 stars, with a caption saying so; acceptable |
| 6. Cluster rule | Chance expectation stated; thresholds declared tuned; EXC custom 4 called a two-donor QC artefact; ClawBio 27/28 exception; new table columns | Addressed |
| 7. Metadata facts | XIST, 5′ caveat, GSE327289 batch, field names per object, all in README and `donor_flags.tsv` | Addressed (and more accurately than my finding 7 on GSE327289) |
| 8. Omitted AD associations | Both checked with the design fixed: cluster 4 vanishes, cluster 25 (Lamp5) holds | Addressed; the reading is point 3 below |

### 2. The new neighbour nulls and the "both must exceed" rule

**The nulls are sound.** Step 08 uses the same design units and permutation blocks as the review's R² rerun (the construction is copied). Every library-level and donor-level test is computed at that design. Expectations are recomputed for each permutation. Each statistic is therefore an exact permutation test of the same null.

**The rule is valid but not well chosen.**

- **The two statistics are one quantity.** Mixing is (1 − o)/(1 − e) and enrichment is o/e. Both are functions of the same observed same-value fraction o and its expectation e. They differ only because e changes from permutation to permutation.
  - Mixing weighs most heavily the design cells where the expected same-value share is high (few donors, unbalanced values).
  - Enrichment weighs most heavily the cells where it is low.
  - That B1 finds 12 disagreements, all "mixing alone" (verified: 12 mixing-only, 6 both, 0 enrichment-only among the 30 donor-level tests), says where the signal sits. It does not say one statistic is wrong.
- **What "both" amounts to.** Requiring both is an intersection test. It keeps the error rate below 5%, but it is conservative by an unknown amount. It was also chosen after the disagreement was seen.
- **The standard valid combination** of two tests of one null is the smaller p doubled (Bonferroni), or a min-p permutation test. Under the doubled smaller p, 12 donor-level tests exceed the null against B1's 6. Those that change:
  - **Sex, ALL custom: p = 0.004**, so beyond the null, not "unresolved".
  - **AD vs Control: beyond the null in EXC custom (0.006) and ALL custom (0.002); not in ClawBio (0.072).** Version 2's §1 and §3 say the reverse: "neighbourhoods: only in ClawBio".
  - Also beyond the null: condition in EXC and ALL custom, the age split in both custom objects (0.032 each), and the PMI split in EXC custom (0.016).
  - APOE ε4 stays beyond the null in custom and ClawBio, but drops out in fable5.1 (0.056).
  - Condition and the PMI split in ALL fable5.1 are unchanged.

**Fix.**

- Pick one neighbour statistic before looking. The excess same-value fraction o − e is the natural one, as it carries no normalisation. Or use the doubled smaller p.
- Report it beside R², which stays primary.
- With either choice, the disease reading of §3 becomes "variance: ALL custom; neighbourhoods: both custom objects". That is one consistent picture: custom's lighter integration retains a small AD signal, and fable5.1's and ClawBio's do not.

### 3. The Lamp5 candidate (ALL custom cluster 25)

**What holds.**

- The design-fixed test (step 09) is correct: per donor and design cell, strata of study × design, donor labels permuted within blocks.
- The effect is +3.9 pp of AD donors' inhibitory neurons, p 0.0006 (3 exceedances in 4,999 permutations).
- Leaving out any one study keeps p ≤ 0.006.

**Strength after multiplicity and selection.**

- **How it was picked.** It was selected under the version-1 scheme as one of the two smallest AD p-values among about 340 cluster tests. Of those, 171 are AD vs Control: 35 in ALL custom, 31–38 in each other object. Only the two selected clusters were retested with the design fixed, so a design-fixed BH across clusters cannot be computed.
- **Adjustment within ALL custom.** A Bonferroni bound over its 35 AD tests is valid despite the selection, because the selected cluster's p is at least the family minimum. It gives **≈ 0.02**. With Monte Carlo uncertainty on 3 / 4,999 (true p plausibly 0.0002–0.002), that is 0.007 to 0.06.
- **Adjustment across objects.** Across all 171 AD tests: ≈ 0.10. That is conservative, because the five objects re-cluster the same donors and the same Lamp5 population appears in each (as B1 says, that agreement is not replication).
- **"Positive in all five studies".**
  - A sign test gives p 0.06 (two-sided), and that consistency is partly implied by selecting on the pooled sign.
  - The largest contributor, GSE263468 (28 donors, 65% of the cluster's nuclei), shows the smallest effect: +2.3 pp, p 0.073.
  - The others: GSE284141 +3.4 pp (p 0.039); GSE138852 +29.5 pp (3 vs 3, p 0.10); GSE243292 +5.6 pp; GSE303823 +6.1 pp (p 0.28–0.37).
- **Reading.** A credible candidate at about the 0.02–0.1 level after selection. "The best-supported AD association in these data" is fair only relative to the alternatives.

**The composition reading needs changing.**

- The statistic is each donor's share of their inhibitory neurons, and the shares sum to one.
- In the same object and scheme (version-1 p-values, `cluster_donor_level_tests_all.tsv`), the other inhibitory clusters move in compensating directions:

  | Cluster | Type | AD − Control (pp) | p |
  |---|---|---|---|
  | 25 | Lamp5 | **+4.5** | 0.003 |
  | 16 | Pvalb | +3.4 | 0.07 |
  | 24 | Vip | **−4.2** | 0.07 |
  | 27 | Sst | **−3.1** | 0.05 |
  | 33 | Chandelier | ≈ 0 | |

- So the result is a reshuffle within the inhibitory class, which the closed share cannot attribute to a gain of one type or a loss of others.
- Two observations favour **relative sparing of Lamp5 (and Pvalb) against loss of Sst and Vip** over "a Lamp5 gain":
  - B3 finds fewer GABAergic neurons overall in AD.
  - Sst loss is the most replicated interneuron change in AD.
- Lamp5 rising while Vip falls also argues against a simple dissection-depth explanation, since both are upper-layer types derived from the caudal ganglionic eminence. *Suspected, not tested.*

**Fix.**

- Report the inhibitory composition as a whole, as log-ratios (Lamp5 against each other type, with the design fixed) or through B3's compositional model.
- Word it as "Lamp5's share of inhibitory neurons is higher in AD (Sst and Vip lower)".
- Leave gain against sparing open.
- Give the family-wise figure.

### 4. B1's three disagreements

**PMI is not on the disease axis.** *B1 is right; I withdraw my wording.*

- In GSE263468, 7 of 18 AD and 8 of 17 controls are above the PMI median (verified from `donor_flags.tsv`).
- PMI is also balanced against age: 9 of 15 high-PMI and 12 of 20 low-PMI donors are at or above the age median.
- Chemistry, which B3's review found aligned with PMI among GSE263468 controls, is held fixed by the design strata.
- So the PMI split's excess is not the AD/age axis. Two qualifications remain:
  - It rests on two studies.
  - It is q 0.055 on R² in both ALL objects and null on every neighbour and cluster statistic in ALL custom (mixing 0.23, enrichment 0.32, cNMI 0.15).
- §5's "in the ALL pool, the PMI split is a real axis of the embedding" should read "a candidate axis (two studies, q 0.055; supported by neighbours and clusters in fable5.1 only)".

**Sex in ALL custom is unresolved.** *Partly agree.*

- Sex explains no variance beyond the null (R² p 0.11).
- Its neighbour signal is beyond the null under any valid combined test (doubled smaller p = 0.004). It is "unresolved" only under the both-statistics rule.
- The accurate statement is "a local neighbourhood sex signal in ALL custom, not a variance axis", plausibly from chrY genes among the highly variable genes. This is descriptive and changes no downstream analysis.

**The neighbour rule.** *Disagree, for the reasons in point 2.* Both statistics are valid. Requiring both is a conservative rule chosen after the results were seen. It reverses the team attribution of the disease neighbourhood signal. Choose one statistic, or combine them validly.

### What still changes a conclusion in version 2

| Version 2 says | Should say |
|---|---|
| AD vs Control in neighbourhoods: "ClawBio only"; "one statistic only" in custom | Beyond the null in EXC custom (p 0.006) and ALL custom (0.002) by a valid combination of the two statistics; not ClawBio (0.072). Consistent with R² |
| Sex in ALL custom: unresolved | A local neighbourhood signal (combined p 0.004), not a variance axis |
| Lamp5: "the best-supported AD association" | A candidate at family-wise p ≈ 0.02 within ALL custom (≈ 0.1 across objects). Lamp5's share of inhibitory neurons is higher in AD while Sst and Vip are lower; gain and relative sparing cannot be told apart from shares |
| PMI split "a real axis" in ALL | A candidate axis: two studies, q 0.055; neighbour and cluster support in fable5.1 only |
