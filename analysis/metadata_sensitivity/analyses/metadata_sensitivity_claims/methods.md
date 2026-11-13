# B5 methods: do the published claims hold when the data are filtered by a metadata flag?

Written 2026-11-13 by the B5 agent for Mrinal Joshi. Sections 1 to 6 were written, and the analysis code
(`scripts/04_test_claims.R`) fixed, **before any flag half or random subset was tested**; the full-data and
per-donor cell counts had been seen (they decided which claims could be placed at all, section 2). Section 7
records what was changed afterwards, and why.

These analyses are **not blind**: they use the authors' own cell labels and the authors' own claims, by design.

## 1. The claims and the verdicts

The 59 claims are the teammate's registry (`analysis/claims_validation_nobig/claims.csv`, branch
`jay/claims-reproducibility-20261113`), unchanged. Each names a gene, a cell type or subtype, a direction, a
comparison, a significance threshold (`alpha`) and a minimum absolute log fold change (`min_abs_logfc`). No claim
has a `sex_subset`, so none is sex-specific and none had to be tested in a stated subset first.

Verdicts follow the team's skill `ad-sc-claim-reproducer` (branch `claims-test`, `scripts/score_claims.py`) and the
registry's `VALIDATION_CONTRACT.md`:

| Verdict | Definition used here |
|---|---|
| reproduced | estimated log2 fold change in the claimed direction, p below the claim's `alpha` and abs(log2FC) above its `min_abs_logfc` |
| direction only | claimed direction, threshold not met |
| contradicted | opposite direction, threshold met |
| not reproduced | opposite direction, threshold not met |
| untestable | the gene, the cells, the comparison or enough donors are not available; the reason is recorded |

