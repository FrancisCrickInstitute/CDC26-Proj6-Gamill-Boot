# Stage 7: Differential expression (DE)

**Purpose:** test whether gene expression within a cell type differs between conditions
(disease vs control, treated vs untreated, genotype, time point). This is the last stage
the skill covers.

**Default:** pseudobulk. Sum raw UMI counts per sample x cell type, then fit a bulk RNA-seq
model (edgeR quasi-likelihood, DESeq2, or limma-voom) with the sample as the unit of
replication. Use `scripts/R/pseudobulk_edger.R` or `scripts/python/pseudobulk_pydeseq2.py`.

## Contents

1. Why cells are not replicates
2. Decide before you test: replication, design, confounding
3. Pseudobulk workflow (step by step)
4. Choosing the test engine
5. Python and R code
6. Cell-level tests: when they are acceptable and what their p-values mean
7. Sanity checks and reporting
8. Adjacent questions (differential abundance, enrichment) and where this skill stops
9. Citations

## 1. Why cells are not replicates

Cells from one sample share the donor's genotype, the dissociation, the capture lane and
the sequencing run. They are correlated observations, not independent draws. Any test that
treats each cell as a replicate (Wilcoxon, t-test, logistic regression, MAST without a
random effect, the defaults of `rank_genes_groups` and `FindMarkers`) underestimates
variance, and the false-positive rate grows with the number of cells. Evidence:

- Squair et al. 2021 (14 methods, 18 ground-truth datasets): the six best methods were all
  pseudobulk (edgeR QLF/LRT, DESeq2 Wald/LRT, limma-trend/voom). Cell-level methods called
  equal-concentration ERCC spike-ins "DE" and produced hundreds of DE genes from random
  splits of control samples. Adding cells made cell-level methods worse; adding replicates
  made every method better. GLMMs matched pseudobulk only with >= 500 cells and were ~100x
  slower.
- Zimmerman, Espeland and Langefeld 2021 formalised the hierarchy and showed inflated
  type I error for naive tests. Murphy and Skene 2022 re-ran their simulation with a balanced
  metric (MCC) and found pseudobulk best. Crowell et al. 2020 (muscat) and Junttila et al.
  2022 reached the same conclusion.
- Das et al. 2023 (46 DE workflows): batch-corrected expression values rarely improve DE,
  whereas modelling batch as a covariate on uncorrected counts does. Never run DE on
  integrated or corrected values.

Unresolved in the literature: sum vs mean aggregation. Sum is the default here because it
preserves the count scale that edgeR and DESeq2 model.

## 2. Decide before you test

**Unit of replication.** Donor, animal, culture well, or patient sample. Two lanes or two
10x wells from the same dissociation are technical replicates and must be pooled, not
counted twice. Write the unit into the decision log.

**Replicates per group.**

| n per group | What you can do |
|---|---|
| >= 3 | Standard pseudobulk inference. |
| 2 | Fits (2 residual df for a two-group design) but only large effects are detectable. Keep the design minimal (no covariates). Say so in the report. |
| 1 | No within-group variance exists. Report log fold changes and ranked lists as descriptive only, with no p-values claimed as condition-level inference. Pseudo-replicates made by splitting one sample's cells do not create biological replication. |

**Confounding.** If every sample of condition A was processed on a different day or
chemistry from every sample of condition B, condition and batch cannot be separated by any
model. State it, do not hide it with integration, and treat the results as hypothesis
generating.

**Design formula.** Start from a PCA or MDS of the pseudobulk log-CPM (per cell type,
coloured by condition, batch, sex, age, cell number). Include covariates that track major
axes of variation and that are not confounded with condition. Each covariate costs one
residual degree of freedom, so keep the model as simple as the sample size allows.

- Unpaired: `~ batch + sex + condition`
- Paired (every donor in both conditions): `~ donor + condition` (donor as a fixed
  blocking factor)
- Repeated measures or several cell types from one donor fitted jointly: limma
  `duplicateCorrelation(block = donor)` or `dreamlet` (mixed model with `(1|donor)`)
- Condition effect that differs between cell types: `~ cell_type * condition` with
  contrasts, or fit each cell type separately (the usual approach, since donor then
  appears once per model)

**Composition.** A shift in sub-population proportions looks like DE inside a coarse
cluster. Decide the annotation level at which DE is biologically meaningful before
testing, and report differential abundance alongside DE (section 8).

