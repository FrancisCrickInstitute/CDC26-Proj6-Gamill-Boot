---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2836
received: 2026-11-13T13:06Z
agent_session: ses_e2b4461adffegGebtk6hUls4gy
state: completed
description: Resume F7 marker evidence
---
<subagent sessionID="ses_e2b4461adffegGebtk6hUls4gy" state="completed" description="Resume F7 marker evidence">
The evidence for GSE263468 and GSE327289 is complete. `READY` was written at 13:00:20 UTC with just those two studies, and nine seconds later it was updated to say all seven are in. `evidence.tsv.gz` on NEMO now has 891,195 nuclei: GSE263468 (424,528), GSE327289 (37,265), then the five unsorted studies. Every row has a unique `cell_key`. `n_counts`, `n_genes` and `pct_mito` match F1's own calculation for every nucleus.

**Panel genes dropped by the pruning rule (spec 6.2), per study:**

| Study | Dropped | Not in the matrix at all |
|---|---|---|
| GSE263468 | AQP4 (detected in 0.07% of nuclei vs 4.3% for the rest of its panel), PLP1 (0.41% vs 9.4%), PDGFRA (0.91% vs 14.1%), CLDN5, ACTA2, TMEM119, NKG7, LUM, COL1A2, FOXJ1 | none |
| GSE327289 | CBLN2, TMEM119 | 16 genes, including five of the eight inhibitory-neuron genes |
| GSE243292 | FCN1, LUM, FOXJ1 | none |
| GSE303823 | FCN1, S100A9, MS4A1, LUM, FOXJ1 | none |
| GSE284141 | TMEM119, MS4A1, CNN1, LUM, FOXJ1 | none |
| GSE138852 | none | 21 genes; the lymphoid panel is left with CD247 only |
| GSE287652 | LUM, FOXJ1 | none |

In GSE263468 the rule caught AQP4 and PLP1, the known gaps. (SNAP25 is in no panel.) GFAP, detected in 1.1% of nuclei, was kept because that is above the cut-off. After pruning, the GSE263468 OPC panel rests on 3 genes, endothelial on 5 and mural on 6.

**What I ran**
- **Panels, fixed before any data was read.** 75 genes across the twelve classes, 4 to 8 per class, with no gene in two panels. The table's SHA-256 (`e36daadf…`) is in the log. Pan-neuronal genes (SNAP25, SYT1) and RBFOX3, the NeuN sort marker, are in no panel, so "any neuron" means the larger of the two neuron fractions. Every left-out gene and its reason is in `panel_excluded.tsv`.
  - The team's draft panel is no longer at `evals/tech_eval_test/` on NEMO. I used the copy on GitHub branch `evals-technical` (commit `a1b9239`).
  - None of the three sources has markers for other myeloid cells or for non-T lymphoid cells. I added those genes from two papers I did not re-read: Van Hove 2019 and Hao 2021.
- **Jobs on NEMO**, all completed (job IDs in the log):
  - one environment build plus a synthetic test (planted gaps were pruned, planted doublets scored 0.20 against 0.045 for single nuclei);
  - four evidence jobs, each 5 to 7 minutes;
  - two assembly jobs, chained so the two sorted studies went in first;
  - a cross-check against F1's counts and a read-back check of the final file.
- **I re-checked everything after the rate-limit pause.** The jobs had finished before it, and I checked their status and outputs before assembling. The panels were not changed after I saw results.

**What I inferred, not tested**
- PDGFRA, CLDN5 and ACTA2 in GSE263468 probably have the same counting gap as AQP4 and PLP1.
- The pruning of LUM, FOXJ1, MS4A1, NKG7 and FCN1 in several studies probably reflects rare cell types rather than counting gaps. The rule cannot tell these apart; the per-library detection tables let a reader check.
- The doublet flags can't be compared across studies. The share flagged ranges from 0.08% (GSE303823) to 4.4% (GSE243292), because Scrublet places its cut-off per library. And in near-pure NeuN libraries the score is weak for neuron–glia doublets. All of this is stated in the `README.md`.

**What was left out or is limited**
- One GSE263468 library of 57 nuclei is too small for Scrublet, so its doublet columns are empty.
- GSE327289 has no mitochondrial genes, so its `pct_mito` is empty.
- GSE138852's `pct_mito` uses 11 of the 13 genes (MT-ATP8 and MT-ND6 are missing).
- No reference distributions or cell statuses were computed; that is F3's job.
- Inside the container `nproc` reported 1 CPU although 16 were allocated. The jobs were fast anyway, and I did not look into it.
- I did not touch `META_DATA.xlsx` or `analyses/`. Before your rule arrived I had run one `ls` of the project root (it did not show that file) and a `find` for the team's panel file; neither opened it.

Everything is in `results/sort_audit/fasttrack/evidence/` on NEMO. Scripts, log and the small tables are also in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/evidence/` on the Mac; open `README.md` first.
</subagent>
