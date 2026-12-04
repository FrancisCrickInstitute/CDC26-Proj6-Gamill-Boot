# F7: per-cell marker evidence (label-free)

NEMO: `results/sort_audit/fasttrack/evidence/`. Scripts: `scripts/` here, same as `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/evidence/` on the Mac. Rules fixed before any data was read: `scripts/PANELS_AND_RULES.md`. Log: `actions_reasons_log.txt`.

No cell-type label of any kind was read to make these files. Read every table with `keep_default_na=False`: an empty field means "not measured" or "not scored", never 0.

## Files

| File | What it is |
|---|---|
| `evidence.tsv.gz` | One row per deposited nucleus. Studies in the order GSE263468, GSE327289, GSE243292, GSE303823, GSE284141, GSE138852, GSE287652. `READY` says which are in it |
| `panel_used.tsv` | Per study, every panel gene: its detection rate and whether it was kept by the pruning rule |
| `evidence_manifest.tsv` | Studies in `evidence.tsv.gz`, rows, SHA-256 of each per-study file |
| `READY` | Written when GSE263468 and GSE327289 were in; updated when the rest are |
| `check_against_f1.tsv` | `n_counts`, `n_genes`, `pct_mito` compared with F1's independent computation |
| `per_study/<GSE>_evidence.tsv.gz` | The same rows, one file per study |
| `per_study/<GSE>_panel_used.tsv` | As `panel_used.tsv`, plus how each gene was matched and the median rate of the other genes in its panel |
| `per_study/<GSE>_panel_detection_by_library.tsv.gz` | Nuclei with a count above 0 for each panel gene, per library and chemistry |
| `per_study/<GSE>_scrublet_libraries.tsv` | Per library: nuclei, whether Scrublet scored it, its automatic threshold, nuclei flagged |
| `per_study/<GSE>_summary.json` | Checks (integer counts, unique keys), mitochondrial genes found, genes absent or pruned, timings |

## Columns of `evidence.tsv.gz`

| Column | Meaning |
|---|---|
| `cell_key` | `<accession>:<barcode as deposited>` (obs `orig_barcode`), the fast-track join key |
| `library` | obs `sample_id` of the prepared object (for GSE263468 one library is one donor, region, sort fraction and chemistry) |
| `n_counts` | Total raw counts of the nucleus |
| `n_genes` | Genes with at least one count |
| `pct_mito` | 100 × counts on the 13 protein-coding mitochondrial genes / `n_counts`. Empty for GSE327289, whose matrix has no mitochondrial genes |
| `doublet_score` | Scrublet score (scanpy implementation, defaults, `random_state=0`), computed within the nucleus's library. Empty for libraries of fewer than 100 nuclei, for nuclei Scrublet drops (fewer than 3 genes), and where Scrublet failed |
| `doublet_flag` | `true`/`false` at Scrublet's automatic threshold for that library. Empty where there is no score or no threshold could be placed |
| `marker_frac__<class>` | Share of the nucleus's counts on the kept genes of that class's panel (twelve columns, classes as in the fast-track brief section 3). Empty when `n_counts` is 0 |

## Caveats

