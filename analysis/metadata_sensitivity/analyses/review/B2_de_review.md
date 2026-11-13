# Statistical review of B2: sensitivity of cell-type differential expression to metadata

Reviewer: an agent that wrote none of Track B's analyses, for Mrinal Joshi. 2026-11-13, about 15:05 UTC. Material reviewed: B2's **interim** `report.md` (14:50 UTC), `methods.md`, `PSEUDOBULK_README.md`, `actions_reasons_log.txt`, scripts 04–07, `tables/` and its README, the briefs `2095` and `2234`. On NEMO, read only: the primary runs `exc3`, `all3_A` (still running for oligodendrocytes and OPCs; its GABAergic, glutamatergic and astrocyte outputs were complete) and `all3_B`, the pseudo-study nulls `exc3_studynull` and `all3_studynull`, the pseudobulk matrices, and file times. The reviewer's re-analyses are in `B2_checks/`. They ran locally on copies, with limma 3.68.5 and edgeR 4.10.7, the versions B2 used. No NEMO jobs were needed, and nothing in B2's folders was touched.

## Verdict

**Sound with corrections, and three of them are major.** The DE machinery is correct: donor pseudobulk, limma-voom with study as covariate, unmeasured genes set to missing, the within-study interaction, the paired within-donor design and the GSE327289 batch restriction.
**Neither "matters" verdict means what the report says, and the chemistry signal is technical.** GSE327289's "microglial cell" class is perivascular macrophages. The inhibitory-neuron verdict rests on a criterion with no null. The 174 and 518 chemistry × AD genes are a Drop-seq against 10x v2 difference in eight donors.

## What was checked, and how

| Check | Method | Result |
|---|---|---|
| GSE327289 × AD microglia interaction | Refitted from B2's pseudobulk with B2's unit construction, gene filter, masking and design (`r1_mic.R`, `r1_mic_all.R`) | 11 genes (exc) and 25 (ALL), identical to B2's files (logFC difference < 1e-13) |
| Relabelling and pseudo-study nulls | Read all 57 permutation files and 67 pseudo-study draw sets (`p_checks.py` §1) | Distributions below (finding 5) |
| Chemistry pairs in GSE263468 | `pb_groups_class13.tsv` joined to B1's `library_flags.tsv` (`p_checks.py` §2) | 5 AD and 3 control donors; contents of each level below (finding 2) |
| Chemistry interaction against a pure chemistry contrast | `r3_chem.R`, `r3b_chem_indep.R` | Finding 2 |
| GSE327289 batch layout | B1's `library_flags.tsv` (`p_checks.py` §3) | As B2 states (finding 6) |
| Replication criterion against the left-out study's weight | B2's `verdicts_*.tsv` with each study's share of the class's counts (`p_checks.py` §4) | Finding 4 |
| Report against tables | Every number in the report's sections 1–3 and 5 against `tables/` | Mismatches in finding 7. The rest agree. |
| Not re-checked | | Steps 1–3 (pseudobulk build, validation) and B1's flags, taken as published. The full grid of ~200 subset fits was not refitted; the verdict code was read, not rerun. |

## Verified findings, ordered by how much they change the conclusions

### 1. Microglia × GSE327289: GSE327289 has perivascular macrophages, not microglia (report §1 row "leave out GSE327289 / Mic", §2 paragraph 5, §3)

