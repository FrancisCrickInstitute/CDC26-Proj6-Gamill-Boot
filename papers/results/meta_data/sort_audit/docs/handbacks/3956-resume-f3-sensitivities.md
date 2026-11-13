---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3956
received: 2026-11-13T14:26Z
agent_session: ses_e2b480474ffeOgsYSCgUc1vZ2j
state: completed
description: Resume F3 sensitivities
---
<subagent sessionID="ses_e2b480474ffeOgsYSCgUc1vZ2j" state="completed" description="Resume F3 sensitivities">
Job 63973544 completed cleanly (exit 0, 41 minutes, no warnings). Its normal 5/95 setting matches the earlier result exactly, so nothing reported before changes.

**What the two sensitivities show.** The share of NeuN-sorted nuclei confirmed as non-neuronal by marker evidence moves as you'd expect:

- **Quantile settings:** under the teams' labels it is 0.67–0.78% at 1/99, 0.58–0.66% at the normal 5/95, and 0.50–0.57% at 10/90.
- **Unsorted studies as reference** (instead of GSE263468's own unsorted nuclei): it confirms about 15% fewer, 0.49–0.57% at 5/95. Glia from those studies carry less neuronal stray RNA than glia from this preparation, so more sorted glia fall short against them. This is why the spec prefers the dataset's own unsorted nuclei as the reference.
- **Overall:** across all six settings the confirmed share stays at 0.40–0.78% for every team labelling. Hybrids and unconfirmed calls stay small for the teams; MapMyCells' unconfirmed calls stay at 0.36–0.72%.
- **GSE327289:** nuclei confirmed outside the authors' selection stay at 0.02–0.64%, well under the 1.7–4.0% the labels alone give.

**Whether anything moved.** No headline moved. The off-target shares, the within-donor ratios and the tenfold check don't use the marker statuses, so they are untouched. 14 detection calls change in at least one setting:

- **Astrocytes:** still detected with a protocol-level claim, pooled and in 10x, for every team in every setting. They drop out only in Drop-seq at the strictest setting (unsorted-studies reference, 10/90), where 63–76 confirmed nuclei remain instead of 132–160.
- **Microglia:** still detected by every team. They lose the protocol-level claim only with the unsorted-studies reference at 1/99, because the false-positive level rises. The custom team's per-cell MapMyCells gains microglia detection in three settings.
- **Oligodendrocytes and precursors:** unchanged for the teams; they still fail only the agreement-with-Azimuth rule. Azimuth's own oligodendrocyte call is lost at the strictest setting.

These are now in section 3.2 of `REPORT.md`, in three new files in `tidy/` (listed in its README), and in the raw outputs under `results/a13/status_full/`, all in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/negative/`. The same files are on NEMO, with the tidy tables in `out/a13/tidy_final/`.
</subagent>
