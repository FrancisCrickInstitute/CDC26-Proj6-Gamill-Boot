# Code snapshots

Copies of code that lives somewhere else, taken so that there is a record on GitHub. Both were being worked on by an agent when the snapshot was taken, at 2026-11-13 09:12 UTC. Treat them as work in progress: neither has been run or reviewed by the orchestrating agent.

| Folder | What it is | Where the working copy is | State at the snapshot |
|---|---|---|---|
| `nemo/azimuth_panhuman/` | The scripts, job logs and input inspection for the Pan-human Azimuth cell-typing run on NEMO | `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/` | Environment built (job 63930771). `02_annotate.py` written at 09:04 UTC. No study annotated yet. `LISTING_AT_SNAPSHOT.txt` is the folder listing at that moment |
| `skills/celltype-concordance/` | The `celltype-concordance` ClawBio skill: per-cell comparison of authors' and our cell-type labels on Cell Ontology terms, per-class Jaccard with donor-level confidence intervals | `/Users/mj/Documents/ClawBio-worktrees/celltype-concordance/skills/celltype-concordance/`, branch `feat/celltype-concordance`, based on `celltype-ontology-mapper` 0.2.2 (commit `09e2c611`) | Not yet committed in its own repository. Tests, demo data and `SKILL.md` exist. Not yet validated on NEMO |

The two skills it builds on, `paper-celltype-extractor` and `celltype-ontology-mapper`, are on the branch `cell-type-ontology-mapping` under `SKILLS/skills_clawbio/`.

`nemo/azimuth_panhuman/inspect/inputs_inspection.json` was produced by a reader that takes column names and a whitelist of sample-level fields only. It does not contain the authors' cell-type labels.

When each piece is finished, the finished version replaces the snapshot: the skill moves to `SKILLS/skills_clawbio/celltype-concordance/`, and the NEMO scripts become rules in `workflow/`.
