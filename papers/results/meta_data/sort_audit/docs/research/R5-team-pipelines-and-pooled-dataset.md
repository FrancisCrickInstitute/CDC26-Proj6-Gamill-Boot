# R5: what the team's pipelines have produced, and where the pooled dataset is

Research report for the sort audit. Brief: `docs/prompts/research/R5-team-pipelines-and-pooled-dataset.md`.

- **Checked:** 2026-11-13, 08:43 to 09:19 UTC, read-only, through `ssh nemo` and `gh`.
- **Share root:** `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot`. Every path below is relative to it unless it starts with `/`.
- **How:** folder listings, small text files (logs, scripts, configs, summary JSON and CSV tables, job logs), `squeue` and `sacct`. No data object was opened. Nothing was written on NEMO. `env/.env` was not read. The teams' Claude session transcripts (`*.jsonl`, owner-only permissions) were not read. Small text files were copied to this session's temporary folder on the Mac for reading.
- **How to read the evidence marks:** **(L)** a team's `actions_reasons_log.txt`; **(S)** a script that the log says ran; **(J)** a summary JSON or CSV table the pipeline wrote; **(I)** the output of a teammate's own inspection job, which opened the object and printed its `obs` columns (`evals/tech_eval_test/technical_evals/inspect-runs-63966782.out` and `inspect-runs-63966842.out`); **(ls)** a listing. Where a schema rests only on (S), the object itself has not been looked at by anyone I can cite, and I say so.

---

## 1. Short answers

1. **No file on the share or in the repository calls anything "the pooled dataset" or describes a pool of unsorted studies.** I searched all eleven run logs, the `evals/` folder, the repository `README.md`, `project_submission.md`, the prompt history on `skill_custom`, the units-of-study notes on `interface-branch`, and the title, body and comments of every pull request and issue (numbers 1 to 27).
2. **My best identification is the six-study pool that leaves out GSE263468.** All three teams built one overnight, and all three are finished. The one that fits our needs best is `results/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad` (401,767 nuclei × 35,707 genes).
3. **GSE263468 was left out because it is the largest dataset, not because it is sorted.** So the pool is not a pool of unsorted studies: it still contains GSE327289, which is a NeuN−/OLIG2− sort (36,935 of the 401,767 nuclei).
4. **The `sort_fraction` column is carried through** to the final merged objects of `skills_custom/TIER1` and `skills_custom/TIER1n2`, and of `fable5.1_skill/TIER1` and `fable5.1_skill/TIER1_TIER2` (I). The six-study pools record the sort under other names (`nuclei_enrichment`, `enrichment`), and the ClawBio six-study object has no sort column at all.
5. **For the positive test, a seven-study object is a better input than the six-study pool,** because it holds the NeuN-sorted nuclei and the unsorted studies under one set of QC rules and one label set, with a per-cell sort field. That object is `results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` (831,505 nuclei).
6. **For the negative test, raw-count objects with every deposited cell exist for two sorted datasets** (GSE263468 and GSE327289). Every one of them reveals the sort. A blinded copy has to be made. Three more sorted datasets are on NEMO as raw GEO files only; no team has loaded them.
7. **The team has drafted a cell-type vocabulary and a marker panel** for its own evaluation, in `evals/tech_eval_test/technical_evals/`. The vocabulary is built on the Cell Ontology classes from pull request #8. Both are marked as drafts.

---

## 2. The pooled dataset

### 2.1 What I read

The three teams each started a run without GSE263468 within 15 minutes of each other on 2026-11-12:

| Team folder | Run folder | First log entry | Finished | Final object |
|---|---|---|---|---|
| `results/skills_custom/` | `TIER1n2excGSE263468/` | 15:20 | 22:20 | `final/TIER1n2excGSE263468_annotated.h5ad` |
| `results/fable5.1_skill/` | `TIER1_TIER2_nobig/` | 15:15 | 22:58 | `objects/06_annotation/06_final_annotated.h5ad` |
| `results/clawbio_skill/` | `TIER1_TIER2_EXCLUDING_GSE263468/` | 15:30 | 00:32 (13 Nov) | `data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad` |

All three cover the same six studies: GSE243292, GSE303823, GSE284141 (Tier 1) and GSE327289, GSE138852, GSE287652 (Tier 2).

**Why GSE263468 was left out.** Three pieces of evidence, all pointing to size:

- Repository, branch `skill_custom`, commit `c7e3a703` (2026-11-12 17:18 UTC), which added the prompt for this run. Its message is: "Addition of more prompts to run TIER 1 and TIER 2 together excluding the largest dataset".
- The fable5.1 folder is named `TIER1_TIER2_nobig`.
- The ClawBio log gives no reason: "GSE263468 (Tier 1) is EXCLUDED on user instruction and is not read at any step." The skills_custom log likewise: "Studies: GSE243292, GSE303823, GSE284141, GSE327289, GSE138852, GSE287652 (GSE263468 explicitly excluded)."

The prompt itself (`SKILLS/skills_custom/PROMPTShistory.md`, "Prompt 3", branch `skill_custom`) is the same as the seven-study prompt with GSE263468 removed from the list of studies. It does not mention sorting.

**None of the three logs treats sorting as a reason to include or exclude a study.** All three keep GSE327289, and all three describe it as sorted. For example, skills_custom: "GSE327289 inferior temporal gyrus BA20, NeuN-/OLIG2- FACS vascular/immune-enriched nuclei".

### 2.2 What I infer

Mrinal was told to expect "the pooled dataset" of unsorted studies, "fully normalised", on the morning of 13 November. The six-study runs were started on the afternoon of the 12th and were due to finish overnight. A teammate describing them could reasonably have said "the pool without the big NeuN-sorted dataset". I think that is what was meant. This is an inference. Nothing written confirms it, and I was not allowed to ask.

Which of the three versions was meant cannot be decided from the files.

### 2.3 Best identification

**`results/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad`**

- 401,767 nuclei × 35,707 genes, 10.4 GB, written 2026-11-12 21:57 UTC. (L): "STEP 08 finalise RESULT (job 63953161, 12 min): final/TIER1n2excGSE263468_annotated.h5ad (401,767 x 35,707; 10.4 GB)."
- Normalisation: counts per 10,000 and `log1p`. Raw counts kept. (J, `report/report_spec.yaml`, HTML tags removed): "raw counts in layers['counts'], log-normalised in X/layers['lognorm'], Harmony, PHATE and UMAP embeddings".
- Nuclei per study in the object (J, `tables/final_counts_cell_type_x_study.csv`, column sums): GSE243292 121,693; GSE284141 125,952; GSE303823 83,828; GSE327289 36,935; GSE287652 22,027; GSE138852 11,332.
- The `obs` columns are written down (J, `tables/08_final/summary.json`, key `obs_columns`). They include `study`, `donor_id`, `sample_id`, `nuclei_enrichment`, `brain_region`, `chemistry`, `cell_class`, `cell_type`, `cell_state`, `mmc_class`, `mmc_subclass`, `mmc_supertype`, `qc_recommended_keep`.

