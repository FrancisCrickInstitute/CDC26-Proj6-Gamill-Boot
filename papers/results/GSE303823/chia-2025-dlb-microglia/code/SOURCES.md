# Code sources: chia-2025-dlb-microglia

- https://github.com/JinmiaoChenLab/NNI_paper — commit 74a1a4c0eb987b6004d1471d68244027b2f7ca5f (committed 2025-07-16) — default-branch HEAD on 2026-11-11; the paper (ref. 98, "Github; 2025") names the repository but pins no release, tag or commit — `git clone --depth 1 --filter=blob:limit=1m` (repository is 15 small R scripts, nothing was filtered out).

Notes:
- `find_links.py` on `paper.md` did not detect the GitHub or Zenodo links because the PDF text breaks them with spaces ("https:// github. com/ Jinmi aoChe nLab/ NNI_ paper", "https:// zenodo. org/ recor ds/ 11107 597"); both were read by hand from the Data availability statement.
- Zenodo record 10.5281/zenodo.11107597 (ref. 97) is described by the paper as "the processed snRNA-seq data", i.e. data, not code. It was not downloaded.
- The scripts are a revision-stage set (`setwd("/scbio7/mengwei/NNI_brain/revision/...")`) and load intermediate objects not in the repository (`../../data/rna_list.rds`, `rna_annotated.rds`, `01_DEG_*_bulk.txt`, `05_*_selected.txt`, `pub/*.txt`). Nothing was executed.
