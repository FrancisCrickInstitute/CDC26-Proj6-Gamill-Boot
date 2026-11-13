# Statistical review of B5: sensitivity of the 59 published claims to metadata

Reviewer: an agent that wrote none of Track B's analyses, for Mrinal Joshi. 2026-11-13.

Material reviewed:

- `analyses/metadata_sensitivity_claims/`: report, methods, log, `scripts/00`–`06`, tables;
- the brief `2266`;
- the registry (`claims.csv`, `README.md`, `VALIDATION_CONTRACT.md`, as copied by B5 to `ref/`);
- the paper texts in `ref/paper_text/`;
- B5's pseudobulk matrices and step-04 outputs, copied read-only from NEMO (`work/pb/`, `tables/*primary*`, `inputs/`).

The reviewer's checks are in `B5_checks/`. They ran locally with edgeR 4.10.7, the same version B5 used, and DESeq2 1.52.0. No NEMO jobs were needed.

## Verdict

**Sound with corrections.** The code does what the methods say, and the claim-to-data mapping is right wherever a claim was placed. But "9 of 41 reproduced" depends on the test and threshold chosen more than on the data. Five "untestable" verdicts are avoidable.
**The flag-sensitivity conclusion has no evidential content.** No reproduced claim has an assessable half. The halves that were assessable belong to claims that were not reproduced, and most of them to one study whose controls carry a second sequencing batch. "No claim depends on a flag beyond donor loss" should read "cannot be assessed with these donors".

## What was checked, and how

| Check | Method | Result |
|---|---|---|
| Full-data fits | Refitted all 41 tested claims from B5's donor pseudobulks with its edgeR quasi-likelihood code (`r_b5_checks.R` §1) | Identical (max difference 1e-11 in logFC and P). The pseudobulk construction (`03_pseudobulk.py`) was read, not rerun |
| Calibration statistic | Recomputed `random_p_lower` from the stored random draws for two halves | Matches exactly (0.9453; 0.1294) |
| Paired model | Read the code | `~ donor + state`: donor as a fixed blocking factor, state tested within donor. Correct (see finding 6) |
| Interaction models | Read the code | `~ flag + condition + flag:condition`, and `~ donor + state + state:flag` for paired claims. Correct |
| Inclusion floors | Read `units_primary_*.tsv` | The 10-nucleus floor dropped no donor from any tested unit. It removed only the Nguyen (11) and Grubman endothelial (3) claims |
| Mapping against the papers | Read the paper texts for Chia, Grubman and Rodriguez-Rodriguez | Chia's groups and cells match the paper ("MSR1 … upregulated in microglia across all dementia subtypes", compared with NCI). Rodriguez-Rodriguez's subclusters and donor groups are confirmed indirectly: B5's effect sizes match the paper's, and DESeq2 on B5's matrices reproduces the paper's padj (finding 1). Grubman: see finding 3 |

## Findings, ordered by how much they change the conclusions

### 1. "Reproduced" depends on the test and the threshold more than on the data (report "Summary", §3; methods §1, §3)

*Verified by rerun* (`r_b5_checks.R` §2–3; claim-level recomputation).

**1a. Two different thresholds are in use.**

- **Genome-wide threshold.** For 35 claims, "reproduced" requires the claimed gene's genome-wide BH-adjusted p, over about 15,000 genes, to be below alpha. That answers a discovery question: would this gene be found again among all genes?
- **Nominal threshold.** For six claims (the five Chia claims, plus Rodriguez-Rodriguez C03 RELN, also nominal), the registry's nominal p is used. So it is six of the nine "reproduced" claims, not five.
- **What the nominal six look like genome-wide.** Their genome-wide FDR is 0.23–0.94, for Chia MSR1 in AD 0.82.

**What replication calls for.** For a named, pre-specified gene, the replication question is answered by that gene's own one-sided p in the claimed direction, corrected across the claims tested, not across the genome. On B5's own p-values, with one-sided p and BH across the 41 tested claims at each claim's registry alpha and logFC floor, **36 of 41** pass:

| Paper | B5 reproduced | Under the claim-set criterion | Tested |
|---|---|---|---|
| Chia | 5 | 6 | 6 |
| Rodriguez-Rodriguez | 4 | 11 | 11 |
| Grubman | 0 | 6 | 7 |
| Estrella | 0 | 13 | 14 |
| Farrell | 0 | 0 | 3 |

Neither 9 nor 36 is "the" answer. The report presents 9 as if it were a property of the data.

**1b. Rodriguez-Rodriguez: the paper's own method, also donor-level, reproduces all 11 claims on B5's matrices.**

- **The rerun.** DESeq2 on B5's pseudobulks with design `~ condition`. 10 of 11 claims have padj < 0.05, and C03 has nominal p 0.0024.
- **Agreement with the paper's numbers.**

| Claim | Gene | DESeq2 padj (this rerun) | Paper's padj |
|---|---|---|---|
| C02 | FBN2 | 1.4e-5 | 1.5e-5 |
| C08 | SNX31 | 4.7e-5 | 2.6e-5 |
| C06 | RELN | 8.3e-4 | 4.2e-4 |

- **What changes the verdict.** B5's edgeR QL gives FDR 0.055–0.19 for the same estimates. The seven "direction only" verdicts are the result of edgeR QL against DESeq2 Wald on 4 against 4 donors, both donor-level.
- **Which test is better calibrated.** edgeR QL is the more conservative and arguably better calibrated at this n. That is a defensible choice, but it is a choice.
- **What the report gets wrong.** Its §6 attributes the gap with the teammate's runs to "the unit of replication". For Rodriguez-Rodriguez it is not.

**1c. Chia: one "reproduced" claim depends on leaving out the sex term the paper used.**