Why this one over the other two versions: it keeps every donor and diagnosis, it flags doubtful nuclei instead of deleting them, it has a sort field, and it carries per-nucleus MapMyCells labels on the Allen SEA-AD taxonomy. Section 3.1 compares the three.

**Three things about it that matter for us:**

1. **It is not unsorted.** `nuclei_enrichment` is "NeuN-/OLIG2- FACS (vascular/immune-enriched)" for GSE327289 and "mixed (some FACS DyeCycle Ruby)" for GSE287652 (S, `scripts/project/01b_prepare_study.py`, lines 57 to 68). An unsorted reference has to be cut out of it by study.
2. **It contains the authors' cell-type labels.** `obs` has `author_cell_type`, `orig_final_celltype`, `orig_cell.type`, `orig_MajorCellType`, `orig_CellTypeFinalAll`, `orig_oupSample.cellType`, `orig_oupSample.subclustID` and `orig_seurat_clusters` (J). The log says they were not used: "author_cell_type is carried for traceability only and is NOT used in any annotation decision." They must be removed before any blind step of ours reads the object.
3. **It is after QC.** 466,667 nuclei were loaded and 401,767 kept. The six-study object before QC is `checkpoints/01_loaded.h5ad` in the same run.

### 2.4 Runner-up

**`results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad`**, cut down by `sort_fraction`.

- 831,505 nuclei × 45,019 genes, 34.8 GB, written 2026-11-12 22:02 UTC. Seven studies, including GSE263468.
- `sort_fraction` is in `obs` (I). Its values and counts in the final object (J, `tables/09_final/cell_type_x_sort_fraction_counts.csv`, column sums):

| `sort_fraction` | Nuclei | Studies |
|---|---|---|
| `Unsorted` | 373,171 | GSE243292, GSE284141, GSE303823, GSE138852 |
| `Unsorted (nuclei, DNA-dye sorted in some samples)` | 27,027 | GSE287652 |
| `All nuclei` | 155,447 | GSE263468 |
| `NeuN+ (FANS)` | 238,902 | GSE263468 |
| `NeuN-/OLIG2- (vascular/immune enriched)` | 36,958 | GSE327289 |

- No authors' labels in `obs` (I).
- This is the only finished object from which an unsorted pool and the NeuN-sorted nuclei can be drawn under identical processing. If "the pooled dataset" turns out to mean something stricter than the six-study pool, this is where it would come from.

### 2.5 Still to come

**`results/clawbio_skill/TIER1_TIER2/data/final/TIER1_TIER2_annotated.h5ad`** does not exist yet. It is the only pooled object from any team that is still being built. It should hold seven studies and the 747,746 nuclei of object 8 in Section 3.1. (S, `scripts/09_atlas_eval_final.py`, docstring): "Final  : data/final/TIER1_TIER2_annotated.h5ad   X = log1p CP10k (all genes), layers['counts'] = raw counts".

- Job 63966502 (cross-dataset scVI) has been running since 08:10 UTC. Its log shows training finished at 08:53. Job 63966503 writes the final object and is pending on it.
- Inferred finish: mid to late afternoon UTC. The same step on 720,007 nuclei in the ClawBio `TIER1` run spent 6 h 45 min in the skill's batch-mixing metrics after training (L, `clawbio_skill/TIER1`, entry 2026-11-13T08:01Z). The time limit is 24 hours.

### 2.6 Paths to watch

| Path | What would appear | Why |
|---|---|---|
| `results/clawbio_skill/TIER1_TIER2/data/final/` | `TIER1_TIER2_annotated.h5ad` | Section 2.5. The folder itself does not exist yet |
| `results/clawbio_skill/TIER1/data/` | A `06*` or `07*` annotated object | Step 05 finished at 09:15 today. Annotation has not been submitted |
| `results/` | A new top-level folder | Today it holds only `azimuth_panhuman`, `clawbio_skill`, `fable5.1_skill`, `skills_custom` |
| `results/skills_custom/`, `results/fable5.1_skill/`, `results/clawbio_skill/` | A new run folder | Each team names a folder per run. A run restricted to unsorted studies would show here first |
| `evals/tech_eval_test/technical_evals/runs/` | New `*.json` run files | They show which objects the team treats as current. The README says the three six-study runs "can be added" |
| The share root | A new top-level folder | `evals/` appeared at 01:34 today |
| Repository, branch `skill_custom`, `SKILLS/skills_custom/PROMPTShistory.md` | A "Prompt 4" | Each skills_custom run so far was preceded by a prompt committed there |

---

## 3. Objects on the share now

### 3.1 Final and near-final merged objects

Paths are under `results/`. An object reveals the sort if it holds a per-cell sort field; the table names the field. Every object in this table also reveals the study, through a `study` or `dataset` column and through the cell ID.

| # | Path | Studies | Nuclei × genes | State | Sort field in `obs` | Authors' labels in `obs` | Basis |
|---|---|---|---|---|---|---|---|
| 1 | `skills_custom/TIER1/final/TIER1_snRNA_AD_4studies_annotated.h5ad` | 4 (Tier 1) | 735,346 × 25,757 | After QC. Two clusters (26,369 nuclei) dropped. Doublets flagged only | `sort_fraction` | No | L, J, I |
| 2 | `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` | 7 | 831,505 × 45,019 | After QC. 31,332 nuclei in `cell_class` "Exclude (QC)" are kept | `sort_fraction` | No | L, J, I |
| 3 | `skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad` | 6 | 401,767 × 35,707 | After QC. 17,413 nuclei have `qc_recommended_keep` False and are kept | `nuclei_enrichment` | **Yes** | L, J |
| 4 | `fable5.1_skill/TIER1/objects/06_annotated_final.h5ad` | 4 (Tier 1) | 660,135 × 25,724 | After QC. Doublets removed. 1,309 more removed at annotation | `sort_fraction`, `orig_SORT` | No | L, I, job log |
| 5 | `fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad` | 7 | 795,981 × 40,875 | After QC. Doublets removed. `keep_downstream` True for 767,481 | `sort_fraction` | **Yes** | L, I |
| 6 | `fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad` | 6 | 396,375 × 34,221 | After QC. Doublets removed. Four clusters (19,274) removed | `enrichment` | **Yes** | L; schema S only |
| 7 | `clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad` | 6, but two are cut to AD and control donors | 355,586 × 9,614 | After QC. Doublets and low-quality clusters removed | **None** | No | L, J |
| 8 | `clawbio_skill/TIER1_TIER2/data/ATLAS/08_combined_counts.h5ad` | 7, two cut as above | 747,746 × 54,699 | After QC and annotation. **Raw counts only, not normalised** | `meta_sort` | No | L, J; schema S only |
| 9 | `clawbio_skill/TIER1_TIER2/data/ATLAS/08_atlas_input_shared_genes.h5ad` | as 8 | 747,746 × 9,453 | Same nuclei as 8, genes shared by all seven | `meta_sort` | No | L, J; schema S only |
| 10 | `clawbio_skill/TIER1/data/05_clawbio_clustered.h5ad` | 4 (Tier 1), GSE303823 cut | 720,007 × 25,759 | After QC. Clustered. CellTypist labels only, no curated annotation | `sort` | No | L, job log; schema S only |

