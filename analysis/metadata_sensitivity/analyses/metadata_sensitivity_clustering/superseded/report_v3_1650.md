# B4 report: does the cluster structure of the pooled data hold when the data are filtered by a metadata flag?

Agent B4 (Track B), for Mrinal Joshi. **Version 3, about 16:50 UTC on 2026-11-13**: version 2 (16:10, revised after
the independent review `analyses/review/B4_clustering_review.md`, "sound with corrections") plus the ALL pool.
Versions 1 (14:40) and 2 are in `superseded/`;
what changed is listed at the end, with a reply to the review. Methods, sources and the protocol fixed before any
result: `methods.md` (changes after results are in its section 4). Every step: `actions_reasons_log.txt`.
Tables: `tables/<object>/`.

**Not blind.** Clusters are named with the teams' own labels (`cell_type`, `cell_state`) so they can be read; the
labels play no part in any measure, except that the ALL library-flag analysis (methods 1.8) uses the team's
`cell_class` to pick neurons.

## Status

| Part | State |
|---|---|
| excGSE263468, custom object: 8 testable halves (sex, apoe4, age, pmi) | **Final**, 100 matched random subsets per half |
| excGSE263468, fable5.1 object: `sex` (team check) | **Final**, 100 per half |
| excGSE263468: chemistry, region, sort, study leave-outs | Final, descriptive. Verdict fixed by design: not separable from study |
| Seed-to-seed ceiling (custom 6 seeds, fable5.1 3 seeds) and cell-subsample baseline | **Final** (ALL: cell-subsample baseline only; its extra full-data seeds were never run) |
| ALL pool, custom object: 8 donor-level halves (50 matched subsets each), 6 library-level halves (library-type-matched null, 50 each, judged as fixed in `methods.md` 1.8 before any ALL result was read), 7 study leave-outs | **Final** (all runs ended 16:35 UTC, none failed; the library-type-matched runs finished at about 16:20, before the 18:00 limit) |
| Nuclei-matched random subsets (review, finding 3) | Not started; estimate in section 6 |

## 1. Headline table

