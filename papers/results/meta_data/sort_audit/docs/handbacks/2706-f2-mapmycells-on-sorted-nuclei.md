---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2706
received: 2026-11-13T12:54Z
agent_session: ses_e2b4849ebffe82Qn9sAUFvIa05
state: completed
description: F2 MapMyCells on sorted nuclei
---
<subagent sessionID="ses_e2b4849ebffe82Qn9sAUFvIa05" state="completed" description="F2 MapMyCells on sorted nuclei">
Both fractions are labelled. `labels.tsv.gz` has one row for each of GSE263468's 424,528 nuclei (259,454 NeuN-sorted, 165,074 unsorted), every check passed, and `READY` is written. Splitting the study into two files does not bias the labels: it changes no more of them than re-running with a different random seed does.

**Run times** (16 CPUs each, both well within the 4 h limit):

| Job | Nuclei | Elapsed | Peak memory |
|---|---|---|---|
| NeuN-sorted | 259,454 | 5 min 09 s (mapping itself 235 s) | 18.9 GiB |
| Unsorted | 165,074 | 4 min 04 s (mapping itself 175 s) | 15.3 GiB |
| Independence check (5,000 sorted nuclei, 3 runs) | 5,000 | 3 min 23 s | 7.0 GiB |

**Independence check.** By the tool's design, a label can depend on the other nuclei in the file only through its random resampling, as long as the gene list is the same. All five runs used exactly the same 1,996 marker genes. On 5,000 random NeuN-sorted nuclei labelled on their own:

| Level | Full run vs subset alone: same label | Subset, seed 0 vs seed 1 | Same seed, repeated |
|---|---|---|---|
| class | 99.80% | 99.88% | 100% |
| subclass | 99.18% | 99.12% | 100% |
| supertype | 98.18% | 97.64% | 100% |

- **Composition:** it hardly moves. The shift between the full and subset runs is 0.0016, 0.0022 and 0.0086 on a 0–1 scale (total variation distance at class, subclass, supertype), and no single type's share changes by more than 0.08 percentage points.
- **Which labels change:** they are almost all ones the tool was already unsure of. Labels with a probability of 1 are kept 99.6–100% of the time; those below 0.5 only 74–77% of the time.

**Settings and genes.**
- **Settings:** the custom team's, unchanged, and recorded: same tool version, same reference file (checksum identical) and random seed 0. Their environment was used read-only; nothing new appeared in it.
- **Query files:** they hold only raw counts, Ensembl gene IDs and cell IDs.
- **Genes:** of the reference's 36,601 genes, 36,476 matched the query. I kept all 61,541 genes, where the team kept 43,692 after its own gene filter, so the marker genes overlap but are not identical (Jaccard 0.95). Labels for the same cells will therefore differ slightly from the team's.
- **Join:** `cell_key` matches our Azimuth table one-for-one.

**Quality measures.**
- **Ceiling effect:** the earlier warning is true at class level: 95% of nuclei score at least 0.9 and 87% score exactly 1. At supertype it is weaker: 74% score 0.9 or more.
- **Average correlation:** it has more spread but mostly measures sequencing depth (correlation with genes detected 0.56–0.67, against 0.29–0.38 for the probability). It also predicts whether a label holds up much less well (AUC 0.67 at supertype, against 0.83 for the bootstrap probability and 0.96 for the combined probability down the hierarchy).
- **What to use:** the bootstrap probability at class and subclass, and the combined probability at supertype.
- **Caution:** don't filter on average correlation. Depth differs between the two files (median counts 3,315 and 2,416), so a cut would remove nuclei unequally from the two fractions. None of these measures was tested against true cell types.

**Decision for you: `mmc_broad`.** The SEA-AD "VLMC" group contains pericytes and smooth muscle cells, and its "Microglia-PVM" group contains monocytes and lymphocytes. I assigned those to mural, other myeloid and lymphoid. This rule was fixed from the reference's type names before any label was read. F1's subclass-only rule would call them fibroblast and microglia, so the two broad columns disagree for these rare types. `vocab_to_class.tsv` has both versions, so whoever reconciles the two broad columns (you or F1) can choose one.

**What failed or was skipped.**
- **Failed:** the first assembly job stopped because the tool names its average-correlation column differently than I expected. I fixed the reader and re-ran it.
- **Not recorded:** my in-job memory sampler recorded nothing, so the memory figures are Slurm's.
- **Skipped by instruction:** I did not open the authors' labels or break any result down by fraction or metadata.
- **Your new rule:** `META_DATA.xlsx` and both `analyses/` folders were never touched.

**Caveats.**
- Every nucleus has a label, including low-quality ones and doublets.
- The reference is from temporal cortex, while GSE263468 is frontal, parietal and visual cortex, so area-specific neurons map to the nearest temporal type.
- The agreement intervals treat nuclei as independent, not donors.

Everything is in `results/sort_audit/fasttrack/mmc_gse263468/` on NEMO. Scripts, small outputs and `REPORT.md` are copied to `cdc26-sort-audit/fasttrack/mmc_gse263468/`.
</subagent>