## 3. Pseudobulk workflow

1. Start from the object that holds raw counts (`layers["counts"]`, `counts(sce)`, the
   RNA `counts` layer after `JoinLayers`). Not normalised, not scaled, not corrected.
2. Aggregate by summing counts per `sample x cell_type`. Record the number of cells in
   each pseudobulk.
3. Drop pseudobulks with too few cells. Default minimum 10 cells (OSCA, muscat,
   decoupler all use 10); 20 to 50 is reasonable when cell numbers allow. Drop pseudobulks
   with very low total counts (decoupler default 1000).
4. For each cell type separately: filter genes with `filterByExpr` (edgeR defaults
   `min.count = 10, min.total.count = 15, large.n = 10, min.prop = 0.7`) using the
   condition as the group. Filtering per cell type matters because a gene silent in one
   type can be strongly expressed in another.
5. Normalise library sizes with TMM (`normLibSizes`; `TMMwsp` for very sparse pseudobulks)
   or DESeq2 size factors. Pseudobulk library size scales with cell number, so check that
   PC1 of the pseudobulks does not simply track cells per pseudobulk.
6. Fit the model and test the contrast of interest.
7. Correct for multiple testing with Benjamini-Hochberg within each cell type. State
   whether correction is per cell type or global across all tests.
8. Shrink log fold changes for ranking and plotting (apeglm or ashr); report the
   unshrunken p-values.
9. Run the sanity checks in section 7 before interpreting anything.

## 4. Choosing the test engine

| Engine | Use when | Notes |
|---|---|---|
| edgeR quasi-likelihood (`glmQLFit`, `glmQLFTest`) | Default | edgeR >= 4.2 (`legacy = FALSE`, the default since 4.2; pass it explicitly) estimates NB dispersion internally, bias-adjusts deviances, reliable FDR control. `robust = TRUE` protects against highly variable genes. `glmTreat(lfc = )` tests against a fold-change threshold properly. |
| DESeq2 (Wald; LRT for multi-level factors) | Default alternative; the Python route via PyDESeq2 | `fitType = "parametric"` default; switch to `"local"` or `"glmGamPoi"` if the trend fit fails. `lfcShrink(type = "apeglm")` for ranking. |
| limma-voom (+ `duplicateCorrelation`) | Repeated measures, donors contributing several pseudobulks to one model, heterogeneous pseudobulk quality (`voomWithQualityWeights`) | Two rounds of voom/duplicateCorrelation is common practice. A negative consensus correlation means too little information. |
| dreamlet / variancePartition dream | Cohort scale (hundreds of donors), random effects | Precision-weighted linear mixed models per cell type. |
| Mixed models at cell level (MAST with `(1|donor)`, NEBULA, muscat `mmDS`) | You need cell-level covariates (cell cycle score, pseudotime) | Slow; NEBULA unstable with few subjects; convergence failures give NA. Pseudobulk is still preferred when the question is sample level. |

Wrappers that loop over cell types: `scran::pseudoBulkDGE` (edgeR or voom, applies
`filterByExpr` per label, reports labels that failed for lack of residual df),
`muscat::pbDS`, `Libra::run_de`, `pertpy.tl.PyDESeq2` / `pertpy.tl.EdgeR`.

## 5. Code

### R: edgeR QL (edgeR >= 4.2, Bioconductor >= 3.19)

```r
library(edgeR); library(scuttle)
summed <- aggregateAcrossCells(sce, id = colData(sce)[, c("cell_type", "sample")])
summed <- summed[, summed$ncells >= 10]

cur <- summed[, summed$cell_type == "T cell"]
y <- DGEList(counts(cur), samples = as.data.frame(colData(cur)))
keep <- filterByExpr(y, group = y$samples$condition)
y <- y[keep, , keep.lib.sizes = FALSE]
y <- normLibSizes(y)                                     # TMM
design <- model.matrix(~ sex + batch + condition, y$samples)
fit <- glmQLFit(y, design, robust = TRUE, legacy = FALSE)  # new QL pipeline; default since edgeR 4.2
res <- glmQLFTest(fit, coef = "conditiondisease")
tt  <- topTags(res, n = Inf)$table                       # logFC, logCPM, F, PValue, FDR
summary(decideTests(res))

# All cell types at once:
de <- scran::pseudoBulkDGE(summed, label = summed$cell_type,
        design = ~ sex + batch + condition, coef = "conditiondisease",
        condition = summed$condition, robust = TRUE)
metadata(de)$failed                                      # labels skipped (no residual df)
```

