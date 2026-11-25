# Comparison of three scRNA-seq skill sets for Alzheimer's disease re-analysis

*CDC26 Project 6 · branch `SKILLS` · review date 2026-11-13*

## Summary

Three agent skill sets were deployed to re-analyse published Alzheimer's disease (AD)
single-nucleus/single-cell RNA-seq datasets on NEMO. They differ less in their choice of
core tools (all three are Python/scanpy at heart) than in **how much they constrain the
agent** and **where they place the unit of inference**.

| Arm | Plugin | What it is | One-line verdict |
|---|---|---|---|
| **Best practices** | `scrnaseq-best-practices` (`SKILLS/skills_fable5.1`) | Agent-written, literature-driven guidance (8 stage references, helper scripts, templates), Python or R. No human priors. | Statistically the most rigorous text, but generic: no brain/AD content, PBMC/immune examples, and no loader for heterogeneous GEO inputs. The agent writes most of the code itself. |
| **Custom** | `scrnaseq-custom` (`SKILLS/skills_custom`) | Human-primed (thesis + Cell 2023 approach), agent-iterated. Opinionated scverse workflow with 8 step scripts and a config. | The only arm with AD/brain-specific choices (SEA-AD/MapMyCells, brain CellTypist models, nuclei QC, pathology covariates). Highest technical risk is in its own code: multi-donor inputs, covariate handling and memory at 0.5–2M nuclei. |
| **ClawBio** | `clawbio` (upstream, pinned `c0fd951`; prompts in `SKILLS/skills_clawbio`) | Third-party library of 100+ skills. Single-cell route = `scrna-orchestrator` + `scrna-embedding` one-command CLIs. In-house `scrna-ingest` skill was added and removed on 2026-11-12. | Fast and reproducible as a black box, but statistically unsafe for cohort AD data: global QC, Scrublet across samples, immune CellTypist model by default, and condition "contrastive markers" by cell-level Wilcoxon (pseudoreplication). No AD/brain awareness. |

**Most important findings**

1. **Unit of replication.** Best practices and Custom both run condition DE on pseudobulk with
   donors as replicates. ClawBio has no sample-level DE. Its "contrastive markers" compare
   diagnosis groups cell by cell, which inflates false discoveries with cell number (Squair
   et al. 2021). Every run stopped at annotation, so this, the largest methodological
   difference, **was never exercised**.
2. **Brain-appropriate annotation.** Only Custom points the agent at brain references by
   default (MapMyCells SEA-AD/Whole Human Brain, brain CellTypist models). Best practices'
   worked examples use `Immune_All_Low` and SingleR HPCA. ClawBio defaults to
   `Immune_All_Low`. Without explicit agent judgement, two of three arms label nuclei with
   an immune model.
3. **Per-sample processing.** Best practices and Custom do QC, doublet calling and HVG
   selection per sample/batch. ClawBio does all of these globally, with default mito ≤ 20%
   (too permissive for nuclei) and Scrublet on the merged object.
4. **AD biology is mostly absent.** None of the three addresses known snRNA-seq caveats
   in AD: under-detection of microglial activation genes in nuclei, selective neuronal
   vulnerability driving composition-confounded DE, continuous pathology covariates,
   region specificity, and post-mortem covariates. Custom covers the most (Braak/CERAD,
   PMI, region, SEA-AD), but mostly in metadata, not in analysis decisions.
5. **The comparison itself has confounds.** The prompts differ between arms, the custom
   prompts point at a non-existent path, plugin versions were not recorded per run, and the
   ClawBio ingest skill disappeared mid-experiment (see §6).

---

## 1. What was compared and how

