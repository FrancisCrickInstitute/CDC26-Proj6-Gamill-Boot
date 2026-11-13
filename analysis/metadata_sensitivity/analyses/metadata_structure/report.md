# B1 report: which metadata shape the pooled single-cell data

**Version 3, 2026-11-13 14:30 UTC**, after the reviewer's follow-up on version 2 (addendum at the end of `analyses/review/B1_structure_review.md`). Version 2 (14:25) is in `superseded/v2_2026-11-13T1425/`, version 1 (13:40) in `superseded/v1_2026-11-13T1340/`. Changes are listed in §0 and logged in `actions_reasons_log.txt`.

Agent B1 (Track B). Five pooled objects: the excGSE263468 pool from all three teams (custom, fable5.1, ClawBio) and the ALL pool from custom and fable5.1. The ClawBio ALL object did not exist when this ran. **Not blind:** everything uses the teams' own embeddings, clusters and labels. Methods and sources: `methods.md`. Numbers: `tables/`.

## 0. What changed

**Version 3 (two corrections, no new computation; the p-values were already in the tables):**

| v2 said | v3 says | Why |
|---|---|---|
| A neighbour result counts only when both mixing and enrichment exceed their nulls | The primary neighbour result is the valid combination of the two: twice the smaller p (`p_combined`, `q_combined` in `design_null_neighbours.tsv`). Requiring both is reported beside it | Mixing and enrichment are two normalisations of one quantity. Requiring both is valid but conservative, and was chosen after the disagreement was seen |
| AD vs Control in neighbourhoods: "ClawBio only" | **Both custom objects** (excGSE263468 p 0.006, ALL p 0.002); not ClawBio (0.072) or fable5.1. One picture: custom's lighter integration keeps a small AD signal, in variance (ALL) and in neighbourhoods (both pools) | Combined p |
| Sex in ALL custom "unresolved" | **A local neighbourhood signal (combined p 0.004), not a variance axis** (R² p 0.11) | Combined p |
| Lamp5: "the best-supported AD association" | A candidate at family-wise p ≈ 0.02 within ALL custom (≈ 0.1 across the five objects). Weakest in the largest study (GSE263468, 65% of its nuclei: +2.3 pp, p 0.07); 5 of 5 positive studies is sign-test p 0.06. **Lamp5's share of inhibitory neurons is higher in AD while Vip and Sst are lower; relative sparing of Lamp5 is at least as likely as a gain** | Selection from ~340 tests; shares sum to one |
| PMI split "a real axis" in ALL | A candidate axis: two studies, q 0.055; neighbour and cluster support in fable5.1 only | Review accepted that PMI is not the AD/age axis, and asked for this wording |
| `clusters_defined_by_metadata.tsv`: EXC custom 4 marked by `defined_by_v2` | Column `classification_final` added: "QC artefact, two donors (GSE284141 D03, D06); not PMI-defined". The v1 `defined_by` value (donor-level covariate, PMI) is kept as the v1 record | Requested; no row deleted |

The reviewer also corrected its own GSE327289 control count (7, not 12): all 7 controls are in "AD Progression" and 5 also in "Tauopathy". §4 already said so; nothing here changes.

**Version 2 (from version 1):**

