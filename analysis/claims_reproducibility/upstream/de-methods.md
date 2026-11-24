# Mirroring a paper's DE method

Pick the section that matches the paper's Methods. Pull the parameters listed under "What to read" and log each one in `provenance.md`, marking defaults you had to assume.

## Contents
1. What to read from any Methods section
2. Cell-level Wilcoxon (Seurat / scanpy)
3. MAST (with and without random effects)
4. Poisson / negative-binomial mixed models (incl. nebula)
5. Pseudobulk (DESeq2, edgeR, limma-voom)
6. Sign conventions and output columns
7. Common traps

## 1. What to read from any Methods section
- Cells kept: QC thresholds (min genes, max % mito, doublet removal), which donors.
- Genes tested: min fraction of cells expressing (Seurat `min.pct`, MAST filters), min counts.
- Normalisation: log-normalise with scale factor (often 1e4), SCTransform, size factors.
- Grouping: case vs control definition (clinical AD, pathology, Braak, CERAD); any sex or region stratification.
- Covariates: age, sex, PMI, RIN, batch, number of genes detected (cngeneson for MAST).
- Test and correction: Wilcoxon / MAST / mixed model / pseudobulk; BH, Bonferroni.
- Thresholds: padj cutoff and |logFC| cutoff. Note the log base: Seurat v3 `avg_logFC` is natural log, Seurat v4+ `avg_log2FC` is log2.

## 2. Cell-level Wilcoxon
Seurat (R):
```r
Idents(obj) <- "diagnosis"
sub <- subset(obj, subset = cell_type == ct)
res <- FindMarkers(sub, ident.1 = "AD", ident.2 = "Control",
                   test.use = "wilcox", logfc.threshold = 0, min.pct = 0.1)  # use paper values
```
Set `logfc.threshold = 0` so every gene gets a p-value for scoring; apply the paper's logFC cutoff at scoring time instead.

scanpy (Python):
```python
sc.tl.rank_genes_groups(adata_ct, groupby="diagnosis", groups=["AD"],
                        reference="Control", method="wilcoxon", corr_method="benjamini-hochberg")
```
Ensure `adata.X` is log-normalised, not raw counts, as scanpy assumes.

## 3. MAST
Seurat wrapper: `FindMarkers(..., test.use = "MAST", latent.vars = c("sex","age"))`.
Direct MAST, typical hurdle model with cellular detection rate:
```r
sca <- FromMatrix(as.matrix(logcounts), cData, fData)
colData(sca)$cngeneson <- scale(colSums(assay(sca) > 0))
zlm_fit <- zlm(~ diagnosis + cngeneson + sex + age, sca)
# with donor random effect (only if the paper says so):
zlm_fit <- zlm(~ diagnosis + cngeneson + (1 | donor), sca, method = "glmer", ebayes = FALSE)
summ <- summary(zlm_fit, doLRT = "diagnosisAD")
```
Take logFC from the continuous (`"C"`) component's coef and the combined hurdle p-value from the `"H"` component, as MAST's vignette does.

## 4. Poisson / NB mixed models
"Poisson mixed model with individual as random effect": per gene `lme4::glmer(count ~ diagnosis + offset(log(lib_size)) + (1|donor), family = poisson)`, or nebula for speed:
```r
library(nebula)
df <- model.matrix(~ diagnosis + sex + age, data = meta)
re <- nebula(counts, meta$donor, pred = df, offset = meta$lib_size)
```
Nebula needs cells grouped by donor (`group_cell()` helps). Its logFC is natural log; convert to log2 if comparing to a log2 paper value.

## 5. Pseudobulk
Sum raw counts per donor x cell type; drop donor x cell-type combos below the paper's min cell count.
- DESeq2: `DESeqDataSetFromMatrix(pb, coldata, ~ sex + age + diagnosis)`; `results(dds, contrast = c("diagnosis","AD","Control"))`.
- edgeR: `DGEList` -> `filterByExpr` -> `calcNormFactors` -> `glmQLFit` / `glmQLFTest`.
- limma-voom: `voom` on TMM-normalised `DGEList`, `lmFit`, `eBayes`.
muscat wraps all three (`aggregateData`, `pbDS`).

## 6. Sign conventions and output columns
`de_results.csv` must have `gene, cell_type, comparison, logFC, pval, padj, method`. logFC > 0 means higher in the case group. Check each tool's reference level: in R the first factor level is the reference, so set `relevel(diagnosis, ref = "Control")`. A flipped reference silently turns every verdict into "contradicted"; if most verdicts come out contradicted, check this first.

## 7. Common traps
- Recent anndata (0.11+) writes strings as `nullable-string-array` groups (`values` + `mask`) and categoricals whose `categories` may themselves be such groups. Readers outside Python (e.g. hdf5r in R) must handle both; see `assets/example_main_claim_dharshini2026.R`.
- Mixed models on few donors: covariates like age can be collinear with pathology group, inflating cell-level logFC. Treat pseudobulk log2FC as the comparable effect size.
- Deposited data may be a subset of what was analysed (fewer donors, filtered cells). Count donors per group and compare to the paper; report mismatches.
- Gene symbols: the matrix may use Ensembl IDs or older symbols. Map before scoring and note renamed genes.
- Cell-level tests on many cells give tiny p-values; that is expected when mirroring such a paper, not a bug.
- Subtype labels (e.g. "Mic1", "Ex4") are only reproducible if the deposited metadata carries them.
