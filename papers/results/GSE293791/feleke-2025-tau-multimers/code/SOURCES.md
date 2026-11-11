# Code sources: feleke-2025-tau-multimers (GSE293791)

Cloned on 2026-11-11; both remote HEADs re-checked with `git ls-remote` on 2026-11-11 and unchanged. Read only; nothing from either clone was executed.

| Repository | URL | Commit | Pin | Clone options | Linked from |
|---|---|---|---|---|---|
| `tauPLA/` | https://github.com/rahfel/tauPLA | cf412c9ab2be7a90177ce5feb6714bbc9a5516fd (2025-04-17, "Update README.md") | Not pinned by the paper; default-branch (`main`) HEAD on 2026-11-11. No tags or releases. | `git clone --depth 1` | Paper, "Code and data availability" and "Data availability" |
| `VPA/` | https://github.com/rahfel/VPA | 1ab5f6a70458a1c9c4dad33ca1d4b17e84460d1a (2023-10-24) | Pinned, but by the `tauPLA` README (permalink to `Codes/LDSC_ANALYSIS.R#L1-L50`), not by the paper. This commit is also the default-branch HEAD. | full `git clone`, then `git checkout 1ab5f6a…` | `tauPLA/README.md`, section "Genetic Enrichment and Association" |

Notes

- `tauPLA` holds a README and one script, `Codes/Mapping_Count_Generation.R` (35 lines: one Cell Ranger command and one CellBender command, written as shell inside an `.R` file). The README sections for quality control, pathway enrichment and pseudotime have no script behind them ("can be found here:" followed by nothing, or an empty link). There is no code in the repository for QC filtering, doublet removal, normalisation, integration, clustering, annotation, differential expression, enrichment or pseudotime.
- `VPA` is the repository of a different study by the same first author (bulk RNA-seq of valproate-exposed mouse pups). Only `Codes/LDSC_ANALYSIS.R` is pointed to from `tauPLA`. That script names a different GWAS (`SavageJansen_2018.sumstats.gz`) and a different gene-set file, so it shows the LDSC set-up the author used, not the exact run for this paper. The other VPA scripts (`GSEA_OVERREPRESENTATION_ANALYSIS.R`, `DWLS_ deconvolution.R`, `Differential_Expression_Alternative_Splicing.R`) are not linked from the paper or from `tauPLA` and were not used as sources.
- The paper text says "Supplementary materials including full tables" are in the GitHub repository; the `tauPLA` clone contains no tables. The supplementary tables used here are the journal files (MOESM2 to MOESM5).
- The LDSC software page named in the Methods (https://github.com/bulik/ldsc) is a third-party tool, not the paper's code, and was not cloned.
- No sequencing data were downloaded.
