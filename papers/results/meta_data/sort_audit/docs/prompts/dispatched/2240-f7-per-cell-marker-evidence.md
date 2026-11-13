---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2240
dispatched: 2026-11-13T11:46Z
agent: general
description: F7 per-cell marker evidence
background: True
follow_up_to: 
---
You are agent F7, added to a fast-track analysis for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job takes over the parts of two earlier work packages that were stopped by a provider rate limit before they produced anything: the marker panels (from package A12) and the per-cell marker evidence (from package A04), in the fast-track form.

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full; you follow its rules in section 5 and its statistics in section 4. Then `docs/context/project-context.md` and `docs/context/nemo-facts.md`, and the spec `docs/spec/2026-11-13-sort-audit-design.md` sections 4.4, 6.2, 6.3 and 6.4. The two earlier briefs are in `docs/prompts/dispatched/` (names ending `a04-skill-cell-evidence-profiler.md` and `a12-answer-key-and-marker-panels.md`); read them for the reasoning, but do not build the ClawBio skill or the answer key: neither is part of your job.

## Why this is needed

Agent F3 is running the negative sort test: does the NeuN-sorted fraction of GSE263468 contain cells that are not neurons? It has labels from several classifiers but no evidence that does not come from a classifier. A cell one classifier calls an oligodendrocyte could be a real oligodendrocyte nucleus, a neuron-oligodendrocyte doublet, a neuron carrying stray oligodendrocyte RNA, or a classification error. The marker evidence per cell is what separates those (spec 6.4).

## What to make

1. **Marker panels**, before you look at any data. `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/evidence/marker_panels.tsv`: for each of the twelve broad classes (fast-track brief, section 3), 4 to 10 genes with Ensembl ID, symbol and source. Sources: the marker lists the source papers used (R2 section 3 step 3 names several); the team's draft panel on NEMO (`evals/tech_eval_test/technical_evals/marker_panel.json`); and a teammate's table at `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/skill_custom/assets/markers_human_brain.csv`. Prefer genes specific to one class among the twelve; for close pairs (the two neuron classes; microglia and other myeloid; endothelial, mural and fibroblast) say which genes separate them. Avoid *RBFOX3* (the sort marker) as a neuronal marker, and say so. Commit the file locally (`git` is not needed; just write it and record its SHA-256 in your log) before step 2.
2. **Per-cell evidence** on NEMO, in `results/sort_audit/fasttrack/evidence/`: `evidence.tsv.gz` keyed by `cell_key` (the fast-track brief's rule), for every nucleus of GSE263468 (both fractions, 424,528) first, then GSE327289 (37,265), then the five unsorted studies (GSE243292, GSE303823, GSE284141, GSE138852, GSE287652), which supply the reference distributions. Columns: `cell_key`, `library`, `n_counts`, `n_genes`, `pct_mito` (13 protein-coding mitochondrial genes), `doublet_score` and `doublet_flag` (Scrublet, per library, recorded and never used as a filter; empty for libraries too small to score), and `marker_frac__<class>` for each of the twelve classes. Raw counts come from `results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad` (raw integer counts in `X`, Ensembl IDs in the `var` index). Stream the matrix in row chunks; never hold a dense matrix of cells.
3. **The pruning rule of spec 6.2**, applied per study before computing fractions: a gene is dropped from a study's panel when its detection rate in that study is less than a tenth of the median detection rate of the other genes in the same panel. GSE263468 is the case that matters: its matrix barely detects SNAP25, PLP1 and AQP4 because of how its authors counted reads (spec 4.4). Write `panel_used.tsv` (`study`, `broad_class`, `gene_id`, `symbol`, `detection_rate`, `kept`).
4. Write `READY` when GSE263468 and GSE327289 are done, with a note of which studies are still to come, then update it when the rest are done. Tell F3 nothing directly; I will.

## Rules

Fix the panels before computing anything on the data, and do not change them after seeing results; if you must, say so and keep both versions. Do not open any cell-type labels: the evidence is label-free by design. Up to 16 CPUs and 128 GB per job, at most four jobs at once. Keep scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/evidence/`, an `actions_reasons_log.txt` on NEMO, and a short `README.md` beside the outputs saying what each column is and its caveats (the doublet score is weak in a library that is nearly all one cell type).

Your final message leads with whether the evidence for GSE263468 and GSE327289 is complete, which panel genes were pruned in which study, then what you ran, what you inferred, and what was left out.
