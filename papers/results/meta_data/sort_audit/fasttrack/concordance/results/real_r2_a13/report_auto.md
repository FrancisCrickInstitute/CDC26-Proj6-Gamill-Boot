# F4 concordance: tables from run `real_r2_a13`

Generated from the tables in this folder, all computed from `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/runs/real_r2_a13/cell_mapping.tsv.gz` (sha256 d2f9908eb8b3…). 891,195 cells; sources authors, custom_curated, custom_mmc, fable, clawbio, azimuth, f2_mmc, mapped; 274 comparisons. Threshold 0.75 (secondary 0.85); per-class values suppressed below a union of 30 cells.

Intervals: `jk` delete-one-donor jackknife (t on Satterthwaite df); `W` Wilson on the effective sample size (for pooled Jaccard on both-labelled cells, the agreement interval transformed). Verdicts: C concordant, D discordant, I inconclusive, on the Wilson interval against the threshold.

## 1. What each source labels, per study

| Study | Source | Cells | In a class | Outside vocabulary | No label | Absent | Donors | Classes used |
|---|---|---|---|---|---|---|---|---|
| GSE138852 | Authors | 13,214 | 11,228 | 1,986 | 0 | 0 | 6 | astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial |
| GSE138852 | custom curated (team) | 13,214 | 11,767 | 500 | 0 | 947 | 6 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE138852 | custom MapMyCells per cell (team) | 13,214 | 12,267 | 0 | 0 | 947 | 6 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE138852 | fable5.1 curated (team) | 13,214 | 12,219 | 198 | 0 | 797 | 6 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE138852 | clawbio curated (team) | 13,214 | 12,847 | 0 | 0 | 367 | 6 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial,mural,fibroblast |
| GSE138852 | Azimuth (ours, no metadata) | 13,214 | 0 | 0 | 0 | 13,214 | 6 |  |
| GSE138852 | F2 MapMyCells (ours, no metadata) | 13,214 | 0 | 0 | 0 | 13,214 | 6 |  |
| GSE138852 | best available (teams first, ours for the rest) | 13,214 | 13,080 | 0 | 0 | 134 | 6 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE243292 | Authors | 122,606 | 122,606 | 0 | 0 | 0 | 15 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial |
| GSE243292 | custom curated (team) | 122,606 | 117,968 | 3,725 | 0 | 913 | 15 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE243292 | custom MapMyCells per cell (team) | 122,606 | 121,693 | 0 | 0 | 913 | 15 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE243292 | fable5.1 curated (team) | 122,606 | 106,551 | 1,802 | 0 | 14,253 | 15 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE243292 | clawbio curated (team) | 122,606 | 113,809 | 0 | 0 | 8,797 | 15 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial,mural,fibroblast |
| GSE243292 | Azimuth (ours, no metadata) | 122,606 | 98,619 | 23,987 | 0 | 0 | 15 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE243292 | F2 MapMyCells (ours, no metadata) | 122,606 | 0 | 0 | 0 | 122,606 | 15 |  |
| GSE243292 | best available (teams first, ours for the rest) | 122,606 | 122,548 | 0 | 0 | 58 | 15 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE263468 | Authors | 424,528 | 424,528 | 0 | 0 | 0 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial,mural,fibroblast |
| GSE263468 | custom curated (team) | 424,528 | 384,542 | 9,807 | 0 | 30,179 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE263468 | custom MapMyCells per cell (team) | 424,528 | 394,349 | 0 | 0 | 30,179 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE263468 | fable5.1 curated (team) | 424,528 | 376,871 | 9,528 | 0 | 38,129 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE263468 | clawbio curated (team) | 424,528 | 391,305 | 0 | 0 | 33,223 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial,mural,fibroblast |
| GSE263468 | Azimuth (ours, no metadata) | 424,528 | 341,457 | 83,071 | 0 | 0 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE263468 | F2 MapMyCells (ours, no metadata) | 424,528 | 424,528 | 0 | 0 | 0 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE263468 | best available (teams first, ours for the rest) | 424,528 | 424,528 | 0 | 0 | 0 | 46 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE284141 | Authors | 178,406 | 89,649 | 0 | 0 | 88,757 | 16 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast |
| GSE284141 | custom curated (team) | 178,406 | 142,257 | 10,024 | 0 | 26,125 | 16 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE284141 | custom MapMyCells per cell (team) | 178,406 | 152,281 | 0 | 0 | 26,125 | 16 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE284141 | fable5.1 curated (team) | 178,406 | 139,544 | 7,699 | 0 | 31,163 | 16 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE284141 | clawbio curated (team) | 178,406 | 139,825 | 0 | 0 | 38,581 | 16 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast |
| GSE284141 | Azimuth (ours, no metadata) | 178,406 | 121,273 | 57,133 | 0 | 0 | 16 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE284141 | F2 MapMyCells (ours, no metadata) | 178,406 | 0 | 0 | 0 | 178,406 | 16 |  |
| GSE284141 | best available (teams first, ours for the rest) | 178,406 | 170,929 | 0 | 0 | 7,477 | 16 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE287652 | Authors | 27,706 | 0 | 0 | 27,706 | 0 | 10 |  |
| GSE287652 | custom curated (team) | 27,706 | 22,403 | 4,624 | 0 | 679 | 10 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE287652 | custom MapMyCells per cell (team) | 27,706 | 27,027 | 0 | 0 | 679 | 10 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE287652 | fable5.1 curated (team) | 27,706 | 21,806 | 2,131 | 0 | 3,769 | 10 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE287652 | clawbio curated (team) | 27,706 | 18,637 | 0 | 0 | 9,069 | 10 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast |
| GSE287652 | Azimuth (ours, no metadata) | 27,706 | 0 | 0 | 0 | 27,706 | 10 |  |
| GSE287652 | F2 MapMyCells (ours, no metadata) | 27,706 | 0 | 0 | 0 | 27,706 | 10 |  |
| GSE287652 | best available (teams first, ours for the rest) | 27,706 | 27,312 | 0 | 0 | 394 | 10 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE303823 | Authors | 87,470 | 87,470 | 0 | 0 | 0 | 20 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial,ependymal |
| GSE303823 | custom curated (team) | 87,470 | 73,637 | 13,293 | 0 | 540 | 20 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE303823 | custom MapMyCells per cell (team) | 87,470 | 86,930 | 0 | 0 | 540 | 20 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE303823 | fable5.1 curated (team) | 87,470 | 77,241 | 5,146 | 0 | 5,083 | 20 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE303823 | clawbio curated (team) | 87,470 | 54,168 | 0 | 0 | 33,302 | 20 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,endothelial,mural,fibroblast |
| GSE303823 | Azimuth (ours, no metadata) | 87,470 | 73,137 | 14,333 | 0 | 0 | 20 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE303823 | F2 MapMyCells (ours, no metadata) | 87,470 | 0 | 0 | 0 | 87,470 | 20 |  |
| GSE303823 | best available (teams first, ours for the rest) | 87,470 | 87,437 | 0 | 0 | 33 | 20 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE327289 | Authors | 37,265 | 34,750 | 2,515 | 0 | 0 | 71 | other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE327289 | custom curated (team) | 37,265 | 35,919 | 1,039 | 0 | 307 | 71 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE327289 | custom MapMyCells per cell (team) | 37,265 | 36,958 | 0 | 0 | 307 | 71 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE327289 | fable5.1 curated (team) | 37,265 | 33,249 | 1,996 | 0 | 2,020 | 71 | inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |
| GSE327289 | clawbio curated (team) | 37,265 | 17,155 | 0 | 0 | 20,110 | 71 | inhibitory neuron,astrocyte,oligodendrocyte,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast |
| GSE327289 | Azimuth (ours, no metadata) | 37,265 | 0 | 0 | 0 | 37,265 | 71 |  |
| GSE327289 | F2 MapMyCells (ours, no metadata) | 37,265 | 0 | 0 | 0 | 37,265 | 71 |  |
| GSE327289 | best available (teams first, ours for the rest) | 37,265 | 37,184 | 0 | 0 | 81 | 71 | excitatory neuron,inhibitory neuron,astrocyte,oligodendrocyte,oligodendrocyte precursor,microglia,other myeloid,lymphoid,endothelial,mural,fibroblast,ependymal |

## 2. Agreement with the authors, per study

Pooled Jaccard and kappa on the cells both label in a shared class; then on all deposited cells, with a missing label counted as disagreement. Intervals of different labellings on one study share cells and donors, so compare labellings with section 3, not by overlapping intervals.

| Study | Subset | Labelling | Pooled J, both labelled | Kappa, both labelled | AMI | Pooled J, all cells | Agreement, all cells | Cells compared | Cells deposited | Donors |
|---|---|---|---|---|---|---|---|---|---|---|
| GSE138852 | all | custom curated (team) | 0.985 jk[0.969, 1.000] W[0.957, 0.995] | 0.986 jk[0.969, 1.000] | 0.958 | 0.882 jk[0.724, 1.000] | 0.793 | 10,555 | 13,214 | 6 |
| GSE138852 | all | custom MapMyCells per cell (team) | 0.955 jk[0.880, 1.000] W[0.806, 0.991] | 0.956 jk[0.876, 1.000] | 0.880 | 0.834 jk[0.593, 1.000] | 0.772 | 10,438 | 13,214 | 6 |
| GSE138852 | all | fable5.1 curated (team) | 0.996 jk[0.985, 1.000] W[0.961, 1.000] | 0.996 jk[0.986, 1.000] | 0.988 | 0.853 jk[0.689, 1.000] | 0.794 | 10,513 | 13,214 | 6 |
| GSE138852 | all | clawbio curated (team) | 0.987 jk[0.964, 1.000] W[0.940, 0.997] | 0.987 jk[0.963, 1.000] | 0.959 | 0.883 jk[0.740, 1.000] | 0.818 | 10,881 | 13,214 | 6 |
| GSE138852 | all | best available (teams first, ours for the rest) | 0.982 jk[0.966, 0.998] W[0.958, 0.993] | 0.983 jk[0.967, 1.000] | 0.947 | 0.877 jk[0.714, 1.000] | 0.830 | 11,069 | 13,214 | 6 |
| GSE243292 | all | custom curated (team) | 0.981 jk[0.977, 0.986] W[0.976, 0.985] | 0.987 jk[0.984, 0.990] | 0.958 | 0.940 jk[0.933, 0.946] | 0.948 | 117,365 | 122,606 | 15 |
| GSE243292 | all | custom MapMyCells per cell (team) | 0.881 jk[0.860, 0.902] W[0.859, 0.901] | 0.914 jk[0.895, 0.932] | 0.799 | 0.868 jk[0.848, 0.888] | 0.922 | 120,642 | 122,606 | 15 |
| GSE243292 | all | fable5.1 curated (team) | 0.989 jk[0.984, 0.993] W[0.983, 0.992] | 0.992 jk[0.989, 0.996] | 0.975 | 0.855 jk[0.838, 0.871] | 0.859 | 105,903 | 122,606 | 15 |
| GSE243292 | all | clawbio curated (team) | 0.987 jk[0.984, 0.991] W[0.984, 0.990] | 0.991 jk[0.989, 0.994] | 0.971 | 0.914 jk[0.902, 0.924] | 0.919 | 113,373 | 122,606 | 15 |
| GSE243292 | all | best available (teams first, ours for the rest) | 0.957 jk[0.951, 0.963] W[0.951, 0.962] | 0.970 jk[0.966, 0.975] | 0.919 | 0.952 jk[0.946, 0.958] | 0.973 | 121,939 | 122,606 | 15 |
| GSE243292 | all | Azimuth (ours, no metadata) | 0.950 jk[0.941, 0.959] W[0.940, 0.958] | 0.965 jk[0.958, 0.972] | 0.907 | 0.765 jk[0.729, 0.800] | 0.781 | 98,258 | 122,606 | 15 |
| GSE263468 | all | custom curated (team) | 0.996 jk[0.995, 0.997] W[0.994, 0.997] | 0.996 jk[0.995, 0.997] | 0.985 | 0.902 jk[0.867, 0.938] | 0.904 | 384,528 | 424,528 | 46 |
| GSE263468 | all | custom MapMyCells per cell (team) | 0.941 jk[0.926, 0.957] W[0.924, 0.955] | 0.943 jk[0.927, 0.961] | 0.870 | 0.876 jk[0.840, 0.913] | 0.900 | 394,046 | 424,528 | 46 |
| GSE263468 | all | fable5.1 curated (team) | 0.995 jk[0.994, 0.997] W[0.994, 0.997] | 0.996 jk[0.994, 0.997] | 0.984 | 0.883 jk[0.868, 0.898] | 0.885 | 376,581 | 424,528 | 46 |
| GSE263468 | all | clawbio curated (team) | 0.995 jk[0.994, 0.996] W[0.993, 0.996] | 0.995 jk[0.994, 0.997] | 0.983 | 0.917 jk[0.885, 0.950] | 0.919 | 391,305 | 424,528 | 46 |
| GSE263468 | all | best available (teams first, ours for the rest) | 0.990 jk[0.988, 0.993] W[0.987, 0.992] | 0.990 jk[0.988, 0.993] | 0.969 | 0.990 jk[0.988, 0.993] | 0.995 | 424,485 | 424,528 | 46 |
| GSE263468 | all | Azimuth (ours, no metadata) | 0.994 jk[0.993, 0.996] W[0.992, 0.996] | 0.994 jk[0.992, 0.996] | 0.978 | 0.799 jk[0.776, 0.823] | 0.801 | 341,118 | 424,528 | 46 |
| GSE263468 | all | F2 MapMyCells (ours, no metadata) | 0.938 jk[0.923, 0.954] W[0.920, 0.952] | 0.939 jk[0.922, 0.957] | 0.861 | 0.937 jk[0.922, 0.954] | 0.967 | 424,187 | 424,528 | 46 |
| GSE263468 | fraction=neun_sorted | custom curated (team) | 0.997 jk[0.996, 0.998] W[0.995, 0.997] | 0.995 jk[0.994, 0.997] | 0.979 | 0.892 jk[0.854, 0.931] | 0.894 | 232,270 | 259,454 | 46 |
| GSE263468 | fraction=neun_sorted | custom MapMyCells per cell (team) | 0.940 jk[0.924, 0.957] W[0.922, 0.955] | 0.915 jk[0.891, 0.941] | 0.789 | 0.868 jk[0.829, 0.907] | 0.892 | 238,823 | 259,454 | 46 |
| GSE263468 | fraction=neun_sorted | fable5.1 curated (team) | 0.996 jk[0.995, 0.997] W[0.995, 0.997] | 0.994 jk[0.993, 0.996] | 0.976 | 0.873 jk[0.857, 0.890] | 0.875 | 227,441 | 259,454 | 46 |
| GSE263468 | fraction=neun_sorted | clawbio curated (team) | 0.996 jk[0.995, 0.997] W[0.995, 0.997] | 0.994 jk[0.993, 0.996] | 0.976 | 0.907 jk[0.871, 0.942] | 0.908 | 236,156 | 259,454 | 46 |
| GSE263468 | fraction=neun_sorted | best available (teams first, ours for the rest) | 0.991 jk[0.989, 0.993] W[0.989, 0.993] | 0.987 jk[0.984, 0.991] | 0.952 | 0.991 jk[0.989, 0.993] | 0.996 | 259,444 | 259,454 | 46 |
| GSE263468 | fraction=neun_sorted | Azimuth (ours, no metadata) | 0.996 jk[0.995, 0.997] W[0.994, 0.997] | 0.994 jk[0.992, 0.996] | 0.975 | 0.860 jk[0.838, 0.883] | 0.861 | 223,967 | 259,454 | 46 |
| GSE263468 | fraction=neun_sorted | F2 MapMyCells (ours, no metadata) | 0.937 jk[0.921, 0.954] W[0.919, 0.952] | 0.911 jk[0.886, 0.937] | 0.779 | 0.937 jk[0.921, 0.954] | 0.967 | 259,362 | 259,454 | 46 |
| GSE263468 | fraction=unsorted | custom curated (team) | 0.994 jk[0.993, 0.996] W[0.992, 0.996] | 0.996 jk[0.995, 0.997] | 0.986 | 0.917 jk[0.887, 0.948] | 0.920 | 152,258 | 165,074 | 41 |
| GSE263468 | fraction=unsorted | custom MapMyCells per cell (team) | 0.943 jk[0.927, 0.961] W[0.924, 0.958] | 0.958 jk[0.945, 0.973] | 0.899 | 0.888 jk[0.856, 0.923] | 0.913 | 155,223 | 165,074 | 41 |
| GSE263468 | fraction=unsorted | fable5.1 curated (team) | 0.994 jk[0.992, 0.996] W[0.992, 0.996] | 0.996 jk[0.994, 0.997] | 0.986 | 0.899 jk[0.882, 0.916] | 0.901 | 149,140 | 165,074 | 41 |
| GSE263468 | fraction=unsorted | clawbio curated (team) | 0.993 jk[0.991, 0.996] W[0.991, 0.995] | 0.995 jk[0.994, 0.997] | 0.983 | 0.934 jk[0.905, 0.963] | 0.937 | 155,149 | 165,074 | 41 |
| GSE263468 | fraction=unsorted | best available (teams first, ours for the rest) | 0.989 jk[0.986, 0.992] W[0.985, 0.991] | 0.992 jk[0.989, 0.994] | 0.974 | 0.989 jk[0.985, 0.992] | 0.994 | 165,041 | 165,074 | 41 |
| GSE263468 | fraction=unsorted | Azimuth (ours, no metadata) | 0.991 jk[0.988, 0.994] W[0.988, 0.994] | 0.993 jk[0.990, 0.995] | 0.976 | 0.704 jk[0.673, 0.736] | 0.707 | 117,151 | 165,074 | 41 |
| GSE263468 | fraction=unsorted | F2 MapMyCells (ours, no metadata) | 0.940 jk[0.923, 0.958] W[0.920, 0.955] | 0.955 jk[0.942, 0.970] | 0.893 | 0.938 jk[0.922, 0.956] | 0.967 | 164,825 | 165,074 | 41 |
| GSE284141 | all | custom curated (team) | 0.930 jk[0.879, 0.981] W[0.863, 0.966] | 0.956 jk[0.921, 0.991] | 0.921 | 0.435 jk[0.381, 0.488] | 0.394 | 72,956 | 178,406 | 16 |
| GSE284141 | all | custom MapMyCells per cell (team) | 0.847 jk[0.777, 0.916] W[0.765, 0.904] | 0.898 jk[0.847, 0.950] | 0.800 | 0.401 jk[0.333, 0.466] | 0.387 | 75,351 | 178,406 | 16 |
| GSE284141 | all | fable5.1 curated (team) | 0.875 jk[0.812, 0.939] W[0.799, 0.926] | 0.918 jk[0.872, 0.964] | 0.862 | 0.458 jk[0.385, 0.528] | 0.403 | 76,956 | 178,406 | 16 |
| GSE284141 | all | clawbio curated (team) | 0.887 jk[0.829, 0.945] W[0.817, 0.933] | 0.926 jk[0.885, 0.969] | 0.882 | 0.469 jk[0.411, 0.526] | 0.411 | 77,932 | 178,406 | 16 |
| GSE284141 | all | best available (teams first, ours for the rest) | 0.850 jk[0.787, 0.912] W[0.777, 0.901] | 0.900 jk[0.855, 0.947] | 0.834 | 0.444 jk[0.375, 0.510] | 0.449 | 87,136 | 178,406 | 16 |
| GSE284141 | all | Azimuth (ours, no metadata) | 0.914 jk[0.884, 0.945] W[0.879, 0.940] | 0.945 jk[0.924, 0.967] | 0.880 | 0.355 jk[0.311, 0.397] | 0.309 | 57,747 | 178,406 | 16 |
| GSE303823 | all | custom curated (team) | 0.982 jk[0.973, 0.993] W[0.969, 0.990] | 0.988 jk[0.981, 0.996] | 0.971 | 0.819 jk[0.673, 0.975] | 0.825 | 72,816 | 87,470 | 20 |
| GSE303823 | all | custom MapMyCells per cell (team) | 0.820 jk[0.679, 0.967] W[0.641, 0.921] | 0.869 jk[0.760, 0.986] | 0.839 | 0.801 jk[0.658, 0.948] | 0.877 | 85,113 | 87,470 | 20 |
| GSE303823 | all | fable5.1 curated (team) | 0.844 jk[0.706, 0.989] W[0.657, 0.938] | 0.886 jk[0.782, 1.000] | 0.889 | 0.746 jk[0.588, 0.911] | 0.802 | 76,623 | 87,470 | 20 |
| GSE303823 | all | clawbio curated (team) | 0.990 jk[0.982, 0.997] W[0.979, 0.995] | 0.993 jk[0.988, 0.998] | 0.981 | 0.619 jk[0.343, 0.918] | 0.613 | 53,881 | 87,470 | 8 |
| GSE303823 | all | best available (teams first, ours for the rest) | 0.798 jk[0.632, 0.969] W[0.592, 0.915] | 0.852 jk[0.725, 0.989] | 0.865 | 0.791 jk[0.624, 0.962] | 0.879 | 86,598 | 87,470 | 20 |
| GSE303823 | all | Azimuth (ours, no metadata) | 0.976 jk[0.966, 0.986] W[0.964, 0.984] | 0.984 jk[0.977, 0.991] | 0.956 | 0.822 jk[0.760, 0.888] | 0.820 | 72,595 | 87,470 | 20 |
| GSE327289 | all | custom curated (team) | 0.954 jk[0.944, 0.965] W[0.943, 0.963] | 0.967 jk[0.960, 0.975] | 0.930 | 0.688 jk[0.659, 0.717] | 0.684 | 26,095 | 37,265 | 71 |
| GSE327289 | all | custom MapMyCells per cell (team) | 0.994 jk[0.993, 0.996] W[0.993, 0.996] | 0.996 jk[0.995, 0.997] | 0.986 | 0.908 jk[0.895, 0.921] | 0.886 | 33,130 | 37,265 | 71 |
| GSE327289 | all | fable5.1 curated (team) | 0.985 jk[0.981, 0.988] W[0.980, 0.988] | 0.990 jk[0.987, 0.993] | 0.976 | 0.763 jk[0.726, 0.800] | 0.729 | 27,373 | 37,265 | 71 |
| GSE327289 | all | clawbio curated (team) | 0.999 jk[0.999, 1.000] W[0.998, 1.000] | 1.000 jk[0.999, 1.000] | 0.998 | 0.434 jk[0.300, 0.574] | 0.411 | 15,307 | 37,265 | 23 |
| GSE327289 | all | best available (teams first, ours for the rest) | 0.956 jk[0.946, 0.966] W[0.945, 0.965] | 0.969 jk[0.962, 0.976] | 0.933 | 0.715 jk[0.687, 0.744] | 0.711 | 27,117 | 37,265 | 71 |

