---
name: scrnaseq-analysis-custom
description: >-
  Opinionated scverse (Python) workflow for scRNA-seq and snRNA-seq count matrices that
  follows Ferran Cardoso's approach (PhD thesis; Qin & Cardoso Rodriguez et al., Cell 2023):
  multi-format loading and metadata curation, per-sample quantile/MAD QC with
  flag-then-filter, light-touch log normalisation with cell-cycle regression, PCA to 50-100
  components with technical-artefact diagnostics, ONE kNN graph shared by Leiden clustering
  and PHATE visualisation, clustree-guided cluster merging, batch assessment with
  integration only when needed, cell typing with the Allen Institute MapMyCells resource
  whenever a matching taxonomy exists (e.g. SEA-AD MTG, Whole Human/Mouse Brain), backed by
  markers and CellTypist (optional scANVI mapping to a pathology-aware reference), and pseudobulk differential expression with a
  metadata-aware design. Use for any request to load, QC, normalise, embed, cluster, annotate
  or run DE on single-cell or single-nucleus RNA-seq data (e.g. Alzheimer's disease brain
  datasets). Stops after differential expression; cross-dataset integration and differential
  abundance are flagged as future steps.
---

# scRNA-seq / snRNA-seq analysis (custom, opinionated workflow)

## 1. Scope and precedence

This skill guides an agent from a count matrix to differential expression (DE). It stops
there. Cross-dataset integration, differential abundance and a formal cross-dataset
comparison framework are **future steps**; the workflow is designed so they can be bolted on
(raw counts kept in a layer, one reusable kNN graph, sample-level metadata curated early).

When guidance conflicts, resolve it in this order:

1. The user's explicit instructions for the task at hand (and `SKILLS_custom.md`).
2. Ferran's philosophy and choices in the thesis and the Cell paper
   (distilled in [references/00_philosophy.md](references/00_philosophy.md)).
3. Field best practice (sc-best-practices.org, Heumos et al. 2023, Luecken & Theis 2019)
   and gold-standard statistics, especially for DE.

Python/scverse is used wherever possible. R is only mentioned where no credible Python
equivalent exists (and then as an optional, clearly marked alternative).

## 2. Principles (read before running anything)

- **Three axes of dimensionality.** Keep features (genes), units (cells/nuclei) and
  conditions (samples/donors) explicit at every step. Most mistakes in cohort studies come
  from forgetting the condition axis (pseudoreplication, batch confounded with disease).
- **Structure in cell space, then gene space.** Clustering/embedding find structure among
  cells; DE and annotation find structure among genes. Do not use DE-derived labels to
  justify the clustering that produced them without saying so (double dipping).
- **Light touch.** Prefer simple, transparent transforms (shifted log) over heavy models.
  Correct only what you have shown to be technical. Integrate only when needed.
- **One graph.** Build a single kNN graph on the chosen representation and use it for
  Leiden clustering **and** PHATE visualisation (and for future Milo-style neighbourhood
  analyses). UMAP is at most a cross-check.
- **Inspect, then decide.** Every threshold is a decision. Plot before and after; record the
  value and the reason in the config and in `adata.uns["pipeline"]`.
- **Flag before you filter.** QC and doublet calls are stored as boolean columns first.
  Filtering is applied explicitly, and QC is revisited after clustering (iterative QC).
- **Counts are sacred.** `layers["counts"]` is never modified. Normalised and scaled
  matrices are derived views. DE on conditions always goes back to counts (pseudobulk).
- **FAIR provenance.** Package versions, parameters and seeds are written to
  `adata.uns["pipeline"][<step>]` (one JSON string per step; read with `json.loads`) and to
  `outdir/tables/<step>/summary.json`.

## 3. Setup

```bash
# environment (conda/mamba); CellBender lives in its own env, see references/01_loading.md
mamba env create -f "${CLAUDE_SKILL_DIR}/scripts/environment.yml"
# config: copy the template, edit paths/keys/thresholds
cp "${CLAUDE_SKILL_DIR}/scripts/config_template.yaml" config.yaml
# sample sheet: one row per sample (dataset x library), see assets/sample_sheet_template.csv
```

All `scripts/`, `references/` and `assets/` paths in this file are relative to this skill's
directory (`${CLAUDE_SKILL_DIR}`), not to the user's working directory. Run the step scripts
from the user's project as `python "${CLAUDE_SKILL_DIR}/scripts/0X_*.py" --config config.yaml`;
relative paths inside `config.yaml` (e.g. `assets/markers_human_brain.csv`) are looked up in
the working directory, then next to the config, then in the skill directory.