| Item | Source |
|---|---|
| Best-practices skill | `SKILLS/skills_fable5.1/skills/scrnaseq-analysis/` (merged from `claude/scrnaseq-best-practices-384bf8`) |
| Custom skill | `SKILLS/skills_custom/skills/scrnaseq-analysis-custom/` (from `skill_custom`) |
| ClawBio skills | upstream `github.com/ClawBio/ClawBio` @ `c0fd951` (`scrna-orchestrator`, `scrna-embedding`, `bio-orchestrator` routing). The `skill_clawbio` branch holds only `prompt.history.md`. |
| ClawBio ingest | `scrna-ingest` (team-written, commit `502c7d8`, removed in `0435624` on 2026-11-12), read from git history |
| Prompts | `SKILLS/skills_clawbio/prompt.history.md`, `SKILLS/skills_custom/PROMPTShistory.md`. No prompt file is committed for the best-practices arm. |

Method: static review only. Instruction text (`SKILL.md` and `references/`) was read in full
for each arm and scored for topic coverage. Two independent code reviews read every script
and verified each finding against the code. A few findings were checked by running small
snippets (decoupler/formulaic behaviour, list mutation, integer-detection simulation). Each
finding is labelled *confirmed* (verified in code or by execution) or *plausible*
(follows from the code but was not executed). No analysis outputs on NEMO were inspected.
This report evaluates the skills, not the results they produced.

---

## 2. Approach and framework side by side

| Dimension | Best practices | Custom | ClawBio |
|---|---|---|---|
| Authorship / priors | Agent from literature (sc-best-practices, OSCA, benchmarks) | Humans (Cardoso, Arif) primed; agent iterated; thesis + Qin & Cardoso Rodriguez 2023 take precedence over field defaults | Third-party (Y. Zhao for scRNA skills); ingest by CDC26 team |
| Form | Guidance-first: stage references, decision log, report template, helper scripts, templates to copy | Guidance + 8 runnable step scripts + YAML config (semi-pipeline with checkpoints) | One-command CLI pipelines with a report; little decision guidance |
| Language | Python **or** R (Seurat v5, Bioconductor) | Python/scverse; R only if no equivalent | Python (scanpy, scvi-tools) |
| Loading | Guidance per platform; no loader | `01_load.py` (10x, CellBender, h5ad, loom, csv, rds) + sample sheet | h5ad or 10x mtx only (`scrna-ingest` for rds/csv removed) |
| Cell calling / ambient | emptyDrops, CellBender, SoupX, DecontX; "not optional" | CellBender upstream, recommended for sn; otherwise note it | None |
| Cell QC | Per sample, 5 MADs; mito > 3 MADs **and** > 8% | Per sample: floors (sn 500 genes / 1000 UMI) + 0.995 quantile cap; MAD flagged, not applied; mito cap 5% (sn) | Global: ≥ 200 genes, mito ≤ 20% |
| Doublets | scDblFinder/Scrublet per sample, platform rate; remove after inspection | Scrublet per sample; flag only, revisit after clustering | Optional Scrublet on merged object, default rate; removal |
| Normalisation | Shifted log at median depth; Pearson residuals/SCT v2 as alternatives | Shifted log, fixed 1e4 for cross-dataset consistency | log1p, 1e4 |
| HVGs | 2,000, `seurat_v3` on counts, per batch | 3,000, `seurat_v3(_paper)` on counts, batch-aware, mt/ribo/hb excluded | 2,000, `seurat` on log data, no batch key |
| Regression | None by default | **Mito % + cell-cycle difference (S−G2M) by default** | None |
| PCA / graph | 50 PCs (30–50 used), k 15–20 | 100 PCs, 50 used, k 20, PC-vs-QC/batch diagnostics | 50 PCs, k 15 (or `X_scvi`) |
| Visualisation | UMAP, display only | **PHATE from the same kNN graph**; UMAP optional | UMAP |
| Clustering | Leiden at several resolutions; clustree, bootstrap Jaccard, scSHC | Leiden ladder 0.1–1.5, pyclustree, stability score, merge map, < 1% outlier rule | Leiden, single resolution 1.0 |
| Integration | Only if needed; Harmony or scVI/scANVI; scib-metrics | Only if needed; Harmony first, scVI (30 latent, mito covariate); scib-metrics | scVI (10 latent, 20 epochs); batch entropy + silhouette only |
| Annotation | Reference + markers + curation; Cell Ontology; type vs state | **MapMyCells (SEA-AD / Whole Human Brain) primary**; markers; brain CellTypist models; optional scANVI to SEA-AD; consensus table | CellTypist (default `Immune_All_Low`) cluster majority |
| Condition DE | Pseudobulk: edgeR QL, DESeq2, limma-voom; dreamlet for repeated measures; rules for n = 2 / n = 1 | Pseudobulk + PyDESeq2, z-scored covariates, LFC shrinkage | **Cell-level Wilcoxon between obs groups** |
| Differential abundance | Named as next step | Future step (Milo on the same graph, scCODA) | None |
| Provenance | Decision log, report template, pinned versions, seeds | `uns["pipeline"]` JSON per step, `summary.json`, env file, seeds | Reproducibility bundle (commands, env, checksums) |
| Execution status | `qc_utils` self-test; templates not run end-to-end | scanpy paths tested on synthetic data; MapMyCells, CellTypist, scVI, DE paths not run | Upstream tests + demo |