Sizes and times (ls): 1: 21.1 GB, 12 Nov 20:13. 2: 34.8 GB, 22:02. 3: 10.4 GB, 21:57. 4: 28.9 GB, 13 Nov 08:12. 5: 36.6 GB, 12 Nov 21:04. 6: 9.1 GB, 22:50. 7: 5.0 GB, 13 Nov 00:14. 8: 7.1 GB, 00:21. 9: 5.6 GB, 00:22. 10: 12.8 GB, 13 Nov 09:15.

All ten are complete: each is the output of a job that `sacct` or the log reports as COMPLETED. Object 4 was written this morning by job 63966361 (COMPLETED 08:12:51); its job log ends: "wrote .../fable5.1_skill/TIER1/objects/06_annotated_final.h5ad (660135, 25724)". Object 10 was written by job 63959780 (COMPLETED 09:15:13).

**Matrix, gene and cell ID conventions.** These come from scripts (S) and logs (L). The layers of the objects have not been inspected by anyone I can cite.

| # | `X` | Raw counts | Gene names (`var` index) | Cell ID | Batch correction |
|---|---|---|---|---|---|
| 1 | log-normalised (10,000, `log1p`) | `layers['counts']` | symbol; Ensembl in `var['ensembl_id']`. Inner join | `GSE263468:<barcode>` (I) | Harmony on 7 technical batches |
| 2 | as 1 | `layers['counts']` | symbol; `var['ensembl_id']`, `var['measured_<GSE>']`. Outer join, zero-filled | `GSE263468_<barcode>` (I) | Harmony on 11 batches |
| 3 | as 1 | `layers['counts']` | symbol; `var['ensembl_id']`, `var['present_in_<GSE>']`. Outer join | `GSE243292:<barcode>` | Harmony on 8 batches |
| 4 | `layers['lognorm']` | not stated in what I read | Ensembl; `var['gene_symbol']`. Inner join | `GSE263468_<barcode>` (I) | Harmony by sample |
| 5 | not stated | `layers['counts']` | symbol; `var['gene_id']`. Outer join | `GSE284141:<barcode>` (I) | Harmony by sample |
| 6 | **raw counts** | `layers['counts']`; also `layers['lognorm']`, `layers['decontx']` | symbol. Outer join | `GSE243292:<barcode>` | Harmony by sample |
| 7 | `log1p` of counts per 10,000 | `layers['counts']` | symbol. **Intersection of six studies only** | study, a vertical bar, then the barcode | scVI by library |
| 8, 9 | raw counts | `X` | symbol | `GSE263468:<barcode>` | none yet |
| 10 | not stated | not stated | symbol; `var['gene_id']`. Inner join | not stated | scVI by library |

For object 6 the note the script writes into the object is: "X = layers[counts] = raw UMI counts; layers[lognorm] = log1p(median-normalised); layers[decontx] = DecontX-corrected (sensitivity only)."

**The three six-study pools side by side:**

| | skills_custom (3) | fable5.1 (6) | ClawBio (7) |
|---|---|---|---|
| Nuclei | 401,767 | 396,375 | 355,586 |
| Genes | 35,707 (union) | 34,221 (union) | 9,614 (shared by all six) |
| Donors | all | all | AD and control only for GSE303823 and GSE327289 |
| GSE327289 nuclei | 36,935 | 35,335 | 16,984 |
| Doubtful nuclei | flagged, kept | deleted | deleted |
| Sort field | `nuclei_enrichment` | `enrichment` | none |
| Labels | 13 labels (11 broad types and 2 QC labels), plus MapMyCells SEA-AD class, subclass, supertype per nucleus | 4 classes, 12 coarse, 23 fine, with Cell Ontology IDs | 12 major classes |
| Authors' labels in `obs` | yes | yes | no |

### 3.2 Merged objects before QC

These hold raw counts for every nucleus the team loaded.

| Path (under `results/`) | Studies | Nuclei × genes | Note | Basis |
|---|---|---|---|---|
| `skills_custom/TIER1/checkpoints/01_loaded.h5ad` | 4 | 813,010 × 25,757 | Inner gene join. Has `sort_fraction`. No authors' labels | L, J |
| `skills_custom/TIER1n2/checkpoints/01_loaded.h5ad` | 7 | 891,195 × 63,090 | Outer gene join. Has `sort_fraction`. No authors' labels | L, J |
| `skills_custom/TIER1n2excGSE263468/checkpoints/01_loaded.h5ad` | 6 | 466,667 × 38,494 | Has authors' labels | L, J |
| `fable5.1_skill/TIER1_TIER2_nobig/objects/02_qc/02c_merged_flagged.h5ad` | 6 | 466,661 × 39,105 | QC flags set, nothing filtered except 6 barcodes under 100 genes. Has authors' labels | L, S |

891,195 is the sum of the seven deposits as loaded: GSE263468 424,528; GSE284141 178,406; GSE243292 122,606; GSE303823 87,470; GSE327289 37,265; GSE287652 27,706; GSE138852 13,214 (J, `skills_custom/TIER1n2/tables/01_load/summary.json`).

Two caveats on "every deposited cell":

- **GSE284141.** Every team loaded the Cell Ranger filtered matrix (178,406 barcodes), which is before the authors' QC. The authors' own object has 89,649 nuclei.
- **The other six.** The deposits are already the authors' post-QC nuclei. Nothing the authors removed is available anywhere on the share. For GSE263468, `data/GSE263468/background.md` notes: "GEO text says "~500,000"; the object contains 424,528."

### 3.3 Per-study prepared objects for the two sorted datasets

Each is raw integer counts for one study, before any QC by the team.

**GSE263468** (424,528 nuclei deposited; `SORT` is "NeuN" for 259,454 and "All Nuclei" for 165,074):

| Path (under `results/`) | Nuclei × genes | Sort field | Authors' labels | Cell ID |
|---|---|---|---|---|
| `skills_custom/TIER1/data_prep/GSE263468/GSE263468_prepared.h5ad` | 424,528 × 61,541 | `sort_fraction`: `NeuN+`, `All nuclei` | Not in the object. In `author_labels_sidecar.csv.gz` beside it | `GSE263468:<barcode>` |
| `skills_custom/TIER1n2/data_prep/GSE263468/GSE263468_prepared.h5ad` | 424,528 × 61,541 | `sort_fraction`: `NeuN+ (FANS)`, `All nuclei` | Not in the object. In `author_labels_sidecar_NOT_USED.csv.gz` | `GSE263468_<barcode>` |
| `fable5.1_skill/TIER1/objects/01_GSE263468.h5ad` | 424,528 × 61,541 (L) | `sort_fraction`, `orig_SORT` | Not in the object. In `tables/01_heldout_author_labels_GSE263468.csv` | `GSE263468_<barcode>` |
| `fable5.1_skill/TIER1_TIER2/work/GSE263468_raw.h5ad` | 424,528 | `sort_fraction`: `NeuN+ sorted`, `All nuclei` | **In the object** | `GSE263468:<barcode>` |
| `clawbio_skill/TIER1_TIER2/data/GSE263468/02_input_counts.h5ad` | 424,528 × 61,541 | `meta_sort`: source values | Not in the object. In `tables/GSE263468/author_labels_heldout.csv` | source barcode |

