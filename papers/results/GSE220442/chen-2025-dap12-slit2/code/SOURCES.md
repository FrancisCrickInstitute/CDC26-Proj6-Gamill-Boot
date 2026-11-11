# Code sources: chen-2025-dap12-slit2

- https://github.com/lifan36/Chen-et-al-Dap12-2025 | commit b2e21cc555c5d1951abda087b5aab81baa6a8bd1 (last commit dated 2023-10-23, "Create README.md") | default-branch (`main`) HEAD on 2026-11-10; the paper's Code availability statement names the repository but pins no release, tag or commit | cloned with `git clone --depth 1` into `code/Chen-et-al-Dap12-2025/`; read only, nothing executed.

Notes:

- The repository URL is printed in the PDF with a space between every character, so `find_links.py` does not report it; it was taken by hand from the "Code availability" paragraph of `paper.md`.
- The repository holds four R scripts (`Step1_Dap12_DF_1stRound.R`, `Step2_Dap12_DF_2ndRound.R`, `Step3_Dap12_integration.R`, `Step4_Dap12_annotation.R`) and a README. They cover the mouse hippocampal snRNA-seq (GEO GSE246090) from per-sample ambient correction to cell-type annotation, for nine samples in three genotype groups. The paper analyses twelve samples in four genotype groups.
- No code is linked for the spatial transcriptomic analysis of GSE220442 (Fig. 7E), the bulk RNA-seq, the subclustering, the genotype differential expression, the enrichment analyses or the cell-cell communication analysis.
- No Zenodo or figshare archive is linked. No sequencing data were downloaded.