## 3. Which labelling agrees best with the authors (paired, same cells)

Difference in pooled Jaccard with the authors (X minus Y) on the cells the authors, X and Y all place in a class all three use; jackknife interval of the difference. `x_higher`: X agrees better.

| Study | Subset | Denominator | X | Y | J(X, authors) | J(Y, authors) | X − Y [jk] | Reading | Cells |
|---|---|---|---|---|---|---|---|---|---|
| GSE138852 | all | all_cells | custom curated (team) | clawbio curated (team) | 0.882 | 0.883 | -0.0001 [-0.0505, 0.0501] | no_difference_shown | 13,214 |
| GSE138852 | all | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.882 | 0.834 | 0.0481 [-0.0347, 0.1319] | no_difference_shown | 13,214 |
| GSE138852 | all | all_cells | custom curated (team) | fable5.1 curated (team) | 0.882 | 0.853 | 0.0290 [-0.0146, 0.0741] | no_difference_shown | 13,214 |
| GSE138852 | all | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.834 | 0.883 | -0.0482 [-0.1621, 0.0646] | no_difference_shown | 13,214 |
| GSE138852 | all | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.834 | 0.853 | -0.0190 [-0.1133, 0.0757] | no_difference_shown | 13,214 |
| GSE138852 | all | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.853 | 0.883 | -0.0291 [-0.0556, -0.0042] | y_higher | 13,214 |
| GSE138852 | all | common_cells | custom curated (team) | clawbio curated (team) | 0.989 | 0.988 | 0.0017 [-0.0083, 0.0112] | no_difference_shown | 10,403 |
| GSE138852 | all | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.986 | 0.960 | 0.0260 [-0.0418, 0.0909] | no_difference_shown | 10,339 |
| GSE138852 | all | common_cells | custom curated (team) | fable5.1 curated (team) | 0.995 | 0.997 | -0.0016 [-0.0048, 0.0014] | no_difference_shown | 10,053 |
| GSE138852 | all | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.960 | 0.987 | -0.0272 [-0.0853, 0.0333] | no_difference_shown | 10,234 |
| GSE138852 | all | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.964 | 0.997 | -0.0323 [-0.1002, 0.0384] | no_difference_shown | 9,895 |
| GSE138852 | all | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.997 | 0.992 | 0.0047 [-0.0028, 0.0122] | no_difference_shown | 10,467 |
| GSE243292 | all | all_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.914 | 0.765 | 0.1485 [0.1140, 0.1837] | x_higher | 122,606 |
| GSE243292 | all | all_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.940 | 0.765 | 0.1746 [0.1416, 0.2087] | x_higher | 122,606 |
| GSE243292 | all | all_cells | custom curated (team) | clawbio curated (team) | 0.940 | 0.914 | 0.0261 [0.0166, 0.0361] | x_higher | 122,606 |
| GSE243292 | all | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.940 | 0.868 | 0.0717 [0.0551, 0.0890] | x_higher | 122,606 |
| GSE243292 | all | all_cells | custom curated (team) | fable5.1 curated (team) | 0.940 | 0.855 | 0.0850 [0.0712, 0.0995] | x_higher | 122,606 |
| GSE243292 | all | all_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.868 | 0.765 | 0.1029 [0.0779, 0.1282] | x_higher | 122,606 |
| GSE243292 | all | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.868 | 0.914 | -0.0456 [-0.0596, -0.0320] | y_higher | 122,606 |
| GSE243292 | all | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.868 | 0.855 | 0.0133 [-0.0003, 0.0268] | no_difference_shown | 122,606 |
| GSE243292 | all | all_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.855 | 0.765 | 0.0896 [0.0557, 0.1239] | x_higher | 122,606 |
| GSE243292 | all | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.855 | 0.914 | -0.0589 [-0.0674, -0.0506] | y_higher | 122,606 |
| GSE243292 | all | common_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.990 | 0.966 | 0.0240 [0.0151, 0.0331] | x_higher | 91,792 |
| GSE243292 | all | common_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.985 | 0.956 | 0.0295 [0.0216, 0.0377] | x_higher | 95,100 |
| GSE243292 | all | common_cells | custom curated (team) | clawbio curated (team) | 0.991 | 0.989 | 0.0014 [0.0001, 0.0027] | x_higher | 111,209 |
| GSE243292 | all | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.981 | 0.910 | 0.0716 [0.0563, 0.0876] | x_higher | 116,834 |
| GSE243292 | all | common_cells | custom curated (team) | fable5.1 curated (team) | 0.992 | 0.990 | 0.0023 [0.0002, 0.0045] | x_higher | 104,697 |
| GSE243292 | all | common_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.906 | 0.951 | -0.0448 [-0.0598, -0.0299] | y_higher | 97,144 |
| GSE243292 | all | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.929 | 0.988 | -0.0593 [-0.0780, -0.0411] | y_higher | 112,298 |
| GSE243292 | all | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.944 | 0.989 | -0.0443 [-0.0564, -0.0325] | y_higher | 105,142 |
| GSE243292 | all | common_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.993 | 0.970 | 0.0224 [0.0139, 0.0311] | x_higher | 85,489 |
| GSE243292 | all | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.991 | 0.994 | -0.0024 [-0.0045, -0.0004] | y_higher | 105,292 |
| GSE263468 | all | all_cells | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) | 0.799 | 0.937 | -0.1380 [-0.1535, -0.1229] | y_higher | 424,528 |
| GSE263468 | all | all_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.917 | 0.799 | 0.1180 [0.0773, 0.1588] | x_higher | 424,528 |
| GSE263468 | all | all_cells | clawbio curated (team) | F2 MapMyCells (ours, no metadata) | 0.917 | 0.937 | -0.0200 [-0.0547, 0.0144] | no_difference_shown | 424,528 |
| GSE263468 | all | all_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.902 | 0.799 | 0.1027 [0.0630, 0.1427] | x_higher | 424,528 |
| GSE263468 | all | all_cells | custom curated (team) | clawbio curated (team) | 0.902 | 0.917 | -0.0153 [-0.0232, -0.0072] | y_higher | 424,528 |
| GSE263468 | all | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.902 | 0.876 | 0.0264 [0.0181, 0.0344] | x_higher | 424,528 |
| GSE263468 | all | all_cells | custom curated (team) | F2 MapMyCells (ours, no metadata) | 0.902 | 0.937 | -0.0354 [-0.0693, -0.0013] | y_higher | 424,528 |
| GSE263468 | all | all_cells | custom curated (team) | fable5.1 curated (team) | 0.902 | 0.883 | 0.0189 [-0.0091, 0.0472] | no_difference_shown | 424,528 |
| GSE263468 | all | all_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.876 | 0.799 | 0.0763 [0.0392, 0.1141] | x_higher | 424,528 |
| GSE263468 | all | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.876 | 0.917 | -0.0417 [-0.0556, -0.0272] | y_higher | 424,528 |
| GSE263468 | all | all_cells | custom MapMyCells per cell (team) | F2 MapMyCells (ours, no metadata) | 0.876 | 0.937 | -0.0617 [-0.0935, -0.0296] | y_higher | 424,528 |
| GSE263468 | all | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.876 | 0.883 | -0.0075 [-0.0368, 0.0224] | no_difference_shown | 424,528 |
| GSE263468 | all | all_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.883 | 0.799 | 0.0838 [0.0553, 0.1123] | x_higher | 424,528 |
| GSE263468 | all | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.883 | 0.917 | -0.0342 [-0.0610, -0.0074] | y_higher | 424,528 |
| GSE263468 | all | all_cells | fable5.1 curated (team) | F2 MapMyCells (ours, no metadata) | 0.883 | 0.937 | -0.0542 [-0.0727, -0.0359] | y_higher | 424,528 |
| GSE263468 | all | common_cells | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) | 0.994 | 0.963 | 0.0308 [0.0221, 0.0392] | x_higher | 340,993 |
| GSE263468 | all | common_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.997 | 0.995 | 0.0025 [0.0016, 0.0034] | x_higher | 314,676 |
| GSE263468 | all | common_cells | clawbio curated (team) | F2 MapMyCells (ours, no metadata) | 0.995 | 0.940 | 0.0550 [0.0394, 0.0699] | x_higher | 390,996 |
| GSE263468 | all | common_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.998 | 0.995 | 0.0023 [0.0015, 0.0031] | x_higher | 311,674 |
| GSE263468 | all | common_cells | custom curated (team) | clawbio curated (team) | 0.996 | 0.996 | -0.0001 [-0.0004, 0.0001] | no_difference_shown | 379,116 |
| GSE263468 | all | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.996 | 0.950 | 0.0454 [0.0324, 0.0578] | x_higher | 384,262 |
| GSE263468 | all | common_cells | custom curated (team) | F2 MapMyCells (ours, no metadata) | 0.996 | 0.948 | 0.0481 [0.0346, 0.0610] | x_higher | 384,249 |
| GSE263468 | all | common_cells | custom curated (team) | fable5.1 curated (team) | 0.997 | 0.997 | 0.0001 [-0.0001, 0.0002] | no_difference_shown | 356,579 |
| GSE263468 | all | common_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.966 | 0.994 | -0.0285 [-0.0368, -0.0198] | y_higher | 316,070 |
| GSE263468 | all | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.943 | 0.995 | -0.0523 [-0.0667, -0.0372] | y_higher | 388,149 |
| GSE263468 | all | common_cells | custom MapMyCells per cell (team) | F2 MapMyCells (ours, no metadata) | 0.942 | 0.939 | 0.0029 [0.0022, 0.0037] | x_higher | 393,981 |
| GSE263468 | all | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.944 | 0.995 | -0.0518 [-0.0666, -0.0364] | y_higher | 364,114 |
| GSE263468 | all | common_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.998 | 0.995 | 0.0027 [0.0018, 0.0035] | x_higher | 303,460 |
| GSE263468 | all | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.996 | 0.996 | -0.0004 [-0.0008, -0.0001] | y_higher | 365,570 |
| GSE263468 | all | common_cells | fable5.1 curated (team) | F2 MapMyCells (ours, no metadata) | 0.995 | 0.941 | 0.0539 [0.0385, 0.0687] | x_higher | 376,396 |
| GSE263468 | fraction=neun_sorted | all_cells | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) | 0.860 | 0.937 | -0.0769 [-0.0851, -0.0683] | y_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.907 | 0.860 | 0.0470 [0.0052, 0.0878] | x_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | clawbio curated (team) | F2 MapMyCells (ours, no metadata) | 0.907 | 0.937 | -0.0299 [-0.0689, 0.0084] | no_difference_shown | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.892 | 0.860 | 0.0324 [-0.0078, 0.0718] | no_difference_shown | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom curated (team) | clawbio curated (team) | 0.892 | 0.907 | -0.0146 [-0.0247, -0.0042] | y_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.892 | 0.868 | 0.0247 [0.0159, 0.0332] | x_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom curated (team) | F2 MapMyCells (ours, no metadata) | 0.892 | 0.937 | -0.0445 [-0.0832, -0.0061] | y_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom curated (team) | fable5.1 curated (team) | 0.892 | 0.873 | 0.0189 [-0.0136, 0.0517] | no_difference_shown | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.868 | 0.860 | 0.0076 [-0.0285, 0.0434] | no_difference_shown | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.868 | 0.907 | -0.0393 [-0.0547, -0.0233] | y_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom MapMyCells per cell (team) | F2 MapMyCells (ours, no metadata) | 0.868 | 0.937 | -0.0693 [-0.1049, -0.0336] | y_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.868 | 0.873 | -0.0058 [-0.0392, 0.0281] | no_difference_shown | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.873 | 0.860 | 0.0135 [-0.0136, 0.0396] | no_difference_shown | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.873 | 0.907 | -0.0335 [-0.0639, -0.0031] | y_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | all_cells | fable5.1 curated (team) | F2 MapMyCells (ours, no metadata) | 0.873 | 0.937 | -0.0634 [-0.0857, -0.0417] | y_higher | 259,454 |
| GSE263468 | fraction=neun_sorted | common_cells | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) | 0.996 | 0.965 | 0.0313 [0.0221, 0.0401] | x_higher | 223,927 |
| GSE263468 | fraction=neun_sorted | common_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.998 | 0.996 | 0.0016 [0.0009, 0.0023] | x_higher | 205,056 |
| GSE263468 | fraction=neun_sorted | common_cells | clawbio curated (team) | F2 MapMyCells (ours, no metadata) | 0.996 | 0.939 | 0.0576 [0.0409, 0.0737] | x_higher | 236,084 |
| GSE263468 | fraction=neun_sorted | common_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.998 | 0.997 | 0.0015 [0.0010, 0.0020] | x_higher | 203,422 |
| GSE263468 | fraction=neun_sorted | common_cells | custom curated (team) | clawbio curated (team) | 0.997 | 0.997 | 0.0001 [-0.0002, 0.0003] | no_difference_shown | 228,392 |
| GSE263468 | fraction=neun_sorted | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.997 | 0.949 | 0.0473 [0.0334, 0.0605] | x_higher | 232,210 |
| GSE263468 | fraction=neun_sorted | common_cells | custom curated (team) | F2 MapMyCells (ours, no metadata) | 0.997 | 0.946 | 0.0503 [0.0358, 0.0641] | x_higher | 232,205 |
| GSE263468 | fraction=neun_sorted | common_cells | custom curated (team) | fable5.1 curated (team) | 0.997 | 0.997 | 0.0002 [-0.0001, 0.0004] | no_difference_shown | 213,599 |
| GSE263468 | fraction=neun_sorted | common_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.967 | 0.996 | -0.0293 [-0.0381, -0.0200] | y_higher | 206,500 |
| GSE263468 | fraction=neun_sorted | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.941 | 0.996 | -0.0548 [-0.0702, -0.0386] | y_higher | 234,624 |
| GSE263468 | fraction=neun_sorted | common_cells | custom MapMyCells per cell (team) | F2 MapMyCells (ours, no metadata) | 0.940 | 0.937 | 0.0032 [0.0022, 0.0042] | x_higher | 238,790 |
| GSE263468 | fraction=neun_sorted | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.942 | 0.996 | -0.0544 [-0.0701, -0.0379] | y_higher | 218,830 |
| GSE263468 | fraction=neun_sorted | common_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.998 | 0.997 | 0.0017 [0.0010, 0.0023] | x_higher | 198,227 |
| GSE263468 | fraction=neun_sorted | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.996 | 0.997 | -0.0007 [-0.0011, -0.0003] | y_higher | 219,494 |
| GSE263468 | fraction=neun_sorted | common_cells | fable5.1 curated (team) | F2 MapMyCells (ours, no metadata) | 0.996 | 0.940 | 0.0564 [0.0399, 0.0722] | x_higher | 227,377 |
| GSE263468 | fraction=unsorted | all_cells | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) | 0.704 | 0.938 | -0.2340 [-0.2675, -0.2018] | y_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.934 | 0.704 | 0.2295 [0.1870, 0.2730] | x_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | clawbio curated (team) | F2 MapMyCells (ours, no metadata) | 0.934 | 0.938 | -0.0045 [-0.0350, 0.0257] | no_difference_shown | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.917 | 0.704 | 0.2130 [0.1710, 0.2564] | x_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom curated (team) | clawbio curated (team) | 0.917 | 0.934 | -0.0164 [-0.0219, -0.0107] | y_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.917 | 0.888 | 0.0289 [0.0195, 0.0378] | x_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom curated (team) | F2 MapMyCells (ours, no metadata) | 0.917 | 0.938 | -0.0210 [-0.0500, 0.0081] | no_difference_shown | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom curated (team) | fable5.1 curated (team) | 0.917 | 0.899 | 0.0189 [-0.0037, 0.0418] | no_difference_shown | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.888 | 0.704 | 0.1841 [0.1414, 0.2287] | x_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.888 | 0.934 | -0.0454 [-0.0587, -0.0312] | y_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom MapMyCells per cell (team) | F2 MapMyCells (ours, no metadata) | 0.888 | 0.938 | -0.0499 [-0.0770, -0.0222] | y_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.888 | 0.899 | -0.0101 [-0.0347, 0.0154] | no_difference_shown | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.899 | 0.704 | 0.1942 [0.1589, 0.2305] | x_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.899 | 0.934 | -0.0353 [-0.0580, -0.0127] | y_higher | 165,074 |
| GSE263468 | fraction=unsorted | all_cells | fable5.1 curated (team) | F2 MapMyCells (ours, no metadata) | 0.899 | 0.938 | -0.0398 [-0.0573, -0.0226] | y_higher | 165,074 |
| GSE263468 | fraction=unsorted | common_cells | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) | 0.991 | 0.961 | 0.0299 [0.0204, 0.0389] | x_higher | 117,066 |
| GSE263468 | fraction=unsorted | common_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.996 | 0.992 | 0.0043 [0.0027, 0.0058] | x_higher | 109,620 |
| GSE263468 | fraction=unsorted | common_cells | clawbio curated (team) | F2 MapMyCells (ours, no metadata) | 0.994 | 0.943 | 0.0510 [0.0346, 0.0664] | x_higher | 154,912 |
| GSE263468 | fraction=unsorted | common_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.996 | 0.992 | 0.0038 [0.0022, 0.0054] | x_higher | 108,252 |
| GSE263468 | fraction=unsorted | common_cells | custom curated (team) | clawbio curated (team) | 0.995 | 0.995 | -0.0005 [-0.0009, -0.0000] | y_higher | 150,724 |
| GSE263468 | fraction=unsorted | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.994 | 0.952 | 0.0424 [0.0286, 0.0554] | x_higher | 152,052 |
| GSE263468 | fraction=unsorted | common_cells | custom curated (team) | F2 MapMyCells (ours, no metadata) | 0.995 | 0.950 | 0.0448 [0.0304, 0.0584] | x_higher | 152,044 |
| GSE263468 | fraction=unsorted | common_cells | custom curated (team) | fable5.1 curated (team) | 0.996 | 0.996 | -0.0001 [-0.0004, 0.0002] | no_difference_shown | 142,980 |
| GSE263468 | fraction=unsorted | common_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.964 | 0.991 | -0.0270 [-0.0357, -0.0178] | y_higher | 109,570 |
| GSE263468 | fraction=unsorted | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.945 | 0.994 | -0.0485 [-0.0634, -0.0327] | y_higher | 153,525 |
| GSE263468 | fraction=unsorted | common_cells | custom MapMyCells per cell (team) | F2 MapMyCells (ours, no metadata) | 0.943 | 0.941 | 0.0025 [0.0013, 0.0036] | x_higher | 155,191 |
| GSE263468 | fraction=unsorted | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.946 | 0.994 | -0.0480 [-0.0632, -0.0318] | y_higher | 145,284 |
| GSE263468 | fraction=unsorted | common_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.997 | 0.992 | 0.0046 [0.0030, 0.0061] | x_higher | 105,233 |
| GSE263468 | fraction=unsorted | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.995 | 0.995 | -0.0001 [-0.0006, 0.0005] | no_difference_shown | 146,076 |
| GSE263468 | fraction=unsorted | common_cells | fable5.1 curated (team) | F2 MapMyCells (ours, no metadata) | 0.994 | 0.944 | 0.0502 [0.0337, 0.0656] | x_higher | 149,019 |
| GSE284141 | all | all_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.469 | 0.355 | 0.1145 [0.0870, 0.1414] | x_higher | 178,406 |
| GSE284141 | all | all_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.435 | 0.355 | 0.0806 [0.0620, 0.0985] | x_higher | 178,406 |
| GSE284141 | all | all_cells | custom curated (team) | clawbio curated (team) | 0.435 | 0.469 | -0.0339 [-0.0526, -0.0153] | y_higher | 178,406 |
| GSE284141 | all | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.435 | 0.401 | 0.0346 [0.0177, 0.0528] | x_higher | 178,406 |
| GSE284141 | all | all_cells | custom curated (team) | fable5.1 curated (team) | 0.435 | 0.458 | -0.0224 [-0.0507, 0.0068] | no_difference_shown | 178,406 |
| GSE284141 | all | all_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.401 | 0.355 | 0.0460 [0.0140, 0.0761] | x_higher | 178,406 |
| GSE284141 | all | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.401 | 0.469 | -0.0684 [-0.0958, -0.0426] | y_higher | 178,406 |
| GSE284141 | all | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.401 | 0.458 | -0.0570 [-0.0789, -0.0355] | y_higher | 178,406 |
| GSE284141 | all | all_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.458 | 0.355 | 0.1030 [0.0614, 0.1431] | x_higher | 178,406 |
| GSE284141 | all | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.458 | 0.469 | -0.0115 [-0.0346, 0.0107] | no_difference_shown | 178,406 |
| GSE284141 | all | common_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.955 | 0.932 | 0.0228 [0.0140, 0.0314] | x_higher | 52,763 |
| GSE284141 | all | common_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.959 | 0.946 | 0.0134 [0.0057, 0.0213] | x_higher | 53,933 |
| GSE284141 | all | common_cells | custom curated (team) | clawbio curated (team) | 0.936 | 0.941 | -0.0046 [-0.0086, -0.0003] | y_higher | 68,517 |
| GSE284141 | all | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.930 | 0.882 | 0.0487 [0.0309, 0.0664] | x_higher | 72,640 |
| GSE284141 | all | common_cells | custom curated (team) | fable5.1 curated (team) | 0.936 | 0.940 | -0.0047 [-0.0084, -0.0008] | y_higher | 66,072 |
| GSE284141 | all | common_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.914 | 0.938 | -0.0239 [-0.0348, -0.0128] | y_higher | 54,703 |
| GSE284141 | all | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.894 | 0.934 | -0.0395 [-0.0545, -0.0242] | y_higher | 68,825 |
| GSE284141 | all | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.875 | 0.920 | -0.0451 [-0.0664, -0.0235] | y_higher | 67,688 |
| GSE284141 | all | common_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.954 | 0.928 | 0.0260 [0.0164, 0.0354] | x_higher | 50,944 |
| GSE284141 | all | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.903 | 0.906 | -0.0026 [-0.0051, 0.0001] | no_difference_shown | 72,490 |
| GSE303823 | all | all_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.619 | 0.822 | -0.2033 [-0.4593, 0.0719] | no_difference_shown | 87,470 |
| GSE303823 | all | all_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.817 | 0.822 | -0.0051 [-0.1315, 0.1279] | no_difference_shown | 87,470 |
| GSE303823 | all | all_cells | custom curated (team) | clawbio curated (team) | 0.817 | 0.619 | 0.1982 [0.0230, 0.3607] | x_higher | 87,470 |
| GSE303823 | all | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.817 | 0.801 | 0.0166 [-0.0347, 0.0735] | no_difference_shown | 87,470 |
| GSE303823 | all | all_cells | custom curated (team) | fable5.1 curated (team) | 0.819 | 0.746 | 0.0728 [0.0289, 0.1199] | x_higher | 87,470 |
| GSE303823 | all | all_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.801 | 0.822 | -0.0217 [-0.1533, 0.1109] | no_difference_shown | 87,470 |
| GSE303823 | all | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.801 | 0.619 | 0.1817 [0.0048, 0.3402] | x_higher | 87,470 |
| GSE303823 | all | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.801 | 0.744 | 0.0567 [0.0180, 0.0931] | x_higher | 87,470 |
| GSE303823 | all | all_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.744 | 0.822 | -0.0784 [-0.2266, 0.0732] | no_difference_shown | 87,470 |
| GSE303823 | all | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.744 | 0.619 | 0.1250 [-0.0411, 0.2751] | no_difference_shown | 87,470 |
| GSE303823 | all | common_cells | clawbio curated (team) | Azimuth (ours, no metadata) | 0.990 | 0.982 | 0.0080 [0.0011, 0.0143] | x_higher | 46,804 |
| GSE303823 | all | common_cells | custom curated (team) | Azimuth (ours, no metadata) | 0.985 | 0.973 | 0.0115 [0.0023, 0.0197] | x_higher | 61,179 |
| GSE303823 | all | common_cells | custom curated (team) | clawbio curated (team) | 0.990 | 0.990 | 0.0002 [-0.0006, 0.0010] | no_difference_shown | 53,509 |
| GSE303823 | all | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.983 | 0.963 | 0.0201 [0.0030, 0.0360] | x_higher | 71,511 |
| GSE303823 | all | common_cells | custom curated (team) | fable5.1 curated (team) | 0.987 | 0.985 | 0.0017 [-0.0022, 0.0055] | no_difference_shown | 67,867 |
| GSE303823 | all | common_cells | custom MapMyCells per cell (team) | Azimuth (ours, no metadata) | 0.807 | 0.976 | -0.1695 [-0.3286, -0.0042] | y_higher | 72,079 |
| GSE303823 | all | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.976 | 0.990 | -0.0137 [-0.0284, 0.0020] | no_difference_shown | 53,561 |
| GSE303823 | all | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.884 | 0.843 | 0.0417 [-0.0063, 0.0879] | no_difference_shown | 75,166 |
| GSE303823 | all | common_cells | fable5.1 curated (team) | Azimuth (ours, no metadata) | 0.822 | 0.981 | -0.1588 [-0.3253, 0.0194] | no_difference_shown | 63,465 |
| GSE303823 | all | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.991 | 0.991 | -0.0006 [-0.0020, 0.0008] | no_difference_shown | 51,914 |
| GSE327289 | all | all_cells | custom curated (team) | clawbio curated (team) | 0.688 | 0.434 | 0.2538 [0.1273, 0.3748] | x_higher | 37,265 |
| GSE327289 | all | all_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.688 | 0.908 | -0.2200 [-0.2458, -0.1939] | y_higher | 37,265 |
| GSE327289 | all | all_cells | custom curated (team) | fable5.1 curated (team) | 0.688 | 0.763 | -0.0746 [-0.1018, -0.0478] | y_higher | 37,265 |
| GSE327289 | all | all_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.908 | 0.434 | 0.4738 [0.3363, 0.6055] | x_higher | 37,265 |
| GSE327289 | all | all_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.908 | 0.763 | 0.1454 [0.1093, 0.1807] | x_higher | 37,265 |
| GSE327289 | all | all_cells | fable5.1 curated (team) | clawbio curated (team) | 0.763 | 0.434 | 0.3284 [0.2035, 0.4482] | x_higher | 37,265 |
| GSE327289 | all | common_cells | custom curated (team) | clawbio curated (team) | 0.961 | 1.000 | -0.0388 [-0.0537, -0.0233] | y_higher | 12,682 |
| GSE327289 | all | common_cells | custom curated (team) | custom MapMyCells per cell (team) | 0.955 | 0.995 | -0.0393 [-0.0493, -0.0292] | y_higher | 25,920 |
| GSE327289 | all | common_cells | custom curated (team) | fable5.1 curated (team) | 0.975 | 0.985 | -0.0099 [-0.0174, -0.0025] | y_higher | 22,882 |
| GSE327289 | all | common_cells | custom MapMyCells per cell (team) | clawbio curated (team) | 0.997 | 1.000 | -0.0028 [-0.0046, -0.0008] | y_higher | 15,180 |
| GSE327289 | all | common_cells | custom MapMyCells per cell (team) | fable5.1 curated (team) | 0.998 | 0.985 | 0.0122 [0.0082, 0.0162] | x_higher | 26,752 |
| GSE327289 | all | common_cells | fable5.1 curated (team) | clawbio curated (team) | 0.989 | 1.000 | -0.0109 [-0.0173, -0.0044] | y_higher | 13,506 |

