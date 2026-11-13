---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2270
dispatched: 2026-11-13T11:47Z
agent: general
description: F3 note: marker evidence coming
background: True
follow_up_to: ses_e2b480474ffeOgsYSCgUc1vZ2j
---
A note; carry on with what you are doing.

Per-cell marker evidence is now being computed for you by a new agent, F7: for every nucleus of GSE263468 first, then GSE327289, then the five unsorted studies, the fraction of its counts on each broad class's marker panel (pruned per study by the rule of spec 6.2), plus counts, genes, mitochondrial fraction and a per-library doublet score. It will be at `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/evidence/evidence.tsv.gz`, keyed by `cell_key`, with `READY` beside it and a `README.md` describing the columns.

When it is there, use it for what the spec intended and the brief told you to leave out: the per-cell statuses of spec 6.4 (on-target, confirmed off-target single nucleus, hybrid, unsupported call, unresolved), with reference distributions taken from the unsorted nuclei of GSE263468 (and the unsorted studies as a second reference), and the evidence part of detection rule 3. Fix the quantiles at the spec's defaults before looking. If it is not there when the rest of your analysis is done, report without it and say so; I will ask you to add it afterwards.
