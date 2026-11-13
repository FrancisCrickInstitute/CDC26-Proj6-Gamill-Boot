---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1051
received: 2026-11-13T09:28Z
agent_session: ses_e2beca055ffe4fIjkF9Md5rM9H
state: completed
description: R5 team pipelines and pool
---
<subagent sessionID="ses_e2beca055ffe4fIjkF9Md5rM9H" state="completed" description="R5 team pipelines and pool">
The report is at `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R5-team-pipelines-and-pooled-dataset.md`.

The pool is most likely the six-study "Tier 1 + Tier 2 minus GSE263468" object, which all three teams finished overnight. It was built by dropping the largest dataset, not by selecting unsorted studies, and it still contains the NeuN−/OLIG2− sorted GSE327289. No file anywhere names "the pooled dataset", so this is an inference.

## Objects that exist now

Paths are under `results/`. Checked 08:43 to 09:19 UTC; I opened no data objects.

| Path | What it is | Nuclei | QC state | Reveals the sort? |
|---|---|---|---|---|
| `skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad` | 6-study pool, log-normalised, annotated | 401,767 | After QC; doubtful nuclei flagged, kept | Yes: `nuclei_enrichment`. Also holds authors' labels |
| `fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad` | 6-study pool; `X` is raw, log-normalised layer | 396,375 | After QC; doublets and 4 clusters deleted | Yes: `enrichment` (from script). Also holds authors' labels |
| `clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad` | 6-study pool, 9,614 shared genes, AD and control donors only in two studies | 355,586 | After QC; doublets deleted | No sort column |
| `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` | 7 studies including GSE263468, annotated | 831,505 | After QC; flagged, kept | Yes: `sort_fraction` |
| `skills_custom/TIER1/final/TIER1_snRNA_AD_4studies_annotated.h5ad` | 4 Tier-1 studies, annotated | 735,346 | After QC; 2 clusters dropped | Yes: `sort_fraction` |
| `fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad` | 7 studies, annotated | 795,981 | After QC; doublets deleted | Yes: `sort_fraction`. Also holds authors' labels |
| `fable5.1_skill/TIER1/objects/06_annotated_final.h5ad` | 4 studies, annotated (written 08:12 today) | 660,135 | After QC; doublets deleted | Yes: `sort_fraction`, `orig_SORT` |
| `clawbio_skill/TIER1_TIER2/data/ATLAS/08_combined_counts.h5ad` | 7 studies, raw counts with per-study labels, not normalised | 747,746 | After QC | Yes: `meta_sort` (from script) |
| `clawbio_skill/TIER1/data/05_clawbio_clustered.h5ad` | 4 studies, clustered, not yet annotated (written 09:15 today) | 720,007 | After QC | Yes: `sort` (from script) |
| `skills_custom/TIER1n2/checkpoints/01_loaded.h5ad` | 7-study merge, raw counts | 891,195 | Before QC | Yes: `sort_fraction` |
| `skills_custom/TIER1/data_prep/GSE263468/GSE263468_prepared.h5ad` | GSE263468 alone, raw, every deposited nucleus | 424,528 | Before the team's QC | Yes: `sort_fraction`, study in cell IDs |
| `skills_custom/TIER1n2/data_prep/GSE327289/GSE327289_prepared.h5ad` | GSE327289 alone, raw, every deposited nucleus | 37,265 | Before the team's QC | Yes: constant `sort_fraction` |

`sort_fraction` is carried through to the final objects of both skills_custom runs and both fable5.1 runs that include GSE263468; a teammate's inspection job printed the columns.

## The pooled dataset

- **Best identification:** `results/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad`. Of the three six-study versions it keeps every donor, flags instead of deleting, and has a sort field. Which of the three Mrinal was told about cannot be settled from the files.
- **Why GSE263468 was left out:** size. The commit that added the prompt says "excluding the largest dataset", and the fable5.1 folder is `_nobig`. GSE327289 makes up 36,935 of the 401,767 nuclei.
- **Runner-up:** `results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad`, cut by `sort_fraction`. It is the only finished object with unsorted studies (400,198 nuclei) and the NeuN-sorted nuclei (238,902) under identical processing. In my judgement it is the better input for the positive test.
- **Paths to watch:**
  - `results/clawbio_skill/TIER1_TIER2/data/final/TIER1_TIER2_annotated.h5ad` is the only pooled object still being built. Its job is running, and I estimate it lands mid to late afternoon UTC.
  - Any new run folder under the three team folders, or a new folder under `results/`.
  - `evals/tech_eval_test/technical_evals/runs/`, which shows the objects the team treats as current.

## What is missing

**Negative test**
- A blinded copy of each sorted dataset. Every prepared object names the study and holds a sort column, and GSE263468 barcodes end in a library code that maps to a sort fraction.
- Cells the authors removed. Both deposits are post-QC, and GSE327289 is the authors' curated vascular object.
- Three more sorted datasets (GSE268599, GSE129308, GSE146639) are raw GEO files only; no team has loaded them.
- A fable5.1 log reports that SNAP25, PLP1 and AQP4 are barely detected in the GSE263468 source matrix, so marker-based purity calls on those genes are unreliable.

**Positive test**
- No file is an actual unsorted pool; it has to be cut by study. The team's own notes give two readings of "unsorted" (no flow sorting at all, or no cell-type selection), and the spec must pick one.
- The six-study pool does not contain the sorted nuclei, and its sibling seven-study run used different QC floors and labels.
- GSE287652 is sorted per sample, and no object records that.
- The team's draft vocabulary (13 Cell Ontology-based names, in `evals/tech_eval_test/technical_evals/cell_type_names.json`) stops at major classes, with no neuronal subtypes.
- No team hid the sort from its annotation step, so existing labels are not blind.

## Not determined

- Which object Mrinal was told about, and whether a further pool is planned.
- The exact `obs` schema of the fable5.1 six-study object and the ClawBio objects, and the layers of every object; these rest on scripts only.
- Anything recorded only in the teams' session transcripts, which are owner-only and which I did not read.

Two things outside the brief:
- **Azimuth run:** at 09:13 UTC the queue showed job 63967094 in `results/azimuth_panhuman` FAILED and its dependent 63967095 stuck; by 09:18 the dependent was gone. I touched neither.
- **Concordance folder:** `results/celltype_concordance/` did not exist at 09:18.
</subagent>