## 4. Per-class Jaccard against the authors (both labelled)

Each cell: J, Wilson interval, verdict; `s` suppressed (union under the minimum); `n/c` a class one side never uses in that study.

### GSE138852, all

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) |
|---|---|---|---|---|---|
| Exc | n/c (0/114) | n/c (0/197) | n/c (0/68) | n/c (0/331) | n/c (0/210) |
| Inh | n/c (0/406) | n/c (0/659) | n/c (0/447) | n/c (0/587) | n/c (0/495) |
| Ast | 0.994 [0.93, 1.00] C (∪=2,075) | 0.953 [0.61, 1.00] I (∪=2,115) | 0.999 [0.95, 1.00] C (∪=2,031) | 0.987 [0.74, 1.00] I (∪=2,099) | 0.985 [0.94, 1.00] C (∪=2,154) |
| Oli | 0.990 [0.97, 1.00] C (∪=6,966) | 0.974 [0.86, 1.00] C (∪=6,958) | 0.997 [0.97, 1.00] C (∪=7,009) | 0.990 [0.95, 1.00] C (∪=7,275) | 0.988 [0.96, 1.00] C (∪=7,393) |
| OPC | 0.960 [0.46, 1.00] I (∪=1,110) | 0.858 [0.20, 0.99] I (∪=1,166) | 0.985 [0.47, 1.00] I (∪=1,077) | 0.973 [0.39, 1.00] I (∪=1,104) | 0.961 [0.47, 1.00] I (∪=1,122) |
| Mic | 0.937 [0.81, 0.98] C (∪=458) | 0.942 [0.82, 0.98] C (∪=411) | 1.000 [0.61, 1.00] I (∪=389) | 0.967 [0.93, 0.99] C (∪=449) | 0.939 [0.82, 0.98] C (∪=472) |
| Mye |  | n/c (0/43) | n/c (0/39) |  | n/c (0/1) |
| Lym | n/c (0/6) | n/c (0/13) | n/c (0/9) |  | n/c (0/7) |
| End | s (∪=24) | s (∪=27) | s (∪=26) | s (∪=26) | s (∪=26) |
| Mur | n/c (0/110) | n/c (0/86) | n/c (0/53) | n/c (0/35) | n/c (0/111) |
| Fib | n/c (0/3) | n/c (0/75) | n/c (0/36) | n/c (0/66) | n/c (0/3) |
| Epe | n/c (0/7) |  | n/c (0/5) |  | n/c (0/7) |