| v1 said | v2 says | Why |
|---|---|---|
| Condition (4 levels) exceeds the donor null in 4 of 5 objects | In 2 (EXC custom, ALL custom), on variance. The EXC custom result is the GSE303823 DLB/PDD neuron cluster | The null now holds batch and library design fixed |
| AD vs Control exceeds the null in custom, both pools | On variance: ALL custom only (p 0.007, q 0.019). There it cannot be separated from age, because GSE263468's AD donors are older | Same |
| PMI "within null" | The PMI median split exceeds the design-fixed null in both ALL objects (p 0.025 and 0.015, q 0.055 each); in ALL fable5.1 its neighbour and cluster statistics do too | Same; one criterion applied to every covariate |
| Sex "structures no embedding" | Sex explains no variance beyond the null anywhere. [v3: in ALL custom it is a local neighbourhood signal, combined p 0.004] | The neighbour statistics were rerun with the design fixed, and both are now required |
| Neighbour mixing "agrees with the ranking" | It does not. The mixing ratio compresses many-level covariates (donor looked well mixed); same-value enrichment is now used to compare covariates. With the design fixed, APOE ε4 segregates neighbourhoods in all three excGSE263468 objects, but ε4 is confounded with disease there [v3: by the combined p, in custom and ClawBio; fable5.1 0.056] | Review finding 3; step 08 rerun |
| Chemistry 1.6% and region 1.8% inside GSE263468 donors | 0.8% and 1.0% (custom), 0.12% and 0.10% (fable5.1), each with the other held fixed; both still beyond the null | They overlap inside donors |
| NeuN+ and All-nuclei nuclei "mix more than chance" | They mix at 0.84 (custom) and 0.95 (fable5.1) of chance: slightly less than chance, and no less than the null. The sort explains no variance beyond the null | Wording was wrong |
| Astrocyte GFAP-high shift "consistent across two teams" | A candidate seen in one set of donors with two clusterings. The custom version depends on single studies, and both versions partly track oligodendrocyte share. Not seen in GSE263468's independent donors | Review finding 2 |
| Only the astrocyte AD shift reported | Added: ALL custom cluster 4 (low-quality/mixed) loses its AD association with the design fixed. **Cluster 25 (Lamp5) keeps it** (+3.9 pp, p 0.0006), positive in all five studies | Review finding 8; step 09 |
| Nuclear depth "nearly as large as donor in fable5.1" | Within library, depth exceeds donor in fable5.1 (14.1% and 11.2%); in ClawBio it is 3.8% | Review finding 5 |
| "No cluster is defined by AD, sex, PMI…" | True, and it is what chance gives (0–0.4 such clusters per object). EXC custom cluster 4, listed in the v1 table as PMI-defined, is a two-donor QC artefact | Review finding 6 |
| GSE243292 has no XIST counts; AD vs Control is clean in GSE327289; condition field is `ad_path_stage` | XIST is in 41 nuclei (male range); AD vs Control in GSE327289 is confounded with batch; field names differ per object | Review finding 7; fixed first in `README.md` and `donor_flags.tsv` (14:20) |

## 1. What structures the embeddings, by level

The v1 ranking ordered covariates by within-class variance explained. That statistic includes every coarser level (batch contains study; study-level design covariates are slices of study), so v2 presents the covariates by level. Within a level they are compared by the excess over their null.

**Statistics** (`methods.md`):
- **R²**: share of the embedding's within-cell-class variance explained (scIB principal component regression).
- **Mixing and enrichment**: on the team's kNN graph, the fraction of neighbours with a different value relative to chance, and the fraction with the same value relative to chance.
- **cNMI**: how much of the covariate the clusters carry, within class.

**Null.** The design is held fixed (strata study × batch × chemistry × region × sort). Donors are permuted within study × batch where each donor sits in one batch. Library-level covariates are tested with the other two held fixed.

**Criterion.** "Beyond null" means raw p ≤ 0.05; BH q (within object) is shown. R² is the primary test. The neighbour result is twice the smaller of the mixing and enrichment p-values (`p_combined`, a valid test of the shared null); whether both exceed their nulls is reported beside it.

Tables:
- `design_null_r2.tsv`: the review's rerun, taken as the corrected result.
- `design_null_neighbours.tsv`: step 08.
- `covariate_tests_design_fixed.tsv`: all of these together.
- `neighbour_enrichment_all_edges.tsv`.

### Level 1: the units (no null; upper bounds)

| | excGSE263468 cu / fa / cb | ALL cu / fa |
|---|---|---|
| Donor, within-class R² | 23.4 / 4.0 / 18.6% | 15.8 / 6.8% |
| Donor, same-donor neighbours vs chance | 10.6× / 3.8× / 10.5× | 13.4× / 4.4× |
| Study, within-class R² | 4.1 / 1.3 / 8.3% | 2.4 / 3.1% |
| Study, same-study neighbours vs chance | 1.9× / 1.5× / 2.2× | 1.7× / 1.4× |

