# B4 report: does the cluster structure of the pooled data hold when the data are filtered by a metadata flag?

Agent B4 (Track B), for Mrinal Joshi. **Interim report, about 14:40 UTC on 2026-11-13.** Methods, sources and the
protocol fixed before any result: `methods.md`. Every step, job ID and decision: `actions_reasons_log.txt`.
Tables: `tables/<object>/` (copied from NEMO `results/sort_audit/analyses/metadata_sensitivity_clustering/tables/`).

**Not blind.** The clusters are named with the teams' own labels (`cell_type`, `cell_state`), only so that they can
be read. The labels play no part in any measure.

## Status

| Part | State |
|---|---|
| excGSE263468, custom object: the 8 testable halves (sex, apoe4, age, pmi) | **Interim.** 51–61 of the 100 matched random subsets per half have run; the rest are running (jobs 63973556/7, done about 15:40 UTC). Verdicts below can still move |
| excGSE263468, fable5.1 object: `sex` (the team check) | **Final** (100 matched random subsets per half) |
| excGSE263468, custom: chemistry, region, sort, study leave-outs (12 halves) | Pending (queued after the matched subsets). Verdict already fixed by design: **not separable from study** (each of these flags puts whole studies on one side in this pool) |
| Seed-to-seed ceiling, full data | Pending (job 63974221: 5 extra seeds for custom, 2 for fable5.1). The cell-subsample baseline is done for fable5.1 only |
| ALL pool, custom object (21 halves; chemistry, region and sort are testable there because they split GSE263468's libraries) | Pending (job 63974237, about 3 h; it aggregates all three objects when it ends) |

## 1. Headline table

Each cell: the half's value (median of its matched random subsets; the half's percentile among them). Arm **H** is
the custom team's protocol (Harmony on study-plus-sequencing batch); arm **U** is the same without integration. A
low percentile means the half reproduces the full-data structure *worse* than random subsets with the same number
of donors per study and per condition. Rule fixed in advance: **structure changes** if the half's one-sided
*p* ≤ 0.025 for AMI or for kNN preservation (Bonferroni over the two); otherwise **holds**. Every subset is run on
50,000 nuclei (or all, if fewer).

### excGSE263468, custom team's object (401,767 nuclei, 138 donors). INTERIM

