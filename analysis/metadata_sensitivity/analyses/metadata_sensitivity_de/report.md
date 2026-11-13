# B2: does a piece of metadata change the AD differential-expression findings?

Agent B2 (Track B), 2026-11-13, for Mrinal Joshi. **Version 2.1, 16:05 UTC: final.** Version 2 (15:45) with four small corrections from the reviewer's follow-up (section 6, last part); no verdict changed. It is corrected after an independent statistical review (`analyses/review/B2_de_review.md`; reply in section 6). Version 1 (the 14:50 interim) is in `superseded/v1_interim_1450/`, `superseded/v2_1545/`. Methods, sources and both decision rules: `methods.md` (version 2 rule in section 6b). Every step and job: `actions_reasons_log.txt`. Table states: `tables/README.md`. Pseudobulk for other agents: `PSEUDOBULK_README.md`.

**Not blind:** the cell-type labels are the custom team's, made with the study and diagnosis metadata in view. The 59 published claims are B5's.

## 0. State

All runs have finished; nothing is pending. Every result uses GSE327289 restricted to its shared sequencing batch (section 5). The microglia class excludes GSE327289, whose microglia-class nuclei are perivascular macrophages and are reported apart (section 3).

| Pool | Classes | Runs (NEMO `results/`) |
|---|---|---|
| excGSE263468 | 10, plus GSE327289's perivascular macrophages | `exc3`, `exc3_mic_no327289`, `exc3_pvm_gse327289`; pseudo-study nulls `exc3_studynull`, `exc3_mic_no327289_studynull` |
| ALL | 11 | `all3_A`, `all3_B`, `all3_mic_no327289`; pseudo-study nulls `all3_studynull`, `all3_mic_no327289_studynull` |

## 1. Headline: excGSE263468 pool (six studies)

AD against control per broad class: donor pseudobulk, limma-voom with study as a covariate.

For each flag the table gives:

- **Halves agree:** how well its two halves agree with each other. This is the Pearson r_AB of AD log fold changes over the full data's FDR < 0.05 genes. The halves share no donor. In brackets, the 5th percentile of 100 within-study relabellings; then P.
- **Interaction:** the direct test of a flag × AD interaction within studies: genes at FDR < 0.05, with the relabelling null's mean and 95th percentile (its median is 0 in every row), and the SAM-style false-discovery estimate (null mean ÷ observed, capped at 1; mean / median). The SAM estimate is a warning only: no verdict uses it, it is biased low, and its mean is dominated by single extreme draws. Then π1 over the reference genes, with its permutation P.
- **Subset vs full:** how well each half reproduces the full data. It is shown for description only, because it mostly measures how much of the data a half holds.

**Matters** = the halves disagree more than relabelled halves (P < 0.05) **and** the interaction beats its null.

Testable rows:

