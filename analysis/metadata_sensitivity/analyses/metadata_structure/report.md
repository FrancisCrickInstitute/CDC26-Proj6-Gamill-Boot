# B1 report: which metadata shape the pooled single-cell data

Agent B1 (Track B), 2026-11-13. Five pooled objects: the excGSE263468 pool from all three teams (custom, fable5.1, ClawBio) and the ALL pool from custom and fable5.1. The ClawBio ALL object did not exist when this ran (13:20 UTC) and is not covered. **Not blind:** everything here uses the teams' own embeddings, clusters and labels, made with knowledge of the design. Methods and sources: `methods.md`. Every number below is in `tables/`.

## 1. Ranking: how strongly each covariate structures the embedding

**Statistic.** Share of the embedding's variance explained by the covariate *within cell class* (cell-type-adjusted principal component regression, scIB definition, computed on the representation the team's neighbour graph and clusters were built on). Adjusting for class removes "the covariate changes the cell-type mix" (a NeuN sort moves nuclei in the embedding simply by selecting neurons) and keeps "the covariate moves nuclei of the same type".

**Null.** Restricted permutation (Winkler et al. 2015), 999 draws: donor-level covariates shuffled across donors *within study*; library-level covariates (chemistry, region, sort, which vary inside GSE263468 donors) across libraries *within donor*. The tested statistic is the variance the covariate explains inside study (or inside donor). A covariate that is constant within every study of a pool has no permutation: it is **not separable from study**, whatever its size.

Numbers are % of within-class variance (columns: excGSE263468 custom / fable5.1 / ClawBio; ALL custom / fable5.1). "Inside unit" gives observed vs mean of the null, and p.

