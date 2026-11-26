# Findings across all broad cell types

The completed exploratory analysis found **4,849 gene–cell-type hits across 3,675 distinct genes**, using FDR < 0.05 within each model. Ten broad cell types had enough support. Ependymal cells and unresolved neurons did not. The primary models used 308,077 cells from the canonical Fable integration, aggregated into donor/pool profiles; there was no downsampling.

## Counts and study sensitivity

| Cell type | Studies | FDR hits | Higher | Lower | Conservative shortlist |
|---|---:|---:|---:|---:|---:|
| Excitatory neurons | 4 | 1,570 | 706 | 864 | 75 |
| Astrocytes | 6 | 816 | 376 | 440 | 189 |
| Endothelial cells | 5 | 655 | 345 | 310 | 1 |
| Oligodendrocytes | 5 | 597 | 230 | 367 | 45 |
| Inhibitory neurons | 5 | 566 | 201 | 365 | 14 |
| Microglia/PVM | 6 | 504 | 237 | 267 | 60 |
| OPCs | 5 | 124 | 62 | 62 | 1 |
| Mural cells | 4 | 17 | 13 | 4 | 0 |
| Fibroblasts | 4 | 0 | 0 | 0 | 0 |
| T/NK cells | 2 | 0 | 0 | 0 | 0 |

The conservative shortlist contains **385 gene–cell-type results, representing 371 genes**. It requires FDR < 0.05 both within the primary cell-type model and across all primary gene–cell-type tests, plus same-direction FDR < 0.05 after every study omission, with at least three studies. Of these 385 results, 149 also pass FDR in the same direction in the strict clinical AD sensitivity.

Separate global BH correction yields 4,325 gene–cell-type discoveries. Global BH is not nested within per-cell-type BH: a gene can pass one and not the other. The headline 4,849 count uses within-model correction consistently. Counts reflect statistical power and input composition; they do not rank biological importance.

## Findings to prioritize

1. **Astrocytes have the largest study-robust shortlist.** Of 816 hits, 189 survive every study-removal fit and both primary corrections. NPNT increases (log2 fold change +2.275; within-model FDR 0.000035), while PIK3C2A decreases (−0.782; FDR 0.000015). Both pass every omission (maximum FDR 0.000768) and strict clinical AD (FDR 0.00744). Both lose FDR support in the two-study age/sex complete-case analysis, despite retaining direction. They are strong follow-up candidates, not fully covariate-robust conclusions.

2. **NFKBIA is a shared signal, with stronger study-removal support outside endothelium.** It increases in all ten fitted cell types and passes within-model FDR in seven. Astrocytes show +0.744 (FDR 0.00111; maximum omission FDR 0.0220), and oligodendrocytes +1.012 (FDR 0.00558; maximum omission FDR 0.0189). Endothelial significance remains sensitive to Estrella removal. Astrocyte NFKBIA passes strict clinical AD (FDR 0.0226); oligodendrocyte NFKBIA narrowly misses (0.0516). Neither passes the limited age/sex complete-case sensitivity. Thus the shared direction is clearer than an age/sex-independent disease claim.

3. **BST2 in broad Microglia/PVM is a strong follow-up candidate.** Expression increases by +1.152 log2 fold change, with within-model FDR about 0.000029. It passes every study omission (maximum FDR 0.0205), strict clinical AD (0.00198), and the two-study age/sex sensitivity (0.00177). The broad population includes perivascular macrophages; subtype composition and annotation remain possible contributors.

4. **NEK3 is more stable than NFKBIA in the endothelial model.** NEK3 decreases by −0.995 log2 fold change (FDR 0.00195). It is the only endothelial hit passing the conservative shortlist, including every omission (maximum FDR 0.0398), strict clinical AD (0.0439), and the two-study age/sex sensitivity (0.0148). This is an exploratory finding outside the registered-claim panel.

5. **Excitatory neurons have the most primary hits, but fewer survive study removal.** There are 1,570 hits and 75 shortlisted results. SCN7A increases by +0.874 (FDR 0.000619), passes every omission (maximum FDR 0.0241), and strict clinical AD (0.000561). Its one-study age/sex sensitivity does not pass FDR. Broad neuron subtype mixtures could contribute to apparent changes.

## Pathway patterns

An exploratory Hallmark over-representation analysis found **30 significant tests**, all among increased genes, after BH correction across 1,000 cell-type/direction/pathway tests. Each background contains only genes tested in that cell type. The frozen library is `MSigDB_Hallmark_2020`, downloaded from [Enrichr](https://maayanlab.cloud/Enrichr/).

- The **TNF-alpha signalling via NF-kB signature** is enriched in endothelial cells (FDR 0.0000795), excitatory neurons (0.00868), OPCs (0.0157), and astrocytes (0.0348). This supports a shared inflammatory-response hypothesis beyond NFKBIA alone.
- **Astrocytes** also show inflammatory-response (0.00237), interferon-gamma-response (0.0120), and extracellular-matrix-associated EMT signature enrichment (0.000471). The EMT label does not establish a cell-fate transition.
- **Microglia/PVM** show unfolded-protein-response (0.0157) and interferon-alpha-response (0.0296) enrichment.
- **Endothelium** shows MYC-target (V1: 2.08e-8), mTORC1 (0.0000795), complement (0.0383) and inflammatory-response (0.0387) enrichment. Many endothelial gene hits are sensitive to study removal, so these pathway signals need the same sensitivity check.

These are signature overlaps, not proof of pathway activation or causation. No decreased-gene set passed this Hallmark screen; that does not mean decreased genes lack biological structure. Pathway enrichment was not repeated after each study omission.

## Scope and checks

Cases combine AD, EOAD, DSAD and preclinical AD neuropathology. Other neurodegenerative diseases and pathological aging are excluded. The models use raw counts, donor/pool replication and study–region adjustment. The primary models do not adjust for age/sex. Exact definitions and minimum support rules are in [METHODS.md](METHODS.md).

The broad Microglia/PVM definition includes PVM and has no author-label restriction. Its 504 hits therefore do not directly replace the 44 hits from the earlier exact-author microglia model. Capillary cells are included once under broad endothelium. They are not a separate overlapping model in these totals. The registered claims and Sankey remain unchanged.

All 82 downloaded worker output files passed SHA-256 verification. The original broad endothelial and oligodendrocyte effects were reproduced within 1e-8. There were 78 completed fits and 11 explicit untestable model slots. Study-removal checks reuse data and do not constitute independent replication. Study adjustment cannot eliminate all region, enrichment, cell-subtype or covariate confounding.

## Outputs

- [Hit-count figure](results/all_cell_types_hits.png) · [PDF](results/all_cell_types_hits.pdf)
- [Pathway figure](results/hallmark_patterns.png) · [PDF](results/hallmark_patterns.pdf)
- [All hits](results/all_hits.csv)
- [Conservative shortlist](results/study_robust_shortlist.csv)
- [Cell-type counts](results/cell_type_summary.csv)
- [All Hallmark tests](results/hallmark_enrichment.csv)
- [Untestable models](results/untestable_models.csv)

Reproduce summaries with `python3 report.py`, `uv run --with scipy --with pandas --with numpy python enrichment.py`, and `python3 plot_pathways.py` from this directory. `fetch.py` verifies remote results. The source job and output receipts are preserved locally; existing runs must not be overwritten.
