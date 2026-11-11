# Code sources: zhu-2024-parkinson-pfc

The paper (Zhu et al. 2024, Sci. Transl. Med. 16, eabo1997) links **no analysis code of its own**. It has no code-availability statement; the "Data and materials availability" paragraph names only data accessions (GEO GSE202210, ProteomeXchange/PRIDE PXD030142). The supplement mentions "a custom R script" for the proteomic statistics, which is not public.

The only code repository linked anywhere in the text is a third-party tool, named with a version in the Methods (section "Cell-cell communication analysis by CellphoneDB"). It was cloned so that the tool's behaviour at the stated version can be read where the paper says "all other parameters were left as default". It is not the authors' workflow.

| Repository | URL | Commit | Pinned? | Clone options |
|---|---|---|---|---|
| cellphonedb (third-party tool, not authors' code) | https://github.com/Teichlab/cellphonedb | 08a187a6f29fa749a18ee9018ce55a3fbcd170ac (tag v2.0.0) | pinned-by-paper (Methods give "v2.0.0") | `git clone --depth 1 --branch v2.0.0 --filter=blob:limit=1m`, on 2026-11-10 |

Notes:
- `find_links.py` did not list this URL or the GEO accession, because the PDF conversion split the URL ("https:// github.com/...") and lower-cased the accession ("GSe202210"). Both were found by reading the text.
- No Zenodo or figshare code archive is cited.
- No sequencing or proteomic data were downloaded.
- Nothing in the clone was executed; it was read only.


Delivery note (2026-11-11): the clone of `cellphonedb` is a third-party tool, not the authors's analysis code, and was left out of this folder; re-clone it from the URL and commit above if needed.
