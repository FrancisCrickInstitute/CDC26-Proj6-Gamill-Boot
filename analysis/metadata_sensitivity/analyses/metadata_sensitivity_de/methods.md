# B2 methods: sensitivity of cell-type differential expression to metadata

Agent B2, 2026-11-13, for Mrinal Joshi. The question, in his words: filter by a metadata flag, for example sex, and see "whether or not we can recapitulate the findings of the data set just on one filtered set". Does a piece of metadata change the outcome?

**Not blind.** The cell-type labels are the custom team's, made by a pipeline that saw the study, sort and diagnosis metadata. Nothing here is a blind result in the sense of the sort-audit spec.

**Scope change during the work.** At about 12:20 UTC the orchestrator moved the 59 published claims to a new agent, B5. This document and `report.md` cover cell-type differential expression and its sensitivity to the flags only. B2's pseudobulk matrices are documented for B5 in `PSEUDOBULK_README.md`.

**Version 2.1 (16:05 UTC): version 2 (15:40) with the four corrections of the reviewer's follow-up, none of which changes a verdict. Version 2 was written after an independent statistical review** (`analyses/review/B2_de_review.md`). The version-1 rule in section 6 was written before any result of the sensitivity runs was seen (drafted while the first test job was queued, 13:10 UTC). Version 2 (section 6b) was written after the results and the review had been seen, so it is a corrected rule, not a pre-registered one. Version 1 of this file, the report and the tables is in `superseded/v1_interim_1450/`.

## 1. Data

| | excGSE263468 (primary) | ALL (second) |
|---|---|---|
| Object (custom team) | `skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad` | `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` |
| Studies | GSE138852, GSE243292, GSE284141, GSE287652, GSE303823, GSE327289 | the six plus GSE263468 |
| Nuclei in the object / used | 401,767 / 384,354 (`qc_recommended_keep`, mapped class) | 831,505 / 778,005 (not a predicted doublet, mapped class) |
| Counts | `layers/counts`, raw integer UMI counts (checked), read in 20,000-row chunks with h5py | same |

Cell types: the custom team's `cell_type`, mapped onto the thirteen common names of the team's `cell_type_names.json` (branch `evals-technical`) through its spelling table, with explicit overrides for labels the table does not spell (listed in `PSEUDOBULK_README.md`). QC labels, doublet labels and unresolved neurons are left out. Eleven classes are present in the excGSE263468 pool and twelve in ALL (smooth muscle cells separate); ependymal cells have no AD or control donor with ten nuclei and are not tested.

**GSE327289 is restricted to its shared sequencing batch.** All 16 AD donors were sequenced in the AD-progression batch. All 7 control donors have a library in that batch, and 5 of them also have one in the tauopathy batch (B1; orchestrator, 14:10 UTC). Batch cannot be a covariate there without absorbing AD, so the 5 tauopathy-batch control libraries are left out (`ref/exclude_gse327289_tauopathy_batch_controls.txt`); no donor is lost. Runs before 14:10 summed both libraries of those controls. They are kept as "unrestricted" (`tables/*_unrestricted.tsv`) to show what the restriction changed.

