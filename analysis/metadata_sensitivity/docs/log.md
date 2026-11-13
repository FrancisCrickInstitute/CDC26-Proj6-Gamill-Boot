# Track B log: what metadata shapes the pooled data, and how sensitive the findings are to it

Kept by the orchestrating agent of the Track B session (`ses_e2b4ad9c0ffeo78KXCtS1fu0lm`, a fork of the original session). Times UTC, 2026-11-13. Every brief and hand-back is archived verbatim by `tools/archive_track_b.py` under `docs/prompts/track-b/` and `docs/handbacks/track-b/`.

## The question

Mrinal, about 12:15: on the pooled Tier 1 and Tier 2 data, (1) which metadata affects the clustering, and can a piece of metadata define a cluster; (2) a sensitivity analysis: filter by metadata flags (mostly binary, for example male and female) and see whether the findings can be reproduced in each filtered set, that is, whether that piece of metadata affects the outcome. Survey the repository's branches and ClawBio for skills that help, look up best practice, and do it the statistically valid way.

## What was done

1. **About 12:15. Repository survey** (all 17 branches) and ClawBio survey. Found: a teammate's 59 registered claims for the six studies of the excGSE263468 pool, with a `sex_subset` column (`jay/claims-reproducibility-20261113`, pull request #29); the `ad-sc-claim-reproducer` skill and its verdicts (`claims-test`); the team's metadata inventory and units-of-study notes (`interface-branch`); the evaluation harness's spelling table onto thirteen class names (`evals-technical`); in ClawBio, `scrna-embedding-audit` (pull request #542, scib-metrics in numpy), `scrna-embedding`, `rnaseq-de`. An organisation rule: never open `META_DATA.xlsx` on the share without asking Mrinal.
2. **Shared context written**, `docs/context/fast-analyses-context.md`: the pooled objects and paths, donor as the unit of replication, the AD-against-control contrast (`ad_pathology_stage`, High against Control/low), the metadata flags (sex, chemistry, region, sort, APOE4, age, PMI, leave-one-study-out), and the rules.
3. **Dispatched B1, B2, B3** (with two Track A agents, F1 and F2). B1: which metadata structures each team's embedding and clustering, and which clusters one metadata value defines; publishes the inventory and per-donor flags first. B2: sensitivity of cell-type differential expression. B3: sensitivity of cell-type composition. The statistical rules given to all three: donors as replicates; whether a flag matters is tested by a flag-by-condition interaction in one model of all donors, not by comparing significance in two halves; every half is compared with many random subsets of matched donor counts, so that loss of power is not read as an effect; flags that split along study lines are reported as not separable from study.
4. **About 12:25. Mrinal: Track A runs in another session; stop this session's Track A agents and put everything into Track B; flag anything important to the other session first.** Flagged in `COORDINATION.md` at the package root (with pointers in `docs/context/project-context.md` and `docs/log.md`): the stopped agents and their partial folders, the folders Track B owns, that Track B stays out of the shared git clone (which is on the Track A session's branch `pr8-split`), the `META_DATA.xlsx` rule, and the repository findings. `STOPPED.md` placed in both stopped agents' folders, local and on NEMO. F1 and F2 told to stop; neither had a NEMO job running. F2's last findings (every NeuN-sorted nucleus already has a label; team coverage of them; one FANS run per tissue sample) appended to `COORDINATION.md` for Track A.
5. **About 12:35. Track B widened.** B2's scope narrowed to cell-type differential expression; it publishes its pseudobulk matrices for others. **B4 dispatched**: does the embedding and clustering itself hold in each half of each flag (cluster recovery, partition agreement, neighbourhood preservation, against matched random subsets and a seed-to-seed ceiling). **B5 dispatched**: do the 59 published claims hold in each half, against matched random subsets, with the interaction test.

6. **About 12:45. Track B gets its own place on GitHub**: branch `metadata-sensitivity`, folder `analysis/metadata_sensitivity/`, pushed from its own clone (`/Users/mj/Documents/CDC26-Proj6-Gamill-Boot-trackB`) by `tools/push_track_b.sh`. The first push holds the records: this log, the context, every brief and hand-back. F1 had extracted the per-cell metadata of every source to parquet on NEMO before stopping; B1 and B3 were told, and the location was added to the shared context and to `COORDINATION.md` for Track A.

