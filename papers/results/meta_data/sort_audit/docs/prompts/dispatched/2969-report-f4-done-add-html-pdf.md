---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2969
dispatched: 2026-11-13T13:12Z
agent: general
description: Report: F4 done; add HTML+PDF
background: True
follow_up_to: ses_e2af93b1effeDCxIRW8oeV9qOo
---
Two updates; carry on with what you are doing.

## 1. F4 has finished: the cell-by-cell mapping (section 3)

Its tables are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/concordance/`. Read `REPORT.md` there in full; F4's hand-back is the newest file containing `f4` or `mapping-and-jaccard` in `docs/handbacks/`.
- `cell_mapping_summary.tsv`
- `transitions_author_label.tsv` and `transitions_labelling_to_author.tsv`: every value, both directions
- `per_class_jaccard_vs_authors.tsv`: both intervals and the 0.75 verdict
- `summary_metrics_vs_authors.tsv`: pooled Jaccard, kappa, ARI, AMI
- `cell_mapping_README.md` and `actions_reasons_log.txt`

The mapping itself (`cell_mapping.tsv.gz`, 29 MB) is on NEMO only, in `results/sort_audit/fasttrack/concordance/`. If a figure needs it (the GSE263468 alluvial plot, for example), aggregate it on NEMO and copy back only the small table.

Points from F4 the report must carry:
- The primary comparison is the teams' labels, with ours (Azimuth, F2) secondary and the only blind ones.
- The curated team labels reach 0.93 to 0.999 against the authors.
- Azimuth is close to the curated teams on placed cells but leaves about one cell in five unplaced (0.80 on all cells in GSE263468).
- Per-cell MapMyCells drops on Drop-seq.
- Four disagreements need explaining:
  - GSE303823's striatal medium spiny neurons;
  - GSE327289's perivascular macrophages becoming microglia (a vocabulary limit; 7,063 cells reported separately);
  - GSE263468's vascular classes (small n and probable gene-gap artefacts, not contamination);
  - GSE284141's fibroblasts going to mural.
- The leave-one-donor-out interval uses the skill's adjusted degrees of freedom, a departure from the plan that F4 states.
- GSE287652 cannot be compared with its authors (cluster numbers only), and there is no subtype Jaccard across taxonomies.

## 2. New requirement: HTML and PDF versions

Mrinal wants an HTML version and a PDF version of the full report, with every figure, table and relevant piece of information embedded. Add these to `report/`:

- **`REPORT.html`**: one self-contained file that opens correctly when emailed on its own, with no other files and no network.
  - All CSS inline.
  - Every figure embedded as a base64 `data:` URI. Use the 300 dpi PNG; inline SVG is fine if you prefer it.
  - Every table as a real HTML table.
  - Captions numbered, with a clickable table of contents.
  - An appendix with the key result tables in full (or their relevant rows): F5's `headline_paired_subclass.tsv`, F4's per-class Jaccard and summary metrics, and F3's, F6's and F8's tables when they land.
  - Provenance: which file each number comes from, NEMO job IDs, the date built, and the git commit of the package if available.
- **`REPORT.pdf`**: made from that same HTML, so the two never differ.
  - A4, with page breaks before main sections.
  - Figures and their captions never split across pages; table header rows repeat on each page.
  - Page numbers if you can manage them (`@page` margin boxes work in recent Chromium).
- **`report/build_report.py`**: one script that rebuilds both from `REPORT.md` and `figures/`. Document it in `report/README.md`.

**Tools on this Mac** (already checked; there is no pandoc, LaTeX, Chrome app, the gstack `make-pdf` tool, or pango for weasyprint):
- **HTML:** `uv run --with markdown --with pygments python report/build_report.py` (or `markdown-it-py`; use the `tables`, `toc`, `attr_list` and `fenced_code` extensions).
- **PDF:** the headless Chromium that Playwright left in the cache. I tested it with a data-URI image and a table, and it works:
  ```
  "$HOME/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=report/REPORT.pdf file:///absolute/path/report/REPORT.html
  ```
- Do not install anything system-wide with brew.

**Verify before you say they are done:**
- Count the `<img>` tags and data URIs in the HTML against the files in `figures/`.
- Open the PDF with the Read tool and look at the pages: every figure present and legible, no table cut off at the right margin. Wide tables may need a smaller font or landscape pages.
- Report the page count and the file sizes. If the HTML goes over about 30 MB, downsample the PNGs for embedding only (to about 200 dpi at display width), and say so.

**When to build:**
- Build both as soon as sections 2, 3 and 5 are written, with the pending placeholders visible, so Mrinal has a first version quickly.
- Rebuild after each later analysis lands.
- Your final message should give the paths of all three report files (`REPORT.md`, `REPORT.html`, `REPORT.pdf`).
