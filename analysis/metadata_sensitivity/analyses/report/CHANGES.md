# Report changes

One entry per build that brought something in. Times UTC, 2026-11-13.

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
