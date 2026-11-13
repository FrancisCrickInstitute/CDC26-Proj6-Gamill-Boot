::: {.landscape .smalltable}
[]{#tbl-comp-headline}

| Pool | Flag | Interaction tested | Studies holding every cell (units per cell) | Verdicts | Smallest q within flag, custom | Median detectable (log2), custom; fable5.1; ClawBio |
|-----------|----------------------|--------------------------|----------------------------------------|----------------------------------------------|---------|--------------|
| excGSE263468 | Sex | AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | no detectable modification (all six classes, all three labellings) | 0.61 | 1.9; 1.9; 2.0 |
| excGSE263468 | Chemistry | AD effect at other minus at 10x_v3 | none (AD 10x_v3=0; AD other=0; Control 10x_v3=0; Control other=0) | not separable (all three labellings) | – | – |
| excGSE263468 | Region | AD effect at other minus at frontal | none (AD frontal=0; AD other=0; Control frontal=0; Control other=0) | not separable (all three labellings) | – | – |
| excGSE263468 | APOE4 | AD effect at e4_carrier minus at no_e4 | none (AD no_e4=0; AD e4_carrier=0; Control no_e4=0; Control e4_carrier=0) | not separable (all three labellings) | – | – |
| excGSE263468 | Age (continuous) | change in AD effect per 10 years of age | GSE284141 (AD=12; Control=4) | no detectable modification (all six classes, all three labellings) | 0.58 | 2.2; 1.8; 1.9 |
| excGSE263468 | PMI (continuous) | change in AD effect per doubling of PMI | GSE284141 (AD=12; Control=4) | candidate: Microglia (+PVM) (ClawBio); matters: Microglia (+PVM) (custom); candidate: Microglia (+PVM) (fable5.1); no detectable modification otherwise | 0.006 | 3.3; 3.0; 3.0 |
| excGSE263468 | Study left out: GSE138852 | AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | matters: Glutamatergic (custom); no detectable modification otherwise | 0.005 | 1.9; 1.8; 1.8 |
| excGSE263468 | Study left out: GSE243292 | AD effect in GSE243292 minus in the other studies | GSE243292 (in study: AD=8, Control=2) | not assessable (all three labellings) | 0.27 | 1.9; 1.8; 1.8 |
| excGSE263468 | Study left out: GSE284141 | AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | no detectable modification (all six classes, all three labellings) | 0.35 | 1.6; 1.5; 1.5 |
| excGSE263468 | Study left out: GSE287652 | AD effect in GSE287652 minus in the other studies | GSE287652 (in study: AD=0, Control=10) | not assessable (all three labellings) | – | – |
| excGSE263468 | Study left out: GSE303823 | AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | no detectable modification (all six classes, all three labellings) | 0.20 | 1.7; 1.6; 1.7 |
| ALL | Sex | AD effect at male minus at female | GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16) | no detectable modification (all six classes, all three labellings) | 0.40 | 1.3; 1.2; 1.3 |
| ALL | Chemistry | AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=9) | no detectable modification (all six classes, all three labellings) | 0.073 | 1.4; 1.4; 1.5 |
| ALL | Region | AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6) | no detectable modification (all six classes, all three labellings) | 0.60 | 1.2; 1.2; 1.3 |
| ALL | APOE4 | AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=3) | no detectable modification (all six classes, all three labellings) | 0.90 | 1.6; 1.6; 1.6 |
| ALL | Age (continuous) | change in AD effect per 10 years of age | GSE263468,GSE284141 (AD=29; Control=16) | no detectable modification (all six classes, all three labellings) | 0.89 | 0.7; 0.7; 0.7 |
| ALL | PMI (continuous) | change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=16) | no detectable modification (all six classes, all three labellings) | 0.057 | 0.5; 0.5; 0.6 |
| ALL | Study left out: GSE138852 | AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | no detectable modification (all six classes, all three labellings) | 0.35 | 1.7; 1.7; 1.7 |
| ALL | Study left out: GSE243292 | AD effect in GSE243292 minus in the other studies | GSE243292 (in study: AD=8, Control=2) | not assessable (all three labellings) | 0.22 | 1.7; 1.6; 1.7 |
| ALL | Study left out: GSE263468 | AD effect in GSE263468 minus in the other studies | GSE263468 (in study: AD=17, Control=12) | no detectable modification (all six classes, all three labellings) | 0.71 | 1.0; 1.0; 1.0 |
| ALL | Study left out: GSE284141 | AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | no detectable modification (all six classes, all three labellings) | 0.52 | 1.3; 1.3; 1.3 |
| ALL | Study left out: GSE287652 | AD effect in GSE287652 minus in the other studies | GSE287652 (in study: AD=0, Control=10) | not assessable (all three labellings) | – | – |
| ALL | Study left out: GSE303823 | AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | candidate: Glutamatergic (fable5.1); no detectable modification otherwise | 0.14 | 1.5; 1.5; 1.5 |

: **Table 5.1.** Composition: verdict for each flag and pool, over the six core classes and the three teams' labels (B3 version 2).

::: {.tablenote}
Revised rule (B3, written after the review and after version 1's results were known, before any corrected result was computed): matters = interaction BH q < 0.05 within the flag (six classes) and pool-wide (every testable flag × class of the pool and labelling); candidate = within the flag only; no detectable modification otherwise; not separable = no study holds every level × condition cell; not assessable = fewer than 3 AD or 3 control units at a level in those studies, or a study left out with fewer than 3 of a condition. Detectable: the interaction detectable with 80% power at α = 0.05, median over the six classes. Calibration against matched random subsets is no longer part of the rule (review finding 3). Table file: `analyses/report/tables/tab5-1_comp-headline.tsv`.
:::
:::