Conventions used by all scripts (`scripts/0X_*.py --config config.yaml [--input] [--output]`):

| Item | Convention |
|---|---|
| Checkpoints | `outdir/checkpoints/01_loaded.h5ad … 07_annotated.h5ad` |
| Figures / tables | `outdir/figures/<step>/`, `outdir/tables/<step>/` |
| Raw counts | `adata.layers["counts"]` (CSR, integer-valued) |
| Log-normalised | `adata.X` and `adata.layers["lognorm"]` (1e4 target, log1p) |
| Scaled HVGs | `adata.obsm["X_hvg_scaled"]`, genes in `adata.uns["hvg_scaled_genes"]` |
| Representations | `obsm["X_pca"]`, optionally `X_pca_harmony` / `X_scVI`; `X_phate`, `X_umap` |
| Graph | `obsp["connectivities"]`, `obsp["distances"]` from `sc.pp.neighbors` |
| Clusters | `obs["leiden_r<res>"]` per resolution (`leiden_r1`, `leiden_r0.6`, …), `obs["cluster"]` after merging |
| Labels | `obs["cell_class"]`, `obs["cell_type"]`, `obs["cell_state"]` (curated) |
| Sample metadata | `obs[sample_key]` plus donor, condition, sex, age, batch, study, region, assay |

## 4. Workflow

Run the steps in order. Each step lists what to **do**, what to **inspect**, what to
**decide**, and where the details live. Read the linked reference before running a step for
the first time on a new dataset.

### Step 0. Metadata curation (no script)

- Fill the sample sheet: `sample_id, path, format, species, assay (sc|sn), donor, condition,
  sex, age, pmi, region, chemistry, batch, study, counts_layer, transpose`. Condition-level
  variables for AD cohorts: diagnosis, Braak stage, CERAD, cognitive status, APOE.
- Decide the **technical batch** key (library/run/study), which is distinct from the
  **biological unit** (donor) and the **condition**. Write them into `config.yaml`.
- Details: [references/01_loading.md](references/01_loading.md).

### Step 1. Load (`scripts/01_load.py`) → `01_loaded.h5ad`

- Do: read every sample (10x mtx/h5, CellBender h5, h5ad incl. cellxgene exports, loom,
  csv/tsv, RDS via `rds2py`/`py8rds`), check that `X` holds integer counts, harmonise gene
  identifiers (symbols + Ensembl IDs kept side by side), prefix barcodes, join metadata,
  concatenate.
- Inspect: `tables/01_load/summary.json` (cells and genes per sample, gene overlap across
  datasets, species/assay sanity).
- Decide: `join: inner|outer` for genes across datasets; whether ambient-RNA correction
  (CellBender, run upstream on **raw** unfiltered matrices; recommended for brain snRNA-seq)
  is available or needed.

### Step 2. QC and filtering (`scripts/02_qc.py`) → `02_qc.h5ad`

- Do: compute QC metrics (`sc.pp.calculate_qc_metrics` with mt/ribo/hb flags), per-sample
  thresholds from three complementary rules (absolute floors, per-sample upper quantiles,
  per-sample MAD outliers), mitochondrial cap, gene filter, Scrublet doublet scores per
  sample, optional sex check (XIST vs chrY).
- Inspect: violin/scatter plots with threshold lines before and after (`figures/02_qc/`),
  per-sample threshold table, doublet score histograms.
- Decide: which rules to apply (`qc.apply_rules`), per-sample overrides, whether to remove
  doublets now (default: **flag only**, revisit after clustering, as in the thesis). Defaults
  differ for sc vs sn (see table in Section 5).
- Details: [references/02_qc.md](references/02_qc.md).

### Step 3. Normalisation, feature selection, cell cycle, scaling (`scripts/03_normalise.py`) → `03_norm.h5ad`

- Do: `counts` layer → `normalize_total(target_sum=1e4)` + `log1p` (`lognorm` layer, also
  `X`); HVGs with `seurat_v3` on counts, batch-aware (`batch_key`), excluding mt/ribo/hb
  (optionally sex) genes; cell-cycle scores with the thesis gene set (S/G1 vs G2M), store
  `cc_diff = S_score - G2M_score` and `cycle_state`; regress out `cc_diff` (+ `pct_counts_mt`)
  on the HVG matrix; scale (clip at 10) → `obsm["X_hvg_scaled"]`.