### Topic coverage in the instruction text

Lines matching each topic in `SKILL.md` + `references/` (ClawBio: the two scRNA `SKILL.md` files
plus the `scrna-ingest` `SKILL.md`). These counts measure emphasis, not quality.

| Topic | Best practices | Custom | ClawBio |
|---|---:|---:|---:|
| Ambient RNA (SoupX/CellBender/DecontX) | 49 | 19 | 4 |
| Empty droplets / cell calling | 23 | 0 | 1 |
| Doublets | 64 | 34 | 18 |
| Pseudobulk | 46 | 18 | 0 |
| Mixed models / random effects | 12 | 0 | 0 |
| Harmony | 32 | 14 | 0 |
| scVI / scANVI | 35 | 29 | 44 |
| CellTypist | 9 | 18 | 15 |
| MapMyCells / SEA-AD / Allen | 0 | 52 | 0 |
| AD terms (Alzheimer, amyloid, tau, Braak, CERAD, APOE) | 5 | 30 | 2 |
| Microglia / DAM | 0 | 7 | 0 |
| Post-mortem / PMI | 0 | 4 | 0 |
| Brain region | 0 | 7 | 0 |
| Composition / differential abundance | 14 | 20 | 0 |
| Cell Ontology | 4 | 0 | 0 |

---

## 3. Technical blindspots

Severity is the effect on an autonomous run over AD cohorts of 10⁵–2×10⁶ nuclei in
mixed GEO formats.

### 3.1 Custom (`scrnaseq-custom`)

