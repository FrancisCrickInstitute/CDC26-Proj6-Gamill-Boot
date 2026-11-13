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