*Verified* (`r1_mic.R`, `r2_markers.R`; values tables of the authors' labels).

**What the class holds.** The custom team's label is "Microglia/PVM". GSE327289's own authors label no microglia at all: their major types are Endothelial, Fibroblasts, Immune, **PVM (7,172 nuclei)**, Pericytes, SMC, Unknown. The pseudobulk agrees. Median log2 CPM in the "microglial cell" pseudobulk (excGSE263468 pool):

| Gene | Marks | GSE327289 AD / Control | The other four AD-and-control studies (8 study × condition groups) |
|---|---|---|---|
| F13A1 | PVM | 12.0 / 11.8 | 3.9–7.9 |
| MRC1 | PVM | 10.7 / 10.2 | 4.0–7.5 (absent from GSE138852's matrix) |
| SIGLEC1 | PVM | 8.0 / 8.5 | ≤ 3.6 |
| LYVE1 | PVM | 9.4 / 8.5 | 3.7–7.2 |
| SALL1 | microglia | 1.2 (no counts) / 3.4 | 5.1–6.3 |
| CX3CR1 | microglia | 3.3 / 5.8 | 6.5–9.2 |
| P2RY12 | microglia | 6.2 / 7.2 | 8.0–9.9 |
| C3 | (microglia) | 5.8 / 7.5 | 8.6–9.5 |
| SPP1 | | 6.0 / 7.6 | 8.2–12.3 |

A PVM-minus-microglia marker score is 4.5 to 5.4 log2 in GSE327289 and −0.3 to −3.7 elsewhere. That is a NeuN−/OLIG2− vascular sort doing what it was designed to do.

**What the interaction genes do.** For 10 of the 11 exc interaction genes, the AD effect in GSE327289 has the opposite sign to the average of the other four studies; IFNAR2 is near zero there (−0.12). Examples:

- SPP1: +0.8 to +1.9 elsewhere, −1.24 in GSE327289;
- C3: −0.3 to +0.5 elsewhere, −1.53;
- LYVE1: −0.02 to −1.63 elsewhere, +1.14.

`B2_checks/out_mic_gse327289_genes.tsv` lists all 11.

These per-study estimates come from the genes that were selected, so their size is inflated; their direction is not in doubt.

Inside GSE327289, the residual microglial markers fall in AD: SALL1 goes from 3.4 to 1.2, CX3CR1 from 5.8 to 3.3, P2RY12 from 7.2 to 6.2. C3 and SPP1 fall with them, from 7.5 to 5.8 and from 7.6 to 6.0. The simplest reading is that GSE327289's AD donors have even less microglial admixture in a PVM-dominated class.

**What this does to the verdict.**

- The test compares the AD effect in perivascular macrophages (GSE327289) with the AD effect in microglia (everyone else). It is not a statement about GSE327289's microglia, nor about region or study.
- The report's gene-level reading, "C3, SPP1 … all weaker AD effects there, LYVE1 stronger", is wrong on two counts:
  - the effects reverse; they do not weaken;
  - the cells are different.

  The report does name perivascular macrophages as one of three possible causes. The data say it is the dominant one.

**How robust the 11 and 25 genes are.**

- **excGSE263468.** The 11 genes are fragile.
  - Leaving out one GSE327289 donor gives anywhere from 0 to 21 genes.
  - Dropping any one of three donors (controls D1821 and D2068, AD donor D2112) gives none at all.
  - A within-study-centred PVM score plus log(nuclei) as covariates leaves 1 gene, none of the original 11.
- **ALL.** The 25 genes are stable: 15–35 when one donor is left out, and 21 of 25 survive the same adjustment. A within-study covariate cannot remove a between-study difference in what the class is.
- **Not heteroscedasticity.** GSE327289's residual SD (0.53 log-CPM) is ordinary (other studies 0.41–0.72). Study-group variance weights give 10 (exc) and 26 (ALL); edgeR QL gives 12 and 8.

**What "matters" changes in the findings.** Without GSE327289 every one of the 297 full-data microglia genes keeps its sign (sign agreement 1.00). 192 genes reach FDR < 0.05, with a Jaccard index of 0.25, inside the random-subset range of 0 to 0.36. In ALL, all 341 genes keep their sign. "GSE327289 changes the microglial findings" therefore overstates: the pooled microglia findings hold without it, and 11–25 genes behave differently in a different cell type.

**Fix.**

- Take GSE327289 out of the microglial class, or split the class: GSE327289's authors' "PVM" label, or a marker-based split of the custom "Microglia/PVM" label.
- Refit the full microglia data without it.
- Report GSE327289's PVM AD effect separately, as a border-macrophage result.
- Re-word the verdict as: "GSE327289's microglia-class nuclei are perivascular macrophages; their AD effect differs from microglia's in 11–25 genes".

### 2. The chemistry × AD signal in ALL is Drop-seq against 10x v2, in eight donors (report §3 bullet 2; `headline_all.md` chemistry rows)

*Verified* (`p_checks.py` §2, `r3_chem.R`, `r3b_chem_indep.R`).

**Who is in the test.** Only donors with at least 10 nuclei at both chemistry levels: **5 AD and 3 control**, for both classes. The report's table shows the halves (24/16; 25/17) and never says the interaction rests on 8 donors.

**What "other" means in each condition.**

| Donors | "Other" material (GABAergic nuclei) |
|---|---|
| AD: D14, D18, D32, D35, D76 | Drop-seq only |
| Control D50 | 10x v2, 2,148 nuclei; Drop-seq, 1,027 |
| Control D103 | 10x v2, 1,276 nuclei; Drop-seq, 8 |
| Control D117 | Drop-seq, 18 nuclei (18,041 UMIs) |

So the within-donor difference is v3 − Drop-seq in AD and mostly v3 − v2 in controls. Their difference is v2 − Drop-seq.

**What a pure chemistry contrast shows.** The interaction log fold changes were compared with a 10x v2 − Drop-seq contrast from three Intermediate donors, D30, D57 and D92. They are outside the AD-control analysis, and the comparison is at the same region (BA9).

- Over the FDR < 0.05 interaction genes: r = 0.92 (GABAergic) and 0.90 (glutamatergic), with the same sign in 99% and 98% of genes.
- Over all genes: r = 0.50 and 0.53.
- Control D50's own v2 − Drop-seq contrast gives r = 0.90 and 0.91.
- The region and sort interactions do not track this contrast (r −0.34 to −0.35 for region, −0.08 to −0.13 for sort).

**Region and depth are confounded too.**

- **Region.** In 6 of the 8 donors the v3 and "other" units come from different regions. For example, D76 is V1 for v3 and BA9 for "other", and D103 is precuneus for v3 and BA9 for "other".
- **Depth.** The ratio of v3 to "other" UMIs (GABAergic) ranges from 0.3 to 330 across the eight donors: 1.2–9 in AD donors; 0.3 (D50), 1.4 (D103) and 330 (D117: 5.9 M against 18 k) in controls.

**The permutation P values are at their floor.** With 5 AD and 3 controls there are only C(8,3) = 56 distinct relabellings. The 100 random draws hold only 6 (GABAergic) and 5 (glutamatergic) distinct counts, so the smallest attainable P is about 1/56 = 0.018. The glutamatergic P of 0.0198 (2/101) is that floor: the observed labelling is the most extreme of those drawn. That is what a confound aligned with condition produces.

**Fix.**

- Report the chemistry × AD rows in ALL as "confounded with Drop-seq against 10x v2, region and depth; not interpretable", for both classes. The pending glutamatergic verdict should say the same, whatever the rule outputs.
- A like-for-like design would pair v3 with Drop-seq at the same region and sort fraction within each donor. It would leave about one usable control, so the flag is not assessable.

### 3. The study-row interaction criterion has no null, so the inhibitory-neuron "matters" does not stand (report §3 bullet 3; methods §6 last paragraph)

*Verified from B2's null files* (`p_checks.py` §1, §4).

**The rule.** For a left-out study, "matters" needs criterion (a) and **at least one gene at FDR < 0.05** for study × AD. The pseudo-study null is printed beside it and does not enter the rule.

**How often one gene appears by chance.** Across the 67 pseudo-study draw sets, a random donor group of the study's size gives at least one FDR < 0.05 gene with probability 1% to 48% (median 10%). For GABAergic interneurons in ALL it is 17–45%, with 95th percentiles of 6 to 62 genes. "At least one gene" is not a test.

**GABAergic interneurons without GSE263468.**

- **The interaction.** Two genes, which cannot be calibrated: GSE263468 is larger than the donors outside it. Two genes is well inside the null of every other GABAergic study.
- **Criterion (a).** GSE263468 holds 54% of the class's counts (finding 4).
- **The reference genes.** They are GSE263468's: the same class has 30 FDR < 0.05 genes without GSE263468 (exc) and 1,374 with it (ALL).

The row should read "heterogeneity not testable; GSE263468 supplies most of the evidence", not "matters (provisional)".

**The pseudo-study null itself.** It is approximately valid for the hypothesis "study *s* has the same AD effect as the rest", the fixed-effect homogeneity hypothesis. Two limits follow.

- **It is not a "typical study".** Random donor mixtures carry no study's coherent technical signature (sort, region, depth, labelling). Beating them shows that *s* differs, not that it differs more than a typical study would.
- **A better reference exists: the other real studies' own counts.** For microglia every other study gives 0 genes, including GSE263468 with 17 AD and 10 controls in ALL. That reference does support GSE327289 being unusual, for the reason in finding 1.
- **It cannot be drawn where it is most needed.** That is for the largest studies: GSE263468, and GSE327289 in endothelial cells, pericytes, fibroblasts and T cells. Those are exactly the leave-outs where criterion (a) fires.

**Post hoc.** The file times confirm it.

- `exc2/summary_interactions.tsv`, with 107 microglia genes, was on disk at 13:52.
- `06_study_null.R` was written at 14:02 by the log, and last modified at 14:09.

Because the rule never used the null, no verdict moved. The cost is in how it is quoted. "11 against a 95th percentile of 1, P = 0.02" is a post hoc diagnostic, and one of those 100 draws gave 199 genes. ALL's 25 against a maximum of 2 is the stronger figure. Both should be described as calibration added after the first results.

**Same problem, opposite direction.** For endothelial cells, pericytes and fibroblasts without GSE327289, the interaction is "0 (no perm.)". The report's "lost precision, not a different effect" cannot be concluded: zero genes from an uncalibrated test of unknown power is not evidence of no difference.

**Fix.**

- Make the pseudo-study null part of the study rule: P < 0.05 against it, or "not assessable" where it cannot be drawn.
- Add the other real studies' counts as a second reference.
- Change Inh × GSE263468 to "not assessable".
- Soften the endothelial, pericyte and fibroblast sentence.

### 4. The replication criterion measures how much of the full data a subset holds, not whether it replicates (methods §4; criterion (a))

*Verified* (`p_checks.py` §4; B2's tables).

**Correlations without signal.** In the excGSE263468 pool, fibroblasts have no gene at FDR < 0.05, so their reference set is the top 100 genes by P, mostly noise. Their subsets still correlate with the full data at r = 0.59–1.00 (median 0.98). Pericytes (11 genes, top-100 reference) give r = 0.67–1.00 (median 0.97). The full data contain the subset, so r largely measures shared noise.

**Selection uses the subset's own data.** The reference genes are chosen on the full data, which includes the subset. Their full-data log fold changes carry the selection's noise, and a subset shares that noise in proportion to its weight. Random draws of the same donor count share it on average, so the comparison is fair only when the subset's share of the weight matches a random draw's.

**For study leave-outs it does not.** The shortfall of r against the random median correlates with the left-out study's share of the class's counts: Spearman 0.70 (exc, 37 rows) and 0.73 (ALL, 28 rows). Every leave-out with P < 0.05 removed 25% to 98% of the class's counts, against a median of 4–9% for the others:

| Class | Left-out study | Its share of the class's counts |
|---|---|---|
| Endothelial cell | GSE327289 | 70–74% |
| Pericyte | GSE327289 | 54–62% |
| Fibroblast | GSE327289 | 78% |
| T cell (ALL) | GSE327289 | 98% |
| GABAergic interneuron (ALL) | GSE263468 | 54% |
| Microglial cell | GSE327289 | 25–28% |

The random draws also ignore study. B2 already computes a study-matched null. Using it for the donor flags changes no verdict: it would flag OPC × sex and endothelial × age (P = 0.020), and neither has an interaction.

**Fix.**

- Use an independent comparison for criterion (a):
  - the two halves against each other (`r_AB`, already computed, with its study-matched null);
  - or reference genes chosen in the complement and evaluated in the subset.
- For study rows, drop (a); the study × AD interaction is the question.

### 5. The relabelling nulls show that limma's interaction FDR is anti-conservative here, and the count statistic is fragile (methods §5–6)

*Verified from B2's null files* (`p_checks.py` §1; leave-one-donor-out in `r1_mic.R`).

**Is relabelling within study × condition valid?** It keeps the design exactly: every study × condition × level cell keeps its size. So it is an exact test of the joint hypothesis "the flag has no effect within study × condition", with no main effect and no interaction. For the interaction alone it is approximate (suspected point S1). That is adequate here.

**What the nulls look like.**

- Across the 57 relabelling sets, 55–100% of relabellings give no gene at all, yet the maxima reach 3,861 genes.
- The chance of at least one FDR < 0.05 gene is 0–45% (median 10%), and above 5% in 75% of sets.
- With no true effect, BH's chance of any discovery should be at most 5%. So limma's nominal interaction FDR is anti-conservative in three quarters of these tests.
- **The likely cause.** A few atypical donors land in cells of 3–5 donors and move hundreds of correlated genes at once. The observed data behave the same way: the exc microglia result goes from 0 to 21 genes depending on which single donor is left out.

**Is "genes at FDR < 0.05 against the permutation 95th percentile" sound?** As a permutation test it is legitimate: any statistic is allowed. As used, it is fragile in four ways:

- **The tail.** The distribution is zero-inflated and heavy-tailed, so the 95th percentile rests on the 5 or 6 largest of 100 values.
- **When the 95th percentile is 0,** one gene can give P ≈ 0.02–0.05.
- **When it is 110** (GABAergic chemistry), a real interaction in 100 genes is invisible.
- **The gene names are not FDR-controlled.**

The criterion also ORs two tests, the count and π1, so its false-positive rate is above 5%.

**A more useful summary** is the SAM-style false discovery estimate: mean null count over observed count. It gives:

- microglia × GSE327289: 2.1/11 ≈ 0.19 (exc) and 0.07/25 < 0.01 (ALL);
- GABAergic chemistry: 12.7/174 ≈ 0.07;
- glutamatergic chemistry: 16.3/518 ≈ 0.03.

These are before findings 1 and 2 are taken into account.

**Fix.**

- Make the gene-level model robust (sample quality weights, or a mixed model).
- Use a smoother global statistic, such as the sum of squared moderated t over the reference genes.
- Run at least 1,000 permutations, or all of them where there are few, as with the 56 here.
- Report the SAM-style FDR.
- Name interaction genes only if they survive leaving out one donor.

### 6. The GSE327289 batch restriction is sound (methods §1; report §5)

*Verified* (`p_checks.py` §3).

**The layout.** The AD-progression batch holds all 16 AD and all 7 control donors. The tauopathy batch holds 5 of those controls again, plus 48 non-AD dementia donors. Keeping one AD-progression library per donor is the only comparison of AD with control inside one batch, and batch cannot be a covariate.

**The 624 → 201 drop is the expected direction.** 200 of the 201 remaining endothelial genes were among the 624. So the restriction removed genes and created almost none, as it would if the removed ones were batch.

**Two caveats belong in the report.**

- **The vascular findings are mostly one study.** In the excGSE263468 pool, GSE327289 holds 74% of the endothelial counts, 62% of the pericyte counts and 78% of the fibroblast counts, and all of the T cells. So those findings are mostly a single sorted inferior temporal gyrus study with 7 controls. The report's "39 / 16 (4 studies)" hides that.
- **Within GSE327289, controls have about twice as many microglia-class nuclei as AD donors** (median 102 against 56).

A small inconsistency: the orchestrator's message of 14:07 said "5 of its 12 controls"; B1's tables show 7, which B2 used correctly.

### 7. Wording that goes beyond the numbers, and tables against the report

*Verified against the tables and file times.*

- **"GSE327289 changes the microglial findings".** All 297 (exc) and 341 (ALL) genes keep their sign without it. 11–25 genes differ, and they compare different cells (finding 1).
- **"All weaker AD effects there … LYVE1 stronger".** Opposite sign in GSE327289 for 10 of 11, near zero for IFNAR2.
- **The chemistry bullet.**
  - "174 genes … of the same GSE263468 donors" should say 5 AD and 3 control donors.
  - "Other (mostly Drop-seq)" is Drop-seq in AD donors and mostly 10x v2 in controls.
- **"Leaving out GSE263468 changes the inhibitory-neuron findings".** The report's own explanation, "mostly the precision it brings", contradicts the verdict "matters" (finding 3).
- **"Lost precision, not a different effect"** (endothelial cells, pericytes, fibroblasts). Not supported (finding 3).
- **Methods §6** promises that "the report says how many [matters verdicts] there are against that expectation". The report does not.
- **Pre-specification.** The rule's own timing is consistent: methods says it was drafted at 13:10 while the first test job was queued, and the test outputs are dated 13:11–13:12. Two later changes came after results existed. Both are methodologically justified, and the report should say plainly what had been seen.
  - "Replaced before any verdict was read" (the paired test) is literally true. The `duplicateCorrelation` interaction counts were on disk at 13:34 (`all2_B`), for example microglia chemistry 37 genes.
  - The pseudo-study null (finding 3).
- **ALL grid, last row.** It mentions OPC among one-criterion rows, but OPC is pending in ALL.
- **The headline tables' "Donors" column.** For ALL's library flags it shows the halves, not the paired donors that the interaction uses. Those are in `verdicts_all.tsv` (`paired_donors`) but not in the report.

## Suspected, not verified

- **S1. Relabelling with a flag main effect.** For flags with real main effects (sex-chromosome genes, perhaps age), permuting raw labels is only approximately valid for the interaction. Freedman–Lane permutation of residuals under the reduced model is the textbook remedy (Anderson and ter Braak 2003; Winkler et al. 2014; not re-read for this review). The effect is expected to be small because main effects are confined to few genes. Not tested.
- **S2. The within-donor swap null for criterion (a) of ALL's library flags is only partly depth-matched.** Swapped halves mix deep and shallow units, so a shallow observed half still looks worse than random. B3's review found the same for composition (its finding 1d). The "sort, astrocyte, replication below random only" row (NeuN+ astrocytes, a contaminant fraction with few nuclei) is the likely case. Not tested.
- **S3. The pooled microglia AD signature mixes perivascular macrophages and microglia.** GSE327289 supplies 16 AD and 7 control of the 43 and 20 microglia donors in the excGSE263468 pool (28% of counts). Its effect on the pooled gene list was checked only through the leave-out (all signs kept). Which pooled genes are PVM-driven was not quantified.
- **S4. Power.** Most interactions rest on cells of 3–5 donors. "Does not matter detectably" therefore means "no large modification". By analogy with B3 (minimum detectable 1.4–2.5 log2 for composition), B2 should report a minimum detectable interaction per row. Not computed.
- **S5. Multiplicity.** A study row's chance of "matters" under the null is roughly P(a) × P(at least one gene). P(a) is pushed up by weight (finding 4) and is positively dependent on the other criterion. Rough arithmetic over about 30 study rows per pool gives tenths of an expected false "matters". The microglia row has a real, explained cause; the inhibitory-neuron row is consistent with chance. This is an estimate, not a computation.

## Questions asked, answered briefly

1. **The interaction tests and their nulls.**
   - **Relabelling within study × condition** preserves the design. It is valid for "no flag effect within study × condition", and approximately valid for the interaction alone (5, S1).
   - **The pseudo-study null** is valid only as a test of homogeneity against random donor mixtures. It cannot be drawn for the largest studies. It did not enter the rule, so being post hoc moved no verdict, but its P values should be called post hoc (3).
   - **Hundreds of relabelled genes** mean that limma's per-gene interaction p-values are not uniform under the null. BH's chance of any discovery exceeds 5% in 75% of the tests.
   - **Counting genes against a 95th percentile** is legitimate but fragile; a SAM-style FDR and a smoother statistic are better (5).
2. **The replication criterion.**
   - Correlating a subset with a full fit that contains it, over genes selected on that fit, against random draws of the same donor count is fair only when the subset carries a typical share of the weight. For study leave-outs it does not, and the criterion then measures the left-out study's weight (Spearman 0.70–0.73).
   - The genes are the full data's FDR < 0.05 genes, or its top 100 by P. With the top-100 set, r is high even with no signal (fibroblasts, r up to 1.00 with zero DE genes) (4).
3. **The two "matters" verdicts.**
   - **Microglia without GSE327289** is real heterogeneity, robust in ALL and fragile in exc. It compares perivascular macrophages with microglia. C3 and SPP1 are not "weaker in GSE327289's microglia"; GSE327289 has almost no microglia, and the effects reverse (1).
   - **Inhibitory neurons without GSE263468** rests on precision and an uncalibrated two-gene count. It should be "not assessable" (3).
4. **The paired within-donor test.**
   - **The design is right:** within-donor differences, AD labels permuted among paired donors.
   - **The chemistry signal is not AD biology.** 8 donors take part. "Other" is Drop-seq in every AD donor and mostly 10x v2 in the controls. The interaction genes correlate 0.90–0.92 with an independent v2 − Drop-seq contrast. Region differs within 6 of 8 pairs, and the depth ratio of the two units ranges from 0.3 to 330. P is at the 1/56 floor (2).
5. **The GSE327289 batch restriction** is sound and the only clean option. The 624 → 201 drop is batch genes removed. The vascular and T cell findings that remain are mostly a single study (6).
6. **Overstatements and table mismatches:** see 7.

## What would change in the report

| Statement | Change |
|---|---|
| "GSE327289 changes the microglial findings … 11 genes … C3, SPP1 weaker, LYVE1 stronger" | GSE327289's microglia-class nuclei are perivascular macrophages: the authors label no microglia, PVM markers are 2–8 log2 higher and microglial markers 1–5 log2 lower. The 11–25 genes compare AD effects in two cell types and reverse in sign. All pooled microglia genes keep their sign without GSE327289. The exc result does not survive leaving out any one of three donors; ALL's does |
| Microglia full-data findings | Refit without GSE327289, or with the class split. Report GSE327289's PVM result separately |
| "Leaving out GSE263468 changes the inhibitory-neuron findings … matters (provisional)" | Not assessable: no calibrated interaction test. Two genes lie inside the null of every other GABAergic study, and the replication shortfall is GSE263468's 54% share of counts |
| Chemistry in GABAergic (174 genes) and glutamatergic (518) neurons | Confounded with Drop-seq against 10x v2 (r 0.90–0.92 with an independent chemistry contrast), and with region and depth. 5 AD and 3 control donors; P at its floor. Not interpretable as AD-effect modification |
| "For endothelial cells, pericytes and fibroblasts … lost precision, not a different effect" | Cannot be distinguished: the interaction test there has no null and unknown power. Those findings are mostly GSE327289's, a single sorted study with 7 controls |
| Study verdict rule ("at least one gene") | Use the pseudo-study null in the rule, or "not assessable" where none can be drawn. Report the other real studies' counts as a second reference. Say that the null was added after the first results |
| Criterion (a) | Replace with half-against-half (`r_AB`) or a cross-fitted reference. Drop it for study rows |
| Interaction counts | Add the SAM-style FDR (mean null count over observed) and a leave-one-donor-out range for any named gene. Name genes only if stable |
| Methods §6 and §9 | Give the expected number of chance "matters" verdicts. State what had been seen when the rule, the paired test and the pseudo-study null were written |

---

## Addendum: follow-up check of version 2 (2026-11-13, about 15:30 UTC)

I read `report.md` version 2 in full, including its reply (§6), `methods.md` §5 and §6b, the version 2 `05_summarise.py` and `08_paired_composition_check.py`, and the version 2 tables. Version 1 is preserved in `superseded/v1_interim_1450/`. I also reran four pieces locally on copies of B2's version 2 runs and pseudobulk (`B2_checks/r4_pvm.R`, `r5_opc.R`, `p_followup.py`). Nothing ran on NEMO and nothing in B2's folders was changed.

### Verdict on version 2

**Sound.** Every finding is addressed, and the new rules are valid. Four points need correcting, two of them only in wording.
**One gene list is reported more firmly than the data allow: the perivascular macrophages' 6 AD genes.** They are borderline, found by limma only, and change with the label; 5 of the 6 track the microglia left in the class. No verdict changes.

### 1. Status of each finding

| Finding | Status | Where |
|---|---|---|
| 1. GSE327289's microglia class is perivascular macrophages | **Addressed** | GSE327289 is removed from microglia (`*_mic_no327289` runs) and reported apart. "Weaker" is corrected to opposite sign. The leave-one-donor-out fragility in exc is stated |
| 2. Chemistry × AD is Drop-seq against 10x v2 | **Addressed** | Not separable, with a footnote; 5 AD and 3 control donors stated; `paired_composition_check_all.tsv` |
| 3. Study rule without a null; the GABAergic × GSE263468 "matters" | **Addressed** | Study rows are decided on the pseudo-study null, labelled post hoc. Not assessable where no null can be drawn, with other studies' counts beside it. GABAergic × GSE263468 is "not assessable". The "lost precision" sentence is replaced by "neither is claimed" |
| 4. Replication criterion measured data share | **Addressed** | `r_AB` against relabelled halves; subset against full is descriptive only |
| 5. Calibration and the count statistic | **Partly addressed** | Null mean, P(≥1), a SAM-style FDR and expected chance calls are added. Not done, and stated as not done: robust gene-level model, 1,000 permutations, a smoother statistic. Interaction genes are no longer named as findings |
| 6. Batch restriction; single-study vascular findings | **Addressed** | Shares of counts per class are in §1 and §3 |
| 7. Wording and timing | **Addressed** | `methods.md` now says what had been seen before each change: the 107 genes on disk at 13:52, and the `duplicateCorrelation` counts in the logs. Version 2's rule is called "a corrected rule, not a pre-registered one" |
| S1 Freedman–Lane; S4 minimum detectable interaction | **Not done, declared** | "Does not matter detectably" is now glossed as "no large modification detectable with 3–15 donors per cell" |
| S2 depth in the swap null | Open (point 2a) | |
| S3 pooled microglia mixed PVM | **Addressed** by removing GSE327289 | |
| S5 multiplicity | **Addressed** | Expected chance calls per pool (point 2d) |

### 2. The new rules

**2a. Half against half (`r_AB`) against relabelled halves: sound.**

- **Why it is valid.** The halves share no donor. Relabelling within study × condition keeps every cell's size, and the reference genes are the same for observed and permuted halves.
- **What it tests.** Essentially the same null as the interaction, so the two criteria are not independent evidence (B3 review, finding 3). That is acceptable: "matters" needs both.
- **One residual case, for ALL's sort flag.** The swap null mixes shallow and deep units. In B2's own table, the sorted glial units hold 1–65% of the unsorted units' counts (median 2–18%). How this moves `r_AB` cannot be predicted from the depths alone. The one row it touches (astrocyte × sort, P = 0.03) has no interaction behind it, so nothing depends on it.

**2b. Study rows by the pseudo-study interaction, labelled post hoc: sound, with the limits from finding 3.**

- **Its limits.** It tests homogeneity against random donor mixtures, and it cannot be drawn for the largest studies.
- **How the report handles them.** It says so, marks those rows "not assessable", and prints the other real studies' counts beside each row.
- **The resolution.** 100 draws give a P resolution of 0.01. B2's P of 0.040 for OPC × GSE138852 rests on 3 draws.

**2c. The SAM-style FDR (null mean ÷ observed): useful as a warning, biased low, and unstable.** No verdict uses it, so it changes no conclusion. Three problems:

- **Biased low, by construction.** I read this in the code; it is not quantified, because the null p-values are not stored. Each count is "genes at BH FDR < 0.05 in that fit". BH is adaptive: a fit with few small p-values gets a stricter threshold. So null fits are counted at stricter cut-offs than the observed fit. SAM proper fixes the observed fit's p-value cut-off and counts null genes below it. Store the null p-values, or the count below the observed cut-off.
- **Dominated by single draws.** For example, the null mean of 72 for sex × glutamatergic (exc) has a 95th percentile of 3. Likewise OPC × GSE138852 (exc): its null mean of 2.9 is mostly one draw of 249. Report the median, or a trimmed mean, beside it.
- **Not capped at 1.** Four rows show values above 1, from 1.5 to 25.8 (for example pericyte × sex, 6.2, and ALL astrocyte × PMI, 25.8). Cap them at 1, or print "> 1".

**2d. Expected chance "matters" calls: sound. The study-row figure is an upper bound.**

- **Two-level rows.** B2 scores each permutation against the others, and requires both criteria. That respects the dependence between the criteria. Summing `null_false_matters` in `verdicts_*.tsv` gives 0.23 (exc) and 0.54 (ALL). `methods.md` §6b says 0.51 for ALL, a small mismatch to align.
- **Study rows.** "0.05 × rows" (1.50 and 1.75) is an upper bound, because these null P values are discrete. B2's own method, applied to the pseudo-study draws (`p_followup.py`), gives **0.9 (exc, 30 rows) and 1.2 (ALL, 35 rows)**. One call per pool is still well within chance: under a Poisson count with mean 0.9, P(≥1) ≈ 0.6.
- **The two pools are not independent.** ALL contains every donor of the exc pool. "One call per pool" is one observation made twice. The ALL call uses the same six GSE138852 libraries, and its gene CNDP2 is shared with the exc call.

### 3. The two new items

**3a. Region in ALL is not separable: correct, and my review's own number supports it.** *Verified* (`paired_composition_check_all.tsv`; review `r3_chem.R`).

- **The imbalance.** In the paired controls, the frontal units hold 28–44% less Drop-seq material than the other-region units, in every class. In the AD donors the difference is 0–2% (for example, GABAergic −0.30 against +0.01). The depth ratio frontal/other is also higher in controls (median 1.2–7.4, against 0.8–2.2 in AD).
- **What that predicts.** The region interaction would then carry about −0.3 to −0.4 times the (non-Drop-seq − Drop-seq) contrast.
- **What I had measured.** In the review I measured the correlation of the region interaction's log fold changes with the v2 − Drop-seq contrast: −0.34 to −0.35. I wrote that region "does not track" chemistry. That was wrong: a negative correlation of that size is the predicted footprint of this imbalance. B2's reply calls my reading "right" and still drew the correct conclusion.
- **Does it change a verdict?** No. Under the old label every region row in ALL would have been "does not matter detectably": 0 interaction genes in five classes, 2 in astrocytes (P = 0.07), and no `r_AB` below 0.05. "Not separable" is the more honest label.

**3b. OPC without GSE138852 "matters", called chance level: B2's reading is right, and the data make it stronger.** *Verified* (`r5_opc.R`).

- **The calls reproduce.** In exc, 5 genes: APC, CNDP2, PDZD4, STX17, ZMIZ2. In ALL, 2 genes: CNDP2 and LINGO1.
- **They rest on single libraries.** GSE138852's units are six two-donor libraries with few OPCs: 64–442 nuclei, against a median of 233–391 elsewhere. The AD libraries hold 64–203 nuclei; two of the three controls are the deepest (406–442).
  - In exc, leaving out AD1_AD2 or Ct1_Ct2 gives 0 genes; leaving out AD3_AD4 gives 51.
  - In ALL, 3 of the 6 single-library drops give 0 genes.
- **Where the genes come from.** CNDP2 and ZMIZ2 have almost no counts in control library Ct1_Ct2 (89 OPC nuclei; log2 CPM 0.3, against 4.6–6.8 in the other five libraries).
- **Reading.** One shallow control library and three-against-three pooled libraries produce it. It is not an AD-effect difference in entorhinal OPCs.
- **Fix, wording only.** The grids print "MATTERS" in capitals, which reads as a finding. Mark the cell, for example "matters†", with a footnote: "chance level; carried by one control library; not a finding".

### 4. Microglia handling: sound. The macrophage result is weaker than reported.

*Verified* (`r4_pvm.R`).

**Removing GSE327289 from the microglia class rather than splitting it by markers: correct.**

- **Why not a marker split.** It would select nuclei on genes that are then tested, which is circular. The authors' "PVM" label exists only inside GSE327289, so it cannot split the other studies either.
- **What the microglia result now rests on.** Four studies: 194 genes (exc) and 170 (ALL). They agree with edgeR (260 and 182).
- **One residual caveat, not a fix.** The remaining class still contains some macrophages in every study. Homeostatic-marker decreases such as P2RY13 and CX3CR1 cannot be separated, in pseudobulk, from a shift in the microglia:macrophage ratio. In the review's per-study fits LYVE1 falls in AD in those studies, which argues against a simple macrophage expansion.

**The macrophages' own AD result (6 genes) is borderline and partly composition.**

- **Borderline, and limma only.** All 6 genes have FDR 0.047–0.049. edgeR quasi-likelihood, run in the same job, finds **none** (FDR 0.12–0.40; `full_de_exc.tsv`: `n_sig_edgeR` 0). The report's limma-against-edgeR sentence covers only classes with at least 20 genes, so this goes unsaid.
- **Partly the residual microglia.** The microglia markers (SALL1, CX3CR1, P2RY12, P2RY13, TMEM119) left in the class are lower in AD donors: 4.55 against 3.71 log2 CPM, P = 0.12.
  - Across the 23 donors, 5 of the 6 genes correlate with that score: C3 0.52, LMO2 0.40, ABCC4 0.64, NAV3 0.49, RASGEF1C 0.63. LYVE1 correlates −0.32.
  - Adjusted for the score, none of the 6 stays at FDR < 0.05. C3, LMO2, ABCC4 and RASGEF1C shrink by about a third to more than half. LYVE1 keeps its size (+1.09, FDR 0.07).
  - C3 in particular is a microglial gene (8.6–9.5 log2 CPM in the other studies' microglia against 5.8–7.5 here). Its "decrease in AD" fits fewer residual microglia.
- **Label-dependent.** The same 16 AD and 7 control donors under the **authors' own PVM label** give log fold changes that correlate 0.93 with B2's. But the FDR < 0.05 list is different: 12 genes, of which only LYVE1 is shared. The other five of B2's genes sit at FDR 0.06–0.09, with the same signs. The authors' PVM list itself contains CX3CR1, a microglial gene, so that label is not free of admixture either.
- **Fix.**
  - Report the macrophage result as "a small, borderline signal (limma only), whose direction holds under the authors' label".
  - Drop the gene names, or keep LYVE1 alone (up in AD under both labels and after adjustment, FDR 0.05–0.07).
  - Do not describe C3 as down in AD macrophages.
  - `methods.md` §6b says the review checked the genes it names for leave-one-donor-out stability. That was true of the macrophage-against-microglia genes. It was not true of these 6.

### What still changes a conclusion

No verdict changes. Three statements do:

- **The macrophages' 6 genes.** Borderline, limma only, label-dependent, and C3's decrease follows the residual microglia. They should not be named as findings.
- **OPC × GSE138852.** "Chance level" is right. It is also carried by one shallow control library, so mark it in the grids rather than printing "MATTERS".
- **SAM FDR.** It is biased low and dominated by single draws. Cap it at 1, and report the median beside the mean. Expected chance calls for study rows are 0.9 and 1.2, not 1.5 and 1.75; this does not alter "chance level".

One correction to my own review: the region interaction's correlation of −0.35 with the chemistry contrast is evidence *for* B2's "not separable" call, not against it.
