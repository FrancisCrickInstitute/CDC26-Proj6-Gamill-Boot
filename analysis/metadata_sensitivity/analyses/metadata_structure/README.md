# B1: which metadata shapes the pooled single-cell data

Agent B1 (Track B), for Mrinal Joshi. Local folder: `analyses/metadata_structure/`. NEMO folder: `results/sort_audit/analyses/metadata_structure/` (same `tables/` and `scripts/`; `work/` there holds the extracted `obs`, `obsm` and `obsp` of each object).

These analyses use labels and metadata the teams already computed. They are **not blind** in the sense of the full pipeline's spec.

## Ready now (step 1): the inventory and the flags

Written 2026-11-13 12:04 UTC; checked complete at 13:01 UTC. B2, B3, B4 and B5 can use them.

**Correction 14:20 UTC, after the independent review (`analyses/review/B1_structure_review.md`). Additions only; no existing value in any table changed.**
- `donor_flags.tsv` gains three columns at the end: `batch` (the donor's sequencing batch(es)), `barcode_whitelist`, and `sex_gene_counts` (XIST and chrY nuclei as counts). `library_flags.tsv` gains `barcode_whitelist` at the end. Version of 13:19 kept in `superseded/v1_2026-11-13T1340/`.
- **GSE243292 sex.** The statement below "no XIST counts at all (0 of 122,606 nuclei) … rests on chrY alone" was wrong. XIST is detected in 41 of 122,606 nuclei (0–4 per library), which is the male range of recorded donors (females: 48–98% of nuclei). Both XIST and chrY say male. The flag is unchanged.
- **GSE243292 chemistry.** Its barcodes prove a 10x *v2-generation* kit (the 737K-august-2016 list is shared by 3′ v2 and 5′ v1/v2), most likely 3′ v2 given the 3′ GEO description; `chemistry_from_barcodes` = `10x_3p_v2` should be read that way. `chemistry_flag` (`other`) is unaffected.
- **GSE327289: AD vs Control is not clean.** Every AD donor is in the "AD Progression" batch; 5 of the 12 control libraries (5 of 7 control donors) are also in "Tauopathy". Make the contrast within the AD Progression batch, or put batch in the model (`batch` column). The earlier "AD vs Control is clean there" in `report.md` v1 was wrong.
- **Which field holds condition in the objects.** Use `donor_flags.tsv` (`condition`), not the objects. `ad_path_stage` exists only in the custom ALL object and the custom sample tables; the custom excGSE263468 object has `ad_stage` (its "Control" is 25 of our 30 controls), fable5.1 excGSE263468 has `ad_pathology_stage` (its "1_Control" is 24 of 30), fable5.1 ALL has `disease_group` (3 of our controls in "AD", 9 in "Non-AD neurodegeneration"), ClawBio has `diagnosis_harmonised`.

**Update 13:19 UTC (`donor_flags.tsv`, `flag_donor_counts.tsv`, `metadata_inventory.tsv` rewritten; nothing removed):** the six pooled libraries of GSE138852 now have `sex_flag` (each library is single-sex by XIST/chrY detection: AD1_AD2, AD5_AD6, Ct3_Ct4, Ct5_Ct6 male; AD3_AD4, Ct1_Ct2 female, which matches the paper's 4 male / 2 female per group). New column `sex_gene_detection` gives, per donor, the share of nuclei with XIST and with chrY counts. GSE243292's "all 15 male" call is supported by chrY detection in every library (36–55% of nuclei, as in recorded males) ~~but its deposit has no XIST counts at all (0 of 122,606 nuclei), so the call rests on chrY alone~~ [corrected 14:20: XIST in 41 nuclei, male range; both markers say male]. Basis: `tables/sex_gene_detection_by_library.tsv` (script `07_check_sex_genes.py`).

| File (in `tables/`) | One row per | What it holds |
|---|---|---|
| `metadata_inventory.tsv` | object × `obs` column (525 rows, 5 objects) | concept, category, a description, the level at which it varies (`study`, `donor`, `library`, `cell`: the coarsest unit within which the column is constant, missing counted as a value), its values with cell and donor counts (≤30 levels) or range, missing cells, donors with no value, studies with and without values, and what the team's own inventory says about that concept |
| `object_keys.tsv` | pooled object (5) | path, size, which columns are study / donor / library, `X` and `layers` (with the team's note on what `X` holds), every `obsm` entry with its shape, `obsp` graphs, the representation and k the team's neighbour graph was built on, the cluster column the team annotated from, all cluster columns, all label columns |
| `donor_flags.tsv` | donor (184; for GSE138852 a pooled library of two donors) | harmonised metadata, `condition`, the eight flags of the shared definitions, and the number of nuclei the donor has in each pooled object (`cells_<object>`; 0 = removed by that team or not in that pool) |
| `library_flags.tsv` | library (386) | the library-level flags (`chemistry_flag`, `region_flag`, `sort_flag`) and the donor's condition. In GSE263468 one donor has several libraries that differ in chemistry, region and sort, so these three flags are per library there |
| `flag_donor_counts.tsv` | pool × scope × flag × group | donors of each condition in each group; `testable_AD_vs_Control` = at least 3 AD and 3 Control donors in that group. `scope` = `deposited` (every donor in the harmonised table) or one object (donors with ≥1 nucleus in it) |
| `flag_medians.json` | | the donor medians that split `age` and `pmi`, per pool |
| `chemistry_barcode_whitelist_check.tsv` | library | 10x chemistry inferred from the cell barcodes (fraction in the v2 and v3 whitelists) |

### Definitions used (read before using the flags)

- **Source.** Donor and library metadata come from the custom team's harmonised sample tables (`results/skills_custom/TIER1n2/data_prep/<GSE>/sample_metadata_harmonised.csv`), joined to every object through the library ID. The same 184 donors and 386 libraries therefore carry the same flags in all five objects.
- **`condition`** (shared definition). Built from the custom team's harmonised sample tables, where the field is `ad_path_stage` (the context file's name `ad_pathology_stage` is a fable5.1 field with other values; in the objects the fields differ again, see the 14:20 correction: read condition from this table, not from an object). `AD` = `High`; `Control` = `Low`; `Intermediate` = `Intermediate`; `Non-AD dementia` = `disease_category` "Other neurodegenerative" (DLB, PDD, CBD, PiD, PSP) whatever its Braak stage. The 21 tauopathy donors of GSE327289 that `ad_path_stage` puts at `Low` (19) or `Intermediate` (2) are therefore `Non-AD dementia`, not Control.
  - `Control` includes donors that are low-pathology but not diagnosed Control: 3 AD-diagnosed and 9 PART donors of GSE263468 (Braak 0–II), and the 6 asymptomatic ADN / amyloid-only / tau-only donors of GSE287652. Column `control_strict` separates them.
  - GSE138852: the unit is the pooled library (3 AD, 3 Control).
- **`sex_flag`**: recorded sex; for GSE243292 and GSE287652 (not recorded) the custom team's call from XIST/chrY expression (`sex_source` says which). Recorded and inferred sex agree for all 107 donors where both exist. GSE138852's pooled libraries: from XIST/chrY detection (see the update above). GSE243292 is male-only (XIST and chrY agree; `sex_gene_counts`).
- **`chemistry_flag`**: `10x_v3` against `other`. GSE243292's chemistry is "not stated" in every source; its barcodes are all in the 737K-august-2016 whitelist (100% of 121,693 nuclei in all 15 libraries; 10% in the v3 list, the same as known-v2 libraries), so it is a **v2-generation 10x kit, most likely 3′ v2** (that list is also 5′ v1/v2's; `barcode_whitelist`), and `other` either way. One GSE263468 10x v3 library (C0072) has numeric barcodes in the deposit and could not be checked.
- **`region_flag`**: `frontal` = BA9, DLPFC, prefrontal, frontal (BA10); `other` = BA7, BA17, ITG (BA20), entorhinal cortex.
- **`sort_flag`**: `sorted` = GSE263468 NeuN+ libraries and all of GSE327289; `unsorted` = everything else, including GSE263468's All Nuclei fraction and the nuclei-only (DAPI, DyeCycle) sorts of GSE138852 and GSE287652, which select nuclei, not cell types.
- **`apoe4_flag`**: recorded genotypes only (GSE263468, GSE243292, most AD/control donors of GSE327289). GSE284141's genotypes are in the paper per group, not per donor, so missing.
- **`age_flag_<pool>`, `pmi_flag_<pool>`**: at or above / below the donor median of that pool (ALL: age 73 y over 133 donors, PMI 15.5 h over 61 donors; excGSE263468: age 72 y over 87 donors, PMI 26.5 h over **16 donors, all GSE284141**). The excGSE263468 PMI split is GSE284141 against nothing: it cannot test anything across studies.
- **`study`**: leave-one-study-out rows are in `flag_donor_counts.tsv`.

## Version 3 (14:30 UTC), after the reviewer's follow-up

- `tables/design_null_neighbours.tsv` and `tables/covariate_tests_design_fixed.tsv`: columns `p_combined` (twice the smaller of the mixing and enrichment p-values; the primary neighbour result) and `q_combined` (BH within object) appended; `covariate_tests_design_fixed.tsv` also gains `verdict_v3`. Existing columns unchanged.
- `tables/clusters_defined_by_metadata.tsv`: column `classification_final` appended (EXC custom cluster 4: "QC artefact, two donors (GSE284141 D03, D06); not PMI-defined"; other rows equal `defined_by_v2`). No row removed.
- `report.md` v3: §0 lists the changes (AD and sex neighbourhood readings; Lamp5 qualifications; PMI wording). Version 2 files are in `superseded/v2_2026-11-13T1425/`.

## Version 2 (14:25 UTC), after the independent review

`report.md` and `methods.md` are rewritten; version 1 of both (and of this README, the flags and the ranking tables) is in `superseded/v1_2026-11-13T1340/`. **The conclusions that changed are listed in §0 of `report.md`.** New and changed files:

- `tables/design_null_r2.tsv`: R² tests with the design held fixed (the review's rerun, taken as the corrected result). Columns `object`, `covariate`, `r2`, `null_mean`, `p_design`, `q`.
- `tables/design_null_neighbours.tsv`: neighbour mixing, same-value enrichment and cluster cNMI with the design held fixed (step 08). Columns `object`, `covariate`, `statistic`, `value`, `null_mean`, `p_design`, `q`.
- `tables/covariate_tests_design_fixed.tsv`: both together, wide, with a verdict per statistic.
- `tables/neighbour_enrichment_all_edges.tsv`: same-value neighbour enrichment, comparable across covariates.
- `tables/cluster_ad_design_check_ALL_custom.tsv`: ALL custom clusters 4 and 25 with the design held fixed (step 09).
- `tables/clusters_defined_by_metadata.tsv`: v1 columns unchanged; appended `below_100_nuclei`, `passed_via_parent_group_exception`, `defined_by_v2`, `reading_v2`.
- `tables/covariate_ranking.tsv` is the v1 table (v1 null) and is kept unchanged for its effect sizes; its `p_*` / `verdict` columns are superseded by the design files.
- `results_v2/<object>/`: per-object outputs of step 08.

## Steps 2–5: done (13:40 UTC)

- `report.md`: the ranking of covariates, the clusters defined by one metadata value with a reading of each, where the teams disagree, and what it means for B2–B5.
- `methods.md`: the sources read and why each method was chosen or not.
- `figures/`: `fig1` ranking, `fig2` integration effect, `fig3_layout_<object>` UMAPs (pictures only), `fig4_cluster_composition_<object>`.
- `tables/`: `covariate_ranking.tsv` (+ `_wide`), `integration_effect.tsv`, `clusters_defined_by_metadata.tsv`, `clusters_dominated_by_composition.tsv`, `cluster_composition_all.tsv`, `cluster_donor_level_tests_all.tsv`, `cross_team_agreement.tsv`, `cross_team_cluster_match.tsv`, `pr542_cross_check.tsv`, `hvg_sex_genes.tsv`, `sex_gene_detection_by_library.tsv`.
- `results/<object>/`: the per-object outputs of step 02 (the layout subsamples stay on NEMO).
- `scripts/`: 00 extract → 01 inventory (01b chemistry from barcodes) → 02 metrics (one job per object) → 03 summary → 04 cross-team → 05 figures; 06 and 07 check sex genes.
