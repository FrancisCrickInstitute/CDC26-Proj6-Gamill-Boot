# Track B log: what metadata shapes the pooled data, and how sensitive the findings are to it

Kept by the orchestrating agent of the Track B session (`ses_e2b4ad9c0ffeo78KXCtS1fu0lm`, a fork of the original session). Times UTC, 2026-11-13. Every brief and hand-back is archived verbatim by `tools/archive_track_b.py` under `docs/prompts/track-b/` and `docs/handbacks/track-b/`.

## The question

Mrinal, about 12:15: on the pooled Tier 1 and Tier 2 data, (1) which metadata affects the clustering, and can a piece of metadata define a cluster; (2) a sensitivity analysis: filter by metadata flags (mostly binary, for example male and female) and see whether the findings can be reproduced in each filtered set, that is, whether that piece of metadata affects the outcome. Survey the repository's branches and ClawBio for skills that help, look up best practice, and do it the statistically valid way.

## What was done

1. **About 12:15. Repository survey** (all 17 branches) and ClawBio survey. Found: a teammate's 59 registered claims for the six studies of the excGSE263468 pool, with a `sex_subset` column (`jay/claims-reproducibility-20261113`, pull request #29); the `ad-sc-claim-reproducer` skill and its verdicts (`claims-test`); the team's metadata inventory and units-of-study notes (`interface-branch`); the evaluation harness's spelling table onto thirteen class names (`evals-technical`); in ClawBio, `scrna-embedding-audit` (pull request #542, scib-metrics in numpy), `scrna-embedding`, `rnaseq-de`. An organisation rule: never open `META_DATA.xlsx` on the share without asking Mrinal.
2. **Shared context written**, `docs/context/fast-analyses-context.md`: the pooled objects and paths, donor as the unit of replication, the AD-against-control contrast (`ad_pathology_stage`, High against Control/low), the metadata flags (sex, chemistry, region, sort, APOE4, age, PMI, leave-one-study-out), and the rules.
3. **Dispatched B1, B2, B3** (with two Track A agents, F1 and F2). B1: which metadata structures each team's embedding and clustering, and which clusters one metadata value defines; publishes the inventory and per-donor flags first. B2: sensitivity of cell-type differential expression. B3: sensitivity of cell-type composition. The statistical rules given to all three: donors as replicates; whether a flag matters is tested by a flag-by-condition interaction in one model of all donors, not by comparing significance in two halves; every half is compared with many random subsets of matched donor counts, so that loss of power is not read as an effect; flags that split along study lines are reported as not separable from study.
4. **About 12:25. Mrinal: Track A runs in another session; stop this session's Track A agents and put everything into Track B; flag anything important to the other session first.** Flagged in `COORDINATION.md` at the package root (with pointers in `docs/context/project-context.md` and `docs/log.md`): the stopped agents and their partial folders, the folders Track B owns, that Track B stays out of the shared git clone (which is on the Track A session's branch `pr8-split`), the `META_DATA.xlsx` rule, and the repository findings. `STOPPED.md` placed in both stopped agents' folders, local and on NEMO. F1 and F2 told to stop; neither had a NEMO job running. F2's last findings (every NeuN-sorted nucleus already has a label; team coverage of them; one FANS run per tissue sample) appended to `COORDINATION.md` for Track A.
5. **About 12:35. Track B widened.** B2's scope narrowed to cell-type differential expression; it publishes its pseudobulk matrices for others. **B4 dispatched**: does the embedding and clustering itself hold in each half of each flag (cluster recovery, partition agreement, neighbourhood preservation, against matched random subsets and a seed-to-seed ceiling). **B5 dispatched**: do the 59 published claims hold in each half, against matched random subsets, with the interaction test.

6. **About 12:45. Track B gets its own place on GitHub**: branch `metadata-sensitivity`, folder `analysis/metadata_sensitivity/`, pushed from its own clone (`/Users/mj/Documents/CDC26-Proj6-Gamill-Boot-trackB`) by `tools/push_track_b.sh`. The first push holds the records: this log, the context, every brief and hand-back. F1 had extracted the per-cell metadata of every source to parquet on NEMO before stopping; B1 and B3 were told, and the location was added to the shared context and to `COORDINATION.md` for Track A.

7. **About 13:00. All five Track B agents had stalled at the same moment, around 12:05.** Each one's last tool call had completed about 55 minutes earlier, and its next request to the model had hung. No Track B job was running on NEMO and no local process of theirs was alive. Mrinal asked for stalled agents to be interrupted and restarted. Each was interrupted through the local OpenCode service (`POST /api/session/<id>/interrupt`, authenticated with the service's own credential, never printed) and then resumed with a message: check the last written files are whole, check the state of its NEMO jobs, carry on. B1's inventory and per-donor flags had been written at 12:04, in `analyses/metadata_structure/tables/`, and the others were pointed to them.

8. **About 13:10. Mrinal: as results come in, build the analysis report with figures, graphs and tables.** Wrote `analyses/report/REPORT_PLAN.md` (audience, structure, expected figures, conventions). Dispatched the report agent BR: build the skeleton now, write the data-and-design section from B1's published tables, write and test the figure scripts for the other sections against tables of the expected shape, render to HTML and PDF, then stop; it is re-messaged each time an analysis finishes, and brings that analysis in.