| Sev. | Where | Defect | Consequence | Status |
|---|---|---|---|---|
| High | `scripts/01_load.py:144-160` | One sample-sheet row = one sample; sheet columns overwrite per-cell `obs` (blanks become `""`) | A combined multi-donor GEO object becomes one "sample". Per-sample QC and Scrublet pool the cohort, existing donor/diagnosis columns are wiped, and DE skips every cell type with only a log line | confirmed |
| High | `scripts/03_normalise.py:101-124` | Dense regressed+scaled HVG matrix stored in `obsm["X_hvg_scaled"]` and written to every later checkpoint; `X` = `lognorm` duplicate | ~12 GB per 1M cells × 3,000 HVGs in memory and in every h5ad; OOM or very slow writes at 1–2M nuclei | confirmed (sizes estimated) |
| High | `scripts/08_de.py:103-108` | Missing numeric covariates silently set to the mean; non-`_z` variables forced to categories | "90+" ages become z = 0; PMI/RIN/Braak become one level per value giving a rank-deficient design | confirmed |
| High | `scripts/07_annotate.py:73-78`, `01_load.py:49-59` | MapMyCells needs `var["ensembl_id"]`; symbol-only inputs raise, are caught, and annotation falls back to CellTypist; gene overlap with the taxonomy is never checked | The headline annotation method is silently skipped or maps poorly on csv/rds inputs | confirmed / effect plausible |
| Med | `scrna_lib.py:140-141` | `integration.batch_key` falls back to `sample_key` | Harmony corrects on donor, contradicting SKILL.md's own "batch ≠ condition" rule; can erase AD signal in cell space | confirmed |
| Med | `scrna_lib.py:63`, `03_normalise.py:75-78` | Mouse thesis cell-cycle list upper-cased for human; `cc_diff` regressed by default on post-mitotic nuclei; `phase` from score sign | Neurons labelled "Cycling"/"M-phase"; regression of noise into the PCA input | confirmed |
| Med | `01_load.py:49-55` → `scrna_lib.py:268` | Ensembl-ID `var_names` kept with a warning; `^MT-` etc. match nothing | `pct_counts_mt` = 0, mito cap and HVG exclusions silently off | confirmed |
| Med | `01_load.py:171` | Outer join fills absent genes with 0 | Study-specific gene absence looks like zero expression; spurious HVGs/DE when study ~ condition | confirmed |
| Med | `08_de.py:65-115` | Donor fallback to library key; no confounding/rank check; exact-match contrast levels; BH per cell type only | Pseudoreplication risk; `Control` vs `control` skips every cell type | confirmed |
| Med | `06_integrate.py:62-63` | `Benchmarker.benchmark()` outside `try` | scib/JAX failure crashes after training, no checkpoint | confirmed |
| Med | `scrna_lib.py:443-457`, `07_annotate.py:198-211` | Set intersections for stability; dense CellTypist copy | Hours or OOM at 1M+ cells | plausible |
| Med | `07_annotate.py:145-162` | `cell_type_mapper` CLI flags never run against the real tool | First real run may fail | plausible |
| Low | `02_qc.py:63`, `scrna_lib.py:106`, `02_qc.py:159` | 0.995 quantile cap removes the largest neurons; `^HB[^P]` hits HBEGF/HBS1L; Scrublet rate wrong for pooled lanes | Small biases | confirmed |
| Low | prompts / SKILL.md | SKILL.md says three QC rules are applied (MAD only flagged) and says to "check gene overlap" (code doesn't) | Agent over-trusts outputs | confirmed |

Strengths to keep: raw counts handled correctly at every step (`seurat_v3` on counts,
Scrublet per sample on counts, pseudobulk sums `counts`, MapMyCells gets raw counts); a guard
against covariates that vary within a sample; flag-then-filter QC with per-sample threshold
tables; a correct PHATE-from-graph call (`knn_dist="precomputed_affinity"`); seeds and
per-step provenance throughout.

### 3.2 Best practices (`scrnaseq-best-practices`)

| Sev. | Where | Defect | Consequence | Status |
|---|---|---|---|---|
| High | `scripts/python/pseudobulk_pydeseq2.py:70-74` | `covariates.remove(cv)` mutates the caller's list | Once `sex` is constant in one cell type it is dropped for **all later** cell types | confirmed (executed) |
| Med | `pseudobulk_pydeseq2.py:48-81` | Unused categorical levels survive subsetting (decoupler 2.x); NA covariates dropped row-wise by formulaic | False "confounded" skips (e.g. a batch lacking a cell type); design/sample mismatch with NA PMI/APOE | confirmed / NA path plausible |
| Med | `pseudobulk_pydeseq2.py:63`, `references/07:183` | Uses `psbulk_n_cells`; decoupler 2.x writes `psbulk_cells` | Cells-per-pseudobulk never reported, though SKILL.md promises it | confirmed |
| Med | `workflow_template.py:184-196`, `references/06:139`, `workflow_template_seurat.R:125` | PBMC markers, `Immune_All_Low`, SingleR HPCA (no oligodendrocyte/OPC/microglia labels) as worked examples; `download_models` needs network | An agent copying templates mislabels brain nuclei | confirmed |
| Med | `workflow_template.py:213`, `.R:148` | Pseudobulk by `sample`, not donor; no blocking | Multi-region/multi-library donors pseudoreplicated | confirmed |
| Med | `qc_utils.py:41-42`, `qc_utils.R:30` | MAD = 0 → nothing flagged; `^MT-` match fails on Ensembl IDs | Mito filter silently off in nuclei | plausible |
| Med | `workflow_template.py:118-120,192` | Dense scaling; full `adata.copy()` | OOM at 2M nuclei | confirmed |
| Low | `workflow_template.py:33-41` | Defaults `IS_NUCLEI=False`, `BATCH_KEY="sample"` | Integration on donor can merge disease states | confirmed (references warn) |
| Low | SKILL.md vs code; `pseudobulk_edger.R:38,64` | "TMM" claimed for Python (uses DESeq2 size factors); `filterByExpr` ignores covariates; integer check on column 1 only | Minor | confirmed |
| Gap | whole skill | No loader for mixed GEO formats (Seurat rds, dense csv, multi-donor h5ad); nothing brain-specific | The agent improvises the riskiest step (input harmonisation) | confirmed |

Strengths to keep: per-sample doublets with platform-derived rates; per-sample MAD QC;
`seurat_v3` HVGs on counts with `batch_key`; pseudobulk with replicate checks
(< 2 stops, < 3 warns), rank and residual-df checks, correct PyDESeq2 shrink coefficient,
edgeR QL with `legacy=FALSE`; a decision log that forces every threshold to be recorded;
explicit guidance for n = 2 and n = 1 designs.

### 3.3 ClawBio (`scrna-orchestrator`, `scrna-embedding` @ `c0fd951`)

| Sev. | Where | Defect | Consequence | Status |
|---|---|---|---|---|
| High | `scrna_orchestrator.py:600-825` | "Contrastive markers" = cell-level Wilcoxon between `obs` groups (dataset-wide and within cluster); no pseudobulk anywhere | AD vs control yields thousands of donor-driven "significant" genes | confirmed |
| High | `scrna_orchestrator.py:433-439` | Scrublet on the merged object, no `batch_key`, default rate | Doublets called across captures; wrong per-library rate | confirmed |
| High | `scrna_orchestrator.py:53` | `DEFAULT_CELLTYPIST_MODEL = "Immune_All_Low"`; only ≥ 1 gene overlap required | Neurons and glia get T-cell/monocyte labels that become cluster majorities | confirmed |
| Med-high | `clawbio/common/scrna_io.py:23-68` | Integer check samples zeros in dense X; counts only in `.raw` are never checked | Dense log data (90% zeros) passes as counts; GEO h5ad with counts in `.raw` rejected | confirmed (simulation) |
| High at scale | `scrna_embedding.py:498-520` | Per-cell Python loop + full `silhouette_score` (O(n²)); entropy normalisation capped by k; no bio-conservation metric | Hours or OOM at 2M nuclei; rewards over-correction | confirmed |
| Med | `scrna_embedding.py:1117-1118`, `:233`, `scrna_orchestrator.py:469` | `max_epochs=20`, `latent_dim=10` regardless of n; HVGs without batch key; `--batch-key` optional, unchecked against diagnosis | Undertrained scVI; donor-driven HVGs | confirmed |
| Med | `qc_filter` in both | Global min 200 genes, mito ≤ 20%; no per-sample QC; Ensembl IDs → 0% mito silently | Lenient for nuclei; neuron/glia depth differences ignored | confirmed |
| Med | both scripts | ~8 full-matrix copies plus dense scaling | OOM at 2M nuclei | confirmed |
| Low | `bio-orchestrator/SKILL.md:98` | Routes `.rds` to scrna-orchestrator (cannot read it) and `.csv` to an unrelated skill | Mis-routing on GEO formats | confirmed |

**`scrna-ingest`** (removed, `502c7d8`). It is careful about orientation, Seurat v2–v5 split
layers (base R) and one-to-one metadata matching. Its weaknesses:

- When `X` fails the integer test it falls back to any integer layer, including
  `spliced`. For snRNA-seq that discards the intronic reads.
- `--allow-non-integer` can accept log data.
- Prefix matching maps `AD12_x` to `AD1`.
- It cannot join sample metadata on `orig.ident` or a donor column inside a single object.
- Numeric annotation columns in dense tables become matrix data.

ClawBio strengths to keep: a deterministic CLI with a reproducibility bundle; model
downloads disabled at runtime; correct CellTypist input (1e4 + log1p); rejection of negative
values and sparse log data.

---

## 4. Biological blindspots in AD brain data

| Blindspot | Why it matters in AD | Best practices | Custom | ClawBio |
|---|---|---|---|---|
| **Microglial activation is under-detected in nuclei** (Thrupp et al. 2020, *Cell Rep*) | DAM/activation genes are largely cytoplasmic; snRNA-seq under-reports them, so "no microglial response" may be technical | not mentioned | not mentioned (DAM named as a state to label) | not mentioned |
| **Selective neuronal vulnerability and neuron loss** (e.g. RORB⁺ entorhinal excitatory neurons, Leng et al. 2021; SST interneurons in SEA-AD) | Composition shifts confound pseudobulk DE at coarse labels and drive DA | composition warned generically | DA deferred; quantile cap trims large neurons | none |
| **Pathology as a continuum** (Braak, CERAD, ADNC, SEA-AD pseudoprogression; "controls" with high pathology) | Binary AD/control loses power and mixes intermediate stages; clinical vs neuropathological diagnoses differ between studies | generic covariates | Braak/CERAD/APOE in sample sheet; ordinal vs factor left to the user; code mishandles non-numeric values | none |
| **Brain region** (EC, hippocampus, PFC, MTG) | Cell-type composition, references and AD stage-dependence are region-specific; SEA-AD taxonomy is MTG | none | region column; region-specific CellTypist models; MTG default may misfit EC/hippocampus | none |
| **Post-mortem covariates** (PMI, RIN, agonal state, pH) | Strong stress/hypoxia signatures confounded with diagnosis | stress/IEG genes flagged in DE | PMI as covariate; RIN/agonal not mentioned | none |
| **Ambient RNA from neurons/oligodendrocytes in nuclei** | Neuronal (SNAP25, SYT1) or oligodendrocyte (PLP1, MBP) transcripts in glial clusters create false DE; GEO usually has filtered matrices only, so CellBender is rarely possible | strong, including DecontX fallback | CellBender upstream only; fallback is "note and watch" | none |
| **Disease states absent from references** (DAM, DAA, disease-associated oligodendrocytes) | Reference mapping forces them onto the nearest healthy label | warned | warned; `cell_state` from markers | none |
| **Sex, APOE, age** (women over-represented, "90+" censored ages) | Major AD modifiers and confounders | sex/stress gene checks | sex check; APOE listed; "90+" bug | none |
| **Mouse models alongside human** (5xFAD, APP/PS1) | Orthology, different cell states, mt- prefixes | none | `species` column; orthology deferred | partial (upper-casing catches `mt-`) |
| **Cross-study ground truth** (the project's stated goal) | Consistent findings need harmonised labels and per-study inference then meta-analysis, not pooled cells | out of scope | same MapMyCells taxonomy everywhere; meta-analysis deferred | none |
| **Cell cycle in post-mitotic tissue** | Regressing S−G2M on neurons removes noise only; proliferating microglia/OPCs are rare | not regressed (good) | regressed by default | not regressed |

---

## 5. Strengths by arm (what to carry forward)

- **Best practices**: the statistical backbone. Pseudobulk with explicit replicate rules,
  mixed-model options (dreamlet, `duplicateCorrelation`), ambient/empty-droplet handling, a
  decision log, R and Python parity.
- **Custom**: domain fit. SEA-AD/MapMyCells annotation with consensus tables, nuclei-aware
  QC defaults, a sample sheet with AD covariates, a single graph shared by Leiden, PHATE and
  future Milo, and per-step provenance in the object.
- **ClawBio**: engineering. Deterministic CLIs, reproducibility bundles, input guardrails,
  and the (removed) ingest skill's robust Seurat/rds reader.

---

## 6. Confounds in the comparison experiment

1. **The prompts are not equivalent.** The custom-arm prompts ask for metadata
   harmonisation across studies and for study/technology columns. The ClawBio prompts do not.
   No best-practices prompt is committed.
2. **The custom prompts point at the wrong location.** They name
   `SKILLS/skills_custom/skills/SKILL.md`, which does not exist (the real file is
   `skills/scrnaseq-analysis-custom/SKILL.md`), and "the scrnaseq_custom plugin" (the real
   name is `scrnaseq-custom`). Agents may have loaded the skill late, or not at all.
3. **Every run stops at annotation.** DE and differential abundance, where the arms differ
   most (pseudobulk vs cell-level), were never exercised.
4. **Versions were not recorded.** The ClawBio commit used for each run is not in the
   repo. `scrna-ingest` existed only between 09:53 and 11:38 UTC on 2026-11-12, so ClawBio
   runs may differ in loader availability.
5. **Prescriptiveness differs.** Custom ships scripts, Best practices ships guidance, and
   ClawBio ships black-box CLIs. Differences in outcome mix method choice with how much the
   agent improvised.

---

## 7. Recommendations

Priority order:

1. **ClawBio arm**: forbid `--contrast-groupby` on condition-level variables, or add a
   pseudobulk step. Make Scrublet per sample (`batch_key`). Require an explicit brain
   CellTypist model. Set nuclei QC defaults (mito ≤ 5%).
2. **Custom `01_load.py`**: support a per-row `split_by` obs column for multi-donor objects
   and never overwrite existing per-cell obs. Fall back to symbols, and log gene overlap with
   the MapMyCells taxonomy.
3. **Custom `08_de.py`**: declare numeric covariates explicitly; parse "90+"; fail or warn
   loudly on NA; check rank and confounding; normalise the case of contrast levels.
4. **Custom memory and defaults**: keep a sparse or PCA-only representation instead of
   `X_hvg_scaled`; set `regress_keys: []` as the snRNA-seq default; require an explicit
   integration `batch_key`.
5. **Best practices**: fix the covariate-list mutation, unused category levels and the
   `psbulk_cells` name. Pseudobulk by donor. Replace the immune examples with brain models
   (or a "choose by tissue" table).
6. **All arms: one shared AD reference** (e.g. `references/ad_brain.md`) covering nuclei
   microglia under-detection, composition/vulnerability, pathology covariates, region,
   post-mortem covariates, ambient fallback when only filtered matrices exist, and
   cross-study meta-analysis.
7. **Experiment design**: use identical prompts across arms (only the plugin differs);
   record plugin name and commit SHA in each `actions_reasons_log.txt`; include a
   pseudobulk DE stage; score outputs against a shared rubric.

---

## 8. Changes made on the `SKILLS` branch

- Merged `claude/scrnaseq-best-practices-384bf8` and `skill_clawbio` into a new `SKILLS`
  branch based on `skill_custom`.
- `.claude-plugin/marketplace.json` now lists all three arms consistently (`$schema`,
  `displayName`, `author`, `category`, `tags`). ClawBio is pinned by URL and SHA
  (`c0fd951`) because the repo holds only its prompts. Validated with
  `claude plugin validate`.
- `.claude/sandbox.local.json` (machine-specific) is untracked again, as intended by
  `5ad5b38`. Tracked `__pycache__/*.pyc` and `.DS_Store` were removed from the index and
  added to `.gitignore`.
- Reports: this file and `skills_comparison_report.html`. The session logs are in
  `session_logs/`.
