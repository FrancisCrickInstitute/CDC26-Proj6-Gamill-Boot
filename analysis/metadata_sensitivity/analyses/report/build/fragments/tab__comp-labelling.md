[]{#tbl-comp-labelling}

| Pool | Pair | Shared donors | r of the six effects | Same sign (of 6) | Largest difference (log2) | Classes differing at q < 0.05 |
|------------|--------------------|--------|--------|--------|----------|------------------------------|
| excGSE263468 | ClawBio − custom | 50 | 0.97 | 5 | 0.35 | GABAergic, OPC and Microglia (+PVM) |
| excGSE263468 | ClawBio − fable5.1 | 50 | 1.00 | 6 | 0.07 | none |
| excGSE263468 | custom − fable5.1 | 50 | 0.98 | 5 | 0.27 | GABAergic |
| ALL | ClawBio − custom | 79 | 0.99 | 6 | 0.11 | none |
| ALL | ClawBio − fable5.1 | 79 | 1.00 | 6 | 0.05 | none |
| ALL | custom − fable5.1 | 79 | 1.00 | 6 | 0.08 | none |

: **Table 5.3.** Composition: agreement between the three teams' labels on the same donors (six-class basis).

::: {.tablenote}
Differences from limma on each unit's log-ratio difference between two labellings, with moderated-t intervals; BH over the six classes. The labellings share donors; each team ran its own quality control. Table file: `analyses/report/tables/tab5-3_comp-labelling.tsv`.
:::
