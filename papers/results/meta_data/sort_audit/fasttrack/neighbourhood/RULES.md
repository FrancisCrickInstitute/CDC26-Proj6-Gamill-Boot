# F8 label-free neighbourhood check: rules fixed before any result was computed

Written 2026-11-13 at about 13:25 UTC by agent F8, before any embedding, neighbourhood or count by fraction existed. What I had seen beforehand: F5's report and its unit list (`positive/tables/cus/g300/paired/units_subclass_10x.tsv`); the structure of the inputs (keys, shapes, dtypes: `inspect/inspect.json`). No expression value, no neighbourhood and no label of any cell had been read by me. Every value below is used as written. If one is changed after a result is seen, the report says so and gives both results.

Sources: **spec** = `docs/spec/2026-11-13-sort-audit-design.md`; **plan** = `docs/plan/2026-11-13-fasttrack.md`; **R3** = `docs/research/R3-positive-sort-methods.md`; **F5** = `fasttrack/positive/RULES.md` and `REPORT.md`; **Milo paper** = Dann et al. 2022, *Nat Biotechnol* 40:245, read as the author manuscript PMC7617075 (results and methods); **miloR code** = `R/makeNhoods.R`, `R/graphSpatialFDR.R`, `R/buildGraph.R`, `R/testNhoods.R` (argument list) on the `devel` branch of github.com/MarioniLab/miloR, read 2026-11-13; **Milo vignette** = `vignettes/milo_gastrulation.Rmd` of the same repository; **F8** = my own choice, with its reason.

## Cells

