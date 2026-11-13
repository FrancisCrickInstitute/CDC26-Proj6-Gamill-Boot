# B4 methods: does the cluster structure of the pooled data hold when the data are filtered by a metadata flag?

Agent B4 (Track B), for Mrinal Joshi. Code is in `scripts/`, the log of every step in `actions_reasons_log.txt`.

## 1. Protocol and design, fixed before any result

This section was written at 13:15 UTC on 2026-11-13. At that point no subset had been run and no reference clustering
existed. Changes made after results appeared are listed in section 4, with their reasons.

### 1.1 The question in measurable form

For each metadata flag and each half of it, run one fixed embedding-and-clustering protocol on the half. Compare the
result with the same protocol run on the full pool (the *reference*), restricted to the cells the half contains. Then
ask whether the half reproduces the reference less well than random subsets of the same size and composition do.
A flag changes the structure only if its half does worse than matched random subsets. Size alone is expected to
degrade every measure: modularity-based clustering has a resolution scale that depends on the size of the graph
(Fortunato & Barthélemy 2007), so a smaller graph clusters differently whatever the flag.

### 1.2 Objects and order

| Order | Object | Why |
|---|---|---|
| 1 | `EXC_custom`: custom team, excGSE263468 pool, 401,767 nuclei, 138 donors | Primary. Raw counts in `layers/counts`; the team's log documents every parameter |
| 2 | `ALL_custom`: custom team, ALL pool, 831,505 nuclei, 184 donors | Second pool, same team and protocol |
| 3 | `EXC_fable`: fable5.1 team, excGSE263468 pool, 396,375 nuclei, 138 donors | Team check, flag `sex` only, with the fable5.1 team's own protocol on their own cells |

