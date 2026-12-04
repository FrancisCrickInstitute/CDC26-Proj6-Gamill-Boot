# `rbfox3_by_subtype.tsv`: RBFOX3 (NeuN transcript) by neuronal subtype, unsorted nuclei only

Made by F6 (`scripts/02_profiles.py`, then `scripts/03_summarise.py`; NEMO jobs 63973082 and 63973083), 2026-11-13. It is the prediction for spec 7.8. It was computed from unsorted nuclei only. The rule and the code were fixed at 12:20 UTC, and the table was first produced at 13:08 UTC, before F5's capture result was known to F6. No sorted nucleus contributes to it.

**Reading it.** There is one row per SEA-AD neuronal subclass (`cus_mmc_subclass`). Rows are sorted by `rank`: 1 is the highest RBFOX3 and 18 the lowest.

- **`score_median_centred_log2cpm`.** For each study, we take the subtype's pooled RBFOX3 CPM. CPM is counts per million over the analysis genes, which are the genes measured in all four frontal studies that also pass the detection floors. We take log2(CPM + 1) and subtract the study's mean over its neuronal subtypes. The score is the median of that value over the four frontal 10x unsorted studies:
  - GSE263468 unsorted, BA9
  - GSE243292
  - GSE303823
  - GSE284141

  A score of −1 means half the RBFOX3 of the average neuronal subtype.
- **`score_min` and `score_max`.** The range of that value over the four studies.
- **`rank_without_GSE263468`.** The same ranking from the other three studies alone.
- **Per-source columns:**
  - `cpm_<source>`: pooled CPM.
  - `centred_log2cpm_<source>`: the centred value described above.
  - `detect_raw_<source>`: the share of nuclei with at least one RBFOX3 count.
  - `detect_at_1000_<source>`: the expected share after thinning every nucleus to 1,000 counts, which makes detection comparable across depths.
  - `n_cells_<source>`: number of nuclei.
  - `n_donors_ge10_<source>`: number of donors with at least 10 nuclei of the subtype.
  - `cpm_donor_mean_<source>` and `cpm_donor_sd_<source>`: mean and SD of CPM over those donors.
- **Extra sources, not used in the rank:**
  - `U263_paired10x`: GSE263468 unsorted 10x nuclei from units that also have a sorted library, all regions.
  - `U263_pairedDS`: the same for Drop-seq.
  - `U138852` and `U287652`: entorhinal cortex. GSE138852 has very few nuclei per neuronal subtype, so its values are noise.
- **`published_expectation`.** From R3 4.5: Pressl 2024 and Ruf 2026.

**Cells used.** Nuclei in the custom team's object with a `cus_mmc_subclass`, at least 300 genes, and not marked `Exclude (QC)` by that team.

**RBFOX3 detection was checked first** (spec 7.8). RBFOX3 passes both detection floors in every study, including GSE263468. Pooled unsorted-neuron CPM is 669 in GSE263468 against 255 to 462 in the others, so it is not one of GSE263468's under-counted genes.

**Consistency between studies.** The Spearman correlation of the per-study subtype values, over 18 subtypes, is 0.85 to 0.93 for every pair of the four studies (`tables/rbfox3_rank_consistency.tsv`).

**Caveat.** Spec 7.8 and R3 4.5 apply. Transcript level is a prediction about subtypes, not a measure of NeuN protein in a nucleus: the one study that measured both in the same nuclei found them inversely related (Chung 2021).
