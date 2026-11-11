# Code sources: grubman-2019-entorhinal-atlas (GSE138852)

The paper's Code availability statement reads "Code is available from the authors by reasonable request". The authors' own analysis scripts are therefore not public and none are in this directory. The two repositories below are third-party tools that the Methods link to; they were cloned so that the paper's wording can be mapped to function arguments. Neither contains the authors' calls or parameter values. Nothing in either clone was executed.

| Repository | URL | Commit | Pin | Clone options |
|---|---|---|---|---|
| `CellRouter/` | https://github.com/edroaldo/CellRouter | e6fabdd9ba9a64783311a228b97148c9800eff3b (master, commit dated 2018-12-14) | Pinned by paper by date only ("as of 14 December 2018", Methods and Reporting Summary). The default-branch HEAD on 2026-11-10 is this same commit, the last one on or before that date, so no separate checkout was needed. | `git clone --filter=blob:limit=1m` (partial clone, full commit history; blobs over 1 MB that the working tree needs were fetched on checkout; 122 MB on disk) |
| `vireo-manual/` | https://github.com/huangyh09/vireo-manual | 0e40ea542889d23d9d5c4c3b616c5016492c10a7 (master, commit dated 2019-07-15) | Not pinned by paper; default-branch HEAD on 2026-11-10. The paper names vireo 0.1.2 and cellSNP 0.1.6 but no commit of this manual. Earlier commits exist from 2018-12-22 and 2019-01-17; which state the authors followed is not stated. | `git clone --filter=blob:limit=1m` (partial clone, full commit history; 28 MB on disk) |

Not fetched:

- The authors' analysis code (not public).
- The cellSNP SNP list on SourceForge (https://sourceforge.net/projects/cellsnp/files/SNPlist/): reference data, not code.
- The Lake et al. processed expression data (https://hemberg-lab.github.io/scRNA.seq.datasets/human/brain/): data, not code.
- The web application at http://adsn.ddnetbio.com: not a code repository.
- No sequencing data were downloaded.


Delivery note (2026-11-11): the clone of `CellRouter` is a third-party tool, not the authors's analysis code, and was left out of this folder; re-clone it from the URL and commit above if needed.


Delivery note (2026-11-11): the clone of `vireo-manual` is a third-party tool, not the authors's analysis code, and was left out of this folder; re-clone it from the URL and commit above if needed.