| # | Rule | Value | Source |
|---|---|---|---|
| 1 | Study and stratum | GSE263468, chemistry family 10x (F1's `chemistry_family`) | brief; spec 7.5 |
| 2 | Units | The 26 paired units of F5's primary analysis: donor × region × chemistry with `paired_and_kept` true in F5's `units_subclass_10x.tsv` (21 donors). Fraction from F1's `fraction` (`neun_sorted`, `unsorted`) | F5 rule 4 |
| 3 | Neurons | `cus_in_final` true and `cus_mmc_broad` is `excitatory_neuron` or `inhibitory_neuron` (the broad class in F1's table, from the custom team's per-cell MapMyCells). Same target set as F5, so the counts per unit and fraction must equal F5's; the job stops if they do not | brief; F5 rule 2 |
| 4 | Quality | F1's `n_genes` ≥ 300 and `pct_mito` ≤ 5% (13 protein-coding genes; a cell with no value is kept); same as F5's primary | F5 rule 3 |
| 5 | Labels | Not read until the neighbourhood results and the diagnostics exist (steps 1 to 3 below use only the broad class of rule 3 and rule 7f). Then: `cus_mmc_subclass` and `cus_mmc_supertype` (primary, as F5) and F2's `mmc_subclass` and `mmc_supertype` (check) | brief |

## Embeddings

| # | Rule | Value | Source |
|---|---|---|---|
| 6 | E1, primary | Built here from raw counts (`X` of `skills_custom/TIER1n2/data_prep/GSE263468/GSE263468_prepared.h5ad`), the cells of rules 1 to 4, both fractions together. Corrected for **donor**, never for library or fraction | brief; spec 7.7 |
| 7 | E1 genes left out of the variable-gene selection | (a) symbols starting `MT-`; (b) ribosomal: `^RP[SL][0-9]+[A-Z]?[0-9]*$`, `^RPLP[0-2]$`, `^RPSA$`, `^MRP[SL][0-9]+`; (c) haemoglobin `^HB[ABDEGMQZ][0-9]?$`; (d) sex-linked: `XIST`, `TSIX` and the Y genes `RPS4Y1 DDX3Y UTY KDM5D USP9Y ZFY EIF1AY NLGN4Y TXLNGY PRKY TBL1Y PCDH11Y TMSB4Y` and any symbol starting `TTTY`; (e) `RBFOX3`, the gate's marker; (f) **genes marking off-target classes**, where an unsorted library's stray RNA shows: computed on the unsorted 10x nuclei of the 26 units in the custom team's object passing rule 4, grouped by `cus_mmc_broad` (classes with ≥ 100 nuclei; `outside_vocabulary` and empty left out); per gene the mean of counts per 10,000 per nucleus in each class; excluded if (max over non-neuronal classes + 0.01) ≥ 4 × (max of the two neuronal classes + 0.01). The list is written to `genes_excluded.tsv` | spec 7.9 step 3 for (a), (d), (e), (f); (b), (c), thresholds in (f): F8. Reason for (f): unsorted libraries carry glial stray RNA that sorted ones lack, which would separate the fractions for a reason that is not cell identity |
| 8 | E1 variable genes | `scanpy.pp.highly_variable_genes(flavor="seurat_v3", n_top_genes=3000, batch_key="donor")` on the raw counts of the analysis neurons (both fractions) after rule 7 | F8 (scanpy default flavour for counts; 3,000 as the custom team) |
| 9 | E1 transform | `normalize_total(target_sum=1e4)` on all genes; `log1p`; keep the 3,000 genes; `scale(max_value=10)`; PCA, 30 components, `svd_solver="arpack"`, `random_state=20261113` | F8; d = 30 as in the Milo vignette |
| 10 | E1 correction | harmonypy 2.1.0 `run_harmony` on the 30 components, `vars_use=["donor"]`, every other argument at its default (theta 2, sigma 0.1, nclust min(N/30, 100), max_iter_harmony 10, lamb estimated), `random_state=20261113`. Harmony because R3 reports it as the one correction method found well calibrated (Antonsson 2025, cited there; I have not read it) | brief; R3 4.3 |
| 11 | E2, second embedding | The custom team's `obsm/X_pca_harmony` (50 dimensions) from `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad`, read with h5py, rows of the same cells. By that team's log it is Harmony on 50 principal components of all 831,505 nuclei of seven studies, corrected for `batch` (study × chemistry × sequencing batch, 11 levels), not for donor or library | brief; custom team's `actions_reasons_log.txt` |
| 12 | E3, sensitivity | As E1 but corrected for the **unit** (donor × region × chemistry) instead of the donor: removes the region and 10x-version differences inside the five donors with two units, still never the fraction | F8 |
| 13 | E0, diagnostic only | E1's 30 components before Harmony | F8 |
| 14 | Distance | Euclidean on every dimension of the embedding (E1, E3: 30; E2: 50, as the team built its graph on all 50) | Milo paper (Euclidean in PC space); custom log |

## Neighbourhoods (Milo)

| # | Rule | Value | Source |
|---|---|---|---|
| 15 | Nearest neighbours | Exact (scikit-learn, brute force), up to 150 per cell, the cell itself left out; for a given k, the first k | F8 (exact, so deterministic) |
| 16 | Graph | Undirected k-nearest-neighbour graph: i and j joined if either is among the other's k nearest | miloR `buildGraph` (`directed=FALSE`) |
| 17 | Index cells | Refined sampling as miloR `.refined_sampling` ("reduced_dim"): sample `floor(0.05 × N)` cells without replacement (seed 20261113); for each, the coordinate-wise median of its k nearest neighbours; the index is the cell nearest to that median (exact search over all cells); duplicates removed | Milo paper; vignette (prop 0.05 above 30,000 cells) |
| 18 | Neighbourhood | The index cell and its neighbours in the graph | miloR `makeNhoods`; Milo paper methods |
| 19 | k | Candidates 30, 50, 100, 150. **Primary k** = the smallest candidate whose mean neighbourhood size in E1 is at least 5 × 52 = 260 (52 = 26 units × 2 fractions); 150 if none. **Second k** = the next smaller candidate (50 if the primary is 30). Decided from neighbourhood sizes only, with no fraction label. The same two values are used for E2 and E3 | vignette ("average neighbourhood size over 5 x N_samples"); R3 4.3 (two sizes) |

## Counts and test

| # | Rule | Value | Source |
|---|---|---|---|
| 20 | Counts | y(n, u, f): cells of unit u and fraction f in neighbourhood n. N(u, f): all analysis neurons of unit u and fraction f; this is the correction for the different number of neurons each fraction contributes | brief; Milo paper (counts per sample) |
| 21 | Estimate per neighbourhood | Mantel–Haenszel pooled rate ratio over units, with the neuron totals as "person-time": R_n = (Σ_u y(n,u,s)·N(u,v)/T_u + c_s) / (Σ_u y(n,u,v)·N(u,s)/T_u + c_v), T_u = N(u,s) + N(u,v); c_s = 0.5 × mean_u N(u,v)/T_u and c_v = 0.5 × mean_u N(u,s)/T_u (half a cell on each side at the mean weight, as F5's half-count). θ_n = log2 R_n: the neighbourhood's share of sorted neurons over its share of unsorted neurons, compared only within units | formula: MetricGate documentation of the MH pooled rate ratio (read 2026-11-13; Greenland and Robins not read); use: F8 |
| 22 | Reference | c = median of θ_n over testable neighbourhoods; θ′_n = θ_n − c is the log2 relative capture of the neighbourhood against the median neighbourhood, the label-free counterpart of F5's median-subclass reference. θ_n (against all neurons) is reported beside | spec 7.1; F8 |
| 23 | Testable | Cells (either fraction) from at least 5 donors | F8 (the jackknife needs several donors) |
| 24 | Test per neighbourhood | Delete-one-donor jackknife over the D_n donors with cells in n: pseudo-values, their mean, standard error from their variance; t = (mean − c)/SE on D_n − 1 degrees of freedom, two-sided p for θ′_n = 0, c held at its all-donor value; 95% interval with the same t quantile | plan section 4 (jackknife for a relative capture) |
| 25 | Correction for overlap | Milo's weighted Benjamini–Hochberg ("spatial FDR"), as `graphSpatialFDR`: weight 1/connectivity, adjusted p = reverse cumulative minimum of Σw·p/cumsum(w) over ordered p. **Primary connectivity: "graph-overlap"**, the number of cells each neighbourhood shares with all others (counted with multiplicity). Secondary: "k-distance", the distance from the index cell to its k-th nearest neighbour (the paper's measure and the code's default). Over testable neighbourhoods only | miloR code; Milo paper |
| 26 | Calls | **DA** if spatial FDR < 0.1; **depleted** if DA and θ′ < 0; **enriched** if DA and θ′ > 0. **Beyond the margin** (descriptive) if the 95% upper limit of θ′ is below −1 (relative capture 1/2, F5's margin) | vignette (10% spatial FDR); spec 7.2 (margin) |

Why this test and not Milo's own. Milo fits an edgeR negative binomial GLM with TMM normalisation and a quasi-likelihood F-test (paper, methods). edgeR is not in the project container (F5's job 63971452) and nothing is installed into it. A GLM on unit × fraction samples would treat each unit, not each donor, as a replicate. The plan fixes a delete-one-donor jackknife for any relative capture. The Mantel–Haenszel form pools the units of a neighbourhood without a per-unit half-count (most units have only a few cells in any one neighbourhood), compares fractions only within units, and normalises by each unit's neuron totals; the jackknife makes the donor the unit of replication. The shuffle control (rule 29) shows whether this test is calibrated here.

## Diagnostics, read before any result

| # | Rule | Value | Source |
|---|---|---|---|
| 27 | D1: do the two fractions of one unit mix? | For each unit, the 30 nearest neighbours of each of its cells among that unit's cells only; per cell, the share of neighbours from the other fraction divided by the share expected (other-fraction cells / (unit cells − 1)); unit value = mean over its cells. Reported per unit, median and minimum over units, for E0, E1, E2, E3. 1 = mixed as if the label were random; 0 = separated. **Verdict per embedding: "mixes" if the median ≥ 0.75; "partly separated" if 0.5 to 0.75 (findings from it listed only where E2 agrees); "separated" if below 0.5 (no findings listed from it)** | brief; spec 7.7; thresholds F8 (no literature value) |
| 28 | D2: do donors mix? | Per cell, the share of its 30 nearest neighbours (all cells) from its own donor divided by (donor cells − 1)/(N − 1); donor value = mean; median over donors. Descriptive: 1 = donors fully mixed. E0, E1, E2, E3 | brief; F8 |
| 29 | D3: does it separate everywhere? | An analysis is judged unable to support the comparison, and no findings are listed from it, if more than 50% of testable neighbourhoods are DA, or more than 25% have \|θ′\| > 1 | brief; thresholds F8 |
| 30 | D4: structure | Number of neighbourhoods, size distribution, mean against the 260 of rule 19, share testable, donors per neighbourhood; share of p < 0.05 among testable neighbourhoods | vignette (size histogram; p-value histogram) |
| 31 | Second neighbourhood size | Every analysis at both k values of rule 19 | brief; R3 4.3 |

## Control

| # | Rule | Value | Source |
|---|---|---|---|
| 32 | Shuffle | Within each unit, the fraction labels of its cells permuted (keeps every N(u, f)); seeds 20261114 to 20261118 (5 shuffles); the whole test of rules 20 to 26 rerun on the same neighbourhoods; for E1, E2, E3 at both k. **Pass** if, for each analysis, at least 4 of 5 shuffles have no DA neighbourhood and the share of p < 0.05 is at most 0.10 in every shuffle. If it fails, DA calls from that analysis are reported as unreliable and only effect sizes are read | brief; thresholds F8 |

## Labels: only after rules 27 to 32 have been read

| # | Rule | Value | Source |
|---|---|---|---|
| 33 | Neighbourhood label | Share of its cells (both fractions) carrying each `cus_mmc_subclass` (primary) and F2 `mmc_subclass` (check). Dominant label if its share ≥ 0.7, otherwise "Mixed". Supertype shares are shown for neighbourhoods dominated at subclass level | vignette (0.7, "Mixed") |
| 34 | Per subclass S | Testable neighbourhoods dominated by S: number; number depleted, enriched; **summary = median θ′ over them**, with a delete-one-donor jackknife over all 21 donors in which each replicate recomputes every θ_n, the centre c and the median; t on 20 df; reported as relative capture 2^x. Also, descriptively, Milo's per-cell average: each cell's mean θ′ over the testable neighbourhoods that contain it, median over the cells labelled S | plan section 4; F8 |
| 35 | **Chandelier verdict** (E1, primary k) | **"Agrees, beyond the margin"**: at least 3 testable Chandelier-dominated neighbourhoods, at least half of them depleted, and the summary's jackknife 95% upper limit below 1/2. **"Agrees in direction"**: at least half depleted and upper limit below 1, but not below 1/2. **"Does not agree"**: otherwise. **"Cannot resolve"**: fewer than 3 Chandelier-dominated testable neighbourhoods (then neighbourhoods with Chandelier share ≥ 0.5 are shown, descriptively). The same verdict is computed at the second k, in E2 and in E3. For spec 7.11, the label-free check **agrees** if E1 at the primary k gives one of the two "agrees" verdicts and E1 at the second k and E2 at the primary k each give at least "agrees in direction"; the report says whether the agreement is beyond the margin | spec 7.11, 7.2; thresholds F8 |
| 36 | **Loss inside a "captured" subclass** | Candidate neighbourhood: testable, depleted, θ′ < −1, dominated by a subclass F5 called "captured" (every assessable subclass except Chandelier; Sst Chodl, not assessable in F5, shown apart). Candidates sharing at least one cell form a group. Per group: neighbourhoods, cells, donors, subclass and supertype make-up (both labellings), θ′ range; and replication: the share of its cells that lie in at least one depleted neighbourhood of E1 at the second k, E2 and E3 at the primary k. **"Replicated"** if that share is ≥ 0.5 in both E1 at the second k and E2 at the primary k. Depleted neighbourhoods within the margin (−1 ≤ θ′ < 0) are counted per subclass, descriptively; depleted "Mixed" neighbourhoods are listed with their two most frequent labels | brief; spec 7.7; F8 |
| 37 | Sncg, Pax6, Vip, Sst | The summary of rule 34 beside F5's estimate; "consistent with F5" if F5's point estimate lies inside my 95% interval | brief; F8 |
| 38 | Agreement between embeddings | Spearman correlation of the per-cell mean θ′ (rule 34) between E1 and each other analysis over cells covered by both; the per-subclass summaries side by side; Jaccard index of the sets of cells in depleted neighbourhoods, E1 against E2 (descriptive) | brief; F8 |
| 39 | Shuffle, with labels | The Chandelier summary of rule 34 in each shuffle, to show its value when there is nothing to find | brief |

Seeds: 20261113 for sampling, PCA and Harmony; 20261114 to 20261118 for the shuffles.

What F5 found (Chandelier 0.34, 95% 0.26 to 0.44; Sncg 0.68, Pax6 0.70, Vip 0.71, Sst 0.75; all others 0.91 to 1.13) is known in advance. Nothing here is chosen to reproduce it.

## Amendment 1, 2026-11-13 about 13:33 UTC: variable-gene flavour (before any embedding existed)

Rule 8 as written failed: in job 63973406 scanpy's `seurat_v3` loess fit stopped with "reciprocal condition number 1.86e-14" in one of the 21 per-donor fits, before any embedding or count by fraction had been made. The likely cause is many genes with a single count in a small donor, which gives identical mean-variance points. **Rule 8 is now** `scanpy.pp.highly_variable_genes(flavor="seurat", n_top_genes=3000, batch_key="donor")` on the log-normalised values of the analysis neurons, after rule 7, with no other change (the order of rule 9 becomes: normalise, log, select genes, scale, PCA). The `seurat` flavour is scanpy's dispersion-based method, with per-donor selection and ranking by the number of donors in which a gene is variable; it has no loess fit. Nothing was seen that could favour one result.

Also recorded, not changed: the ribosomal pattern of rule 7(b) matches the ribosomal-protein pseudogenes as well (`RPL7P1` and the like), 1,110 symbols in all; the sex-linked rule matched 48 symbols (mostly `TTTY*`); the off-target rule 7(f) matched 3,286 genes (counts from the failed job's log, which stopped before any embedding).

## Addendum 2, 2026-11-13 about 13:50 UTC: a post hoc description of the loss groups (written after rule 36 gave 16 groups, before this description was computed)

Rule 36 found depleted neighbourhoods beyond the margin inside nearly every "captured" subclass, each group holding sorted and unsorted nuclei in about equal numbers. The same pattern could come from a real loss inside each subclass (a NeuN-low part of every type) or from a technical axis that separates part of every subclass by fraction (neuron–glia doublets or glial stray RNA, which only unsorted libraries can carry much of; or low-RNA nuclei). To tell these apart I describe, **without any new verdict or threshold**, the nuclei of the loss groups against nuclei of the same subclasses and fraction that lie in no DA neighbourhood ("reference"), in E1 at the primary k:

- `n_genes`, `n_counts`, `pct_mito` (F1, identical to F7's);
- F7's Scrublet `doublet_score` (F7 warns it is weak for neuron–glia doublets in sorted libraries) and its label-free marker fractions: glial (sum of the astrocyte, oligodendrocyte, precursor and microglia panels) and the other neuronal class's panel;
- from the counts: the share of a nucleus's counts on the 3,286 off-target genes of rule 7(f), and *RBFOX3* counts per 10,000.

Medians per fraction, per group and over all groups; the same for all nuclei in any depleted neighbourhood and in any enriched one. It is descriptive and the report labels it post hoc.

## Addendum 3, 2026-11-13 about 13:52 UTC: is the axis of the loss groups library depth or a selection? (written after addendum 2's description showed the loss-group nuclei have 1.3 to 4 times the counts of reference nuclei of the same subclass, in both fractions; before either check below was computed)

(a) **Quantiles.** Per unit and subclass (custom labels, at least 30 nuclei on each side), log2 of the unsorted over the sorted `n_counts` at the 10th, 25th, 50th, 75th and 90th percentiles; median over units, per subclass and over all. A similar shift at every quantile points to a difference in library depth or capture; a shift that grows towards the upper quantiles points to the sort removing the richest nuclei. Descriptive.

(b) **Depth-capped embedding (sensitivity).** Every analysis neuron's counts thinned without replacement to at most 1,000 (seed 20261113; nuclei with fewer counts left as they are); then rules 7 to 10 exactly as for E1 (same excluded genes, variable genes chosen again, Harmony on donor): **E4**. Rules 15 to 39 run on E4 at both k, unchanged. If the loss groups are an axis of counts per nucleus, they should largely vanish in E4 (share of their cells in a depleted E4 neighbourhood; candidates of rule 36 in E4), while a difference in expression profile, such as Chandelier, should stay. 1,000 is about the 10th percentile I expect for neuronal nuclei at ≥ 300 genes on 10x; it is my choice, not tuned.

(c) **Per unit** (added 13:56 UTC, after (a) showed unit-level depth ratios from −0.77 to +1.95 log2, before (c) was computed): for each unit, log2 of (share of its sorted neurons in any loss group) over (share of its unsorted neurons in any loss group), half a cell added to each count, against log2 of the unsorted over the sorted median `n_counts`; Spearman correlation over the 26 units, and the value in the units where the sorted library is the deeper one. If the loss groups were a loss caused by the gate, they should be depleted in every unit, whatever the depth ratio.

(d) **The same per-unit check for Chandelier** (added 13:58 UTC, after (c) gave Spearman −0.91, before (d) was computed): the same quantity for nuclei labelled Chandelier (custom labels) and, label-free, for nuclei lying in a Chandelier-dominated depleted neighbourhood of E1 at the primary k, against the same depth ratio.