The skills_custom objects have `X` as raw counts (float32, CSR), the `var` index as unversioned Ensembl ID and `var['symbol']`. The `obs` of the `TIER1` one is exactly these 25 columns (S, `scripts/01b_prepare_study.py`, `HARM_COLS`): `study`, `technology`, `chemistry`, `batch`, `seq_batch`, `sample_id`, `donor_id`, `region`, `region_detail`, `sort_fraction`, `sex`, `age`, `age_orig`, `pmi_h`, `apoe`, `trem2`, `braak_stage`, `amyloid`, `diagnosis_orig`, `diagnosis`, `ad_pathology_stage`, `ad_status`, `rin`, `race`, `orig_barcode`.

**GSE327289** (37,265 nuclei deposited, all NeuN−/OLIG2− sorted):

| Path (under `results/`) | Nuclei × genes | Sort field | Authors' labels |
|---|---|---|---|
| `skills_custom/TIER1n2/data_prep/GSE327289/GSE327289_prepared.h5ad` | 37,265 × 17,176 | `sort_fraction` (constant) | Not in the object. Sidecar beside it |
| `skills_custom/TIER1n2excGSE263468/intermediate/GSE327289.h5ad` | 37,265 × 17,191 | `nuclei_enrichment` (constant) | **In the object** |
| `fable5.1_skill/TIER1_TIER2/work/GSE327289_raw.h5ad` | 37,265 | `sort_fraction` (constant) | **In the object** |
| `fable5.1_skill/TIER1_TIER2_nobig/objects/01_raw/GSE327289_raw.h5ad` | 37,265 × 17,191 | none yet | **In the object**, as `orig_*` |
| `clawbio_skill/TIER1_TIER2/data/GSE327289/02_input_counts.h5ad` | **17,612** × 17,191 | none | Not in the object |

The ClawBio object is not every deposited cell: it keeps AD and control donors only.

The same folders hold prepared objects for the unsorted studies. `skills_custom/TIER1n2/data_prep/` has all seven.

---

## 4. Run by run

Tier names follow `datasets_ranking.md`: Tier 1 is GSE263468, GSE243292, GSE303823, GSE284141; Tier 2 is GSE327289, GSE138852, GSE287652. The teams' folder names for "Tier 1 plus Tier 2" are `TIER1n2` (skills_custom) and `TIER1_TIER2` (fable5.1, ClawBio).

### 4.1 What each run removed, and when

| Run | Loaded | After QC | After annotation | QC rule | Doublets |
|---|---|---|---|---|---|
| `skills_custom/TIER1` | 813,010 | 761,715 | 735,346 | ≥300 genes, ≥500 counts, ≤5% mitochondrial, below the per-sample 99.5th percentile | Scrublet, flagged only |
| `skills_custom/TIER1n2` | 891,195 | 831,505 | 831,505 | as above; GSE138852 at ≥200 genes, ≥400 counts | flagged only |
| `skills_custom/TIER1n2excGSE263468` | 466,667 | 401,767 | 401,767 | 10x v3 studies at ≥500 genes, ≥1,000 counts; GSE243292 and GSE138852 at 300 and 500 | flagged only |
| `fable5.1_skill/TIER1` | 813,010 | 661,444 | 660,135 | 5 MADs per sample, two-sided; mitochondrial 3 MADs and above 1% | scDblFinder, removed |
| `fable5.1_skill/TIER1_TIER2` | 891,195 | 795,981 | 795,981 | as above with the mitochondrial floor at 5% | scDblFinder, removed |
| `fable5.1_skill/TIER1_TIER2_nobig` | 466,667 | 415,649 | 396,375 | 5 MADs, low side only for counts and genes; mitochondrial floor 5% | removed in GSE243292, GSE138852, GSE284141 only |
| `clawbio_skill/TIER1` | 781,167 | 721,960 | not yet | ≥200 genes, ≤5% mitochondrial, 5 MADs per sample | Scrublet per library, removed |
| `clawbio_skill/TIER1_TIER2` | 839,699 | 771,473 | 747,746 | as above | removed |
| `clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468` | 415,171 | 380,169 | 355,586 | as above | removed |

The ClawBio "loaded" figures are my sums of the per-study inputs its logs list. They are lower than the other teams' because ClawBio loads only AD and control donors of GSE303823 (55,627 of 87,470) and GSE327289 (17,612 of 37,265). Its "after QC" figures are likewise my sums of the per-study counts in its logs.

**GSE263468 through each run:**

| Run | Loaded | After QC | In the final object |
|---|---|---|---|
| `skills_custom/TIER1` | 424,528 | not listed per study | 389,679 |
| `skills_custom/TIER1n2` | 424,528 | 92.9% kept (L) | 394,349 |
| `fable5.1_skill/TIER1` | 424,528 | 359,929 | not listed per study |
| `fable5.1_skill/TIER1_TIER2` | 424,528 | 386,399 | 386,399 |
| `clawbio_skill/TIER1` | 424,528 | 397,517 | not yet annotated |
| `clawbio_skill/TIER1_TIER2` | 424,528 | 391,305 | 391,305 |

In the skills_custom and ClawBio runs the largest single cause of loss is the 5% mitochondrial cap: 27,112 nuclei fail it when all 37 `MT-` genes in the kallisto reference are counted, and 17,548 when only the 13 protein-coding ones are (L, `clawbio_skill/TIER1`, entries 15:35Z and 16:17Z). The fable5.1 `TIER1` run flagged 48,275 GSE263468 nuclei as per-sample outliers and 18,062 as doublets; the two groups overlap.

### 4.2 Status

| Run | Status at 09:19 UTC | Evidence |
|---|---|---|
| `skills_custom/TIER1` | Complete, 12 Nov 20:25 | (L) "RUN COMPLETE. Stopped after cell-type annotation as requested" |
| `skills_custom/TIER1n2` | Complete, 22:12 | (L) "RUN COMPLETE" |
| `skills_custom/TIER1n2excGSE263468` | Complete, 22:20 | (L) "No jobs of this run remain queued or running." |
| `fable5.1_skill/TIER1` | Complete, 13 Nov 08:14 | `sacct`: 63966361 and 63966362 COMPLETED. The log's last entry still describes them as submitted |
| `fable5.1_skill/TIER1_TIER2` | Complete, 12 Nov 22:15 | (L) "STOP: per the brief the analysis ends after annotation." |
| `fable5.1_skill/TIER1_TIER2_nobig` | Complete, 22:58 | (L) "END OF REQUESTED SCOPE" |
| `clawbio_skill/TIER1` | Clustering done 09:15 today. Annotation review, final labels and report still to do. No job queued | `sacct`: 63959780 COMPLETED 09:15:13 |
| `clawbio_skill/TIER1_TIER2` | Per-study annotation done for all seven. Cross-study step running | `squeue`: 63966502 RUNNING, 63966503 PENDING (Dependency) |
| `clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468` | Complete, 13 Nov 00:32 | (L) "ANALYSIS COMPLETE up to the planned stopping point" |

Every run stops at cell-type annotation. None has done differential expression. No log states a plan for a further merged object.