| Rank | Covariate | Varies at | excGSE263468: cu / fa / cb | ALL: cu / fa | Inside its unit vs the restricted null | Reading |
|---|---|---|---|---|---|---|
| 1 | **Library / donor** | library / donor | 23.4 / 4.0 / 18.6 | 15.8 / 6.8 | (unit of replication) | The largest structure in every embedding. It is an upper bound for anything that varies between donors. Strength depends on integration: fable5.1's Harmony by sample leaves 4–7%, custom's Harmony by study-chemistry batch leaves 16–23%, ClawBio's scVI by library leaves 19% |
| 2 | Nuclear depth (log genes, log counts) | cell | 7.7–13.0 across objects | | effect size only | Per-nucleus quality, nearly as large as donor in fable5.1 |
| 3 | Within-study batch | library | 4.3 / 1.4 / 8.7 | 3.2 / 3.8 | exceeds null in EXC fable5.1 (p = 0.001) and both ALL objects (p ≤ 0.002, where "batch" includes GSE263468's chemistries); not in EXC custom (p = 1.0) or ClawBio (p = 0.32) | Real but small inside studies |
| 4 | **Study** (and region in detail, which follows it) | study | 4.1 / 1.3 / 8.3 | 2.4 / 3.1 | no null exists | Study remains after integration: 1.3% (fable5.1) to 8.3% (ClawBio). It was 16–24% before integration (`fig2`) |
| 5 | Mitochondrial fraction | cell | 4.9 / 1.5 / — | 3.0 / 1.3 | effect size only | ClawBio's object has no mitochondrial genes |
| 6 | **Condition, 4 levels** (AD, Control, Intermediate, non-AD dementia) | donor | 6.9 / 0.8 / 2.0 | 1.6 / 1.1 | exceeds null in EXC custom (5.3 vs 2.7%, p = 0.001), ClawBio (p = 0.037), ALL custom (p = 0.001), ALL fable5.1 (p = 0.003); not EXC fable5.1 (p = 0.20) | Mostly the non-AD dementias: GSE303823's DLB/PDD neurons form their own cluster (section 2), and GSE327289's tauopathy donors were all sequenced in one batch, so condition and batch cannot be separated there |
| 7 | Chemistry | study (exc); library (ALL) | 1.1 / 0.6 / 3.7 | 1.2 / 1.1 | excGSE263468: not separable from study. ALL, inside GSE263468 donors: 1.6 vs 0.6% (custom), 0.2 vs 0.1% (fable5.1), both p = 0.001 | Chemistry moves same-class nuclei of the same donor. Ten times more in custom than fable5.1 |
| 8 | Age (numeric) | donor | 1.2 / 0.2 / 4.3 | 0.8 / 0.5 | within null everywhere (p ≥ 0.21) | The 4.3% in ClawBio is study (age is recorded for two studies only) |
| 9 | Region (frontal / other) | study (exc); library (ALL) | 0.3 / 0.2 / 2.7 | 1.5 / 0.8 | excGSE263468: not separable from study. ALL, inside GSE263468 donors: 1.8 vs 0.7% (custom), 0.2 vs 0.1% (fable5.1), p = 0.001; neighbour mixing between a donor's BA9 and BA7/BA17 nuclei is 0.15 of chance in custom, 0.44 in fable5.1 | Region structures the embedding inside donors: biology (areal identity) or the region-chemistry design of GSE263468 |
| 10 | PMI (numeric) | donor | 2.1 / 0.1 / 1.3 | 0.5 / 0.3 | within null (p ≥ 0.08); the median split crosses p = 0.05 in four objects | In excGSE263468, PMI is recorded for the 16 GSE284141 donors only |
| 11 | **Sort** (NeuN+ / unsorted) | study (exc); library (ALL) | 0.3 / 0.2 / 2.3 | 1.1 / 1.1 | ALL, inside GSE263468 donors: 0.3 vs 1.0% (custom, p = 1.0), 0.1 vs 0.1% (fable5.1, p = 0.95); same-class nuclei of a donor's NeuN+ and All-nuclei libraries mix *more* than chance | **The sort changes which cells are captured, not how a captured cell of a given class sits in the embedding** |
| 12 | APOE ε4 | donor | 1.8 / 0.1 / 1.7 | 0.5 / 0.2 | within null (p ≥ 0.11) | |
| 13 | **AD vs Control** | donor | 1.3 / 0.1 / 1.1 | 1.0 / 0.1 | exceeds null in custom (EXC 2.7 vs 1.8%, p = 0.03, BH q = 0.09; ALL 2.0 vs 1.2%, p = 0.004, q = 0.009); not fable5.1 (p = 0.10, 0.40); ClawBio p = 0.058 | A small disease signal survives custom's lighter integration; fable5.1's integration leaves none at this scale |
| 14 | **Sex** | donor | 0.7 / 0.2 / 1.5 | 0.4 / 0.1 | within null in all five (p ≥ 0.18) | Sex does not structure any embedding, although all five HVG sets contain chrY genes (fable5.1 ALL's also XIST and five chrY protein-coding genes; `hvg_sex_genes.tsv`) |

Biology for scale: broad cell class explains 36% (ClawBio), 61–64% (custom), 72–80% (fable5.1) of total variance (`covariate_ranking.tsv`, row `cell_class (reference)`).

The neighbour-mixing and cluster statistics (`covariate_ranking.tsv`: `mixing_within_unit`, `cnmi_within_unit`, with their own nulls) agree with the ranking in order and direction. The cross-check with ClawBio PR #542's scIB re-implementation (cell-type-adjusted iLISI and BRAS on 30,000 nuclei; `pr542_cross_check.tsv`) orders the covariates the same way: donor least mixed (scaled CiLISI 0.06–0.10), then study (0.16–0.29), chemistry, region and sort, then condition (0.33–0.50), then sex and APOE (0.43–0.89). BRAS is compressed (0.67–0.96), as Rautenstrauch & Ohler describe.

![ranking](figures/fig1_covariate_ranking.png)

## 2. Clusters defined by one metadata value

**Rule.** A cluster (the team's resolution-1 Leiden clusters, 34–39 per object) is defined by a value when that value makes up **≥ 90%** of its nuclei (at most one nucleus in ten has another value), the share expected from the cluster's own cell classes is below 75% (otherwise the value is just what nuclei of that class carry in this pool), and the value is recorded for at least half its nuclei; or when one donor holds ≥ 90%, or two donors hold 90%. Each cluster gets one explanation, following the nesting of the design: donor first (everything about that donor follows), then study (everything constant within it follows), then design variables that vary between libraries, then donor-level covariates. Full table: `clusters_defined_by_metadata.tsv` (48 rows); clusters dominated by a value only because of their class make-up (T/NK nuclei come 92–97% from the vascular-sorted GSE327289, for example) are in `clusters_dominated_by_composition.tsv`.

**No cluster in any object is defined by AD, Control, sex, APOE, age or PMI across studies.** Every metadata-defined cluster is a donor, a study, or a design variable.

| What defines it | Clusters (object: cluster, nuclei, team label) | Other teams | Reading |
|---|---|---|---|
| **One donor** (or two) | EXC custom 28, 29, 30, 35, 36, 37 (oligodendrocytes, excitatory neurons, astrocytes, microglia of GSE284141 D04/D09/D12, GSE287652 AD4, GSE303823 DLB_8; 167–2,215 each); EXC fable5.1 3, 14, 36, 37 (96–702); ClawBio 27, 28 (astrocytes of GSE284141 D04 and GSE243292 D3, ~1,800 each); ALL custom 7 (GSE303823 DLB_2, 130), 34 and 35 (GSE263468 donor D137's L2/3 IT and Pvalb neurons, 3,659 together); ALL fable5.1 14, 23, 35 | None has a counterpart in another team (Jaccard ≤ 0.06 with the best match, where the donor makes up 1–21%) | **Artefact or one donor's own state; not a property of any group.** Team-specific: a residual donor effect of each embedding, most in custom (8 in excGSE263468, counting the ependymal one) and fewest in ClawBio (2). Several have a median gene count 2–3 times their class median |
| **One donor, a whole class**: ependymal nuclei, 81–82% from GSE303823 DLB_6 | EXC custom 33 (1,164), EXC fable5.1 35 (1,175), ALL custom 12, ALL fable5.1 20 | The same nuclei in all four (Jaccard 0.89–0.97). ClawBio dropped the DLB/PDD donors | **Dissection:** that tissue block included ventricle lining. Real cells, no group meaning. (The team's notes name DLB_4 as the source; DLB_4 has 281 nuclei in the deposit, so the label there is probably a sample-ID mismatch) |
| **One study, and inside it only the non-AD dementia donors**: GSE303823 DLB/PDD neurons | EXC custom 34 (8,803, labelled inhibitory neurons) and 24 (2,582); ALL custom 37 (8,803; 8,779 of them are the same nuclei as EXC custom 34, relabelled "Neuron, unresolved (study-specific)") and 30 (2,877); ALL fable5.1 22 (4,837, 95% GSE303823); EXC fable5.1 5 (11,569, 87% GSE303823, 86% non-AD dementia, just under the threshold) | custom 34 ↔ fable5.1 5, Jaccard 0.73. Not in ClawBio (donors excluded) | **Not separable from study × condition, most likely artefact.** Five or six DLB/PDD donors; median genes ~1.8 times the inhibitory class. The team's own notes already flag that GSE303823's DLB samples have almost no excitatory neurons and an implausible inhibitory share. Not AD-related; a filter on non-AD dementia removes it |
| **One study: entorhinal excitatory neurons of GSE287652** | EXC custom 27 (437), ClawBio 31 (1,052) and 34 (198), ALL custom 36 (421) | custom 27 ↔ ClawBio 31, Jaccard 0.40. fable5.1 merges them into a cortical excitatory cluster (7% GSE287652) | **Not separable from study.** Plausibly regional biology (entorhinal neurons differ from neocortical ones; the only other entorhinal study, GSE138852, has 656 neurons), but region, lab and cohort are all fixed within the study |
| **One study: GSE327289's sorted vascular/immune nuclei** | ALL custom 3 (SMC, 1,865) and 18 (PVM, 154); ALL fable5.1 31 (PVM, 2,671) and 21 ("Unresolved", 1,470); EXC custom 38 (149, doublet/ambient); ClawBio 33 (PVM, 229, 96% non-frontal) | custom 3 ↔ fable5.1 21, Jaccard 0.44; the PVM clusters overlap little (0.03–0.10) | **Not separable from study:** GSE327289 is the only sorted, temporal-cortex, vascular-enriched study. Its PVM and SMC are enriched by the sort, so a one-study cluster is expected |
| **Region inside GSE263468: primary visual cortex L2/3 IT neurons** | ALL custom 22 (24,533; 96% GSE263468; 21,600 from BA17; 20 donors make 90%) | fable5.1's best match (cluster 8) holds 29% of it (Jaccard 0.09): fable5.1 does not separate it | **Biology most likely (areal identity of upper-layer neurons), separable from study** because the same GSE263468 donors contributed BA9 too. Region and chemistry are partly crossed in that design, so a chemistry contribution cannot be excluded |
| **Region across studies: frontal L4 IT neurons** | ALL custom 28 (10,267; 92% frontal against 73% expected; 55 donors, 4 studies) | fable5.1 4 holds 92% of it (Jaccard 0.26; 74% frontal) | **Biology plausible** (subtype abundance by area). Region is not separable from study outside GSE263468 |
| **Chemistry (10x v3 vs v2) across studies: ClawBio's oligodendrocytes** | ClawBio 0 (35,720; 93% v3) and 2 (30,865; 99% v3); their v2 counterparts 1 and 4 (64,669 together; 72–77% v2, GSE243292-heavy) | custom and fable5.1 do not split oligodendrocytes this way (best matches Jaccard 0.18–0.25, 57–77% v3) | **Technical most likely:** the split follows the v2/v3 line across three v3 studies and two v2 studies. Formally chemistry is study-level in this pool. ClawBio alone embeds on the 9,614 genes all six studies share |
| **Chemistry: small 10x-v3-only neuronal or oligodendrocyte clusters** | EXC fable5.1 8 (1,301), ALL fable5.1 32 (1,113); both GSE287652-led, 4–6 donors | Weak matches | Technical or GSE287652-specific; not separable from study |
| **QC classes** | ALL custom 5 (doublet astro-oligo, 3,450; doublet score high); EXC custom 4 (doublet/ambient, 13,861; 94% of nuclei with a recorded PMI are below the median, which in this pool means GSE284141's short-PMI donors) | | **Artefact** (the team already labelled them doublet / ambient) |

**Donor-level association, which is not the same as definition.** No cluster is defined by AD, but one AD shift is consistent across two teams. In excGSE263468, custom and fable5.1 both split astrocytes into a protoplasmic (SLC1A2/GPC5) cluster and a GFAP-high cluster (custom 7/8 ↔ fable5.1 10/11, Jaccard 0.73 and 0.42). AD donors have a larger share of their astrocytes in the GFAP-high cluster: +23 percentage points in custom (p = 0.02, q = 0.19) and +13 in fable5.1 (p = 0.003, q = 0.047). These are per-donor proportions, compared within study across 46–54 donors from five studies, with labels permuted within study (`cluster_donor_level_tests_all.tsv`). ClawBio keeps one astrocyte cluster. This is candidate biology (reactive astrocytes in AD) and a composition question for B3. No cluster shows a sex association at q < 0.15.

![composition](figures/fig4_cluster_composition_EXC_custom.png)

## 3. Where the three teams agree and disagree

**They agree on:**
- **Cell types.** On shared nuclei, broad class agreement is 96.5–99.3% (`cross_team_agreement.tsv`).
- **The order of the ranking.** Donor > nuclear depth > batch and study > condition > the remaining donor covariates.
- **What does not structure the data.** Sex, age and APOE structure no embedding beyond the donor null. The NeuN sort does not move same-class nuclei within donors (both ALL objects).
- **Two artefact clusters.** The one-donor ependymal cluster and, where the donors are kept, the GSE303823 DLB/PDD neuron cluster.

**They disagree on:**
- **How much donor and study remain.** Within-class donor variance is 4.0% in fable5.1 against 18.6% (ClawBio) and 23.4% (custom) in excGSE263468; study is 1.3% against 4.1% and 8.3%. fable5.1 integrated by sample, custom by eight study-chemistry batches, ClawBio by library with scVI on a 9,614-gene intersection. Every other difference below follows from this.
- **Whether disease structures the embedding.** AD vs Control exceeds the donor null in custom (both pools) and not in fable5.1. ClawBio is borderline (p = 0.058). The lighter the integration, the more disease (and donor) signal remains. Which of the two is right cannot be decided from the embedding alone.
- **Which clusters exist.** Resolution-1 clusterings agree only moderately (ARI 0.49–0.56, NMI 0.77–0.78). The clusters that carry metadata are the ones that differ:
  - donor-specific clusters are each team's own;
  - ClawBio alone splits oligodendrocytes by chemistry;
  - custom and fable5.1 alone split astrocytes into GFAP-high and protoplasmic;
  - fable5.1 alone absorbs GSE287652's entorhinal neurons and GSE263468's BA17 L2/3 neurons into shared clusters.
- **Region and chemistry inside GSE263468 donors.** Significant in both ALL objects, but about ten times larger in custom (1.6–2.4% of within-class variance; BA9 and BA7/BA17 nuclei of the same donor mix at 15% of chance) than in fable5.1 (0.2%).

## 4. Inventory facts the other agents need (from step 1)

- `metadata_inventory.tsv`, `donor_flags.tsv`, `library_flags.tsv`, `flag_donor_counts.tsv`, `object_keys.tsv` are in `tables/` here and on NEMO; `README.md` describes them.
- **GSE243292 is 10x v2.** It is stated nowhere, but all its barcodes are in the v2 whitelist.
- **GSE243292 is male-only** by chrY detection (36–55% of nuclei in every library). Its deposit has no XIST counts at all.
- **GSE138852's six pooled libraries are each single-sex** (4 male, 2 female), matching the paper's table. They now carry a sex flag.
- **Condition is confounded with sequencing batch inside GSE327289.** All tauopathy donors were sequenced in the "Tauopathy" batch and all AD donors in "AD Progression"; controls are in both. AD vs Control is clean there; the non-AD dementia contrast is not.
- **The condition field is `ad_path_stage`.** That is its name in the custom team's tables; the context file's `ad_pathology_stage` is fable5.1's field, with different values. Twenty-one GSE327289 tauopathy donors have `ad_path_stage` Low or Intermediate; they are counted as non-AD dementia, not as controls.
- **Thin covariates in excGSE263468.** PMI is recorded only for GSE284141 (16 donors), so the excGSE263468 PMI split cannot test anything across studies. APOE is recorded for GSE243292 and part of GSE327289 only. Two other splits leave fewer than three donors of a condition in a group: APOE ε4 carriers have no controls, and PMI ≥ median has one control (`flag_donor_counts.tsv`).

## 5. What this means for B2–B5

- **The unit is the donor, and it is the biggest structure.** Any cluster-level or cell-level comparison that does not aggregate by donor will see donor effects first.
- **Sex and APOE splits will not change the embedding.** Whether they change the findings is B2's and B3's question, not a cluster artefact.
- **Pooling NeuN+ and All-nuclei material.** Within a class, the two fractions sit together in the embedding (both teams). For expression, pooling them within class is not contradicted here; for composition it is (the sort changes the mix).
- **Remove or flag before claims testing.** The GSE303823 DLB/PDD neuron cluster, the ependymal cluster and the one-donor clusters listed above. For the ALL pool, region inside GSE263468 (BA17 neurons) is a real axis of variation.

## 6. Figures

- `fig1_covariate_ranking.png`: the ranking (three statistics × five objects).
- `fig2_integration_effect.png`: within-class variance explained by study, donor, chemistry, region, sort, condition, sex and age, before integration (unintegrated PCA) and after (each integrated embedding).
- `fig3_layout_<object>.png`: the teams' UMAP (ALL custom has none; its PHATE is shown) coloured by class, cluster, study, chemistry, region, sort, condition, sex, age split and mitochondrial %. 60,000 random nuclei per object. These are pictures; the measurements are in fig1 and the tables.
- `fig4_cluster_composition_<object>.png`: each cluster's study, condition, sex, chemistry and region make-up, with the number of donors making up 90% of it.

## 7. What was run, what was not, what is provisional

- **Run.** All analysis code ran as Slurm jobs through the project launcher (jobs 63971497–63971504, 63973259–63973262, 63973291, 63973313, 63973348–63973351; `actions_reasons_log.txt`). The inventory, the summary tables and the figures were computed on the Mac from the extracted `obs` and step-02 results. Everything is copied to the NEMO folder.
- **Not run.**
  - The ClawBio ALL object (absent).
  - kBET, silhouette by covariate and gene-level variance partitioning (reasons in `methods.md`).
  - Any re-embedding or re-clustering (B4's job).
- **Provisional.**
  - The 90% / 75% thresholds (`clusters_defined_by_metadata.tsv` lists the share and the expectation, so other thresholds can be read off).
  - The QC flag on clusters: it compares with the pool median of the class, and depth differs between studies.
  - Twelve to fourteen covariates were tested per object; q-values (BH within object) are in `covariate_ranking.tsv`.
  - The broad classes are the teams' own labels, made from the same clusters.
