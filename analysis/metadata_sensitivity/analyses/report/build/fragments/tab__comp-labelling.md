[]{#tbl-comp-labelling}

| Pool | Data | Pair | Shared donors | Pearson r, ten effects | Same sign (of 10) | Largest difference (log2) | Classes whose difference interval excludes 0 |
|------------|--------------|--------------------|--------|----------|--------|----------|------------|
| ALL | sorted excluded | ClawBio vs custom | 79 | 0.92 | 7 | 0.22 | 4 |
| ALL | sorted excluded | ClawBio vs fable5.1 | 79 | 0.88 | 8 | 0.44 | 3 |
| ALL | sorted excluded | custom vs fable5.1 | 79 | 0.91 | 7 | 0.28 | 1 |
| ALL | sorted included | ClawBio vs custom | 107 | 0.96 | 9 | 0.19 | 1 |
| ALL | sorted included | ClawBio vs fable5.1 | 107 | 0.90 | 10 | 0.38 | 1 |
| ALL | sorted included | custom vs fable5.1 | 107 | 0.92 | 9 | 0.27 | 2 |
| excGSE263468 | sorted excluded | ClawBio vs custom | 50 | 0.91 | 7 | 0.47 | 4 |
| excGSE263468 | sorted excluded | ClawBio vs fable5.1 | 50 | 0.99 | 9 | 0.10 | 0 |
| excGSE263468 | sorted excluded | custom vs fable5.1 | 50 | 0.93 | 8 | 0.38 | 5 |
| excGSE263468 | sorted included | ClawBio vs custom | 73 | 0.82 | 8 | 0.29 | 3 |
| excGSE263468 | sorted included | ClawBio vs fable5.1 | 73 | 0.95 | 10 | 0.15 | 1 |
| excGSE263468 | sorted included | custom vs fable5.1 | 73 | 0.84 | 8 | 0.28 | 3 |

: **Table 5.3.** Composition: agreement between the three teams' labels on the same donors.

::: {.tablenote}
Differences between labellings with 95% intervals from a paired bootstrap of donors (the same donors drawn for both labellings), 1,000 resamples (B3 `labelling_comparison.tsv`). The pairs share donors; each team ran its own quality control, so they kept different nuclei. Table file: `analyses/report/tables/tab5-3_comp-labelling.tsv`.
:::