Two single-study runs on GSE243292 also exist and are complete: `fable5.1_skill/GSE243292/objects/GSE243292_final_annotated.h5ad` (107,892 nuclei, I) and `clawbio_skill/GSE243292/data/GSE243292_clawbio_annotated.h5ad`.

### 4.3 Cell typing used

| Team | Method | Label columns |
|---|---|---|
| skills_custom | Allen MapMyCells on the SEA-AD MTG taxonomy, run per study on QC-passed raw counts; CellTypist `Adult_Human_MTG` and `Adult_Human_PrefrontalCortex`; marker scores; curated per Leiden cluster | `cell_class`, `cell_type`, `cell_state`; `mmc_class`, `mmc_subclass`, `mmc_supertype` with bootstrap probabilities |
| fable5.1 | CellTypist (same two models) and canonical markers, curated per cluster. `TIER1` was annotated by pre-written rules overnight, then hand-corrected | `TIER1`: `coarse_label`, `fine_label`, `cell_ontology_coarse_id`. `TIER1_TIER2`: `cell_type_coarse`, `cell_type`, `cell_type_fine`, `cell_type_ontology_id` |
| ClawBio | `scrna-embedding` (scVI) then `scrna-orchestrator` (Leiden, CellTypist `Adult_Human_PrefrontalCortex`), per study, then curated | `major_celltype`, `fine_celltype` (`TIER1_TIER2`); `cell_type`, `cell_subtype` (six-study run) |

Label values, where an inspection job printed them (I):

- `skills_custom/TIER1n2`, `cell_type`, 27 values: SEA-AD subclass names (`L2/3 IT`, `L4 IT`, `Pvalb`, `Sst`, `Vip`, `Lamp5`, `Chandelier`, ...), glia and vascular names, and three QC labels.
- `fable5.1_skill/TIER1_TIER2`, `cell_type_coarse`, 17 values, with `cell_type_ontology_id` (for example `CL:0000679` for 344,381 nuclei).
- `fable5.1_skill/TIER1`, `coarse_label`, 9 values: Excitatory neuron 317,073; Oligodendrocyte 147,206; Inhibitory neuron 101,899; Astrocyte 46,590; OPC 21,026; Microglia/Immune 17,540; Vascular/Mural 7,513; Ependymal 788; Unresolved 500.

---

## 5. Sort metadata in the objects

**Is `sort_fraction` carried through?** Yes, in the four merged objects that include GSE263468 from skills_custom and fable5.1.

| Object | Column | Values | Basis |
|---|---|---|---|
| `skills_custom/TIER1` final | `sort_fraction` | `NeuN+` 236,599; `All nuclei` 153,080; `Unsorted` 345,667 | I for the column; J for the counts |
| `skills_custom/TIER1n2` final | `sort_fraction` | Section 2.4 | I; J |
| `fable5.1_skill/TIER1` final | `sort_fraction`, `orig_SORT` | `NeuN+`, `All nuclei`, `Unsorted` | I for the columns; S for the values |
| `fable5.1_skill/TIER1_TIER2` final | `sort_fraction` | `NeuN+ sorted`; `NeuN-/OLIG2- sorted (vascular/immune enriched)`; `All nuclei` | I for the column; S for the values |
| `skills_custom` six-study final | `nuclei_enrichment` | `none (all nuclei)`; `NeuN-/OLIG2- FACS (vascular/immune-enriched)`; `mixed (some FACS DyeCycle Ruby)` | J for the column; S for the values |
| `fable5.1` six-study final | `enrichment` | `none (unsorted nuclei)`; `FACS NeuN-/OLIG2- (vascular/immune enriched)`; `partial FACS (DyeCycle Ruby) for some samples` | S; values also in J, `tables/06_annotation/study_overview.csv` |
| ClawBio six-study final | none | | J |
| ClawBio seven-study combined | `meta_sort` | source values `NeuN`, `All Nuclei` for GSE263468; empty for other studies | S |
| ClawBio `TIER1` merged | `sort` | source values for GSE263468; `All Nuclei` for the other three | S |

Three traps:

1. **The vocabulary differs between teams and between runs of one team.** The NeuN-sorted fraction alone is spelled `NeuN+`, `NeuN+ (FANS)`, `NeuN+ sorted` and `NeuN`.
2. **In `fable5.1_skill/TIER1_TIER2`, "All nuclei" means two different things.** It is used for the All Nuclei fraction of GSE263468 and for every unsorted study (S, `scripts/01b_load_harmonise.py`, lines 146, 162, 181, 219, 242). The two can only be separated by `study`.
3. **GSE287652 is sorted per sample, and no object records that per sample.** Section 8 has the sample list.

**No team hid the sort from its annotation step.** The column sits in the object each annotation script read, and the agents knew the design from `background.md`. For example (L, `fable5.1_skill/TIER1`): "Keep NeuN+ sorted samples of GSE263468 (they add neuronal depth); sort_fraction column records it. Composition analyses later must use sort_fraction != NeuN+." The teams' labels were therefore made with knowledge of the sort.

**A first read-out already on the share.** The skills_custom tables cross cell type with sort fraction. In `skills_custom/TIER1/tables/07b_final/cell_type_counts_by_sort_fraction.csv`, the `NeuN+` column holds 236,599 nuclei, of which 2,183 (0.92%) carry a non-neuronal label: Astrocyte 972, Oligodendrocyte 822, Microglia-PVM 198, OPC 149, Vascular 41, Ependymal 1. In the `All nuclei` column, 59,041 of 153,080 (38.6%) do. These are cluster-level labels from a pipeline that knew the sort, after its own QC. They are not our negative test. They do show the size of effect to expect.

---

## 6. Authors' labels: held out or not

| Run | Where the authors' labels went | In any object the annotation step read? | Basis |
|---|---|---|---|
| `skills_custom/TIER1` | `data_prep/<GSE>/author_labels_sidecar.csv.gz`; merged copy `tables/00_metadata/author_labels_sidecar_NOT_USED_IN_ANALYSIS.csv.gz` | No | S; I for the final object |
| `skills_custom/TIER1n2` | `data_prep/<GSE>/author_labels_sidecar_NOT_USED.csv.gz`; merged copy as above | No | S; I |
| `skills_custom/TIER1n2excGSE263468` | **Kept in `obs`** from `intermediate/<GSE>.h5ad` to the final object | **Yes** | L, J |
| `fable5.1_skill/TIER1` | `tables/01_heldout_author_labels_<GSE>.csv` | No. Other source columns stay as `orig_*` | S; I |
| `fable5.1_skill/TIER1_TIER2` | **Kept in `obs`**: `author_cell_type`, `author_cell_type_major`, `author_subcluster` | **Yes** | L; I |
| `fable5.1_skill/TIER1_TIER2_nobig` | **Kept in `obs`**: `author_cell_type` and every source column as `orig_*` | **Yes** | L, S |
| `clawbio_skill/TIER1` | `tables/author_labels_heldout_<GSE>.csv` or `.csv.gz` | No | L, S |
| `clawbio_skill/TIER1_TIER2` | `tables/<GSE>/author_labels_heldout.csv` | No | L, S |
| `clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468` | `tables/<GSE>/author_labels_heldout.csv` | No | L, S; J for the final object |

