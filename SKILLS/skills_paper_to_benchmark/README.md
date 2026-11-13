# paper-to-benchmark

A Claude Code plugin with one skill, `paper-to-benchmark`. Given a paper's PDF (and its Supplementary Information, if any), it writes a benchmark directory containing `background.md` for the agent under test, `ground_truth.md` for the marker, `rubric.toml` derived from the ground truth, and `review_log.md`. Two reviewer agents, whose prompts are in `skills/paper-to-benchmark/agents/`, check the boundary between the background and the ground truth from each side.

## Install

```
/plugin marketplace add FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot
/plugin install paper-to-benchmark@cdc26-proj6-gamill-boot
```

To install from a branch that is not yet merged, append `#<branch>` to the repository.

## Requirements

- Python 3.11 or later for `scripts/rubric_toml.py` and `scripts/rubric_to_toml.py`.
- `pymupdf4llm` for `scripts/pdf_to_markdown.py`, which falls back to `pdftotext` (poppler) when it is not installed.