### GSE243292, all

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) | Azimuth (ours, no metadata) |
|---|---|---|---|---|---|---|
| Exc | 0.984 [0.98, 0.99] C (∪=37,632) | 0.921 [0.90, 0.94] C (∪=39,597) | 0.995 [0.99, 1.00] C (∪=32,941) | 0.991 [0.99, 0.99] C (∪=36,450) | 0.971 [0.96, 0.98] C (∪=39,772) | 0.976 [0.97, 0.98] C (∪=35,866) |
| Inh | 0.963 [0.95, 0.97] C (∪=11,803) | 0.856 [0.82, 0.89] C (∪=13,303) | 0.988 [0.98, 0.99] C (∪=10,399) | 0.982 [0.97, 0.99] C (∪=11,019) | 0.943 [0.92, 0.96] C (∪=12,363) | 0.962 [0.96, 0.97] C (∪=11,086) |
| Ast | 0.985 [0.97, 0.99] C (∪=14,058) | 0.854 [0.80, 0.89] C (∪=15,807) | 0.990 [0.97, 1.00] C (∪=12,387) | 0.990 [0.98, 1.00] C (∪=13,098) | 0.931 [0.90, 0.95] C (∪=15,773) | 0.923 [0.89, 0.95] C (∪=14,134) |
| Oli | 0.988 [0.98, 0.99] C (∪=43,742) | 0.896 [0.87, 0.92] C (∪=47,941) | 0.988 [0.98, 0.99] C (∪=41,848) | 0.990 [0.99, 0.99] C (∪=43,505) | 0.958 [0.95, 0.96] C (∪=45,335) | 0.956 [0.94, 0.97] C (∪=33,189) |
| OPC | 0.974 [0.96, 0.98] C (∪=6,821) | 0.753 [0.70, 0.80] I (∪=7,289) | 0.991 [0.98, 1.00] C (∪=5,732) | 0.990 [0.98, 0.99] C (∪=6,031) | 0.965 [0.95, 0.98] C (∪=6,904) | 0.789 [0.68, 0.87] I (∪=3,246) |
| Mic | 0.946 [0.91, 0.97] C (∪=3,980) | 0.751 [0.63, 0.84] I (∪=3,837) | 0.918 [0.80, 0.97] C (∪=2,864) | 0.940 [0.87, 0.97] C (∪=3,564) | 0.940 [0.90, 0.97] C (∪=4,019) | 0.842 [0.74, 0.91] I (∪=2,892) |
| Mye |  | n/c (0/208) | n/c (0/197) |  |  | n/c (0/95) |
| Lym | n/c (0/3) | n/c (0/13) | n/c (0/16) |  | n/c (0/3) | n/c (0/7) |
| End | 0.944 [0.90, 0.97] C (∪=443) | 0.702 [0.63, 0.77] I (∪=486) | 0.964 [0.92, 0.98] C (∪=338) | 0.895 [0.84, 0.94] C (∪=421) | 0.939 [0.90, 0.96] C (∪=445) | 0.801 [0.75, 0.85] I (∪=372) |
| Mur | n/c (0/582) | n/c (0/553) | n/c (0/275) | n/c (0/211) | n/c (0/588) | n/c (0/177) |
| Fib | n/c (0/11) | n/c (0/277) | n/c (0/152) | n/c (0/225) | n/c (0/11) | n/c (0/82) |
| Epe | n/c (0/7) |  | n/c (0/8) |  | n/c (0/7) |  |

### GSE263468, all

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) |
|---|---|---|---|---|---|---|---|
| Exc | 0.997 [1.00, 1.00] C (∪=250,959) | 0.959 [0.95, 0.97] C (∪=260,518) | 0.997 [1.00, 1.00] C (∪=246,637) | 0.997 [1.00, 1.00] C (∪=260,057) | 0.994 [0.99, 1.00] C (∪=283,246) | 0.997 [1.00, 1.00] C (∪=243,145) | 0.957 [0.94, 0.97] C (∪=283,543) |
| Inh | 0.992 [0.99, 0.99] C (∪=73,129) | 0.892 [0.86, 0.92] C (∪=81,359) | 0.991 [0.99, 0.99] C (∪=71,138) | 0.991 [0.99, 0.99] C (∪=71,323) | 0.982 [0.98, 0.99] C (∪=80,480) | 0.990 [0.99, 0.99] C (∪=71,570) | 0.890 [0.86, 0.92] C (∪=88,244) |
| Ast | 0.997 [1.00, 1.00] C (∪=14,561) | 0.926 [0.90, 0.95] C (∪=15,316) | 0.997 [0.99, 1.00] C (∪=14,115) | 0.997 [1.00, 1.00] C (∪=14,154) | 0.992 [0.99, 0.99] C (∪=14,791) | 0.994 [0.99, 1.00] C (∪=10,488) | 0.915 [0.88, 0.94] C (∪=15,654) |
| Oli | 0.996 [0.99, 1.00] C (∪=35,887) | 0.975 [0.96, 0.98] C (∪=36,553) | 0.997 [0.99, 1.00] C (∪=35,050) | 0.995 [0.99, 1.00] C (∪=35,835) | 0.992 [0.99, 0.99] C (∪=36,717) | 0.982 [0.97, 0.99] C (∪=13,102) | 0.974 [0.96, 0.98] C (∪=37,125) |
| OPC | 0.994 [0.99, 1.00] C (∪=5,740) | 0.825 [0.77, 0.87] C (∪=6,560) | 0.995 [0.99, 1.00] C (∪=5,643) | 0.993 [0.99, 1.00] C (∪=5,736) | 0.982 [0.97, 0.99] C (∪=5,864) | 0.908 [0.87, 0.94] C (∪=877) | 0.784 [0.72, 0.84] I (∪=7,000) |
| Mic | 0.986 [0.97, 0.99] C (∪=4,839) | 0.972 [0.94, 0.99] C (∪=4,668) | 0.990 [0.98, 0.99] C (∪=4,678) | 0.989 [0.98, 0.99] C (∪=4,964) | 0.982 [0.97, 0.99] C (∪=5,123) | 0.990 [0.98, 1.00] C (∪=2,771) | 0.965 [0.94, 0.98] C (∪=4,979) |
| Mye |  | n/c (0/220) | n/c (0/262) |  | n/c (0/26) | n/c (0/289) | n/c (0/286) |
| Lym | n/c (0/9) | n/c (0/83) | n/c (0/19) |  | n/c (0/12) | n/c (0/50) | n/c (0/55) |
| End | 0.291 [0.13, 0.53] D (∪=79) | 0.090 [0.04, 0.20] D (∪=256) | 0.305 [0.12, 0.58] D (∪=59) | 0.322 [0.13, 0.59] D (∪=59) | 0.239 [0.11, 0.45] D (∪=109) | 0.414 [0.20, 0.67] D (∪=58) | 0.081 [0.03, 0.18] D (∪=309) |
| Mur | 0.275 [0.17, 0.41] D (∪=142) | 0.069 [0.04, 0.12] D (∪=464) | 0.252 [0.14, 0.40] D (∪=107) | 0.127 [0.05, 0.28] D (∪=102) | 0.205 [0.13, 0.30] D (∪=205) | 0.463 [0.30, 0.63] D (∪=67) | 0.058 [0.03, 0.10] D (∪=650) |
| Fib | s (∪=23) | 0.080 [0.04, 0.14] D (∪=238) | 0.567 [0.29, 0.81] I (∪=30) | 0.465 [0.31, 0.63] D (∪=43) | 0.023 [0.00, 0.15] D (∪=44) | s (∪=16) | 0.090 [0.05, 0.17] D (∪=221) |
| Epe | n/c (0/5) |  | n/c (0/9) |  | n/c (0/5) |  |  |

### GSE263468, fraction=neun_sorted

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) |
|---|---|---|---|---|---|---|---|
| Exc | 0.998 [1.00, 1.00] C (∪=180,405) | 0.961 [0.95, 0.97] C (∪=186,876) | 0.998 [1.00, 1.00] C (∪=177,585) | 0.998 [1.00, 1.00] C (∪=186,335) | 0.994 [0.99, 1.00] C (∪=202,987) | 0.997 [1.00, 1.00] C (∪=174,444) | 0.960 [0.95, 0.97] C (∪=203,093) |
| Inh | 0.993 [0.99, 0.99] C (∪=50,112) | 0.896 [0.86, 0.92] C (∪=55,520) | 0.991 [0.99, 0.99] C (∪=48,473) | 0.991 [0.99, 0.99] C (∪=48,412) | 0.982 [0.98, 0.99] C (∪=55,224) | 0.991 [0.99, 0.99] C (∪=48,828) | 0.894 [0.86, 0.92] C (∪=60,321) |
| Ast | 0.995 [0.98, 1.00] C (∪=961) | 0.660 [0.52, 0.77] I (∪=1,415) | 0.992 [0.98, 1.00] C (∪=866) | 0.989 [0.97, 1.00] C (∪=871) | 0.964 [0.93, 0.98] C (∪=1,006) | 0.993 [0.97, 1.00] C (∪=710) | 0.612 [0.48, 0.73] D (∪=1,546) |
| Oli | 0.977 [0.93, 0.99] C (∪=819) | 0.744 [0.54, 0.88] I (∪=1,073) | 0.979 [0.90, 1.00] C (∪=665) | 0.978 [0.90, 1.00] C (∪=669) | 0.944 [0.86, 0.98] C (∪=891) | 0.944 [0.62, 0.99] I (∪=269) | 0.752 [0.57, 0.88] I (∪=1,101) |
| OPC | 0.987 [0.95, 1.00] C (∪=150) | 0.221 [0.16, 0.30] D (∪=615) | 0.984 [0.93, 1.00] C (∪=125) | 0.979 [0.93, 0.99] C (∪=140) | 0.798 [0.68, 0.88] I (∪=188) | s (∪=19) | 0.160 [0.11, 0.22] D (∪=858) |
| Mic | 0.974 [0.90, 0.99] C (∪=195) | 0.868 [0.70, 0.95] I (∪=197) | 0.973 [0.89, 0.99] C (∪=150) | 0.975 [0.90, 0.99] C (∪=158) | 0.964 [0.86, 0.99] C (∪=221) | 0.962 [0.82, 0.99] C (∪=130) | 0.784 [0.59, 0.90] I (∪=245) |
| Mye |  | n/c (0/33) | n/c (0/7) |  | n/c (0/9) | n/c (0/12) | n/c (0/69) |
| Lym |  | n/c (0/46) |  |  | n/c (0/1) | n/c (0/4) | n/c (0/23) |
| End | s (∪=13) | 0.029 [0.01, 0.08] D (∪=140) | s (∪=12) | s (∪=10) | s (∪=27) | s (∪=12) | 0.029 [0.01, 0.09] D (∪=173) |
| Mur | s (∪=18) | 0.023 [0.01, 0.08] D (∪=216) | s (∪=11) | s (∪=8) | 0.143 [0.05, 0.35] D (∪=42) | s (∪=13) | 0.019 [0.01, 0.06] D (∪=321) |
| Fib | s (∪=0) | 0.000 [0.00, 0.10] D (∪=123) | s (∪=0) | s (∪=4) | s (∪=14) | s (∪=2) | 0.000 [0.00, 0.10] D (∪=120) |
| Epe |  |  | n/c (0/2) |  |  |  |  |

