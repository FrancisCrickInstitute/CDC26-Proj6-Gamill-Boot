::: {.landscape .smalltable}
[]{#tbl-clustering-ceiling}

| Object | Arm | Comparison with the reference (seed 0) | Runs | Clusters | AMI | ARI | kNN preservation | Mean best Jaccard | Dissolved clusters |
|------------------|------------------|------------------------|------|--------------|----------------------|----------------------|----------------------|----------------------|------------|
| custom, excGSE263468 | Harmony (team's protocol) | the team's own clustering | 1 | 40 in the reference | 0.891 | – | – | – | – |
| custom, excGSE263468 | Harmony (team's protocol) | full data, other seeds | 5 | 40 (39 to 41) | 0.886 (0.869 to 0.904) | 0.726 (0.678 to 0.789) | 0.940 (0.938 to 0.944) | 0.837 (0.825 to 0.849) | 4 (3 to 6) |
| custom, excGSE263468 | Harmony (team's protocol) | all donors, 50,000 nuclei | 20 | 31 (30 to 33) | 0.853 (0.840 to 0.870) | 0.687 (0.605 to 0.749) | 0.722 (0.712 to 0.733) | 0.707 (0.669 to 0.742) | 8 (6 to 12) |
| custom, excGSE263468 | no integration | the team's own clustering | 1 | 45 in the reference | 0.776 | – | – | – | – |
| custom, excGSE263468 | no integration | full data, other seeds | 5 | 46 (46 to 48) | 0.961 (0.951 to 0.968) | 0.934 (0.898 to 0.958) | 1.000 | 0.941 (0.898 to 0.959) | 0 (0 to 3) |
| custom, excGSE263468 | no integration | all donors, 50,000 nuclei | 20 | 36 (34 to 38) | 0.892 (0.884 to 0.900) | 0.800 (0.762 to 0.835) | 0.777 (0.762 to 0.789) | 0.721 (0.670 to 0.761) | 10 (8 to 14) |
| custom, ALL | Harmony (team's protocol) | the team's own clustering | 1 | 43 in the reference | 0.906 | – | – | – | – |
| custom, ALL | Harmony (team's protocol) | all donors, 50,000 nuclei | 20 | 30 (28 to 32) | 0.851 (0.830 to 0.862) | 0.696 (0.639 to 0.743) | 0.666 (0.651 to 0.686) | 0.621 (0.582 to 0.659) | 14 (11 to 16) |
| custom, ALL | no integration | the team's own clustering | 1 | 62 in the reference | 0.737 | – | – | – | – |
| custom, ALL | no integration | all donors, 50,000 nuclei | 20 | 39 (36 to 42) | 0.881 (0.865 to 0.891) | 0.717 (0.666 to 0.762) | 0.762 (0.755 to 0.780) | 0.580 (0.537 to 0.617) | 24 (20 to 28) |
| fable5.1, excGSE263468 | Harmony (team's protocol) | the team's own clustering | 1 | 37 in the reference | 0.861 | – | – | – | – |
| fable5.1, excGSE263468 | Harmony (team's protocol) | full data, other seeds | 2 | 33 (32 to 34) | 0.870 (0.864 to 0.877) | 0.663 (0.643 to 0.683) | 0.944 (0.939 to 0.948) | 0.778 (0.761 to 0.794) | 7 |
| fable5.1, excGSE263468 | Harmony (team's protocol) | all donors, 50,000 nuclei | 10 | 27 (25 to 29) | 0.842 (0.836 to 0.852) | 0.629 (0.613 to 0.666) | 0.365 (0.357 to 0.375) | 0.692 (0.644 to 0.747) | 9 (7 to 11) |
| fable5.1, excGSE263468 | no integration | the team's own clustering | 1 | 47 in the reference | 0.716 | – | – | – | – |
| fable5.1, excGSE263468 | no integration | full data, other seeds | 2 | 46 (46 to 47) | 0.919 (0.916 to 0.922) | 0.794 (0.784 to 0.805) | 1.000 | 0.786 (0.768 to 0.803) | 9 |
| fable5.1, excGSE263468 | no integration | all donors, 50,000 nuclei | 10 | 36 (35 to 38) | 0.866 (0.846 to 0.876) | 0.708 (0.678 to 0.757) | 0.513 (0.506 to 0.527) | 0.659 (0.613 to 0.682) | 14 (12 to 19) |

: **Table 4.2.** Clustering: how much the full-data clustering varies with itself (the ceiling for every half).

::: {.tablenote}
Median (range) over runs. Full data, other seeds: the protocol rerun on every nucleus with another seed, compared with seed 0 (neighbourhood preservation on a fixed random sample of 50,000 nuclei). All donors, 50,000 nuclei: the protocol on 50,000 random nuclei from all donors, compared with seed 0 on those nuclei; the ceiling at the size every half is run at. The team's own clustering: the AMI between B4's reference and the clustering the team deposited, a check that the protocol was reproduced. Dissolved: reference clusters (at least 30 nuclei in the run) whose best Jaccard is 0.5 or less. Table file: `analyses/report/tables/tab4-2_clustering-ceiling.tsv`.
:::
:::