Seurat route: `AggregateExpression(obj, group.by = c("cell_type", "sample"),
return.seurat = TRUE)` then hand the counts to edgeR as above. `FindMarkers(pb,
test.use = "DESeq2")` on the aggregated object also works but offers no covariate control,
so edgeR or DESeq2 called directly is preferred.

### Python: decoupler 2.x + PyDESeq2

```python
import decoupler as dc
from pydeseq2.dds import DeseqDataSet, DefaultInference
from pydeseq2.ds import DeseqStats

pdata = dc.pp.pseudobulk(adata, sample_col="sample", groups_col="cell_type",
                         layer="counts", mode="sum")
dc.pp.filter_samples(pdata, min_cells=10, min_counts=1000)

tc = pdata[pdata.obs["cell_type"] == "T cell"].copy()
dc.pp.filter_by_expr(tc, group="condition", min_count=10, min_total_count=15,
                     large_n=10, min_prop=0.7)
dc.pp.filter_by_prop(tc, min_prop=0.1, min_smpls=2)

inference = DefaultInference(n_cpus=8)
dds = DeseqDataSet(adata=tc, design="~ sex + condition", refit_cooks=True,
                   inference=inference)
dds.deseq2()
st = DeseqStats(dds, contrast=["condition", "disease", "control"], alpha=0.05,
                cooks_filter=True, independent_filter=True, inference=inference)
st.summary()
st.lfc_shrink(coeff="condition[T.disease]")
res = st.results_df      # baseMean, log2FoldChange, lfcSE, stat, pvalue, padj
```

Note the decoupler 2.0 API change: `dc.pp.pseudobulk` replaced `dc.get_pseudobulk`;
`dc.pp.filter_by_expr` replaced `dc.filter_by_expr`; cells per pseudobulk are stored in
`obs["psbulk_n_cells"]`. PyDESeq2 >= 0.5 uses a formula string in `design=`; the older
`design_factors=` is superseded. The reference level is the first category of the condition
column (alphabetical unless you set a pandas Categorical with the reference first), and the
shrinkage coefficient is named `condition[T.<test level>]` accordingly.

## 6. Cell-level tests

Acceptable uses:

- **Marker genes for annotation** within one dataset (`rank_genes_groups(method="wilcoxon")`,
  `FindAllMarkers(test.use="wilcox")`, `scran::scoreMarkers`). Report effect sizes (AUC,
  log fold change, fraction expressing) and treat p-values as a ranking device only. They are
  invalid as inference for two reasons: cells are not independent, and the clusters were
  defined on the same data (double dipping; see `06-annotation.md`).
- **Mixed models** when a cell-level covariate is part of the question. Always include a
  sample random effect: `MAST::zlm(~ condition + (1|donor), method = "glmer", ebayes = FALSE)`,
  `nebula(count, id = subject, pred = design)`, `muscat::mmDS`.

Never report a cell-level p-value for a sample-level variable (disease, treatment, genotype)
without a sample random effect. The standard error is underestimated and the type I error is
inflated, as shown by every benchmark in section 1.

## 7. Sanity checks and reporting

Run these before interpreting a DE list:

- **Pseudobulk PCA/MDS per cell type.** Samples should separate by condition or by a known
  covariate, not by cells-per-pseudobulk or by a single outlier sample.
- **Ambient RNA.** Soup composition differs between samples, so haemoglobin (HBB, HBA1,
  HBA2), platelet (PPBP, PF4), immunoglobulin, LYZ, MALAT1, ribosomal and mitochondrial
  genes appear as "DE" in cell types that do not express them. Check whether top hits are
  expressed in the empty droplets of the same samples (OSCA ambient chapter removes genes
  whose ambient contribution could bias the fold change by more than 10%). Correction tools
  (CellBender, SoupX, FastCAR) reduce but do not remove this (Berg et al. 2023).
- **Sex and stress genes.** XIST, RPS4Y1, DDX3Y, and immediate-early or heat-shock genes
  (FOS, JUN, HSPA1A) are design or handling signals unless sex and dissociation were balanced.