| Flag | Class | Donors AD/Ctrl (A; B) | Halves agree: r_AB [relabelled 5th pct] (P) | Interaction genes FDR<0.05 (null mean; 95th) | SAM FDR (mean / median; capped at 1) | π1 (P) | Subset vs full r (A; B) [random median] | Verdict |
|---|---|---|---|---|---|---|---|---|
| sex: female vs male | Exc | 10/3; 14/7 | 0.79 [0.79] (0.07) | 0 (72.0; 3) | – | 0.03 (0.57) | 0.91; 0.96 [0.94; 0.98] | does not matter detectably |
| sex | Inh | 11/4; 15/9 | 0.80 [0.82] (0.04) | 0 (34.5; 1) | – | 0.20 (0.36) | 0.90; 0.98 [0.96; 0.99] | does not matter detectably (halves disagree only) |
| sex | Ast | 16/8; 19/11 | 0.87 [0.83] (0.34) | 0 (0.3; 1) | – | 0.04 (0.40) | 0.95; 0.98 [0.96; 0.98] | does not matter detectably |
| sex | Oli | 11/4; 16/9 | 0.85 [0.82] (0.17) | 0 (4.0; 0) | – | 0.00 (1.00) | 0.92; 0.99 [0.95; 0.99] | does not matter detectably |
| sex | OPC | 11/4; 16/9 | 0.74 [0.84] (0.02) | 0 (0.9; 1) | – | 0.30 (0.14) | 0.86; 0.98 [0.96; 0.99] | does not matter detectably (halves disagree only) |
| sex | Mic | 11/4; 16/9 | 0.83 [0.75] (0.25) | 0 (0.1; 1) | – | 0.19 (0.14) | 0.90; 0.99 [0.94; 0.99] | does not matter detectably |
| sex | End | 19/7; 20/9 | 0.88 [0.85] (0.24) | 0 (0.7; 2) | – | 0.04 (0.45) | 0.98; 0.96 [0.97; 0.98] | does not matter detectably |
| sex | Per | 19/6; 20/9 | 0.87 [0.71] (0.72) | 1 (6.2; 10) | 1.00 / 0 | 0.10 (0.49) | 0.96; 0.97 [0.94; 0.97] | does not matter detectably |
| sex | Fib | 12/3; 15/7 | 0.83 [0.81] (0.18) | 0 (0.1; 0) | – | 0.16 (0.17) | 0.92; 0.98 [0.93; 0.98] | does not matter detectably |
| sex | T | 9/4; 6/3 | 0.91 [0.83] (0.53) | 0 (0.8; 3) | – | 0.05 (0.56) | 0.97; 0.98 [0.98; 0.97] | does not matter detectably |
| sex | PVM (GSE327289) | 10/4; 6/3 | 0.80 [0.73] (0.24) | 0 (2.6; 4) | – | 0.12 (0.30) | 0.94; 0.95 [0.97; 0.94] | does not matter detectably |
| age: ≥ vs < 72 y | Ast | 6/5; 14/5 | 0.57 [0.45] (0.30) | 3 (0.7; 2) | 0.23 / 0 | 0.01 (0.55) | 0.65; 0.97 [0.87; 0.93] | does not matter detectably (interaction only) |
| age | End | 14/6; 14/5 | 0.87 [0.67] (0.52) | 4 (0.8; 4) | 0.19 / 0 | 0.13 (0.35) | 0.98; 0.94 [0.95; 0.94] | does not matter detectably |
| age | Per | 14/6; 14/5 | 0.84 [0.61] (0.80) | 2 (0.8; 5) | 0.42 / 0 | 0.10 (0.52) | 0.97; 0.93 [0.94; 0.93] | does not matter detectably |

Studies left out. The decision is the study × AD interaction against random pseudo-studies of the same size. That null was added after the first results, so its P values are post hoc. Only rows with at least one gene are shown; the other 28 of the 30 decided rows have 0 genes.

| Left out | Class | Donors without it | Its share of the class's counts | Genes FDR<0.05 | Pseudo-study null: mean; 95th; P(≥1) | P | SAM FDR (mean / median) | Other studies' counts | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| GSE138852 | OPC | 24/10 | 0.04 | 5 | 2.9; 0; 0.05 | 0.040 | 0.57 / 0 | 0, 0, 0 | matters‡ |
| GSE243292 | Exc | 16/8 | 0.09 | 1 | 0.2; 1; 0.12 | 0.13 | 0.17 / 0 | 0, 1 | does not matter detectably |