- Inspect: HVG dispersion plot, cycle-state proportions per sample, which flagged genes
  were excluded from HVGs.
- Decide: `n_top_genes` (2000–4000 for brain; thesis used 6000–10000 in SCT),
  `regress_keys` (thesis default: mito + cell-cycle difference; set `[]` if the user wants
  cell cycle kept), `target_sum` (fixed 1e4 for cross-dataset consistency).
- Details: [references/03_normalisation.md](references/03_normalisation.md).

### Step 4. PCA → diagnostics → single kNN graph → PHATE (`scripts/04_dimred_graph.py`) → `04_graph.h5ad`

- Do: PCA to 100 components on the scaled HVGs; diagnostics (variance, PC-vs-QC
  correlations, batch R² per PC, top loadings with gene-family flags); kNN graph
  (`n_neighbors=20` on the first `n_pcs=50` PCs, Euclidean); PHATE computed **from that
  graph** (`knn_dist="precomputed_affinity"`); UMAP optional.
- Inspect: `figures/04_dimred/pca_*`; PHATE coloured by sample, condition, QC metrics,
  cycle state, doublet score.
- Decide: are the top PCs biology (cell classes) or artefacts (counts, mito, ribo, stress,
  sex, batch)? If artefacts: go back (tighter QC, adjust `regress_keys`/HVG exclusions) or
  mark for Step 6. Choose `n_pcs` (thesis: 48 of 50) and `n_neighbors`.
- Details: [references/04_dimred_graph.md](references/04_dimred_graph.md).

### Step 5. Clustering, structure in cell space (`scripts/05_cluster.py`) → `05_clustered.h5ad`

- Do: Leiden (igraph flavour) on the graph at a resolution ladder (0.1 → 1.5), clustree
  (pyclustree) + a per-cluster stability score, exploratory Wilcoxon markers at a working
  resolution, dendrogram of cluster centroids, per-cluster doublet/QC summary, outlier-cluster
  flag (< 1 % of cells), optional merge map → `obs["cluster"]`.
- Inspect: clustree, marker dotplot, PHATE by resolution, per-cluster QC table.
- Decide: working resolution (start high, e.g. 1.0, then merge by clustree pooling + marker
  evidence); clusters to merge; clusters to drop as outliers/doublets (document!).
- Details: [references/05_clustering.md](references/05_clustering.md).

### Step 6. Batch assessment and integration, conditional (`scripts/06_integrate.py`) → `06_integrated.h5ad`

- When: Step 4/5 shows samples or batches separating **within** a cell class, or batch R² on
  early PCs is high. If cells of the same type from different samples already co-cluster,
  skip this step (light touch).
- Do: Harmony on the PCA (first choice, linear, fast); scVI (counts, batch key, mito
  covariate, 30 latent dims) when Harmony is insufficient or datasets are large; scib-metrics
  benchmark against a provisional label; then **re-run Steps 4–5** with `--use-rep`.
- Decide: batch covariate (technical batch, not the condition; donor only with care), method.
  Integration changes only the cell-space representation; DE in Step 8 uses raw counts and
  is unaffected.
- Details: [references/06_integration.md](references/06_integration.md).

### Step 7. Annotation, structure in gene space I (`scripts/07_annotate.py`) → `07_annotated.h5ad`

- **Primary cell typing: MapMyCells, whenever possible.** Map cells to an Allen Institute
  taxonomy with MapMyCells (Allen Brain Cell Atlas; web app at
  https://knowledge.brain-map.org/mapmycells or the `cell_type_mapper` Python package for
  local/HPC runs). Pick the taxonomy that matches species and tissue: SEA-AD / Human MTG
  (10x) for human cortex and AD cohorts, Whole Human Brain (Siletti et al.) for other human
  regions, Whole Mouse Brain (Yao et al., CCN20230722) for mouse. Prefer hierarchical
  mapping (class → subclass → supertype/cluster). Input is `layers["counts"]` (raw integer
  counts) written to an h5ad with cells × genes and Ensembl IDs (or the gene-symbol option
  the taxonomy supports); keep only cells that passed QC. Store the per-level assignments,
  bootstrapping probability and correlation in `obs` (e.g. `mmc_class`, `mmc_subclass`,
  `mmc_supertype`, `mmc_<level>_bootstrap_prob`) and the full CSV/JSON output under
  `tables/07_annotate/mapmycells/`. Record taxonomy, algorithm and version in
  `adata.uns["pipeline"]["07_annotate"]`.
