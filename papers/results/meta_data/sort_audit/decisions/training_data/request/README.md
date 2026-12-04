# Request: what the training-data decision was made from

- The brief, item 4, and the orchestrator's follow-ups of 2026-11-13.
- The earlier agent's work for Pan-human Azimuth and the four Tier 1 studies: `docs/handbacks/1357-resume-pan-human-azimuth-run.md` and `code/nemo/azimuth_panhuman/actions_reasons_log.txt` (entry "TRAINING-CORPUS QUESTION"). Taken as reported; not re-run.
- `geo_dates.txt`: GEO series records (text view) of GSE138852, GSE287652, GSE327289 and GSE268599, fetched 2026-11-13.
- `cellxgene_collections_doi_check.txt`: the CELLxGENE Discover curation API's public collections (406), searched for GSE138852's DOI.
- GitHub code search of `satijalab/pha-training-data` (head b38e1bcb, the commit the earlier agent read) for GSE138852, GSE287652, GSE327289, GSE268599, PRJNA577618, "Grubman": 0 hits each. Its `download/cellxgene_python_download.ipynb` shows the Census brain pool included 'middle temporal gyrus' cells (SEA-AD's tissue).
- `donor_source_excerpts.txt`: tissue-source sentences from each study's paper (`papers/results/<GSE>/<slug>/paper.md`, project repository `main`).
- SEA-AD: Gabitto, Travaglini et al. 2024, Nat Neurosci (donors from the Adult Changes in Thought study and the UW ADRC); the reference file's name and the Allen taxonomy (`../../label_to_class/seaad_mtg/request/`).
