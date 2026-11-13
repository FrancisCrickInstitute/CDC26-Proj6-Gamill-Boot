---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2270
dispatched: 2026-11-13T11:47Z
agent: general
description: F1 note: author label values
background: True
follow_up_to: ses_e2b48855bffeclguRjGdiPETMf
---
Two short notes; carry on with what you are doing.

1. A table of every authors' label value per study already exists, written earlier by another agent from the same sidecar files you are reading: `/Users/mj/Documents/Opencode/cdc26-sort-audit/config/ingest/author_label_values.tsv` (read its `README.md` beside it; it is provisional and unchecked against the deposits). Its `is_author_label` column marks which column per study it treated as the authors' label. Use it as a cross-check on your own extraction, and say in your `README.md` where the two differ.
2. Another agent is now making the definitive mappings of the Azimuth, SEA-AD, authors' and team vocabularies to the twelve broad classes. It will read your `harvest/vocab_to_class.tsv` for the team vocabularies, so please write that file early, as soon as you have the distinct values with their counts, even before the mapping column is final. Yours stay provisional; nothing about your deliverable changes.
