---
type: llm
criteria: ../../rubrics/scrna-self-review.toml
---
Two donors; the donor is the batch. The task stops after annotation, so ignore the DE and pseudobulk parts of the criteria.

The rubric is a copy of `scrna-suite/rubrics/scrna-self-review.toml`, because a `criteria:` path must stay inside its own suite. `tests/test_self_review.py` checks the two files are identical.