- **Fall back / support** when no suitable MapMyCells taxonomy exists (other tissues or
  species, organoids, strong disease states absent from the reference), or to corroborate
  it: marker-set scores (assets/markers_human_brain.csv or a user list) summarised per
  cluster; CellTypist with established brain models (`Adult_Human_MTG`,
  `Adult_Human_PrefrontalCortex`, `Human_AdultAged_Hippocampus`; `Mouse_Whole_Brain` for
  mouse) using **our** high-resolution Leiden clusters for majority voting; optional
  scANVI/scArches mapping to a pathology-aware reference (SEA-AD) when a reference model or
  h5ad is provided. Build a consensus table per cluster (MapMyCells majority label and
  fraction, marker evidence, CellTypist label).
- Inspect: `tables/07_annotate/cluster_consensus.csv`, MapMyCells bootstrap probabilities per
  level and cluster (low values flag cells/clusters outside the reference), crosstab
  cluster × MapMyCells label, marker dotplot/heatmap, CellTypist confidence.
- Decide: curated `cluster_labels` (class → subclass/type → state) written back into
  `config.yaml` and applied to `obs["cell_type"]`. Default to the MapMyCells label at the
  deepest level with confident, cluster-consistent assignment; markers remain the final
  arbiter when they disagree, and any override must be documented. If MapMyCells was not
  used, say why in the report.
- Details: [references/07_annotation.md](references/07_annotation.md).

### Step 8. Differential expression, structure in gene space II (`scripts/08_de.py`) → tables

- Do: (a) cluster/cell-type markers with Wilcoxon on `lognorm` (descriptive, reported with
  log2FC, pct, BH-adjusted p); (b) **condition DE per cell type with pseudobulk** (sum of
  counts per sample × cell type via decoupler) and PyDESeq2 with a design built from the
  sample sheet, e.g. `~ sex + age_z + batch + condition`, Wald test + LFC shrinkage, BH FDR;
  pseudobulk PCA per cell type to justify the design.
- Inspect: pseudobulk PCA, number of samples per group, DEG counts per cell type, top genes.
- Decide: design covariates (only those that explain pseudobulk variance or are known
  confounders: sex, age, PMI, batch/study), contrast(s), minimum samples per group (≥ 3).
- Details: [references/08_differential_expression.md](references/08_differential_expression.md).
  Differential abundance (Milo on the same kNN graph, scCODA on labels) is a future step;
  pointers are in the same file.

## 5. Decision defaults

Values are starting points, chosen per the thesis and brain-tissue practice. Record every
deviation. `sc` = whole-cell scRNA-seq, `sn` = single-nucleus.

| Parameter | sc default | sn default | Notes |
|---|---|---|---|
| `qc.min_genes` | 600 | 500 | thesis: 600 unique genes (organoids) |
| `qc.min_counts` | 1200 | 1000 | thesis: 1,200–80,000 range, set per dataset |
| `qc.max_pct_mt` | 10 | 5 | thesis organoids: 3 %; nuclei should be near 0 |
| `qc.quantile_high` | 0.995 | 0.995 | per-sample upper cap on counts and genes |
| `qc.nmads` | 5 | 5 | lenient; mito handled by the absolute cap |
| `qc.min_cells_per_gene` | 4 | 4 | thesis: 4 |
| `doublets.expected_rate` | 0.008 per 1,000 cells | same | Scrublet per sample; flag only |
| `norm.target_sum` | 1e4 | 1e4 | fixed for cross-dataset consistency |
| `norm.n_top_genes` | 3000 | 3000 | 2000–4000; batch-aware `seurat_v3` |
| `norm.regress_keys` | `[pct_counts_mt, cc_diff]` | same | `[]` to keep cell cycle |
| `pca.n_comps` | 100 | 100 | inspect; thesis used 50–100 |
| `graph.n_pcs` | 50 | 50 | thesis: 48 |
| `graph.n_neighbors` | 20 | 20 | thesis k.param = 20 |
| `cluster.resolutions` | 0.1,0.2,0.4,0.6,0.8,1.0,1.5 | same | thesis 0.2–0.8; brain often needs 1.0+ |
| `cluster.outlier_fraction` | 0.01 | 0.01 | thesis: outlier clusters < 1 % |
| `de.min_samples_per_group` | 3 | 3 | pseudobulk needs replicates |

## 6. Reporting

