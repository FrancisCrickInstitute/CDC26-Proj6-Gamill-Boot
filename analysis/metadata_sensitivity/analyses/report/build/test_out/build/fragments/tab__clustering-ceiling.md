::: {.landscape .smalltable}
[]{#tbl-clustering-ceiling}

| Object | Arm | Comparison with the reference (seed 0) | Runs | Clusters | AMI | ARI | kNN preservation | Mean best Jaccard | Dissolved clusters |
|------------------|------------------|------------------------|------|--------------|----------------------|----------------------|----------------------|----------------------|------------|
| custom, excGSE263468 | Harmony (team's protocol) | the team's own clustering | 1 | 40 in the reference | 0.891 | – | – | – | – |
| custom, excGSE263468 | Harmony (team's protocol) | full data, other seeds | 5 | 42 (36 to 43) | 0.881 (0.872 to 0.890) | 0.780 (0.770 to 0.830) | 0.613 (0.609 to 0.632) | 0.832 (0.802 to 0.855) | 1 (0 to 2) |
| custom, excGSE263468 | Harmony (team's protocol) | all donors, 50,000 nuclei | 20 | 38 (34 to 43) | 0.828 (0.817 to 0.848) | 0.707 (0.618 to 0.755) | 0.494 (0.463 to 0.512) | 0.767 (0.744 to 0.803) | 2 (1 to 4) |
| custom, excGSE263468 | no integration | the team's own clustering | 1 | 45 in the reference | 0.776 | – | – | – | – |
| custom, excGSE263468 | no integration | full data, other seeds | 5 | 42 (39 to 45) | 0.882 (0.876 to 0.913) | 0.809 (0.768 to 0.817) | 0.634 (0.629 to 0.651) | 0.817 (0.786 to 0.849) | 1 (0 to 2) |
| custom, excGSE263468 | no integration | all donors, 50,000 nuclei | 20 | 38 (34 to 43) | 0.771 (0.750 to 0.808) | 0.713 (0.675 to 0.749) | 0.552 (0.542 to 0.564) | 0.771 (0.741 to 0.796) | 2 (1 to 4) |
| custom, ALL | Harmony (team's protocol) | the team's own clustering | 1 | 42 in the reference | 0.874 | – | – | – | – |
| custom, ALL | Harmony (team's protocol) | full data, other seeds | 3 | 38 (36 to 42) | 0.889 (0.874 to 0.892) | 0.823 (0.805 to 0.866) | 0.605 (0.598 to 0.623) | 0.823 (0.813 to 0.865) | 1 (0 to 2) |
| custom, ALL | Harmony (team's protocol) | all donors, 50,000 nuclei | 20 | 39 (35 to 43) | 0.830 (0.804 to 0.859) | 0.701 (0.647 to 0.759) | 0.488 (0.467 to 0.506) | 0.773 (0.744 to 0.815) | 2 (1 to 4) |
| custom, ALL | no integration | the team's own clustering | 1 | 47 in the reference | 0.751 | – | – | – | – |
| custom, ALL | no integration | full data, other seeds | 3 | 38 (37 to 39) | 0.881 (0.874 to 0.890) | 0.792 (0.782 to 0.810) | 0.624 (0.609 to 0.625) | 0.818 (0.797 to 0.863) | 2 (0 to 2) |
| custom, ALL | no integration | all donors, 50,000 nuclei | 20 | 39 (35 to 43) | 0.769 (0.747 to 0.794) | 0.706 (0.620 to 0.746) | 0.548 (0.531 to 0.566) | 0.771 (0.742 to 0.794) | 2 (1 to 4) |
| fable5.1, excGSE263468 | Harmony (team's protocol) | the team's own clustering | 1 | 37 in the reference | 0.861 | – | – | – | – |
| fable5.1, excGSE263468 | Harmony (team's protocol) | full data, other seeds | 2 | 38 (37 to 38) | 0.886 (0.883 to 0.888) | 0.807 (0.802 to 0.812) | 0.617 (0.614 to 0.620) | 0.800 (0.800 to 0.801) | 2 (1 to 2) |
| fable5.1, excGSE263468 | Harmony (team's protocol) | all donors, 50,000 nuclei | 10 | 37 (34 to 41) | 0.829 (0.822 to 0.845) | 0.693 (0.645 to 0.733) | 0.487 (0.465 to 0.509) | 0.774 (0.757 to 0.795) | 4 (1 to 4) |
| fable5.1, excGSE263468 | no integration | the team's own clustering | 1 | 47 in the reference | 0.716 | – | – | – | – |
| fable5.1, excGSE263468 | no integration | full data, other seeds | 2 | 40 (38 to 42) | 0.882 (0.878 to 0.885) | 0.809 (0.763 to 0.855) | 0.619 (0.594 to 0.644) | 0.807 (0.797 to 0.816) | 1 (0 to 2) |
| fable5.1, excGSE263468 | no integration | all donors, 50,000 nuclei | 10 | 38 (36 to 43) | 0.766 (0.756 to 0.790) | 0.688 (0.669 to 0.768) | 0.552 (0.524 to 0.580) | 0.767 (0.754 to 0.809) | 1 (1 to 3) |

: **Table 4.2.** Clustering: how much the full-data clustering varies with itself (the ceiling for every half).

::: {.tablenote}
Median (range) over runs. Full data, other seeds: the protocol rerun on every nucleus with another seed, compared with seed 0 (neighbourhood preservation on a fixed random sample of 50,000 nuclei). All donors, 50,000 nuclei: the protocol on 50,000 random nuclei from all donors, compared with seed 0 on those nuclei; this is the ceiling at the size every half is run at, and a half cannot be expected to do better. The team's own clustering: the AMI between B4's reference and the clustering the team deposited, a check that the protocol was reproduced. Dissolved: reference clusters (at least 30 nuclei in the run) whose best Jaccard is 0.5 or less. Table file: `analyses/report/tables/tab4-2_clustering-ceiling.tsv`.
:::
:::