Every log states the labels were not used to decide annotations, and that the agents did not read the papers. The three fable5.1 runs and the two finished ClawBio multi-study runs then compared their finished labels with the authors' labels, so those run folders hold tables that pair the two. The skills_custom logs record no such comparison.

Two things to know about the objects marked "No":

- `fable5.1_skill/TIER1` holds out columns by name pattern. The final object still has other columns the authors computed: `orig_Unique.identifier`, `orig_doublefinder`, `orig_droplet_FDR` and the CELLxGENE ontology columns other than cell type (I). None is a cell-type label.
- In every skills_custom and fable5.1 object, GSE263468 barcodes end in a library code (`-C0060`, `-D0082`). Libraries starting `D` are the Drop-seq ones (L, `skills_custom/TIER1n2`: "50/184 D-prefixed samples; 0/59 10x libraries"). Each library is one sort fraction (L, `clawbio_skill/TIER1`: "243 samples, each sample = exactly 1 donor x 1 region x 1 sort x 1 assay"). So a barcode identifies its sort fraction to anyone holding the sample table.

---

## 7. The team's evaluation folder

`evals/tech_eval_test/technical_evals/` was created this morning (owner `darkj`; the marker file says "created by the technical-eval test run on Fri 13 Nov 08:26:52 UTC 2026"). It scores each run's cell-type labels against the authors' labels, nucleus by nucleus. It is not in the repository on any of its 13 branches.

**It fixes a vocabulary.** `cell_type_names.json` has 13 common names, each with the spellings that map to it:

`glutamatergic neuron`, `GABAergic interneuron`, `astrocyte`, `oligodendrocyte`, `oligodendrocyte precursor cell`, `microglial cell`, `endothelial cell`, `pericyte`, `smooth muscle cell`, `fibroblast`, `brain vascular cell`, `T cell`, `ependymal cell`.

- Source of the names (README): "The common names are the Cell Ontology classes the team chose in the `cell-type-ontology-mapping` branch (`harmonised_class` in `papers/results/meta_data/cell_types/ontology/cell_types_top4_with_cl.tsv`)". That is Mrinal's pull request #8, still open.
- `parents`: `endothelial cell`, `pericyte`, `smooth muscle cell` and `fibroblast` roll up to `brain vascular cell` when the authors only use the broader class.
- `exclude`: `LowQuality`, `Low quality`, `Doublet`, `Doublets`, `Unassigned`, `Unknown`, `NONE`, `NA`, `nan`, and the empty string.
- `VLMC` is filed under `brain vascular cell`, and the README asks the biologists whether it should be `fibroblast`.

**It fixes a marker panel.** `marker_panel.json` lists 4 to 10 genes for each of the 13 names, for example `glutamatergic neuron`: SLC17A7, SLC17A6, SATB2, CAMK2A, NRGN, RBFOX3, SYT1, RALYL, LDB2, CBLN2. A cell type passes if at least 2 of its genes are among its top 25 markers.

**Both are drafts.** README: "Three files decide what counts as correct. All three are drafts." The third is the QC ranges in `technical_config.json`.

**Limits that matter to us:**

- The vocabulary stops at major classes. It has no neuronal subtypes. In the 08:40 run, the skills_custom subclass labels (`L2/3 IT`, `Pvalb`, `Sst`, ...) were reported as "run labels not in cell_type_names.json" and left out of the comparison.
- It has no entry for perivascular macrophages, or for T and NK cells as ClawBio spells them (`PVM`, `T_NK`), nor for the authors' `unID`, `neuron` and `mg` in GSE138852.
- Authors' labels can be read for three datasets only: GSE243292, GSE263468, GSE138852. For GSE303823, GSE284141, GSE287652 and GSE327289, `datasets.json` has `"answer_key": null`.
- Its inspection jobs are the source of every (I) mark in this report.
- It lists `azimuth_panhuman` as "it has no results yet", and the three six-study runs and `clawbio_skill/TIER1` as not yet included.

`RUBRIC_technical.md` sets the levels: cell agreement of 95% or more is level 5; a largest proportion gap of 2 points or less is level 5. First results (`technical-evals-63966813.out`, 08:40): agreement with the authors' major classes is 97.7% to 99.8% for every run and dataset it could score.

---

## 8. The team's own notes on which studies were sorted

`docs/uos_notes.md` on branch `interface-branch` ("Units of Study") records sorting per study, from the papers' methods. Its definition: "**Sorted/Unsorted:** whether nuclei were put through FANS or a similar flow-sorting step at all, not whether a cell type was selected."

| Study | Sorting as recorded there | Selected for a cell type? |
|---|---|---|
| GSE263468 | "every sample was FANS-sorted into an "All Nuclei" fraction (165,074 nuclei) and a "NeuN+" neuron fraction (259,454)" | NeuN+ fraction: yes. All Nuclei fraction: no |
| GSE243292 | "none ... sucrose-cushion ultracentrifugation, a 40 µm FlowMi strainer and hemocytometer counting, with no FANS" | No |
| GSE303823 | "none ... Dounce homogenisation, a 40 µm strainer, centrifugation and an OptiPrep gradient; no FANS" | No |
| GSE284141 | "none ... no FANS or flow sorting" | No |
| GSE327289 | "FANS-sorted to a fraction **depleted** of neurons and oligodendrocytes" | Yes, by exclusion |
| GSE138852 | "DAPI staining and **FACS of DAPI+ singlets** ... This counts as FANS, but it selects nuclei, not cell types" | No |
| GSE287652 | "C1–C3 and AD1 were FANS-sorted on DyeCycle Ruby singlets (nuclei only, no cell-type selection)"; C4, C5, AD4, AD5, AD2b and AD3b were loaded unsorted | No |

So "unsorted" has two readings, and the spec has to choose one:

- **No flow sorting at all:** GSE243292, GSE303823, GSE284141, and six of the ten GSE287652 samples.
- **No selection for a cell type:** the above, plus GSE138852, the other four GSE287652 samples, and the All Nuclei fraction of GSE263468.

The notes also flag, as open items, "Decide whether units should be split by sort fraction (All Nuclei vs NeuN+)" and "Decide whether a sorted vascular-only study belongs alongside whole-tissue units, or should be flagged separately."

Three more sorted datasets are on NEMO as GEO files only (`data/<GSE>/background.md`). No team has loaded any of them:

| Study | Sort | What is on NEMO |
|---|---|---|
| GSE268599 | NeuN−/OLIG2− depletion, astrocyte-enriched | 146 Cell Ranger filtered matrices, 1,230,371 barcodes, before the authors' QC |
| GSE129308 | MAP2+ and AT8+ sorted neuronal somas; one donor also has NeuN+ and All Nuclei libraries | 27 filtered matrices, 140,085 barcodes, before the authors' QC |
| GSE146639 | CD11B+ CD45+ microglia, whole cells | Smart-seq2 pools and two unfiltered 10x matrices |

---

## 9. What our tests need, and what is missing

### 9.1 Negative test (purity)

Needs, per sorted dataset: raw counts, every deposited cell, nothing that reveals the sort.

