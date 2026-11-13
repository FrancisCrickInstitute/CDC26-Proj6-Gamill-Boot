---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1957
dispatched: 2026-11-13T11:26Z
agent: general
description: A12 answer key and marker panels
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A12: the answer key, the pool manifest and the marker panels**. These are the judgements the pipeline's scoring rests on. They are made once, written down with their evidence, and reviewed by Mrinal before anything is scored.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. Contracts C6, C7, C9 and C16 are yours to fill; the columns are binding because other agents are building readers for them now.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 2, 3, 4.4, 6.2 and 10.3.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R1-sorted-dataset-inventory.md` and its `.tsv`: a research agent read every paper and deposit and recorded, with quotations, which datasets were sorted, for what, and how. Your key is built from it. `R5-team-pipelines-and-pooled-dataset.md` section 8 has the team's own notes on sorting per study.

## What to make

All under `/Users/mj/Documents/Opencode/cdc26-sort-audit/`. Cover all seven Tier 1 and Tier 2 studies; finish the six of run 1 first (the plan's section 1 says which).

1. **The answer key** (contract C9), `decisions/answer_key/answer_key.tsv`, one row per library, as a decision record (C16). For each library: is it sorted, by what gate, what set of cell classes was the gate meant to admit (in the twelve class names of C6), is there a second defensible reading, and was the deposit made before or after the authors' own cleaning. The key is per library because one deposit can hold libraries with different gates. The library identifiers must be the ones in the deposits: get them from the sample tables on NEMO, which are small text files (`ssh nemo`, under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/skills_custom/TIER1n2/data_prep/<GSE>/`, files `sample_metadata_orig.csv` and `sample_metadata_harmonised.csv`; and each `data/<GSE>/background.md`). Another agent (A14) is reading the objects themselves and will produce the definitive list of library identifiers per study in `results/sort_audit/ingest/`; if your identifiers and theirs differ when both exist, say so in your hand-back.
2. **The pool manifest**, `config/pool_manifest.tsv`: for each library, whether it is unsorted reference material (the `in_pool` column of the key says the same), and the flags a reader needs: region group, whether it went through a sort on a DNA dye alone, whether one library pools several donors, anything unusual about the tissue. Spec 3.2 defines "unsorted". For GSE287652, two of our research reports read the paper differently on which samples were dye-sorted: settle it from the paper's methods (in the project repository, readable with `gh`; the context file says how) and quote the sentence.
3. **The marker panels** (contract C7), `config/marker_panels.tsv`: for each of the twelve broad classes, the marker genes whose share of a cell's counts will be used as evidence that a cell is of that class. Sources to draw on: the marker lists the source papers used (R2 section 3, step 3, names several); the team's draft panel (on NEMO: `evals/tech_eval_test/technical_evals/marker_panel.json`); and a teammate's curated table saved at `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/skill_custom/assets/markers_human_brain.csv`. Each gene needs its Ensembl ID and a source.

## What is hard about it

- **A target set is defined by the gate's logic, not by the paper's title.** A depletion admits everything that was not removed. A dataset its authors call "astrocyte-enriched" may have microglia on-target. The spec's section 3.1 gives the reading for each dataset and the reasons; where you disagree with it after reading the evidence, record your reading as the alternative and say so.
- **Panels must discriminate, not just mark.** A gene expressed in two of the twelve classes weakens both panels. Prefer genes specific to one class among these twelve; for close pairs (the two neuron classes; microglia and other myeloid cells; endothelial, mural and fibroblast) say which genes separate them. Avoid genes used as sort markers where a good alternative exists, and flag those you keep. Do not prune panels for any dataset's detection problems: the pipeline does that by a fixed rule.
- **You know the answers, and that is fine, but nothing here may be fitted to results.** Do not look at any cell-type labelling of these datasets (ours or any team's) while choosing panels or target sets. Panels come from the literature and the sources above.
- **Every row carries its evidence.** A reviewer should be able to check any line of the key against a quoted sentence without opening the paper.

Each of the three is a decision record with `status: proposed`. Write a one-page `DECISION.md` for each that Mrinal can read in five minutes: what you decided, the three or four judgement calls that could reasonably have gone the other way, and what each would change.

Your final message is the hand-back described in section 3 of the plan, led by those judgement calls.