Donors, condition and flags: B1's `donor_flags.tsv` and `library_flags.tsv` (`analyses/metadata_structure/tables/`, copied with checksums to `ref/b1/`). Condition is the shared definition, taken only from B1's table and never from an object's own field (the field names differ: `ad_path_stage` in the custom ALL object, `ad_stage` in its excGSE263468 object, `disease_group` in fable5.1's): AD = `ad_path_stage` High; Control = Low; Intermediate and non-AD dementias are left out of the contrast. GSE138852's two-donor libraries are the unit there. The flags and their levels are B1's: sex (female, male; recorded, else inferred from XIST/chrY by the custom team; GSE138852's pooled libraries from XIST/chrY detection, each single-sex, per B1's 13:18 tables; GSE243292 male-only from chrY alone), APOE ε4 (carrier, none; where recorded), age and PMI (at or above the pool's median donor value, below), chemistry (10x v3, other), region (frontal, other), sort (sorted, unsorted), and study (each left out in turn).

## 2. Pseudobulk

Sum of raw counts of all nuclei per sample (library) and class (`scripts/01_pseudobulk.py`), then per donor (sum of the donor's samples) in the analysis (`scripts/04_de_sensitivity.R`). A donor enters a class's analysis if it has at least 10 nuclei of that class (the threshold used by Crowell et al. 2020 in their brain example). For the library flags of the ALL pool (chemistry, region, sort vary between the samples of one GSE263468 donor), the unit is donor × flag level: the sum of a donor's samples at that level.

Why pseudobulk by donor: cells from one donor are not independent replicates; methods that treat them so produce false discoveries in the absence of biological differences (Squair et al. 2021), and pseudobulk methods give the best balance of type-1 and type-2 error in the comparison of Murphy and Skene (2022) and performed among the best, and fastest, in Crowell et al. (2020).

## 3. Differential expression model

limma-voom on TMM-normalised pseudobulk counts, empirical Bayes with `robust = TRUE` (limma 3.68.5, edgeR 4.10.7, R 4.6.0, Bioconductor 3.23):

- **Full data, per class:** `~ study + condition` over every AD and control donor of the studies that hold both conditions in that class (a study with only one condition carries no information on the AD effect once study is in the model; GSE287652 has no AD donor and is therefore out). Coefficient: AD minus control, log2.
- **Genes:** `filterByExpr` on the full data with condition as group, then fixed for every subset and resample of that class, so that all comparisons are over the same genes. Duplicate symbols are summed.
- **Genes missing from a study:** the pools are outer joins of genes, so a gene absent from a study's matrix appears as zeros there. Where a study has no count of a gene in the units of a fit, those observations are set to missing for that gene. Zeros would otherwise pull the AD effect towards zero and deflate the residual variance.
- **Robustness of the full fit:** edgeR quasi-likelihood (`glmQLFit`, robust) on the same counts and design; log fold changes and FDR < 0.05 sets compared.

**Study as a covariate, not meta-analysis.** Several studies have very few donors of one condition in a class (GSE138852: three AD and three control libraries; GSE243292: two controls), so study-by-study fits would have unstable variances and could not be fitted at all in most subsets. A pooled model with a study term estimates the AD effect from within-study contrasts only and shares the variance information across studies through limma's empirical Bayes step. Nguyen et al. (2023) found in their benchmark that modelling batch as a covariate improved differential expression when batch effects are large, and that meta-analysis methods did not improve on the uncorrected analysis. Their setting differs from ours (both conditions inside every batch; cell-level as well as pseudobulk methods; batches were patients), so this supports the choice rather than settling it. Study-to-study heterogeneity of the AD effect is tested directly (section 5, flag "study").

## 4. Replication of the full-data findings by a subset

For a subset (one level of a flag, or all but one study), the same model is fitted on its donors only, and compared with the full fit over the reference genes: the genes at FDR < 0.05 in the full fit, or, where fewer than 20 genes reach it, the 100 genes with the smallest full-data P values (recorded per class). Metrics:

- **r**: Pearson correlation of log fold changes, subset against full (primary metric); Spearman's ρ beside it.
- **sign agreement**: fraction of reference genes with the same sign.
- **π1**: 1 − π0 of the subset's P values over the reference genes, with Storey's estimator at λ = 0.5 (Storey and Tibshirani 2003): the estimated fraction of reference genes with a non-null effect in the subset.
- **replication rate**: fraction of reference genes with subset P < 0.05 and the same sign.
- **Jaccard index** of the FDR < 0.05 gene sets (subset, full).

**Calibration against random subsets.** A subset with fewer donors finds fewer genes whatever the metadata, and it is also part of the full data. Both effects are the same for a random subset of the same size, so each metric is compared with its distribution over random subsets:

- **Size-matched null (primary, as specified in the brief):** 100 random draws of the subset's number of AD and of control donors from all donors of the class's analysis set; same model, same metrics.
- **Study-matched null (secondary):** the flag's labels permuted 100 times within study × condition (for library flags of the ALL pool: the two levels swapped at random within each donor that has both, and permuted within study × condition among the others). This keeps the number of donors of each condition from each study in each half, so it isolates the flag from study composition. Where a flag does not vary inside any study, this null has no variation, and the flag is not separable.

One-sided empirical P = (1 + number of draws with a metric at or below the observed) / (1 + number of draws). The interval reported for a Jaccard index is the 2.5 to 97.5 percentile range of the random draws of the same size, that is, the spread expected from resampling donors.

The two halves of a flag are also compared with each other (correlation and sign agreement of log fold changes over the reference genes). The halves share no donor, so this is an independent replication; its null is the study-matched permutation.

## 5. The direct test: flag × condition interaction

A difference in significance between two subsets is not itself a significant difference (Gelman and Stern 2006; Nieuwenhuis et al. 2011). Whether the AD effect differs between the levels of a flag is therefore tested directly, in one model of all donors with a known flag value:

`~ 0 + study + study:AD + flag + flag:AD`

The AD effect is allowed to differ between studies (`study:AD`), so `flag:AD` is estimated only from flag differences *within* studies. If `flag:AD` is not estimable (the flag is constant within every study that holds both conditions, or within a study it varies in one condition only), the flag is **not separable** from study, and no effect is reported for it. For the library flags of the ALL pool, where a donor contributes one unit per flag level, see the paired test below. (`duplicateCorrelation`, the most widely used approach for repeated measures according to Hoffman and Roussos 2021, was tried first and dropped; see below.)

Summaries: genes with `flag:AD` FDR < 0.05 (and < 0.1); π1 of the interaction P values over all genes and over the reference genes. Calibration: the study-matched permutation above (100 permutations), giving one-sided permutation P values for the number of FDR < 0.05 interaction genes and for π1 over the reference genes.

For the study flag, the interaction is study *s* against the rest, `~ study + AD + (study = s):AD`, a test of heterogeneity of the AD effect. Study labels cannot be permuted within study, so it has no permutation null. **Added after the first excGSE263468 results (14:02 UTC; the 107-gene microglia × GSE327289 count had been on disk since 13:52 and was the reason), because the relabelling nulls of the other flags showed that limma's nominal interaction counts are not reliable here. Its P values are therefore post hoc:** a pseudo-study null (`scripts/06_study_null.R`). With study *s* left out, 100 random groups of *s*'s numbers of AD and control donors are drawn from the other studies, and `pseudo:AD` is tested in `~ study + pseudo + AD + pseudo:AD`. The count of FDR < 0.05 genes for the real study is compared with this distribution. The verdict rule for study (section 6) is unchanged; the calibration is reported beside it.

**Library flags that vary inside donors (ALL pool: chemistry, region, sort in GSE263468).** The interaction is tested on within-donor differences. For each donor with units at both levels, d = log-CPM(level A) − log-CPM(level B) (voom on those units, design donor + level; weight 1/(1/w_A + 1/w_B)). d is regressed on AD (and study, were there several), and the AD coefficient is the flag × AD interaction. Under no interaction, d has the same mean in AD and control donors, so the AD labels of these donors are exchangeable within study; the permutation null permutes them. Donors with one level only do not enter this test. At least 3 AD and 3 control donors with both levels are needed. (A first version used `duplicateCorrelation` on all units and reused the observed correlation in the permutations. Swapping labels inside donors breaks that model and made the null far too wide, with up to 1,878 genes at the 95th percentile. It was replaced before any verdict was computed; its interaction counts had been seen in the job logs (for example 3,205 and 1,287 genes for chemistry), and their absurd permutation nulls were the reason. See the log.)

## 6. Verdict per flag and class, version 1 (fixed before results; superseded by 6b)

1. **Not assessable**: fewer than 3 AD or fewer than 3 control donors in either level of the flag.
2. **Not separable**: `flag:AD` not estimable within studies (section 5). Replication numbers may still be shown for information; they are not interpreted as an effect of the flag.
3. **Matters**: both (a) and (b):
   - (a) replication: for at least one level, r is below its size-matched null with one-sided P < 0.025 (0.05 split over the two levels);
   - (b) interaction: permutation P < 0.05 for the number of FDR < 0.05 `flag:AD` genes, with at least one such gene, or for π1 of the interaction P values over the reference genes.
4. **Does not matter detectably**: assessable, separable, and not both (a) and (b). Where only one criterion holds, the table says which.

For the study flag (leave one out): matters if (a) holds for the leave-out subset and the study-against-rest interaction has at least one gene at FDR < 0.05 (no permutation null; see section 5).

**One amendment, made after a 4-draw test run and before the full runs (13:20 UTC).** For the library flags of the ALL pool (chemistry, region, sort), a subset unit is the sum of only those samples of a donor at that level, so it has fewer nuclei than the full donor units from which the size-matched null draws. That null is therefore not depth-matched and would penalise these subsets for depth alone. For those three flags in ALL, criterion (a) uses the study-matched null (labels swapped within donor, so depth is matched) instead. The test run (4 draws) showed the size of the problem for oligodendrocytes and region "other" (observed r 0.81; size-matched 5th percentile 0.92; study-matched 5th percentile 0.86); no verdict had been computed.

About 80 flag × class verdicts are made per pool, each from permutation P values with a resolution of 1/101. No correction across verdicts is applied; at the 5% level a handful of "matters" verdicts would be expected by chance if no flag mattered, and the report says how many there are against that expectation.

## 6b. Verdict per flag and class, version 2 (after the review; used for every result in the report)

What the review showed, and what changed:

- **Criterion (a) measured data share, not replication.** A subset is part of the full fit and the reference genes are chosen on the full fit. So "subset against full" correlates with how much of the full data the subset holds: for study leave-outs, the shortfall tracks the left-out study's share of counts (Spearman 0.70–0.73), and with no signal at all (fibroblasts, 0 genes) r still reaches 1.00. Version 2 uses the agreement of the **two halves with each other** (`r_AB`, Pearson over the full data's reference genes; the halves share no donor), against its within-study relabelling null (study-matched). The subset-against-full numbers are kept in the tables as descriptions only.
- **The study rule had no null** ("at least one gene at FDR < 0.05"; random pseudo-studies reach that 1–48% of the time). Version 2 decides study rows on the study × AD interaction alone, against the pseudo-study null, which was added after the first results (section 5). Where it cannot be drawn (the study is larger than the donors outside it), the row is **not assessable**. The other real studies' counts are shown beside it as a second reference.
- **limma's nominal interaction FDR is anti-conservative here.** In the relabelling nulls, 0–45% of relabellings (median 10%) give at least one FDR < 0.05 gene, where it should be at most 5%. Every interaction count therefore carries a **SAM-style false-discovery estimate**, null count ÷ observed count. In version 2.1 it is capped at 1 and given for both the null mean and the null median (`sam_fdr`, `sam_fdr_median`; the null median is 0 in every row). It is a **warning only: no verdict uses it.** It is biased low, because each null fit is counted at its own BH cut-off rather than at the observed fit's P cut-off, and its mean is dominated by single extreme draws (review follow-up 2c).
- **Technical confounds in ALL's paired tests** (`scripts/08_paired_composition_check.py`, `tables/paired_composition_check_all.tsv`):
  - **Chemistry** compares Drop-seq with 10x v3 in every AD donor and mostly 10x v2 with v3 in the controls. Only 5 AD and 3 control donors enter, region differs within 6 of the 8 pairs, and the depth ratio runs from 0.3 to 330. Its interaction genes correlate 0.90–0.92 with an independent v2 − Drop-seq contrast (review).
  - **Region:** in the paired controls, the frontal units hold 28–44% less Drop-seq material than the other-region units, against 0–2% in the AD donors.

  Both are **not separable**. Sort is balanced: Drop-seq share differs by at most 0.12 between the halves, in both conditions.
- **Microglia:** GSE327289's "microglial cell" (custom label Microglia/PVM) holds perivascular macrophages. Its authors label no microglia (7,172 PVM); PVM markers are 2–8 log2 higher and microglial markers 1–5 lower than in the other studies (review). GSE327289 is therefore **taken out of the microglia class** (all its libraries excluded for that class; runs `exc3_mic_no327289`, `all3_mic_no327289`), and its class is analysed apart as **"perivascular macrophage (GSE327289)"** (run `exc3_pvm_gse327289`: one study, 16 AD against 7 controls, shared batch).

The rule:

1. **Not assessable:** fewer than 3 AD or 3 control donors in either level (for ALL's library flags, also among the donors with both levels). For study rows: fewer than 3 donors of a condition without the study, or no pseudo-study null.
2. **Not separable:** `flag:AD` not estimable within studies, or a technical confound documented above (ALL chemistry and region).
3. **Matters**, for two-level flags: both
   - (a) the halves agree less than relabelled halves do: P(r_AB) < 0.05 against the within-study relabelling null;
   - (b) the interaction is non-null: relabelling P < 0.05 for the number of FDR < 0.05 `flag:AD` genes with at least one gene, or relabelling P < 0.05 for π1 over the reference genes.

   For study rows: the pseudo-study P < 0.05, with at least one gene.
4. **Does not matter detectably:** assessable and separable, and not "matters". Where only one criterion holds, the table says which.

**Expected false "matters" verdicts.** For each decided row, the chance of a false "matters" is estimated from that row's own null draws. Each relabelling, or for study rows each pseudo-study draw, is scored against the others as if it were the observed data, with both criteria for two-level rows and the single criterion for study rows (`null_false_matters`, blank for rows that cannot be called "matters"). Summed over the decided rows:

| Pool | Two-level rows | Study rows |
|---|---|---|
| excGSE263468 | 0.23 | 0.9 (30 rows) |
| ALL | 0.51 | 1.2 (35 rows) |

Version 2 had used 0.05 per study row (1.50 and 1.75), an upper bound because the null P values are discrete (review follow-up 2d). The reviewer's 0.54 for ALL also counted the not-separable chemistry and region rows. The two pools are not independent, since ALL contains every donor of the excGSE263468 pool. One study "matters" per pool is therefore what chance alone gives, and it is the same six GSE138852 libraries seen twice.

**Not done from the review's list:** 1,000 permutations (100 here; for ALL chemistry there are only 56 distinct relabellings anyway); a robust gene-level model (sample quality weights or dream); Freedman–Lane permutation of residuals (review S1); a smoother global statistic; a minimum detectable interaction per row (review S4). Interaction genes are not named as findings. The macrophage-against-microglia interaction genes (11 in excGSE263468, 25 in ALL; version 1) are described only as a cell-type contrast. The review checked those genes for leave-one-donor-out stability: fragile in excGSE263468, stable in ALL. It did not check the 6 perivascular-macrophage AD genes in that way. Its follow-up (`B2_checks/r4_pvm.R`) found those 6 borderline (FDR 0.047–0.049), absent with edgeR, largely tracking the residual microglia in the class, and label-dependent. Only LYVE1 is named (version 2.1).

## 7. Compute

NEMO, `ncpu` partition through the project launcher (container `bioconductor_docker:3.23-R-4.6.0`); Python for the counts (the Azimuth run's venv, read-only: h5py, numpy, scipy, pandas); R packages installed into B2's own library (`env/Rlib`). Jobs and timings are in `actions_reasons_log.txt`.

## 8. Sources read

- Squair JW et al. Confronting false discoveries in single-cell differential expression. *Nat Commun* 12, 5692 (2021). PMC8479118: results and discussion (methods that ignore between-replicate variation produce false discoveries; pseudobulk methods recapitulate bulk ground truth).
- Murphy AE, Skene NG. A balanced measure shows superior performance of pseudobulk methods in single-cell RNA-sequencing analysis. *Nat Commun* 13, 7851 (2022). PMC9780232: full text (MCC and ROC; pseudobulk best at equal type-1 error).
- Zimmerman KD, Evans C, Langefeld CD. Reply to Murphy and Skene. *Nat Commun* 13, 7852 (2022). PMC9780219: abstract and opening (both pseudobulk and mixed models account for within-donor correlation).
- Crowell HL et al. muscat detects subpopulation-specific state transitions from multi-sample multi-condition single-cell transcriptomics data. *Nat Commun* 11, 6077 (2020). PMC7705760: methods of the brain example (sum of counts, at least 10 cells) and discussion (aggregation methods fast and among the best; mixed models similar at higher cost).
- Nguyen HCT et al. Benchmarking integration of single-cell differential expression. *Nat Commun* 14, 1570 (2023). PMC10030080: results (covariate modelling helps for large batch effects; meta-analysis did not improve on naive analysis; their balanced within-batch design).
- Gelman A, Stern H. The difference between "significant" and "not significant" is not itself statistically significant. *Am Stat* 60, 328-331 (2006). Author's PDF: sections 1-2.
- Nieuwenhuis S, Forstmann BU, Wagenmakers E-J. Erroneous analyses of interactions in neuroscience: a problem of significance. *Nat Neurosci* 14, 1105-1107 (2011). Abstract and PDF extract.
- Storey JD, Tibshirani R. Statistical significance for genomewide studies. *PNAS* 100, 9440-9445 (2003). PMC170937: the π0 estimator (λ = 0.5 form used here).
- Hoffman GE, Roussos P. Dream: powerful differential expression analysis for repeated measures designs. *Bioinformatics* 37, 192-201 (2021). PMC8055218 and the `dream` vignette: `duplicateCorrelation` as the standard two-step approach for repeated measures, and its limitation (one correlation shared by all genes). dream itself is not used here (not installed; with at most two units per donor, the gain is expected to be small).
- ClawBio `rnaseq-de` (`/Users/mj/Documents/ClawBio/skills/rnaseq-de/SKILL.md`): a pydeseq2 wrapper for one contrast per run that writes a report and refuses non-empty output folders. Not used: the design needs about 50,000 fits with interaction terms, blocking and missing observations; limma-voom does this in minutes.
