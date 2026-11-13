# Report changes

One entry per build that brought something in. Times UTC, 2026-11-13.

Times from 15:17 on are file times of the build. Earlier headers were estimated when written and some are out of order; the order of the entries (newest first) is right.

## 17:06: two one-line fixes

- **Built:** `report.html` (2.6 MB), `report.pdf` (92 pages, 4.6 MB); all checks passed (as at 17:04; 680 plotted values against their sources). No section script failed.
- Section 4: "The answer so far." renamed "The answer." (`s4_clustering.py`, with RS4's agreement).
- Figure 0.1: "awaiting result" appears in the legend only when a cell uses it.

## 17:04: final build, all five analyses final

- **Built:** `report.html` (2.6 MB), `report.pdf` (92 pages, 4.6 MB, under the 5 MB push limit); all checks passed (HTML alone and offline, 22 of 22 figures loaded, no external reference; PDF every caption, numbering, contents, no margin overflow, no blank figure page; 680 plotted values against their sources). No section script failed.
- **B4** final (version 3, 16:35 UTC), `interim: false`; section 4 is RS4's (script finished 17:01). Matrix: B4 ALL chemistry and region "matters †" (`review_notes.tsv`: technical; biological, region-specific neuron populations as B1 found; both unresolved by the interval rule).
- **Summary:** B4 line hand-written, values read by `s0_summary.py` from B4's `headline.tsv`, `headline_libmatch.tsv` and `cluster_recovery_libmatch.tsv`. Opening note now "Final", with each analysis's version (`analyses.json`, key `version`); "provisional", "so far" and "still to come" removed.
- **Synthesis lead:** "No metadata flag robustly changes an AD finding", with B4's two library halves in ALL explained (region: region-specific neurons, expected biology, matching B1; chemistry: technology) and B2's chance-level study calls; B4 synthesis line and "which metadata matters" updated for B4 and B2.
- **Limitations:** a "Not done" list per analysis, from each report; B4's ALL pool noted as not reviewed.
- 16:59: a build during RS4's last edit failed in section 4 (concurrent write); superseded by this one.

## 16:14: B4 excGSE263468 final (version 2)

- **Built:** `report.html` (2.3 MB), `report.pdf` (86 pages, 4.3 MB); all checks passed (HTML alone and offline, 22 of 22 figures loaded, no external reference; PDF every caption, numbering, contents, no margin overflow, no blank figure page; 680 plotted values against their sources).
- **B4:** note "excGSE263468 final (version 2, 16:10 UTC); ALL pending"; still interim. Section 4 is RS4's, updated to B4's version 2. Verdicts unchanged from 16:09: excGSE263468 no detectable effect of sex, APOE4, age and PMI; chemistry, region, sort and study not separable; ALL awaiting. Synthesis lead unchanged.

## 16:09: B2 final (version 2.1)

- **Built:** `report.html` (2.3 MB), `report.pdf` (86 pages, 4.3 MB); all checks passed (HTML alone and offline, 22 of 22 figures loaded, no external reference; PDF every caption, numbering, contents, no margin overflow, no blank figure page; 680 plotted values against their sources, every plotted row).
- **B2:** pin removed, `interim: false`, note "final, version 2.1"; section 6 is RS6's, from the final tables. `check_s6` compares Figure 6.3 with `r_AB` (`s[r.quantity]`) and checks its row labels; `NUMBERING` descriptions of `de-headline` and `de-replication` updated.
- **Review notes:** the three interim B2 lines removed; one line for study in both pools ("OPC without GSE138852: chance level, carried by one control library", from B2's verdict-table note). B2's interim review text removed from `summary_notes.tsv`.
- **Summary:** B2's line hand-written, every value read by `s0_summary.py` from B2's `verdicts_<pool>.tsv` and `full_de_<pool>.tsv`. The tables list five cell types whose AD genes rest mostly on GSE327289 (endothelial cells, pericytes, T cells, fibroblasts, smooth muscle cells; 54–100% of counts), not three.
- **Synthesis:** lead counts B2's two chance-level study cells; a B2 line; interim count generated ("B4 on interim results"); limitations: B2's corrections applied, and its post hoc pseudo-study null and macrophage class listed.
- **B4 version 2 picked up:** B4 wrote its version 2 (excGSE263468 complete, after review) into `tables/` at about 16:06; B4 is not pinned, so section 4 and the matrix read it. Age in excGSE263468 is "no detectable effect" from B4's own table (Harmony: holds, unresolved; without integration: changes by the rule, which B4 calls not a result); its † note rewritten to match. B4 stays interim (ALL running).

## 15:20: GSE327289's "microglia" as perivascular macrophages (section 5)

- **Built:** `report.html` (2.3 MB), `report.pdf` (81 pages, 4.2 MB); all checks passed (HTML alone and offline, 22 of 22 figures loaded, no external reference; PDF every caption, numbering, contents, no margin overflow, no blank figure page; 732 plotted values against their sources). B2 still read from its pinned interim tables.
- **Section 5:** one sentence beside the GSE327289 microglia/astrocyte result: its "microglia" are plausibly perivascular macrophages, so the opposite effect may reflect which cells are counted; still not separable from study. Cites B2's review and B3's `report.md` (section 2.1 and "In short"). "All three labellings" is checked in B3's `label_to_class.tsv`; the authors' "PVM" count and the marker range are stated only in prose, so `s5_composition.py` reads them from B3's report and B2's review and uses them only if the two agree (otherwise number-free wording and a WARN in the build log).
- **After the build:** at 15:55 an in-progress run of RS6's `s6_de.py` (adapting to B2's final tables) rewrote section 6's files in `build/`. The rendered files above are from 15:20 and unaffected; nothing is assembled again until RS6 hands back.

## 15:17: B4 and B2 reviews in (interim analyses)

- **Built:** `report.html` (2.3 MB), `report.pdf` (81 pages); all checks passed (HTML alone and offline, 22 of 22 figures loaded, no external reference; PDF every caption, numbering, contents, no margin overflow, no blank figure page; 732 plotted values against their sources).
- **B2** pinned to the interim tables the review addressed (`superseded/v1_interim_1450/tables`); section 6 is RS6's with the review. B2's verdicts as RS6 now gives them: both study leave-outs "no detectable effect" (†/§), ALL chemistry "not assessable" (‡ technology). The three B2 notes in `review_notes.tsv` replaced with the agreed wording; no B2 override held.
- **B4:** age in excGSE263468 now "no detectable effect" from RS4's own verdicts; the report's override removed, a short † note kept (no doubled text). Overrides now apply only when they differ from the analysis's verdict.
- **Synthesis lead** generated from the matrix: across the analyses in, no flag robustly changes a finding; it counts the cells withdrawn on review and states the power limit, B1's library-design structure, and what is still running. It would list any unqualified "matters" instead.
- B2 and B4 summary lines carry their reviews (`scripts/summary_notes.tsv`); limitations list all five reviews.

## 15:05: B2 in, interim; first render with all five analyses

- **Built:** `report.html` (2.3 MB), `report.pdf` (77 pages); all checks passed, 732 plotted values compared with their source tables (B3, B5 and RS6's B2 check).
- **B2** set to included and interim ("interim, 14:50 UTC; ALL glutamatergic, oligodendrocyte and OPC pending"); section 6 is RS6's; Table A.4 (B2's full table) added to the appendix.
- **Summary matrix:** both B2 "matters" verdicts (study left out) marked † with their caveats: microglia without GSE327289 (confounded with that study's sorted, vascular-selected material and batch restriction); GABAergic neurons without GSE263468 (cannot be calibrated). The generated B2 bullet carries the same caveats and notes the cell types still running.

## 14:50: B4 in, interim

- **Built:** `report.html` (1.9 MB), `report.pdf` (64 pages); all checks passed.
- **B4** set to included and interim ("interim, 14:40 UTC hand-back"); section 4 is RS4's. Summary matrix: B4 column labelled interim with an "i" in each cell, ALL cells "awaiting result"; age in excGSE263468 "matters" under the pre-registered rule, marked † with B4's own caveat (interim, Harmony only; holds without integration; confounded with tauopathy subtype in GSE327289). The † legend now covers caveats from the analysis itself as well as from the review. A generated summary bullet for B4 (and for B2 when it is in).
- **Size:** PNGs are now palette-quantised (HTML from 4.7 MB to 1.9 MB) and figures whose SVG exceeds 600 kB use the PNG in the PDF (PDF from 5.0 MB to 3.5 MB), keeping both under the 5 MB limit of the GitHub push.

## 15:10: B3's Lamp5 addendum

- **Built:** `report.html`, `report.pdf` (57 pages); all checks passed.
- **Section 5:** new addendum and table (`comp-lamp5`) from B3's `lamp5_full.tsv`: Lamp5 within GABAergic neurons per labelling, Lamp5 and Sst against references outside GABAergic neurons; after-selection p computed from B1's count of design-fixed AD tests in ALL custom; flags' detectable size parsed from B3's `md_lamp5_flags.md`.
- **Summary and synthesis:** Lamp5 changed from "credible candidate" to "not supported as a gain; relative sparing at most, and label-dependent".
- **Tables against the message:** after selection 0.33 (0.010 × 35; the message's 0.35 rounds p first); the categorical flags' detectable change is 9 to 15 points in `md_lamp5_flags.md` (8 to 15 in the message). GSE263468's unsorted share (28%) is in B3's report text but not parsed into the report; the correction to B1 is stated without the number.

## 15:00: B1 version 3 rendered; interim support for B4 and B2

- **Built:** `report.html` (3.5 MB), `report.pdf` (55 pages); all checks passed. Section 3 is RS3's for B1 version 3; the summary's B1 bullet is computed from B1 version 3's tables (design-fixed variance and combined neighbour tests, Lamp5 with Bonferroni over the AD tests of its object and of all five objects). Sex is now "no variance, but a local neighbourhood signal in ALL custom"; AD shows in neighbourhoods with custom's integration only.
- **Interim analyses:** `analyses.json` has an `interim` flag. An interim analysis is marked "interim" in the status table, the status box and the summary matrix (column label and an "i" in each cell), and a pool it has not finished shows as "awaiting result". Section 2's method line and the synthesis switch automatically when B4 or B2 comes in (`{{if:KEY}}` / `{{ifnot:KEY}}` in the template).
- RS4's script still fails while B4 is not included (`EmptyDataError`); the build keeps section 4 as the placeholder.

## 14:45: B1 version 2 (summary, section 1, synthesis); section 3 by RS3

- **Built:** `report.html` (3.5 MB), `report.pdf` (54 pages); all checks passed.
- **Summary B1 bullet** now computed from B1 version 2's own tables (`covariate_tests_design_fixed.tsv`, `cluster_ad_design_check_ALL_custom.tsv`, `cluster_donor_level_tests_all.tsv`): AD beyond the design-fixed null in ALL custom only, not separable from age there; sex unresolved (one of two neighbour statistics); no metadata-defined cluster by condition, sex, APOE or age, which is what chance gives; new post hoc Lamp5 candidate with the number of tests it was singled out from; astrocyte shift weak and unreplicated.
- **Section 1:** GSE243292's kit from B1's new `barcode_whitelist` column; male by XIST and chrY; GSE327289's contrast within the AD batch or with batch in the model; note that B1 version 2 added columns and changed no existing value.
- **Synthesis, limitations, status box** updated for B1 version 2 and the follow-up review now under way.

## 14:35: B3's astrocyte re-test and minimum-count rule; section 3 with the B1 review (RS3)

- **Built** after one clean full build (RS3's latest fragments): `report.html` (3.5 MB), `report.pdf` (54 pages); all checks passed.
- **Section 5:** astrocyte addendum rewritten as a candidate, from B3's `astro_checks.tsv` (adjusted estimates, leave-one-study-out, count model) and the review's per-donor table (cross-team r); GSE138852 glutamatergic set aside for one labelling and very few nuclei, and excluded by B3's post hoc minimum-count rule (`mincount_comparison_studymin20.tsv`), which changes no other verdict; the excGSE263468 glutamatergic decrease under that rule reported, not adopted.
- **Summary:** composition bullet corrected (the GSE138852 result does not fail leave-one-donor-out; it rests on one labelling and few nuclei); astrocyte shift stated as a candidate. B1 column now from RS3's design-fixed verdicts (PMI in ALL "no detectable effect" under the p and q < 0.05 rule).
- **Disagreements, tables win:** leave-one-study-out for the astrocyte share gives p ≤ 0.044 over both teams (custom alone ≤ 0.039, as B3 states); the review's design-fixed condition test exceeds its null in 2 of 5 objects in its table (2 of 4 in the message).

## 14:17: B3 version 2, B5 version 3, B1 review folded in

- **Built:** `report.html` (3.5 MB) and `report.pdf` (55 pages). Checks passed: HTML opened alone and offline, every figure loaded, no external reference; PDF has every caption, page numbers, contents and no margin overflow; every plotted value matches its source table (composition against B3's version-2 tables, claims against B5's version-3 tables).
- **Section 5 rebuilt from B3 version 2** (`tables/corr_*`, `core_*`, `neun_paired`, `astro_*`): six-class finding with study fixed and random; within-study interaction verdicts; leave-one-donor-out table; interaction forest plots with the detectable-size band; GSE327289 on log2(microglia/astrocyte) and the paired NeuN+ test; labelling agreement; astrocyte addendum as a re-estimate, not a confirmation; review addendum (sound) and its remaining points. B3's tables give most effects in natural-log units; the report converts to log2 and checks the convention against `corr_verdicts`/`corr_interactions`.
- **Section 7 rebuilt from B5 version 3:** "cannot be answered" with B5's four reasons first; counts under both rules; one sensitivity table (S2 to S6b, Holm read from B5's report); S6 table for the Chia DLB/PDD claims; †S6 qualifier beside C03 to C06 in the grid, the claims table and the text; review addendum (sound).
- **Summary:** B1 bullet qualified (design-fixed AD test, neighbour test for sex, cluster rule under chance); composition bullet rewritten (solid for these donors, not established across studies; no flag robustly modifies it); claims bullet rewritten. Summary matrix: B3 column from version 2 (a 'matters' in one labelling, or lost on leaving one donor out, is shown as 'candidate'); B5 column 'not assessable' wherever a flag splits a study (the question cannot be answered); review notes replaced (`scripts/review_notes.tsv`).
- **Section 1:** metadata facts corrected after the B1 review, from B1's tables: GSE327289's batch entanglement, the condition field per object, GSE243292's XIST and chrY.
- **Synthesis and limitations** rewritten for the corrected analyses and the three reviews.

## 14:00: first complete render (provisional)

- **Built:** `report.md`, `report.html` (self-contained, 3.9 MB), `report.pdf` (56 pages, A4), by `scripts/build_report.sh`. Checks passed (`build/checks.json`): HTML opened alone in an empty folder with the network blocked, 16 of 16 figures loaded, no external reference; PDF has every figure and table caption, page numbers on every page, a table of contents, nothing printed into the margins; 661 plotted values match their source tables.
- **Brought in:**
  - Section 1 (data and design) from B1's published inventory and flags (`metadata_structure/tables/`, version of 13:18).
  - Section 3 from B1 (`metadata_structure/`), text and figures by the section script `scripts/s3_structure.py` (section agent RS3).
  - Section 5 from B3's first hand-back, read from `metadata_sensitivity_composition/superseded/tables/` (B3 is correcting after review), with the B3 review's caveats (`analyses/review/B3_composition_review.md`).
  - Section 7 from B5's first hand-back, read from `metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/` (B5 is correcting after review), with the B5 review's caveats.
  - Summary matrix with B1, B3 and B5 columns; B2 and B4 shown as running. Sections 4 and 6 are placeholders (`s4_clustering.py` exists and writes the placeholder while B4 is not in; `s6_de.py` not yet written).
- **Fixed before this render:** the full-data composition figure (now Figure 5.1, `fig5-1_comp-full`) plotted each of the first five classes' values twice on paired rows. Cause: the q-value join in `s5_composition.py` matched on source and class but not on B3's `variant`, so every class had two rows (sorted excluded and included), and the plot zipped twenty rows onto ten row positions. Fixed by restricting the join to the primary variant with a one-to-one check, and by a guarded per-class selector (`by_class`) used by every forest plot. The half figures and the sort-contrast figure use the same selector; their source rows were already unique, so their values were right. The claims grid now asserts one row per claim, flag and half. `check_outputs.py` compares every plotted value, and the row label it sits on, with B3's and B5's tables.
- **Disagreements between hand-backs and tables, resolved by the tables:** B5's nominal-only reproduced claims are 6, not 5 (Rodriguez-Rodriguez C03 also passes only uncorrected); the 3 adapted Farrell claims are inside B5's counts of 41 tested and 32 direction only; B1's table records one cluster defined by the PMI split (custom excGSE263468 cluster 4), although B1's summary says none is; B3's `effects.tsv` is in natural-log units (the report uses the log2 of `verdicts.tsv`); B3's "two-thirds or more" GABAergic reduction is 64% for ClawBio.
