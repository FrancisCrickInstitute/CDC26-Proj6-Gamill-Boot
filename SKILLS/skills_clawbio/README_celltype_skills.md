# Cell-type skills (ClawBio format)

Three [ClawBio](https://github.com/ClawBio/ClawBio) skills. The first two were used to build [`papers/results/meta_data/cell_types/`](../../papers/results/meta_data/cell_types/) and its Cell Ontology mapping. The third compares two cell-type labellings of the same cells, which is how the sort audit (`papers/results/meta_data/sort_audit/`) measures agreement between a paper's labels and ours.

| Skill | Version | What it does |
|---|---|---|
| [`paper-celltype-extractor`](paper-celltype-extractor/SKILL.md) | 0.1.0 | Audits a study's sources (paper text, every supplementary sheet, deposit metadata, author code) so published cell-type counts are found, reconciled with the text, and every gap is closed or documented. Validates the extraction table. |
| [`celltype-ontology-mapper`](celltype-ontology-mapper/SKILL.md) | 0.2.2 | Maps cell-type labels to Cell Ontology terms as an SSSOM mapping set, with a review queue, curation validation and parent-lineage checks. |
| [`celltype-concordance`](celltype-concordance/SKILL.md) | 0.1.0 | Compares two cell-type labellings of the same cells, cell by cell, on Cell Ontology terms: what each cell was called on each side and how the two relate (same, finer, coarser, different), every cell accounted for, and per-class Jaccard indices with donor-level confidence intervals. Uses `celltype-ontology-mapper`. |

The folders here are copies of the skill folders. **They import ClawBio's shared helpers (`clawbio.common`), so run them from a ClawBio checkout**, installed with one of the patches below.

## Install into ClawBio

The patches were made against ClawBio `main` at `a4a8c728`.

```bash
git clone https://github.com/ClawBio/ClawBio.git && cd ClawBio
git apply --index <this repo>/SKILLS/skills_clawbio/patches/install_both_skills.patch
uv sync
uv run python clawbio.py run celltype-extract --demo
uv run python clawbio.py run celltype-map --demo
```

`install_both_skills.patch` adds both skills, registers them in `clawbio/cli.py` (`celltype-extract`, `celltype-map`), regenerates the skill catalog and documents the mapper's optional ontology download in `docs/data-handling.md`.

To contribute upstream, ClawBio asks for one skill per pull request. Apply each skill's commits to its own branch instead:

```bash
git checkout -b feat/celltype-ontology-mapper main
git am <this repo>/SKILLS/skills_clawbio/patches/celltype-ontology-mapper/*.patch
git checkout -b feat/paper-celltype-extractor main
git am <this repo>/SKILLS/skills_clawbio/patches/paper-celltype-extractor/*.patch
```

The two series conflict only in `clawbio/cli.py` (both add a registry entry at the same place) and the generated catalog files; keep both entries and re-run `python scripts/generate_catalog.py`.

`celltype-concordance` builds on the mapper, so its patches apply on top of the mapper's series, on ClawBio `main` at `a4a8c728`:

```bash
git checkout -b feat/celltype-concordance main
git am <this repo>/SKILLS/skills_clawbio/patches/celltype-ontology-mapper/*.patch \
       <this repo>/SKILLS/skills_clawbio/patches/celltype-concordance/*.patch
uv sync
uv run python clawbio.py run celltype-concordance --demo
```

Checked: on a fresh `a4a8c728`, those nine patches give a tree identical to the commit the skill was validated at (`a0dc927c`, tree `9c18c026`). The one warning `git am` prints, about trailing whitespace, comes from a tab-separated test fixture and is expected. `install_both_skills.patch` does not include this skill.

## Verification

Checked on a fresh ClawBio `main` with `install_both_skills.patch` applied:

- `agentskills validate` passes for both skills (the check ClawBio's CI runs)
- ClawBio's full test suite plus both skills' tests: **590 passed, 0 failed**
- both demos run through `clawbio.py run … --demo` with exit 0
- both pass all 18 items of the SKILL.md conformance checklist in ClawBio's `AGENTS.md`, plus its repo rules (frontmatter keys, `domain`, no skill README, version read from SKILL.md)

The skills require Python ≥ 3.12 and use only the standard library besides `clawbio.common`. The ClawBio SKILL.md spec page links a JSON schema (`skillmd-v2.0.json`) that currently returns 404, so conformance was checked against `templates/SKILL-TEMPLATE.md`, `AGENTS.md` and the CI validator.

### `celltype-concordance`

Checked at `a0dc927c`:

- its tests on NEMO, Python 3.12.3 (Slurm job 63970488): **129 passed, 0 failed**; the mapper's tests in the same job: 54 passed
- on a Mac, Python 3.13, with ClawBio's own tests: **669 passed, 6 skipped, 2 expected failures, 0 failed**; `agentskills validate` passes; all 18 conformance items present
- the demo reproduces every planted number (cell accounting, agreement on both denominators, the planted oligodendrocyte and precursor swap)
- the confidence intervals were checked by simulation over 276 scenarios, 2,000 replicates each, in `validation/full_run_2026-11-13/`. The primary interval (Wilson, corrected for donors of unequal size) is inside the nominal range in 79 of the 90 scenarios that resemble our studies. Its misses are confined to true Jaccard near 0.99 with strong donor effects, where the report also prints a donor-level interval and says to quote it
- a real-data smoke test on GSE263468, the authors' fine labels against their own major classes, 424,528 nuclei: broad agreement 0.9996, fine 0.932. The 28,774 cells that did not roll up all trace to two gaps in the Cell Ontology hierarchy (`pvalb GABAergic interneuron` is not under `cerebral cortex GABAergic interneuron`; `brain vascular cell` has no subtypes), which the skill's Gotchas describe

Not yet tested: Python 3.14.

## Use with Claude Code / OpenCode

After installing into a ClawBio checkout, link each skill folder into your skills directory so the agent can load it:

```bash
ln -s "$PWD/skills/celltype-ontology-mapper" ~/.claude/skills/celltype-ontology-mapper
ln -s "$PWD/skills/paper-celltype-extractor" ~/.claude/skills/paper-celltype-extractor
ln -s "$PWD/skills/celltype-concordance" ~/.claude/skills/celltype-concordance
```

Run the scripts with `uv run` from the ClawBio checkout; the system Python may be older than 3.12.