| Need | GSE263468 | GSE327289 | GSE268599, GSE129308, GSE146639 |
|---|---|---|---|
| Raw counts | Exists (Section 3.3) | Exists | GEO files only |
| Every deposited cell | Exists: 424,528 | Exists: 37,265. Not the ClawBio copy | Not loaded by anyone |
| Nothing that reveals the sort | **Missing** | **Missing** | **Missing** |

What is missing, specifically:

1. **A blinded copy of each object.** Every prepared object names the study in its file name, its folder, its `study` column, its sample and donor IDs and its cell IDs, and holds a sort column. The copy needs opaque cell IDs, an empty or opaque `obs`, a neutral file name, and a key kept where the cell-typing step cannot read it.
2. **A held-out key from cell to sort fraction for GSE263468.** The object mixes the 259,454 NeuN-sorted nuclei with 165,074 All Nuclei from the same samples. The key exists as `sort_fraction` in the prepared object and has to be split off.
3. **Barcode suffixes.** The library code at the end of each GSE263468 barcode has to go, or it gives the fraction away (Section 6).
4. **Cells the authors removed.** Not available for either dataset. Both deposits are post-QC. GSE327289 is further limited: the deposit is the authors' curated object, named `GSE327289_Vascular_Cells.rds`, with 17,191 pre-filtered genes and no mitochondrial genes. A purity test on it can only find what the authors left in. It does keep 2,515 nuclei the authors labelled "Unknown".
5. **Loading of the three raw-only datasets,** if the spec wants them. GSE268599 and GSE129308 are before the authors' QC. In my judgement that makes them stronger purity tests than the two deposits above.

One hazard for any marker-based reading of GSE263468. `fable5.1_skill/TIER1_TIER2` checked the source matrix against its own copy and found (L, STEP 6d): "The source matrix itself has gene-specific dropouts: SNAP25 4.0% vs SYT1 84.5%; PLP1 0.5% vs MBP 25%; AQP4 0.1%; GFAP 1.1%." It notes that this is consistent with the authors' quantification (kallisto|bustools, Ensembl 105) and concludes "marker-based checks that use SNAP25, PLP1 or AQP4 are uninformative for GSE263468". A purity call that leans on those genes would misjudge neurons, oligodendrocytes and astrocytes alike.

### 9.2 Positive test (completeness)

Needs: the pool with a per-cell study, donor and sort-fraction field; cell-type labels on a shared vocabulary; the sorted datasets handled the same way.

| Need | Six-study pool (skills_custom) | Seven-study object (`skills_custom/TIER1n2`) |
|---|---|---|
| Study, per cell | `study` | `study` |
| Donor, per cell | `donor_id` | `donor_id` |
| Sort fraction, per cell | `nuclei_enrichment`, at study level | `sort_fraction`, at study level, and by fraction for GSE263468 |
| Labels on a shared vocabulary | Own 13 labels; MapMyCells SEA-AD labels per nucleus | Own 27 labels; MapMyCells SEA-AD labels per nucleus |
| Sorted datasets handled the same way | **No.** GSE263468 is not in it | **Yes.** Same QC, normalisation and labelling for all |
| Raw counts | `layers['counts']` | `layers['counts']` |
| Free of authors' labels | **No** | Yes |

What is missing, specifically:

1. **An actual unsorted pool.** No file is one. It has to be cut from an existing object by study, after the spec fixes which reading of "unsorted" applies (Section 8).
2. **The sorted nuclei processed identically, if the six-study pool is used.** The skills_custom six-study and seven-study runs are not interchangeable: they use different QC floors for the 10x v3 studies (500 genes and 1,000 counts against 300 and 500), different cell-cycle gene sets, and different label sets (13 labels against 27).
3. **A per-sample sort field for GSE287652.** It exists only in the units-of-study notes.
4. **One sort vocabulary.** Section 5.
5. **A shared vocabulary at subtype level.** The team's vocabulary stops at major classes, and "which subtypes does the sort miss" is a subtype question. Per-nucleus subtype labels computed the same way for sorted and unsorted nuclei do exist: MapMyCells SEA-AD subclass and supertype in skills_custom (`mmc_subclass`, `mmc_supertype`), and CellTypist labels in skills_custom and fable5.1 (`celltypist_Adult_Human_MTG_label`, `ct_Adult_Human_MTG`). None is mapped to the team vocabulary, or to Cell Ontology terms below the major class. Our own Pan-human Azimuth labels are in no team object.
6. **Labels made without knowledge of the sort.** Section 5. If the spec requires blind labels for the pool as well, the pool needs re-typing from raw counts, and the before-QC objects in Section 3.2 are the starting point.
7. **Donor-level replication for GSE138852.** Each library pools two donors; `donor_pooled` is True and `donor_id` is the library. Donor-level confidence intervals are not possible for that study.
8. **Every deposited cell.** All pools are after QC; fable5.1 and ClawBio have also deleted doublets. Section 3.2 lists the objects before QC.
9. **A shared gene space.** GSE138852 ships 10,850 genes and GSE327289 ships 17,191. About 9,700 genes are measured in all seven studies. Union-joined objects zero-fill the rest, with a per-study flag in `var`. Expression-profile comparisons have to be restricted to measured genes.

---

## 10. Other findings the spec should know

- **GSE303823 appears to contain tissue that is not cortex.** skills_custom and fable5.1 each found, in several runs, a GABAergic population with striatal markers (PPP1R1B, DRD1, DRD2, PENK) and an ependymal population, both almost entirely from GSE303823. skills_custom `TIER1` labels 8,994 nuclei "Striatal MSN-like". ClawBio, which loads only the AD and control donors of this study, did not report either. This is an unsorted study with a population that a cortical sort would not be expected to hold, so it will show up in any overlap measure.
- **GSE284141 differs in kind from the other unsorted studies.** It is the only one loaded before the authors' QC, and it loses the most nuclei in every run.
- **XIST is barely captured in GSE263468.** Every team's sex check flagged female Drop-seq donors as mismatches and concluded it was a detection artefact.
- **Mitochondrial genes.** GSE327289 has none in its matrix. GSE263468 has 37 (the others have 13), which makes a fixed percentage cap stricter for it unless the gene set is matched.
- **`datasets_ranking.md` says of GSE263468 that "about 80% of its nuclei are NeuN-sorted neurons".** The object says 61.1% of nuclei are from NeuN-sorted libraries (259,454 of 424,528). About 85% are neurons by the authors' labels (Excitatory 282,930 plus Inhibitory 79,294). The two figures answer different questions.
- **The context document lists `results/celltype_concordance/`.** That folder did not exist at 09:18 UTC.
- **`results/azimuth_panhuman/`.** I did not look inside it. The queue showed, at 09:13 UTC, job 63967094 (user `ext-joshim`) FAILED at 09:07 after 2 min 40 s with exit code 1, and job 63967095 pending with "DependencyNeverSatisfied". By 09:18 the second job was no longer queued. I touched neither.

---

## 11. Not determined

