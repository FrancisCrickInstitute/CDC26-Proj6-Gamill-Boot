::: {.landscape}
[]{#tbl-comp-headline}

| Pool | Flag | Data | Halves (AD/control units) | Verdict, all three labellings | One criterion only (labellings meeting it) | Smallest interaction q |
|------------|----------------------|--------------|----------------------------------|----------------------------------|--------------------------------------------------|----------|
| excGSE263468 | Sex | sorted excluded | female 10/7, male 14/13 | no detectable effect | Endothelial (calibration, 3 of 3) | 0.76 |
| excGSE263468 | Chemistry | sorted excluded | 10x v3 16/18, other 11/5 | not separable | – | – |
| excGSE263468 | Region | sorted excluded | frontal 24/10, other 3/13 | not separable | – | – |
| excGSE263468 | Sort | sorted included | sorted 16/7, unsorted 27/23 | not separable | – | – |
| excGSE263468 | APOE4 | sorted excluded | ε4 carrier 6/0, no ε4 2/2 | not assessable | – | – |
| excGSE263468 | Age | sorted excluded | < median 12/4 | not assessable | – | – |
| excGSE263468 | PMI | sorted excluded | ≥ median 7/1, < median 5/3 | not assessable | – | – |
| excGSE263468 | Study left out: GSE138852 | sorted excluded | alone 3/3, without 24/20 | no detectable effect | Glutamatergic (calibration, 2 of 3); Mural/fibroblast (calibration, 1 of 3) | 0.096 |
| excGSE263468 | Study left out: GSE243292 | sorted excluded | alone 8/2, without 19/21 | not assessable | – | – |
| excGSE263468 | Study left out: GSE284141 | sorted excluded | alone 12/4, without 15/19 | no detectable effect | OPC (calibration, 1 of 3) | 0.48 |
| excGSE263468 | Study left out: GSE287652 | sorted excluded | alone 0/10, without 27/13 | not assessable | – | – |
| excGSE263468 | Study left out: GSE303823 | sorted excluded | alone 4/4, without 23/19 | no detectable effect | Oligodendrocyte (calibration, 3 of 3); OPC (calibration, 3 of 3); T cell (+NK) (calibration, 1 of 3) | 0.14 |
| ALL | Sex | sorted excluded | female 21/10, male 20/22 | no detectable effect | – | 0.53 |
| ALL | Chemistry | sorted excluded | 10x v3 23/23, other 25/14 | no detectable effect | GABAergic (calibration, 2 of 3); Microglia (+PVM) (calibration, 3 of 3) | 0.35 |
| ALL | Region | sorted excluded | frontal 38/21, other 17/19 | no detectable effect | Glutamatergic (calibration, 3 of 3); Astrocyte (calibration, 2 of 3); Oligodendrocyte (calibration, 1 of 3); OPC (calibration, 3 of 3); Mural/fibroblast (calibration, 1 of 3); Ependymal (calibration, 2 of 3) | 0.19 |
| ALL | Sort | sorted included | sorted 34/22, unsorted 44/35 | no detectable effect | Glutamatergic (calibration, 3 of 3); GABAergic (calibration, 2 of 3); Astrocyte (calibration, 2 of 3); Oligodendrocyte (calibration, 3 of 3); OPC (calibration, 3 of 3); Microglia (+PVM) (calibration, 2 of 3); Mural/fibroblast (calibration, 1 of 3); T cell (+NK) (calibration, 2 of 3); Ependymal (calibration, 1 of 3) | 0.22 |
| ALL | APOE4 | sorted excluded | ε4 carrier 16/3, no ε4 9/11 | no detectable effect | GABAergic (calibration, 3 of 3) | 0.50 |
| ALL | Age | sorted excluded | ≥ median 15/2, < median 14/14 | not assessable | – | – |
| ALL | PMI | sorted excluded | ≥ median 15/10, < median 14/6 | no detectable effect | Oligodendrocyte (calibration, 1 of 3); Microglia (+PVM) (calibration, 3 of 3); T cell (+NK) (calibration, 1 of 3) | 0.086 |
| ALL | Study left out: GSE138852 | sorted excluded | alone 3/3, without 41/32 | no detectable effect | Glutamatergic (calibration, 1 of 3) | 0.44 |
| ALL | Study left out: GSE243292 | sorted excluded | alone 8/2, without 36/33 | not assessable | – | – |
| ALL | Study left out: GSE263468 | sorted excluded | alone 17/12, without 27/23 | no detectable effect | Endothelial (calibration, 2 of 3) | 0.20 |
| ALL | Study left out: GSE284141 | sorted excluded | alone 12/4, without 32/31 | no detectable effect | – | 0.40 |
| ALL | Study left out: GSE287652 | sorted excluded | alone 0/10, without 44/25 | not assessable | – | – |
| ALL | Study left out: GSE303823 | sorted excluded | alone 4/4, without 40/31 | no detectable effect | Glutamatergic (calibration, 2 of 3); OPC (calibration, 3 of 3) | 0.081 |

: **Table 5.1.** Composition: verdict for each flag and pool, over the ten cell classes and the three teams' labels.

::: {.tablenote}
Verdict rule (B3, written down after the full-data effects were seen and before any interaction or calibration result was read): a flag matters for a class only if the flag-by-condition interaction has BH q < 0.05 across the ten classes and a half departs from the full-data effect more than matched random subsets do (calibration p < 0.05; 1,000 subsets matched on donors per study and condition). Not assessable: a half has fewer than 3 AD or 3 control units. Not separable: counting only studies that hold both levels and both conditions, a level has fewer than 3 units of a condition. One criterion only: calibration p < 0.05 without interaction q < 0.05 (or the reverse), with the number of the three labellings (custom, fable5.1, ClawBio) in which it occurs; the labellings share donors, so agreement among them is not independent replication. Units: donors (GSE138852: pooled libraries); for chemistry, region and sort, a donor's libraries at one level. Halves as counted with the custom labels (identical for the three labellings except one GSE263468 control in the sorted-included data). Table file: `analyses/report/tables/tab5-1_comp-headline.tsv`.
:::
:::
