---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2574
received: 2026-11-13T13:16Z
agent_session: ses_e2b4218cbffeJYv2Gd7gMxGD2i
state: completed
description: Restart B3 after stall
---
<subagent sessionID="ses_e2b4218cbffeJYv2Gd7gMxGD2i" state="completed" description="Restart B3 after stall">
B3 is done. No metadata flag changes the AD-vs-control composition finding detectably, in either pool, for any cell type, with any team's labels. The labels are the teams' own, so none of this is blind.

The report, methods, figures and log are in `analyses/metadata_sensitivity_composition/` and on NEMO in `results/sort_audit/analyses/metadata_sensitivity_composition/`. No job is left running.

**The finding being tested** (sorted libraries excluded, study as covariate): AD donors have a lower GABAergic interneuron share and a higher microglia share. Effects are the change in each class's log2 ratio to the geometric mean of all ten classes:

| Class | excGSE263468 | ALL | q < 0.05 |
|---|---|---|---|
| GABAergic interneuron | −0.77 to −1.03 | −0.50 to −0.63 | custom only in exc; custom and fable5.1 in ALL |
| Microglia | +0.67 to +0.96 | +0.54 to +0.59 | custom only in exc |

propeller (logit) and a random-effects meta-analysis across studies give the same picture. No other class changes clearly.

**Headline table** (all ten classes, all three labellings, same verdict unless noted):

| Flag | excGSE263468, sorted excluded | ALL, sorted excluded |
|---|---|---|
| sex | does not matter detectably | does not matter detectably |
| chemistry | not separable (splits along study lines) | does not matter detectably |
| region | not separable | does not matter detectably |
| apoe4 | not assessable | does not matter detectably |
| age | not assessable | not assessable (2 control donors at or above the median) |
| pmi | not assessable | does not matter detectably |
| sort (sorted included) | not separable: sorted means GSE327289 alone | does not matter detectably |
| study left out | GSE138852, GSE284141, GSE303823: does not matter detectably; GSE243292, GSE287652: not assessable | the same, plus GSE263468: does not matter detectably |

"Matters" needed both a flag × condition interaction at q < 0.05 and a half that departs from the full data more than 1,000 random subsets matched on donors per study and condition. I wrote that rule into the log after seeing the full-data effects but before reading any interaction or calibration result.

**What matters, for which cell types**
- **Nothing qualifies under the rule.** GSE263468 is what makes most flags testable in ALL.
- **Sorted material changes the finding most:**
  - In excGSE263468, adding GSE327289 takes the microglia effect to about 0 (shift −0.72 to −0.80) and shrinks the GABAergic effect by two-thirds or more. The interaction is strong in all three labellings (microglia about +2 log2, q < 0.001; GABAergic q ≤ 0.012). But sorted material there is one whole study, so sorting can't be told apart from GSE327289 itself.
  - In ALL, comparing GSE263468's NeuN+ and All-nuclei libraries within donors, the interaction is not significant. Including the NeuN+ fraction flips the sign of the OPC effect (shift +0.39 to +0.48), and the NeuN+ half departs from random subsets for glutamatergic and oligodendrocyte.
- **One criterion only, in all three labellings:**
  - excGSE263468: sex (endothelial), leaving out GSE303823 (oligodendrocyte, OPC).
  - ALL: APOE4 (GABAergic), chemistry and PMI (microglia), region (glutamatergic, OPC), leaving out GSE303823 (OPC).
  - The labellings share donors, so this is not independent replication.

**How much depends on whose labels**
- **Verdicts:** identical for all three labellings, flag by flag and class by class.
- **Effect sizes:** on the same donors, effects correlate at r = 0.88 to 0.99. The largest difference is 0.47 log2, and up to 5 of 10 classes differ beyond their interval for a given pair.
- **Significance in excGSE263468:** custom's GABAergic and microglia effects are about 0.25 log2 stronger than fable5.1's and ClawBio's (intervals exclude 0). That is why only custom reaches q < 0.05 there. The cause is not found: it is not GSE303823's striatal neurons, which custom labels GABAergic while fable5.1 excludes them.
- **Rare classes** (T cells, ependymal, vascular) depend most on the labels.

**What I ran**
- Read the per-cell metadata of the five pooled objects, ClawBio's per-study labels and the seven per-study prepared objects. Every cell of every source joined to its donor (0 unmatched).
- Used B1's `donor_flags.tsv` and `library_flags.tsv` unchanged. Their condition rule and flag definitions match the shared context.
- Primary method: log-ratio regression with limma. Checks: propeller, a meta-analysis, donor bootstrap and the matched random subsets.

**Provisional, or done differently from the brief**
- **speckle:** couldn't be installed in the container (it pulls in Seurat), so propeller was re-implemented from its source and not checked against speckle itself.
- **sccomp and scCODA:** read and not run, too slow for the number of fits needed.
- **Classes:** pericyte, smooth muscle cell and fibroblast are merged into one vascular class, because not every team separates them. Perivascular macrophages are counted with microglia and NK cells with T cells.
- **Sorted material:** I excluded it in excGSE263468 as well as ALL, so the two pools are comparable.
- **Random subsets:** matched on donors per study and condition, which is stricter than the brief's per-condition matching. Per-condition matching is also computed.
- **Inferred sex:** sex comes from the custom team's XIST/chrY call where nothing is recorded (GSE243292, GSE287652).
- **Condition definition:** it mixes pathological and clinical definitions across studies.
- **Power:** low outside GSE263468 (GSE243292 has 2 controls, GSE284141 has 4, GSE303823 has 4 per condition). "Does not matter detectably" is not "does not matter".
- **Not done:** no subtype-level analysis, and the authors' own labels were not added as a fourth labelling.

Files are in `analyses/metadata_sensitivity_composition/`:
- report.md
- methods.md
- actions_reasons_log.txt
- tables/verdicts.tsv
- tables/sort_contrast.tsv
- tables/labelling_comparison.tsv
- figures/
</subagent>
