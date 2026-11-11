# Stage 0: Before you start: design, questions, environment, reproducibility

**Purpose:** settle the things that cannot be fixed computationally later, and set up the
analysis so every result can be traced back to a parameter and a version.

## Contents

1. Write down the question and the design
2. Replication and confounding
3. Environment and versions
4. Object conventions used throughout this skill
5. Reproducibility habits
6. Citations

## 1. Write down the question and the design

Before loading anything, record in `assets/decision_log_template.md` (copied into the
project):

- The biological question(s), phrased as contrasts where possible ("genes changed in
  alveolar macrophages between smokers and never-smokers").
- Samples, conditions, donors/animals, and how samples map to processing batches
  (dissociation day, chemistry, lane, sequencing run, lab).
- Species, genome build, annotation version, and quantifier.
- Whether the data are cells or nuclei, and the platform (this changes QC thresholds,
  doublet rates and intron handling; see `01-loading.md`).
- Which cell types the question is about, so the annotation level needed for DE is known
  in advance.

The answers determine which stages matter. A single-sample exploratory dataset needs
careful QC and annotation but no integration and no inferential DE. A two-condition
multi-donor study needs the pseudobulk design settled before clustering starts.

## 2. Replication and confounding

- The unit of replication for any condition comparison is the biological sample (donor,
  animal, culture well). Cells are not replicates (`07-differential-expression.md`).
  Technical replicates (two lanes from one dissociation) are pooled.
- Three or more biological replicates per condition is the working minimum for inference.
  With two, only large effects are detectable. With one, results are descriptive only.
  Say which situation applies in the report.
- If condition is confounded with batch (all cases processed on one day, all controls on
  another), no integration method can separate them. State it at the start and treat
  condition results as hypothesis generating. The fix is experimental: process conditions
  together, multiplex samples (hashing, genotype demultiplexing), balance sex and age.
- Power depends on the number of samples and, within a cell type, on cells per sample;
  a common rule of thumb for DE is at least a few hundred cells per cell type per sample
  where that is achievable. scPower (Schmid et al. 2021) can estimate this.

## 3. Environment and versions

- Pin the environment: conda/mamba `environment.yml` with explicit versions, or `renv`
  lockfile for R, or a container. Record the lockfile path in the decision log.
- Default tool choices between languages differ in ways that change results. Rich et al.
  2024 found Seurat and Scanpy default HVG sets overlap with a Jaccard index of only 0.22,
  and that PCA differed under defaults because the scaling and clipping defaults differ
  (Seurat clips scaled values at 10; Scanpy does not clip unless asked). Choose and record explicit parameters rather than relying on defaults, and do not
  mix outputs from the two ecosystems in one analysis without checking they agree.
- Minimum versions assumed by this skill: scanpy >= 1.10, anndata >= 0.10, scvi-tools >= 1.1,
  decoupler >= 2.0, pydeseq2 >= 0.5; Seurat >= 5.2 (Leiden via leidenbase; 6.0 keeps the
  same v5 layer API), Bioconductor >= 3.20 (edgeR >= 4.2 for the new quasi-likelihood
  default, scDblFinder >= 1.20 for `dbr.per1k`). See `tool-versions.md` for what was checked and when.
- Set and record random seeds (`random_state` / `set.seed`) for PCA solvers, UMAP, Leiden,
  doublet simulation, scVI training.

## 4. Object conventions used throughout this skill

To keep the stages composable, the code in this skill assumes:

| Item | AnnData | Seurat v5 | SingleCellExperiment |
|---|---|---|---|
| Raw counts | `layers["counts"]` | RNA assay `counts` layer | `assay(sce, "counts")` |
| Log-normalised | `layers["lognorm"]` (and `X` until scaling) | RNA `data` layer | `assay(sce, "logcounts")` |
| Scaled | `X` after `sc.pp.scale` (or a `scaled` layer) | RNA `scale.data` | not stored |
| Sample id | `obs["sample"]` | `obj$sample` | `sce$sample` (rename `Sample` from `read10xCounts`) |
| Batch id | `obs["batch"]` | `obj$batch` | `sce$batch` |
| Condition | `obs["condition"]` | `obj$condition` | `sce$condition` |
| Doublet | `obs["doublet_score"]`, `obs["predicted_doublet"]` | `obj$doublet_score`, `obj$doublet_class` | `sce$scDblFinder.score`, `sce$scDblFinder.class` |
| PCA / integrated | `obsm["X_pca"]`, `obsm["X_pca_harmony"]`, `obsm["X_scVI"]` | reductions `pca`, `harmony`, `integrated.rpca` | `reducedDim(sce, "PCA")`, `"MNN"` |
| Clusters | `obs["leiden_r<res>"]` | `obj$RNA_snn_res.<res>` | `sce$cluster` |
| Labels | `obs["cell_type_coarse"]`, `obs["cell_type"]`, `obs["cell_state"]`, `obs["cl_id"]` | same names in `meta.data` | same names in `colData` |

Rename columns on load if the input uses other names; downstream scripts take column
names as arguments.

## 5. Reproducibility habits

- One script or notebook per stage, numbered like the reference files, each reading the
  previous stage's saved object and writing its own (`01_loaded.h5ad`, `02_qc.h5ad`, ...).
- Save processed objects with all layers and the parameters used in `uns` / `misc` /
  `metadata`.
- Fill the decision log as you go, not at the end.
- Produce the figures in `assets/report_template.md` at each stage; they are the QC trail.
- Prefer explicit parameters in every call over defaults, so a reader can see them.
- Never edit raw data files; write derived files to a separate directory.

## 6. Citations

- Heumos L et al. 2023. Best practices for single-cell analysis across modalities. Nat Rev
  Genet 24:550. https://www.sc-best-practices.org
- Rich JM et al. 2024. The impact of package selection and versioning on single-cell
  RNA-seq analysis. bioRxiv 10.1101/2024.04.04.588111
- Schmid KT et al. 2021. scPower accelerates and optimizes the design of multi-sample
  single cell transcriptomic studies. Nat Commun 12:6625.
- Zimmerman KD, Espeland MA, Langefeld CD. 2021. A practical solution to pseudoreplication
  bias in single-cell studies. Nat Commun 12:738.
- Luecken MD, Theis FJ. 2019. Current best practices in single-cell RNA-seq analysis: a
  tutorial. Mol Syst Biol 15:e8746.