### GSE263468, fraction=unsorted

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) | Azimuth (ours, no metadata) | F2 MapMyCells (ours, no metadata) |
|---|---|---|---|---|---|---|---|
| Exc | 0.996 [0.99, 1.00] C (∪=70,554) | 0.951 [0.94, 0.96] C (∪=73,642) | 0.996 [0.99, 1.00] C (∪=69,052) | 0.995 [0.99, 1.00] C (∪=73,722) | 0.991 [0.99, 0.99] C (∪=80,259) | 0.996 [0.99, 1.00] C (∪=68,701) | 0.949 [0.93, 0.96] C (∪=80,450) |
| Inh | 0.992 [0.99, 1.00] C (∪=23,017) | 0.884 [0.84, 0.92] C (∪=25,839) | 0.990 [0.98, 0.99] C (∪=22,665) | 0.989 [0.98, 0.99] C (∪=22,911) | 0.981 [0.97, 0.99] C (∪=25,256) | 0.986 [0.98, 0.99] C (∪=22,742) | 0.881 [0.84, 0.91] C (∪=27,923) |
| Ast | 0.997 [1.00, 1.00] C (∪=13,600) | 0.953 [0.93, 0.97] C (∪=13,901) | 0.997 [1.00, 1.00] C (∪=13,249) | 0.998 [1.00, 1.00] C (∪=13,283) | 0.994 [0.99, 1.00] C (∪=13,785) | 0.994 [0.99, 1.00] C (∪=9,778) | 0.948 [0.93, 0.96] C (∪=14,108) |
| Oli | 0.996 [0.99, 1.00] C (∪=35,068) | 0.982 [0.97, 0.99] C (∪=35,480) | 0.997 [0.99, 1.00] C (∪=34,385) | 0.995 [0.99, 1.00] C (∪=35,166) | 0.993 [0.99, 1.00] C (∪=35,826) | 0.983 [0.97, 0.99] C (∪=12,833) | 0.981 [0.97, 0.99] C (∪=36,024) |
| OPC | 0.994 [0.99, 1.00] C (∪=5,590) | 0.887 [0.85, 0.92] C (∪=5,945) | 0.995 [0.99, 1.00] C (∪=5,518) | 0.994 [0.99, 1.00] C (∪=5,596) | 0.988 [0.98, 0.99] C (∪=5,676) | 0.909 [0.87, 0.94] C (∪=858) | 0.871 [0.83, 0.91] C (∪=6,142) |
| Mic | 0.986 [0.97, 0.99] C (∪=4,644) | 0.976 [0.95, 0.99] C (∪=4,471) | 0.990 [0.98, 0.99] C (∪=4,528) | 0.990 [0.98, 0.99] C (∪=4,806) | 0.982 [0.97, 0.99] C (∪=4,902) | 0.992 [0.98, 1.00] C (∪=2,641) | 0.974 [0.95, 0.99] C (∪=4,734) |
| Mye |  | n/c (0/187) | n/c (0/255) |  | n/c (0/17) | n/c (0/277) | n/c (0/217) |
| Lym | n/c (0/9) | n/c (0/37) | n/c (0/19) |  | n/c (0/11) | n/c (0/46) | n/c (0/32) |
| End | 0.288 [0.11, 0.57] D (∪=66) | 0.164 [0.06, 0.36] D (∪=116) | 0.340 [0.12, 0.66] D (∪=47) | 0.347 [0.12, 0.67] D (∪=49) | 0.256 [0.11, 0.50] D (∪=82) | 0.435 [0.17, 0.74] D (∪=46) | 0.147 [0.06, 0.32] D (∪=136) |
| Mur | 0.274 [0.16, 0.43] D (∪=124) | 0.109 [0.06, 0.18] D (∪=248) | 0.271 [0.15, 0.44] D (∪=96) | 0.128 [0.05, 0.30] D (∪=94) | 0.221 [0.13, 0.34] D (∪=163) | 0.463 [0.24, 0.70] D (∪=54) | 0.097 [0.06, 0.16] D (∪=329) |
| Fib | s (∪=23) | 0.165 [0.09, 0.28] D (∪=115) | 0.567 [0.29, 0.81] I (∪=30) | 0.513 [0.34, 0.69] D (∪=39) | 0.033 [0.00, 0.22] D (∪=30) | s (∪=14) | 0.198 [0.11, 0.34] D (∪=101) |
| Epe | n/c (0/5) |  | n/c (0/7) |  | n/c (0/5) |  |  |

### GSE284141, all

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) | Azimuth (ours, no metadata) |
|---|---|---|---|---|---|---|
| Exc | 0.873 [0.64, 0.96] I (∪=14,119) | 0.761 [0.56, 0.89] I (∪=16,402) | 0.732 [0.53, 0.87] I (∪=15,483) | 0.739 [0.49, 0.89] I (∪=13,782) | 0.730 [0.56, 0.85] I (∪=19,700) | 0.901 [0.78, 0.96] C (∪=14,244) |
| Inh | 0.982 [0.95, 0.99] C (∪=9,166) | 0.838 [0.69, 0.92] I (∪=10,823) | 0.954 [0.87, 0.99] C (∪=9,005) | 0.989 [0.98, 0.99] C (∪=8,728) | 0.925 [0.81, 0.97] C (∪=10,053) | 0.937 [0.87, 0.97] C (∪=9,270) |
| Ast | 0.978 [0.95, 0.99] C (∪=9,738) | 0.918 [0.85, 0.96] C (∪=10,250) | 0.920 [0.83, 0.97] C (∪=10,192) | 0.947 [0.89, 0.98] C (∪=10,163) | 0.916 [0.84, 0.96] C (∪=11,277) | 0.955 [0.92, 0.98] C (∪=8,355) |
| Oli | 0.937 [0.81, 0.98] C (∪=24,672) | 0.895 [0.81, 0.95] C (∪=25,675) | 0.897 [0.80, 0.95] C (∪=28,201) | 0.910 [0.80, 0.96] C (∪=28,357) | 0.886 [0.79, 0.94] C (∪=29,836) | 0.926 [0.87, 0.96] C (∪=16,709) |
| OPC | 0.994 [0.99, 1.00] C (∪=6,069) | 0.861 [0.80, 0.91] C (∪=6,477) | 0.983 [0.95, 0.99] C (∪=5,724) | 0.994 [0.99, 1.00] C (∪=5,930) | 0.974 [0.94, 0.99] C (∪=6,465) | 0.842 [0.79, 0.89] C (∪=1,695) |
| Mic | 0.986 [0.98, 0.99] C (∪=6,489) | 0.932 [0.91, 0.95] C (∪=6,258) | 0.982 [0.96, 0.99] C (∪=6,923) | 0.987 [0.98, 0.99] C (∪=7,390) | 0.975 [0.96, 0.98] C (∪=7,803) | 0.956 [0.93, 0.97] C (∪=5,421) |
| Mye |  | n/c (0/403) | n/c (0/358) |  | n/c (0/38) | n/c (0/218) |
| Lym | 0.792 [0.68, 0.87] I (∪=221) | 0.660 [0.46, 0.82] I (∪=291) | 0.701 [0.55, 0.82] I (∪=304) | 0.777 [0.62, 0.88] I (∪=314) | 0.592 [0.41, 0.75] I (∪=431) | 0.360 [0.20, 0.56] D (∪=602) |
| End | 0.878 [0.83, 0.92] C (∪=2,650) | 0.672 [0.57, 0.76] I (∪=2,708) | 0.755 [0.66, 0.83] I (∪=3,717) | 0.666 [0.58, 0.74] D (∪=5,156) | 0.694 [0.61, 0.77] I (∪=5,041) | 0.818 [0.77, 0.86] C (∪=2,240) |
| Mur | 0.695 [0.59, 0.78] I (∪=2,025) | 0.648 [0.55, 0.74] D (∪=2,111) | 0.756 [0.68, 0.82] I (∪=1,937) | 0.767 [0.71, 0.82] I (∪=2,112) | 0.648 [0.56, 0.73] D (∪=2,923) | 0.863 [0.82, 0.89] C (∪=1,595) |
| Fib | 0.007 [0.00, 0.03] D (∪=435) | 0.581 [0.48, 0.68] D (∪=611) | 0.584 [0.48, 0.68] D (∪=579) | 0.819 [0.77, 0.86] C (∪=652) | 0.080 [0.04, 0.14] D (∪=688) | 0.750 [0.64, 0.84] I (∪=196) |
| Epe | n/c (0/4) |  | n/c (0/7) |  | n/c (0/5) |  |

### GSE303823, all

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) | Azimuth (ours, no metadata) |
|---|---|---|---|---|---|---|
| Exc | 0.979 [0.95, 0.99] C (∪=17,660) | 0.710 [0.36, 0.92] I (∪=24,355) | 0.729 [0.37, 0.93] I (∪=22,581) | 0.985 [0.96, 0.99] C (∪=14,877) | 0.658 [0.32, 0.89] I (∪=26,824) | 0.979 [0.96, 0.99] C (∪=17,474) |
| Inh | 0.951 [0.88, 0.98] C (∪=7,491) | 0.623 [0.40, 0.80] I (∪=19,125) | 0.560 [0.27, 0.81] I (∪=13,931) | 0.968 [0.92, 0.99] C (∪=6,649) | 0.517 [0.27, 0.75] I (∪=19,204) | 0.973 [0.96, 0.98] C (∪=18,250) |
| Ast | 0.995 [0.98, 1.00] C (∪=8,596) | 0.981 [0.95, 0.99] C (∪=9,000) | 0.993 [0.94, 1.00] C (∪=7,780) | 0.999 [1.00, 1.00] C (∪=5,155) | 0.990 [0.97, 1.00] C (∪=8,676) | 0.978 [0.94, 0.99] C (∪=7,113) |
| Oli | 0.993 [0.97, 1.00] C (∪=30,583) | 0.964 [0.92, 0.99] C (∪=32,965) | 0.990 [0.96, 1.00] C (∪=30,875) | 0.998 [0.99, 1.00] C (∪=23,059) | 0.987 [0.95, 1.00] C (∪=32,226) | 0.986 [0.96, 1.00] C (∪=26,149) |
| OPC | 0.996 [0.99, 1.00] C (∪=3,842) | 0.905 [0.82, 0.95] C (∪=3,997) | 0.995 [0.99, 1.00] C (∪=3,611) | 0.999 [0.99, 1.00] C (∪=2,207) | 0.980 [0.95, 0.99] C (∪=3,912) | 0.935 [0.87, 0.97] C (∪=1,573) |
| Mic | 0.941 [0.81, 0.98] C (∪=3,626) | 0.801 [0.61, 0.91] I (∪=3,562) | 0.940 [0.81, 0.98] C (∪=2,765) | 0.984 [0.96, 0.99] C (∪=1,952) | 0.936 [0.80, 0.98] C (∪=3,655) | 0.882 [0.70, 0.96] I (∪=2,472) |
| Mye |  | n/c (0/99) | n/c (0/145) |  | n/c (0/2) | n/c (0/135) |
| Lym | n/c (0/32) | n/c (0/38) | n/c (0/37) |  | n/c (0/35) | n/c (0/36) |
| End | 0.957 [0.86, 0.99] C (∪=533) | 0.858 [0.70, 0.94] I (∪=506) | 0.683 [0.11, 0.97] I (∪=464) | 0.903 [0.80, 0.96] C (∪=257) | 0.764 [0.25, 0.97] I (∪=699) | 0.982 [0.93, 1.00] C (∪=443) |
| Mur | n/c (0/493) | n/c (0/368) | n/c (0/280) | n/c (0/181) | n/c (0/500) | n/c (0/236) |
| Fib | n/c (0/296) | n/c (0/217) | n/c (0/156) | n/c (0/104) | n/c (0/302) | n/c (0/129) |
| Epe | 0.969 [0.17, 1.00] I (∪=1,131) | n/c (1,139/0) | 0.958 [0.29, 1.00] I (∪=1,115) | n/c (1,139/0) | 0.969 [0.17, 1.00] I (∪=1,140) | n/c (1,139/0) |

### GSE327289, all

| Class | custom curated (team) | custom MapMyCells per cell (team) | fable5.1 curated (team) | clawbio curated (team) | best available (teams first, ours for the rest) |
|---|---|---|---|---|---|
| Exc | n/c (0/2) | n/c (0/3) |  |  | n/c (0/2) |
| Inh | n/c (0/4) | n/c (0/21) | n/c (0/7) | n/c (0/50) | n/c (0/7) |
| Ast | n/c (0/555) | n/c (0/764) | n/c (0/1,251) | n/c (0/855) | n/c (0/611) |
| Oli | n/c (0/45) | n/c (0/69) | n/c (0/222) | n/c (0/121) | n/c (0/132) |
| OPC | n/c (0/2) | n/c (0/17) | n/c (0/1) |  | n/c (0/2) |
| Mic | n/c (0/7,501) | n/c (0/1,420) | n/c (0/3,740) | n/c (0/333) | n/c (0/7,584) |
| Mye | 0.774 [0.57, 0.90] I (∪=199) | 0.990 [0.98, 0.99] C (∪=5,797) | 0.988 [0.97, 0.99] C (∪=3,540) | 1.000 [1.00, 1.00] C (∪=2,136) | 0.796 [0.62, 0.90] I (∪=221) |
| Lym | 0.997 [0.99, 1.00] C (∪=5,959) | 0.998 [1.00, 1.00] C (∪=7,012) | 0.994 [0.98, 1.00] C (∪=6,310) | 1.000 [0.86, 1.00] C (∪=3,292) | 0.997 [0.99, 1.00] C (∪=6,855) |
| End | 0.987 [0.98, 0.99] C (∪=10,601) | 0.995 [0.99, 1.00] C (∪=10,622) | 0.999 [1.00, 1.00] C (∪=9,615) | 0.999 [1.00, 1.00] C (∪=6,737) | 0.987 [0.98, 0.99] C (∪=10,643) |
| Mur | 0.909 [0.89, 0.93] C (∪=6,671) | 0.993 [0.99, 1.00] C (∪=6,109) | 0.968 [0.96, 0.97] C (∪=5,241) | 0.998 [0.99, 1.00] C (∪=1,960) | 0.909 [0.89, 0.93] C (∪=6,688) |
| Fib | 0.874 [0.84, 0.90] C (∪=3,275) | 0.995 [0.99, 1.00] C (∪=3,686) | 0.943 [0.93, 0.96] C (∪=2,878) | 1.000 [0.86, 1.00] C (∪=1,186) | 0.875 [0.84, 0.90] C (∪=3,320) |
| Epe | n/c (0/34) |  | n/c (0/1) |  | n/c (0/34) |

## 5. Where each labelling and the authors disagree most

Classes with the lowest Jaccard (both labelled, not suppressed) against the authors, teams first, then ours: where the authors' cells of that class went, and what that labelling's cells of the class were according to the authors (shares of all deposited cells of the class, including cells one side did not label).

