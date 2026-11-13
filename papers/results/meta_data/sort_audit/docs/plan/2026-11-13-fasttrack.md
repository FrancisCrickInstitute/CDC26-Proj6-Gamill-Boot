# Fast track: the sort audit on labels that already exist

Written 2026-11-13, about 12:30 UTC, by the orchestrating agent, on Mrinal's instruction: skip cell typing wherever the teams have already done it, run new cell typing only on the sorted cells, and produce the overlap metrics (Jaccard with jackknife intervals and the other comparisons) as fast as possible.

This runs beside the full build (`2026-11-13-implementation-plan.md`) and does not wait for it. Six agents, F1 to F6. Every one of them reads this file, then `docs/context/project-context.md`, `docs/context/nemo-facts.md`, and the spec sections its own brief names (`docs/spec/2026-11-13-sort-audit-design.md`).

## 1. What already exists on NEMO

Paths are under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/`. All are other people's files except `azimuth_panhuman/`: read only. Facts below are from `docs/research/R5-team-pipelines-and-pooled-dataset.md` (sections 3 to 6), which has the detail and says how each fact was established.

| Source | Object | Cells | Labels per cell | Notes |
|---|---|---|---|---|
| Team "custom" | `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` (35 GB) | 831,505 of 891,195 loaded, all seven studies | `cell_class`, `cell_type` (27 values: SEA-AD subclass names, glia, three QC labels; curated per cluster); `mmc_class`, `mmc_subclass`, `mmc_supertype` and their `_prob` (MapMyCells on the SEA-AD taxonomy, **per cell**) | `obs` has `study`, `donor_id`, `sample_id`, `region`, `chemistry`, `sort_fraction`, pathology fields. Cell IDs `GSE263468_<barcode>`. Authors' labels are not in it: they are in `skills_custom/TIER1n2/data_prep/<GSE>/author_labels_sidecar_NOT_USED.csv.gz` |
| Team "fable5.1" | `fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad` (37 GB) | 795,981, all seven studies | `cell_type_coarse` (17 values), `cell_type`, `cell_type_fine`, `cell_type_ontology_id` (curated per cluster) | Doublets removed. `obs` also holds the authors' labels (`author_cell_type`, `author_cell_type_major`, `author_subcluster`). In this object "All nuclei" means both GSE263468's unsorted fraction and every unsorted study; separate them by `study` |
| Team "clawbio" | `clawbio_skill/TIER1_TIER2/` | not final at 09:19 UTC | `major_celltype`, `fine_celltype` | Check whether a final object exists now. Loads only AD and control donors of GSE303823 and GSE327289 |
| Ours | `azimuth_panhuman/<GSE>/<GSE>_panhuman_azimuth_labels.csv.gz` | every nucleus of GSE263468, GSE243292, GSE303823, GSE284141 (813,010) | Pan-human Azimuth, **per cell**, no metadata used | Read with `keep_default_na=False`. Use `final_level_labels`, `full_hierarchical_labels`, `level_1_labels` … `level_8_labels`, `final_level_confidence`. Not the `azimuth_broad/medium/fine` columns. Cell IDs `GSE263468:<barcode>`. See `code/README.md` |
| Authors | sidecars as above; `papers/results/meta_data/cell_types/` on GitHub branch `cell-type-ontology-mapping` | | `cell_types_top4_with_cl.tsv` gives a `harmonised_class` for the authors' published labels of the four Tier 1 studies. GSE284141's deposit holds only cluster numbers; the names of its 38 clusters are in `cell_types_top4.tsv` | |

Two things about the teams' labels that every result must state: they were made by pipelines that could see the sort column, and the curated ones are smoothed over clusters. The per-cell MapMyCells labels (`mmc_*`) and our Azimuth labels do not use metadata at all, so the sort cannot have influenced them.

The NeuN-sorted nuclei of GSE263468 are therefore **already typed** by four routes: the custom team (curated and per cell, after its quality control: about 237,000 of 259,454), fable5.1 (curated, after its quality control), clawbio when it finishes, and our Azimuth run (all 259,454). F2 adds one more, our own, so that the sorted cells carry a blind per-cell subtype label for every nucleus.

## 2. The six agents

| Agent | Job | NEMO folder (under `results/sort_audit/fasttrack/`) | Waits for |
|---|---|---|---|
| F1 | Harvest every existing label into one per-cell table (section 3) | `harvest/` | nothing |
| F2 | Our own per-cell MapMyCells subtype labels on GSE263468's sorted nuclei (and its unsorted nuclei, in a second parallel job, so both fractions are typed identically) | `mmc_gse263468/` | nothing |
| F3 | The negative sort test (spec section 6) on the NeuN-sorted fraction of GSE263468 and on GSE327289 | `negative/` | F1 |
| F4 | Overlap between labellings: per cell and per class, Jaccard with donor jackknife intervals, kappa, ARI, AMI, transition tables, for all seven studies | `concordance/` | F1 |
| F5 | The positive sort test (spec section 7) for GSE263468: paired, then against the pool | `positive/` | F1 (F2 for the second pass) |
| F6 | The correlation mapper (spec 7.9): expression profiles of sorted neurons against pool neurons, subtype by subtype | `profiles/` | F1 |

F3 to F6 do not sit idle while F1 works: each writes and tests its analysis code first, on a small synthetic table in the format of section 3, then runs it when the table appears. F1 writes `harvest/READY` when the table is complete and checked. Check for it between steps; if it is not there yet, keep developing. If it has not appeared two hours after you started, report and stop.

## 3. The harvested table (F1 writes; F3 to F6 read)

On NEMO: `results/sort_audit/fasttrack/harvest/cells.tsv.gz`, one row per cell in any of the seven deposits (891,195 rows), tab-separated, header row. Read with `keep_default_na=False`. Booleans are `true` and `false`. Empty means "none" or "not in that object".

| Column | Meaning |
|---|---|
| `cell_key` | `<accession>:<barcode as deposited>`, the one join key across all sources |
| `study`, `library`, `donor` | Accession; the deposit's sample or library ID; donor (where a library pools donors, the library) |
| `region`, `region_group` | As recorded; one of `frontal`, `parietal`, `occipital`, `temporal`, `entorhinal` (spec 7.3) |
| `chemistry`, `chemistry_family` | As recorded; `10x`, `dropseq` |
| `fraction` | `neun_sorted`, `depletion_sorted`, `unsorted` (no selection for a cell type, including dye-only sorts) |
| `pathology_group` | `low`, `intermediate`, `high` or empty (spec 7.3; F1 states the mapping) |
| `n_counts`, `n_genes`, `pct_mito` | From the raw counts, mitochondrial fraction on the 13 protein-coding genes |
| `author_label`, `author_label_major`, `author_class` | The authors' label strings, and the broad class (below) |
| `cus_in_final`, `cus_cell_class`, `cus_cell_type`, `cus_class` | Custom team: in its final object or not; its curated labels; broad class |
| `cus_mmc_class`, `cus_mmc_subclass`, `cus_mmc_supertype`, `cus_mmc_subclass_prob`, `cus_mmc_supertype_prob`, `cus_mmc_broad` | Custom team's per-cell MapMyCells labels; broad class from the subclass |
| `fab_in_final`, `fab_coarse`, `fab_type`, `fab_fine`, `fab_cl_id`, `fab_class` | fable5.1 |
| `cla_in_final`, `cla_major`, `cla_fine`, `cla_class` | clawbio, if a final object exists |
| `az_final`, `az_path`, `az_confidence`, `az_unplaced`, `az_class` | Our Azimuth labels (four Tier 1 studies); `az_unplaced` true for "Unassigned" or a label path that is not one chain |

F2's labels are added by F2 as a separate file, `mmc_gse263468/labels.tsv.gz` (`cell_key`, `mmc_class`, `mmc_subclass`, `mmc_supertype`, their `_prob` columns, `mmc_broad`), not into F1's table.

**Broad classes.** The twelve of the spec, spelled: `excitatory_neuron`, `inhibitory_neuron`, `astrocyte`, `oligodendrocyte`, `oligodendrocyte_precursor`, `microglia`, `other_myeloid`, `lymphoid`, `endothelial`, `mural`, `fibroblast`, `ependymal`; plus `outside_vocabulary` for anything else, including QC labels, doublets and labels from other organs. F1 writes the mapping it used for every vocabulary to `harvest/vocab_to_class.tsv` (`source`, `column`, `value`, `n_cells`, `broad_class`, `basis`). These mappings are provisional: another agent is making the definitive ones for Azimuth and SEA-AD, and F1's are replaced by those when they arrive. For the authors' labels of the Tier 1 studies, use `harmonised_class` from `cell_types_top4_with_cl.tsv`.

F1 also writes `harvest/README.md` (sources, joins, how many cells each source covers per study, every mismatch) and `harvest/vocab_to_class.tsv`, then `harvest/READY`.

## 4. Statistics: one set of methods for all four analysis agents

The donor is the unit of replication in every interval. Cells from one donor are not independent.

- **A proportion** (an off-target fraction, a class's share): ratio estimator over donors, variance from donor-level residuals, effective sample size n_eff = p(1 − p)/var, deflated for the design degrees of freedom (donors − 1) as Korn and Graubard define it and truncated at the actual count. Report the Korn-Graubard interval (Clopper-Pearson on that n_eff) and the Wilson interval on the same n_eff. With zero observed, give the donor-level bound 1 − 0.05^(1/D) instead.
- **Any other statistic** (a per-class Jaccard, kappa, ARI, AMI, a relative capture, a correlation): delete-one-donor jackknife. Pseudo-values θ_i = Dθ − (D − 1)θ_(−i); estimate their mean; standard error from their variance; 95% interval with the t quantile on D − 1 degrees of freedom. Report the leave-one-donor-out range beside it.
- **Per-class Jaccard on the same cells** J_k = |A_k ∩ B_k| / |A_k ∪ B_k|: report the Wilson interval on the design-adjusted n_eff (J is the proportion of the union that is in both) and the jackknife interval. A class empty on both sides has no value, never 0 or 1.
- **Two denominators** for anything that depends on which cells are kept: every deposited cell, and cells in the relevant team's final object.
- **By chemistry** for GSE263468 (10x and Drop-seq separately and together).

The reasoning and sources are in the spec (6.5, 7.5 to 7.6) and in `docs/prompts/briefs/celltype-concordance-skill-brief.md`. A statistics module with these intervals is being built in the `celltype-concordance` skill (`/Users/mj/Documents/ClawBio-worktrees/celltype-concordance/skills/celltype-concordance/celltype_concordance_stats.py`); copy what you can use, do not edit that worktree, and say what you took.

## 5. Rules for the fast track

- **Compute on NEMO.** Mrinal asked for all compute to run there. Write and test code on this Mac against small synthetic tables; run every real analysis as a Slurm job through the project launcher (`docs/context/nemo-facts.md`; always set `BABS_CMD`, always name `--partition=ncpu`). Login nodes: listing, small text files, `sbatch` only.
- **Size.** At most 16 CPUs, 128 GB and 4 hours per job; at most four of your jobs queued or running at once. Check free space before a large write.
- **Your folder only.** Write only inside your own folder under `results/sort_audit/fasttrack/`. Never change, move or delete anyone else's files, never cancel another's job, never read `env/.env` or `env/.env.local`. A Python environment with pandas, h5py, anndata and scipy exists at `results/azimuth_panhuman/env/venv` (read-only use). If you need more, build a small environment in your own folder with `uv` and do not leave a private download cache behind.
- **Code is kept.** Put every script you run under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/<your folder>/`, copy it to NEMO with `rsync` or `scp` (never paste into a terminal), and keep a `actions_reasons_log.txt` in your NEMO folder: each step, the command, the job ID, what came out. Copy your small result tables and report back to the same local folder. These scripts become rules of the Snakemake workflow later, so keep each one a plain command with named inputs and outputs.
- **No tuning to the answer.** Every threshold you use is written down before you look at the result it affects, and the report says where it came from. If you change one after seeing a result, say so and give both results.
- **Report.** Each analysis agent writes `REPORT.md` in its folder: the headline numbers in a table, each with its interval and denominator; what each number means in one sentence; every caveat that bears on it (non-blind team labels, cluster smoothing, cells lost to QC, gene gaps in GSE263468, Drop-seq depth). Your final message leads with the headline numbers, then separates what you ran from what you inferred, and lists what failed or was skipped.
