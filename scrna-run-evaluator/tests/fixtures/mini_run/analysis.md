# Mini dataset analysis: plan and notes

Synthetic fixture for the evaluator tests. Four donors (two ctrl, two case), one library each.

## Notes and decisions

- Doublets: Scrublet per donor plus a common score cut of 0.25.
- DE: pseudobulk sums per donor and cell type, PyDESeq2 Wald test, design `~group`. Donor-cell-type
  sums from fewer than 10 nuclei are dropped.
- **Job 1234567 failed** at `sc.pp.neighbors` (non-contiguous array); fixed in
  `scripts/01_analysis.py` and resubmitted as job 1234568.

## Results

Full tables are on the cluster under `/remote/project/mini/results`: `annotated.h5ad`,
`de/<type>__<contrast>.csv` (3 tables, all tested genes), `umap.png`. Copies of the small tables are
in `outputs/composition_per_donor.csv`, `outputs/de_summary.csv` and `outputs/top_markers.txt`.

- **Nuclei.** 1,600 in the input; 100 removed as doublets; 1,500 kept.
- **Cell types** (kept nuclei): neurons 1,040; astrocytes 360; microglia 100.
- **Differential expression.** case vs ctrl: 5 genes in astrocytes, 1 in microglia, 4 in neurons.
  The late vs ctrl neuron contrast was skipped (one donor).