- **The doublet score is weak exactly where it matters.** Scrublet simulates doublets from random pairs of nuclei in the same library. In a NeuN-sorted library, nearly every simulated pair is neuron with neuron, so a neuron-glia doublet is poorly represented among the simulations and may score low. A low score is not evidence that a nucleus is a singlet. The score is recorded and must never be used as a filter in the sort audit.
- **Marker fractions are shares of counts, not detection calls.** They depend on depth: Drop-seq nuclei of GSE263468 (about 300 genes each) will often have 0 for a class whose panel genes they do express. Compare a nucleus with reference nuclei of the same chemistry (spec 6.4), never with a fixed cut-off.
- **Ambient RNA is in the fractions.** Cortical nuclei carry stray neuronal RNA, so real glia show some neuronal marker fraction. Spec 6.4 handles this by comparing against reference glia from the same preparation.
- **Pruning changes what a column means between studies.** A class whose panel lost genes in one study (`panel_used.tsv`) is measured on fewer genes there, so its fractions are not directly comparable across studies. Within a study every nucleus uses the same genes.
- **What the pruning rule cannot tell apart.** It drops a gene detected in fewer than a tenth as many nuclei as the median of the rest of its panel. That catches a quantification gap (GSE263468, spec 4.4), but would drop a gene expressed by only a small subset of the class in the same way. `panel_detection_by_library` lets either reading be checked.
- **Panels.** No gene is in two panels. Pan-neuronal genes (SNAP25, SYT1) and RBFOX3 (the NeuN sort marker) are in no panel; for "any neuron" take the larger of the two neuron fractions. CSF1R, C3 and DOCK8 in the microglia panel are shared with other myeloid cells. The other-myeloid panel and the non-T genes of the lymphoid panel come from the literature, not from the team's sources. Details: `scripts/PANELS_AND_RULES.md`, `scripts/panel_excluded.tsv`.
- **Nothing is filtered.** Every deposited nucleus has a row, including those with zero counts.

## This run (2026-11-13, panels SHA-256 `e36daadf…`)

All seven studies are in `evidence.tsv.gz`: 891,195 nuclei, keys unique, studies in the order above (`verify_evidence.tsv`). `n_counts`, `n_genes` and `pct_mito` equal F1's independent computation for every nucleus (`check_against_f1.tsv`). No matrix had non-integer or negative counts, and no nucleus had zero counts.

Panel genes pruned by the rule (detection rate against the median of the rest of the panel), and genes absent from the matrix:

| Study | Pruned | Absent from the matrix |
|---|---|---|
| GSE263468 | AQP4 (0.07% vs 4.3%), PLP1 (0.41% vs 9.4%), PDGFRA (0.91% vs 14.1%), TMEM119, CLDN5, ACTA2, NKG7, LUM, COL1A2, FOXJ1 | none |
| GSE327289 | CBLN2, TMEM119 | 16: SLC32A1, SST, PVALB, VIP, LHX6, FCN1, S100A8, S100A9, CD3E, NKG7, MS4A1, KCNJ8, CNN1, LUM, COL1A1, FOXJ1 |
| GSE243292 | FCN1, LUM, FOXJ1 | none |
| GSE303823 | FCN1, S100A9, MS4A1, LUM, FOXJ1 | none |
| GSE284141 | TMEM119, MS4A1, CNN1, LUM, FOXJ1 | none |
| GSE138852 | none | 21, leaving the lymphoid panel with CD247 alone |
| GSE287652 | LUM, FOXJ1 | none |

Things a reader of these numbers needs:

- **GSE263468.** The three gaps of spec 4.4 that sit in these panels (AQP4, PLP1; SNAP25 is in no panel) were caught; PDGFRA, CLDN5 and ACTA2 fell by the same rule, so the OPC, endothelial and mural fractions here rest on 3, 5 and 6 genes. GFAP (1.1% detected) was kept: it is above a tenth of the astrocyte median. One library of 57 nuclei was too small for Scrublet.
- **GSE327289**: no mitochondrial genes, so `pct_mito` is empty; its inhibitory panel is GAD1, GAD2, ADARB2 only.
- **GSE138852**: `pct_mito` is on 11 genes (MT-ATP8 and MT-ND6 are not in its matrix), so it is not quite the same quantity as in the other studies. Its filtered gene set removes most immune and vascular panel genes.
- **Doublet flags are not comparable between studies.** Share of nuclei flagged at Scrublet's automatic threshold: GSE263468 0.23%, GSE327289 0.29%, GSE243292 4.4%, GSE303823 0.08%, GSE284141 2.5%, GSE138852 1.2%, GSE287652 0.23%. The threshold is placed per library from the shape of the simulated scores, and it lands very differently in different studies.