**Donor is the largest structure in every embedding.** How large depends on integration: fable5.1 integrated by sample, custom by eight study-chemistry batches, ClawBio by library with scVI. Study was 16–24% before integration (`fig2`). Within-study batch adds 0.1–0.9% beyond study.

### Level 2: library design inside GSE263468 donors (ALL only; elsewhere these are study-level and not separable from study)

| Covariate (other two held fixed) | ALL custom: R² vs null | ALL fable5.1: R² vs null | Neighbours, clusters |
|---|---|---|---|
| Chemistry | 0.82 vs 0.56%, p 0.001 | 0.12 vs 0.09%, p 0.001 | beyond null in both (p ≤ 0.01) |
| Region | 0.99 vs 0.74%, p 0.001 | 0.10 vs 0.07%, p 0.001 | beyond null in both (p ≤ 0.005) |
| Sort (NeuN+ vs All nuclei) | 0.37 vs 0.55%, p 1.0 | 0.14 vs 0.13%, p 0.16 | within null; same-class nuclei of the two fractions mix at 0.84 / 0.95 of chance |

**The sort changes which cells are captured, not where a captured cell of a given class sits.** This concerns GSE263468's NeuN+ fraction; GSE327289's selection is study-level and cannot be tested here.

### Level 3: donor-level covariates inside study, design held fixed

The excess is the R² minus the mean of its null, in percentage points.

| Covariate | R²: excess, p (q) | Neighbours: combined p (both statistics?) | Clusters (cNMI) | Reading |
|---|---|---|---|---|
| Condition, 4 levels | **EXC custom +2.5 pp, p 0.001 (q 0.008); ALL custom +0.9 pp, p 0.006 (q 0.019)**; within null in fable5.1 and ClawBio | EXC custom 0.002, ALL custom 0.002 (mixing only); ALL fable5.1 0.006 (both) | EXC custom (p 0.025), ALL fable5.1 (p 0.010) | Mostly the non-AD dementias: GSE303823's DLB/PDD neurons form their own cluster (§2) |
| AD vs Control | **ALL custom +1.0 pp, p 0.007 (q 0.019)**; EXC custom p 0.058; ClawBio 0.11; fable5.1 0.21 / 0.68 | **EXC custom 0.006, ALL custom 0.002** (mixing only); not ClawBio (0.072, though both statistics are below 0.05 separately), EXC fable5.1 (0.13) or ALL fable5.1 (0.072) | none | A small disease signal in custom's lighter integration: variance in ALL, neighbourhoods in both pools. In ALL custom, 45% of it comes from GSE263468, where AD donors are older (median 86.5 against 68 years); **not separable from age** |
| PMI, median split | **ALL custom +0.8 pp, p 0.025; ALL fable5.1 +0.06 pp, p 0.015 (q 0.055 each)**; within null in excGSE263468 | ALL fable5.1 0.006 (both); EXC custom 0.016 (mixing only); not ALL custom (0.45) | ALL fable5.1 (p 0.045) | **A candidate** post-mortem axis in the ALL pool: two studies (PMI recorded for GSE263468 and GSE284141 only), q 0.055, neighbour and cluster support in fable5.1 only. In GSE263468 PMI is not aligned with condition (7 of 18 AD and 8 of 17 controls above the median) |
| Age | ALL custom numeric +0.6 pp, p 0.035 (q 0.064); otherwise within null | age split, EXC custom and ALL custom (0.032 each; mixing only) | EXC custom split (p 0.005) | Collinear with AD in GSE263468 |
| APOE ε4 | within null everywhere | EXC custom 0.014, ClawBio 0.012 (both); EXC fable5.1 0.056 (both statistics below 0.05 separately, not the combination) | none | Local, not variance. **Confounded with disease:** no control in GSE243292 or GSE327289 carries ε4 |
| Sex | within null everywhere (p ≥ 0.11) | **ALL custom 0.004** (mixing only); none elsewhere | none | **A local neighbourhood signal in ALL custom, not a variance axis.** chrY genes are among all five teams' highly variable genes (fable5.1 ALL's also XIST), a plausible source. Descriptive; changes no downstream analysis |

