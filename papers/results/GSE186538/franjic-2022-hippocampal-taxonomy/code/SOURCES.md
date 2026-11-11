# Code sources

- https://github.com/sestanlab/Hippocampus — commit d17dcd235e87b7baf0876d90c6e91259d096b3cc (commit date 2021-11-19) — default-branch HEAD on 2026-11-11; the paper does not pin a release, tag or commit — `git clone --depth 1 --filter=blob:limit=1m` into `code/Hippocampus/`.

Not cloned: scrublet, AUCell, umap, STAR (STARsolo) — third-party tools named in the Key Resources Table, not the authors' analysis code.

Note: the repository holds figure-level scripts only. It does not contain the human, macaque or pig preprocessing, clustering and annotation pipeline that produced the objects the scripts load (`HIPEC.final.seu.01172021.rds`, `*_DG_seu.rds`, `FourReg.*.final.01172021.rds`), nor the scripts the README names `subset.all.R` (down-sampling, Fig. 3A) and `calc.marker.cellregion.R` (per-region marker tables, Fig. 4B/D/F).
