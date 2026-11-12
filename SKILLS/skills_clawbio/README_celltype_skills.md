# Cell-type skills (ClawBio format)

Two [ClawBio](https://github.com/ClawBio/ClawBio) skills, used to build [`papers/results/meta_data/cell_types/`](../../papers/results/meta_data/cell_types/) and its Cell Ontology mapping.

| Skill | Version | What it does |
|---|---|---|
| [`paper-celltype-extractor`](paper-celltype-extractor/SKILL.md) | 0.1.0 | Audits a study's sources (paper text, every supplementary sheet, deposit metadata, author code) so published cell-type counts are found, reconciled with the text, and every gap is closed or documented. Validates the extraction table. |
| [`celltype-ontology-mapper`](celltype-ontology-mapper/SKILL.md) | 0.2.2 | Maps cell-type labels to Cell Ontology terms as an SSSOM mapping set, with a review queue, curation validation and parent-lineage checks. |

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

## Verification

Checked on a fresh ClawBio `main` with `install_both_skills.patch` applied:

- `agentskills validate` passes for both skills (the check ClawBio's CI runs)
- ClawBio's full test suite plus both skills' tests: **590 passed, 0 failed**
- both demos run through `clawbio.py run … --demo` with exit 0
- both pass all 18 items of the SKILL.md conformance checklist in ClawBio's `AGENTS.md`, plus its repo rules (frontmatter keys, `domain`, no skill README, version read from SKILL.md)

The skills require Python ≥ 3.12 and use only the standard library besides `clawbio.common`. The ClawBio SKILL.md spec page links a JSON schema (`skillmd-v2.0.json`) that currently returns 404, so conformance was checked against `templates/SKILL-TEMPLATE.md`, `AGENTS.md` and the CI validator.

## Use with Claude Code / OpenCode

After installing into a ClawBio checkout, link each skill folder into your skills directory so the agent can load it:

```bash
ln -s "$PWD/skills/celltype-ontology-mapper" ~/.claude/skills/celltype-ontology-mapper
ln -s "$PWD/skills/paper-celltype-extractor" ~/.claude/skills/paper-celltype-extractor
```

Run the scripts with `uv run` from the ClawBio checkout; the system Python may be older than 3.12.
