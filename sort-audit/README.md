# Sort audit

Testing whether sorted single-cell brain datasets contain what their authors say they contain, using blind cell typing. Part of Crick Data Challenge 2026, Project 6. Owner: Mrinal Joshi.

- **Negative sort test (purity):** does a sorted dataset contain cell populations other than the one it was sorted for?
- **Positive sort test (completeness):** did the sort capture the whole population, judged against the same population picked out computationally from a pool of unsorted studies?

## Status

Design stage. The pipeline does not exist yet; `code/` holds work-in-progress snapshots of two pieces it will use. Research for the spec is in progress; the spec will be written to `docs/spec/` and reviewed by Mrinal before an implementation plan is made. `docs/log.md` records what has been done and when.

## Layout

| Path | What it holds |
|---|---|
| `docs/context/project-context.md` | The project, the idea and where everything is. Every agent reads this first |
| `docs/context/nemo-facts.md` | What was observed on the NEMO cluster, for when it cannot be reached |
| `docs/context/user-requests.md` | Mrinal's requests, verbatim |
| `docs/prompts/briefs/` | Briefs written before this package existed (the `celltype-concordance` skill brief) |
| `docs/prompts/research/` | The briefs written for the research agents |
| `docs/prompts/dispatched/` | Every message sent to a sub-agent, verbatim, in order |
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