**Per-cell depth** (log genes; effect size only) explains, within class × library: 6.7 / 14.1 / 3.8% (excGSE263468 custom / fable5.1 / ClawBio) and 12.3 / 11.2% (ALL custom / fable5.1). In fable5.1 that exceeds donor. Within a broad class, gene count also tracks subtype, so not all of it is technical.

The PR #542 cross-check (CiLISI, BRAS; `pr542_cross_check.tsv`) used the v1 scheme and is descriptive.

![v1 ranking figure: its panel b and c use the v1 null; the corrected tests are in the tables above](figures/fig1_covariate_ranking.png)

## 2. Clusters defined by one metadata value

**Rule.** A cluster qualifies when:
- one value makes up ≥ 90% of its nuclei;
- the share expected from its cell classes is below 75%;
- the value is recorded for ≥ 50% of its nuclei;
- or one donor holds ≥ 90% of it, or two donors hold 90%.

Each cluster gets one explanation, following the nesting donor → study → design → donor-level covariate. **The thresholds were tuned on these data** (history in `methods.md`). Under donor permutation within study, the rule gives 0–0.4 "defined" clusters per object for sex, condition or APOE (review, `cluster_rule_null.tsv`). So "no cluster is defined by AD, Control, sex, APOE, age or PMI" is what chance gives: the rule detects only near-exclusive states. Weaker associations are tested at donor level below.

Table: `clusters_defined_by_metadata.tsv`. v1 columns are unchanged. v2 adds `defined_by_v2`, `reading_v2`, `below_100_nuclei` and `passed_via_parent_group_exception`.

