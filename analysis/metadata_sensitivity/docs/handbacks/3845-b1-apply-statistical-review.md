---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3845
received: 2026-11-13T14:22Z
agent_session: ses_e2b428a17ffeC8KKjgolPIO0h4
state: completed
description: B1: apply statistical review
---
<subagent sessionID="ses_e2b428a17ffeC8KKjgolPIO0h4" state="completed" description="B1: apply statistical review">
The review's corrections are applied. The corrected disease findings are weaker; the donor-level and NeuN-sort conclusions still hold, and one AD candidate is new.

**Shared files, fixed first (14:13–14:20).** Only additions; every existing value is unchanged, so B2–B5's readers aren't affected:
- `donor_flags.tsv` gains `batch`, `barcode_whitelist` and `sex_gene_counts` at the end; `library_flags.tsv` gains `barcode_whitelist` at the end.
- `README.md` corrections:
  - **GSE243292 sex:** XIST is in 41 nuclei, at male levels, so XIST and chrY both say male. I had wrongly written zero.
  - **GSE243292 chemistry:** the barcodes prove a v2-generation kit, most likely 3′ v2.
  - **GSE327289:** AD vs Control is not clean. Every AD donor is in one sequencing batch; make the contrast within that batch, or put batch in the model.
  - **Condition fields:** they differ per object, so read condition from `donor_flags.tsv`.

**Corrected design-fixed results**, in the format you asked for: `tables/design_null_r2.tsv` (the review's rerun) and `tables/design_null_neighbours.tsv` (my neighbour-mixing rerun, NEMO jobs 63973905–08). Both have `object`, `covariate`, `p_design`, `q`, `r2`/`value` and `null_mean`.

## What changed in the conclusions

- **Condition (4 levels):** exceeds the null in 2 objects, not 4: excGSE263468 custom (p 0.001) and ALL custom (p 0.006). The first is the GSE303823 dementia-neuron artefact cluster.
- **AD vs Control:** on variance, ALL custom only (+1.0 points, p 0.007, q 0.019). Not separable from age there: GSE263468's AD donors are older (16 of 18 at or above the median age, against 5 of 17 controls).
- **PMI median split:** exceeds the null in both ALL objects (p 0.025 and 0.015). In ALL fable5.1 the neighbour and cluster tests agree. v1 wrongly called PMI null.
- **Sex and APOE:** explain no variance beyond the null anywhere. APOE ε4 segregates local neighbourhoods in all three excGSE263468 objects, but no control in GSE243292 or GSE327289 carries ε4, so it cannot be told apart from disease.
- **Sex in ALL custom:** unresolved. One neighbour statistic exceeds the null (mixing, p 0.002); the other (same-value enrichment, p 0.14) and variance (p 0.11) do not.
- **Chemistry and region inside GSE263468 donors:** about half the v1 size with each held fixed for the other; still beyond the null.
- **NeuN sort:** still no effect on same-class nuclei. The two fractions mix at 0.84–0.95 of chance, not "more than chance" as v1 said.
- **Astrocyte GFAP-high AD shift:** downgraded to a weak, unreplicated candidate.
- **The two AD clusters in ALL custom you asked me to check:**
  - **Cluster 4 (low-quality/mixed):** loses its association once the design is held fixed (−0.6 points, p 0.85). It changes sign between studies, so it reflects library quality, not AD.
  - **Cluster 25 (Lamp5 interneurons):** survives (+3.9 points of AD donors' inhibitory neurons, p 0.0006). It is positive in all five studies and survives leaving out any one (p ≤ 0.006); in GSE263468 alone it is +2.3 points, p 0.07. It is now the strongest AD candidate in this work, but it was found after the fact among ~340 cluster tests, and it could equally mean a loss of other inhibitory types. It's for B3.
- **The cluster rule:** the thresholds were tuned on these data, and finding no cluster defined by AD, sex or APOE is what chance gives. The cluster v1 listed as PMI-defined is a two-donor quality-control artefact.

## Where I disagree with the review (`report.md` §8)

- **PMI** isn't part of one inseparable disease axis with age and AD in GSE263468: AD and control donors split evenly by PMI (7/18 and 8/17 above the median).
- **Sex in ALL custom** is unresolved rather than established, for the reason above.
- **The two neighbour statistics** disagree in 12 of 30 tests, always with mixing alone beyond the null. So I count a neighbour result only when both statistics exceed the null.

## Not done, and slips

- **Not done:** the review's donor-weighted variance test. The R² nulls weren't rerun by me; they are the reviewer's. `fig1` still shows the v1 significance stars, and I didn't redraw any figure; the corrected tests are in the tables.
- **Slips:** one `rsync` line also copied `01_inventory.py` into the NEMO `tables/` folder (harmless; left in place), and a stray `rm -f /dev/null` was refused by the system, so nothing was deleted. Both are recorded in the log.

Everything is in `analyses/metadata_structure/` and the NEMO folder; version 1 is under `superseded/v1_2026-11-13T1340/`. Open these first:
- `report.md` (§0 lists every change)
- `tables/design_null_r2.tsv`
- `tables/design_null_neighbours.tsv`
</subagent>
