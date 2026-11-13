---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2806
dispatched: 2026-11-13T13:04Z
agent: general
description: F8 label-free neighbourhood check
background: True
follow_up_to: 
---
You are agent F8 of a fast-track analysis for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job is the check that decides whether the fast track's first positive finding can be called a loss caused by the sort.

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full: you follow its rules in section 5 and its statistics in section 4. Then `docs/context/project-context.md` and `docs/context/nemo-facts.md`; the spec `docs/spec/2026-11-13-sort-audit-design.md` sections 7.1, 7.5, 7.7 and 7.11; `docs/research/R3-positive-sort-methods.md` section 4.3 and step 6 of section 5; and the report you are following up, `fasttrack/positive/REPORT.md` (with `RULES.md` and `headline_paired_subclass.tsv` beside it). Two rules from the team's records: never read, list, open or copy `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/META_DATA.xlsx` without asking Mrinal; and a second session works in `analyses/` locally and `results/sort_audit/analyses/` on NEMO, where you must not write.

## The finding

GSE263468 has NeuN-sorted and unsorted nuclei from the same donors. Comparing them pair by pair (21 donors, 26 donor-region units on 10x chemistry), agent F5 found that every neuronal subclass was captured evenly by the sort except **chandelier cells, at 0.34 of the median subclass** (95% interval 0.26 to 0.44), with four other interneuron subclasses at about 0.70 to 0.75. Those numbers rest on cell-type labels (the custom team's per-cell MapMyCells subclasses, confirmed with F2's labels and consistent with two other teams'). A label-based result inherits any labelling error and cannot see a loss inside a subclass. Spec 7.11 therefore allows "missed by the sort" only when a check that uses no labels agrees.

## What to do

Within GSE263468, on 10x nuclei (the primary stratum), neurons only (by the broad class in F1's table, so that the sort's intended removal of glia does not dominate):

1. **An embedding of both fractions together**, built from raw counts (`results/skills_custom/TIER1n2/data_prep/GSE263468/GSE263468_prepared.h5ad`, raw counts in `X`), corrected for donor and **not** for library: each library is one fraction, so correcting for library would remove the very difference you are looking for. Record every parameter. As a second embedding, use the one already in the custom team's seven-study object (`results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad`, read only the `obsm` entry you need with `h5py`), restricted to the same nuclei. Agreement between the two is part of the result.
2. **Neighbourhoods and a test** in the manner of Milo (Dann et al. 2022): overlapping neighbourhoods on a nearest-neighbour graph; counts per neighbourhood per donor and fraction; a test of sorted against unsorted that treats the donor as the unit and pairs the fractions within donor; a correction for the overlap between neighbourhoods. Correct for the different number of neurons each fraction contributes per donor, so that the test is about composition. Say which test you used and why, and cite only what you read.
3. **Diagnostics before results** (spec 7.7): how well the two fractions of one donor mix, how well donors mix, whether the result holds at a second neighbourhood size. If the embedding separates the fractions everywhere, report that it cannot support the comparison, rather than a list of findings.
4. **Then, and only then, the labels**: for each neighbourhood found depleted or enriched, the labels its cells carry (custom team's MapMyCells subclass from F1's table `results/sort_audit/fasttrack/harvest/cells.tsv.gz`, and F2's from `results/sort_audit/fasttrack/mmc_gse263468/labels.tsv.gz`). The questions: are the neighbourhoods dominated by chandelier cells depleted, and by how much? Are there depleted neighbourhoods inside subclasses that came out "captured", which would be a loss the labels cannot see? Do the Sncg, Pax6, Vip and Sst neighbourhoods show the modest shortfall F5 found?
5. **A control**: the same procedure with the fraction labels shuffled within donor, to show what it finds when there is nothing to find.

Fix every parameter and threshold before you look at any result, write them in `RULES.md`, and do not change them afterwards; if you must, say so and give both results.

## Practical

Work on NEMO in `results/sort_audit/fasttrack/neighbourhood/`, scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/neighbourhood/`. Build a small environment there if you need packages (scanpy, a batch-correction method of your choice, a nearest-neighbour library); do not leave a private download cache. Up to 16 CPUs, 128 GB and 4 hours per job, at most four jobs at once. Ten other agents share the same model account, which hit a rate limit earlier today: work efficiently, and do not spawn agents of your own.

Write `REPORT.md` there and on NEMO. Your final message leads with the verdict on chandelier cells (does the label-free check agree, and with what effect size and interval), then any loss inside a "captured" subclass, then the diagnostics, then what you ran, what you inferred and what was left out.