Not assessable for study, because no pseudo-study null can be drawn (the study holds more donors than are left outside it): GSE327289 for endothelial cells, pericytes and fibroblasts (74%, 62% and 78% of the class's counts), GSE284141 for both neuron classes, and GSE303823 for glutamatergic neurons (1 gene). T cells come from GSE327289 alone.

Every flag × class (no = does not matter detectably; n/a = not assessable; n.s. = not separable from study; \* = one of the two criteria met; – = the study holds no AD and control donors of that class):

| Flag | Exc | Inh | Ast | Oli | OPC | Mic | End | Per | Fib | T | PVM (GSE327289) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sex | no | no\* | no | no | no\* | no | no | no | no | no | no |
| apoe4 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| age | n/a | n/a | no\* | n/a | n/a | n/a | no | no | n/a | n/a | n/a |
| pmi | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | – |
| chemistry | n/a | n.s. | n.s. | n.s. | n.s. | n.s. | n/a | n/a | n.s. | n/a | – |
| region | n/a | n/a | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n/a | – |
| sort | n/a | n/a | n.s. | n/a | n/a | n/a | n.s. | n.s. | n.s. | n/a | – |
| study −GSE138852 | – | no | no | no | matters‡ | no | – | – | no | – | – |
| study −GSE243292 | no | no | no | no | no | no | no | no | no | – | – |
| study −GSE284141 | n/a | n/a | no | no | no | no | no | no | no | – | – |
| study −GSE303823 | n/a | no | no | no | no | no | no | no | – | – | – |
| study −GSE327289 | – | – | no | – | – | – | n/a | n/a | n/a | n/a | – |

‡ **OPCs without GSE138852 is at chance level and not a finding.** It rests on one shallow control library. GSE138852's units are three AD and three control two-donor libraries with few OPCs (64–442 nuclei). Leaving out library AD1_AD2 or Ct1_Ct2 removes all 5 genes, and two of them, CNDP2 and ZMIZ2, have almost no counts in Ct1_Ct2 (89 OPC nuclei; log2 CPM 0.3 against 4.6–6.8 in the other libraries). This is the reviewer's check (`analyses/review/B2_checks/r5_opc.R`).

**Chance level.** Each row's own permutations, or for study rows its own pseudo-study draws, give the chance of a false "matters". Summed over the decided rows, about 0.23 two-level rows and 0.9 study rows would be called "matters" in this pool if no flag mattered. The pool has 0 and 1.

## 2. ALL pool (seven studies, with GSE263468)

Full rows: `tables/headline_all.md` and `tables/verdicts_all.tsv`.

| Flag | Exc | Inh | Ast | Oli | OPC | Mic | End | Per | Fib | T | SMC |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sex | no | no | no | no | no | no | no | no | n/a | no | n/a |
| apoe4 | no | no | no | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| age | no | no | no | no | n/a | n/a | no | no | n/a | no | n/a |
| pmi | no | no | no | no | no | no | n/a | n/a | n/a | n/a | n/a |
| chemistry | n.s.† | n.s.† | n/a | n/a | n/a | n/a | n/a | n.s. | n/a | n/a | n/a |
| region | n.s.† | n.s.† | n.s.† | n.s.† | n.s.† | n.s.† | n.s. | n.s. | n/a | n.s. | n/a |
| sort | no | no | no\* | no | n/a | n/a | n.s. | n.s. | n/a | n.s. | n/a |
| study −GSE138852 | no | no | no | no | matters‡ | no | – | no | – | – | – |
| study −GSE243292 | no | no | no | no | no | no | no | no | – | – | – |
| study −GSE263468 | n/a | n/a | n/a | n/a | n/a | no | – | – | – | – | – |
| study −GSE284141 | no | no | no | no | no | no | no | no | – | no | – |
| study −GSE303823 | no | no | no | no | no | no | no | no | – | – | – |
| study −GSE327289 | – | – | no | – | – | – | n/a | no | n/a | n/a | n/a |

† Technical confound inside GSE263468 donors (`tables/paired_composition_check_all.tsv`):

- **Chemistry** compares 10x v3 with Drop-seq in every AD donor but mostly with 10x v2 in the controls. Only 5 AD and 3 control donors enter, region differs within 6 of the 8 pairs, and the depth ratio runs 0.3–330.
- The 174 (GABAergic) and 518 (glutamatergic) interaction genes (SAM-style FDR 0.07 and 0.03, mean-based) correlate 0.90–0.92 with an independent 10x v2 − Drop-seq contrast (review). They are a chemistry difference, not a change of the AD effect.
- **Region:** in the paired controls, frontal units hold 28–44% less Drop-seq material than other-region units, against 0–2% in AD donors.

Sort is balanced in chemistry and does not matter detectably in any testable class.

**Chance level in ALL:** about 0.51 two-level and 1.2 study rows would be "matters" by chance; there are 0 and 1. The one study "matters" (‡) is again OPC without GSE138852: 2 genes against a pseudo-study mean of 0.1, P = 0.03; 3 of the 6 single-library drops remove them. The two pools are not independent: ALL contains every donor of the excGSE263468 pool. So "one call per pool" is the same six GSE138852 libraries seen twice, and CNDP2 is among the interaction genes in both.

## 3. What it says

**The AD findings** (FDR < 0.05; `tables/full_de_<pool>.tsv`, with each class's largest study and its share of counts):

| Class | excGSE263468: donors AD/Ctrl (studies); genes up/down | ALL: genes up/down | Largest study's share of counts (exc; ALL) |
|---|---|---|---|
| glutamatergic neuron | 24/10 (3); 459/550 | 2,152/2,435 | GSE284141 0.42; GSE263468 0.63 |
| GABAergic interneuron | 26/13 (4); 14/16 | 713/661 | GSE284141 0.42; GSE263468 0.54 |
| astrocyte | 35/19 (5); 244/322 | 532/532 | GSE284141 0.35; 0.26 |
| oligodendrocyte | 27/13 (4); 65/56 | 543/521 | GSE284141 0.32; 0.28 |
| OPC | 27/13 (4); 10/13 | 59/45 | GSE284141 0.41; 0.31 |
| microglial cell (without GSE327289) | 27/13 (4); 87/107 | 102/68 | GSE284141 0.44; 0.39 |
| endothelial cell | 39/16 (4); 91/110 | 53/103 | **GSE327289 0.74; 0.70** |
| pericyte | 39/15 (4); 7/4 | 16/13 | **GSE327289 0.62; 0.54** |
| fibroblast | 27/10 (4); 0 | 1/2 | **GSE327289 0.78; 1.00** |
| T cell | 15/7 (1); 5/16 | 1/1 | **GSE327289 0.98; 0.98** |
| perivascular macrophage (GSE327289 only) | 16/7 (1); 6, borderline (FDR 0.047–0.049), limma only | — | GSE327289 1.00 |

- **Microglia (without GSE327289):** up FMN1, MFSD1, FNDC3B, NEAT1; down CDH23, P2RY13, CIRBP. CX3CR1 is down in ALL.
- **Perivascular macrophages of GSE327289: a small, borderline signal, found by limma only.** All 6 genes sit at FDR 0.047–0.049; edgeR finds none. Five of them follow the microglia left in the class, which are fewer in the AD donors; adjusted for a microglial-marker score, none remains. Under the authors' own PVM label the effect sizes correlate 0.93, but only LYVE1 is shared between the two FDR < 0.05 lists. LYVE1 is up in AD under both labels and after adjustment (FDR 0.05–0.07); the other genes are not findings. These checks are the reviewer's (`analyses/review/B2_checks/r4_pvm.R`).
- **CIRBP** is down in AD in five classes.
- **limma against edgeR quasi-likelihood:** effect sizes agree, r = 0.90–0.96 per class; for classes with at least 20 genes, the FDR < 0.05 sets overlap with Jaccard 0.27–0.73.
- **The vascular and T-cell findings are mostly one study:** GSE327289, a NeuN−/OLIG2− sort of the inferior temporal gyrus with 7 controls. The neuronal findings in ALL are mostly GSE263468's.

**What the metadata do to them:**

- **Sex does not detectably change the AD findings, in any class of either pool.** No class has more sex × AD genes than relabelled data give. The female and male halves agree as well as relabelled halves do, with two exceptions in the excGSE263468 pool: inhibitory neurons (P = 0.04) and OPCs (P = 0.02). Their halves agree a little less than relabelled halves, but no interaction appears; at about 20 such tests, two at P < 0.05 is chance level.
- **APOE ε4, age and PMI** can be tested only in ALL (inside GSE263468), plus age in the excGSE263468 pool inside GSE327289. None matters detectably. Astrocytes × age (excGSE263468) has 3 interaction genes against a null mean of 0.7 (SAM FDR 0.23), but its halves agree.
- **Sort,** within GSE263468 donors (NeuN+ against all nuclei): no class shows an interaction (0 genes everywhere; null 0–1). The sorted astrocyte half agrees less with the unsorted half (P = 0.03), with no interaction behind it; NeuN+ astrocytes are a small contaminant fraction.
- **Chemistry and region** cannot be separated: from study in the excGSE263468 pool, and from technical differences inside GSE263468 donors in ALL.
- **Studies:** no study, once left out, detectably changes the AD findings beyond chance. The one "matters" call per pool (OPCs, GSE138852; ‡) is at the rate expected by chance (0.9 and 1.2 expected), and it is carried by one shallow control library.

  For the largest contributors the question cannot be asked by this method: GSE327289 in the vascular classes, and GSE263468 in every ALL class except microglia, where no pseudo-study null exists. Leaving out GSE263468 gives 2 interaction genes in each neuron class, against 0 for every other study. "Lost precision" and "a different effect" cannot be told apart for them, so neither is claimed.
- **Microglia and GSE327289:** GSE327289's microglia-class nuclei are perivascular macrophages; its own authors label no microglia. Version 1's "matters" (11 genes in excGSE263468, 25 in ALL) compared the AD effect in macrophages with that in microglia.
  - For 10 of the 11 genes the effect has the opposite sign in GSE327289; it is not "weaker".
  - The 11 excGSE263468 genes do not survive leaving out any one of three donors. The 25 in ALL do (review).
  - All 297 (excGSE263468) and 341 (ALL) microglia genes keep their sign without GSE327289.

  With GSE327289 analysed apart, the microglia findings rest on 4 studies (194 genes in excGSE263468, 170 in ALL). The macrophages have their own AD result: small, borderline, limma only (6 genes, of which only LYVE1 holds up).

## 4. What changed from version 1 (the 14:50 interim)

| Version 1 | Version 2 | Why |
|---|---|---|
| Microglia × leave out GSE327289: **matters** (11 / 25 genes, "C3, SPP1 weaker, LYVE1 stronger") | GSE327289 removed from microglia and reported as perivascular macrophages; no microglia × study row "matters" | Review finding 1: different cell type; the effects reverse sign |
| Inhibitory neurons × leave out GSE263468 (ALL): **matters (provisional)** | **not assessable** | Review finding 3: no null can be drawn; 2 genes are inside every other study's null |
| Chemistry × GABAergic (174 genes) and glutamatergic (518): "does not matter detectably (interaction only)" and pending | **not separable (technical confound)** | Review finding 2; B2's own check adds the same for region |
| Endothelial, pericyte, fibroblast × leave out GSE327289: "lost precision, not a different effect" | **not assessable**; the vascular findings are mostly GSE327289's | Review findings 3 and 6 |
| Criterion (a): subset against full, against random subsets of the same size | Halves against each other (r_AB) against within-study relabelling | Review finding 4 |
| Study rule: at least one interaction gene | Study × AD against the pseudo-study null (post hoc); "not assessable" where none exists | Review finding 3 |
| Interaction counts on their own | With the null mean (and median) and a SAM-style FDR capped at 1 (warning only), and the expected number of chance "matters" per pool | Review finding 5; follow-up 2c, 2d |
| OPC × leave out GSE138852: "interaction only" (5 genes, uncalibrated) | **matters‡** under the new study rule (P = 0.04; ALL 2 genes, P = 0.03): chance level, carried by one control library, not a finding | Same rule change, applied evenly; follow-up 3b |
| Full-data microglia: 297 genes (excGSE263468), 341 (ALL) | 194 and 170 without GSE327289; PVM 6, borderline and limma only (version 2.1) | Finding 1; follow-up |
| ALL glutamatergic, oligodendrocyte, OPC: pending | Final | Job 63973893 finished 15:04 |

Nothing in the sex, age, APOE ε4, PMI or sort conclusions changed: they were "does not matter detectably" or "not assessable", and still are.

## 5. The metadata facts from B1 and from the review of B1

| Fact | What B2 did | Effect |
|---|---|---|
| Condition field names differ by object (`ad_path_stage` in the custom ALL object, `ad_stage` in its excGSE263468 object, `disease_group` in fable5.1's) | Condition is never taken from an object. Every unit gets B1's `donor_flags.tsv` condition, joined on B1's library ID | none |
| GSE327289: all 16 AD donors in the AD-progression batch; 5 of the 7 control donors also have a tauopathy-batch library | **GSE327289 restricted to the shared batch:** the 5 tauopathy-batch control libraries are left out; no donor lost; batch is not a covariate. Re-run everything | Full-data genes (excGSE263468): endothelial 624 → 201, microglia 398 → 297 (then 194 without GSE327289), pericyte 53 → 11, fibroblast 6 → 0, T cell 9 → 21; 200 of the 201 endothelial genes were among the 624 (`tables/batch_restriction_effect.tsv`) |
| GSE327289's tauopathy donors are non-AD dementia | Outside the contrast (B1's condition) | none |
| GSE243292 is 10x v2, male-only from chrY | B1's flags used as published | none |
| GSE138852's pooled libraries have a sex (B1, 13:18) | Sex re-run with B1's new tables | sex rows only; unchanged verdicts |
| Thin flags in excGSE263468 | "Not assessable" | none |

## 6. Reply to the review

I agree with all seven findings and applied them as described in section 4 and `methods.md` 6b. Points where I went further, differ, or did not follow:

- **Region in ALL** is also marked not separable: the paired controls differ in Drop-seq share between region levels, and the AD donors do not. The follow-up agrees, and notes that the region interaction's correlation of −0.35 with the chemistry contrast is the predicted footprint of that imbalance. A test whose two groups differ in chemistry in one condition only is not interpretable either way, so I did not keep "does not matter detectably" for it.
- **The study rule now rests on a post hoc null.** I followed the review and made the pseudo-study null part of the rule, labelled post hoc. The cost is that a single P < 0.05 per study row gives about 0.9 (excGSE263468) and 1.2 (ALL) expected false calls, estimated from the pseudo-study draws. The pools share donors, so these are not independent. The one call per pool (OPC × GSE138852) is reported as a "matters" verdict at chance level and marked ‡, not as a finding. A multiplicity correction over study rows is not possible with 100 draws: the smallest P is 0.0099.
- **Microglia:** I took GSE327289 out of the class rather than splitting it by markers. A marker split would re-label cells on the genes being tested. The authors' "PVM" label exists only inside GSE327289, so removal is the clean option. The PVM result uses the custom class within GSE327289, which is PVM-dominated, not the authors' label. The authors'-label pseudobulk is available (`pb_author_orig_MajorCellType`).
- **Not done** (`methods.md` 6b): 1,000 permutations; a robust gene-level model (quality weights or dream); Freedman–Lane permutation (S1); a minimum detectable interaction per row (S4). "Does not matter detectably" should be read as **no large modification detectable with 3–15 donors per cell**, not as no effect.

**Follow-up of version 2 (15:30 UTC), applied in version 2.1.** The verdict was "sound"; four corrections were asked for, and all four are applied:

1. The perivascular macrophage genes are now reported as borderline and limma-only, with LYVE1 alone named (section 3).
2. The SAM-style FDR is capped at 1, with the median beside it, and is labelled a warning.
3. The expected chance calls for study rows come from the pseudo-study draws: 0.9 and 1.2, where version 2 had used 0.05 per row and given 1.50 and 1.75. The two-level figure for ALL is 0.51. That counts decided rows only; the reviewer's 0.54 also counted the not-separable chemistry and region rows, which cannot be called "matters", and `null_false_matters` is now blank for them.
4. The OPC × GSE138852 call carries a ‡ and its single-library dependence.

No verdict changed. I have no disagreement with the follow-up.

## 7. Files

Local: `tables/` (see its README), `figures/verdicts_<pool>.png`, `figures/full_de_counts_<pool>.png`, `scripts/` (05 is version 2; 08 is the paired-composition check), `superseded/v1_interim_1450/`, `superseded/v2_1545/`.

NEMO, under `results/sort_audit/analyses/metadata_sensitivity_de/`:

- `pseudobulk/`;
- `results/<run>/full/<class>.tsv.gz`: every gene, limma and edgeR;
- `flags/`: every subset and interaction fit;
- `null/`: every random draw and permutation;
- `summary_*.tsv`.

The runs are listed in section 0; the unrestricted and failed runs are kept beside them.
