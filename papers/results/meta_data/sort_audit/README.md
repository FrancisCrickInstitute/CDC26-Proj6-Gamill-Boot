# Sort audit

Testing whether sorted single-cell brain datasets contain what their authors say they contain, using blind cell typing. Part of Crick Data Challenge 2026, Project 6. Owner: Mrinal Joshi.

- **Negative sort test (purity):** does a sorted dataset contain cell populations other than the one it was sorted for?
- **Positive sort test (completeness):** did the sort capture the whole population, judged against the same population picked out computationally from a pool of unsorted studies?

## Status

Design stage. The pipeline does not exist yet. The design spec is a complete draft awaiting Mrinal's review (`docs/spec/2026-11-13-sort-audit-design.md`); nothing in it is approved for implementation. `code/` holds snapshots of two pieces the pipeline will use: a finished cell-typing run and a skill still being built. `docs/log.md` records what has been done and when.

This folder is under `papers/results/` on purpose. It says what each dataset was sorted for, and the team's sandbox settings keep its analysis agents out of `papers/results/`.

## Layout

| Path | What it holds |
|---|---|
| `docs/context/project-context.md` | The project, the idea and where everything is. Every agent reads this first |
| `docs/context/nemo-facts.md` | What was observed on the NEMO cluster, for when it cannot be reached |
| `docs/context/user-requests.md` | Mrinal's requests, verbatim |
| `docs/prompts/briefs/` | Briefs written before this package existed (the `celltype-concordance` skill brief) |
| `docs/prompts/research/` | The briefs written for the research agents |
| `docs/prompts/dispatched/` | Every message sent to a sub-agent, verbatim, in order |
| `docs/handbacks/` | Each sub-agent's final message, as received |
| `docs/research/` | The research agents' reports |
| `docs/spec/`, `docs/plan/` | The design spec and the implementation plan (not yet written) |
| `docs/log.md` | Activity and decision log |
| `tools/archive_prompts.py` | Regenerates `docs/prompts/dispatched/` and `docs/context/user-requests.md` from the session record |
| `code/` | Work-in-progress snapshots of code that lives elsewhere: the Azimuth run on NEMO and the `celltype-concordance` skill. See `code/README.md` |
| `workflow/` | The Snakemake pipeline (not yet written) |

## Related work outside this folder

- The skills are ClawBio skills, in worktrees under `/Users/mj/Documents/ClawBio-worktrees/`: `paper-celltype-extractor`, `celltype-ontology-mapper`, `celltype-concordance`.
- The brief for `celltype-concordance`: `/Users/mj/Documents/Opencode/docs/superpowers/specs/2026-11-12-celltype-concordance-skill-builder-prompt.md`.
- On NEMO, under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/`: `azimuth_panhuman/` (our cell typing) and `celltype_concordance/` (validation of the concordance skill).