p is the Benjamini-Hochberg adjusted p over all genes tested in that analysis, except where the registry's criterion
is nominal: the six Chia 2025 claims (the article's stated criterion, P < 0.05) and Rodriguez-Rodriguez 2025 C03
(RELN in inhibitory neurons, nominal P = 0.035 in the paper).

## 2. Placing each claim in the data

Each claim is tested **within its own study**, on the per-study prepared objects
(`results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`, raw integer counts in `X`, every deposited
nucleus), using only the **authors' own per-cell labels**. No subtype is inferred from marker genes. The full table,
with a reason for every claim, is `tables/claim_mapping.tsv`.

| Study (paper) | Claims | Cells | Comparison |
|---|---|---|---|
| GSE243292 (Nguyen 2020) | 11 | the authors' microglial states (`microglia_subpopulations` in the deposited `GSE243292_Microglia_GEO.h5ad`), joined by exact cell ID (3,982 of 3,982) | ARM, Motile or Dystrophic against Homeostatic, within donors |
| GSE303823 (Chia 2025) | 6 | sidecar `cell.type` Microglia / Oligodendrocyte | AD, DLB or PDD against Control |
| GSE284141 (Farrell 2025) | 5 | **adaptation**: the authors deposited no cell-type labels, only their clusters (`seurat_clusters`, cells in their object). Each cluster was named by the majority broad class of our Pan-human Azimuth labels if that class held at least 70% of the cluster (floor fixed before looking). Astrocytes = clusters 4, 11, 22, 28; microglia = cluster 10. No endothelial or pericyte cluster reached 70% (61%, 62%), so C01 and C02 are untestable | DSAD against EOAD; DSAD against Control |
| GSE327289 (Estrella 2026) | 14 | sidecar `CellTypeFinalAll` Capillary EC | AD against Control |
| GSE138852 (Grubman 2019) | 12 | sidecar `oupSample.cellType` endo / mg; unit = pooled library of two donors | AD against Control |
| GSE287652 (Rodriguez-Rodriguez 2025) | 11 | the authors' deposited subset objects: membership gives the major class (Oligo, Inh, Exc), each subset's `seurat_clusters` gives `<Type>_s<k>` (Astro_s2, Inh_s0, Inh_s1); joined by exact cell ID (23,546 of 23,546) | ADN2 to ADN5 (AD2b, AD3b, AD4, AD5) against C1 to C4; C5 and AD1 excluded, as in the paper |

Untestable by mapping (before any test): Grubman C11 (C3 in a2: a2 is an AD-only subcluster, 213 of 219 nuclei from
one AD library, so AD against control within a2 cannot be formed), Grubman C12 (OPC subpopulation left unmapped by the
registry), Farrell C01 and C02 (no cluster could be named endothelial or pericyte).

The Farrell adaptation answers a broader question than the paper's (a class, not the paper's subtype, and labels
that are not the authors'). Its verdicts are reported, and counted, separately from the claims tested on the
authors' own labels.

## 3. One fixed test per claim type

Pseudobulk: raw counts summed per donor and cell group (GSE138852: per pooled library). A donor enters a comparison
only with **at least 10 nuclei** in the group (for paired claims, in both states). A comparison is testable only with
**at least 3 donors per group** (paired: 3 donors with both states), in the full data and in any half (the context
file's rule).

- **Condition claims** (disease against control, 46 claims): edgeR quasi-likelihood negative-binomial GLM,
  design `~ condition`, TMM normalisation, `glmQLFit(robust = TRUE)`, QL F-test of the condition coefficient.
- **Subtype-against-reference claims** (Nguyen, 11 claims): paired donor pseudobulk, design `~ donor + state`, same
  edgeR QL test of the state coefficient. Both states come from the same donors, so donor effects cancel.

Genes tested: `filterByExpr` on the donors of that analysis, plus the claim genes whenever they have at least 10
counts in total (so a claim gene is not dropped by a filter that changes with the subset). Duplicate symbols summed.
No covariates; no batch terms. edgeR 4.10.7, limma 3.68.5, R 4.6.0 (Bioconductor 3.23 container), installed into
`env/Rlib` in this folder.

Why this method: pseudobulk with a negative-binomial model treats the donor as the unit of replication, which
cell-level tests do not (Squair et al. 2021; Murphy, Fancy and Skene 2023, which re-analysed the first AD snRNA-seq
dataset with pseudobulk edgeR and found far fewer DEGs). edgeR and DESeq2 are the recommended tools at low replicate
numbers (Schurch et al. 2016).

### Where this differs from each paper

| Paper | Paper's method | Difference here |
|---|---|---|
| Nguyen 2020 | cell-level Wilcoxon, BH, scanpy | donor-paired pseudobulk; cells are no longer replicates |
| Chia 2025 | MAST and DESeq2 (article: donor pseudobulk DESeq2 with sex; code differs) | edgeR QL, no sex covariate |
| Farrell 2025 | Seurat SCT Wilcoxon on subtypes | pseudobulk edgeR on a broad class; labels not the authors' |
| Estrella 2026 | Seurat MAST, donor as latent variable, abs(avg log2FC) > 0.25, BH | pseudobulk edgeR; same thresholds |
| Grubman 2019 | cell-level edgeR QLF | library-level pseudobulk edgeR QL; 3 against 3 libraries |
| Rodriguez-Rodriguez 2025 | donor pseudobulk DESeq2 | edgeR QL instead of DESeq2 |

## 4. Flags and halves

Flags are the context file's, with each donor's value taken from B1's
`analyses/metadata_structure/tables/donor_flags.tsv` (copied to `tables/donors.tsv`): `sex` (recorded, or inferred
from XIST/chrY by the custom team where unrecorded: all of GSE243292 and GSE287652), `apoe4` (carrier / none),
`age` and `pmi` (at or above / below the median donor of the excGSE263468 pool: 72 years, 26.5 hours, from B1's
`flag_medians.json`), `chemistry`, `region`, `sort`. `study` (leave one study out) does not apply: every claim is tested
inside its own study.

Within one study, `chemistry`, `region` and `sort` never vary, so they cannot split any study's donors: filtering on
them keeps or drops a whole study, and the claim is then tested exactly as in the full data or not at all. They are
reported, not tested.

A half is **assessable** when it holds at least 3 donors of each compared group (paired claims: at least 3 donors).
Every claim is tested in every assessable half with the same method as in the full data.

## 5. Separating a flag's effect from the loss of donors

**Matched random subsets.** For each claim and assessable half with `a` case and `b` control donors, the same test
is run on 200 random subsets of `a` case and `b` control donors drawn from all of the claim's donors without regard
to the flag (all subsets are enumerated when there are 200 or fewer). Reported: the share of random subsets in which
the claim is reproduced, the share in the claimed direction, and `random_p_lower`, the share of random subsets whose
evidence for the claim is as weak as the half's or weaker (evidence = -log10 p signed by agreement with the claimed
direction). A half that fails while most matched random subsets succeed has lost more than its donors (subsampling
replicates to gauge power as in Schurch et al. 2016). Seed 20261113.

**Interaction.** For each claim and each flag with two values among the claim's donors, a model of all those donors
tests whether the effect differs between the halves: condition claims `~ flag + condition + flag:condition`, paired
claims `~ donor + state + state:flag`, edgeR QL F-test of the interaction term for the claim's gene. The estimate is
the difference in log2 fold change (second level minus first). Computed when every flag-by-group cell has at least
one donor and at least 2 residual degrees of freedom remain; marked **weak** when any cell has fewer than 3 donors.
Testing the difference directly, rather than comparing significance in two halves, follows Gelman and Stern (2006),
the subgroup-analysis guidance of Wang et al. (2007) and Garcia-Sifuentes and Maney (2021), who found that sex-specific
effects are mostly claimed without an interaction test. Interaction p-values are nominal; a BH adjustment over all
claim-by-flag interaction tests is reported beside them.

## 6. Pre-registered summary categories (per claim and flag)

Only for claims **reproduced in the full data**, and only over assessable halves:

- **holds in every assessable half**: reproduced in each assessable half of that flag;
- **lost in a half, explained by donor loss**: not reproduced in a half, and `random_p_lower` >= 0.05 (matched random
  subsets fail as often);
- **depends on the flag (evidence)**: not reproduced in a half, `random_p_lower` < 0.05 and interaction p < 0.05;
- **depends on the flag (suggestive)**: not reproduced in a half and `random_p_lower` < 0.05, but the interaction is
  not significant or not estimable.

Claims not reproduced in the full data are reported with their half verdicts, but not placed in these categories.
A claim "holds in every assessable half" overall when it does so for every flag with an assessable half; claims with
no assessable half are reported as such, not as holding.

## 7. Changes after the pre-registration

Recorded here as they happen; none changes a verdict rule.

- Nguyen: after the per-donor cell counts were seen, the 10-nucleus floor left fewer than 3 donors with both states
  (the Homeostatic state has 229 nuclei, 173 of them in one donor), so all 11 Nguyen claims are untestable under the
  fixed rule. A **post hoc, exploratory** run of the same paired test with a 3-nucleus floor is reported separately
  (`*_explore_min3` tables) and is not counted in any verdict total.
- After the run (reporting only, no verdict or category affected): `random_p_upper`, the share of matched random
  subsets whose evidence is as strong as the half's or stronger, was added from the stored draws as a descriptive
  twin of `random_p_lower`; the BH adjustment of interactions is over the 51 claim-by-flag interaction tests that were
  estimable in the primary run (the exploratory Nguyen interactions are not included).
- Because none of the 9 claims reproduced in the full data has an assessable half, the section-6 categories are all
  empty. The report therefore also describes, as stated there, the half verdicts and direction of the 32 claims that
  are direction-only in the full data; that description is not a pre-registered category.

## References (read for this work)

- Gelman A, Stern H (2006). The difference between "significant" and "not significant" is not itself statistically
  significant. *The American Statistician* 60:328-331. Used for: compare the halves by testing their difference.
- Wang R, Lagakos SW, Ware JH, Hunter DJ, Drazen JM (2007). Statistics in medicine: reporting of subgroup analyses
  in clinical trials. *NEJM* 357:2189-2194. Used for: heterogeneity across subgroups is assessed by an interaction
  test; count how many nominal interactions chance alone would give.
- Garcia-Sifuentes Y, Maney DL (2021). Reporting and misreporting of sex differences in the biological sciences.
  *eLife* 10:e70817. Used for: sex-specific effects claimed without an interaction test are over-reported.
- Squair JW et al. (2021). Confronting false discoveries in single-cell differential expression. *Nat Commun*
  12:5692. Used for: donor-level pseudobulk rather than cell-level tests.
- Murphy AE, Fancy NN, Skene NG (2023). Avoiding false discoveries in single-cell RNA-seq by revisiting the first
  Alzheimer's disease dataset. *eLife* 12:RP90214. Used for: pseudobulk edgeR (sum aggregation) in AD snRNA-seq.
- Schurch NJ et al. (2016). How many biological replicates are needed in an RNA-seq experiment and which
  differential expression tool should you use? *RNA* 22:839-851. Used for: subsampling replicates shows how much
  significance is lost with fewer replicates; edgeR/DESeq2 at low replicate numbers.

## 8. Version 2 (about 13:45 to 14:05 UTC): changes after the independent review

The review is `analyses/review/B5_claims_review.md`. Every change is logged in `actions_reasons_log.txt`. v1 is in
`superseded/v1_2026-11-13T1323/`.

**Primary analysis.** The registry's rule (section 1) stays primary. Sections 3 to 6 are unchanged, except:

- **Mapping.** Grubman C11 (C3) and C12 (APOE) are tested as adaptations on the authors' broad astrocyte and OPC
  classes. The five Farrell claims use the registry's label column (fable5.1 `cell_type_coarse`): Endothelial, Mural cell
  (the registry's "Pericyte" is absent from that column), Astrocyte, Microglia/PVM. These cells are joined to the
  prepared object by cell ID (137,182 of 137,182).
- **Interactions.** An interaction with a flag-by-group cell under 3 donors is still estimated but marked not
  assessable. BH runs only over the assessable interactions. For each one, an approximate standard error
  (abs(estimate) / z of its two-sided p) and the 80%-power minimum detectable difference (2.80 x SE) are reported.
- **Flags.** B1's 13:19 `donor_flags.tsv` gives the GSE138852 pooled libraries a sex, and it is used.

**Sensitivity analyses.** All were chosen after the results and the review were seen; none changes the primary verdicts.

- **S1, claim-level rule.** The claim gene's one-sided p in the claimed direction (p/2 when the estimate has the
  claimed sign, else 1 - p/2), BH across all tested claims of the analysis. Reproduced when q is below the claim's alpha
  and abs(log2FC) is above its floor. Contradicted needs the same in the opposite direction. A half-level verdict is not
  defined under this rule, because the correction set changes with every subset.
- **S2, Chia with sex.** edgeR quasi-likelihood with design `~ sex + condition`.
- **S3, Rodriguez-Rodriguez with DESeq2.** DESeq2 1.52.0, Wald test, `~ condition`, on genes with at least 10 counts.
- **S4, Estrella with one library per donor.** The five control "...MG" libraries are dropped. The full data, halves,
  random subsets and interactions are rerun.
- **S5, 2-nucleus floor.** Applied to every unit where the 10-nucleus floor binds: Nguyen, and Grubman endothelial.
  This replaces v1's 3-nucleus Nguyen exploratory run. It is one floor rule rather than one per study.
- **Counts.** Each scenario replaces only the affected claims' estimates, then rescores every claim under both rules.

## 9. Version 3 (about 14:10 to 14:15 UTC): sensitivity S6, chosen after the reviewer's follow-up

**Why.** B3 found medium-spiny-neuron-like (striatal) nuclei in 10 of the 12 DLB/PDD donors of GSE303823, and none in
its AD or control donors. Every donor is recorded as prefrontal cortex. The source is B3's
`tables/gse303823_neuron_check.tsv`, source `cus_exc`, giving each donor's fraction of nuclei in the custom team's
"MSN-like" state.

**The two variants.** Both use the primary edgeR quasi-likelihood test and the registry rule, and both were scored
under both rules as in section 8.

- **S6a.** Design `~ striatal fraction + condition`, on all donors of each DLB or PDD comparison.
- **S6b.** Design `~ condition`, keeping only DLB/PDD donors with a striatal fraction under 0.20 (the reviewer's cut).
  The 3-donor rule applies, so DLB, with only 2 such donors, is untestable.

**Scope.** C01 and C02 (AD against control) are unaffected: every AD and control donor has a fraction of 0.

**Effect on the primary.** The primary is unchanged. C03-C06 carry a qualification in the mapping and in every table.