7. **About 13:00. All five Track B agents had stalled at the same moment, around 12:05.** Each one's last tool call had completed about 55 minutes earlier, and its next request to the model had hung. No Track B job was running on NEMO and no local process of theirs was alive. Mrinal asked for stalled agents to be interrupted and restarted. Each was interrupted through the local OpenCode service (`POST /api/session/<id>/interrupt`, authenticated with the service's own credential, never printed) and then resumed with a message: check the last written files are whole, check the state of its NEMO jobs, carry on. B1's inventory and per-donor flags had been written at 12:04, in `analyses/metadata_structure/tables/`, and the others were pointed to them.

8. **About 13:10. Mrinal: as results come in, build the analysis report with figures, graphs and tables.** Wrote `analyses/report/REPORT_PLAN.md` (audience, structure, expected figures, conventions). Dispatched the report agent BR: build the skeleton now, write the data-and-design section from B1's published tables, write and test the figure scripts for the other sections against tables of the expected shape, render to HTML and PDF, then stop; it is re-messaged each time an analysis finishes, and brings that analysis in.

9. **About 13:30. Mrinal: the report must also exist as a standalone HTML file and a PDF, with every figure, table and the relevant information embedded.** Added to `REPORT_PLAN.md` and sent to BR: one self-contained HTML file (figures embedded, nothing fetched), a PDF legible on A4, both carrying summary, methods, provenance, caveats, versions and build commit; one build command.
10. **B3 (composition) finished, the first Track B result.** Its rule: a flag matters only if the flag-by-condition interaction has q < 0.05 and a half departs from the full data more than 1,000 matched random subsets do. No flag meets it, in either pool, for any class, with any team's labels. The finding it tested: AD donors have a lower GABAergic interneuron share and a higher microglia share. Including sorted material changes the finding most, but in the excGSE263468 pool that is one study (GSE327289) and cannot be separated from it. Power is low outside GSE263468. The three teams' labels give the same verdicts. Sent to BR to bring into the report. **Dispatched BS**, an independent statistical reviewer, starting with B3; the other analyses follow as they finish.

11. **B5 (the 59 published claims) finished.** 41 testable, 18 not (each with its reason). 9 reproduced in the full data, all from two studies (Chia 2025, five of them at the registry's uncorrected threshold only; Rodriguez-Rodriguez 2025); 32 in the paper's direction but below its threshold; none contradicted. No reproduced claim can be shown to hold in every half: a sex split leaves fewer than three donors per group in both studies, and no other flag varies inside them. No claim depends on a flag beyond what the loss of donors explains (5 of 51 interaction tests at uncorrected p < 0.05, about chance; none after correction). Sent to BR and to BS.

## Agents

| Agent | Session | Task | Local folder |
|---|---|---|---|
| B1 | `ses_e2b428a17ffeC8KKjgolPIO0h4` | Which metadata structures the embeddings and clusters; inventory and donor flags | `analyses/metadata_structure/` |
| B2 | `ses_e2b4246c5ffeY6MLMLYv9urbTk` | Sensitivity of differential expression | `analyses/metadata_sensitivity_de/` |
| B3 | `ses_e2b4218cbffeJYv2Gd7gMxGD2i` | Sensitivity of composition | `analyses/metadata_sensitivity_composition/` |
| B4 | `ses_e2b377c25ffeiJaJBk3QSq3XDf` | Sensitivity of the embedding and clustering | `analyses/metadata_sensitivity_clustering/` |
| B5 | `ses_e2b373f7cffecM5ZPvEq0IbbAi` | Sensitivity of the 59 published claims | `analyses/metadata_sensitivity_claims/` |
| BR | `ses_e2af83c6effeUa4WnCvTOCILUX` | The analysis report: figures, graphs, tables | `analyses/report/` |
| BS | `ses_e2af287dfffe06ABumOZGAlfWL` | Independent statistical review of each analysis | `analyses/review/` |
| F1, F2 | `ses_e2b4313f3ffe4FFD0IP92OTS21`, `ses_e2b42d03dffebvFCHKtD00QZ7Q` | Track A; stopped at Mrinal's request | `analyses/concordance_existing_labels/`, `analyses/neun_sort_existing_labels/` |

On NEMO every Track B agent writes under `results/sort_audit/analyses/<folder>/`.

## Still to come

- A statistician's review of B2 to B5 by an agent that wrote none of them, once their methods are fixed.
- The Track B steps that ran on NEMO turned into one Snakemake workflow, with the documentation a newcomer needs, once the methods settle.
- A push of Track B to GitHub from its own worktree and branch, never from the shared clone.