| Study | Subset | Labelling | Class | J [W] | Authors' cells | Its cells | Authors' cells went to | Its cells were, by the authors |
|---|---|---|---|---|---|---|---|---|
| GSE284141 | all | custom curated (team) | Fib | 0.007 [0.00, 0.03] | 432 | 6 | Mur 59.1% (409); absent 33.5% (232); outside 3.9% (27) | absent 62.5% (10); Ast 12.5% (2); End 6.2% (1) |
| GSE263468 | all | custom MapMyCells per cell (team) | Mur | 0.069 [0.04, 0.12] | 91 | 405 | absent 23.3% (31); End 10.5% (14); Ast 8.3% (11) | Exc 75.1% (304); Ast 7.4% (30); Inh 5.2% (21) |
| GSE263468 | all | custom MapMyCells per cell (team) | Fib | 0.080 [0.04, 0.14] | 21 | 236 | Inh 4.5% (1); Ast 4.5% (1); absent 4.5% (1) | Exc 70.3% (166); Ast 7.2% (17); Inh 5.9% (14) |
| GSE263468 | all | custom MapMyCells per cell (team) | End | 0.090 [0.04, 0.20] | 24 | 255 | absent 14.3% (4); Ast 3.6% (1) | Exc 67.1% (171); Inh 7.8% (20); Mur 5.5% (14) |
| GSE263468 | all | clawbio curated (team) | Mur | 0.127 [0.05, 0.28] | 97 | 18 | absent 27.1% (36); Mic 18.8% (25); End 13.5% (18) | Exc 11.1% (2); Inh 11.1% (2); Fib 5.6% (1) |
| GSE263468 | all | fable5.1 curated (team) | Mur | 0.252 [0.14, 0.40] | 82 | 52 | absent 24.1% (32); Mic 12.0% (16); End 11.3% (15) | Exc 15.4% (8); Fib 9.6% (5); Inh 7.7% (4) |
| GSE263468 | all | custom curated (team) | Mur | 0.275 [0.17, 0.41] | 84 | 97 | absent 23.3% (31); End 10.5% (14); Mic 9.0% (12) | Fib 21.6% (21); Oli 13.4% (13); Exc 12.4% (12) |
| GSE263468 | all | custom curated (team) | End | 0.291 [0.13, 0.53] | 24 | 78 | absent 14.3% (4); Ast 3.6% (1) | Mur 17.9% (14); Oli 16.7% (13); Exc 14.1% (11) |
| GSE263468 | all | fable5.1 curated (team) | End | 0.305 [0.12, 0.58] | 18 | 59 | absent 35.7% (10) | Mur 25.4% (15); Exc 23.7% (14); Mic 10.2% (6) |
| GSE263468 | all | clawbio curated (team) | End | 0.322 [0.13, 0.59] | 19 | 59 | absent 32.1% (9) | Mur 30.5% (18); Exc 18.6% (11); Mic 8.5% (5) |
| GSE263468 | all | clawbio curated (team) | Fib | 0.465 [0.31, 0.63] | 22 | 41 | Ast 4.5% (1); Mur 4.5% (1) | Mur 24.4% (10); Exc 12.2% (5); Inh 7.3% (3) |
| GSE303823 | all | fable5.1 curated (team) | Inh | 0.560 [0.27, 0.81] | 13,928 | 7,808 | Exc 31.9% (6,120); outside 24.1% (4,637); absent 3.4% (647) | Oli 0.0% (2); End 0.0% (1) |
| GSE263468 | all | fable5.1 curated (team) | Fib | 0.567 [0.29, 0.81] | 22 | 25 | Mur 22.7% (5) | Ast 12.0% (3); Mur 12.0% (3); Exc 4.0% (1) |
| GSE284141 | all | custom MapMyCells per cell (team) | Fib | 0.581 [0.48, 0.68] | 457 | 509 | absent 33.5% (232); Mur 4.3% (30); Exc 2.6% (18) | absent 24.0% (161); Exc 6.1% (41); End 4.8% (32) |
| GSE284141 | all | fable5.1 curated (team) | Fib | 0.584 [0.48, 0.68] | 568 | 349 | Mur 25.6% (177); absent 12.0% (83); outside 5.9% (41) | absent 11.6% (46); Mur 2.0% (8); Ast 0.5% (2) |
| GSE303823 | all | custom MapMyCells per cell (team) | Inh | 0.623 [0.40, 0.80] | 19,048 | 11,983 | Exc 36.1% (6,933); absent 0.8% (151); OPC 0.5% (99) | Oli 0.4% (45); OPC 0.1% (9); End 0.1% (9) |
| GSE284141 | all | custom MapMyCells per cell (team) | Mur | 0.648 [0.55, 0.74] | 1,587 | 1,892 | absent 31.9% (743); Inh 2.3% (54); Exc 1.9% (44) | absent 23.8% (590); End 12.6% (313); Exc 2.9% (71) |
| GSE284141 | all | custom MapMyCells per cell (team) | Lym | 0.660 [0.46, 0.82] | 259 | 224 | absent 30.7% (118); Exc 5.2% (20); Oli 4.4% (17) | absent 12.2% (31); End 3.9% (10); Exc 3.1% (8) |
| GSE284141 | all | clawbio curated (team) | End | 0.666 [0.58, 0.74] | 3,492 | 5,099 | absent 8.8% (339); Mur 0.6% (22); Ast 0.3% (10) | absent 17.3% (1,070); Exc 14.4% (890); Mur 6.0% (373) |
| GSE284141 | all | custom MapMyCells per cell (team) | End | 0.672 [0.57, 0.76] | 2,538 | 1,991 | absent 33.5% (1,285); Mur 8.2% (313); Exc 3.4% (131) | absent 17.3% (417); Exc 1.8% (44); Oli 1.7% (42) |
| GSE303823 | all | fable5.1 curated (team) | End | 0.683 [0.11, 0.97] | 323 | 458 | Mur 26.2% (274); outside 16.0% (168); Fib 14.7% (154) | Oli 29.3% (134); Exc 0.7% (3); Inh 0.7% (3) |
| GSE284141 | all | custom curated (team) | Mur | 0.695 [0.59, 0.78] | 1,533 | 1,900 | absent 31.9% (743); End 3.6% (83); outside 2.3% (54) | absent 18.7% (438); Fib 17.5% (409); End 1.9% (45) |
| GSE284141 | all | fable5.1 curated (team) | Lym | 0.701 [0.55, 0.82] | 286 | 231 | outside 16.7% (64); Oli 11.2% (43); absent 8.9% (34) | absent 12.5% (33); Mic 4.9% (13); Oli 1.5% (4) |
| GSE243292 | all | custom MapMyCells per cell (team) | End | 0.702 [0.63, 0.77] | 435 | 392 | Oli 12.6% (56); Exc 5.4% (24); Ast 1.4% (6) | Exc 5.1% (20); Ast 4.1% (16); OPC 1.8% (7) |
| GSE303823 | all | custom MapMyCells per cell (team) | Exc | 0.710 [0.36, 0.92] | 17,326 | 24,330 | absent 1.9% (344); Oli 0.1% (14); Inh 0.0% (8) | Inh 28.5% (6,933); Oli 0.3% (71); End 0.0% (8) |
| GSE303823 | all | fable5.1 curated (team) | Exc | 0.729 [0.37, 0.93] | 16,459 | 22,578 | absent 6.2% (1,091); outside 0.7% (120); End 0.0% (3) | Inh 27.1% (6,120); Oli 0.0% (1); OPC 0.0% (1) |
| GSE284141 | all | fable5.1 curated (team) | Exc | 0.732 [0.53, 0.87] | 15,342 | 11,474 | outside 19.8% (4,195); Oli 11.6% (2,465); absent 7.7% (1,633) | absent 68.7% (25,226); Oli 0.1% (51); Inh 0.1% (44) |
| GSE284141 | all | clawbio curated (team) | Exc | 0.739 [0.49, 0.89] | 13,759 | 10,210 | absent 35.0% (7,412); Oli 10.1% (2,138); End 4.2% (890) | absent 71.4% (25,485); Inh 0.0% (6); Lym 0.0% (5) |
| GSE243292 | all | custom MapMyCells per cell (team) | Mic | 0.751 [0.63, 0.84] | 3,786 | 2,931 | Oli 16.1% (640); Mye 4.3% (171); Exc 3.7% (149) | OPC 0.5% (14); Ast 0.4% (13); Exc 0.3% (10) |
| GSE243292 | all | custom MapMyCells per cell (team) | OPC | 0.753 [0.70, 0.80] | 6,772 | 6,002 | Oli 8.6% (591); Inh 6.0% (411); Exc 2.1% (141) | Ast 4.4% (265); Exc 2.4% (147); Oli 0.8% (50) |
| GSE263468 | all | F2 MapMyCells (ours, no metadata) | Mur | 0.058 [0.03, 0.10] | 115 | 573 | Mic 12.0% (16); End 12.0% (16); Ast 9.8% (13) | Exc 74.9% (429); Ast 9.4% (54); Inh 4.9% (28) |
| GSE263468 | all | F2 MapMyCells (ours, no metadata) | End | 0.081 [0.03, 0.18] | 28 | 306 | Ast 7.1% (2); Mur 3.6% (1) | Exc 69.6% (213); Inh 8.2% (25); Mur 5.2% (16) |
| GSE263468 | all | F2 MapMyCells (ours, no metadata) | Fib | 0.090 [0.05, 0.17] | 22 | 219 | Inh 4.5% (1); Ast 4.5% (1) | Exc 70.8% (155); Inh 7.8% (17); OPC 3.7% (8) |
| GSE284141 | all | Azimuth (ours, no metadata) | Lym | 0.360 [0.20, 0.56] | 237 | 582 | outside 38.3% (147); Exc 2.3% (9); Oli 2.1% (8) | absent 51.6% (620); Mic 12.1% (145); Exc 5.9% (71) |
| GSE263468 | all | Azimuth (ours, no metadata) | End | 0.414 [0.20, 0.67] | 25 | 57 | outside 10.7% (3); Ast 3.6% (1) | Mur 28.1% (16); Mic 14.0% (8); Exc 7.0% (4) |
| GSE263468 | all | Azimuth (ours, no metadata) | Mur | 0.463 [0.30, 0.63] | 60 | 38 | outside 45.1% (60); End 12.0% (16); Lym 5.3% (7) | Inh 5.3% (2); Oli 5.3% (2); Mic 5.3% (2) |
| GSE284141 | all | Azimuth (ours, no metadata) | Fib | 0.750 [0.64, 0.84] | 191 | 152 | outside 72.4% (501); Exc 1.6% (11); Mur 1.4% (10) | absent 11.1% (19); End 2.3% (4); Mur 0.6% (1) |
| GSE263468 | all | F2 MapMyCells (ours, no metadata) | OPC | 0.784 [0.72, 0.84] | 5,765 | 6,722 | Inh 2.8% (160); Ast 0.8% (44); Exc 0.5% (26) | Exc 14.7% (990); Inh 2.1% (140); Ast 0.9% (62) |
| GSE243292 | all | Azimuth (ours, no metadata) | OPC | 0.789 [0.68, 0.87] | 2,906 | 2,901 | outside 57.6% (3,947); Exc 2.0% (140); Inh 1.3% (86) | Oli 11.0% (320); Mic 0.3% (9); Ast 0.2% (5) |
| GSE243292 | all | Azimuth (ours, no metadata) | End | 0.801 [0.75, 0.85] | 344 | 326 | outside 22.3% (99); Exc 5.4% (24); Ast 2.0% (9) | Oli 8.6% (28) |
| GSE284141 | all | Azimuth (ours, no metadata) | End | 0.818 [0.77, 0.86] | 2,092 | 1,980 | outside 45.4% (1,738); Mur 2.2% (83); Exc 1.9% (72) | absent 17.1% (408); Oli 2.3% (54); Mur 2.1% (50) |
| GSE284141 | all | Azimuth (ours, no metadata) | OPC | 0.842 [0.79, 0.89] | 1,491 | 1,631 | outside 76.7% (4,907); Inh 0.6% (40); Exc 0.2% (11) | absent 28.1% (638); Oli 7.6% (172); Exc 1.0% (23) |
| GSE243292 | all | Azimuth (ours, no metadata) | Mic | 0.842 [0.74, 0.91] | 2,887 | 2,441 | outside 25.0% (996); Exc 5.0% (200); Ast 3.3% (130) | End 0.1% (3); Oli 0.1% (2) |
| GSE284141 | all | Azimuth (ours, no metadata) | Mur | 0.863 [0.82, 0.89] | 1,485 | 1,487 | outside 36.3% (845); End 2.1% (50); Exc 0.8% (18) | absent 16.2% (288); End 4.7% (83); Oli 0.7% (13) |
| GSE303823 | all | Azimuth (ours, no metadata) | Mic | 0.882 [0.70, 0.96] | 2,472 | 2,180 | outside 27.9% (1,009); Mye 3.7% (133); Oli 3.5% (128) |  |

## 6. Cell accounting against the authors (whole study)

| Study | Labelling | Deposited cells | Statuses (sum to the deposit) |
|---|---|---|---|
| GSE138852 | custom curated (team) | 13,214 | compared 10,555 (79.9%); outside_vocabulary_authors 1,117 (8.5%); absent_from_custom_curated 947 (7.2%); unlabelled_by_both 411 (3.1%); class_not_shared 95 (0.7%); outside_vocabulary_custom_curated 89 (0.7%) |
| GSE138852 | custom MapMyCells per cell (team) | 13,214 | compared 10,438 (79.0%); outside_vocabulary_authors 1,528 (11.6%); absent_from_custom_mmc 947 (7.2%); class_not_shared 301 (2.3%) |
| GSE138852 | fable5.1 curated (team) | 13,214 | compared 10,513 (79.6%); outside_vocabulary_authors 1,598 (12.1%); absent_from_fable 797 (6.0%); unlabelled_by_both 193 (1.5%); class_not_shared 108 (0.8%); outside_vocabulary_fable 5 (0.0%) |
| GSE138852 | clawbio curated (team) | 13,214 | compared 10,881 (82.3%); outside_vocabulary_authors 1,854 (14.0%); absent_from_clawbio 367 (2.8%); class_not_shared 112 (0.8%) |
| GSE138852 | best available (teams first, ours for the rest) | 13,214 | compared 11,069 (83.8%); outside_vocabulary_authors 1,911 (14.5%); absent_from_mapped 134 (1.0%); class_not_shared 100 (0.8%) |
| GSE243292 | custom curated (team) | 122,606 | compared 117,365 (95.7%); outside_vocabulary_custom_curated 3,725 (3.0%); absent_from_custom_curated 913 (0.7%); class_not_shared 603 (0.5%) |
| GSE243292 | custom MapMyCells per cell (team) | 122,606 | compared 120,642 (98.4%); class_not_shared 1,051 (0.9%); absent_from_custom_mmc 913 (0.7%) |
| GSE243292 | fable5.1 curated (team) | 122,606 | compared 105,903 (86.4%); absent_from_fable 14,253 (11.6%); outside_vocabulary_fable 1,802 (1.5%); class_not_shared 648 (0.5%) |
| GSE243292 | clawbio curated (team) | 122,606 | compared 113,373 (92.5%); absent_from_clawbio 8,797 (7.2%); class_not_shared 436 (0.4%) |
| GSE243292 | best available (teams first, ours for the rest) | 122,606 | compared 121,939 (99.5%); class_not_shared 609 (0.5%); absent_from_mapped 58 (0.0%) |
| GSE243292 | Azimuth (ours, no metadata) | 122,606 | compared 98,258 (80.1%); outside_vocabulary_azimuth 23,987 (19.6%); class_not_shared 361 (0.3%) |
| GSE263468 | custom curated (team) | 424,528 | compared 384,528 (90.6%); absent_from_custom_curated 30,179 (7.1%); outside_vocabulary_custom_curated 9,807 (2.3%); class_not_shared 14 (0.0%) |
| GSE263468 | custom MapMyCells per cell (team) | 424,528 | compared 394,046 (92.8%); absent_from_custom_mmc 30,179 (7.1%); class_not_shared 303 (0.1%) |
| GSE263468 | fable5.1 curated (team) | 424,528 | compared 376,581 (88.7%); absent_from_fable 38,129 (9.0%); outside_vocabulary_fable 9,528 (2.2%); class_not_shared 290 (0.1%) |
| GSE263468 | clawbio curated (team) | 424,528 | compared 391,305 (92.2%); absent_from_clawbio 33,223 (7.8%) |
| GSE263468 | best available (teams first, ours for the rest) | 424,528 | compared 424,485 (100.0%); class_not_shared 43 (0.0%) |
| GSE263468 | Azimuth (ours, no metadata) | 424,528 | compared 341,118 (80.4%); outside_vocabulary_azimuth 83,071 (19.6%); class_not_shared 339 (0.1%) |
| GSE263468 | F2 MapMyCells (ours, no metadata) | 424,528 | compared 424,187 (99.9%); class_not_shared 341 (0.1%) |
| GSE284141 | custom curated (team) | 178,406 | absent_from_authors 76,599 (42.9%); compared 72,956 (40.9%); absent_from_custom_curated 13,967 (7.8%); absent_from_both 12,158 (6.8%); outside_vocabulary_custom_curated 2,723 (1.5%); class_not_shared 3 (0.0%) |
| GSE284141 | custom MapMyCells per cell (team) | 178,406 | absent_from_authors 76,599 (42.9%); compared 75,351 (42.2%); absent_from_custom_mmc 13,967 (7.8%); absent_from_both 12,158 (6.8%); class_not_shared 331 (0.2%) |
| GSE284141 | fable5.1 curated (team) | 178,406 | compared 76,956 (43.1%); absent_from_authors 64,206 (36.0%); absent_from_both 24,551 (13.8%); absent_from_fable 6,612 (3.7%); outside_vocabulary_fable 5,752 (3.2%); class_not_shared 329 (0.2%) |
| GSE284141 | clawbio curated (team) | 178,406 | compared 77,932 (43.7%); absent_from_authors 61,893 (34.7%); absent_from_both 26,864 (15.1%); absent_from_clawbio 11,717 (6.6%) |
| GSE284141 | best available (teams first, ours for the rest) | 178,406 | compared 87,136 (48.8%); absent_from_authors 83,759 (46.9%); absent_from_both 4,998 (2.8%); absent_from_mapped 2,479 (1.4%); class_not_shared 34 (0.0%) |
| GSE284141 | Azimuth (ours, no metadata) | 178,406 | absent_from_authors 88,757 (49.8%); compared 57,747 (32.4%); outside_vocabulary_azimuth 31,711 (17.8%); class_not_shared 191 (0.1%) |
| GSE303823 | custom curated (team) | 87,470 | compared 72,816 (83.2%); outside_vocabulary_custom_curated 13,293 (15.2%); class_not_shared 821 (0.9%); absent_from_custom_curated 540 (0.6%) |
| GSE303823 | custom MapMyCells per cell (team) | 87,470 | compared 85,113 (97.3%); class_not_shared 1,817 (2.1%); absent_from_custom_mmc 540 (0.6%) |
| GSE303823 | fable5.1 curated (team) | 87,470 | compared 76,623 (87.6%); outside_vocabulary_fable 5,146 (5.9%); absent_from_fable 5,083 (5.8%); class_not_shared 618 (0.7%) |
| GSE303823 | clawbio curated (team) | 87,470 | compared 53,881 (61.6%); absent_from_clawbio 33,302 (38.1%); class_not_shared 287 (0.3%) |
| GSE303823 | best available (teams first, ours for the rest) | 87,470 | compared 86,598 (99.0%); class_not_shared 839 (1.0%); absent_from_mapped 33 (0.0%) |
| GSE303823 | Azimuth (ours, no metadata) | 87,470 | compared 72,595 (83.0%); outside_vocabulary_azimuth 14,333 (16.4%); class_not_shared 542 (0.6%) |
| GSE327289 | custom curated (team) | 37,265 | compared 26,095 (70.0%); class_not_shared 7,433 (19.9%); outside_vocabulary_authors 2,391 (6.4%); outside_vocabulary_custom_curated 1,029 (2.8%); absent_from_custom_curated 307 (0.8%); unlabelled_by_both 10 (0.0%) |
| GSE327289 | custom MapMyCells per cell (team) | 37,265 | compared 33,130 (88.9%); outside_vocabulary_authors 2,401 (6.4%); class_not_shared 1,427 (3.8%); absent_from_custom_mmc 307 (0.8%) |
| GSE327289 | fable5.1 curated (team) | 37,265 | compared 27,373 (73.5%); class_not_shared 4,623 (12.4%); absent_from_fable 2,020 (5.4%); outside_vocabulary_authors 1,253 (3.4%); outside_vocabulary_fable 1,198 (3.2%); unlabelled_by_both 798 (2.1%) |
| GSE327289 | clawbio curated (team) | 37,265 | absent_from_clawbio 20,110 (54.0%); compared 15,307 (41.1%); outside_vocabulary_authors 1,464 (3.9%); class_not_shared 384 (1.0%) |
| GSE327289 | best available (teams first, ours for the rest) | 37,265 | compared 27,117 (72.8%); class_not_shared 7,595 (20.4%); outside_vocabulary_authors 2,472 (6.6%); absent_from_mapped 81 (0.2%) |

