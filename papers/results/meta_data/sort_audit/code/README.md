# Code snapshots

Copies of code that lives somewhere else, taken so that there is a record on GitHub.

| Folder | What it is | Where the working copy is | State at the snapshot |
|---|---|---|---|
| `nemo/azimuth_panhuman/` | The Pan-human Azimuth cell-typing run on NEMO: scripts, job logs, per-study manifests and checks, the combined summaries, the run's own `README.md` and `actions_reasons_log.txt` | `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/` | **Complete**, snapshot 2026-11-13 10:19 UTC. All 813,010 nuclei of four studies labelled. Not reviewed by a second agent |
| `skills/celltype-concordance/` | The `celltype-concordance` ClawBio skill: per-cell comparison of authors' and our cell-type labels on Cell Ontology terms, per-class Jaccard with donor-level confidence intervals | `/Users/mj/Documents/ClawBio-worktrees/celltype-concordance/skills/celltype-concordance/`, branch `feat/celltype-concordance`, based on `celltype-ontology-mapper` 0.2.2 (commit `09e2c611`) | **In progress**, snapshot 2026-11-13 09:12 UTC. Tests, demo data and `SKILL.md` exist. Not yet validated on NEMO |

The two skills the concordance skill builds on, `paper-celltype-extractor` and `celltype-ontology-mapper`, are on this branch under `SKILLS/skills_clawbio/`.

## The Azimuth run: what is and is not here

Not copied, because of size. They stay on NEMO in the folder above:

- the per-cell label tables, `<GSE>/<GSE>_panhuman_azimuth_labels.csv.gz` (and the same as `.parquet`);
- `combined/marker_by_predicted_label_all_studies.csv`, `combined/levels_without_label_all_studies.csv` and the per-study files of the same names;
- `inspect/gene_mapping_check/*_gene_stats.csv.gz`;
- the software environment (`env/`, 2.9 GB).

Three things to know before using the labels. The agent's full account is in `docs/handbacks/`.

1. **Use `final_level_labels` or `level_3_labels`.** The three refined columns (`azimuth_broad`, `azimuth_medium`, `azimuth_fine`) are unreliable for brain: they hold the string `False` for 13% to 27% of nuclei, and `azimuth_medium` is empty for most glia. Read the tables with `keep_default_na=False`, because `NA` and `False` are label values.
2. **The run was not blind in the sense of the sort-audit spec.** Its reader passes the sort column through, and its summaries are broken down by sort fraction. The classifier takes no metadata and no parameter was tuned on results, so the labels themselves cannot have been affected. The authors' labels were never opened.
3. **GSE263468's counts are depleted for a subset of genes** (SNAP25, PLP1, AQP4 and others), because the unspliced part of the authors' matrix is empty for them. Its labels rest on weaker input. The effect on them is not known.

When each piece is finished, the finished version replaces the snapshot: the skill moves to `SKILLS/skills_clawbio/celltype-concordance/`, and the NEMO scripts become rules in `workflow/`.
