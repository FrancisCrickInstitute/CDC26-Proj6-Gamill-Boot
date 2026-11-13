# Track B report: how it is built

`report.md`, `report.html` and `report.pdf` are generated. Do not edit them; edit `src/report_template.md` (prose, with placeholders) or the scripts.

**Build (one command):** `scripts/build_report.sh`. It regenerates every figure (`figures/`, PNG for the HTML, SVG for the PDF) and table (`tables/`) from the analyses' tables, assembles `report.md`, renders both files and checks them (`build/checks.json`, page images in `build/check_pages/`). It creates the Python environment `.venv/` from `scripts/requirements.txt` with `uv` if it is missing. No network is used except by `scripts/fetch_nemo_provenance.sh`, run by hand, which `stat`s the pooled objects on NEMO.

**Test on synthetic data:** `scripts/build_report.sh --test` runs the section scripts on `scripts/test_data/` and writes only under `build/test_out/`; every test figure carries a SYNTHETIC watermark. `assemble.py` and `render.py` refuse to run in test mode.

**How a number reaches the report.** Section scripts write values (`build/values/<section>.json`), figure and table blocks (`build/fragments/`), the sources of each (`build/sources/`) and a verdict file per analysis for the summary matrix (`build/verdicts/`). `assemble.py` fills the template's placeholders (`{{v:...}}`, `{{fig:...}}`, `{{tab:...}}`, `{{insert:...}}`, `{{if:KEY}}...{{endif:KEY}}`) and fails on any it cannot fill.

**Which analyses are in, and which version:** `scripts/analyses.json` (`included`, and `tables` when the version read is not the analysis's current `tables/`). Figure and table numbers: `NUMBERING` in `scripts/rcommon.py`, by section, so adding a figure never renumbers another section. Colours: `scripts/rstyle.py`. Reviewer qualifications shown in the summary: `scripts/review_notes.tsv` (text only, each with its source).

| Script | Section | Owner |
|---|---|---|
| `s1_design.py` | 1, data and design | report agent |
| `s3_structure.py` | 3, B1 | section agent RS3 |
| `s4_clustering.py` | 4, B4 | section agent RS4 |
| `s5_composition.py` | 5, B3 | report agent |
| `s6_de.py` | 6, B2 | section agent RS6 |
| `s7_claims.py` | 7, B5 | report agent |
| `s0_summary.py`, `provenance.py`, `appendix.py`, `assemble.py`, `render.py`, `check_outputs.py`, `pending.py` | summary, appendix, build | report agent |
