# Track B report: plan

The report that brings together the five Track B analyses. Written by the orchestrating agent before the first result arrived, so that each result can be placed as soon as it lands. Change the plan when the results call for it; say what changed and why.

## Who it is for

Mrinal and his team (computational biologists and statisticians on a Crick data challenge about which cell-type-specific changes in Alzheimer's disease reproduce across public snRNA-seq studies), and anyone who later has to decide whether a finding from the pooled data can be trusted. They will read the first page closely and look up the rest.

## The questions, in the order the report answers them

1. **Which metadata shapes the pooled data?** (B1) Which variables structure each team's embedding and clustering, how strongly, and which clusters a single metadata value defines.
2. **Do the cell populations themselves hold when the data are filtered by a flag?** (B4)
3. **Does cell-type composition, AD against control, hold?** (B3)
4. **Does cell-type differential expression, AD against control, hold?** (B2)
5. **Do the published claims hold?** (B5)
6. **Taken together: which metadata matters, for which findings, and which findings are robust to everything tested?**

## Structure

| Section | Contents |
|---|---|
| Summary (one page) | The answer to question 6 in a few sentences; one summary figure; one summary table (flag by finding type: matters, no detectable effect, not separable from study, not assessable); the three caveats a reader must not miss |
| 1. Data and design | The pooled objects used, by team; donors and cells per study and condition; the flags, and how many donors of each condition fall in each half (the assessability table); which flags are confounded with study |
| 2. How each question was tested | One paragraph per analysis: the unit (donor), the model, the interaction test, the matched random subsets, the verdict rule. Details in each analysis's `methods.md` |
| 3 to 7. One section per question | The headline figure and table first, then the supporting figures, then the caveats specific to that analysis |
| 8. Synthesis | The flag-by-finding matrix; the findings robust to every flag; the flags that matter repeatedly; where the teams' pipelines disagree |
| 9. Limitations | What the design cannot see; what is provisional; what the independent statistical review found |
| Appendix | Every table behind every figure, with paths; software versions; the log |

## Figures to expect (adapt to what the analyses produce)

- **Metadata structure:** variance in the embedding explained by each covariate, per team (bar or dot plot, with the permutation null); mixing scores per covariate; cluster-by-covariate composition heatmap with the clusters one value defines highlighted; UMAPs coloured by the most important covariates, side by side for the three teams.
- **Clustering sensitivity:** per flag and half, each stability measure against the distribution from matched random subsets (dot on a violin or a strip); per-cluster recovery heatmap (full-data clusters by flag half); the seed-to-seed ceiling as a reference line; full and half UMAPs side by side.
- **Composition:** per cell type, the AD-against-control effect (log ratio with interval) in the full data and in each half (forest plot); the agreement of each half with the full data against matched random subsets; the comparison across the three teams' labels.
- **Differential expression:** per cell type and flag, the correlation of log fold changes between half and full data against matched random subsets; interaction estimates; volcano or MA plots only where they add something.
- **Claims:** a claim-by-flag-half grid of verdicts, coloured by verdict, with the share of matched random subsets that reproduce each claim.
- **Summary:** a flag-by-finding-type matrix.

## Conventions

- Every figure states, in its caption or on its axes, the number of donors behind it, what the interval is (for example a 95% interval from resampling donors), and the pooled object and team it comes from.
- Intervals are shown wherever a number is. No bare p-value without an effect size.
- A flag confounded with study is shown as "not separable", never as an effect. A half with fewer than three donors of a condition is shown as "not assessable".
- One colour scheme throughout, safe for colour blindness, with the same colour for the same flag or verdict in every figure.
- Every figure is made by a script in `analyses/report/scripts/` from tables in the analysis folders, so that it can be remade when an analysis is updated. No number is typed by hand.
- Each table that a figure is drawn from is listed in the appendix with its path.
- The labels behind these analyses were not made blind, and the pooled objects are after each team's quality control. Say so in the summary.

## Output

`analyses/report/report.md` (with figures in `analyses/report/figures/` and tables in `analyses/report/tables/`), rendered at every update to two complete, standalone versions:

- **`report.html`**: one self-contained file. Every figure embedded in the file itself (not linked), every table inline, the styling inline, a table of contents, and nothing fetched from the internet when it is opened. It must open correctly when emailed or copied on its own, with no folder beside it.
- **`report.pdf`**: the same content, every figure and table in it, page numbers, a table of contents, figures sized to be legible on A4, wide tables fitted (landscape pages or split) rather than cut off.

Both carry everything a reader needs without the rest of the package: the summary, the methods in brief, the data provenance (which pooled object, which team, which date), the caveats, the software versions, and the date and commit of the build. The appendix lists every table behind every figure with its path on GitHub and on NEMO.

Each update records in `analyses/report/CHANGES.md` which analysis it brought in.