- **Cell-number imbalance.** If one condition contributes far more cells per pseudobulk,
  check that results are stable after down-sampling cells.
- **Condition-specific clusters.** If a cluster exists only in one condition, DE within it is
  confounded with differential abundance; report both together.
- **Replication.** State explicitly when a design has fewer than three replicates per group.

Report per contrast and cell type: samples per condition, cells per pseudobulk (and the
threshold), genes retained after filtering, design formula, software versions, test used,
FDR and any LFC threshold, number of DE genes, and shrunken log2FC with standard error.
Provide volcano and MA plots and a sample-level heatmap (never a cell-level heatmap for a
sample-level claim). For enrichment, rank genes by the test statistic, not raw log2FC.

## 8. Adjacent questions (beyond this skill)

- **Differential abundance** (proportion changes): scCODA (Büttner 2021), miloR (Dann 2022),
  propeller/speckle (Phipson 2022), sccomp (Mangiola 2023). All need biological replicates.
- **Enrichment**: fgsea or decoupler on the DE test statistic; ORA with the tested genes
  (post `filterByExpr`) as the background.
- **Trajectories, gene regulatory networks, cell-cell communication**: not covered.

## 9. Citations

- Squair JW et al. 2021. Confronting false discoveries in single-cell differential
  expression. Nat Commun 12:5692. https://doi.org/10.1038/s41467-021-25960-2
- Zimmerman KD, Espeland MA, Langefeld CD. 2021. A practical solution to pseudoreplication
  bias in single-cell studies. Nat Commun 12:738. https://doi.org/10.1038/s41467-021-21038-1
- Murphy AE, Skene NG. 2022. A balanced measure shows superior performance of pseudobulk
  methods in single-cell RNA-sequencing analysis. Nat Commun 13:7851.
  https://doi.org/10.1038/s41467-022-35519-4
- Crowell HL et al. 2020. muscat detects subpopulation-specific state transitions from
  multi-sample multi-condition single-cell transcriptomics data. Nat Commun 11:6077.
  https://doi.org/10.1038/s41467-020-19894-4
- Junttila S, Smolander J, Elo LL. 2022. Benchmarking methods for detecting differential
  states between conditions from multi-subject single-cell RNA-seq data. Brief Bioinform
  23:bbac286. https://doi.org/10.1093/bib/bbac286
- Das S et al. 2023. Benchmarking integration of single-cell differential expression.
  Nat Commun 14:1364. https://doi.org/10.1038/s41467-023-37126-3
- Chen Y, Chen L, Lun ATL, Baldoni PL, Smyth GK. 2025. edgeR v4. Nucleic Acids Res
  53:gkaf018. https://doi.org/10.1093/nar/gkaf018
- Love MI, Huber W, Anders S. 2014. DESeq2. Genome Biol 15:550.
- Zhu A, Ibrahim JG, Love MI. 2019. Heavy-tailed prior distributions for sequence count
  data (apeglm). Bioinformatics 35:2084. https://doi.org/10.1093/bioinformatics/bty895
- Hoffman GE et al. 2023. dreamlet. bioRxiv. https://doi.org/10.1101/2023.03.17.533005
- He L et al. 2021. NEBULA. Commun Biol 4:629. https://doi.org/10.1038/s42003-021-02146-6
- Ahlmann-Eltze C, Huber W. 2020. glmGamPoi. Bioinformatics 36:5701.
- Neufeld A et al. 2022. Inference after latent variable estimation for single-cell RNA
  sequencing data (count splitting). Biostatistics. https://arxiv.org/abs/2207.00554
- Berg M et al. 2023. FastCAR / ambient RNA in DE. BMC Genomics 24:722.
  https://doi.org/10.1186/s12864-023-09822-3
- Büttner M et al. 2021. scCODA. Nat Commun 12:6876. Dann E et al. 2022. Milo. Nat
  Biotechnol 40:245. Phipson B et al. 2022. propeller. Bioinformatics 38:4720.
- sc-best-practices DE chapter:
  https://www.sc-best-practices.org/conditions/differential-gene-expression/
- OSCA multi-sample comparisons:
  https://bioconductor.org/books/release/OSCA.multisample/multi-sample-comparisons.html
- decoupler pseudobulk: https://decoupler.scverse.org/en/latest/notebooks/scell/rna_psbk.html
- PyDESeq2: https://pydeseq2.readthedocs.io/