At the end (or when stopping early) write `outdir/REPORT.md` with: datasets and samples;
thresholds used per sample and cells removed; normalisation and regression choices; PCA
diagnostics verdict; graph parameters; resolution ladder and merge decisions; integration
verdict (and why); MapMyCells taxonomy/algorithm/version (or why it was not used);
annotation table with evidence; DE design, contrasts and DEG counts;
open questions. Keep it factual and short; link figures and tables.

## 7. Pitfalls specific to this workflow

- **Neurons vs glia.** Neuronal nuclei carry several-fold more UMIs/genes than glia. A single
  upper threshold removes neurons; use per-sample quantiles and re-check per cluster.
- **Nuclei and mitochondria.** mt-reads in nuclei are cytoplasmic carry-over; a sample whose
  MAD-derived mito threshold is far above 5 % has a prep problem, not interesting biology.
- **Doublets.** The thesis explored scDblFinder and did not remove doublets when calls were
  few and spread uniformly. Flag, look at per-cluster doublet scores after Step 5, then decide.
- **Batch ≠ condition.** In case-control cohorts the donor carries the condition. Correcting
  on donor can erase disease signal in cell space. Correct on technical batch when possible,
  keep DE on raw counts with a replicate-aware design.
- **Double dipping.** Marker p-values from clusters are descriptive. Condition effects need
  pseudobulk with real replicates.
- **PHATE from a graph.** Pass the scanpy connectivities with `knn_dist="precomputed_affinity"`
  (the zero diagonal would otherwise be auto-detected as a distance matrix).
- **Gene identifiers.** Harmonise to one symbol set (and keep Ensembl IDs) before
  concatenating datasets; mouse data need `mt-`/`Rp[sl]` prefixes and title-case gene sets.
- **Cross-dataset consistency.** Use the same `target_sum`, gene filters and marker sets for
  every dataset so the future comparison is not confounded by preprocessing. Map every
  dataset to the **same** MapMyCells taxonomy and version so labels are directly comparable.
- **MapMyCells inputs.** Give it raw counts, not `lognorm` or scaled values, and check gene
  identifier overlap with the taxonomy before trusting results (low overlap → poor mapping).
  A reference label is a nearest match, not proof: disease-associated or novel states absent
  from the taxonomy are forced onto the closest type, so check bootstrap probabilities and
  markers.

## 8. Files in this skill

- `references/00_philosophy.md` – the thesis/paper approach, what is kept and what changes.
- `references/01_loading.md` … `08_differential_expression.md` – per-step details, code
  snippets, decision rules, caveats.
- `references/bibliography.md` – citations with DOIs.
- `assets/cell_cycle_cardoso_thesis_mouse.tsv` – the thesis cell-cycle gene set (s, g2m, g1).
- `assets/cell_cycle_tirosh2016.csv` – the Tirosh/Seurat list (updated symbols), alternative.
- `assets/markers_human_brain.csv` – canonical human brain cell-type and state markers.
- `assets/sample_sheet_template.csv` – required metadata columns.
- `scripts/environment.yml`, `scripts/config_template.yaml` – environment and config.
- `scripts/scrna_lib.py` – shared helpers (loading, QC rules, PHATE-from-graph, stability).
- `scripts/01_load.py` … `08_de.py` – one script per step; all accept `--config`, `--input`,
  `--output` (`04` also `--use-rep`/`--skip-pca`, `08` also `--mode`).

## 9. Verification status of the scripts

The scanpy-only paths (loading h5ad/csv, QC rules, sex check, normalisation, HVGs, cell-cycle
scoring, regression/scaling, PCA diagnostics, kNN graph, UMAP, Leiden ladder, stability,
markers, dendrogram, marker-set scoring, consensus table, Wilcoxon markers) were exercised on
a synthetic three-sample dataset. Paths that need optional packages (PHATE from the graph,
pyclustree, Scrublet's automatic threshold, MapMyCells/`cell_type_mapper`, CellTypist,
scANVI mapping, Harmony/scVI,
scib-metrics, decoupler + PyDESeq2) follow the current documentation of those packages but
were not executed; they fail soft with a logged message (DE on conditions fails hard, by
design, if decoupler/PyDESeq2 are missing). The MapMyCells wrapper in `07_annotate.py`
(query export with Ensembl IDs, CLI call, CSV parsing into `obs["mmc_<level>"]`, consensus
and auto labels) was tested against a stub CLI that writes the documented output format;
the real `cell_type_mapper` and the Allen reference files have not been run. Run the first
dataset step by step and read the logs.
