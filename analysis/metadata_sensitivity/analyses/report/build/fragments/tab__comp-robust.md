[]{#tbl-comp-robust}

| Result | Labelling | Interaction (log2) | q within · pool-wide | Leave one donor out: estimate range | Largest q within flag | Share of leave-outs with q < 0.05 | Donors |
|----------------------------------|---------|---------|--------------|------------------|---------|---------|------|
| PMI (continuous) × Microglia (+PVM), excGSE263468 | ClawBio | +3.36 | 0.019 · 0.11 | +1.79 to +3.73 | 0.59 | 88% | 16 |
| PMI (continuous) × Microglia (+PVM), excGSE263468 | custom | +4.50 | 0.006 · 0.018 | +2.46 to +5.23 | 0.62 | 94% | 16 |
| Study left out: GSE138852 × Glutamatergic, excGSE263468 | custom | +2.47 | 0.005 · 0.018 | +1.90 to +3.12 | 0.091 | 96% | 50 |
| Study left out: GSE303823 × Glutamatergic, ALL | fable5.1 | −1.72 | 0.012 · 0.12 | −2.12 to −1.30 | 0.14 | 97% | 79 |
| PMI (continuous) × Microglia (+PVM), excGSE263468 | fable5.1 | +3.67 | 0.019 · 0.12 | +1.99 to +3.98 | 0.56 | 88% | 16 |

: **Table 5.2.** Composition: the results with q < 0.05 within their flag, each re-fitted leaving out one donor at a time.

::: {.tablenote}
A result that loses q < 0.05 when one donor is left out rests on that donor. B3's own reading: the PMI result rests on one GSE284141 control donor (its controls span a narrow PMI range), and GSE138852's glutamatergic result on very few glutamatergic nuclei per library with custom labels (B3 `report.md`, section 1d). Table file: `analyses/report/tables/tab5-2_comp-robust.tsv`.
:::
