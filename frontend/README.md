# ADscape

A small Dash app for exploring the public Alzheimer's disease cortex single-cell
studies catalogued in this project. It shows the Tier 1 and Tier 2 datasets from
[`docs/datasets_studies.csv`](../docs/datasets_studies.csv) in a sortable,
filterable table. Click a GSE accession to read that dataset's
`docs/datasets/<GSE>/background.md` notes.

Layout and Crick styling are adapted from the GeneFunk app.

## Run locally

```bash
cd frontend
uv sync
uv run python app.py        # http://127.0.0.1:8060
```

The app reads `../docs/` directly, so edits to the CSV or background notes show
up on reload. Set `ADSCAPE_DOCS_DIR` to read a different docs folder.

## Tests

```bash
uv run pytest
```