9. **About 13:30. Mrinal: the report must also exist as a standalone HTML file and a PDF, with every figure, table and the relevant information embedded.** Added to `REPORT_PLAN.md` and sent to BR: one self-contained HTML file (figures embedded, nothing fetched), a PDF legible on A4, both carrying summary, methods, provenance, caveats, versions and build commit; one build command.
10. **B3 (composition) finished, the first Track B result.** Its rule: a flag matters only if the flag-by-condition interaction has q < 0.05 and a half departs from the full data more than 1,000 matched random subsets do. No flag meets it, in either pool, for any class, with any team's labels. The finding it tested: AD donors have a lower GABAergic interneuron share and a higher microglia share. Including sorted material changes the finding most, but in the excGSE263468 pool that is one study (GSE327289) and cannot be separated from it. Power is low outside GSE263468. The three teams' labels give the same verdicts. Sent to BR to bring into the report. **Dispatched BS**, an independent statistical reviewer, starting with B3; the other analyses follow as they finish.

11. **B5 (the 59 published claims) finished.** 41 testable, 18 not (each with its reason). 9 reproduced in the full data, all from two studies (Chia 2025, five of them at the registry's uncorrected threshold only; Rodriguez-Rodriguez 2025); 32 in the paper's direction but below its threshold; none contradicted. No reproduced claim can be shown to hold in every half: a sex split leaves fewer than three donors per group in both studies, and no other flag varies inside them. No claim depends on a flag beyond what the loss of donors explains (5 of 51 interaction tests at uncorrected p < 0.05, about chance; none after correction). Sent to BR and to BS.

12. **Mrinal asked what "they don't reproduce in the full data either" meant** (B5). Answered from B5's tables: the only claims with enough donors to split are Estrella 2026's 14 (capillary endothelial cells, 16 AD against 7 control donors) and three adapted Farrell claims. All 14 Estrella claims go the claimed way, several by log2 fold changes of about 2, but at donor level none clears the registry's threshold (BH-adjusted p < 0.05; closest 0.065), so all are "direction only"; the teammate's notes say the paper's model treats cells as replicates. So no claim is both reproduced and splittable. Offered, not started: judge the claims by agreement of effect size between halves and the full data, labelled post hoc.
13. **B1 (metadata structure) finished**, on the five pooled objects that exist (ClawBio's ALL object had not been produced). Donor or library explains most of the embedding's variance within cell class (4% to 23% by team); AD against control 0.1% to 1.3%, beyond its null in one team only; sex in none. 48 clusters are defined by one metadata value by its rule; none by AD, control, sex, APOE, age or PMI. One AD signal agrees across two teams: more astrocytes in a GFAP-high cluster. Metadata facts that affect the others: the custom team's condition field is `ad_path_stage` (the shared context named fable5.1's field); GSE243292 is 10x v2 and male-only; in GSE327289 the tauopathies coincide with sequencing batch. Sent to BR and BS; facts sent to B2 and B4 to check against their work; B3 asked to test the astrocyte finding as a labelled confirmation in the same data. B1 left 18 GB of extracted embeddings in its NEMO `work/` folder (15 GB not needed); kept until B4, which reads from it, has finished.

14. **About 14:00. Mrinal: make the report as soon as possible; how far along is it?** BR told to render a first complete version (HTML and PDF) within 30 to 45 minutes, with the three finished analyses (B1, B3, B5) and placeholders for B2 and B4, before any further polish. **The statistical review of B3 arrived**: sound with corrections, two major. The primary finding stands. The sorted-material results are mostly an artefact of the centred log-ratio, because GSE327289 contains almost none of five classes. The null verdicts hold only at low power. Sent to B3 to correct (after its astrocyte follow-up) and to BR to state plainly in the report.

15. **About 14:30. Mrinal: parallelise and go faster.** Three report-section agents started (RS3 for section 3 from B1, RS4 for section 4 from B4, RS6 for section 6 from B2), each writing one section script in BR's architecture without touching shared files. The B1 review moved to a separate reviewer (BS1); BS told to finish B5 and skip B1.
16. **Mrinal asked for one slide of key findings, PPTX and PDF, to send to the team.** Built with pptxgenjs from the analyses' own tables (`analyses/slides/build_key_findings.js`): B1's variance ranking, B3's GABAergic and microglia effects, B5's claims by study. While checking figures for it, found that the report's `fig5-2_comp-full.png` plots the wrong values against its class labels (only five classes' values, each on two rows); sent to BR to fix and to add a value check.
17. **BS's review of B5 arrived**: sound with corrections. All fits reproduce, but "9 reproduced" depends on the rule: six pass at an uncorrected threshold only; the reviewer's claim-level rule (the gene's one-sided p, BH across the 41 claims) passes 36; the Rodriguez-Rodriguez paper's own method reproduces all 11 of its claims; Estrella's controls carry a summed second library from another sub-study, which no AD donor has; five "untestable" verdicts can be avoided; and the flag conclusion for claims carries no evidence. Its full B3 findings add: B3's bootstrap intervals are 13–40% too narrow, and with HKSJ intervals the microglia increase is not established with study as random (GABAergic excludes 0 with custom labels only). Sent to B5 to correct (registry rule stays primary, the reviewer's rule and the paper-method checks added as post hoc sensitivity analyses; the effect-size agreement analysis still not started) and to BR.

18. **Key-findings slide delivered**: `analyses/slides/trackB_key_findings_2026-11-13.pptx` and `.pdf`, built by `build_key_findings.js` from snapshot inputs in `analyses/slides/inputs/` (B1's ranking; B3's and B5's first-version tables, which those agents were moving under `superseded/` while applying their reviews; md5s in `inputs/SOURCES.md`). Its text carries the reviews' main corrections: the microglia rise is weaker than GABAergic, the claim count depends on the rule, and the design detects only large flag effects. Rendered with LibreOffice, installed for this with Homebrew (with poppler) because PowerPoint refused automation; checked visually. `tools/push_track_b.sh` now also copies `analyses/slides/`.

19. **About 15:10. Second simultaneous stall.** Eight agents (B3, B4, B5, BR, RS3, RS4, RS6, BS1) had each been waiting 5–6 minutes on a model reply with no content; B2 was working. At Mrinal's request all eight were interrupted through the local server's interrupt endpoint and resumed with a message restating their queue. NEMO jobs were unaffected (B2: `b2_de_allA`, `b2_de_all_sex`, `b2_test_lib`; B4: `b4_tasks_EXC0`, `b4_tasks_EXC1`, `b4_tasks_FAB`).

20. **First complete report render** (BR, 14:00 UTC): `analyses/report/report.html` (3.9 MB, self-contained; checked offline in headless Chromium, 16 figures, 20 tables) and `report.pdf` (56 A4 pages, contents and bookmarks, numbered pages). Summary provisional; sections 1, 3 (RS3), 5 (B3 first version, with the review's caveats) and 7 (B5 first version, "cannot be answered with these claims"); 4 and 6 are placeholders. The figure bug was a q-value join that ignored B3's `variant`, giving each class two rows; fixed, and `check_outputs.py` now compares 661 plotted values with the source tables (no mismatch). BR found in the tables: B1 has one PMI-defined cluster (custom excGSE263468 cluster 4, doublet/ambient, GSE284141 alone) although B1's text says none; `effects.tsv` of B3 is in natural log without saying so. Sent to RS3 (check its "PMI matters in ALL" verdict against B1's q-values) and BS1. The slide's "none by ... PMI" changed to "none by AD, sex, APOE4 or age" and rebuilt.

21. **Report sections ready.** RS3 finished section 3 (B1). Its PMI verdict follows the rule (p and q < 0.05 in at least one object): PMI matters for the embedding in ALL only, through the median split in ALL custom (p = 0.009, q = 0.017); numeric PMI is within its null. The PMI-defined cluster is 60% GSE284141, not all of it (correcting entry 20). RS3 found further gaps between B1's tables and its report, which went to BS1 for the review: mixing tests below their null for sex, APOE, age and AD in some objects; ClawBio donor clusters inside custom's GFAP-high astrocytes; two unreported AD associations; and an expected share that differs between B1's two tables. RS6 (section 6, B2) and RS4 (section 4, B4) have scripts ready and tested on synthetic tables, showing "pending" until B2 and B4 copy their final tables into their local `tables/` folders, as both were asked to do.

22. **B3 version 2 (after review).**
    - **Main result.** On a log-ratio over the six classes present in every unit, AD has lower GABAergic share (−0.58 to −0.89 log2) and higher microglia share (+0.50 to +1.09). Both reach q < 0.05 with every labelling in both pools, with study as a fixed covariate. With study as random (Hartung–Knapp), neither interval excludes 0.
    - **Flags.** Tested within study. The two "matters" verdicts (custom only) each fall to one donor or a handful of nuclei. The smallest detectable interaction is 1.2–3 log2.
    - **Sorted material.** The version 1 results are withdrawn. GSE327289 is compared on microglia/astrocyte only, and there its AD effect runs the opposite way (not separable from study).
    - **Astrocytes.** The GFAP-high addendum gives +29 (custom) and +15 (fable5.1) points.
    - **Post hoc.** The revised rule and the 80% six-class threshold were set after version 1 was known.
    - Sent to BR to integrate and to BS for a follow-up check.
23. **B5 version 2 (after review).**
    - **Registry rule.** 10 of 45 tested claims reproduce: 6 at the uncorrected tier, 4 genome-wide. 33 go the claimed direction; 2 Farrell claims have the opposite sign near zero; 14 are untestable.
    - **Claim-level rule.** 40 of 45 (21 with Holm), labelled post hoc. Sensitivity analyses: Chia with sex, Rodriguez-Rodriguez with DESeq2 (17), Estrella on one batch, and a 2-nucleus floor.
    - **Flags.** The flag question cannot be answered with these claims, for four stated reasons.
    - Sent to BR and to BS for a follow-up check.
24. **B1 review (BS1).** Sound with corrections, two major.
    - **Null.** With the design held fixed, AD vs control exceeds its null only in custom ALL (where age and the PMI split do too). Condition exceeds it in 2 of 4 objects.
    - **Astrocytes.** The shift is not two-team evidence: same donors, not robust to leaving out a study, tracks oligodendrocyte share, and −5 points in GSE263468's 28 donors (exploratory).
    - **Sex.** Sex segregates neighbours in custom ALL (q 0.002).
    - **GSE327289.** Every AD donor is in one batch, with 5 of 12 controls in the other.
    - **Condition fields.** These differ by object (`ad_path_stage` in custom ALL only; `ad_stage`; `disease_group`).
    - **Defined clusters.** Chance gives 0–0.4 defined clusters per object.
    - **Sent on.** B1 to correct; B2 and B4 to check the metadata facts; B3 to re-test the astrocyte addendum (leave-one-study-out, oligodendrocyte share, whole-donor donors); BR and RS3 to carry it in the report.
25. **Slide version 2** (`analyses/slides/trackB_key_findings_2026-11-13_v2.pptx` and `.pdf`). Built from B3 and B5 version 2 and the B1 review. The astrocyte finding is downgraded to a candidate; the claims chart shows all six studies with a text legend. Version 1 is kept.

26. **Reviewer's follow-ups on the corrected analyses: B3 version 2 and B5 version 2 are both sound.**
    - **B3.** Every finding is addressed, and the reviewer accepts B3's three disagreements; it was wrong about the striatal neurons. Remaining wording:
      - the astrocyte test is a donor-level re-estimate, not a confirmation;
      - the GSE138852 glutamatergic result survives leave-one-donor-out but rests on 2–8 nuclei and one labelling.
    - **B5.** Its corrections to the review are accepted.
    - **New: Chia C03–C06 carry a tissue confound.** GSE303823's DLB/PDD donors contain striatal-like nuclei; its AD and control donors do not.
      - MSR1 holds in donors with little striatal content.
      - HSPA1A holds in direction, but C04 and C06's fold changes are probably inflated.
      - B5 is adding a striatal-content sensitivity analysis (S6).
    - **Passed on:** wording to B3; both points to BR.

27. **Mrinal asked how to present the slide.** Gave a three-minute walk-through, the caveats to say up front and likely questions, including the Chia tissue caveat.
28. **B5 version 3: S6, the Chia striatal check.** The primary count is unchanged at 10 of 45, with C03–C06 qualified. With striatal fraction as a covariate (S6a): 8 of 45 under the registry rule, 39 under the claim-level rule. On DLB/PDD donors under 20% striatal (S6b): 9 of 43 and 38. MSR1 is not explained by tissue (its effect grows). HSPA1A keeps its direction but drops about 1 log2; C04 is reproduced only without the adjustment. Sent to BR.

29. **B3: astrocyte re-test and review wording.**
    - **Astrocytes are a candidate, not a finding.** Custom: +29 points, falling to +10.9 (p 0.15) with the oligodendrocyte-share covariate and without the three whole-donor AD donors. fable5.1: +15, holding at +11.7 (p 0.016) under both. The test is called a donor-level re-estimate, not a confirmation.
    - **GSE138852 glutamatergic result.** Now excluded by a post hoc minimum-count rule (median at least 20 per unit per study). The rule changes nothing else.
    - **Slide.** The astrocyte line in version 2 was shortened to "shrinks under checks", and the review status was updated; the slide was re-rendered and checked.
30. **RS3: section 3 updated with the B1 review.**
    - **Design-fixed null.** AD vs control is beyond the null only in ALL custom, where it cannot be separated from age or the PMI split. Sex segregates neighbourhoods in ALL custom.
    - **PMI in ALL.** Under the agreed rule (p and q < 0.05), PMI in ALL is now "no detectable effect": q = 0.055 in both objects. I confirmed the rule stays.
    - **For B1.** Told the file-naming convention for its corrected design-fixed tables, so the section takes them without changes.

31. **Second full report render** (BR). `report.html` is 3.5 MB and `report.pdf` 54 pages, with every check passed. It includes B3 version 2 with the astrocyte re-test, B5 version 3 with S6, and section 3 with the B1 review.
    - **Summary matrix.** B3's custom-only "matters" verdicts are shown as "candidate". B5 is "not assessable" wherever a flag splits a study. B1 uses the design-fixed verdicts.
    - **Corrections from the tables.**
      - GSE327289 has 7 control donors, 5 of them with a library in the tauopathy batch. My "5 of 12" counted donor-batch pairs.
      - The design-fixed condition test exceeds its null in 2 of 5 objects.
      - Astrocyte leave-one-study-out gives p ≤ 0.044 across both teams.
      - XIST is measured in GSE243292.
    - **Units.** Most of B3's version 2 tables are in natural-log units without a label. The report converts them and checks the convention at every build.

32. **B4 stuck on its own shell.** A log-append heredoc whose `EOF` never matched left `cat` waiting for input for 10 minutes. Interrupted and resumed; told to avoid long heredocs and to write `report.md` as soon as first verdicts exist. B2 was only sleeping while its NEMO jobs ran.
33. **B1 version 2, after review.**
    - **Shared files:** `donor_flags.tsv` and `library_flags.tsv` gained columns; nothing existing changed. `README.md` was corrected: GSE243292 is male by XIST and chrY; it used a v2-generation kit; GSE327289's AD donors are in one batch; read condition from `donor_flags.tsv`.
    - **New tables:** design-fixed results in `design_null_r2.tsv` (the review's) and `design_null_neighbours.tsv` (B1's rerun).
    - **Condition:** beyond the null in 2 objects.
    - **AD vs control:** beyond the null in ALL custom only, not separable from age.
    - **PMI split:** beyond the null on p in both ALL objects.
    - **Sex and APOE:** no variance effect anywhere. APOE ε4 segregates neighbourhoods but cannot be told apart from disease. Sex in ALL custom is unresolved.
    - **Neighbour rule:** B1 now counts a neighbour result only when both statistics exceed the null.
    - **Astrocytes:** a weak, unreplicated candidate.
    - **New post hoc AD candidate:** Lamp5 interneurons in ALL custom, +3.9 points of inhibitory neurons, p 0.0006, positive in all five studies, found among about 340 tests. Cluster 4's association is a library-quality effect.
    - **Sent to:** RS3 (section 3), BS1 (follow-up review), BR, and B3 (Lamp5 as a donor-level re-estimate, Addendum B, labelled post hoc).

34. **Third report render** (BR): built with B1 version 2 and RS3's section 3. All checks pass.
    - **Summary.** Its B1 bullet reads B1 version 2's tables directly. Lamp5 is labelled post hoc: 349 donor-level cluster tests.
    - **Open items.** B1's `clusters_defined_by_metadata.tsv` still lists cluster 4 as PMI-defined, and B1's figures are still version 1's. Both are noted for RS3 and the B1 follow-up review.

35. **Reviewer's follow-up on B1 version 2: sound, with two corrections.**
    - **Neighbour rule.** B1 counted a neighbour result only when both statistics exceeded the null, a rule chosen after the results. It is valid but conservative. The reviewer recommends twice the smaller p, which reverses two readings:
      - AD vs Control in neighbourhoods exceeds the null in custom excGSE263468 and custom ALL, not ClawBio.
      - Sex in custom ALL exceeds the null (p 0.004), as a local neighbourhood signal.
    - **Lamp5.** Selection-adjusted p is about 0.02 within custom ALL and about 0.1 across objects. The effect is weakest in GSE263468, which holds most of the data. Relative sparing amid Sst and Vip loss is as likely as a gain.
    - **PMI.** The reviewer accepts B1's point that PMI is not on the disease axis.
    - **GSE327289.** The reviewer corrected its own control count to 7; no numbers change.
    - **Sent on.** B1 to adopt the combined p and add the Lamp5 qualifications. B3 to use them in the Lamp5 addendum.

36. **B1 version 3:** both corrections from the follow-up made; no open disagreement with the reviewer.
    - **Neighbour tests:** the primary result is now twice the smaller p, with `p_combined` and `q_combined` added. 12 of 30 tests exceed the null.
    - **AD vs control:** the neighbourhood signal is in both custom objects, so custom's lighter integration keeps a small AD signal.
    - **Sex in custom ALL:** a local neighbourhood signal.
    - **Lamp5:** now a credible candidate, with the reviewer's qualifications.
    - **Cluster 4:** marked a two-donor QC artefact in a new column.
    - Sent to RS3 for section 3.

37. **Report: build interim results now.** BR made the summary changes for B1 version 3 and was told to render. RS4's script failed on an empty B4 table; it was told to guard on `included("B4")` and to build section 4 from B4's interim results. B2 was asked for an interim `report.md` with its finished tables copied locally.
38. **B4 interim (about 14:40 UTC, excGSE263468 pool).** The custom object has 51–61 of 100 matched subsets per half; the fable5.1 sex check is final.
    - **Sex** holds in both teams' objects and both arms; this is the firmest result.
    - **Age < 72 y** "changes" on AMI in arm H only (interim, p 0.019). It is confounded with tauopathy subtype in GSE327289; arm U holds.
    - **Per-cluster flag losses** are at about chance level. The exception is Sst interneurons merging in the female half, custom only.
    - **Not separable from study:** chemistry, region, sort and the study leave-outs, in this pool.
    - **Harmony:** it partly removes AD structure in GSE327289, so for age and APOE arm U is the one to read.
    - **Still running:** the ALL pool (50 subsets per half, decided in advance) and the ceiling; about 17:30 UTC.
    - **B1's `work/`:** B4 no longer needs it.
    - **Review:** independent reviewer BS4 (`ses_e2aa80c12ffeX4uWykMjgqPVKT`) started on B4.

39. **Fourth report render** (BR): with B1 version 3; 55 pages; every check passes. The report now accepts interim analyses: an `interim` flag sits in `analyses.json`, interim cells in the matrix are marked "i", and pools still running show "awaiting result". Section 4 is waiting on RS4's guard fix.

40. **B3 Addendum B (Lamp5): not a gain, and not a finding.**
    - **Against references outside GABAergic neurons:** Lamp5 is flat (−0.42 to +0.06 log2) and Sst falls, so the data favour relative sparing.
    - **Within GABAergic neurons:** the shift depends on the labels: +3.8, +2.3, +2.7 and +0.3 points across four labellings of largely the same nuclei.
    - **Selection:** p after selection is about 0.35.
    - **Corrections to B1:** GSE263468's 65% share of the nuclei counts its NeuN+ libraries; B1's GSE263468-only +2.3 was not reproduced.
    - **Sent on:** to BR and RS3.

41. **Fifth report render** (BR, 57 pages). Lamp5 now reads "not supported as a gain; relative sparing at most, label-dependent" in the summary and synthesis, with a new Table 5.6. The selection-adjusted p is 0.33 (unrounded). All checks pass.

42. **B2 interim.** excGSE263468 is final; ALL is final for 8 of 11 classes (glutamatergic, oligodendrocyte and OPC pending, job 63973893).
    - **Sex:** does not matter detectably in any class.
    - **Age:** testable only inside GSE327289, where it does not matter detectably.
    - **APOE4 and PMI:** not assessable in excGSE263468. Chemistry, region and sort are not separable there; in ALL, a paired within-donor test inside GSE263468 shows none matters so far.
    - **Chemistry:** 174 interaction genes in GABAergic neurons (null 110), and 518 in glutamatergic (null 9, pending).
    - **"Matters":**
      - Microglia without GSE327289: 11 genes against a pseudo-study null of 1, including C3, SPP1, NRP1 and TNS3 weaker there and LYVE1 stronger.
      - Inhibitory neurons without GSE263468: provisional and uncalibratable.
    - **GSE327289:** restricted to its shared batch. Endothelial AD genes fell from 624 to 201.
    - **Post hoc:** the pseudo-study null was added after the first results.
    - **Next steps:** RS6 is to build section 6 as interim. Independent reviewer BS2 (`ses_e2aa0278bffeb8PKnBvi77K502`) started.

43. **Sixth report render** (BR): B4 included as interim, 64 pages. The summary matrix has a "B4, interim" column, and age in excGSE263468 is "matters †" (Harmony only; holds without integration; confounded with tauopathy subtype). To stay under the push size limit, PNGs now use a 256-colour palette (HTML 4.7 → 1.9 MB), and the PDF uses PNGs for large SVGs (3.5 MB). B2 goes in when RS6 is ready.

44. **Seventh report render, the first with all five analyses** (BR): `report.html` 2.3 MB and `report.pdf` 77 pages / 4.1 MB. Every check passed (732 plotted values match their source tables). B2 and B4 are in as interim; both of B2's "matters" verdicts carry a †. The B2 and B4 summary lines are generated from their verdicts and will be rewritten by hand when the final results land.

45. **Review of B4 (BS4): sound with corrections. Every "holds" stands.**
    - **Age < 72 y.** The "changes" verdict is not a result: at these subset counts its label flips with the number of subsets, and six reruns put the half at the 2nd–46th percentile.
    - **What AMI can show.** AMI is dominated by seed noise and cannot see one population merging; kNN is the informative measure. "Holds" means no detectable change in the overall partition or neighbourhoods.
    - **Random subsets.** They match donors, not nuclei; the age ≥ 72 y kNN borderline is a cell-number effect.
    - **Arm U.** Reading arm U for age and APOE has no basis. B4's GSE327289 batch facts are wrong: the "12 controls" are 12 libraries from 7 donors, and AD and control share a batch.
    - **Arm U per-cluster losses.** Above chance (10 against about 3.9).
    - **Suspected.** ALL library flags will "change" by construction.
    - **Actions.** B4 to fix in `methods.md` how ALL library flags are judged before reading them, then apply the corrections. RS4 and BR to carry the review now; age is shown as "no detectable effect †".

46. **Review of B2 (BS2): sound with corrections, three of them major.** The core design is correct, and the microglia result reproduces exactly.
    - **Microglia without GSE327289.** This compares perivascular macrophages (GSE327289) with microglia. Ten of the 11 genes have the opposite sign, not a weaker effect, and the result is fragile in excGSE263468.
    - **Chemistry in ALL.** The 174 and 518 genes come from Drop-seq against 10x v2 in 8 donors. They correlate 0.90–0.92 with a pure technology contrast, so they are not AD biology.
    - **GABAergic neurons without GSE263468.** "Not assessable": random pseudo-studies meet the study rule 17–45% of the time.
    - **Replication r.** It mostly measures data share.
    - **Nominal interaction FDR.** Optimistic.
    - **Single-study support.** The endothelial, pericyte, fibroblast and T-cell AD genes rest mostly on one sorted study.
    - **So no B2 "matters" verdict stands.** Sent to B2 to correct, and to RS6 and BR to carry. BR is to make "no flag robustly changes a finding; every 'matters' traces to study, technology or cell type" the synthesis lead, if the tables bear it out.

47. **B2 version 2, final**: all jobs done; review applied; no disagreement.
    - **Microglia:** GSE327289 taken out of the class; its perivascular macrophages are analysed separately (6 AD genes). No microglia study row matters.
    - **GABAergic without GSE263468:** not assessable.
    - **Not separable:** chemistry in ALL (Drop-seq against 10x v2), and now region in ALL as well (paired controls' frontal units hold less Drop-seq material).
    - **Endothelial, pericyte and fibroblast cells without GSE327289:** not assessable.
    - **OPC without GSE138852:** matters under the new rule, but that is chance level (1 such call against about 1.5 expected).
    - **Sex, APOE ε4, age, PMI and sort:** no detectable effect where testable.
    - **New rules:** replication is now half against half; study rows are judged by the interaction against pseudo-studies (post hoc); SAM-style FDR; expected chance calls stated per pool.
    - **Next:** RS6 to adapt to the renamed columns; BS2 follow-up check; B3 to note that GSE327289's "microglia" are perivascular macrophages.

48. **Third simultaneous stall.** At Mrinal's request, B4, BR, BS2 and RS6 were interrupted and resumed with their queues restated. Each had a reply with no content pending for 1–4 minutes. The idle agents had simply finished. BR was told to render now with what is staged, and again when RS6 has adapted section 6 to B2's final tables.

49. **BS2 follow-up: B2 version 2 is sound.**
    - **Scope:** every finding addressed; no verdict changes.
    - **Small fixes sent to B2:**
      - The perivascular macrophages' 6 genes are a borderline, limma-only signal (all at FDR ≈ 0.048, none in edgeR, none after adjusting for residual microglia).
      - Cap SAM FDR at 1.
      - Chance calls for study rows are 0.9 and 1.2.
      - OPC without GSE138852 is driven by one library.
    - **RS6** is to carry these.
50. **Eighth report render** (BR, 15:20 UTC, 81 pages).
    - **Contents:** the B4 review, the B2 review against the pinned interim tables, and B3's perivascular-macrophage sentence. Every check passes.
    - **Synthesis lead:** no metadata flag robustly changes a finding. The 3 "matters" cells were withdrawn on review.
    - **Problem:** RS6 ran its unfinished script in the shared build folder, so it was told to use test mode until hand-back.

51. **B2 version 2.1, final**: the follow-up's four small fixes applied; no verdict changes.
    - **Section 6.** RS6 rebuilt it from the final tables. Chemistry and region in ALL are not separable (technical confound); OPC without GSE138852 is at chance level. BR was told to remove the pin, run the full build, render, and write B2's summary line by hand.
52. **Mrinal: finish quickly, then remake the one slide with the new results, as graphical as possible and with maximal coverage.**
    - **Build.** New script `analyses/slides/build_findings_final.js`, run on snapshots made by `snapshot_final.sh` into `inputs_final/` (with md5s).
    - **Layout.** Five panels, one chart per analysis:
      - B1: variance by covariate.
      - B4: kNN-preservation percentile per half.
      - B3: GABA and microglia effects.
      - B2: AD genes per cell type, log scale.
      - B5: claims by study.
    - **Matrix.** Flag × analysis × pool, read from the report's summary verdicts, with reviewer marks.
    - **Notes box.** Candidates and caveats.
    - **Status.** Draft rendered and checked; the final waits for BR's B2-final verdicts and B4's corrected and ALL results (about 17:30 UTC).

53. **B4: review applied; excGSE263468 final at 100 subsets.**
    - **Verdicts.** Every testable half holds in arm H, now the only primary arm. Age < 72 y is not a result: it holds in H at p 0.040, but its Clopper–Pearson interval straddles the cut-off. Age ≥ 72 is a cell-number effect after the post hoc adjustment.
    - **Seed ceiling.** AMI 0.886.
    - **Not-separable halves.** Their neighbourhood loss comes mostly from a larger HVG source set.
    - **ALL library flags.** How they are judged was fixed in `methods.md` §1.8 before any ALL result was read. The new null is stratified by library type, and sort is judged within neurons.
    - **Timing.** ALL is expected around 16:40–17:00 UTC.
    - **Not started.** Nuclei-matched subsets (about 2 hours of work); they remain a stated limitation.
    - **B1's `work/`.** No longer needed by any agent.
    - **Next.** RS4 updates section 4 from the final excGSE263468 tables; B4 watches ALL, aggregates, and hands back.

54. **Ninth report render** (BR, 16:09 UTC, 86 pages).
    - **B2:** final (version 2.1). Its summary line is written by hand from the final values.
    - **B4:** the excGSE263468 rows come from B4 version 2.
    - **Synthesis lead:** no metadata flag robustly changes a finding. B2's single "matters" study calls occur at the rate chance gives.
    - **Checks:** all pass; 680 plotted values match their sources.
55. **Final slide delivered:** `analyses/slides/trackB_findings_final.pptx` and `.pdf`, built from the 16:10 UTC snapshot in `inputs_final/` (`SOURCES.md`, `MD5SUMS.txt`). All verdicts are final except B4's ALL pool, shown as "…" until it finishes. To refresh, rerun `snapshot_final.sh` and the build.

56. **Tenth report render** (BR, 16:14 UTC, 86 pages): section 4 is RS4's version based on B4's final excGSE263468 tables. All checks pass. No verdict changed. Only B4's ALL pool is still to come.

57. **B4 version 3, final: ALL pool done (16:35 UTC).**
    - **Donor-level flags:** sex, APOE ε4, age and PMI hold in ALL as well.
    - **Library halves:** judged by the rule fixed in advance (a null stratified by library type). Two change, both labelled unresolved at 50 subsets:
      - chemistry "other" (Drop-seq/v2): technical;
      - region "other": biological. Region-specific IT clusters are lost; this matches B1.
    - **Sort:** holds within neurons.
    - **Not done:** nuclei-matched subsets.
    - **Follow-ups:** RS4 brought section 4 up to date. BS4's follow-up review of version 3 has started.
58. **Final slide** (`analyses/slides/trackB_findings_final.pptx`/`.pdf`, snapshot 17:02 UTC): every analysis is final and the matrix complete. The B4 panel shows both pools; ALL chemistry and region read "yes †". The matrix key lists only the codes in use. BR is running the final report build.

59. **Final report build** (BR, 17:04 UTC): `report.html` 2.6 MB, `report.pdf` 92 pages, 4.6 MB.
    - **Status:** all five analyses are in their final versions; every check passes (680 plotted values match).
    - **Synthesis lead:** "No metadata flag robustly changes an AD finding". It explains the two B4 "matters †" cells (region: region-specific neurons; chemistry: technology) and the chance-level B2 study calls.
    - **Slide check:** the snapshot used for the slide matches the final verdict files and review notes exactly.
    - **Still open:** two wording leftovers, sent back to BR.

60. **Last report render** (17:06 UTC): two wording leftovers fixed; verdicts and synthesis unchanged; all checks pass. Still waiting for BS4's follow-up on B4 version 3.

61. **BS4 follow-up on B4 version 3: sound, with small corrections.**
    - **New check.** A small NEMO job matched study shares for the two ALL "changes" halves. Both stay below all 50 draws, so library size does not explain them.
    - **Wording corrections:**
      - Region's kNN shortfall does not disappear after adjustment; the post hoc adjustment applies only to donor-level halves.
      - The T-cell loss is a study-weighting artefact.
      - Region "changes" follows from area-specific neurons.
      - Chemistry is technical but not separated from the donor set; the Chandelier loss depends on the seed.
      - Age ≥ 72 is "partly cell number".
      - With fewer than 146 draws a half can only be "holds" or "unresolved".
    - **Next.** Sent to B4 (wording) and RS4 (section 4); then a last BR render.
    - **Slide.** The headline and matrix need no change.

## Agents

| Agent | Session | Task | Local folder |
|---|---|---|---|
| B1 | `ses_e2b428a17ffeC8KKjgolPIO0h4` | Which metadata structures the embeddings and clusters; inventory and donor flags | `analyses/metadata_structure/` |
| B2 | `ses_e2b4246c5ffeY6MLMLYv9urbTk` | Sensitivity of differential expression | `analyses/metadata_sensitivity_de/` |
| B3 | `ses_e2b4218cbffeJYv2Gd7gMxGD2i` | Sensitivity of composition | `analyses/metadata_sensitivity_composition/` |
| B4 | `ses_e2b377c25ffeiJaJBk3QSq3XDf` | Sensitivity of the embedding and clustering | `analyses/metadata_sensitivity_clustering/` |
| B5 | `ses_e2b373f7cffecM5ZPvEq0IbbAi` | Sensitivity of the 59 published claims | `analyses/metadata_sensitivity_claims/` |
| BR | `ses_e2af83c6effeUa4WnCvTOCILUX` | The analysis report: figures, graphs, tables | `analyses/report/` |
| BS4 | `ses_e2aa80c12ffeX4uWykMjgqPVKT` | Independent statistical review of B4 | `analyses/review/` |
| BS2 | `ses_e2aa0278bffeb8PKnBvi77K502` | Independent statistical review of B2 | `analyses/review/` |
| BS | `ses_e2af287dfffe06ABumOZGAlfWL` | Independent statistical review of each analysis | `analyses/review/` |
| F1, F2 | `ses_e2b4313f3ffe4FFD0IP92OTS21`, `ses_e2b42d03dffebvFCHKtD00QZ7Q` | Track A; stopped at Mrinal's request | `analyses/concordance_existing_labels/`, `analyses/neun_sort_existing_labels/` |

On NEMO every Track B agent writes under `results/sort_audit/analyses/<folder>/`.

## Still to come

- A statistician's review of B2 to B5 by an agent that wrote none of them, once their methods are fixed.
- The Track B steps that ran on NEMO turned into one Snakemake workflow, with the documentation a newcomer needs, once the methods settle.
- A push of Track B to GitHub from its own worktree and branch, never from the shared clone.
