# SKILLS: three alternative scRNA-seq skill sets

This branch brings together the three skill sets used to re-analyse Alzheimer's disease
sc/snRNA-seq datasets. All three are published through the repository marketplace
(`.claude-plugin/marketplace.json`, marketplace name `cdc26-proj6-gamill-boot`).

| Arm | Plugin | Folder | Origin branch |
|---|---|---|---|
| Best practices (agent-written, unguided) | `scrnaseq-best-practices` | `skills_fable5.1/` | `claude/scrnaseq-best-practices-384bf8` |
| Custom (human-guided, opinionated) | `scrnaseq-custom` | `skills_custom/` | `skill_custom` |
| ClawBio (third-party library) | `clawbio` (upstream, pinned to `c0fd951`) | `skills_clawbio/` (prompts only) | `skill_clawbio` |

Install one or more of them in Claude Code:

```
/plugin marketplace add FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot#SKILLS
/plugin install scrnaseq-best-practices@cdc26-proj6-gamill-boot
/plugin install scrnaseq-custom@cdc26-proj6-gamill-boot
/plugin install clawbio@cdc26-proj6-gamill-boot
```

If you already have ClawBio from its own marketplace (`clawbio@clawbio`), install only one
of the two copies so that skills are not duplicated. The pinned copy here matches the
version reviewed in `comparison/`.

## Comparison

- `comparison/skills_comparison_report.md` and `.html`: differences in approach and
  framework, and technical and biological (AD) blindspots per arm, with recommendations.
- `comparison/session_logs/`: Claude Code `.jsonl` transcripts of the sessions that produced
  the merge and the report, including subagent transcripts.