Each cell: the half's value (median of its matched random subsets; the half's percentile among them). **Arm H** (the
custom team's protocol: Harmony on study-plus-sequencing batch) is the primary arm, as fixed in advance; **arm U**
(no integration) is reported beside it. Rule fixed in advance: **structure changes** if the half's one-sided p ≤ 0.025
for AMI or for kNN preservation; otherwise **holds**. "Holds" means **no detectable change in the overall partition
or in neighbourhoods**. It does not mean that no single population changed: AMI's spread among the random subsets is
mostly seed noise, and merging any one reference population moves AMI by at most 1.7 null SDs (review, finding 2).
kNN preservation is the more informative of the two measures. Added after the review: *unresolved* marks a half whose
Clopper–Pearson interval for the tail probability straddles 0.025 on either measure; the last column gives, **post
hoc**, the half's kNN percentile after adjusting within the null for nuclei available and used, effective donors and
study shares (and, second number, also class mix; `07_null_covariates.py`, adapted from the review's checks c2/c2b).
Every subset is run on 50,000 nuclei (all of them if fewer).

### excGSE263468, custom team's object (401,767 nuclei, 138 donors), R = 100

| Flag | Half | Donors (nuclei) | AMI, H | kNN pres., H (p; 95 % CI of tail) | AMI, U | kNN pres., U | Verdict H | Verdict U | kNN H pct, adjusted (post hoc) |
|---|---|---|---|---|---|---|---|---|---|
| sex | female | 60 (138,754) | 0.838 (0.835; 61st) | 0.499 (0.533; 9th; p 0.10; 0.04–0.16) | 0.870 (0.875; 35th) | 0.578 (0.614; 6th) | holds | holds (unresolved) | 18th / 22nd |
| sex | male | 78 (263,013) | 0.839 (0.840; 47th) | 0.562 (0.562; 51st) | 0.895 (0.897; 41st) | 0.660 (0.662; 46th) | holds | holds | 14th / 11th |
| apoe4 | ε4 carrier | 17 (72,397) | 0.820 (0.807; 87th) | 0.287 (0.295; 13th) | 0.828 (0.836; 13th) | 0.296 (0.303; 17th) | holds | holds | 5th / 3rd |
| apoe4 | no ε4 | 21 (66,759) | 0.803 (0.778; 97th) | 0.258 (0.240; 86th) | 0.830 (0.842; 13th) | 0.269 (0.252; 81st) | holds | holds | 82nd / 88th |
| age | ≥ 72 y | 44 (26,278) | 0.688 (0.678; 84th) | 0.181 (0.188; 2nd; p 0.030; 0.00–0.07) | 0.670 (0.670; 52nd) | 0.198 (0.205; 3rd) | holds (unresolved) | holds (unresolved) | 3rd / 10th; 17th among draws with as many cells (review) |
| age | < 72 y | 43 (136,609) | 0.804 (0.822; 3rd; p 0.040; 0.01–0.09) | 0.352 (0.354; 26th) | 0.835 (0.851; 1st; p 0.020) | 0.371 (0.372; 28th) | holds (unresolved) | changes by the rule; **not a result** (below) | AMI H: 11th / 11th |
| pmi | ≥ 26.5 h | 8 (57,927) | 0.822 (0.777; 97th) | 0.236 (0.264; 6th; p 0.069; 0.02–0.13) | 0.809 (0.810; 45th) | 0.246 (0.281; 5th) | holds (unresolved) | holds (unresolved) | 4th / 6th |
| pmi | < 26.5 h | 8 (68,025) | 0.757 (0.792; 10th) | 0.269 (0.263; 66th) | 0.803 (0.810; 34th) | 0.287 (0.283; 67th) | holds | holds | 74th / 38th |
| chemistry, region, sort; study left out (6) | | | see section 1.2 | | | | not separable from study | | |

Chance alone: with 8 halves, each tested at a size of at most about 0.04 (two measures), about 0.3 "changes" are
expected per arm (P(at least one) ≈ 0.28; review, finding 4).

### fable5.1 team's object (396,375 nuclei), flag `sex`, with the fable5.1 protocol, R = 100

| Half | Donors (nuclei) | AMI, H | kNN pres., H | AMI, U | kNN pres., U | Verdict H | Verdict U |
|---|---|---|---|---|---|---|---|
| female | 60 (142,594) | 0.829 (0.840; 18th) | 0.356 (0.349; 70th) | 0.855 (0.855; 51st) | 0.453 (0.462; 28th) | holds | holds |
| male | 78 (253,781) | 0.852 (0.843; 89th) | 0.334 (0.331; 62nd) | 0.889 (0.881; 81st) | 0.462 (0.448; 84th) | holds | holds |

No interval straddles 0.025; adjusted percentiles stay between the 19th and 90th.

### 1.2 Halves not separable from study (excGSE263468): descriptive only

In this pool `chemistry` (10x v3 / other: GSE243292, which is 10x v2 by its barcodes, and GSE138852), `region` and
`sort` (sorted = GSE327289 only) each put whole studies on one side, so they are the same thing as leaving studies
out. Against random subsets with the same donors per condition from any study (R = 20), most of these halves keep
neighbourhoods far worse (kNN preservation 0.17–0.68 against 0.41–0.70). **Much of that is the protocol's gene
universe, not biology:** the HVG candidates are the genes measured in every study present, and GSE138852 measures
only 10,849 genes. The four halves without GSE138852 (chemistry 10x v3, region frontal, sort sorted, and leaving out
GSE138852) move to a universe of 16,026–25,685 genes instead of 9,617, and their HVGs overlap the reference's by only
0.38–0.49, against 0.83–0.90 for the random subsets. Every half that keeps GSE138852 stays at 9,617–9,828 genes
(leaving out GSE327289: 9,808). Those halves differ from the size null much less (leave out GSE284141 or GSE303823:
0.08–0.10 lower; GSE287652: not lower). Per-half numbers: `tables/EXC_custom/headline.tsv` (rows with
`null_kind` = `size`) and `all_runs.tsv` (`n_candidate_genes`, `hvg_jaccard_vs_ref`).

### 1.3 ALL pool, custom team's object (831,505 nuclei, 184 donors)

How these halves are judged was written into `methods.md` section 1.8 at about 15:05 UTC, before any ALL subset result
was read. Same layout, rule and *unresolved* label as above; R = 50, so p ≤ 0.025 means the half is below every
random subset, and a Clopper–Pearson interval can never lie wholly below 0.025 (for 0 of 50 its upper end is 0.071):
with 50 draws a "changes" can at best be *unresolved* by the interval rule.

**Donor-level flags** (draws within study × condition; GSE263468's donors bring all their libraries, so library
types are held only on average). The last column gives the half's percentile on nuclei available and effective donors
among its draws (review, check c2; declared in advance for ALL).

| Flag | Half | Donors (nuclei) | AMI, H | kNN pres., H | AMI, U | kNN pres., U | Verdict H | Verdict U | Nuclei / eff. donors (pct) |
|---|---|---|---|---|---|---|---|---|---|
| sex | female | 85 (377,067) | 0.832 (0.847; 10th) | 0.527 (0.548; 6th; p 0.078; 0.01–0.17) | 0.905 (0.899; 80th) | 0.665 (0.679; 14th) | holds (unresolved) | holds | 42nd / 8th |
| sex | male | 99 (454,438) | 0.835 (0.841; 24th) | 0.558 (0.536; 86th) | 0.882 (0.888; 8th) | 0.697 (0.677; 88th) | holds | holds (unresolved) | 46th / 100th |
| apoe4 | ε4 carrier | 38 (233,182) | 0.845 (0.839; 76th) | 0.317 (0.321; 32nd) | 0.903 (0.895; 72nd) | 0.407 (0.406; 54th) | holds | holds | 0th / 4th |
| apoe4 | no ε4 | 45 (300,092) | 0.853 (0.848; 66th) | 0.372 (0.371; 58th) | 0.882 (0.889; 34th) | 0.461 (0.463; 44th) | holds | holds | 96th / 98th |
| age | ≥ 73 y | 69 (284,113) | 0.853 (0.840; 90th) | 0.341 (0.347; 38th) | 0.887 (0.886; 52nd) | 0.413 (0.412; 50th) | holds | holds | 70th / 42nd |
| age | < 73 y | 64 (299,475) | 0.828 (0.833; 34th) | 0.344 (0.353; 18th) | 0.866 (0.865; 54th) | 0.437 (0.442; 24th) | holds | holds | 46th / 58th |
| pmi | ≥ 15.5 h | 31 (242,524) | 0.840 (0.817; 98th) | 0.273 (0.276; 42nd) | 0.861 (0.853; 82nd) | 0.364 (0.358; 76th) | holds | holds | 12th / 14th |
| pmi | < 15.5 h | 30 (288,674) | 0.813 (0.825; 20th) | 0.263 (0.275; 20th) | 0.853 (0.861; 20th) | 0.342 (0.353; 18th) | holds | holds | 94th / 74th |

Chance alone: about 0.3 "changes" expected per arm over these 8 halves. Post-hoc adjustment for nuclei, donors,
study shares and class mix moves no half below the 4th percentile (`tables/ALL_custom/adjusted_percentiles.tsv`).

**Library-level flags, judged against library-type-matched draws** (methods 1.8; `headline_libmatch.tsv`). The half
was run with 5 seeds; rep 0 is judged, and "reruns" gives the percentile of all five. Primary measures: whole
structure for chemistry and region, within neurons (5,000 per run) for sort. Every run evaluated exactly 5,000 neurons.

| Flag | Half | Libraries (nuclei) | Primary: AMI, H (reruns) | Primary: kNN pres., H (reruns) | Within neurons, H: AMI / kNN | Arm U, primary measures | Verdict H (rule) | Interval label |
|---|---|---|---|---|---|---|---|---|
| chemistry | 10x v3 (GSE263468 v3 libraries + GSE284141, GSE287652, GSE303823, GSE327289) | 167 (514,275) | 0.854 (0.822; 100th; all 5 at 100th) | 0.398 (0.357; 100th; all 5) | 100th / 100th | 100th / 100th | holds (above every draw) | holds |
| chemistry | other (GSE263468 Drop-seq and v2 libraries + GSE243292, GSE138852) | 219 (317,230) | 0.813 (0.852; **0th**; reruns 0–2nd) | 0.319 (0.406; **0th**; all 5 at 0th) | 2nd / 0th | 2nd / 0th | **changes** | unresolved (R = 50) |
| region | frontal (GSE263468 BA9 libraries + GSE243292, GSE284141, GSE303823) | 187 (628,586) | 0.843 (0.834; 90th) | 0.300 (0.307; 6th; reruns 0–12th) | 98th / 18th | 94th / 8th | holds | unresolved |
| region | other (GSE263468 BA7 and BA17 libraries + GSE138852, GSE287652, GSE327289) | 199 (202,919) | 0.775 (0.827; **0th**; all 5 at 0th) | 0.417 (0.455; **0th**; all 5 at 0th) | 0th / 0th | 0th / 0th | **changes** | unresolved (R = 50) |
| sort | sorted: GSE263468 NeuN+ libraries + all of GSE327289 (NeuN−/OLIG2−) | 204 (275,860) | within neurons: 0.812 (0.825; 18th; reruns 2–52nd) | within neurons: 0.524 (0.523; 54th) | (primary) | 70th / 64th | holds | holds |
| sort | unsorted: GSE263468 All-nuclei libraries + the five other studies | 182 (555,645) | within neurons: 0.834 (0.852; 10th; reruns 0–54th) | within neurons: 0.707 (0.706; 52nd) | (primary) | **0th** / 46th | holds | holds (H); U changes by the rule, unresolved |

What these comparisons still leave free: library-type matching does not match library size. In every library-level
half the nuclei available and GSE263468's share of the 50,000 sampled nuclei lie at the 0th or 100th percentile of the
draws (for example, the chemistry "other" half's GSE263468 share is 0.58, below every draw), because libraries of one
chemistry or region are systematically larger or smaller. The post-hoc covariate adjustment therefore extrapolates
beyond the null's range for these halves and is not used to read them. It leaves chemistry "other" at the 0th
percentile on every measure, and region "other" at the 0th on AMI (whole and within neurons), while region "other"'s
kNN shortfall disappears after adjustment (86th–94th).

The study × condition library draws (R = 20 to 30) for these six halves are uninformative by construction, as declared:
with R = 20 the smallest attainable p is 0.048, so their "holds" in `headline.tsv` means nothing. They are kept only
as description.

**Study leave-outs (not separable from study; size-only null, R = 20).** Leaving out GSE138852 keeps neighbourhoods far
worse (kNN preservation 0.40 against 0.66), again the gene-universe effect (HVG overlap with the reference 0.50).
Leaving out GSE263468 (the largest study, 395,000 nuclei) gives 0.45 against 0.58. Leaving out GSE303823 or GSE327289
gives 0.61 / 0.55 against 0.65 / 0.60. Leaving out GSE243292, GSE284141 or GSE287652 makes little or no difference.

## 2. Reading (what was run, then what I infer)

**Ran.** Every testable half of the excGSE263468 pool holds in arm H: there is no detectable change in the overall
partition or in neighbourhoods relative to random subsets with the same donors per study and condition. The same holds
for sex in the fable5.1 object, in both arms. Three halves are *unresolved* in arm H (age ≥ 72 y, age < 72 y,
pmi ≥ 26.5 h), and in arm U the female half as well: their tail probabilities cannot be placed on either side of
0.025 with 100 draws.

**Sex.** The fable5.1 result is the clean one: both halves sit between the 18th and 89th percentile on every measure,
in both arms, before and after adjustment. In the custom object the female half keeps neighbourhoods consistently a
little worse than its random subsets: 9th percentile here, and the 1st–9th in all seven runs the review made of it
(about −1.8 null SDs). It is below the threshold, and part of it comes from the female half having fewer effective
donors than 98 % of its draws (a few large-library donors dominate its 50,000 nuclei); adjusting for that moves it
to the 18th–22nd percentile. The custom integration leaves more donor structure (B1: donor explains 23 % of
within-class variance, against 4 % in fable5.1), which may be why only the custom object shows it (review, S3; not
tested).

**age < 72 y is not a result.** In version 1 it was reported as "changes" in arm H at 52 draws. As draws arrived the
label moved: holds at 64 and 85 (H) and at 100 (H, p 0.040), while arm U crossed the line at 85 and 100 (p 0.020, one
draw below the half). Six reruns of the same half by the reviewer put its AMI at the 2nd to 46th percentile in arm H
(median 12th) and 0–54th in arm U. What remains is **a small, consistent AMI shortfall in arm H (about −1.3 null SDs
over seven runs), below the threshold, cause not identified**. The tauopathy-subtype explanation in version 1 is
withdrawn: the CBD/PiD enrichment among younger GSE327289 donors (10 of 24 against 5 of 24) has probability 0.11 under
random draws and does not predict AMI within the null. Note what the flag tests here: GSE284141 (92 % of the half's
nuclei) is identical in every draw, and 24 of the 27 GSE327289 donors that vary are tauopathy donors, so in this pool
"age" is age among GSE327289's tauopathy donors.

**age ≥ 72 y: the kNN borderline is about cell number.** This half (GSE327289 only) has 26,278 nuclei, under the cap,
and 96 of its 100 draws had fewer; kNN preservation falls as cells fall. Among the draws with as many cells it sits at
the 17th percentile (review); my post-hoc adjustment gives the 3rd (technical covariates) to 10th (with class mix).

**APOE ε4 and PMI hold**, with two cautions. The ε4-carrier half has fewer nuclei than every one of its draws (GSE243292's
two largest AD libraries are both non-carriers), and after adjustment its kNN percentile falls to the 3rd–5th (post
hoc; still above the threshold). The pmi ≥ 26.5 h half is unresolved on kNN in both arms, and its adjusted kNN U
percentile is the 1st–3rd. PMI is recorded only for GSE284141 (8 against 8 donors), APOE ε4 only for GSE243292 and
GSE327289.

**Size matters more than any flag.** Absolute values move far more between halves than between a half and its null,
because halves differ in studies, donors and gene universe; hence every comparison is against matched subsets.

**ALL pool: donor-level flags hold.** Sex, APOE ε4, age and PMI: no detectable change in the overall partition or
neighbourhoods in either arm. The female half is again the lowest on neighbourhoods (6th percentile in arm H, p 0.078,
*unresolved*), as in excGSE263468, and again has fewer effective donors than most of its draws (8th percentile). Sex
gives the same answer in both pools and both teams' objects.

**ALL pool: two library-level halves change, and both look real.** By the rule fixed in methods 1.8:

* **chemistry "other"** (GSE263468's Drop-seq and 10x v2 libraries, with the two v2 studies) reproduces the full-data
  structure worse than every library-type-matched draw, on AMI and kNN, in both arms, within neurons too, and in all
  five of its reruns. Its complement, the 10x v3 half, does *better* than every draw. So the deeper 10x v3 libraries
  shape the pooled clustering more than the rest, and a subset without them clusters less like the whole. Within
  GSE263468, chemistry largely follows donor (B1: most donors were profiled with one chemistry), so this is chemistry
  together with depth and the donor sets run on each, a technical axis rather than biology.
* **region "other"** (GSE263468's BA7 and BA17 libraries, with the entorhinal and temporal studies) is below every
  draw on AMI in both arms, whole and within neurons, in all five reruns. Its kNN shortfall disappears after the
  post-hoc covariate adjustment, but its AMI shortfall does not. This is the region-specific neuron structure B1 found
  (a frontal L4 IT cluster and a non-frontal L2/3 IT cluster, section 3), so it is plausibly biology.
* Both are labelled *unresolved* by the interval rule, as declared: with 50 draws no tail probability can be shown to
  lie below 0.025. They are nonetheless the strongest departures in the whole analysis (on their primary measures all
  reruns sit at the 0th–2nd percentile, z of −3 to −17), unlike the age < 72 y half of excGSE263468.
* One caution applies to both: library-type matching does not match library size, so these halves still differ from
  their draws in nuclei and in GSE263468's share of the sample.

**ALL pool: the sort halves hold within neurons** in arm H: neurons from GSE263468's NeuN+ libraries are clustered and
neighboured like neurons from matched libraries that include All-nuclei material. The whole-structure measures differ
(the NeuN+ half holds almost no glia), as expected by design and declared uninformative in advance. Arm U disagrees
for the unsorted half's within-neuron AMI (0th percentile, *unresolved*); arm H is primary.

## 3. Populations (per reference cluster)

Fates, fixed in advance (methods 1.7): *lost with the flag* (best Jaccard ≤ 0.5, below the 5th percentile of the null,
null median > 0.5); *lost with size*; *absent* (< 30 nuclei in the half). The screen is read against its own chance
level: applying the rule to each matched draw against the others gives **about 3.9 flags expected per arm** under the
null in this object (review, check c3).

**Arm H (primary): 4 flags, at chance (P(≥ 4) ≈ 0.54). No population was detectably lost.**

| Half | Reference cluster (team label) | Nuclei in half | Best Jaccard | Null median (5th pct) | In the review's six reruns |
|---|---|---|---|---|---|
| sex = female | H20 Sst interneurons | 711 | 0.39 (merged) | 0.91 (0.63) | recurs in 1 of 6 (0.38, then 0.82–0.90); 0 of 6 in arm U |
| sex = female | H7 Pvalb interneurons | 1,204 | 0.49 | 0.86 (0.66) | 1 of 6 (0.48, then 0.73–0.86) |
| sex = male | H2 L4 IT neurons | 701 | 0.20 (merged) | 0.86 (0.43) | not rerun |
| apoe4 = ε4 carrier | H8 protoplasmic astrocyte subcluster | 467 | 0.26 (merged) | 0.83 (0.70) | not rerun |

**Arm U: 10 flags, above chance** (P(≥ 10) ≈ 0.006 if pairs were independent), concentrated in the female and PMI
halves. Several are count artefacts, where the half holds far fewer of the cluster's nuclei than its draws: U10 L2/3 IT
in the female half (36 nuclei against a draw median of about 600), U3 neuron + glia in pmi ≥ 26.5 h (583 against about
5,000). Rerunning the flagged halves before reading any of them as a population effect is the review's
recommendation; it has not been done for arm U.

fable5.1 (sex): 1 flag per arm (an L2/3 IT cluster in the female half).

**Lost with size, not with a flag:** the oligodendrocyte subclusters (H23–H26), a 309-nucleus OPC cluster (H3) that is
not reproducible even between full-data seeds (best Jaccard 0.01), the astrocyte subcluster H8 (0.06 at 50,000 nuclei
with all donors), the neuron + glia doublet and stress clusters.

**One-donor and one-study clusters** (absent from any half without their donor or study; separate from flag losses;
the same ones B1 lists):

| Reference cluster | Nuclei | Defined by |
|---|---|---|
| H1 Exc heat-shock, low quality | 753 | one donor, GSE284141_D04 |
| H10 L2/3 IT single-sample | 1,350 | one donor, GSE284141_D12 |
| H35 Ependymal (CFAP54/FOXJ1) | 1,165 | mainly GSE303823_DLB_6 (82 %) |
| H37 Reactive astrocyte CHI3L1+ | 303 | one donor, GSE303823_DLB_8 |
| H38 SPP1+/CD163+ macrophage-like | 168 | one donor, GSE303823_DLB_8 |
| H31 Oligo + MSN + microglia doublets | 216 | two GSE303823 donors |
| H28 Oligodendrocyte heat-shock | 2,422 | two donors (GSE287652_AD4, GSE138852 AD1_AD2 pool) |
| H36 MSN-like striatal neurons | 8,796 | study GSE303823 |
| H21 Striatal-like GABAergic | 2,611 | study GSE303823 |
| H33 Exc heat-shock high (entorhinal) | 626 | study GSE287652 |

Not tested by the screen: a cluster with fewer than 30 nuclei in a half but present in most of its draws (for example,
ependymal U42 in the male half: 28 nuclei, while 57 of 85 draws hold 30 or more). Those are flag-linked absences of
composition, and are visible in `cluster_recovery.tsv` as "absent (<30 cells)".

### ALL pool

The chance level of the screen was not estimated for ALL (the review's check c3 was run on excGSE263468 only, at about
3.9 flags per arm for a similar number of pairs). Read the flags below with that in mind, and as count artefacts
wherever the half holds far fewer of the cluster's nuclei than its draws.

**Donor-level halves, arm H: 6 flags** (`cluster_recovery.tsv`), about the excGSE263468 chance level. Two L2/3 IT
clusters (H11 in both sex halves; H29, the GSE263468-dominated L2–4 IT cluster, in the female half), L4 IT (H31) in
the female and age < 73 y halves, and T cells (H37) in the no-ε4 half. None is a count artefact (the halves hold
roughly as many of these nuclei as their draws). They are the L2/3–L4 IT clusters that split differently from run to
run; no single population was detectably lost with a donor-level flag.

**Library-level halves against library-type-matched draws, arm H** (`cluster_recovery_libmatch.tsv`):

| Half | Reference cluster (team label) | Nuclei in half (draw median) | Best Jaccard (null median) | Reading |
|---|---|---|---|---|
| chemistry = other | H18 Chandelier interneurons | 201 (237) | **0.08** (0.96) | Not separated from other interneurons without the 10x v3 libraries: a depth effect on a small, transcriptionally close population |
| chemistry = other | H15 L2/3 IT | 4,675 (5,033) | 0.31 (0.63) | IT neurons split differently |
| region = other | H31 L4 IT (B1: defined by region = frontal) | 254 (510) | 0.10 (0.70) | Frontal L4 IT population, depleted and not recovered without BA9 |
| region = other | H11 L2/3 IT; H26 L6b | 1,495 (2,950); 504 (891) | 0.16 (0.69); 0.29 (0.89) | Fewer frontal nuclei; IT and deep-layer clusters re-split |
| region = other | H37 T cells (95 % GSE327289) | 1,559 (1,324) | 0.29 (0.83) | Not a count effect; unexplained |
| region = frontal | H29 L2–4 IT CUX2/RORB (96 % GSE263468) | 169 (1,091) | 0.02 (0.58) | **Count artefact**: B1 found 92 % of this cluster's nuclei in GSE263468's non-frontal libraries (its BA17 L2/3 cluster); a region-specific population |
| sort = sorted | H1 Astrocyte | 263 (1,662) | 0.39 (0.83) | **Count artefact**: NeuN+ libraries hold almost no glia (by design; the sort halves are judged within neurons) |
| sort = unsorted | H24 L6 CT; H29 L2–4 IT | 593 (759); 860 (1,040) | 0.47 (0.90); 0.22 (0.69) | IT and deep-layer neurons re-split without NeuN+ depth |

So the library-level populations that depend on a flag are: **Chandelier interneurons on chemistry** (not resolved in
Drop-seq and v2 data), and **frontal L4 IT and the non-frontal L2–4 IT cluster on region**, which B1 had already listed
as defined by region. One- and two-donor clusters (H3, H20, H21, H27 ependymal, H34, H38, H41) are absent from halves
without their donors and are reported apart, as for excGSE263468.

## 4. Seed-to-seed ceiling

| | Arm | AMI | ARI | kNN pres. (50k sample) | Mean best Jaccard | Clusters | Dissolved (J ≤ 0.5) |
|---|---|---|---|---|---|---|---|
| custom, full data, seeds 1–5 vs seed 0 | H | 0.886 (0.869–0.904) | 0.73 | 0.940 | 0.84 | 40 (39–41) | 4 (3–6) |
| | U | 0.961 (0.951–0.968) | 0.93 | 1.000 | 0.94 | 46 | 0 |
| custom, all donors, 50,000 nuclei, 20 seeds | H | 0.853 (0.840–0.870) | 0.69 | 0.722 | 0.71 | 31 | 8.5 |
| | U | 0.892 (0.884–0.900) | 0.80 | 0.777 | 0.72 | 36 | 10.5 |
| fable5.1, full data, seeds 1–2 | H | 0.870 (0.864–0.877) | | 0.944 | 0.78 | 33 | |
| fable5.1, all donors, 50,000 nuclei, 10 seeds | H | 0.842 (0.836–0.852) | | 0.365 | 0.69 | 27 | |
| ALL custom, all donors, 50,000 nuclei, 20 seeds | H | 0.851 (0.830–0.862) | | 0.666 | 0.62 | 30 | 14 |
| | U | 0.881 (0.865–0.891) | | 0.762 | 0.58 | 39 | 24 |

The full-data clustering is not stable with itself: with Harmony, 3 to 6 of the 40 reference clusters dissolve between
seeds (the oligodendrocyte subclusters, the stress and doublet clusters, the 309-nucleus OPC cluster). In arm U the
embedding is the same for every seed (kNN preservation 1.0) and only the kNN search and Leiden vary. The cell-subsample
runs keep every donor, so they are a ceiling for size alone, not a comparator for the halves (review, finding 8): the
fable5.1 female half's AMI H (0.829) and both fable5.1 halves' kNN H lie below all 10 fable5.1 cell-subsample runs.

The references reproduce the teams' own clusterings: AMI 0.89 (custom, 40 vs 39 clusters), 0.86 (fable5.1), 0.91
(ALL, custom). For ALL the extra full-data seeds planned in methods 1.4 were never run (the job slots went to the
library-type-matched draws); its ceiling is the cell-subsample baseline only, in which 14 of 43 reference clusters
dissolve at 50,000 nuclei even with every donor present.

## 5. With and without integration

* Arm H is the primary arm, fixed in advance; arm U is beside it. Version 1 told readers to use arm U for the age and
  APOE halves, after arm H had given "changes". That was a post hoc switch on a wrong premise, and is withdrawn.
* **GSE327289's batches, corrected.** The `ADprogression` batch holds all 16 AD donors and all 7 control donors; the
  `Tauopathy` batch holds the 48 tauopathy donors and a second library of 5 of the 7 controls. The "12 controls" of
  version 1 were 12 libraries from 7 donors, and AD and controls share a batch. Harmony on `batch` therefore removes
  mostly tauopathy against AD-plus-control. It does not remove AD against control, nor any flag contrast within a
  condition, which is what the matched draws compare. So arm H is not blind to age or APOE structure.
* Arm U gives higher kNN preservation in every run; higher AMI in 87 % of runs, but not for the age ≥ 72 y and
  pmi ≥ 26.5 h halves (review, finding 8).
* B1: donor explains 23 % of within-class variance in the custom embedding and 4 % in fable5.1's, because the custom
  team corrected study-plus-sequencing batch and fable5.1 corrected each sample. Sex holds under both.
* ALL: the two arms agree on every donor-level verdict and on chemistry and region. They disagree only on the
  unsorted half's within-neuron AMI (H 10th, U 0th percentile); arm H is primary.

## 6. Nuclei-matched random subsets: time needed (not started)

The review's main fix for the null (finding 3) is to draw, per study × condition stratum, the same number of nuclei the
half has there, and to equalise N for halves under the cap. Estimate: about 30 min to code (a per-stratum nuclei target
in the task runner and the design), then excGSE263468 (8 halves × 100 draws + 5 reruns of each half, about 840 runs of
~50 s on 4 threads) takes about 45 min with four 16-CPU jobs, or 90 min with two. The donor-level ALL halves
(8 × 50 + reruns, about 440 runs) add about 25 min with four jobs. All four job slots are free now (the ALL pool
ended at 16:35 UTC), so results could exist about 1 h 40 min after a go-ahead. Not started: as instructed, they stay a
stated limitation unless Mrinal asks for them. The same idea for the ALL library-level halves would need draws
matched on library size as well as type.

## 7. Figures (pictures only; no conclusion is drawn from them)

* `figures/<object>/umap_<flag>.png`: the full-data UMAP and each half's own UMAP, coloured by the reference clusters
  (legend `reference_cluster_legend.png`).
* `figures/<object>/null_distributions.png`: each half (red) against its matched random subsets (grey).
* `figures/<object>/recovery_heatmap_H.png`: best Jaccard of every reference cluster in every half (main nulls).
* `figures/ALL_custom/umap_<flag>.png` show the original library-flag half runs, not the `halflib` reruns.

## 8. What is provisional or limited

* One run per half against a null whose AMI spread is mostly seed noise (review, finding 2). The reviewer reran three
  halves six times; the others have one run each.
* The null matches donors per study and condition, not nuclei per donor or cell mix, and halves often sit at the
  extremes of those (`tables/EXC_custom/null_covariates.tsv`). The adjusted percentiles are post hoc and rough
  (85–100 draws, 3–8 covariates).
* The per-cluster screen in arm U is above chance and partly count artefacts; arm H's flags are at chance.
* 50,000 nuclei per subset: populations under about 0.1 % of the pool are not assessable in a subset.
* ALL: 50 draws per half, so no tail probability below 0.025 can be shown (the two library-level "changes" are
  *unresolved* for that reason); no extra full-data seeds; the per-cluster screen's chance level not estimated; the
  library-type-matched draws do not match library size.
* Nuclei-matched draws (review, finding 3) were not run: a stated limitation.

## 9. What changed from version 1, and reply to the review

Changes (each logged in `actions_reasons_log.txt`; old files in `superseded/`):

1. Final R = 100 for every excGSE263468 half (version 1 had 51–61).
2. age < 72 y: from bold interim "changes" to "holds (unresolved), not a result", with the review's reruns; tauopathy
   reading withdrawn.
3. Arm H restored as the only primary arm; the arm-U instruction withdrawn; GSE327289 batch facts corrected.
4. "Holds" defined as no detectable change in the overall partition or neighbourhoods; AMI's blindness to single
   populations stated.
5. Clopper–Pearson intervals and the *unresolved* label; post-hoc covariate-adjusted percentiles for borderline
   halves; age ≥ 72 y re-read as a cell-number effect.
6. Per-cluster screen read against about 3.9 expected flags per arm; arm U above chance; Sst merge a seed event;
   "no population was detectably lost".
7. Sex: the fable5.1 result is the clean one; the custom female half's consistently low kNN stated.
8. Ceiling now reported; the version-1 sentence comparing the fable5.1 halves with the cell-subsample runs withdrawn.
9. New: the gene-universe effect on the study-level halves (section 1.2), found when the size-only nulls finished.
10. `methods.md` 1.8 (ALL library flags), written before any ALL result was read.
11. Version 3: the ALL pool (sections 1.3, 2, 3, 4, 5), judged by methods 1.8; the gene-universe sentence of
    section 1.2 corrected (only halves without GSE138852 move to the larger universe; RS4 wording check).

**Reply.** I agree with every verified finding and have no substantive disagreement. Two notes. (i) On finding 3, a
nuclei-matched null answers a slightly narrower question: it fixes how much each study contributes to the 50,000
nuclei, which removes the effect of *which donors* (large or small libraries) a flag happens to select. That is the
right default; the donor-matched result stays useful as the answer to "what if I filter the data this way". (ii) The
study-level halves' large neighbourhood shifts (section 1.2) are mostly a consequence of the fixed protocol's
gene-universe rule (genes measured in every study present). That rule is the teams' own and was kept fixed as the
brief asked, but it means "leaving out GSE138852" changes the gene set, not only the cells.