| What defines it | Clusters | Other teams | Reading |
|---|---|---|---|
| **One donor** (or two) | EXC custom 28, 29, 30, 35, 36, 37; EXC fable5.1 3, 14, 36, 37; ClawBio 27, 28; ALL custom 7, 34, 35; ALL fable5.1 14, 23, 35 (two of fable5.1's hold 24 and 26 nuclei) | Mostly none (Jaccard ≤ 0.06). **Exception:** ClawBio 27 and 28 (astrocytes of GSE284141 D04 and GSE243292 D3) lie 99% and 96% inside custom's GFAP-high astrocyte cluster 8 | **Artefact or one donor's own state.** Not a group property. Each embedding keeps its own residual donor structure |
| **One donor, a whole class**: ependymal, 81% GSE303823 DLB_6 | EXC custom 33, EXC fable5.1 35, ALL custom 12, ALL fable5.1 20 | Same nuclei in all four (Jaccard 0.89–0.97) | **Dissection** (ventricle lining in one tissue block). The donor rule has no expectation check: the class itself is 81% this donor |
| **GSE303823 DLB/PDD neurons** (study × non-AD dementia) | EXC custom 34 and 24; ALL custom 37 (8,779 of its 8,803 nuclei are EXC custom 34's) and 30; ALL fable5.1 22; EXC fable5.1 5 (87% GSE303823; the table lists it under chemistry) | custom 34 ↔ fable5.1 5, Jaccard 0.73; ClawBio excluded these donors | **Not separable from study × condition; likely artefact.** Drives the "condition" results of §1 |
| **GSE287652 entorhinal excitatory neurons** | EXC custom 27, ClawBio 31 and 34, ALL custom 36 | custom 27 ↔ ClawBio 31, Jaccard 0.40; fable5.1 merges them | **Not separable from study**; plausibly regional |
| **GSE327289 sorted vascular/immune** | ALL custom 3 and 18; ALL fable5.1 21 and 31; EXC custom 38; ClawBio 33 (89% GSE327289; the table lists it under region) | Partial overlaps | **Not separable from study** (the only sorted, temporal-cortex study) |
| **BA17 L2/3 IT neurons inside GSE263468** | ALL custom 22 (24,533; 21,600 from BA17; 20 donors) | fable5.1 does not separate it (Jaccard 0.09) | **Region inside donors: biology likely, separable from study.** The expectation is set at broad-class level, so the excess over what subtype abundance by area predicts is modest |
| **Frontal L4 IT** | ALL custom 28 (92% frontal vs 73% expected) | fable5.1 4 holds 92% of it | **Region; biology plausible;** modest excess |
| **Chemistry v3 vs v2: ClawBio oligodendrocytes** | ClawBio 0, 2 (and v2-heavy 1, 4) | Not in custom or fable5.1 | **Technical most likely**; formally study-level |
| **QC classes** | ALL custom 5; EXC custom 4 | | **Artefact.** EXC custom 4 is a doublet/ambient cluster, 60% GSE284141, and 82% of that from two short-PMI donors (D03, D06). v1's table listed it as "PMI-defined" only through the parent-group exception (its class make-up predicts 0.94 against 0.945 observed); v1's text said no PMI cluster exists. Both were wrong: it is a two-donor QC artefact |

### Donor-level associations with AD (not definition)

These are per-donor shares of class-matched nuclei, compared within study (`cluster_donor_level_tests_all.tsv`). There are about 340 such tests across objects (171 of them AD vs Control: 35 in ALL custom), so anything singled out here is post hoc.

| Cluster | v1 scheme | Design held fixed | Robustness | Reading |
|---|---|---|---|---|
| **ALL custom 25, Lamp5 interneurons** (16,566) | +4.5 pp of AD donors' inhibitory neurons, p 0.003, q 0.035 | **+3.9 pp, p 0.0006** (4,999 permutations; `cluster_ad_design_check_ALL_custom.tsv`) | Leave-one-study-out p ≤ 0.006 for every study. **After selection:** Bonferroni over the 35 AD tests of ALL custom gives ≈ 0.02 (0.007–0.06 allowing for Monte Carlo error on 3 of 4,999 exceedances); over all 171 AD tests ≈ 0.1 (conservative, since the objects re-cluster the same donors). **Weakest where the data are largest:** GSE263468 (28 donors, 65% of the cluster's nuclei) +2.3 pp, p 0.073; GSE284141 +3.4 pp (p 0.039); GSE138852 +29.5 pp (3 vs 3, p 0.10); GSE243292 +5.6, GSE303823 +6.1 pp (p 0.28–0.37). Five of five positive is sign-test p 0.06, partly implied by selecting on the pooled sign. The same population exists in every object (Jaccard 0.80–0.97) with the same sign (+7.8, +5.2, +5.1, +2.8 pp), but those are the same donors | **A credible candidate at family-wise p ≈ 0.02–0.1, not a finding.** The statistic is a share of inhibitory neurons, and the shares sum to one. In the same object (v1 scheme) Vip falls (−4.2 pp, p 0.07) and Sst falls (−3.1 pp, p 0.05) while Pvalb rises (+3.4 pp, p 0.07). **Lamp5's share of inhibitory neurons is higher in AD while Vip and Sst are lower; relative sparing of Lamp5 (and Pvalb) is at least as likely as a Lamp5 gain**, given fewer GABAergic neurons overall in AD (B3) and the well-replicated loss of Sst neurons. For B3: the inhibitory composition as a whole (log-ratios with the design fixed, or B3's compositional model) |
| ALL custom 4, "Low-quality / mixed" (22,917) | +12.6 pp, p 0.001, q 0.035 | **−0.6 pp, p 0.85** | Opposite signs by study: GSE263468 −7.7 pp (p 0.016), GSE284141 +21.8 pp (p 0.013), GSE243292 +26 pp (p 0.09) | **Library quality, not AD** |
| Astrocyte GFAP-high vs protoplasmic (EXC custom 7/8, fable5.1 10/11) | custom +23 pp (p 0.02, q 0.19); fable5.1 +13 pp (p 0.003, q 0.047) | unchanged with GSE327289 batch blocks (review) | Same donors twice (per-donor shares r = 0.55). Custom's version fails without GSE138852, GSE284141 or GSE303823 (p 0.10–0.12), and its cluster absorbs three AD donors whole. Adjusted for oligodendrocyte share, a dissection proxy: custom +15.6 pp (p 0.08), fable5.1 +10.7 pp (p 0.006). GSE263468's donors: −5.4 pp, p 0.53 (review's exploratory test at resolution 1.5). ClawBio has one large and three small astrocyte clusters, not one | **A weak candidate; not replicated** |

![composition](figures/fig4_cluster_composition_EXC_custom.png)

## 3. Where the three teams agree and disagree

**They agree on:**
- **Cell types.** Broad class agreement is 96.5–99.3% on shared nuclei.
- **Donor is the largest structure.** The NeuN sort does not move same-class nuclei. Sex and APOE explain no variance beyond the null.
- **The artefact clusters.** The ependymal one-donor cluster and the GSE303823 DLB/PDD neuron cluster appear in every object that kept those donors.
- **The Lamp5 shift.** The same Lamp5 population, with AD donors holding a larger share of their inhibitory neurons there in every object. These are the same donors, so this shows agreement between clusterings, not replication.

**They disagree on:**
- **How much donor and study remain** (donor 4% in fable5.1 against 19–23% in custom and ClawBio). Every difference below follows from it.
- **Whether disease structures the embedding.**
  - Variance: AD vs Control only in ALL custom.
  - Neighbourhoods: both custom objects (combined p 0.006 and 0.002); not ClawBio (0.072) or fable5.1.
  - One consistent picture: custom's lighter integration keeps a small AD signal, and fable5.1's and ClawBio's do not. fable5.1's ALL object shows the 4-level condition and the PMI split in neighbourhoods and clusters.
  - The embeddings cannot say which integration is right.
- **Which clusters carry metadata.**
  - Donor clusters are each team's own.
  - ClawBio alone splits oligodendrocytes by chemistry.
  - Custom and fable5.1 alone split astrocytes into GFAP-high and protoplasmic.
  - fable5.1 absorbs GSE287652's entorhinal and GSE263468's BA17 neurons.
- **Cluster agreement overall** is moderate: ARI 0.49–0.56, NMI 0.77–0.78.
- **Size of the design effects inside GSE263468 donors.** Region and chemistry are about 8 times larger in custom than in fable5.1. These are trace shares on embeddings of different size, so the comparison is descriptive.

## 4. Metadata facts for the other agents (corrected)

- **Sex and chemistry of GSE243292.**
  - Male-only. XIST is detected in 41 of 122,606 nuclei (male range) and chrY in 36–55% per library, so both markers say male. `donor_flags.tsv` has the counts in `sex_gene_counts`.
  - Its barcodes prove a v2-generation 10x kit, most likely 3′ v2. The `737K-august-2016` list is also 5′ v1/v2's (`barcode_whitelist`).
- **GSE138852's six pooled libraries are each single-sex** (4 male, 2 female).
- **GSE327289: condition and batch are confounded.** Every non-AD dementia donor and every AD donor sits in a different batch. The 7 controls are in "AD Progression", and 5 of them also in "Tauopathy". **Make AD vs Control within AD Progression or with batch in the model** (`batch` column in `donor_flags.tsv`).
- **Condition: read it from `donor_flags.tsv`.** The objects use different fields:
  - `ad_path_stage` only in custom ALL;
  - `ad_stage` in custom excGSE263468;
  - `ad_pathology_stage` in fable5.1 excGSE263468;
  - `disease_group` in fable5.1 ALL;
  - `diagnosis_harmonised` in ClawBio.

  Their groupings differ from the shared definition.
- **Collinear donor covariates.**
  - In GSE263468, AD donors are older than controls (16 of 18 AD at or above the pool's age median, against 5 of 17 controls).
  - APOE ε4 has no control carrier in GSE243292 or GSE327289.
  - PMI in excGSE263468 exists for the 16 GSE284141 donors only.

## 5. What this means for B2–B5

- **Use the donor as the unit, and put batch and library design in the model.** v1's own error was ignoring design, and it inflated disease results.
- **Sex and APOE splits will not reshape the embedding.** APOE ε4 cannot be separated from disease in excGSE263468.
- **Pooling NeuN+ and All-nuclei material within a class** is not contradicted for expression. For composition it is.
- **Remove or flag before claims testing.** The GSE303823 DLB/PDD neuron cluster, the ependymal cluster, the one-donor clusters, and QC clusters whose AD association flips sign by study (ALL custom 4).
- **For B3.**
  - The inhibitory composition as a whole: Lamp5's share is higher in AD while Vip and Sst are lower (family-wise p ≈ 0.02–0.1 for Lamp5). Gain and relative sparing cannot be told apart from shares.
  - The astrocyte GFAP-high shift is weaker and should be adjusted for tissue (oligodendrocyte share).
  - In the ALL pool, the PMI split is a candidate axis (two studies, q 0.055; neighbour and cluster support in fable5.1 only).

## 6. Figures

- `fig1`: the v1 ranking, kept for the effect sizes. Its significance stars use the v1 null.
- `fig2`: before and after integration.
- `fig3_layout_<object>`: pictures only.
- `fig4_cluster_composition_<object>`.

No figure was redrawn for v2: the corrected tests are tables.

## 7. What was run, what was not, what is provisional

- **Run, v1.** Jobs as logged.
- **Run, v2.**
  - Step 08 (neighbour and cluster nulls with the design fixed): NEMO jobs 63973905–08; ClawBio locally, 999 permutations (199 for cNMI).
  - Step 09 (clusters 4 and 25, locally, 4,999 permutations).
  - Step 10 (tables).
  - Additive flag columns (01).
  - The corrected R² results are the reviewer's rerun (jobs 63973615–17), not rerun by me.
- **Not run.**
  - A donor-weighted R².
  - The ClawBio ALL object.
  - kBET, silhouette, gene-level variance partitioning.
- **Provisional.**
  - The cluster thresholds (tuned on these data).
  - The Lamp5 result, which is post hoc (family-wise p ≈ 0.02 within ALL custom, ≈ 0.1 across objects).
  - The neighbour statistics: in 12 of 30 donor-level tests only the mixing ratio exceeds its null. The combined p is the primary result; requiring both is shown beside it.

## 8. Reply to the review

**Version 3.** The follow-up accepts point 1 below (PMI) and withdraws its wording, and corrects its own GSE327289 control count. I accept its two corrections: the combined neighbour p replaces my both-statistics rule as the primary result (points 2 and 3 below are superseded), and the Lamp5 qualifications are in §2 and §5. I have no remaining disagreement.

Version 2's reply, kept for the record:

1. **PMI is not part of a single inseparable "GSE263468 axis" with AD and age.** Age and AD are collinear in GSE263468 (16/18 AD against 5/17 controls at or above the age median). PMI is not: 7/18 AD and 8/17 controls are above the PMI median. The PMI split's excess in the ALL objects is therefore at least partly separate from disease. PMI is recorded for GSE263468 and GSE284141 only, so it remains a two-study result.
2. **Sex in ALL custom.** The review reads the mixing q of 0.002 as sex segregating neighbourhoods. With the design held fixed the mixing ratio still exceeds its null (p 0.002), but the same-value enrichment the review recommends does not (p 0.14), and neither does R² (p 0.11). I report it as unresolved rather than established. I agree that v1's "structures no embedding" was too strong. [Superseded in v3: by the combined p (0.004) it is a local neighbourhood signal, not a variance axis.]
3. **The two neighbour statistics disagree in 12 of 30 donor-level tests**, always with the mixing ratio the one beyond its null (6 tests pass both, none passes enrichment alone). Within one covariate both are valid permutation statistics. I therefore require both, and treat R² as the primary test, as v1 pre-specified. The review's suggestion to use enrichment for comparing covariates is adopted. [Superseded in v3: requiring both was chosen after the disagreement was seen; the combined p is now primary.]
4. **GSE243292 chemistry.** I accept the 5′ caveat. The GEO record and the team's notes describe 3′ libraries, so 3′ v2 remains the most likely reading, and the flag is unaffected either way.
5. **The cluster rule.** I agree that the null result for AD, sex and APOE is the chance result. The rule was built to answer the brief's question, "can a metadata value define a cluster", which concerns near-exclusive states. The donor-level tests in §2 answer the weaker question.
6. **The two omitted AD associations.** I accept the omission and checked both with the design fixed. One (cluster 4) disappears and changes sign between studies. The other (cluster 25, Lamp5) holds in every study and under leave-one-study-out. It is now the main AD candidate of this report. [v3: with the family-wise and composition qualifications of §2.]
