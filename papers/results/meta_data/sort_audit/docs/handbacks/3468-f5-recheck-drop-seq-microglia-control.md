---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3468
received: 2026-11-13T13:42Z
agent_session: ses_e2b478edeffe0Wo56kipyxXFo6
state: completed
description: F5: recheck Drop-seq microglia control
---
<subagent sessionID="ses_e2b478edeffe0Wo56kipyxXFo6" state="completed" description="F5: recheck Drop-seq microglia control">
The positive control still passes on 10x with A13's tables, and no neuronal result moved. Drop-seq microglia stays above the tenfold line too, but the Drop-seq stratum still fails its own control because of oligodendrocyte precursors, which doesn't depend on the reading.

1. **Reading used.** Not subclass alone, for either labelling. The custom team's labels went through F1's provisional `cus_mmc_broad`, and F2's through F2's `mmc_broad`. Both already read the supertype inside `Microglia-PVM` and `VLMC`. The only change under A13 is `Micro-PVM_1` moving to other myeloid. In GSE263468 that moves 18 sorted and 165 unsorted nuclei for the custom team's labels, and 30 and 182 for F2's.

2. **Rerun.** One job (63973534, 1.5 min), with my donor-level estimator and intervals unchanged otherwise. Fold depletion against neurons, ≥ 300 genes, 95% donor interval in brackets:

| Class | Custom, 10x | F2, 10x | Custom, Drop-seq | F2, Drop-seq |
|---|---|---|---|---|
| Oligodendrocyte | 156 (109–221) | 152 (106–218) | 26 (17–40) | 26 (18–39) |
| Oligodendrocyte precursor | 62 (48–80) | 59 (43–82) | **7.5 (5.8–9.6)** | **5.7 (4.6–7.0)** |
| Microglia | 55 (29–105), was 54 | 52 (27–100), was 51 | 20 (14–30), was 19 | 17 (13–24), was 16 |
| Astrocyte | 37 (22–60) | 36 (22–58) | 14 (11–19) | **12 (9.3–16)** |

   - **10x:** passes under both labellings and every QC variant. Only microglia moved, and by about one fold.
   - **Drop-seq microglia:** above the tenfold line at ≥ 300 genes under A13, as it was under F1's reading. My numbers are lower than F4's pooled share ratio (21.0 and 34.3) because a sorted Drop-seq unit holds 0 to 2 microglia and the half-count pulls those units towards 1.
   - **Drop-seq failures:**
     - Precursors fail in every variant (5.4 to 7.6-fold).
     - Astrocytes also fail with F2's labels.
     - At ≥ 500 genes, astrocytes and microglia fail under both labellings.
     - Drop-seq results remain description only.

3. **Neuronal results.** No cell crosses the neuron boundary under A13, because every neuronal supertype maps to its subclass's class. All 54 paired neuronal tables (class, subclass and supertype; three strata; three QC variants; two labellings) are identical to the first run: same verdicts, zero difference in any estimate, interval or count. Chandelier stays at 0.34 (0.26–0.44), depleted.

4. **Old outputs.** Copied to `f1_provisional/` (on NEMO and locally). The originals were left in place on NEMO, since the share rule forbids `rm` and `mv`, so `tables/cus/` and `tables/f2/` still hold the old-reading control. The new outputs are in `tables/a13/`, with the side-by-side comparison in `tables/a13/positive_control_f1_vs_a13.tsv`.

The rerun read F1's harvest version 2, which only adds columns. The identical neuronal tables and unchanged counts for every other class confirm the old columns didn't change.

`REPORT.md` has a new section 9, "Rerun on A13's tables", and a pointer to it from section 1. The log is updated, and both are on NEMO. I did not touch `META_DATA.xlsx` or `analyses/`.

Everything is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/positive/`; the new results are under `tables/a13/`.
</subagent>