## 7. By fraction and chemistry

| Study | Subset | Labelling | Pooled J, both labelled | Kappa, both labelled | AMI | Pooled J, all cells | Agreement, all cells | Cells compared | Cells deposited | Donors |
|---|---|---|---|---|---|---|---|---|---|---|
| GSE263468 | chemistry=10x | custom curated (team) | 0.998 jk[0.998, 0.999] W[0.998, 0.999] | 0.999 jk[0.998, 0.999] | 0.995 | 0.902 jk[0.852, 0.954] | 0.903 | 264,113 | 292,223 | 27 |
| GSE263468 | chemistry=10x | custom MapMyCells per cell (team) | 0.989 jk[0.986, 0.993] W[0.985, 0.992] | 0.990 jk[0.987, 0.994] | 0.969 | 0.900 jk[0.851, 0.952] | 0.905 | 265,812 | 292,223 | 27 |
| GSE263468 | chemistry=10x | fable5.1 curated (team) | 0.999 jk[0.999, 0.999] W[0.999, 0.999] | 0.999 jk[0.999, 0.999] | 0.997 | 0.890 jk[0.870, 0.911] | 0.891 | 260,367 | 292,223 | 27 |
| GSE263468 | chemistry=10x | clawbio curated (team) | 0.999 jk[0.998, 0.999] W[0.998, 0.999] | 0.999 jk[0.998, 0.999] | 0.995 | 0.900 jk[0.852, 0.950] | 0.901 | 263,372 | 292,223 | 27 |
| GSE263468 | chemistry=10x | best available (teams first, ours for the rest) | 0.995 jk[0.994, 0.996] W[0.994, 0.996] | 0.995 jk[0.994, 0.997] | 0.984 | 0.995 jk[0.994, 0.996] | 0.997 | 292,187 | 292,223 | 27 |
| GSE263468 | chemistry=10x | Azimuth (ours, no metadata) | 0.998 jk[0.998, 0.999] W[0.998, 0.999] | 0.998 jk[0.998, 0.999] | 0.993 | 0.847 jk[0.824, 0.869] | 0.848 | 247,884 | 292,223 | 27 |
| GSE263468 | chemistry=10x | F2 MapMyCells (ours, no metadata) | 0.986 jk[0.982, 0.990] W[0.981, 0.989] | 0.987 jk[0.983, 0.992] | 0.960 | 0.985 jk[0.981, 0.989] | 0.992 | 292,035 | 292,223 | 27 |
| GSE263468 | chemistry=dropseq | custom curated (team) | 0.990 jk[0.988, 0.992] W[0.987, 0.992] | 0.988 jk[0.986, 0.991] | 0.963 | 0.901 jk[0.879, 0.923] | 0.906 | 120,415 | 132,305 | 37 |
| GSE263468 | chemistry=dropseq | custom MapMyCells per cell (team) | 0.849 jk[0.832, 0.867] W[0.831, 0.866] | 0.823 jk[0.798, 0.847] | 0.680 | 0.825 jk[0.805, 0.845] | 0.890 | 128,234 | 132,305 | 37 |
| GSE263468 | chemistry=dropseq | fable5.1 curated (team) | 0.987 jk[0.984, 0.990] W[0.984, 0.990] | 0.986 jk[0.983, 0.989] | 0.956 | 0.868 jk[0.853, 0.882] | 0.873 | 116,214 | 132,305 | 37 |
| GSE263468 | chemistry=dropseq | clawbio curated (team) | 0.988 jk[0.985, 0.990] W[0.985, 0.990] | 0.985 jk[0.982, 0.988] | 0.954 | 0.955 jk[0.944, 0.966] | 0.961 | 127,933 | 132,305 | 37 |
| GSE263468 | chemistry=dropseq | best available (teams first, ours for the rest) | 0.980 jk[0.974, 0.985] W[0.973, 0.984] | 0.976 jk[0.969, 0.982] | 0.931 | 0.979 jk[0.974, 0.985] | 0.990 | 132,298 | 132,305 | 37 |
| GSE263468 | chemistry=dropseq | Azimuth (ours, no metadata) | 0.984 jk[0.980, 0.988] W[0.980, 0.987] | 0.979 jk[0.975, 0.984] | 0.938 | 0.695 jk[0.673, 0.718] | 0.699 | 93,234 | 132,305 | 37 |
| GSE263468 | chemistry=dropseq | F2 MapMyCells (ours, no metadata) | 0.840 jk[0.821, 0.860] W[0.820, 0.859] | 0.812 jk[0.786, 0.839] | 0.665 | 0.839 jk[0.820, 0.859] | 0.912 | 132,152 | 132,305 | 37 |
| GSE263468 | fraction=neun_sorted&chemistry=10x | custom curated (team) | 0.999 jk[0.999, 1.000] W[0.998, 0.999] | 0.999 jk[0.998, 0.999] | 0.994 | 0.889 jk[0.833, 0.947] | 0.890 | 156,133 | 175,399 | 25 |
| GSE263468 | fraction=neun_sorted&chemistry=10x | custom MapMyCells per cell (team) | 0.990 jk[0.987, 0.994] W[0.987, 0.993] | 0.987 jk[0.982, 0.991] | 0.952 | 0.889 jk[0.833, 0.946] | 0.893 | 157,338 | 175,399 | 25 |
| GSE263468 | fraction=neun_sorted&chemistry=10x | fable5.1 curated (team) | 0.999 jk[0.999, 1.000] W[0.999, 1.000] | 0.999 jk[0.999, 1.000] | 0.995 | 0.875 jk[0.852, 0.899] | 0.875 | 153,582 | 175,399 | 25 |
| GSE263468 | fraction=neun_sorted&chemistry=10x | clawbio curated (team) | 0.999 jk[0.999, 0.999] W[0.998, 0.999] | 0.999 jk[0.998, 0.999] | 0.993 | 0.881 jk[0.828, 0.936] | 0.882 | 154,745 | 175,399 | 25 |
| GSE263468 | fraction=neun_sorted&chemistry=10x | best available (teams first, ours for the rest) | 0.995 jk[0.994, 0.997] W[0.994, 0.997] | 0.994 jk[0.991, 0.996] | 0.973 | 0.995 jk[0.994, 0.997] | 0.998 | 175,391 | 175,399 | 25 |
| GSE263468 | fraction=neun_sorted&chemistry=10x | Azimuth (ours, no metadata) | 0.999 jk[0.999, 0.999] W[0.998, 0.999] | 0.999 jk[0.998, 0.999] | 0.993 | 0.927 jk[0.919, 0.935] | 0.928 | 162,790 | 175,399 | 25 |
| GSE263468 | fraction=neun_sorted&chemistry=10x | F2 MapMyCells (ours, no metadata) | 0.987 jk[0.983, 0.990] W[0.982, 0.990] | 0.982 jk[0.976, 0.987] | 0.936 | 0.986 jk[0.983, 0.990] | 0.993 | 175,377 | 175,399 | 25 |
| GSE263468 | fraction=neun_sorted&chemistry=dropseq | custom curated (team) | 0.991 jk[0.990, 0.993] W[0.989, 0.993] | 0.986 jk[0.983, 0.989] | 0.949 | 0.898 jk[0.874, 0.923] | 0.902 | 76,137 | 84,055 | 37 |
| GSE263468 | fraction=neun_sorted&chemistry=dropseq | custom MapMyCells per cell (team) | 0.850 jk[0.832, 0.869] W[0.831, 0.868] | 0.769 jk[0.736, 0.802] | 0.564 | 0.826 jk[0.805, 0.847] | 0.891 | 81,485 | 84,055 | 37 |
| GSE263468 | fraction=neun_sorted&chemistry=dropseq | fable5.1 curated (team) | 0.989 jk[0.987, 0.991] W[0.987, 0.991] | 0.983 jk[0.980, 0.987] | 0.940 | 0.870 jk[0.856, 0.883] | 0.874 | 73,859 | 84,055 | 37 |
| GSE263468 | fraction=neun_sorted&chemistry=dropseq | clawbio curated (team) | 0.991 jk[0.989, 0.993] W[0.989, 0.993] | 0.984 jk[0.981, 0.988] | 0.943 | 0.960 jk[0.949, 0.970] | 0.964 | 81,411 | 84,055 | 37 |
| GSE263468 | fraction=neun_sorted&chemistry=dropseq | best available (teams first, ours for the rest) | 0.982 jk[0.978, 0.987] W[0.977, 0.987] | 0.971 jk[0.963, 0.979] | 0.906 | 0.982 jk[0.978, 0.987] | 0.991 | 84,053 | 84,055 | 37 |
| GSE263468 | fraction=neun_sorted&chemistry=dropseq | Azimuth (ours, no metadata) | 0.988 jk[0.985, 0.990] W[0.985, 0.990] | 0.980 jk[0.977, 0.984] | 0.933 | 0.720 jk[0.699, 0.741] | 0.723 | 61,177 | 84,055 | 37 |
| GSE263468 | fraction=neun_sorted&chemistry=dropseq | F2 MapMyCells (ours, no metadata) | 0.841 jk[0.821, 0.862] W[0.820, 0.861] | 0.758 jk[0.723, 0.793] | 0.549 | 0.841 jk[0.820, 0.862] | 0.913 | 83,985 | 84,055 | 37 |
| GSE263468 | fraction=unsorted&chemistry=10x | custom curated (team) | 0.997 jk[0.997, 0.998] W[0.996, 0.998] | 0.998 jk[0.998, 0.999] | 0.994 | 0.922 jk[0.880, 0.966] | 0.923 | 107,980 | 116,824 | 23 |
| GSE263468 | fraction=unsorted&chemistry=10x | custom MapMyCells per cell (team) | 0.988 jk[0.983, 0.993] W[0.982, 0.992] | 0.992 jk[0.988, 0.995] | 0.973 | 0.918 jk[0.875, 0.962] | 0.923 | 108,474 | 116,824 | 23 |
| GSE263468 | fraction=unsorted&chemistry=10x | fable5.1 curated (team) | 0.998 jk[0.998, 0.999] W[0.998, 0.999] | 0.999 jk[0.999, 0.999] | 0.996 | 0.913 jk[0.892, 0.934] | 0.913 | 106,785 | 116,824 | 23 |
| GSE263468 | fraction=unsorted&chemistry=10x | clawbio curated (team) | 0.998 jk[0.997, 0.999] W[0.997, 0.998] | 0.999 jk[0.998, 0.999] | 0.995 | 0.928 jk[0.887, 0.971] | 0.929 | 108,627 | 116,824 | 23 |
| GSE263468 | fraction=unsorted&chemistry=10x | best available (teams first, ours for the rest) | 0.995 jk[0.993, 0.996] W[0.993, 0.996] | 0.996 jk[0.995, 0.997] | 0.987 | 0.994 jk[0.993, 0.996] | 0.997 | 116,796 | 116,824 | 23 |
| GSE263468 | fraction=unsorted&chemistry=10x | Azimuth (ours, no metadata) | 0.997 jk[0.996, 0.998] W[0.996, 0.998] | 0.997 jk[0.997, 0.998] | 0.991 | 0.726 jk[0.683, 0.768] | 0.727 | 85,094 | 116,824 | 23 |
| GSE263468 | fraction=unsorted&chemistry=10x | F2 MapMyCells (ours, no metadata) | 0.985 jk[0.980, 0.991] W[0.978, 0.990] | 0.989 jk[0.985, 0.994] | 0.967 | 0.984 jk[0.978, 0.989] | 0.991 | 116,658 | 116,824 | 23 |
| GSE263468 | fraction=unsorted&chemistry=dropseq | custom curated (team) | 0.987 jk[0.983, 0.991] W[0.983, 0.991] | 0.989 jk[0.986, 0.993] | 0.967 | 0.907 jk[0.886, 0.926] | 0.912 | 44,278 | 48,250 | 33 |
| GSE263468 | fraction=unsorted&chemistry=dropseq | custom MapMyCells per cell (team) | 0.847 jk[0.829, 0.865] W[0.829, 0.864] | 0.865 jk[0.844, 0.886] | 0.742 | 0.823 jk[0.802, 0.844] | 0.889 | 46,749 | 48,250 | 33 |
| GSE263468 | fraction=unsorted&chemistry=dropseq | fable5.1 curated (team) | 0.984 jk[0.979, 0.989] W[0.978, 0.988] | 0.987 jk[0.983, 0.991] | 0.960 | 0.865 jk[0.846, 0.882] | 0.871 | 42,355 | 48,250 | 33 |
| GSE263468 | fraction=unsorted&chemistry=dropseq | clawbio curated (team) | 0.983 jk[0.978, 0.987] W[0.978, 0.987] | 0.985 jk[0.981, 0.989] | 0.955 | 0.948 jk[0.935, 0.960] | 0.956 | 46,522 | 48,250 | 33 |
| GSE263468 | fraction=unsorted&chemistry=dropseq | best available (teams first, ours for the rest) | 0.975 jk[0.968, 0.981] W[0.967, 0.980] | 0.978 jk[0.972, 0.984] | 0.938 | 0.974 jk[0.968, 0.981] | 0.987 | 48,245 | 48,250 | 33 |
| GSE263468 | fraction=unsorted&chemistry=dropseq | Azimuth (ours, no metadata) | 0.977 jk[0.970, 0.983] W[0.969, 0.982] | 0.977 jk[0.970, 0.983] | 0.937 | 0.651 jk[0.624, 0.679] | 0.657 | 32,057 | 48,250 | 33 |
| GSE263468 | fraction=unsorted&chemistry=dropseq | F2 MapMyCells (ours, no metadata) | 0.838 jk[0.818, 0.858] W[0.817, 0.857] | 0.856 jk[0.834, 0.879] | 0.729 | 0.837 jk[0.817, 0.857] | 0.910 | 48,167 | 48,250 | 33 |

## 8. Agreement between the other labellings (whole study)

