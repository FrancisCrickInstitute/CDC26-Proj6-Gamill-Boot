# Code sources for diaz-riano-2026-refractory-epilepsy

- https://github.com/jidiaz/scRNASeq-RefractoryEpilepsy_Colombia — commit 3c516dd6e3bfabc8081c9cc591547ba9fb2a95bc (last commit dated 2026-07-23) — default-branch HEAD on 2026-11-11; the paper does not pin a release, tag or commit — `git clone --depth 1` (no blob filter; 14 MB). Authors' own analysis scripts (QC, pseudobulk, ComBat-seq, DESeq2, enrichment, CellChat, figure scripts) plus per-cell annotation tables in Metadata/.
- https://github.com/mvrobles/scRANGE — commit acc56691160ad5b5cf9459f9d524b64fc84f9de9 (last commit dated 2026-06-22) — default-branch HEAD on 2026-11-11; the paper does not pin it (cites Robles et al., 2024 bioRxiv) — `git clone --depth 1` (no blob filter; 16 MB). Co-author's repository; src/correlations/compute_correlations.py is the cell-type classification by correlation with Human Protein Atlas profiles that the Code Availability statement points to. Other algorithms in it (kMST, AE-GMM, scDCC clustering) are not used in this paper.

Both clones were read only; nothing in them was executed.