1. **Which object Mrinal was told about, and by whom.** Nothing written settles it. Section 2 is my inference.
2. **Whether a further pooled object is planned,** for example one restricted to unsorted studies. No log, prompt or pull request mentions one.
3. **The exact `obs` schema** of `fable5.1_skill/TIER1_TIER2_nobig` (object 6), the ClawBio objects 8, 9 and 10, and all `checkpoints/` and per-study prepared objects. For these I have the scripts only. Objects 1, 2, 4 and 5 were printed by a teammate's job; objects 3 and 7 have their column list in a summary file.
4. **The layers and `X` of every object.** No inspection output lists them. Section 3.1 is from scripts, logs and report text. For object 4 I found where `X` is set but not a statement of where raw counts sit; for objects 5 and 10 I did not find a statement of what `X` holds.
5. **The values of `sort_fraction` in the two fable5.1 objects.** The column is confirmed present; the values are from the loading scripts.
6. **Two per-study counts.** Nuclei per study in the final object of `fable5.1_skill/TIER1`, and in `skills_custom/TIER1` between QC and annotation. The runs' per-sample tables may hold them; I did not read those.
7. **When the ClawBio seven-study object will be written.** My estimate rests on one earlier run of the same step.
8. **Whether the 08:40 evaluation results are still current.** The run files for `fable5.1_skill/TIER1` and `clawbio_skill/TIER1_TIER2` were edited at 09:00, and a second evaluation job finished at 09:06. I read the first job's output.
9. **Anything in the session transcripts.** They are owner-only and I did not try to read them. If a team recorded the reason for a decision only there, I have not seen it.

---

## 12. Sources

On NEMO, under the share root:

- `results/skills_custom/{TIER1,TIER1n2,TIER1n2excGSE263468}/actions_reasons_log.txt`
- `results/skills_custom/TIER1/`: `scripts/01b_prepare_study.py`, `scripts/01c_merge_studies.py`, `scripts/07b_finalise.py`, `data_prep/*/prepare_summary.json`, `tables/01_load/summary.json`, `tables/00_metadata/cells_by_batch_x_sort.csv`, `tables/07b_final/{summary.json,cell_type_counts_by_sort_fraction.csv,cell_type_counts_by_study.csv}`, head of `tables/02_qc/summary.json`
- `results/skills_custom/TIER1n2/`: `scripts/01b_prepare_study.py`, `scripts/01c_merge_studies.py`, `scripts/09_finalise.py`, `config/config.yaml`, `data_prep/*/prepare_summary.json`, `tables/01_load/summary.json`, `tables/00_metadata/{cells_by_batch_x_sort_fraction.csv,harmonisation_dictionary_technology_region.csv}`, `tables/09_final/{summary.json,cell_type_x_sort_fraction_counts.csv,cell_type_x_study_counts.csv}`
- `results/skills_custom/TIER1n2excGSE263468/`: `scripts/project/{01b_prepare_study.py,01c_load_multi.py,08_finalise.py,config.yaml}`, `report/report_spec.yaml`, `tables/01_load/{summary.json,studies.csv}`, `tables/08_final/summary.json`, `tables/final_counts_cell_type_x_study.csv`, `intermediate/tables/*_prepare_summary.json`
- `results/fable5.1_skill/{GSE243292,TIER1,TIER1_TIER2,TIER1_TIER2_nobig}/actions_reasons_log.txt`; `TIER1_TIER2_nobig/decision_log.md`
- `results/fable5.1_skill/TIER1/`: `scripts/{01b_load_harmonise.py,02b_qc_merge.py,06_annotate.py,common.py}`, `logs/06_annotate_63966361.out`, `logs/07_report_63966362.out`
- `results/fable5.1_skill/TIER1_TIER2/`: `scripts/{01b_load_harmonise.py,02b_qc_merge.py,06c_annotate_final.py}`, `tables/{02_qc_per_study.csv,06c_flags_by_study.csv}`
- `results/fable5.1_skill/TIER1_TIER2_nobig/`: `scripts/{01_load_to_h5ad.py,02a_harmonise_metadata.py,02c_merge_qc_flags.py,06b_apply_annotation.py}`, `tables/03_04/cells_per_study_filtering_steps.csv`, `tables/06_annotation/{final_counts_per_study.csv,study_overview.csv}`
- `results/clawbio_skill/{GSE243292,TIER1,TIER1_TIER2,TIER1_TIER2_EXCLUDING_GSE263468}/actions_reasons_log.txt`
- `results/clawbio_skill/TIER1/`: `scripts/{02_load_qc.py,03_merge_harmonise.py}`, `tables/03_merge/{merged_summary.json,cohort_by_dataset_group.csv}`, tails of `logs/R-4.6.0-05orch_r2-63959780.out`
- `results/clawbio_skill/TIER1_TIER2/`: `scripts/{02_build_inputs.py,08_combine.py,09_atlas_eval_final.py,t12lib.py}`, `tables/ATLAS/{combine_summary.json,datasets_combined_summary.csv}`, tail of `logs/R-4.6.0-04emb_ATLAS-63966502.out`
- `results/clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/`: `scripts/{08_build_atlas_input.py,10_atlas_finalise.py}`, `tables/ATLAS/08_atlas_input_summary.json`, `tables/ATLAS/10_final/{final_object_summary.json,atlas_cell_accounting.json,cell_type_counts_per_dataset.csv}`
- `evals/tech_eval_test/`: `.created_by_test_run`; in `technical_evals/`: `README.md`, `RUBRIC_technical.md`, `datasets.json`, `cell_type_names.json`, `marker_panel.json`, `technical_config.json`, `runs/*.json`, `run_on_nemo.sh`, `inspect_runs.py`, `inspect_runs.sh`, `inspect-runs-63966782.out`, `inspect-runs-63966842.out`, `technical-evals-63966780.out`, `technical-evals-63966813.out`; `outputs/technical_results.json`
- `data/readme.md`; `data/{GSE263468,GSE327289,GSE268599,GSE129308,GSE146639,GSE287652,GSE138852}/background.md`
- `squeue -A u_datachallenge`; `sacct -X -j` for jobs 63959779, 63959780, 63961049, 63961050, 63966361, 63966362, 63966465, 63966466, 63966502, 63966503, 63966813, 63966842, 63966946, 63967094, 63967095

Repository `FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot`:

- `main`: `README.md`, `datasets_ranking.md`, `project_submission.md`, `CLAUDE.md`
- `skill_custom`: `SKILLS/skills_custom/PROMPTShistory.md`, `SKILLS/skills_custom/README.md`, `SKILLS/skills_custom/skills/scrnaseq-analysis-custom/scripts/03_normalise.py`; commit history
- `claude/scrnaseq-best-practices-384bf8`: `SKILLS/skills_fable5.1/README.md`; commit history
- `interface-branch`: `docs/uos_notes.md`; commit history
- File lists of `main`, `evals`, `evals-harness`, `evals-cheating`, `evals-cost`, `claims-test`, `interface-branch`, `skill_custom`, `skill_clawbio`, `claude/scrnaseq-best-practices-384bf8`; commit history of `skill_clawbio`, `evals`, `evals-harness`, `main`
- File lists of `cell-type-ontology-mapping`, `cell-types-top4-datasets` and `feat/paper-to-benchmark-skill`, searched by path for evaluation, units-of-study and pool files
- Titles, states, bodies, comments and review comments of pull requests and issues #1 to #27