| Study | Subset | Labelling | Pooled J, both labelled | Kappa, both labelled | AMI | Pooled J, all cells | Agreement, all cells | Cells compared | Cells deposited | Donors |
|---|---|---|---|---|---|---|---|---|---|---|
| GSE138852 | all | custom_curated vs custom_mmc | 0.877 jk[0.707, 1.000] W[0.632, 0.968] | 0.890 jk[0.727, 1.000] | 0.773 | 0.841 jk[0.631, 1.000] | 0.829 | 11,720 | 13,214 | 6 |
| GSE138852 | all | custom_curated vs fable | 0.985 jk[0.974, 0.996] W[0.970, 0.993] | 0.987 jk[0.979, 0.996] | 0.979 | 0.850 jk[0.702, 1.000] | 0.833 | 11,086 | 13,214 | 6 |
| GSE138852 | all | custom_curated vs clawbio | 0.967 jk[0.940, 0.995] W[0.927, 0.985] | 0.972 jk[0.948, 0.998] | 0.947 | 0.863 jk[0.705, 1.000] | 0.862 | 11,590 | 13,214 | 6 |
| GSE138852 | all | custom_mmc vs fable | 0.864 jk[0.628, 1.000] W[0.533, 0.973] | 0.878 jk[0.653, 1.000] | 0.751 | 0.764 jk[0.481, 1.000] | 0.803 | 11,440 | 13,214 | 6 |
| GSE138852 | all | custom_mmc vs clawbio | 0.847 jk[0.599, 1.000] W[0.522, 0.965] | 0.863 jk[0.629, 1.000] | 0.715 | 0.781 jk[0.499, 1.000] | 0.832 | 11,983 | 13,214 | 6 |
| GSE138852 | all | fable vs clawbio | 0.941 jk[0.838, 1.000] W[0.763, 0.987] | 0.948 jk[0.852, 1.000] | 0.896 | 0.888 jk[0.771, 1.000] | 0.890 | 12,138 | 13,214 | 6 |
| GSE243292 | all | custom_curated vs custom_mmc | 0.909 jk[0.892, 0.925] W[0.891, 0.924] | 0.935 jk[0.921, 0.948] | 0.844 | 0.881 jk[0.861, 0.900] | 0.915 | 117,754 | 122,606 | 15 |
| GSE243292 | all | custom_curated vs fable | 0.993 jk[0.990, 0.995] W[0.990, 0.995] | 0.995 jk[0.993, 0.997] | 0.989 | 0.876 jk[0.866, 0.887] | 0.855 | 105,158 | 122,606 | 15 |
| GSE243292 | all | custom_curated vs clawbio | 0.990 jk[0.988, 0.992] W[0.988, 0.992] | 0.993 jk[0.992, 0.995] | 0.985 | 0.921 jk[0.910, 0.932] | 0.906 | 111,673 | 122,606 | 15 |
| GSE243292 | all | custom_curated vs azimuth | 0.962 jk[0.953, 0.970] W[0.952, 0.970] | 0.973 jk[0.967, 0.980] | 0.935 | 0.761 jk[0.724, 0.797] | 0.763 | 95,426 | 122,606 | 15 |
| GSE243292 | all | custom_mmc vs fable | 0.942 jk[0.928, 0.956] W[0.927, 0.954] | 0.959 jk[0.949, 0.969] | 0.894 | 0.823 jk[0.804, 0.841] | 0.840 | 106,177 | 122,606 | 15 |
| GSE243292 | all | custom_mmc vs clawbio | 0.927 jk[0.908, 0.947] W[0.906, 0.944] | 0.948 jk[0.933, 0.964] | 0.868 | 0.860 jk[0.836, 0.883] | 0.887 | 113,051 | 122,606 | 15 |
| GSE243292 | all | custom_mmc vs azimuth | 0.890 jk[0.866, 0.913] W[0.864, 0.911] | 0.920 jk[0.901, 0.939] | 0.822 | 0.719 jk[0.676, 0.761] | 0.752 | 97,889 | 122,606 | 15 |
| GSE243292 | all | fable vs clawbio | 0.994 jk[0.992, 0.996] W[0.992, 0.996] | 0.996 jk[0.994, 0.998] | 0.989 | 0.919 jk[0.909, 0.928] | 0.860 | 105,711 | 122,606 | 15 |
| GSE243292 | all | fable vs azimuth | 0.969 jk[0.959, 0.979] W[0.958, 0.977] | 0.978 jk[0.971, 0.986] | 0.952 | 0.702 jk[0.663, 0.739] | 0.690 | 85,940 | 122,606 | 15 |
| GSE243292 | all | clawbio vs azimuth | 0.969 jk[0.958, 0.980] W[0.956, 0.979] | 0.978 jk[0.970, 0.987] | 0.946 | 0.744 jk[0.706, 0.781] | 0.739 | 92,036 | 122,606 | 15 |
| GSE263468 | all | custom_curated vs custom_mmc | 0.951 jk[0.938, 0.965] W[0.936, 0.963] | 0.954 jk[0.940, 0.968] | 0.888 | 0.928 jk[0.909, 0.947] | 0.883 | 384,325 | 424,528 | 46 |
| GSE263468 | all | custom_curated vs fable | 0.999 jk[0.998, 0.999] W[0.998, 0.999] | 0.999 jk[0.998, 0.999] | 0.995 | 0.880 jk[0.853, 0.909] | 0.839 | 356,611 | 424,528 | 46 |
| GSE263468 | all | custom_curated vs clawbio | 0.997 jk[0.997, 0.998] W[0.997, 0.998] | 0.998 jk[0.997, 0.998] | 0.991 | 0.953 jk[0.946, 0.961] | 0.892 | 379,116 | 424,528 | 46 |
| GSE263468 | all | custom_curated vs azimuth | 0.996 jk[0.995, 0.997] W[0.995, 0.997] | 0.996 jk[0.995, 0.997] | 0.985 | 0.750 jk[0.716, 0.786] | 0.733 | 311,710 | 424,528 | 46 |
| GSE263468 | all | custom_curated vs f2_mmc | 0.949 jk[0.935, 0.963] W[0.933, 0.961] | 0.951 jk[0.937, 0.966] | 0.882 | 0.861 jk[0.824, 0.899] | 0.881 | 384,294 | 424,528 | 46 |
| GSE263468 | all | custom_mmc vs fable | 0.944 jk[0.928, 0.960] W[0.926, 0.958] | 0.947 jk[0.931, 0.964] | 0.877 | 0.849 jk[0.818, 0.880] | 0.834 | 364,561 | 424,528 | 46 |
| GSE263468 | all | custom_mmc vs clawbio | 0.944 jk[0.929, 0.960] W[0.926, 0.958] | 0.946 jk[0.930, 0.963] | 0.876 | 0.923 jk[0.910, 0.938] | 0.888 | 388,149 | 424,528 | 46 |
| GSE263468 | all | custom_mmc vs azimuth | 0.964 jk[0.954, 0.974] W[0.952, 0.973] | 0.960 jk[0.949, 0.972] | 0.897 | 0.731 jk[0.694, 0.768] | 0.732 | 316,453 | 424,528 | 46 |
| GSE263468 | all | custom_mmc vs f2_mmc | 0.981 jk[0.975, 0.986] W[0.975, 0.985] | 0.982 jk[0.977, 0.987] | 0.943 | 0.911 jk[0.878, 0.946] | 0.920 | 394,349 | 424,528 | 46 |
| GSE263468 | all | fable vs clawbio | 0.997 jk[0.996, 0.998] W[0.996, 0.998] | 0.997 jk[0.997, 0.998] | 0.990 | 0.906 jk[0.879, 0.934] | 0.860 | 365,570 | 424,528 | 46 |
| GSE263468 | all | fable vs azimuth | 0.994 jk[0.993, 0.995] W[0.992, 0.995] | 0.993 jk[0.992, 0.995] | 0.983 | 0.729 jk[0.707, 0.753] | 0.714 | 303,897 | 424,528 | 46 |
| GSE263468 | all | fable vs f2_mmc | 0.942 jk[0.926, 0.958] W[0.923, 0.956] | 0.944 jk[0.928, 0.961] | 0.871 | 0.839 jk[0.818, 0.860] | 0.861 | 376,862 | 424,528 | 46 |
| GSE263468 | all | clawbio vs azimuth | 0.996 jk[0.995, 0.997] W[0.995, 0.997] | 0.996 jk[0.994, 0.997] | 0.984 | 0.751 jk[0.717, 0.785] | 0.740 | 314,676 | 424,528 | 46 |
| GSE263468 | all | clawbio vs f2_mmc | 0.941 jk[0.926, 0.958] W[0.923, 0.956] | 0.943 jk[0.926, 0.961] | 0.870 | 0.869 jk[0.835, 0.905] | 0.893 | 390,996 | 424,528 | 46 |
| GSE263468 | all | azimuth vs f2_mmc | 0.961 jk[0.951, 0.971] W[0.950, 0.970] | 0.957 jk[0.945, 0.969] | 0.889 | 0.776 jk[0.749, 0.804] | 0.788 | 341,457 | 424,528 | 46 |
| GSE284141 | all | custom_curated vs custom_mmc | 0.886 jk[0.847, 0.924] W[0.842, 0.919] | 0.921 jk[0.893, 0.949] | 0.828 | 0.829 jk[0.743, 0.912] | 0.747 | 141,870 | 178,406 | 16 |
| GSE284141 | all | custom_curated vs fable | 0.980 jk[0.967, 0.993] W[0.962, 0.990] | 0.987 jk[0.978, 0.996] | 0.969 | 0.747 jk[0.695, 0.800] | 0.675 | 121,601 | 178,406 | 16 |
| GSE284141 | all | custom_curated vs clawbio | 0.977 jk[0.966, 0.988] W[0.964, 0.985] | 0.985 jk[0.978, 0.992] | 0.969 | 0.815 jk[0.766, 0.864] | 0.710 | 128,181 | 178,406 | 16 |
| GSE284141 | all | custom_curated vs azimuth | 0.954 jk[0.938, 0.970] W[0.937, 0.967] | 0.969 jk[0.958, 0.980] | 0.925 | 0.680 jk[0.642, 0.717] | 0.597 | 109,093 | 178,406 | 16 |
| GSE284141 | all | custom_mmc vs fable | 0.893 jk[0.802, 0.981] W[0.774, 0.953] | 0.926 jk[0.861, 0.990] | 0.828 | 0.703 jk[0.635, 0.771] | 0.675 | 127,708 | 178,406 | 16 |
| GSE284141 | all | custom_mmc vs clawbio | 0.923 jk[0.896, 0.950] W[0.891, 0.946] | 0.947 jk[0.929, 0.966] | 0.881 | 0.743 jk[0.652, 0.832] | 0.697 | 129,530 | 178,406 | 16 |
| GSE284141 | all | custom_mmc vs azimuth | 0.890 jk[0.849, 0.930] W[0.843, 0.924] | 0.923 jk[0.893, 0.953] | 0.832 | 0.636 jk[0.575, 0.695] | 0.596 | 112,872 | 178,406 | 16 |
| GSE284141 | all | fable vs clawbio | 0.981 jk[0.972, 0.990] W[0.970, 0.988] | 0.988 jk[0.982, 0.994] | 0.971 | 0.801 jk[0.722, 0.880] | 0.696 | 125,290 | 178,406 | 16 |
| GSE284141 | all | fable vs azimuth | 0.945 jk[0.922, 0.968] W[0.917, 0.964] | 0.963 jk[0.947, 0.978] | 0.917 | 0.574 jk[0.524, 0.622] | 0.533 | 97,854 | 178,406 | 16 |
| GSE284141 | all | clawbio vs azimuth | 0.954 jk[0.937, 0.971] W[0.935, 0.968] | 0.969 jk[0.958, 0.981] | 0.930 | 0.626 jk[0.579, 0.673] | 0.563 | 102,846 | 178,406 | 16 |
| GSE287652 | all | custom_curated vs custom_mmc | 0.886 jk[0.809, 0.958] W[0.793, 0.940] | 0.921 jk[0.868, 0.973] | 0.841 | 0.739 jk[0.603, 0.868] | 0.756 | 22,287 | 27,706 | 10 |
| GSE287652 | all | custom_curated vs fable | 0.944 jk[0.863, 1.000] W[0.824, 0.983] | 0.962 jk[0.909, 1.000] | 0.930 | 0.731 jk[0.566, 0.883] | 0.673 | 19,200 | 27,706 | 10 |
| GSE287652 | all | custom_curated vs clawbio | 0.971 jk[0.952, 0.989] W[0.945, 0.984] | 0.981 jk[0.969, 0.992] | 0.968 | 0.740 jk[0.540, 0.926] | 0.630 | 17,710 | 27,706 | 10 |
| GSE287652 | all | custom_mmc vs fable | 0.787 jk[0.586, 0.973] W[0.559, 0.915] | 0.846 jk[0.694, 0.992] | 0.718 | 0.635 jk[0.445, 0.809] | 0.685 | 21,539 | 27,706 | 10 |
| GSE287652 | all | custom_mmc vs clawbio | 0.928 jk[0.874, 0.984] W[0.848, 0.967] | 0.952 jk[0.916, 0.989] | 0.886 | 0.633 jk[0.420, 0.831] | 0.637 | 18,329 | 27,706 | 10 |
| GSE287652 | all | fable vs clawbio | 0.982 jk[0.966, 0.998] W[0.956, 0.993] | 0.988 jk[0.978, 0.999] | 0.971 | 0.725 jk[0.497, 0.937] | 0.612 | 17,124 | 27,706 | 10 |
| GSE303823 | all | custom_curated vs custom_mmc | 0.957 jk[0.928, 0.989] W[0.914, 0.979] | 0.970 jk[0.949, 0.995] | 0.943 | 0.801 jk[0.640, 0.972] | 0.810 | 72,449 | 87,470 | 20 |
| GSE303823 | all | custom_curated vs fable | 0.980 jk[0.958, 1.000] W[0.937, 0.994] | 0.986 jk[0.971, 1.000] | 0.979 | 0.821 jk[0.708, 0.944] | 0.777 | 68,638 | 87,470 | 20 |
| GSE303823 | all | custom_curated vs clawbio | 0.993 jk[0.989, 0.996] W[0.988, 0.995] | 0.995 jk[0.993, 0.997] | 0.990 | 0.734 jk[0.512, 0.986] | 0.613 | 53,816 | 87,470 | 8 |
| GSE303823 | all | custom_curated vs azimuth | 0.977 jk[0.961, 0.995] W[0.951, 0.989] | 0.984 jk[0.972, 0.998] | 0.964 | 0.721 jk[0.581, 0.872] | 0.697 | 61,688 | 87,470 | 20 |
| GSE303823 | all | custom_mmc vs fable | 0.925 jk[0.862, 0.993] W[0.831, 0.968] | 0.946 jk[0.900, 0.999] | 0.904 | 0.808 jk[0.701, 0.922] | 0.834 | 75,888 | 87,470 | 20 |
| GSE303823 | all | custom_mmc vs clawbio | 0.978 jk[0.964, 0.994] W[0.956, 0.989] | 0.985 jk[0.973, 0.999] | 0.959 | 0.608 jk[0.331, 0.907] | 0.609 | 53,887 | 87,470 | 8 |
| GSE303823 | all | custom_mmc vs azimuth | 0.807 jk[0.644, 0.978] W[0.600, 0.921] | 0.857 jk[0.730, 0.997] | 0.830 | 0.683 jk[0.529, 0.844] | 0.743 | 72,716 | 87,470 | 20 |
| GSE303823 | all | fable vs clawbio | 0.995 jk[0.992, 0.998] W[0.990, 0.997] | 0.996 jk[0.994, 0.999] | 0.990 | 0.666 jk[0.414, 0.947] | 0.595 | 52,188 | 87,470 | 8 |
| GSE303823 | all | fable vs azimuth | 0.822 jk[0.656, 1.000] W[0.598, 0.935] | 0.866 jk[0.734, 1.000] | 0.864 | 0.631 jk[0.460, 0.812] | 0.660 | 64,032 | 87,470 | 20 |
| GSE303823 | all | clawbio vs azimuth | 0.987 jk[0.979, 0.996] W[0.974, 0.994] | 0.991 jk[0.984, 0.999] | 0.973 | 0.581 jk[0.346, 0.841] | 0.534 | 47,020 | 87,470 | 8 |
| GSE327289 | all | custom_curated vs custom_mmc | 0.606 jk[0.573, 0.639] W[0.573, 0.639] | 0.702 jk[0.676, 0.729] | 0.837 | 0.592 jk[0.560, 0.625] | 0.727 | 35,885 | 37,265 | 71 |
| GSE327289 | all | custom_curated vs fable | 0.701 jk[0.667, 0.735] W[0.667, 0.734] | 0.784 jk[0.759, 0.810] | 0.831 | 0.622 jk[0.594, 0.649] | 0.711 | 32,153 | 37,265 | 71 |
| GSE327289 | all | custom_curated vs clawbio | 0.622 jk[0.567, 0.675] W[0.567, 0.674] | 0.697 jk[0.654, 0.743] | 0.845 | 0.317 jk[0.230, 0.409] | 0.343 | 16,654 | 37,265 | 23 |
| GSE327289 | all | custom_mmc vs fable | 0.733 jk[0.684, 0.782] W[0.681, 0.778] | 0.810 jk[0.773, 0.848] | 0.833 | 0.663 jk[0.620, 0.706] | 0.751 | 33,091 | 37,265 | 71 |
| GSE327289 | all | custom_mmc vs clawbio | 0.932 jk[0.918, 0.945] W[0.916, 0.944] | 0.953 jk[0.942, 0.965] | 0.903 | 0.437 jk[0.305, 0.574] | 0.441 | 17,043 | 37,265 | 23 |
| GSE327289 | all | fable vs clawbio | 0.830 jk[0.763, 0.895] W[0.755, 0.885] | 0.877 jk[0.826, 0.931] | 0.863 | 0.380 jk[0.269, 0.497] | 0.372 | 15,303 | 37,265 | 23 |
