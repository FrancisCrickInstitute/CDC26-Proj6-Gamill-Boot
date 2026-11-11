# Code sources

- https://github.com/eturkes/acosta-organoid-scRNAseq — commit ab166ea322911cf328b4885e29ddb66311e455ae (tag v1.0.0) — pinned by paper (Code availability and ref. 130 cite "eturkes/acosta-organoid-scRNAseq: v1.0.0", Zenodo DOI 10.5281/zenodo.15084587) — `git clone --filter=blob:limit=1m --no-checkout` then `git checkout v1.0.0`, cloned 2026-11-11. Default-branch HEAD on 2026-11-11 is dc364fb8fb1d1a1bcf80dfe97540ceb53c5f67b4 (tag v1.0.1), not used.

Notes:
- The paper also prints the URL as `github.com/eturkes/acosta-organoidscRNAseq` (no hyphen, a line-break artefact); that URL does not resolve. It is the same repository.
- The Zenodo record 10.5281/zenodo.15084587 is the v1.0.0 release of this repository plus lipidomic data; it was not downloaded because the GitHub tag is the same code.
- The repository holds code only. Its `data/` and `results/` are symlinks into a `storage/` folder that the README says is distributed via Dropbox (processed data, gene lists, Bhaduri 2020 reference, cached results); that folder was not fetched. Files the code reads from it (marker gene list TSV, `RNAscope-genes.tsv`, `Pathways_forEmir_091522_101222.xlsx`, g:Profiler GMT files) were therefore not inspected.
- Nothing in the clone was executed.
