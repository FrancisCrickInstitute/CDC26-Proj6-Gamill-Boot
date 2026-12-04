---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3858
dispatched: 2026-11-13T14:02Z
agent: general
description: Report: add F8 and F3 finals
background: True
follow_up_to: 
---
You are finishing the integrated report of a fast-track analysis for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute (single-nucleus RNA-seq of Alzheimer's brain; audit of a NeuN sort). The report is almost complete. A previous report agent wrote it, then crashed because its conversation grew past the provider's 32 MB request limit. **Keep your context small** (rules at the end).

## What exists

Everything is under `/Users/mj/Documents/Opencode/cdc26-sort-audit/report/`:
- `REPORT.md`, about 100 KB, sections 1 to 7;
- `APPENDIX.md`;
- `README.md`;
- `figures/` (PNG and SVG) and `figures/scripts/`;
- `data/`;
- `build_report.py`, which builds the self-contained `REPORT.html` (figures as data URIs) and prints it to `REPORT.pdf` with headless Chromium. Usage is on line 3 of the script: `uv run --no-project --with markdown --with pandas python report/build_report.py`, run from the package root.

The last build (13:52 UTC) is 67 pages with 13 figures. Only two things are missing:

1. **F8, the label-free neighbourhood check (section 5.7, now marked "Pending").** F8 has finished. Read `../fasttrack/neighbourhood/REPORT.md` (and `RULES.md` and `report_tables.md` beside it as needed; `actions_reasons_log.txt` for job IDs). Headline:
   - The check that uses no labels agrees that chandelier cells were lost: primary relative capture 0.29 (0.23 to 0.38), with four other analyses at 0.31 to 0.39.
   - No loss inside any other subclass once library depth is removed. The 257 apparent losses were a sequencing-depth artefact.
   - With depth removed, Sst, Sncg, Pax6 and Vip reappear at 0.75 to 0.85, within the twofold margin.
   - The shuffle control shows the intervals run too narrow. Say "about 0.3 to 0.4, against a null of about 0.9 to 1.1", not an exact 95% interval.
   - Spec 7.11's condition is met, so the report may now say "missed by the sort" for chandelier cells, with F8's caveats: the neuron set and the neighbourhood names still use labels, and the intervals are narrow.
   - F8 lists the marker prediction (spec 7.8) as pending. It is not: F6 did it (section 5.8). RBFOX3 does not significantly predict capture across subclasses (Spearman 0.35, one-sided permutation p = 0.083), but chandelier cells are the lowest. Say so rather than repeating F8's "pending".

   Write 5.7 with a figure, from a script in `figures/scripts/` reading tables you copy into `data/f8/`. A forest plot of chandelier capture across F8's analyses beside F5's label-based value, plus the capped-embedding subclass values, would do. Then update:
   - section 1: the "Not yet settled" item about the chandelier loss is now settled; keep the RBFOX3-is-transcript caveat;
   - the status table near the top (F8 is "Running" there);
   - section 6: depth as a confounder in this design, F8's narrow intervals, and the neuron set still being label-defined;
   - section 7.3, with F8's job IDs.
2. **F3's two sensitivity analyses (section 4, marked pending, job 63973544).** F3 is adding them now, to `../fasttrack/negative/REPORT.md` and `tidy/`. Do F8 first and rebuild. Then check F3's report for a section on the sensitivities: the comparison against unsorted studies, and the 1/99 and 10/90 quantile settings. If it is there, fold it in and rebuild; if not, say so in your final message and stop. I will tell you when F3 lands.

**Consistency.** Mrinal has a one-slide summary for the team (`../slides/sort_audit_key_findings.pptx`). Its headline numbers are:
- 0.995: pooled Jaccard of the teams against the authors in GSE263468;
- 0.7 to 0.8%: off-target share of NeuN-sorted nuclei;
- 0.34: chandelier relative capture, which the label-free check now confirms at 0.29;
- 5.5-fold: chandelier RBFOX3 below the average neuronal subclass.

Section 1 must not contradict these. Every number in the report must come from a result file, and the report names which.

## Rules

**Context.** These are what crashed the last agent:
- Never open `REPORT.pdf` or `REPORT.html` with the Read tool.
- Do not read `REPORT.md` whole: use grep and read with offset and limit around the sections you change.
- Open at most four images in total, each a PNG under about 1,500 pixels wide. Only look at your new figure, plus at most three rendered PDF pages.

**Verifying the PDF:**
- Use `uv run --with pypdf` to report the page count and the number of images per page, and to extract the text of section 5.7 to check it.
- Render at most three pages to small PNGs to look at, for example with `uv run --with pypdfium2` at about 100 dpi.
- Count the data URIs in the HTML with grep.

**Data:**
- Never read, list, open or copy `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/META_DATA.xlsx`.
- Do not write in `analyses/`.
- You should not need NEMO at all: F8's tables are local.

**Final message:** short. Page count, figure count, the 5.7 headline as the report states it, and anything not done.