| Flag | Half | Donors (nuclei) | Studies split by the flag / wholly in | R so far | AMI, H | kNN pres., H | Mean best Jaccard, H | AMI, U | kNN pres., U | Verdict H | Verdict U |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sex | female | 60 (138,754) | 5 / none (GSE243292 is all male) | 60 | 0.838 (0.834; 60th) | 0.499 (0.535; 8th) | 0.675 (0.703; 28th) | 0.870 (0.873; 37th) | 0.578 (0.614; 5th) | holds | holds |
| sex | male | 78 (263,013) | 5 / GSE243292 | 51 | 0.839 (0.840; 45th) | 0.562 (0.562; 49th) | 0.666 (0.673; 29th) | 0.895 (0.898; 41st) | 0.660 (0.661; 45th) | holds | holds |
| apoe4 | ε4 carrier | 17 (72,397) | GSE243292, GSE327289 / none | 60 | 0.820 (0.808; 83rd) | 0.287 (0.296; 10th) | 0.679 (0.657; 67th) | 0.828 (0.835; 13th) | 0.296 (0.304; 13th) | holds | holds |
| apoe4 | no ε4 | 21 (66,759) | GSE243292, GSE327289 / none | 52 | 0.803 (0.775; 96th) | 0.258 (0.239; 92nd) | 0.587 (0.585; 54th) | 0.830 (0.843; 14th) | 0.269 (0.250; 87th) | holds | holds |
| age | ≥ 72 y | 44 (26,278) | GSE327289 / none (only GSE327289 donors) | 61 | 0.688 (0.679; 80th) | 0.181 (0.189; **1.6th**, p = 0.032) | 0.395 (0.387; 59th) | 0.670 (0.669; 56th) | 0.198 (0.206; **1.6th**, p = 0.032) | holds (borderline) | holds (borderline) |
| age | < 72 y | 43 (136,609) | GSE327289 / GSE284141 (92 % of the half's nuclei) | 52 | 0.804 (0.822; **0th**, p = 0.019) | 0.352 (0.353; 27th) | 0.670 (0.690; 15th) | 0.835 (0.850; **1.9th**, p = 0.038) | 0.371 (0.372; 33rd) | **changes** (interim) | holds (borderline) |
| pmi | ≥ 26.5 h | 8 (57,927) | GSE284141 / none (PMI is recorded only there) | 60 | 0.822 (0.775; 98th) | 0.236 (0.263; 8th) | 0.650 (0.561; 97th) | 0.809 (0.810; 42nd) | 0.246 (0.279; 7th) | holds | holds |
| pmi | < 26.5 h | 8 (68,025) | GSE284141 / none | 52 | 0.757 (0.791; 12th) | 0.269 (0.263; 65th) | 0.543 (0.574; 17th) | 0.803 (0.811; 37th) | 0.287 (0.284; 64th) | holds | holds |
| chemistry | 10x v3 / other | 122 / 21 | none / all (GSE243292 is 10x v2 by its barcodes, so "other") | – | pending | | | | | not separable from study | |
| region | frontal / other | 51 / 92 | none / all | – | pending | | | | | not separable from study | |
| sort | sorted / unsorted | 76 / 67 | none / all (sorted = GSE327289 only) | – | pending | | | | | not separable from study | |
| study | each left out (6) | | – | – | pending | | | | | not separable from study | |

### excGSE263468, fable5.1 team's object (396,375 nuclei), flag `sex`, with the fable5.1 protocol. FINAL

| Half | Donors (nuclei) | R | AMI, H | kNN pres., H | Mean best Jaccard, H | AMI, U | kNN pres., U | Verdict H | Verdict U |
|---|---|---|---|---|---|---|---|---|---|
| female | 60 (142,594) | 100 | 0.829 (0.840; 18th) | 0.356 (0.349; 70th) | 0.662 (0.681; 27th) | 0.855 (0.855; 51st) | 0.453 (0.462; 28th) | holds | holds |
| male | 78 (253,781) | 100 | 0.852 (0.843; 89th) | 0.334 (0.331; 62nd) | 0.760 (0.745; 69th) | 0.889 (0.881; 81st) | 0.462 (0.448; 84th) | holds | holds |

Ceiling at the same size (all donors, 50,000 random nuclei, 10 seeds; fable5.1): AMI 0.842 (H) and 0.866 (U),
kNN preservation 0.365 (H) and 0.513 (U). The sex halves sit inside that range.

### ALL pool: pending

## 2. Reading (what was run, then what I infer)

**Ran.** Seven of the eight testable halves of the excGSE263468 pool reproduce the full-data clustering and
neighbourhoods as well as random subsets with the same donors per study and per condition do, in both arms. The one
interim exception is `age < 72 y` on AMI in arm H.

**Sex does not change the structure, in either team's object.** On AMI and mean best Jaccard the female and male
halves sit between the 18th and 89th percentile of their matched nulls, with the custom protocol and with the
fable5.1 protocol, with and without integration. The lowest value is the female half's kNN preservation in the custom
object (8th percentile in arm H, 5th in U; p = 0.10 and 0.07), above the threshold and not seen in fable5.1 (70th
and 28th). This is the clearest answer, and it does not depend on the team.

**`age < 72 y` (interim "changes") is a narrow result and probably not about age.** The half is all 16 GSE284141 donors
(92 % of its nuclei, identical in every random subset) plus the 27 younger GSE327289 donors; only that 8 % varies
between the half and its null. In GSE327289 the younger donors are enriched for corticobasal degeneration and Pick's
disease (10 of 24 younger tauopathy donors, against 5 of 24 older), which the shared condition field lumps together as
"Non-AD dementia". So the flag is confounded with tauopathy subtype inside one vascular-enriched study. The effect is
small (AMI 0.804 against a null median of 0.822), no single population is lost (section 3), arm U does not pass the
threshold (1.9th percentile, p = 0.038), and 40 % of the null is still to run. Treat as provisional.

**`age ≥ 72 y` is borderline on neighbourhoods in both arms** (1.6th percentile). This half is 44 GSE327289 donors
only (vascular and immune nuclei); its value is low in absolute terms because the cell types it holds are a small,
fine-grained part of the reference.

**APOE ε4 and PMI hold.** Note what they can test: APOE ε4 is recorded in GSE243292 and GSE327289 only, PMI in
GSE284141 only (8 against 8 donors), so their halves are small, single- or two-study subsets.

**Size matters more than any flag, as expected.** Absolute values move far more between flags than between a half and
its null (AMI 0.69 to 0.84 across halves; null spreads of about ±0.03), because the halves differ in which studies and
how many donors they contain. That is why every comparison is against matched random subsets.

## 3. Which populations depend on which flag (per reference cluster). INTERIM

For each reference cluster (40 in arm H) and each half: the best Jaccard match in the half, against the same in its
matched random subsets. Fates, fixed in advance (methods 1.7): *lost with the flag* (best Jaccard ≤ 0.5, below the 5th
percentile of the null, null median > 0.5); *lost with size* (null median ≤ 0.5 too); *absent* (fewer than 30 nuclei
of it in the half). One- and two-donor clusters (B1's rule: one donor ≥ 90 %, or two donors hold 90 %) are reported
separately.

**Losses a flag could explain (arm H, custom).** 4 of 156 eligible half × cluster pairs, which is no more than chance
(a 5 % screen on 156 pairs expects up to about 8):

| Half | Reference cluster (team label) | Nuclei in half | Best Jaccard | Null median (5th pct) | Fate | Same in arm U? |
|---|---|---|---|---|---|---|
| sex = female | H20 Sst interneurons | 711 | 0.39, merged into another cluster | 0.91 (0.47) | lost with the flag | **yes** (U4 Sst, 0.39 vs 0.92) |
| sex = female | H7 Pvalb interneurons | 1,204 | 0.49 | 0.86 (0.56) | lost with the flag (at the 5th percentile) | no |
| sex = male | H2 L4 IT neurons | 701 | 0.20, merged | 0.86 (0.29) | lost with the flag | no |
| apoe4 = ε4 carrier | H8 protoplasmic astrocytes (small subcluster, 2,742 nuclei) | 467 | 0.26, merged | 0.83 (0.68) | lost with the flag | no |

Arm U gives 10 of 170 (also at chance level), mostly different clusters. fable5.1 (final): 1 of 43 in each arm (an
L2/3 IT cluster in the female half). Only the Sst merge in the female half recurs across arms, and not in the fable5.1
object. My reading: **no population depends on a flag**; the Sst result is the one to re-check when the null is
complete.

**Lost with size, not with the flag** (60 pairs in arm H): the same clusters dissolve in random subsets of the same
size. They are the oligodendrocyte subclusters (H23–H26, a continuum split three or four ways), a 309-nucleus OPC
cluster (H3), the 2,742-nucleus astrocyte subcluster (H8), the neuron + glia doublet cluster (H4) and the stress
cluster (H13). These are fragile partitions of the full data at resolution 1, not populations that a flag removes.

**One-donor and one-study clusters** (absent from any half that lacks their donor or study; B1 lists the same ones):

| Reference cluster | Nuclei | Defined by (B1's reading of the matching team cluster) |
|---|---|---|
| H1 Exc heat-shock, low quality | 753 | one donor, GSE284141_D04 |
| H10 L2/3 IT single-sample | 1,350 | one donor, GSE284141_D12 |
| H35 Ependymal (CFAP54/FOXJ1) | 1,165 | one donor, GSE303823_DLB_6 (ventricle in the dissection) |
| H37 Reactive astrocyte CHI3L1+ | 303 | one donor, GSE303823_DLB_8 |
| H38 SPP1+/CD163+ macrophage-like | 168 | one donor, GSE303823_DLB_8 |
| H31 Oligo + MSN + microglia doublets | 216 | two donors, GSE303823 |
| H28 Oligodendrocyte heat-shock | 2,422 | two donors, GSE287652 |
| H36 MSN-like striatal neurons | 8,796 | study GSE303823 (B1's "dementia neurons") |
| H21 Striatal-like GABAergic | 2,611 | study GSE303823 |
| H33 Exc heat-shock high (entorhinal) | 626 | study GSE287652 |

In this table's halves these clusters are absent because their donor or study is not in the half (43 and 20
half × cluster pairs in arm H). They are composition, not structure, and are kept apart from the flag losses above.
Full table: `tables/EXC_custom/cluster_recovery.tsv` (column `fate`; `one_or_two_donor_cluster`, `defining_donors`,
`b1_defined_by`).

## 4. Seed-to-seed ceiling: pending

The reference reproduces the teams' own clustering: AMI 0.89 with the custom team's resolution-1 clusters (40 vs 39
clusters), 0.86 with fable5.1's (37 vs 38), 0.91 for the ALL pool (43 clusters). The full-data seeds (custom 1–5,
fable5.1 1–2) and the custom cell-subsample baseline are running. For fable5.1 the cell-subsample baseline (all donors,
50,000 nuclei, 10 seeds) gives AMI 0.84 (range 0.84–0.85), so a 50,000-nucleus subset recovers the full partition to
about 0.84 whatever is removed; the flag halves are judged against that, not against 1.

## 5. With and without integration

* Arm U (no integration) gives higher AMI and kNN preservation for every subset, because there are fewer steps whose
  result depends on which cells are present. The verdicts agree between arms except `age < 72 y` (H changes, U
  borderline).
* B1 found that within a cell class donor explains 23 % of the custom embedding's variance and 4 % of fable5.1's: the
  custom team corrected study-plus-sequencing batch, fable5.1 corrected each sample. The sex answer is the same under
  both, so it does not depend on how much donor structure the integration leaves.
* **GSE327289's AD donors all sit in one sequencing batch** (`ADprogression`) and its tauopathy donors in the other,
  with the 12 controls split 7 / 5. The custom team's Harmony key includes that batch, so arm H removes most of what
  separates AD from tauopathy (and part of AD from control) inside GSE327289. This does not bias the half-versus-null
  comparison (draws are matched on condition, hence on batch for AD and tauopathy donors), but arm H cannot show
  structure that follows condition inside GSE327289. It bears on the `age` and `apoe4` halves, whose varying part is
  largely GSE327289; arm U is the one to read for those.

## 6. Figures (pictures only; no conclusion is drawn from them)

* `figures/EXC_custom/umap_<flag>.png`, `figures/EXC_fable/umap_sex.png`: the full-data UMAP and each half's own UMAP,
  coloured by the reference clusters (legend: `reference_cluster_legend.png`).
* `figures/<object>/null_distributions.png`: each half (red) against its matched random subsets (grey).
* `figures/<object>/recovery_heatmap_H.png`: best Jaccard of every reference cluster in every half.

## 7. What is provisional

* Every excGSE263468 custom number above (51–61 of 100 null draws). The final verdict rule needs the full 100.
* Per-cluster flags are a screen at about the chance rate, not findings.
* Subsets are run at 50,000 nuclei, so populations under about 0.1 % of the pool are not assessable in a subset.
* kNN preservation is low in absolute terms (0.18–0.66): a subset's own HVGs, PCA and Harmony differ from the full
  data's, so neighbour sets overlap only partly even when clusters agree. It is informative only against the null.
* Pending: the study-level halves (verdict fixed), the ceiling, the ALL pool.