- **The imbalance.** The AD group is 3 women and 1 man; controls are 2 and 2.
- **What adding sex does** (the paper's stated model, `~ sex + condition`):

| Claim | Without sex: logFC, P | With sex: logFC, P | Verdict |
|---|---|---|---|
| C02, HSPA1A in AD oligodendrocytes | +1.88, 0.037 | +0.89, 0.26 | no longer reproduced |
| C03, MSR1 in DLB microglia | 0.087 | 0.31 | already direction only |
| C01, C04, C05, C06 | | P 0.002–0.03 | still reproduced |

- **A second signal pointing the same way.** B5's weak sex interaction for C02 (p 0.0015, a single AD man) agrees. It was set aside as "weak", and the adjustment was not run.

**Answer to question 3.** Calling the six nominal claims "reproduced" is defensible only as "reproduced at the registry's nominal criterion". The p is valid for one pre-specified gene, but:

- not across six claims, or 41;
- not when other claims are held to a genome-wide threshold;
- and for C02, not without the paper's sex term.

**Fix.**

- Fix one replication criterion for every claim, primary: the claim gene's one-sided p, with BH or Holm across the claim set, plus the logFC floor and agreement with the paper's effect size.
- Report the genome-wide FDR verdict beside it as secondary.
- Show the nominal six as a separate tier.
- Add sex for Chia, as the paper did.
- For Rodriguez-Rodriguez, report the paper's DESeq2 result beside edgeR.

### 2. The Estrella claims, which supply 56 of the 62 assessable halves, are confounded with a second batch present only in controls (report §7 bullet 4; every Estrella row of the lead table)

*Verified by rerun* (`r_b5_checks.R` §4, `r_estrella_p.R`).

**The batch.** Five of GSE327289's seven controls have a second library: the "…MG" samples, which B5 identifies as the tauopathy sub-study. B5 summed both libraries per donor. No AD donor has one.

**The batch moves the claim genes.** Within the same five controls, paired, the MG library is lower than the H library by 0.7–1.3 log2 for 12 of the 14 claim genes: all eight ribosomal genes, HSPA1B, HSP90AA1, HLA-B and CLDN5. Summing it into the controls inflates every AD-against-control fold change.

**Using one batch (H libraries only):**

| Gene group | Summed libraries (B5) | H libraries only |
|---|---|---|
| Ribosomal genes, HLA-B, CLDN5: logFC | | shrink by 30–45% (for example RPS11 0.74 → 0.48; HLA-B 0.56 → 0.34; CLDN5 0.53 → 0.33) |
| Ribosomal genes, HLA-B, CLDN5: nominal P | 0.003–0.19 | 0.015–0.44 |
| Heat-shock genes (HSPA1A, HSPA1B, HSPH1, HSP90AA1): logFC | | +1.8 to +2.4 |
| Heat-shock genes: nominal P | | 0.003–0.03 |

**Why it matters.**

- The direction of every claim survives.
- The sex, APOE4 and age halves of Estrella inherit the confound: their controls are the same donors.
- The ribosomal claims' support comes partly from the batch.
- A batch present only in controls cannot be adjusted for; it can only be removed.

**Fix.** One library per donor from the same batch (H). Re-run the full data, the halves and the random subsets.

### 3. Five "untestable" verdicts are avoidable (report §2; `claim_mapping.tsv`)

*Verified by rerun, from B5's own pseudobulks* (`r_b5_checks.R` §5).

**Grubman C11 (C3 in astrocytes).**

- **What the paper says.** "the marker gene C3 was upregulated in Alzheimer's disease astrocytes as previously reported …, specifically in the presently defined a2 subcluster" (paper text, line 71).
- **B5's reason does not match.** B5's reason, "the paper's C3 result is a2 against other astrocytes", does not match this sentence.
- **The available test.** AD against control in the authors' broad astrocyte class is the paper's first clause, and testable: 96–853 nuclei per library.
- **Result.** logFC +2.85, nominal P 3e-4, genome-wide FDR 0.030. That is direction only at the registry's α = 0.01.

**Grubman C12 (APOE in OPCs).**

- **What the paper says.** "APOE was downregulated in Alzheimer's disease OPC (O1), oligodendrocyte (o2) …" (line 144).
- **What O1 is.** An AD subcluster: 32, 49 and 78 nuclei in the AD libraries against 8, 3 and 1 in controls.
- **The available test.** AD against control in the authors' OPC class, marked as an adaptation like Farrell's.
- **Result.** logFC −1.58, P 5e-4, FDR 0.046.

**Grubman C01–C03 (HLA-E, MEF2C, NFKBIA in endothelial cells).**

- **What blocks them.** The 10-nucleus floor. The AD libraries hold 5, 2 and 30 endothelial nuclei.
- **Result with a 2-nucleus floor.** All six libraries enter. logFC +2.2 to +2.4, FDR 0.006–0.012, so MEF2C and NFKBIA pass the registry's 0.01.
- **How to read it.** Pseudobulks of 2–5 nuclei are fragile, so this is better reported as "tested, underpowered" than as "untestable".

**Farrell C01–C02 (APOE in endothelial cells and pericytes).** *Not rerun; reasoning.*

- **What the registry specifies.** Its `label_column` for Farrell is `cell_type_coarse`: the fable5.1 team's labels in the pooled object.
- **What B5 did instead.** It built its own adaptation, naming author clusters by an Azimuth majority of at least 70%. Endothelial (61%) and pericyte (62%) fell below the floor.
- **What would make them testable.** Either the registry's labels or per-cell Azimuth labels, as adaptations. Neither uses the claimed gene.

**Nguyen (11 claims).** The untestable verdict is defensible and well explained. 173 of the 229 homeostatic nuclei come from one control donor, so the paper's cell-level result is largely a donor contrast. The post hoc 3-nucleus floor is correctly kept apart.

**No claim was found placed on the wrong cells or comparison.** The mismatch runs the other way: B5 declined adaptations that the paper's own sentences support.

### 4. The flag-sensitivity conclusion is vacuous as stated (report "Summary" bullets 3–6; methods §5–6)

*Verified from the tables.*

**Nothing that was reproduced could be assessed.**

- None of the 9 reproduced claims has an assessable half. Chia and Rodriguez-Rodriguez have two controls of each sex, and no other flag varies there.
- The assessable halves (Estrella's 14 claims, 56 halves; Farrell's 3 adapted claims, 6 halves) belong to claims not reproduced in the full data.
- Matched random subsets of these halves reproduce the claims in 0–14% of draws, so `p_weaker` has no power to show a half doing worse.

**"No claim depends on a flag beyond donor loss" is therefore true only because nothing could be tested.**

**"Direction is stable, 61 of 62 halves" is uninformative.**

- The matched random subsets keep the claimed direction in 88–100% of Estrella draws, and 51–84% of Farrell's, so a half is expected to keep it whatever the flag.
- 56 of the 62 halves are 14 correlated genes (heat-shock and ribosomal) in the same donors, with the batch confound of finding 2.

**The interactions.** The models are right, but:

- **Too thin.** 51 interactions were estimated, many with one or two donors in a flag × condition cell. The context file's rule (at least 3 per group) would call those not assessable. With one donor in a cell, the "interaction" is one donor's deviation.
- **No power.** From the Estrella sex interactions (for example −2.12, p 0.15, so SE ≈ 1.5 log2), the minimum detectable interaction at 80% power is about 4 log2: a 16-fold difference between halves.

**Flags defined by pool-wide medians.** Age and PMI are split at the pool-wide medians (72 years, 26.5 hours), not within study. All Farrell donors are under 72, so age cannot split them. Estrella's age split is 14/6 against 2/1. Splitting at Estrella's own median (about 84 years), or using age as a continuous covariate, would give two assessable halves.

**Fix.**

- Reword the summary: "for no reproduced claim can the flag question be assessed; for the claims with assessable halves, the halves are no more informative than random subsets of their size".
- Drop "direction is stable" or report it beside the random-subset rate.
- Mark interactions with any cell under 3 donors as not assessable rather than "weak".
- Use within-study splits, or continuous age and PMI, for within-study claims.

### 5. The inclusion rules shape the denominator, not which tested claims count (brief question 2)

*Verified from `units_primary_*.tsv`.*

**What the floors removed.**

- The 10-nucleus floor dropped no donor from any tested unit: Chia, Rodriguez-Rodriguez, Estrella, Grubman microglia and Farrell use every eligible donor.
- It decided testability only for Nguyen (11 claims) and Grubman endothelial (3).
- Those 14 claims come from the two papers that used cell-level tests, and are where donor-level data are thinnest.
- With lower floors (B5's own exploratory Nguyen run; finding 3 for Grubman), 3 Nguyen and 2 Grubman endothelial claims would reach "reproduced". The results rest on few nuclei.

**The 3-donor rule** is what leaves every reproduced claim without an assessable half (finding 4).

**Denominators.** "9 reproduced" is 9 of 41 tested and 9 of 59 registered. The report should show both, and the untestable denominator separately, as the registry's contract asks.

### 6. The paired (within-donor) model is right (brief question 2)

*Verified by reading the code.*

- **The model.** `~ donor + state` is a fixed-effect paired design.
- **Donors lacking one state.** They are excluded by the eligibility intersection. In a donor-fixed design they could inform only dispersion.
- **Why exclusion is the right call here.** A random-donor model that kept them would let between-donor differences into the state effect. Homeostatic microglia sit mostly in one control donor, so that difference is confounded with condition.
- **The interaction.** The paired interaction, `state × flag` within donor, is correctly specified.

### 7. Smaller points

- **Pooled-library units.** Grubman's units are pooled libraries of two donors, correctly used as units. Sex, age and APOE cannot be assigned to them, so no flag splits that study. That is correct as reported.
- **Gene filtering.** `filterByExpr` is redone in every subset, with claim genes forced in. The BH denominator therefore changes between the full data, the halves and the random subsets. The effect is small, and it disappears under a claim-set criterion (finding 1).
- **Correct as stated.** "Seven Grubman microglia claims are direction only at α = 0.01; four would pass FDR < 0.05": CX3CR1 0.027, P2RY13 0.0496, CD83 0.037, LPAR6 0.043.
- **Correct as stated.** "Chia C03 is borderline under every method tried": 0.087 without sex, 0.31 with sex.

## Questions asked, answered briefly

1. **Mapping.** No claim was placed on the wrong cells or comparison. Five untestable verdicts are avoidable (Grubman C11, C12 and C01–C03; Farrell C01–C02 likely). Nguyen's are not avoidable.
2. **Method.**
   - The condition and paired models are right.
   - Donors lacking a state are handled correctly.
   - The floors change the denominator, not the verdicts of tested claims.
   - The 3-donor rule makes the flag question unanswerable for every reproduced claim.
3. **Nominal "reproduced".**
   - Six claims, not five.
   - Defensible only as a labelled separate tier.
   - Under one replication criterion applied to all 41, the count is 36. With the paper's own method for Rodriguez-Rodriguez it is 16. With the paper's sex term for Chia, C02 drops out.
4. **Calibration and interactions.**
   - Computed correctly.
   - The conclusion is not supported as a finding: nothing reproduced could be split, and the interactions can detect only about 4 log2 differences.
5. **Overstatements.**
   - "9 reproduced" presented as the data's answer (1).
   - "No claim depends on a flag" (4).
   - "Direction is stable" (4).
   - The unit-of-replication explanation for Rodriguez-Rodriguez (1b).
   - Estrella's effects inflated by a batch present only in controls (2).

---

## Addendum: follow-up check of version 2 (2026-11-13, about 14:35 UTC)

I read `report.md` version 2 in full, including the reply section, and `tables/README.md`. I compared its sensitivity tables S2–S4 with my own reruns: they match to the reported precision. Version 1 is preserved in `superseded/v1_2026-11-13T1323/`.

One new check, `B5_checks/r_chia_msn.R`, follows up something found while re-checking B3 (point 3 below).

### Verdict on version 2

**Sound.**

- Every finding of the review is addressed, or answered with a reason I accept.
- The flag section now says plainly what the data can and cannot show.
- The reproduction counts are given under both rules and five sensitivity analyses, with each choice labelled as such.

One new caveat affects three of the ten claims reproduced under the registry rule: tissue composition in Chia's DLB and PDD donors (point 3).

### 1. Status of each finding

| Finding | Status |
|---|---|
| 1a. Nominal tier, and the threshold dependence | **Addressed.** Six nominal claims shown as a tier. Registry rule (10 of 45) and claim-level rule (40 of 45; 21 with Holm) side by side. B5's point that the claim-level count is also a choice is right, and the report says so |
| 1b. Rodriguez-Rodriguez with DESeq2 | **Addressed** (S3: 11 of 11). B5's correction to my review is right: version 1's §6 did not attribute the Rodriguez-Rodriguez gap to the unit of replication. Its §3 had already named edgeR against DESeq2. My sentence was imprecise |
| 1c. Chia with sex | **Addressed** (S2). It matches my rerun (C02 P 0.037 → 0.26) |
| 2. Estrella batch | **Addressed** (S4), with the halves, random subsets and interactions rerun on one batch. B5's shrinkage range (20–44%) is the accurate one; my "30–45%" missed RPS27 and RPL23A at about 20%. Keeping the summed libraries as primary "on instruction" is acceptable because the report calls the one-batch fit the cleaner estimate and flags every Estrella row |
| 3. Avoidable untestable verdicts | **Addressed.** Grubman C11 and C12 are tested as adaptations. Farrell has moved to the registry's label column; "Mural cell" stands in for "Pericyte", disclosed. The Grubman endothelial claims are handled as in point 2a below |
| 4. Flag conclusion empty | **Addressed.** The section "The flag question cannot be answered with these claims" is the right framing. Interactions with a cell under 3 donors are not assessable. "Direction is stable" is dropped. The detectable differences are given |
| 5. Denominators | **Addressed.** 45 tested of 59; 14 untestable, shown separately |
| 6. Paired model | Was correct; unchanged |

### 2. B5's points of disagreement

**(a) One floor for Grubman and Nguyen: accepted.**

- **Consistency.** B5 is right that I applied a 2-nucleus floor to Grubman's endothelial cells but left Nguyen at 10. One rule should apply to every unit, and S5 does that.
- **The FDR values.** B5's values (0.017 for MEF2C, 0.011 for NFKBIA) differ from mine (0.0097, 0.0058) for the reason it gives. With 2-nucleus pseudobulks only about 74 genes pass the filter, so forcing one claim gene in at a time, as my check did, changes the BH set.
- **What that shows.** A "genome-wide" correction over 74 genes is itself a sign of how fragile these pseudobulks are. Keeping them as a sensitivity analysis, not primary, is right.

**(b) Age and PMI not split within study: accepted.**

- **The reason.** The context file defines these flags by the pool median, and B2–B4 use the same definition. A within-study split would be a different flag.
- **Why it changes nothing.** It would add only an Estrella age half, and the Estrella interactions are already unable to detect anything smaller than the effects themselves.
- **What the report already says.** It states that the pool median leaves Farrell's donors unsplittable by age (all under 72).

### 3. New caveat: Chia's DLB and PDD donors contain striatal-like tissue

*New; found while re-checking B3, using B3's `tables/gse303823_neuron_check.tsv`. Indicative check rerun locally; not yet in B5's report.*

**What the deposit holds.** In GSE303823, 10 of the 12 DLB and PDD donors hold a medium-spiny-neuron-like population (PPP1R1B, DRD1, DRD2, PENK). It reaches 55% of nuclei in DLB_7 and 34% in PDD_5, with custom labels; fable5.1's "Neuron (unresolved)" agrees. All 8 AD and control donors hold none. The recorded region for every donor is prefrontal cortex.

**Why it matters for B5.** Chia C03–C06 compare the DLB and PDD donors' microglia and oligodendrocytes with prefrontal controls. Three of them, C04–C06, are among the ten claims reproduced under the registry rule. If some DLB and PDD samples include striatal tissue, region is confounded with diagnosis in those comparisons.

**Indicative check.** Donor-level log2 CPM of the claim gene, splitting the DLB and PDD donors by their medium-spiny-like fraction; descriptive, n = 6 per group:

| Claim gene, cells | Controls | AD | DLB/PDD, fraction < 20% | DLB/PDD, fraction ≥ 20% | Within DLB/PDD, Spearman ρ with fraction |
|---|---|---|---|---|---|
| MSR1, microglia | 7.13 | 8.39 | 9.09 | 7.84 | −0.36 (p 0.26) |
| HSPA1A, oligodendrocytes | 4.92 | 6.28 | 6.37 | 7.34 | +0.21 (p 0.51) |

**What this suggests.**

- **MSR1 (C05; C03).** The increase is not explained by striatal content: donors with little of it show the larger increase.
- **HSPA1A (C04, C06).** Donors with little striatal content are still about 1.4 log2 above controls, so the direction holds. Striatal-rich donors are about 1 log2 higher again, so the fold changes for C04 and C06 are probably inflated by tissue composition.

**Fix.**

- Add the per-donor medium-spiny-like fraction, or a "striatal content" indicator, as a covariate.
- Or add a sensitivity analysis restricted to DLB and PDD donors under 20%.
- Record in the claim mapping that these donors' recorded region does not match their nuclear composition.

This is a property of the deposit, and it may concern the paper's own DLB and PDD results as much as this re-analysis.

### 4. Smaller points

- **Detectable interaction differences.** These come from a normal approximation, SE = |estimate| / z(p). It is unstable for estimates near 0 with p near 1. The model's own SE would be better. The reported range (1.3–4.2 log2) is plausible, and the conclusion does not depend on it.
- **Farrell's labelling dependence.** C01 is reproduced, and the astrocyte claims C03 and C05 flip to near-zero opposite sign, when Azimuth-named clusters are replaced by fable5.1's labels. The report states this. Since Farrell's paper concerns subtypes these labels do not resolve, any Farrell verdict here is weak evidence either way.

### What still changes a conclusion

Only point 3:

- the tissue-composition confound in Chia's DLB and PDD comparisons (C03–C06);
- the indicative check suggests it affects the size, not the direction, of the HSPA1A claims, and not the MSR1 claims;
- it should be modelled or at least stated before C04–C06 are counted as reproduced without qualification.

Nothing else in version 2 needs to change for its conclusions to stand.