Raw counts are extracted once per object, in chunks, into a compact on-disk CSR (`work/<tag>/counts_*.npy`). For both
custom objects `log1p(counts / total × 10⁴)` reproduces the team's stored normalised matrix to 3×10⁻⁷ on 60 random
cells, so the counts and size factors are the ones the team used. Cells are mapped to B1's harmonised libraries,
donors, conditions and flags (`ref/b1_tables/`, a fixed copy of B1's tables).

### 1.3 The protocol (one per team, never tuned per subset)

**Custom team** (from `skills_custom/TIER1n2excGSE263468/scripts/project/config.yaml`, the skill scripts 03 to 06 and
`scrna_lib.leiden_ladder`, and both runs' `actions_reasons_log.txt`; the ALL run used the same settings):

1. Size factors: total counts over all genes; `normalize_total` to 10⁴, `log1p`.
2. Highly variable genes: scanpy `highly_variable_genes(flavor="seurat_v3_paper", n_top_genes=3000, batch_key="batch",
   span=0.3)` on raw counts. Universe: genes measured in every study present in the subset (the team's
   `partial_coverage` rule, re-applied to the studies the subset contains), minus mitochondrial, ribosomal,
   haemoglobin and sex-linked genes (the team's `mt`, `ribo`, `hb`, `sex` flags).
3. Regress `pct_counts_mt` and `cc_diff` out of the log-normalised HVG matrix (ordinary least squares with intercept,
   gene by gene, as `sc.pp.regress_out`), scale to unit variance, clip at 10. `cc_diff` is the team's per-cell value.
4. PCA, 50 components, ARPACK. (The team computed 100 and used the first 50.)
5. Two arms. **H** (the team's choice): Harmony (harmonypy 2.1.0) on the 50 PCs by `batch`, `max_iter_harmony=20`.
   **U**: no integration, the 50 PCs.
6. kNN graph, k = 20, Euclidean (`sc.pp.neighbors`, UMAP connectivities).
7. Leiden, igraph, resolution 1.0, 2 iterations (`sc.tl.leiden(flavor="igraph", n_iterations=2)`), the team's
   working resolution.
8. UMAP (`sc.tl.umap`, default parameters) for display only, on the reference and on each half.

**fable5.1 team** (from `fable5.1_skill/TIER1_TIER2_nobig/scripts/03_04_filter_normalise_unintegrated.py`,
`05_integration.py`, `05b_graph_clusters.py` and its log): `normalize_total` to the median total count of the cells
being analysed, `log1p`; `highly_variable_genes(flavor="seurat_v3", n_top_genes=3000, batch_key=sample, span=0.3)`,
universe = genes measured in every study present minus `^(MT-|RP[SL][0-9]|HB[AB]|MALAT1|NEAT1|XIST|TSIX|UTY|RPS4Y1|
DDX3Y|KDM5D|EIF1AY|USP9Y|ZFY)`; no regression; scale, clip 10; PCA 50, first 30 used; arm H = Harmony on 30 PCs by
`sample` (default iterations), arm U = 30 PCs; k = 15; Leiden igraph resolution 1.0, 2 iterations.

**One fixed adaptation, the same for every run.** In the HVG step only, batch levels with fewer than 300 cells in the
subset are pooled per study (the fable5.1 team's own rule, there for the same reason: the per-batch loess fails on
tiny batches). It is a no-op on the full data. If the loess still fails, the run falls back to `batch_key = study`,
then to no batch key; every run records whether this happened.

Seeds. Each run has one seed, used by PCA, Harmony, the kNN search and Leiden. Every subset run has its own seed.

### 1.4 The reference and the ceiling

The reference is the protocol on every cell of the object, seed 0, arms H and U. The ceiling is the same run with
other seeds (EXC_custom: seeds 1 to 5; ALL_custom: 1 to 3; EXC_fable: 1 and 2), compared with seed 0 by the same
measures (the neighbourhood measure on a fixed random sample of 50,000 cells). A *cell-subsample baseline* (all
donors, 50,000 random cells, 20 seeds; 10 for EXC_fable) gives the ceiling at the size every subset is run at. My reference is also
compared with the team's own clustering (`cluster` in the custom objects, `leiden_int_r1.0` in fable5.1) as a check
that the protocol was reproduced.

### 1.5 Halves, units, and matched random subsets

* **Flags** (shared definitions, from B1's tables): `sex`, `apoe4`, `age`, `pmi` split donors; `chemistry`,
  `region`, `sort` split libraries (B1's `library_flags.tsv`); `study` is each study left out in turn. Units with
  the flag not recorded are in neither half. Donor groups B1 marks `mixed` are not halves (the library split is used).
* **Matched random subsets (the null).** For a half with *k* units in the stratum (study, condition), draw *k* units
  at random, without replacement, from all units of that stratum in the object, for every stratum. Condition is B1's
  `condition` (AD, Control, Intermediate, Non-AD dementia). The draw keeps the number of donors (or libraries) per
  study and per condition, and so removes size and study composition and leaves the flag. R = 100 for EXC_custom and
  EXC_fable, 50 for ALL_custom (section 4).
* **Cells.** Every subset is subsampled uniformly to *N* = min(50,000, cells in the half) cells; the half and its
  random subsets use the same *N* (a random subset with fewer cells uses all of them; recorded). 50,000 is a compute
  limit (the job limits allow about 1,500 subset runs in the time available), chosen before any run.
* **Status of a half.**
  * *not separable from study*: the flag splits no study (every study is wholly in or wholly out), so the matched
    null has one member, the half itself; and every `study` half. For these halves the measures are still reported,
    with a *size-only* null (same number of units per condition, any study; R = 20),
    but the verdict is "not separable from study".
  * *not assessable*: fewer than 3 units, fewer than 2,000 cells, or fewer than 20 distinct matched draws possible.
  * *testable*: otherwise. When a flag splits some studies and leaves others whole, the test is valid for the
    within-study part only (the whole studies are identical in the half and in every random subset); the report says
    so.

### 1.6 Measures (each computed on the cells of the subset, for each arm, like with like)

1. **Agreement of the whole partition**: adjusted mutual information (AMI, arithmetic normalisation) between the
   subset's clusters and the reference clusters restricted to the subset's cells. AMI rather than ARI because the
   reference partition is unbalanced with small clusters (Romano et al. 2016). ARI is reported alongside.
2. **Preservation of neighbourhoods**: for each cell, its k nearest neighbours (k = the protocol's k; exact Euclidean
   search, faiss) among the subset's cells in the reference embedding, and among the same cells in the subset's own
   embedding; the share of the first set found in the second, averaged over cells (kNN preservation, Heiser & Lau
   2020; the neighbourhood recall used by Chari & Pachter 2023).
3. **Recovery of each reference cluster**: for each reference cluster *C* with at least 30 cells in the subset, the
   best Jaccard index between *C* ∩ subset and any subset cluster, the matched cluster, and whether the match is
   reciprocal (the matched cluster's best Jaccard is *C*) (Hennig 2007; OSCA Advanced ch. 5). Classes (Hennig's
   cut-offs, used per run as description): recovered J > 0.75; partly recovered 0.5 < J ≤ 0.75; dissolved J ≤ 0.5,
   subdivided into *merged* (≥ 75 % of *C*'s cells in the matched cluster, which is mostly something else) and
   *split/scattered* (< 50 % in the matched cluster). The mean best Jaccard over assessable clusters is a third
   summary.

UMAPs are drawn for the reference and each half, coloured by the reference clusters. No conclusion is drawn from them.

### 1.7 Verdicts (primary arm H, the team's protocol)

* For each testable half and each of the two global measures (AMI, kNN preservation): one-sided empirical
  *p* = (1 + number of matched random subsets with a value ≤ the half's) / (R + 1), and the half's percentile in the
  null. **Structure changes** if *p* ≤ 0.025 for either measure (Bonferroni over the two measures at 0.05). With
  R = 100 this means at most one matched random subset is as low as the half. Otherwise **structure holds**. The same is
  computed for arm U and reported; disagreements between arms are stated.
* Multiplicity across halves is not corrected; the report states how many "changes" would be expected by chance.
* **Added after the review (post hoc for excGSE263468; see section 4):** each p is given with the Clopper–Pearson
  95 % interval of its tail probability, and a half whose interval straddles 0.025 on AMI or kNN preservation is also
  labelled *unresolved*. The rule's real size moves with R (b = 0 is required for R ≤ 78, b ≤ 1 from R = 79), so a
  verdict at the margin can flip as draws arrive; verdicts are read at the final R only. "Holds" means **no detectable
  change in the overall partition or in neighbourhoods**: AMI's null spread is mostly seed noise and no single
  population's loss moves AMI by 2 null SDs (review, finding 2), so AMI cannot see one population; kNN preservation is
  the more informative of the two. Arm H stays the primary arm; arm U is reported beside it, never instead of it.
* **A reference cluster depends on a flag** in a half if it is assessable there, its best Jaccard is ≤ 0.5, that value
  is below the 5th percentile of its best Jaccards across the matched random subsets (at least 10 assessable runs),
  and the null median is > 0.5. If the null median is ≤ 0.5 the cluster is **lost with size**, not with the flag.
  A cluster with fewer than 30 cells in a half is **absent** there: a matter of composition, not of structure.
* **Added after the review:** this screen is read against its own false-positive count, estimated by applying the
  rule to each matched draw against the others (the review's check `c3`: about 3.9 expected flags per arm in
  EXC_custom), not against 5 % of the pairs. A flagged pair where the half holds far fewer of the cluster's nuclei than
  its draws (outside their 10th–90th percentile) is marked as a count artefact. The conclusion is worded "no
  population was detectably lost", never "no population depends on the flag".

### 1.8 ALL pool: how the library-level flag halves are judged

Written at about 15:05 UTC on 2026-11-13 (NEMO clock), after the independent review (`analyses/review/B4_clustering_review.md`, suspected
findings S1 and S2) and **before any ALL subset result was read**. The ALL runs had been going since 14:00; only the
number of finished runs had been looked at.

**The problem.** In ALL, `chemistry`, `region` and `sort` split GSE263468's libraries, and those libraries hold
different cells by design. NeuN+ libraries hold only neurons; BA17 and BA7 libraries hold different neuron subtypes
from BA9; Drop-seq, 10x v2 and 10x v3 differ in depth. The design of section 1.5 draws libraries within study ×
condition, so its random subsets mix library types. A half therefore differs from its draws in cell content by
construction, and a "changes" verdict would show only that.

**Labels.** `sort = sorted` is not one kind of sort: it is GSE263468's NeuN+ libraries plus every GSE327289 library
(NeuN−/OLIG2− sorted, the opposite selection). It is labelled "sorted: GSE263468 NeuN+ libraries + all of GSE327289
(NeuN−/OLIG2−)"; its complement "unsorted: GSE263468 All-nuclei libraries + the five other studies".

**Judgement, fixed now.**

1. The study × condition library draws already running are cut at R = 20 per library-flag half. Their verdicts are
   declared **uninformative by construction** and are reported only as a description of what the libraries contain.
2. A **library-type-matched null** replaces them (task kind `matchlib`, R = 50 per half): units are libraries, drawn
   without replacement within study × condition × the raw values of the two *other* library attributes
   (for `chemistry`: region and sort fraction; for `region`: chemistry and sort fraction; for `sort`: chemistry and
   region). Studies other than GSE263468 have one library type each, so for them nothing changes.
3. Each library-flag half is rerun with 5 seeds (task kind `halflib`). The verdict uses rep 0, as fixed in section 1.7;
   reps 1–4 are reported as the half's own seed spread (review, finding 2).
4. Every `halflib` and `matchlib` run also computes the measures **within neurons**: on a random sample of exactly
   M = 5,000 nuclei of the run whose team label `cell_class` begins with "Neuron" (all of them if fewer, recorded),
   AMI and ARI between the subset's clusters and the reference clusters, kNN preservation with neighbours searched
   among those 5,000 only, and the mean best Jaccard over reference clusters with ≥ 30 of those nuclei. The fixed M
   equalises the evaluation between halves and draws. (The team label is used only to pick neurons; it is not blind.)
5. **Primary measures.** `sort`: the within-neuron measures, because the whole-structure measures compare different
   cell contents by design. `chemistry` and `region`: the whole-structure measures against the library-type-matched
   draws, with within-neuron measures beside them. Arm H is primary, arm U reported beside it, the verdict rule is
   that of section 1.7.
6. **Remaining limitation, stated in advance.** Even with library-type matching, the sort half feeds the clustering
   more neurons than its draws do (NeuN+ libraries are all neurons). The within-neuron evaluation at fixed M
   equalises what is measured, not what is clustered.
7. If the `matchlib` runs cannot finish before 18:00 UTC, the ALL library-flag verdicts are declared uninformative by
   construction and nothing else is claimed for them.

**Donor-level ALL halves** (`sex`, `apoe4`, `age`, `pmi`): judged as in section 1.7 (study × condition donor draws,
R = 50). A donor draw keeps all of a donor's libraries, so GSE263468's library types are held only on average.
Beside each verdict the report gives the half's percentile among its draws on nuclei available, effective number of
donors, study shares and broad-class mix (the review's check `c2`), so a half that differs from its draws on these is
visible before its verdict is read.

**Prospectively for ALL (review, finding 4):** each p is given with its Clopper–Pearson 95 % interval. A half whose
interval straddles 0.025 on the measure that decides it is labelled **unresolved** rather than "changes" or "holds".
The expected number of chance "changes" for the pool is stated.

## 2. Sources read

| Source | What was taken from it |
|---|---|
| Hennig C. (2007) Cluster-wise assessment of cluster stability. *Comput Stat Data Anal* 52:258–271 (author PDF), and the `fpc::clusterboot` documentation | Best-match Jaccard per cluster on the shared points; ≤ 0.5 "dissolved", > 0.75 stable, 0.6–0.75 doubtful; subsetting as a resampling scheme; stability is necessary, not sufficient |
| Romano S., Vinh N.X., Bailey J., Verspoor K. (2016) Adjusting for chance clustering comparison measures. *JMLR* 17:1–32 | Use AMI when the reference partition is unbalanced with small clusters; ARI for large equal clusters |
| Lange T., Roth V., Braun M.L., Buhmann J.M. (2004) Stability-based validation of clustering solutions. *Neural Comput* 16:1299–1323 (abstract and section 2.5) | A stability value means little in absolute terms and must be judged against a baseline; here the baseline is matched random subsets rather than random labels |
| Patterson-Cross R.B., Levine A.J., Menon V. (2021) Selecting single cell clustering parameter values using subsampling-based robustness metrics. *BMC Bioinformatics* 22:39 | Repeated clustering of subsamples as the single-cell practice for robustness; robustness falls when too few cells are kept (20 % vs 50–80 %) |
| Amezquita R. et al., *OSCA Advanced*, ch. 5 "Clustering, redux" (Bioconductor 3.23) | Jaccard best-match tables between clusterings, ARI and its per-cluster breakdown, bootstrap stability; ARI magnitude has little absolute meaning |
| Heiser C.N., Lau K.S. (2020) A quantitative framework for evaluating single-cell data structure preservation by dimensionality reduction techniques. *Cell Rep* 31:107576 | kNN preservation as the local structure metric |
| Chari T., Pachter L. (2023) The specious art of single-cell genomics. *PLoS Comput Biol* 19:e1011288; and the reply (Novak et al. 2024, *PLoS Comput Biol*, "2D embeddings of single-cell data do make sense") | 2D embeddings distort distances and neighbourhoods; use UMAPs to look, not to measure. Neighbourhood recall as a measure |
| Luecken M.D. et al. (2022) Benchmarking atlas-level data integration in single-cell genomics. *Nat Methods* 19:41–50 | Integration trades batch removal against biological variation, worst where batch and biology overlap; hence the H and U arms |
| Fortunato S., Barthélemy M. (2007) Resolution limit in community detection. *PNAS* 104:36–41 | Modularity's resolution scale depends on the size of the graph: subsets must be compared with subsets of the same size |

## 3. Software

The environment is in `env/` on NEMO; the frozen list is `env/requirements_frozen.txt`: Python 3.12, scanpy 1.11.5,
anndata 0.12.19, harmonypy 2.1.0, igraph 1.0.0, leidenalg 0.12.0, pynndescent 0.7.0, umap-learn 0.5.12,
scikit-misc 0.5.3, scipy 1.16.3, numpy 2.3.5, scikit-learn 1.9.1, faiss-cpu 1.16.0. These are the custom team's
versions except scipy, held below 1.17 because scipy 1.17 broke two scanpy 1.11.5 functions in that team's run.

## 4. Changes to section 1, with times

* **About 16:40–16:55, ALL pool** (after its results existed; none of these changes a verdict):
  * The extra full-data seeds for ALL (section 1.4) were never run; the job slots went to the library-type-matched
    draws. ALL's ceiling is the cell-subsample baseline only.
  * `05_aggregate.py` now also writes `cluster_recovery_libmatch.tsv` (the per-cluster screen of section 1.7 for the
    `halflib` rep 0 runs against the `matchlib` draws) and a `null_median_n` column (the draws' median count of each
    cluster's nuclei), used to mark count artefacts.
  * Consequence of R = 50 under the interval rule of section 1.8, stated in the report: a Clopper–Pearson interval
    for 0 of 50 reaches 0.071, so no ALL half can be labelled "changes" by that rule, only *unresolved*.
  * The library-type-matched draws turned out not to match library size: every library-level half lies at the 0th
    or 100th percentile of its draws on nuclei available and on GSE263468's share. The post-hoc covariate adjustment
    extrapolates there and is not used to read those halves.

* **About 15:05–15:40, after the independent review** (`analyses/review/B4_clustering_review.md`, "sound with
  corrections"). Version 1 of this file and of the report is in `superseded/`.
  * Section 1.8 added (ALL library-level flags), before any ALL subset result was read.
  * Section 1.7: Clopper–Pearson intervals and the *unresolved* label, the meaning of "holds", and arm H as the only
    primary arm. The interim report (version 1) had directed readers to arm U for the age and APOE halves after arm H
    gave "changes"; that was a post hoc switch, and it rested on wrong batch facts (finding 5). It is withdrawn.
  * Section 1.7, per-cluster screen: read against the null's own false-positive count; count artefacts marked.
  * New, post hoc for excGSE263468: `07_null_covariates.py` (adapted from the review's `c2`/`c2b`) gives each half's
    percentile among its draws on nuclei available, nuclei used, effective donors, study shares and class mix, and the
    half's percentile after adjusting for them (technical covariates; and with class mix). It is used only to read
    borderline cases and is labelled post hoc wherever it appears.
  * Batch facts corrected: GSE327289's `ADprogression` batch holds all 16 AD donors and all 7 control donors; its
    `Tauopathy` batch holds the 48 tauopathy donors and a second library of 5 of the 7 controls. The "12 controls" in
    version 1 were 12 libraries from 7 donors. Harmony on `batch` removes mostly tauopathy against AD-plus-control; it
    does not remove AD against control, nor any within-condition flag contrast.

* 13:20. R (matched random subsets per half) raised from 50 (EXC_custom) and 40 (ALL_custom, EXC_fable) to 100; the
  size-only null to 20 for both pools; the cell-subsample baseline to 20 seeds (10 for EXC_fable). Reason: the code
  smoke test (two runs on 20,000 random cells, not a result) showed a run takes about 10 s once compiled, so more
  replicates cost little and give a finer null (with R = 100 the verdict no longer requires the half to be below
  every random subset). No subset result existed at the time.
* 13:48. ALL_custom: R = 50 matched random subsets per half (the first 50 of the 100 drawn), not 100. Reason:
  compute. A 50,000-cell run takes about 50 s with 4 threads (not 10 s as the 20,000-cell smoke test suggested), so
  1,581 ALL tasks would take about 3 h of four jobs. Decided before any ALL subset had run. With R = 50 the verdict
  rule (p ≤ 0.025) means the half is below every matched random subset. Some EXC_custom subset results existed at
  this time; they play no part in the choice, which concerns ALL_custom only.
* 13:40. B1's `donor_flags.tsv` was rewritten at 13:19 (GSE138852's six pooled libraries got a sex: 4 male, 2 female).
  My copy dated from 13:10. The flags were refreshed from the new copy and the design redone before any subset result
  existed (the first task job had failed on two bugs, so nothing had been computed). Only the `sex` halves change.
* 13:41. Two bugs fixed before any result: a duplicated key in the result record, and a singular regression for
  subsets made only of GSE327289 (`pct_counts_mt` is 0 there; fitted with a pseudo-inverse, i.e. that column dropped).
* 13:16. scanpy 1.11.5 calls `getnnz()` on scipy sparse arrays, which scipy 1.16 no longer has; restored with its
  original meaning (`b4lib.py`, top), as the custom team did in `compat_run.py`. No effect on results.
