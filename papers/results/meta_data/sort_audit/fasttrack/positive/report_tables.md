
## Source cla, QC g300

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.50% / 9.13% | 43.9 | 26.0 to 74.4 | 26.0 to 74.4 | True |
| 10x | endothelial | 21 | 26 | 0.00% / 0.04% | 4.4 | 2.9 to 6.8 | 2.9 to 6.8 | False |
| 10x | fibroblast | 21 | 26 | 0.00% / 0.02% | 3.6 | 2.4 to 5.5 | 2.4 to 5.5 | False |
| 10x | microglia | 21 | 26 | 0.10% / 3.63% | 75.3 | 36.0 to 157.8 | 36.0 to 157.8 | True |
| 10x | mural | 21 | 26 | 0.00% / 0.01% | 3.2 | 2.3 to 4.4 | 2.3 to 4.4 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.39% / 27.92% | 206.9 | 145.6 to 294.0 | 145.6 to 294.0 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.08% / 3.93% | 104.4 | 75.7 to 143.9 | 75.7 to 143.9 | True |
| dropseq | astrocyte | 32 | 54 | 0.23% / 7.78% | 51.2 | 34.3 to 76.3 | 34.3 to 76.3 | True |
| dropseq | endothelial | 32 | 54 | 0.01% / 0.02% | 2.5 | 2.0 to 3.1 | 2.0 to 3.1 | False |
| dropseq | fibroblast | 32 | 54 | 0.00% / 0.03% | 2.7 | 2.3 to 3.2 | 2.3 to 3.2 | False |
| dropseq | microglia | 32 | 54 | 0.04% / 1.50% | 23.4 | 16.0 to 34.3 | 16.0 to 34.3 | True |
| dropseq | mural | 32 | 54 | 0.00% / 0.00% | 2.3 | 2.0 to 2.8 | 2.0 to 2.8 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.17% / 11.95% | 71.4 | 48.0 to 106.3 | 48.0 to 106.3 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.04% / 2.75% | 56.7 | 42.0 to 76.4 | 42.0 to 76.4 | True |
| 10x_frontal | astrocyte | 15 | 15 | 0.59% / 10.23% | 49.3 | 22.8 to 106.6 | 22.8 to 106.6 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.00% / 0.05% | 6.7 | 3.7 to 12.0 | 3.7 to 12.0 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.00% / 0.03% | 5.5 | 3.3 to 9.5 | 3.3 to 9.5 | False |
| 10x_frontal | microglia | 15 | 15 | 0.09% / 4.06% | 104.8 | 39.0 to 281.6 | 39.0 to 281.6 | True |
| 10x_frontal | mural | 15 | 15 | 0.00% / 0.02% | 3.8 | 2.2 to 6.4 | 2.2 to 6.4 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.44% / 31.08% | 227.1 | 136.6 to 377.7 | 136.6 to 377.7 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.09% / 4.14% | 106.1 | 72.7 to 154.8 | 72.7 to 154.8 | True |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 43.9, "microglia": 75.3, "oligodendrocyte": 206.9, "oligodendrocyte_precursor": 104.4}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 51.2, "microglia": 23.4, "oligodendrocyte": 71.4, "oligodendrocyte_precursor": 56.7}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 49.3, "microglia": 104.8, "oligodendrocyte": 227.1, "oligodendrocyte_precursor": 106.1}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 13 of 14; verdicts {'captured': 12, 'inconclusive (estimators disagree)': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| InN ADARB2 | 1.5% | 1,670 / 894 | 0.65 | -0.62 | 0.51 to 0.83 | 0.50 to 0.86 | inconclusive (estimators disagree) | 0.005 | 0.57 | 12/12 |
| InN VIP | 6.2% | 6,049 / 3,335 | 0.70 | -0.52 | 0.61 to 0.81 | 0.59 to 0.83 | captured | 0.001 | 0.61 | 2/12 |
| InN SST | 5.3% | 5,218 / 3,157 | 0.74 | -0.43 | 0.65 to 0.85 | 0.63 to 0.88 | captured | 0.001 | 0.65 | 1/12 |
| InN PVALB | 7.2% | 8,292 / 4,285 | 0.87 | -0.21 | 0.82 to 0.92 | 0.79 to 0.95 | captured | 0.001 | 0.75 | 0/12 |
| InN LAMP5 | 2.8% | 3,202 / 1,560 | 0.89 | -0.16 | 0.81 to 0.99 | 0.80 to 1.00 | captured | 0.083 | 0.78 | 0/12 |
| InN LAMP5 LHX6 | 1.2% | 1,575 / 694 | 0.99 | -0.01 | 0.89 to 1.11 | 0.88 to 1.12 | captured | 0.953 | 0.86 | 0/12 |
| L2-3 CUX2 | 31.1% | 39,091 / 17,195 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.87 | 0/12 |
| L3-5 RORB | 20.7% | 26,632 / 11,784 | 1.02 | 0.03 | 0.96 to 1.08 | 0.96 to 1.09 | captured | 0.577 | 0.89 | 0/12 |
| L6 FEZF2 | 6.0% | 7,766 / 3,305 | 1.03 | 0.04 | 0.97 to 1.09 | 0.96 to 1.09 | captured | 0.511 | 0.89 | 0/12 |
| L2-4 CUX2 | 4.4% | 5,019 / 2,475 | 1.06 | 0.08 | 0.94 to 1.19 | 0.94 to 1.19 | captured | 0.511 | 0.92 | 0/12 |
| L5 FEZF2 | 0.3% | 478 / 193 | 1.08 | 0.11 | 0.79 to 1.47 | 0.78 to 1.48 | captured | 0.737 | 0.94 | 0/12 |
| L6 OPRK1 | 7.6% | 10,607 / 4,195 | 1.09 | 0.12 | 1.01 to 1.18 | 1.00 to 1.19 | captured | 0.083 | 0.95 | 0/12 |
| L5-6 FEZF2 | 1.4% | 2,144 / 856 | 1.15 | 0.20 | 0.99 to 1.34 | 0.99 to 1.34 | captured | 0.136 | 1.00 | 0/12 |
| InN LHX6 |  | 207 / 98 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 1, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 1.000 | 0.997 to 1.000 | 0.999 to 1.000 | 20 / 17 |
| jaccard | 1.000 | 0.997 to 1.000 | 0.999 to 1.000 | 20 / 17 |
| n_unsorted_only | 0.000 | 0.000 to 0.033 | 0.000 to 0.010 | 20 / 17 |
| n_sorted_only | 0.000 |  to  | 0.000 to 0.000 | 20 / 17 |
| n_present_unsorted | 12.010 |  to  | 12.010 to 12.010 | 20 / 17 |
| n_present_sorted | 12.010 | 11.977 to 12.043 | 12.000 to 12.010 | 20 / 17 |

Subtypes on one side only: none

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| InN ADARB2 | -0.35 (-0.65 to -0.04) | -0.19 (-0.60 to 0.21) | -1.10 (-1.97 to -0.23) | -0.73 (-1.62 to 0.15) | 0.405 |
| InN LAMP5 | -0.28 (-0.55 to -0.02) | -0.03 (-0.20 to 0.13) | -0.07 (-0.43 to 0.28) | 0.23 (-0.17 to 0.63) | 0.714 |
| InN LAMP5 LHX6 | 0.17 (-0.21 to 0.55) | -0.11 (-0.31 to 0.10) | -0.03 (-0.32 to 0.27) | -0.18 (-0.61 to 0.26) | 0.779 |
| InN PVALB | -0.23 (-0.36 to -0.11) | -0.09 (-0.21 to 0.03) | -0.19 (-0.43 to 0.04) | 0.06 (-0.19 to 0.31) | 0.779 |
| InN SST | -0.51 (-0.91 to -0.11) | -0.16 (-0.52 to 0.21) | -0.48 (-0.90 to -0.06) | 0.05 (-0.47 to 0.58) | 0.827 |
| InN VIP | -0.32 (-0.68 to 0.04) | -0.22 (-0.42 to -0.02) | -0.84 (-1.25 to -0.42) | -0.50 (-1.00 to -0.01) | 0.353 |
| L2-3 CUX2 | 0.06 (-0.02 to 0.13) | 0.03 (-0.12 to 0.18) | 0.00 (-0.22 to 0.22) | -0.04 (-0.26 to 0.19) | 0.779 |
| L2-4 CUX2 | 0.09 (-0.25 to 0.43) | 0.00 (-0.22 to 0.23) | 0.20 (-0.19 to 0.59) | 0.13 (-0.34 to 0.60) | 0.779 |
| L3-5 RORB | 0.00 (-0.08 to 0.08) | 0.00 (-0.15 to 0.15) | 0.16 (-0.02 to 0.33) | 0.18 (-0.00 to 0.36) | 0.353 |
| L5 FEZF2 | -0.21 (-1.37 to 0.94) | 0.20 (-0.81 to 1.21) | 0.39 (-0.23 to 1.02) | 0.63 (-0.59 to 1.84) | 0.714 |
| L5-6 FEZF2 | 0.18 (0.07 to 0.29) | 0.16 (-0.19 to 0.52) | 0.32 (-0.30 to 0.95) | 0.16 (-0.47 to 0.79) | 0.779 |
| L6 FEZF2 | 0.13 (0.01 to 0.25) | -0.01 (-0.20 to 0.17) | 0.07 (-0.09 to 0.24) | -0.03 (-0.22 to 0.15) | 0.779 |
| L6 OPRK1 | 0.10 (-0.07 to 0.28) | 0.23 (-0.07 to 0.54) | 0.13 (-0.12 to 0.39) | 0.05 (-0.23 to 0.33) | 0.779 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| InN ADARB2 | 19 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN LAMP5 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN LAMP5 LHX6 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN LHX6 | 5 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN PVALB | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN SST | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN VIP | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L2-3 CUX2 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L2-4 CUX2 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L3-5 RORB | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5 FEZF2 | 12 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5-6 FEZF2 | 20 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 FEZF2 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 OPRK1 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 12 of 14; verdicts {'captured': 12, 'not assessable': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| InN ADARB2 | 1.1% | 674 / 343 | 0.66 | -0.59 | 0.57 to 0.76 | 0.56 to 0.80 | captured | 0.000 | 0.63 | 1/11 |
| InN VIP | 3.7% | 2,099 / 1,194 | 0.72 | -0.47 | 0.62 to 0.84 | 0.61 to 0.89 | captured | 0.001 | 0.69 | 0/11 |
| InN LAMP5 | 1.8% | 1,122 / 579 | 0.76 | -0.40 | 0.65 to 0.88 | 0.64 to 0.92 | captured | 0.002 | 0.72 | 0/11 |
| InN SST | 3.7% | 2,284 / 1,205 | 0.84 | -0.25 | 0.75 to 0.94 | 0.74 to 0.99 | captured | 0.011 | 0.80 | 0/11 |
| InN PVALB | 5.3% | 3,500 / 1,779 | 0.85 | -0.24 | 0.79 to 0.90 | 0.78 to 0.95 | captured | 0.000 | 0.80 | 0/11 |
| L5-6 FEZF2 | 1.0% | 767 / 315 | 0.91 | -0.13 | 0.74 to 1.12 | 0.74 to 1.16 | captured | 0.498 | 0.87 | 0/11 |
| L2-4 CUX2 | 3.7% | 2,716 / 1,405 | 0.92 | -0.12 | 0.82 to 1.03 | 0.83 to 1.05 | captured | 0.240 | 0.87 | 0/11 |
| L6 OPRK1 | 6.5% | 4,952 / 2,033 | 0.98 | -0.03 | 0.87 to 1.10 | 0.89 to 1.12 | captured | 0.879 | 0.93 | 0/11 |
| L3-5 RORB | 15.2% | 11,282 / 4,876 | 1.00 | 0.00 | 0.93 to 1.07 | 0.99 to 1.04 | captured | 1.000 | 0.95 | 0/11 |
| InN LAMP5 LHX6 | 0.8% | 603 / 266 | 1.01 | 0.02 | 0.82 to 1.25 | 0.84 to 1.27 | captured | 0.975 | 0.96 | 0/11 |
| L6 FEZF2 | 4.7% | 3,711 / 1,559 | 1.04 | 0.06 | 0.96 to 1.13 | 0.96 to 1.16 | captured | 0.446 | 0.99 | 0/11 |
| L2-3 CUX2 | 25.1% | 20,496 / 8,275 | 1.05 | 0.07 | 0.99 to 1.12 | 0.99 to 1.15 | captured | 0.235 | 1.00 | 0/11 |
| InN LHX6 |  | 57 / 17 |  |  |  |  | not assessable |  |  |  |
| L5 FEZF2 |  | 190 / 66 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.09413512269126682, 'max_abs_log2': 0.27703285031359987, 'n_interval_excludes_0': 0, 'n_subtypes': 12, 'median_sd_donor_null': 0.6039355945643006, 'median_sd_donor_paired': 0.4702673498946982}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.981 | 0.932 to 1.000 | 0.965 to 0.981 | 32 / 29 |
| jaccard | 0.974 | 0.927 to 1.000 | 0.959 to 0.977 | 32 / 29 |
| n_unsorted_only | 0.170 | 0.000 to 0.622 | 0.170 to 0.320 | 32 / 29 |
| n_sorted_only | 0.070 | 0.000 to 0.180 | 0.040 to 0.070 | 32 / 29 |
| n_present_unsorted | 9.050 |  to  | 9.050 to 9.050 | 32 / 29 |
| n_present_sorted | 8.950 | 8.457 to 9.443 | 8.780 to 8.950 | 32 / 29 |

Subtypes on one side only: none

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 13 of 14; verdicts {'captured': 13, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| InN SST | 5.9% | 3,673 / 2,147 | 0.75 | -0.42 | 0.64 to 0.87 | 0.62 to 0.91 | captured | 0.005 | 0.68 | 1/12 |
| InN ADARB2 | 1.7% | 1,353 / 674 | 0.81 | -0.30 | 0.72 to 0.92 | 0.69 to 0.95 | captured | 0.009 | 0.74 | 0/12 |
| InN VIP | 6.5% | 4,469 / 2,273 | 0.82 | -0.29 | 0.77 to 0.88 | 0.74 to 0.91 | captured | 0.000 | 0.74 | 0/12 |
| InN PVALB | 7.6% | 5,854 / 2,945 | 0.86 | -0.21 | 0.81 to 0.92 | 0.77 to 0.97 | captured | 0.001 | 0.78 | 0/12 |
| InN LAMP5 | 3.4% | 2,422 / 1,171 | 0.88 | -0.19 | 0.77 to 1.00 | 0.74 to 1.03 | captured | 0.094 | 0.79 | 0/12 |
| InN LAMP5 LHX6 | 1.4% | 1,164 / 496 | 0.98 | -0.03 | 0.87 to 1.11 | 0.85 to 1.13 | captured | 0.813 | 0.89 | 0/12 |
| L2-3 CUX2 | 29.1% | 25,535 / 10,657 | 1.00 | 0.00 | 0.93 to 1.07 |  | captured | 1.000 | 0.91 | 0/12 |
| L3-5 RORB | 20.1% | 17,665 / 7,369 | 1.04 | 0.06 | 0.99 to 1.09 | 0.96 to 1.13 | captured | 0.197 | 0.94 | 0/12 |
| L5-6 FEZF2 | 1.7% | 1,611 / 634 | 1.06 | 0.08 | 0.92 to 1.22 | 0.92 to 1.21 | captured | 0.520 | 0.96 | 0/12 |
| L6 FEZF2 | 6.7% | 5,975 / 2,407 | 1.07 | 0.09 | 1.01 to 1.13 | 1.00 to 1.13 | captured | 0.076 | 0.97 | 0/12 |
| L6 OPRK1 | 8.6% | 7,915 / 2,975 | 1.08 | 0.11 | 0.98 to 1.19 | 0.99 to 1.18 | captured | 0.185 | 0.98 | 0/12 |
| L2-4 CUX2 | 2.8% | 2,421 / 948 | 1.09 | 0.12 | 0.94 to 1.26 | 0.93 to 1.27 | captured | 0.344 | 0.99 | 0/12 |
| L5 FEZF2 | 0.4% | 427 / 168 | 1.10 | 0.14 | 0.78 to 1.56 | 0.77 to 1.57 | captured | 0.652 | 1.00 | 0/12 |
| InN LHX6 |  | 158 / 79 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.998 | 0.996 to 1.000 | 0.998 to 0.998 | 14 / 12 |
| jaccard | 0.985 | 0.965 to 1.000 | 0.985 to 0.993 | 14 / 12 |
| n_unsorted_only | 0.020 | 0.000 to 0.052 | 0.020 to 0.030 | 14 / 12 |
| n_sorted_only | 0.170 | 0.000 to 0.459 | 0.060 to 0.170 | 14 / 12 |
| n_present_unsorted | 12.030 |  to  | 12.030 to 12.030 | 14 / 12 |
| n_present_sorted | 12.180 | 11.868 to 12.492 | 12.060 to 12.180 | 14 / 12 |

Subtypes on one side only: none

10x against Drop-seq at subclass: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 12}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 25.3% | 26,926 / 14,389 | 0.78 | -0.37 | 0.74 to 0.81 | 0.71 to 0.85 | captured | 0.000 | 0.78 | 0/1 |
| excitatory_neuron | 74.7% | 94,822 / 41,506 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 20.1% | 13,490 / 6,700 | 0.81 | -0.30 | 0.78 to 0.85 | 0.74 to 0.89 | captured | 0.000 | 0.81 | 0/1 |
| excitatory_neuron | 79.9% | 63,002 / 27,026 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.021559887183090796, 'max_abs_log2': 0.04311977436618159, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.28828931824600534, 'median_sd_donor_paired': 0.17799561842548312}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 27.9% | 19,698 / 10,065 | 0.79 | -0.33 | 0.76 to 0.83 | 0.72 to 0.87 | captured | 0.000 | 0.79 | 0/1 |
| excitatory_neuron | 72.1% | 63,550 / 25,900 | 1.00 | 0.00 | 0.95 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 65 of 85; verdicts {'captured': 55, 'not assessable': 20, 'inconclusive': 9, 'depleted': 1}

Verdicts: {'captured': 55, 'not assessable': 20, 'inconclusive': 9, 'depleted': 1}. Depleted: InN PVALB PDE3A (0.20)

Verdicts that change under the other references: {'verdict_median': 2, 'verdict_wmean_capture': 0, 'verdict_gmean': 6}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.873 | 0.833 to 0.913 | 0.857 to 0.873 | 20 / 17 |
| jaccard | 0.784 | 0.743 to 0.824 | 0.775 to 0.793 | 20 / 17 |
| n_unsorted_only | 4.950 | 3.389 to 6.511 | 4.970 to 5.580 | 20 / 17 |
| n_sorted_only | 4.440 | 2.649 to 6.231 | 3.510 to 4.370 | 20 / 17 |
| n_present_unsorted | 38.780 |  to  | 38.780 to 38.780 | 20 / 17 |
| n_present_sorted | 38.270 | 35.556 to 40.984 | 37.020 to 38.180 | 20 / 17 |

Subtypes on one side only: InN LAMP5 LHX6 PROX1 (sorted only; present in 0.75 / 0.24 of draws sorted / unsorted), InN LAMP5 RELN (not assessable; present in 0.13 / 0.75 of draws sorted / unsorted), InN PVALB PDE3A (absent from sorted; present in 0.00 / 0.99 of draws sorted / unsorted), InN SST TRPC7 (not assessable; present in 0.07 / 1.00 of draws sorted / unsorted), InN VIP MEGF11 LHFP (not assessable; present in 0.22 / 0.68 of draws sorted / unsorted), L3-5 RORB TNNT2 PRRX1 (sorted only; present in 0.71 / 0.19 of draws sorted / unsorted), L6 OPRK1 SMYD1 ADAMTS17 (sorted only; present in 0.59 / 0.28 of draws sorted / unsorted), L6 OPRK1 SMYD1 KCND2 (sorted only; present in 0.84 / 0.05 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 30 of 85; verdicts {'not assessable': 55, 'captured': 28, 'inconclusive': 2}

Verdicts: {'not assessable': 55, 'captured': 28, 'inconclusive': 2}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.1622138684969192, 'max_abs_log2': 0.6595309965318481, 'n_interval_excludes_0': 0, 'n_subtypes': 30, 'median_sd_donor_null': 1.0436723660612106, 'median_sd_donor_paired': 0.7850408707774728}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.945 | 0.887 to 1.000 | 0.917 to 0.945 | 32 / 29 |
| jaccard | 0.850 | 0.802 to 0.898 | 0.839 to 0.863 | 32 / 29 |
| n_unsorted_only | 0.740 | 0.000 to 1.503 | 0.740 to 1.110 | 32 / 29 |
| n_sorted_only | 1.480 | 0.669 to 2.291 | 1.160 to 1.480 | 32 / 29 |
| n_present_unsorted | 13.080 |  to  | 13.080 to 13.080 | 32 / 29 |
| n_present_sorted | 13.820 | 12.437 to 15.203 | 13.210 to 13.820 | 32 / 29 |

Subtypes on one side only: L3-5 RORB MKX GALR1 (sorted only; present in 0.84 / 0.42 of draws sorted / unsorted), L6 FEZF2 SYT6 CDH9 (sorted only; present in 0.64 / 0.17 of draws sorted / unsorted)

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 65 of 85; verdicts {'captured': 57, 'not assessable': 20, 'inconclusive': 6, 'inconclusive (estimators disagree)': 1, 'depleted': 1}

Verdicts: {'captured': 57, 'not assessable': 20, 'inconclusive': 6, 'inconclusive (estimators disagree)': 1, 'depleted': 1}. Depleted: InN PVALB PDE3A (0.17)

Verdicts that change under the other references: {'verdict_median': 3, 'verdict_wmean_capture': 2, 'verdict_gmean': 2}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.846 | 0.790 to 0.903 | 0.820 to 0.843 | 14 / 12 |
| jaccard | 0.744 | 0.687 to 0.801 | 0.728 to 0.752 | 14 / 12 |
| n_unsorted_only | 5.650 | 3.583 to 7.717 | 5.770 to 6.620 | 14 / 12 |
| n_sorted_only | 5.070 | 3.217 to 6.923 | 4.130 to 4.870 | 14 / 12 |
| n_present_unsorted | 36.630 |  to  | 36.630 to 36.630 | 14 / 12 |
| n_present_sorted | 36.050 | 33.130 to 38.970 | 34.140 to 35.730 | 14 / 12 |

Subtypes on one side only: InN LAMP5 LHX6 PROX1 (sorted only; present in 0.70 / 0.10 of draws sorted / unsorted), InN LAMP5 RELN (not assessable; present in 0.14 / 0.91 of draws sorted / unsorted), InN PVALB PDE3A (absent from sorted; present in 0.00 / 0.98 of draws sorted / unsorted), InN PVALB SYT2 (sorted only; present in 0.66 / 0.28 of draws sorted / unsorted), InN SST TRPC7 (not assessable; present in 0.05 / 0.99 of draws sorted / unsorted), InN VIP MEGF11 LHFP (not assessable; present in 0.33 / 0.59 of draws sorted / unsorted), InN VIP SCML4 (sorted only; present in 0.78 / 0.05 of draws sorted / unsorted), L6 OPRK1 SMYD1 KCND2 (sorted only; present in 0.86 / 0.25 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 30}


## Source cla, QC g500

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.50% / 9.11% | 43.5 | 25.5 to 74.2 | 25.5 to 74.2 | True |
| 10x | endothelial | 21 | 26 | 0.00% / 0.04% | 4.3 | 2.8 to 6.5 | 2.8 to 6.5 | False |
| 10x | fibroblast | 21 | 26 | 0.00% / 0.02% | 3.5 | 2.3 to 5.1 | 2.3 to 5.1 | False |
| 10x | microglia | 21 | 26 | 0.09% / 3.42% | 69.4 | 33.6 to 143.2 | 33.6 to 143.2 | True |
| 10x | mural | 21 | 26 | 0.00% / 0.01% | 3.1 | 2.3 to 4.3 | 2.3 to 4.3 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.39% / 26.94% | 201.9 | 139.3 to 292.5 | 139.3 to 292.5 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.08% / 3.94% | 101.5 | 73.6 to 139.9 | 73.6 to 139.9 | True |
| dropseq | astrocyte | 32 | 54 | 0.21% / 6.93% | 43.4 | 29.0 to 65.0 | 29.0 to 65.0 | True |
| dropseq | endothelial | 32 | 54 | 0.01% / 0.02% | 2.5 | 2.0 to 3.1 | 2.0 to 3.1 | False |
| dropseq | fibroblast | 32 | 54 | 0.00% / 0.03% | 2.6 | 2.2 to 3.1 | 2.2 to 3.1 | False |
| dropseq | microglia | 32 | 54 | 0.03% / 0.94% | 12.9 | 8.3 to 20.1 | 8.3 to 20.1 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.15% / 10.39% | 62.2 | 39.7 to 97.6 | 39.7 to 97.6 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.03% / 2.39% | 47.5 | 33.0 to 68.4 | 33.0 to 68.4 | True |
| 10x_frontal | astrocyte | 15 | 15 | 0.59% / 10.29% | 48.4 | 22.5 to 104.2 | 22.5 to 104.2 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.00% / 0.05% | 6.1 | 3.5 to 10.8 | 3.5 to 10.8 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.00% / 0.03% | 5.2 | 3.2 to 8.4 | 3.2 to 8.4 | False |
| 10x_frontal | microglia | 15 | 15 | 0.09% / 3.82% | 93.3 | 35.6 to 245.0 | 35.6 to 245.0 | True |
| 10x_frontal | mural | 15 | 15 | 0.00% / 0.01% | 3.5 | 2.1 to 5.8 | 2.1 to 5.8 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.44% / 29.97% | 224.1 | 131.6 to 381.5 | 131.6 to 381.5 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.09% / 4.15% | 102.1 | 70.2 to 148.6 | 70.2 to 148.6 | True |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 43.5, "microglia": 69.4, "oligodendrocyte": 201.9, "oligodendrocyte_precursor": 101.5}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 43.4, "microglia": 12.9, "oligodendrocyte": 62.2, "oligodendrocyte_precursor": 47.5}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 48.4, "microglia": 93.3, "oligodendrocyte": 224.1, "oligodendrocyte_precursor": 102.1}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 13 of 14; verdicts {'captured': 12, 'inconclusive (estimators disagree)': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| InN ADARB2 | 1.5% | 1,661 / 884 | 0.65 | -0.61 | 0.51 to 0.83 | 0.50 to 0.86 | inconclusive (estimators disagree) | 0.005 | 0.57 | 12/12 |
| InN VIP | 6.2% | 6,031 / 3,323 | 0.70 | -0.52 | 0.61 to 0.81 | 0.59 to 0.83 | captured | 0.001 | 0.61 | 2/12 |
| InN SST | 5.3% | 5,207 / 3,130 | 0.75 | -0.42 | 0.65 to 0.86 | 0.64 to 0.88 | captured | 0.001 | 0.65 | 1/12 |
| InN PVALB | 7.2% | 8,280 / 4,274 | 0.87 | -0.21 | 0.82 to 0.92 | 0.79 to 0.95 | captured | 0.001 | 0.75 | 0/12 |
| InN LAMP5 | 2.8% | 3,194 / 1,557 | 0.89 | -0.17 | 0.80 to 0.99 | 0.79 to 1.00 | captured | 0.072 | 0.77 | 0/12 |
| InN LAMP5 LHX6 | 1.2% | 1,573 / 693 | 0.99 | -0.01 | 0.89 to 1.11 | 0.88 to 1.12 | captured | 0.932 | 0.86 | 0/12 |
| L2-3 CUX2 | 31.2% | 39,057 / 17,140 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.87 | 0/12 |
| L3-5 RORB | 20.7% | 26,622 / 11,768 | 1.02 | 0.03 | 0.96 to 1.08 | 0.96 to 1.09 | captured | 0.598 | 0.89 | 0/12 |
| L6 FEZF2 | 6.0% | 7,764 / 3,303 | 1.03 | 0.04 | 0.97 to 1.09 | 0.96 to 1.09 | captured | 0.536 | 0.89 | 0/12 |
| L2-4 CUX2 | 4.4% | 5,016 / 2,468 | 1.06 | 0.08 | 0.94 to 1.19 | 0.94 to 1.19 | captured | 0.536 | 0.92 | 0/12 |
| L5 FEZF2 | 0.3% | 478 / 193 | 1.08 | 0.10 | 0.79 to 1.47 | 0.78 to 1.48 | captured | 0.746 | 0.94 | 0/12 |
| L6 OPRK1 | 7.6% | 10,605 / 4,186 | 1.09 | 0.12 | 1.01 to 1.18 | 1.00 to 1.19 | captured | 0.083 | 0.95 | 0/12 |
| L5-6 FEZF2 | 1.4% | 2,143 / 855 | 1.15 | 0.20 | 0.98 to 1.34 | 0.99 to 1.34 | captured | 0.141 | 1.00 | 0/12 |
| InN LHX6 |  | 207 / 98 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 1, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 1.000 |  to  | 1.000 to 1.000 | 20 / 17 |
| jaccard | 0.995 | 0.985 to 1.000 | 0.995 to 0.998 | 20 / 17 |
| n_unsorted_only | 0.000 |  to  | 0.000 to 0.000 | 20 / 17 |
| n_sorted_only | 0.070 | 0.000 to 0.199 | 0.030 to 0.070 | 20 / 17 |
| n_present_unsorted | 12.000 |  to  | 12.000 to 12.000 | 20 / 17 |
| n_present_sorted | 12.070 | 11.941 to 12.199 | 12.030 to 12.070 | 20 / 17 |

Subtypes on one side only: none

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| InN ADARB2 | -0.35 (-0.65 to -0.04) | -0.20 (-0.61 to 0.21) | -1.09 (-1.95 to -0.22) | -0.72 (-1.61 to 0.17) | 0.426 |
| InN LAMP5 | -0.29 (-0.55 to -0.02) | -0.04 (-0.21 to 0.13) | -0.09 (-0.45 to 0.28) | 0.22 (-0.19 to 0.63) | 0.711 |
| InN LAMP5 LHX6 | 0.17 (-0.21 to 0.54) | -0.10 (-0.30 to 0.10) | -0.03 (-0.33 to 0.27) | -0.18 (-0.61 to 0.26) | 0.782 |
| InN PVALB | -0.24 (-0.36 to -0.11) | -0.09 (-0.21 to 0.03) | -0.19 (-0.43 to 0.04) | 0.06 (-0.19 to 0.31) | 0.782 |
| InN SST | -0.51 (-0.91 to -0.10) | -0.13 (-0.51 to 0.25) | -0.48 (-0.89 to -0.06) | 0.05 (-0.47 to 0.57) | 0.846 |
| InN VIP | -0.32 (-0.68 to 0.04) | -0.22 (-0.41 to -0.03) | -0.83 (-1.25 to -0.42) | -0.49 (-0.99 to 0.00) | 0.356 |
| L2-3 CUX2 | 0.06 (-0.02 to 0.13) | 0.04 (-0.11 to 0.18) | 0.00 (-0.22 to 0.22) | -0.04 (-0.26 to 0.19) | 0.782 |
| L2-4 CUX2 | 0.10 (-0.22 to 0.43) | 0.00 (-0.22 to 0.23) | 0.20 (-0.19 to 0.59) | 0.12 (-0.35 to 0.58) | 0.782 |
| L3-5 RORB | 0.00 (-0.08 to 0.08) | 0.00 (-0.15 to 0.15) | 0.16 (-0.02 to 0.33) | 0.18 (-0.00 to 0.36) | 0.356 |
| L5 FEZF2 | -0.22 (-1.37 to 0.94) | 0.20 (-0.81 to 1.21) | 0.39 (-0.24 to 1.02) | 0.63 (-0.58 to 1.84) | 0.711 |
| L5-6 FEZF2 | 0.18 (0.07 to 0.29) | 0.16 (-0.20 to 0.52) | 0.33 (-0.30 to 0.95) | 0.16 (-0.46 to 0.79) | 0.782 |
| L6 FEZF2 | 0.13 (0.00 to 0.25) | -0.01 (-0.20 to 0.17) | 0.07 (-0.09 to 0.24) | -0.03 (-0.22 to 0.15) | 0.782 |
| L6 OPRK1 | 0.11 (-0.07 to 0.28) | 0.23 (-0.08 to 0.54) | 0.13 (-0.12 to 0.39) | 0.05 (-0.23 to 0.33) | 0.782 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| InN ADARB2 | 19 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN LAMP5 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN LAMP5 LHX6 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN LHX6 | 5 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN PVALB | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN SST | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| InN VIP | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L2-3 CUX2 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L2-4 CUX2 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L3-5 RORB | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5 FEZF2 | 12 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5-6 FEZF2 | 20 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 FEZF2 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 OPRK1 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 12 of 14; verdicts {'captured': 12, 'not assessable': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| InN ADARB2 | 1.1% | 650 / 337 | 0.66 | -0.60 | 0.58 to 0.76 | 0.57 to 0.81 | captured | 0.000 | 0.63 | 0/11 |
| InN VIP | 3.7% | 2,047 / 1,163 | 0.74 | -0.44 | 0.63 to 0.86 | 0.63 to 0.92 | captured | 0.001 | 0.70 | 0/11 |
| InN LAMP5 | 1.9% | 1,098 / 568 | 0.76 | -0.40 | 0.65 to 0.88 | 0.65 to 0.93 | captured | 0.001 | 0.72 | 0/11 |
| InN SST | 3.6% | 2,174 / 1,163 | 0.83 | -0.27 | 0.74 to 0.92 | 0.74 to 0.98 | captured | 0.004 | 0.79 | 0/11 |
| InN PVALB | 5.3% | 3,414 / 1,750 | 0.84 | -0.25 | 0.79 to 0.90 | 0.79 to 0.96 | captured | 0.000 | 0.80 | 0/11 |
| L5-6 FEZF2 | 1.0% | 752 / 308 | 0.91 | -0.13 | 0.74 to 1.13 | 0.75 to 1.18 | captured | 0.515 | 0.87 | 0/11 |
| L2-4 CUX2 | 3.7% | 2,667 / 1,388 | 0.92 | -0.13 | 0.81 to 1.03 | 0.83 to 1.06 | captured | 0.246 | 0.87 | 0/11 |
| L6 OPRK1 | 6.6% | 4,876 / 2,009 | 0.99 | -0.02 | 0.87 to 1.11 | 0.91 to 1.13 | captured | 0.970 | 0.94 | 0/11 |
| InN LAMP5 LHX6 | 0.8% | 595 / 262 | 1.00 | -0.00 | 0.81 to 1.23 | 0.83 to 1.27 | captured | 1.000 | 0.95 | 0/11 |
| L3-5 RORB | 15.5% | 11,065 / 4,826 | 1.00 | 0.00 | 0.93 to 1.07 | 0.99 to 1.07 | captured | 1.000 | 0.95 | 0/11 |
| L6 FEZF2 | 4.7% | 3,658 / 1,544 | 1.05 | 0.07 | 0.97 to 1.14 | 0.98 to 1.19 | captured | 0.362 | 1.00 | 0/11 |
| L2-3 CUX2 | 25.2% | 19,884 / 8,124 | 1.05 | 0.07 | 0.98 to 1.12 | 0.99 to 1.17 | captured | 0.246 | 1.00 | 0/11 |
| InN LHX6 |  | 57 / 17 |  |  |  |  | not assessable |  |  |  |
| L5 FEZF2 |  | 189 / 66 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.09468660238654594, 'max_abs_log2': 0.2959127989290694, 'n_interval_excludes_0': 0, 'n_subtypes': 12, 'median_sd_donor_null': 0.5867530872866824, 'median_sd_donor_paired': 0.4811335244119065}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.964 | 0.935 to 0.994 | 0.955 to 0.964 | 32 / 29 |
| jaccard | 0.957 | 0.928 to 0.985 | 0.948 to 0.959 | 32 / 29 |
| n_unsorted_only | 0.330 | 0.063 to 0.597 | 0.330 to 0.410 | 32 / 29 |
| n_sorted_only | 0.080 | 0.000 to 0.199 | 0.050 to 0.080 | 32 / 29 |
| n_present_unsorted | 9.080 |  to  | 9.080 to 9.080 | 32 / 29 |
| n_present_sorted | 8.830 | 8.508 to 9.152 | 8.720 to 8.830 | 32 / 29 |

Subtypes on one side only: none

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 13 of 14; verdicts {'captured': 13, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| InN SST | 5.8% | 3,666 / 2,128 | 0.76 | -0.40 | 0.65 to 0.88 | 0.62 to 0.92 | captured | 0.007 | 0.69 | 1/12 |
| InN ADARB2 | 1.7% | 1,347 / 669 | 0.81 | -0.30 | 0.72 to 0.92 | 0.69 to 0.95 | captured | 0.007 | 0.74 | 0/12 |
| InN VIP | 6.5% | 4,455 / 2,266 | 0.82 | -0.29 | 0.76 to 0.88 | 0.74 to 0.91 | captured | 0.000 | 0.74 | 0/12 |
| InN PVALB | 7.7% | 5,848 / 2,940 | 0.86 | -0.21 | 0.81 to 0.92 | 0.77 to 0.97 | captured | 0.001 | 0.78 | 0/12 |
| InN LAMP5 | 3.4% | 2,420 / 1,169 | 0.88 | -0.19 | 0.77 to 1.00 | 0.74 to 1.03 | captured | 0.097 | 0.79 | 0/12 |
| InN LAMP5 LHX6 | 1.4% | 1,163 / 495 | 0.98 | -0.03 | 0.87 to 1.11 | 0.85 to 1.13 | captured | 0.814 | 0.89 | 0/12 |
| L2-3 CUX2 | 29.2% | 25,517 / 10,638 | 1.00 | 0.00 | 0.93 to 1.07 |  | captured | 1.000 | 0.91 | 0/12 |
| L3-5 RORB | 20.1% | 17,659 / 7,357 | 1.04 | 0.06 | 0.99 to 1.09 | 0.96 to 1.13 | captured | 0.193 | 0.94 | 0/12 |
| L5-6 FEZF2 | 1.7% | 1,611 / 634 | 1.06 | 0.08 | 0.92 to 1.22 | 0.92 to 1.21 | captured | 0.528 | 0.96 | 0/12 |
| L6 FEZF2 | 6.7% | 5,973 / 2,405 | 1.07 | 0.09 | 1.01 to 1.13 | 1.00 to 1.13 | captured | 0.078 | 0.97 | 0/12 |
| L6 OPRK1 | 8.6% | 7,914 / 2,968 | 1.08 | 0.11 | 0.99 to 1.19 | 0.99 to 1.18 | captured | 0.173 | 0.98 | 0/12 |
| L2-4 CUX2 | 2.7% | 2,418 / 942 | 1.09 | 0.13 | 0.95 to 1.26 | 0.94 to 1.27 | captured | 0.302 | 0.99 | 0/12 |
| L5 FEZF2 | 0.4% | 427 / 168 | 1.10 | 0.14 | 0.78 to 1.56 | 0.77 to 1.57 | captured | 0.655 | 1.00 | 0/12 |
| InN LHX6 |  | 158 / 79 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.996 | 0.994 to 0.999 | 0.995 to 0.996 | 14 / 12 |
| jaccard | 0.987 | 0.970 to 1.000 | 0.987 to 0.994 | 14 / 12 |
| n_unsorted_only | 0.050 | 0.018 to 0.082 | 0.050 to 0.060 | 14 / 12 |
| n_sorted_only | 0.120 | 0.000 to 0.358 | 0.030 to 0.120 | 14 / 12 |
| n_present_unsorted | 12.060 |  to  | 12.060 to 12.060 | 14 / 12 |
| n_present_sorted | 12.130 | 11.872 to 12.388 | 12.040 to 12.130 | 14 / 12 |

Subtypes on one side only: none

10x against Drop-seq at subclass: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 12}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 25.2% | 26,848 / 14,301 | 0.78 | -0.37 | 0.74 to 0.81 | 0.71 to 0.85 | captured | 0.000 | 0.78 | 0/1 |
| excitatory_neuron | 74.8% | 94,721 / 41,331 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 20.0% | 13,000 / 6,510 | 0.81 | -0.30 | 0.78 to 0.85 | 0.74 to 0.89 | captured | 0.000 | 0.81 | 0/1 |
| excitatory_neuron | 80.0% | 60,994 / 26,446 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.017715775930679297, 'max_abs_log2': 0.035431551861358594, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.28403153758213173, 'median_sd_donor_paired': 0.18268335951047382}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 27.9% | 19,652 / 10,011 | 0.79 | -0.33 | 0.76 to 0.83 | 0.72 to 0.87 | captured | 0.000 | 0.79 | 0/1 |
| excitatory_neuron | 72.1% | 63,483 / 25,803 | 1.00 | 0.00 | 0.95 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 65 of 85; verdicts {'captured': 55, 'not assessable': 20, 'inconclusive': 9, 'depleted': 1}

Verdicts: {'captured': 55, 'not assessable': 20, 'inconclusive': 9, 'depleted': 1}. Depleted: InN PVALB PDE3A (0.20)

Verdicts that change under the other references: {'verdict_median': 6, 'verdict_wmean_capture': 0, 'verdict_gmean': 6}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.871 | 0.826 to 0.916 | 0.853 to 0.870 | 20 / 17 |
| jaccard | 0.781 | 0.732 to 0.830 | 0.771 to 0.795 | 20 / 17 |
| n_unsorted_only | 5.050 | 3.301 to 6.799 | 5.110 to 5.750 | 20 / 17 |
| n_sorted_only | 4.520 | 2.510 to 6.530 | 3.440 to 4.460 | 20 / 17 |
| n_present_unsorted | 38.940 |  to  | 38.940 to 38.940 | 20 / 17 |
| n_present_sorted | 38.410 | 35.500 to 41.320 | 37.070 to 38.290 | 20 / 17 |

Subtypes on one side only: InN LAMP5 LHX6 PROX1 (sorted only; present in 0.80 / 0.27 of draws sorted / unsorted), InN LAMP5 RELN (not assessable; present in 0.16 / 0.79 of draws sorted / unsorted), InN PVALB PDE3A (absent from sorted; present in 0.00 / 0.96 of draws sorted / unsorted), InN SST TRPC7 (not assessable; present in 0.15 / 1.00 of draws sorted / unsorted), InN VIP MEGF11 LHFP (not assessable; present in 0.26 / 0.80 of draws sorted / unsorted), L3-5 RORB TNNT2 PRRX1 (sorted only; present in 0.72 / 0.25 of draws sorted / unsorted), L6 FEZF2 DCBLD1 MITF (sorted only; present in 0.51 / 0.00 of draws sorted / unsorted), L6 OPRK1 SMYD1 ADAMTS17 (sorted only; present in 0.73 / 0.32 of draws sorted / unsorted), L6 OPRK1 SMYD1 KCND2 (sorted only; present in 0.79 / 0.02 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 28 of 85; verdicts {'not assessable': 57, 'captured': 27, 'inconclusive': 1}

Verdicts: {'not assessable': 57, 'captured': 27, 'inconclusive': 1}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 3, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.17687174759726645, 'max_abs_log2': 0.6194136457545271, 'n_interval_excludes_0': 0, 'n_subtypes': 28, 'median_sd_donor_null': 1.055124323670646, 'median_sd_donor_paired': 0.7812284510373599}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.951 | 0.897 to 1.000 | 0.925 to 0.951 | 32 / 29 |
| jaccard | 0.850 | 0.808 to 0.893 | 0.840 to 0.857 | 32 / 29 |
| n_unsorted_only | 0.670 | 0.000 to 1.380 | 0.670 to 1.010 | 32 / 29 |
| n_sorted_only | 1.560 | 0.924 to 2.196 | 1.340 to 1.560 | 32 / 29 |
| n_present_unsorted | 13.170 |  to  | 13.170 to 13.170 | 32 / 29 |
| n_present_sorted | 14.060 | 12.877 to 15.243 | 13.510 to 14.050 | 32 / 29 |

Subtypes on one side only: InN PVALB ANOS1 (not assessable; present in 0.38 / 0.51 of draws sorted / unsorted), L3-5 RORB MKX GALR1 (sorted only; present in 0.94 / 0.37 of draws sorted / unsorted), L6 FEZF2 SYT6 CDH9 (sorted only; present in 0.70 / 0.24 of draws sorted / unsorted)

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 65 of 85; verdicts {'captured': 58, 'not assessable': 20, 'inconclusive': 6, 'depleted': 1}

Verdicts: {'captured': 58, 'not assessable': 20, 'inconclusive': 6, 'depleted': 1}. Depleted: InN PVALB PDE3A (0.17)

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 1, 'verdict_gmean': 2}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.843 | 0.787 to 0.899 | 0.817 to 0.841 | 14 / 12 |
| jaccard | 0.738 | 0.686 to 0.790 | 0.727 to 0.745 | 14 / 12 |
| n_unsorted_only | 5.750 | 3.691 to 7.809 | 5.830 to 6.720 | 14 / 12 |
| n_sorted_only | 5.220 | 3.673 to 6.767 | 4.360 to 5.040 | 14 / 12 |
| n_present_unsorted | 36.530 |  to  | 36.530 to 36.530 | 14 / 12 |
| n_present_sorted | 36.000 | 33.177 to 38.823 | 34.190 to 35.740 | 14 / 12 |

Subtypes on one side only: InN LAMP5 LHX6 PROX1 (sorted only; present in 0.67 / 0.10 of draws sorted / unsorted), InN LAMP5 RELN (not assessable; present in 0.10 / 0.93 of draws sorted / unsorted), InN PVALB PDE3A (absent from sorted; present in 0.00 / 0.97 of draws sorted / unsorted), InN PVALB SYT2 (sorted only; present in 0.70 / 0.36 of draws sorted / unsorted), InN SST STK32A (not assessable; present in 0.49 / 0.99 of draws sorted / unsorted), InN SST TRPC7 (not assessable; present in 0.04 / 0.99 of draws sorted / unsorted), InN VIP MEGF11 LHFP (not assessable; present in 0.36 / 0.65 of draws sorted / unsorted), InN VIP SCML4 (sorted only; present in 0.81 / 0.04 of draws sorted / unsorted), L6 OPRK1 SMYD1 KCND2 (sorted only; present in 0.94 / 0.16 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 28}


## Source cus, QC g300

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.57% / 9.18% | 36.7 | 22.4 to 59.9 | 22.4 to 59.9 | True |
| 10x | endothelial | 21 | 26 | 0.02% / 0.05% | 3.3 | 1.9 to 5.8 | 1.9 to 5.8 | False |
| 10x | fibroblast | 21 | 26 | 0.01% / 0.03% | 3.4 | 2.1 to 5.7 | 2.1 to 5.7 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.01% | 2.7 | 1.9 to 3.8 | 1.9 to 3.8 | False |
| 10x | microglia | 21 | 26 | 0.13% / 3.54% | 54.3 | 28.1 to 105.0 | 28.1 to 105.0 | True |
| 10x | mural | 21 | 26 | 0.02% / 0.04% | 3.5 | 2.2 to 5.6 | 2.2 to 5.6 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.50% / 27.91% | 155.5 | 109.4 to 221.1 | 109.4 to 221.1 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.11% / 3.92% | 61.9 | 48.2 to 79.5 | 48.2 to 79.5 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.01% | 3.1 | 2.4 to 4.0 | 2.4 to 4.0 | False |
| dropseq | astrocyte | 32 | 54 | 0.71% / 8.14% | 14.2 | 10.7 to 18.9 | 10.7 to 18.9 | True |
| dropseq | endothelial | 32 | 54 | 0.14% / 0.14% | 1.7 | 1.2 to 2.5 | 1.2 to 2.5 | False |
| dropseq | fibroblast | 32 | 54 | 0.13% / 0.17% | 1.7 | 1.3 to 2.2 | 1.3 to 2.2 | False |
| dropseq | lymphoid | 32 | 54 | 0.05% / 0.06% | 1.7 | 1.3 to 2.3 | 1.3 to 2.3 | False |
| dropseq | microglia | 32 | 54 | 0.05% / 1.39% | 19.0 | 12.9 to 28.1 | 12.9 to 28.1 | True |
| dropseq | mural | 32 | 54 | 0.23% / 0.30% | 1.6 | 1.2 to 2.2 | 1.2 to 2.2 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.43% / 11.94% | 25.8 | 16.6 to 40.1 | 16.6 to 40.1 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.52% / 2.93% | 7.5 | 5.8 to 9.6 | 5.8 to 9.6 | False |
| dropseq | other_myeloid | 32 | 54 | 0.02% / 0.03% | 2.3 | 1.9 to 2.9 | 1.9 to 2.9 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.66% / 10.27% | 41.5 | 20.1 to 85.5 | 20.1 to 85.5 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.02% / 0.05% | 4.3 | 2.2 to 8.4 | 2.2 to 8.4 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.01% / 0.04% | 5.4 | 2.8 to 10.2 | 2.8 to 10.2 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.01% | 3.2 | 2.0 to 5.0 | 2.0 to 5.0 | False |
| 10x_frontal | microglia | 15 | 15 | 0.13% / 3.94% | 64.3 | 26.1 to 158.8 | 26.1 to 158.8 | True |
| 10x_frontal | mural | 15 | 15 | 0.02% / 0.05% | 4.5 | 2.5 to 8.2 | 2.5 to 8.2 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.58% / 31.08% | 169.2 | 105.0 to 272.8 | 105.0 to 272.8 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.13% / 4.11% | 66.2 | 49.6 to 88.4 | 49.6 to 88.4 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.01% | 3.3 | 2.4 to 4.5 | 2.4 to 4.5 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 36.7, "microglia": 54.3, "oligodendrocyte": 155.5, "oligodendrocyte_precursor": 61.9}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 14.2, "microglia": 19.0, "oligodendrocyte": 25.8, "oligodendrocyte_precursor": 7.5}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 41.5, "microglia": 64.3, "oligodendrocyte": 169.2, "oligodendrocyte_precursor": 66.2}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 17 of 18; verdicts {'captured': 16, 'depleted': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.1% | 599 / 625 | 0.34 | -1.57 | 0.26 to 0.44 | 0.25 to 0.46 | depleted | 0.000 | 0.30 | 6/16 |
| Sncg | 1.2% | 1,316 / 661 | 0.68 | -0.56 | 0.53 to 0.88 | 0.50 to 0.92 | captured | 0.017 | 0.60 | 7/16 |
| Pax6 | 0.6% | 671 / 346 | 0.70 | -0.52 | 0.55 to 0.88 | 0.54 to 0.91 | captured | 0.017 | 0.62 | 5/16 |
| Vip | 6.6% | 6,528 / 3,490 | 0.71 | -0.49 | 0.63 to 0.81 | 0.60 to 0.84 | captured | 0.000 | 0.63 | 2/16 |
| Sst | 5.0% | 5,124 / 3,013 | 0.75 | -0.41 | 0.66 to 0.86 | 0.64 to 0.89 | captured | 0.002 | 0.67 | 1/16 |
| Lamp5 | 3.0% | 3,525 / 1,650 | 0.91 | -0.14 | 0.82 to 1.00 | 0.82 to 1.01 | captured | 0.125 | 0.81 | 0/16 |
| Pvalb | 7.2% | 9,158 / 4,259 | 0.95 | -0.08 | 0.88 to 1.02 | 0.87 to 1.03 | captured | 0.236 | 0.84 | 0/16 |
| L6b | 3.1% | 3,979 / 1,684 | 0.98 | -0.02 | 0.91 to 1.06 | 0.90 to 1.07 | captured | 0.782 | 0.87 | 0/16 |
| Lamp5 Lhx6 | 1.3% | 1,621 / 717 | 0.99 | -0.02 | 0.88 to 1.11 | 0.88 to 1.11 | captured | 0.896 | 0.88 | 0/16 |
| L2/3 IT | 34.1% | 42,577 / 18,934 | 1.00 | 0.00 | 0.94 to 1.07 |  | captured | 1.000 | 0.89 | 0/16 |
| L5 IT | 10.1% | 13,497 / 5,833 | 1.01 | 0.02 | 0.95 to 1.08 | 0.96 to 1.07 | captured | 0.782 | 0.90 | 0/16 |
| L5 ET | 0.3% | 499 / 195 | 1.04 | 0.06 | 0.74 to 1.48 | 0.73 to 1.48 | captured | 0.896 | 0.93 | 0/16 |
| L4 IT | 14.2% | 17,570 / 7,701 | 1.05 | 0.07 | 0.97 to 1.14 | 1.00 to 1.11 | captured | 0.294 | 0.93 | 0/16 |
| L6 CT | 3.1% | 4,124 / 1,695 | 1.07 | 0.09 | 0.97 to 1.18 | 0.98 to 1.16 | captured | 0.271 | 0.95 | 0/16 |
| L6 IT | 5.6% | 7,998 / 3,153 | 1.09 | 0.13 | 1.01 to 1.18 | 1.01 to 1.18 | captured | 0.070 | 0.97 | 0/16 |
| L6 IT Car3 | 1.7% | 2,336 / 960 | 1.12 | 0.17 | 0.97 to 1.29 | 0.97 to 1.29 | captured | 0.218 | 1.00 | 0/16 |
| L5/6 NP | 1.6% | 2,354 / 931 | 1.13 | 0.17 | 0.97 to 1.31 | 0.99 to 1.28 | captured | 0.218 | 1.00 | 0/16 |
| Sst Chodl |  | 173 / 84 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.930 | 0.893 to 0.966 | 0.916 to 0.930 | 20 / 18 |
| jaccard | 0.915 | 0.884 to 0.946 | 0.904 to 0.917 | 20 / 18 |
| n_unsorted_only | 1.110 | 0.532 to 1.688 | 1.110 to 1.330 | 20 / 18 |
| n_sorted_only | 0.250 | 0.031 to 0.469 | 0.170 to 0.250 | 20 / 18 |
| n_present_unsorted | 15.700 |  to  | 15.700 to 15.700 | 20 / 18 |
| n_present_sorted | 14.840 | 14.118 to 15.562 | 14.580 to 14.840 | 20 / 18 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.20 / 1.00 of draws sorted / unsorted)

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| Chandelier | -1.35 (-1.80 to -0.89) | -1.18 (-2.37 to -0.00) | -2.06 (-2.68 to -1.44) | -0.65 (-1.35 to 0.05) | 0.332 |
| L2/3 IT | 0.00 (-0.12 to 0.12) | 0.00 (-0.15 to 0.15) | 0.00 (-0.24 to 0.24) | 0.06 (-0.19 to 0.31) | 0.771 |
| L4 IT | 0.06 (-0.09 to 0.20) | -0.00 (-0.22 to 0.21) | 0.14 (-0.09 to 0.38) | 0.15 (-0.11 to 0.40) | 0.436 |
| L5 ET | -0.44 (-1.85 to 0.97) | 0.09 (-0.89 to 1.08) | 0.47 (-0.02 to 0.96) | 0.97 (-0.46 to 2.40) | 0.406 |
| L5 IT | -0.06 (-0.14 to 0.01) | -0.01 (-0.22 to 0.19) | 0.12 (-0.01 to 0.25) | 0.25 (0.11 to 0.39) | 0.043 |
| L5/6 NP | 0.19 (-0.02 to 0.40) | 0.12 (-0.09 to 0.34) | 0.19 (-0.42 to 0.80) | 0.06 (-0.56 to 0.68) | 0.883 |
| L6 CT | 0.07 (-0.13 to 0.27) | 0.07 (-0.37 to 0.50) | 0.14 (-0.09 to 0.37) | 0.14 (-0.14 to 0.41) | 0.470 |
| L6 IT | 0.03 (-0.19 to 0.26) | 0.20 (-0.04 to 0.44) | 0.15 (-0.05 to 0.35) | 0.18 (-0.09 to 0.45) | 0.406 |
| L6 IT Car3 | 0.06 (-0.02 to 0.15) | 0.20 (-0.42 to 0.81) | 0.23 (-0.23 to 0.69) | 0.23 (-0.23 to 0.69) | 0.470 |
| L6b | 0.03 (-0.16 to 0.22) | -0.11 (-0.36 to 0.14) | -0.01 (-0.18 to 0.16) | 0.02 (-0.21 to 0.25) | 0.883 |
| Lamp5 | -0.29 (-0.51 to -0.07) | 0.01 (-0.20 to 0.21) | -0.12 (-0.47 to 0.22) | 0.23 (-0.15 to 0.60) | 0.436 |
| Lamp5 Lhx6 | 0.06 (-0.29 to 0.41) | -0.14 (-0.37 to 0.10) | 0.01 (-0.36 to 0.37) | 0.01 (-0.45 to 0.46) | 0.967 |
| Pax6 | -0.31 (-0.87 to 0.24) | 0.00 (-0.39 to 0.40) | -1.08 (-1.77 to -0.40) | -0.71 (-1.51 to 0.09) | 0.332 |
| Pvalb | -0.13 (-0.29 to 0.03) | 0.03 (-0.06 to 0.11) | -0.10 (-0.38 to 0.17) | 0.09 (-0.20 to 0.39) | 0.727 |
| Sncg | -0.29 (-0.58 to 0.00) | -0.17 (-0.53 to 0.20) | -1.08 (-2.05 to -0.12) | -0.73 (-1.71 to 0.24) | 0.406 |
| Sst | -0.52 (-0.91 to -0.13) | -0.19 (-0.64 to 0.27) | -0.47 (-0.85 to -0.09) | 0.11 (-0.38 to 0.60) | 0.771 |
| Vip | -0.37 (-0.66 to -0.07) | -0.17 (-0.38 to 0.04) | -0.83 (-1.22 to -0.44) | -0.40 (-0.85 to 0.04) | 0.332 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| Chandelier | 17 | 0.997 / 0.996 | 0.001 (-0.003 to 0.004) | 0.000 / 0.002 |
| L2/3 IT | 21 | 0.984 / 0.983 | 0.001 (-0.002 to 0.004) | 0.000 / 0.000 |
| L4 IT | 21 | 0.962 / 0.963 | -0.000 (-0.005 to 0.005) | 0.002 / 0.001 |
| L5 ET | 13 | 0.962 / 0.955 | 0.007 (-0.026 to 0.039) | 0.010 / 0.000 |
| L5 IT | 21 | 0.973 / 0.976 | -0.002 (-0.007 to 0.002) | 0.002 / 0.002 |
| L5/6 NP | 20 | 0.990 / 0.992 | -0.002 (-0.009 to 0.006) | 0.002 / 0.000 |
| L6 CT | 21 | 0.985 / 0.984 | 0.000 (-0.009 to 0.010) | 0.002 / 0.008 |
| L6 IT | 21 | 0.980 / 0.977 | 0.003 (-0.003 to 0.009) | 0.002 / 0.001 |
| L6 IT Car3 | 21 | 0.974 / 0.967 | 0.006 (-0.006 to 0.019) | 0.006 / 0.003 |
| L6b | 21 | 0.988 / 0.986 | 0.002 (-0.008 to 0.011) | 0.002 / 0.000 |
| Lamp5 | 21 | 0.994 / 0.994 | -0.000 (-0.002 to 0.002) | 0.000 / 0.000 |
| Lamp5 Lhx6 | 21 | 0.994 / 0.991 | 0.003 (-0.002 to 0.008) | 0.000 / 0.006 |
| Pax6 | 17 | 0.969 / 0.965 | 0.005 (-0.016 to 0.025) | 0.008 / 0.003 |
| Pvalb | 21 | 0.995 / 0.994 | 0.001 (-0.002 to 0.003) | 0.001 / 0.002 |
| Sncg | 19 | 0.958 / 0.970 | -0.012 (-0.028 to 0.005) | 0.008 / 0.008 |
| Sst | 21 | 0.991 / 0.989 | 0.002 (-0.007 to 0.011) | 0.001 / 0.004 |
| Sst Chodl | 9 | 0.945 / 0.956 | -0.011 (-0.081 to 0.058) | 0.023 / 0.000 |
| Vip | 21 | 0.993 / 0.994 | -0.001 (-0.003 to 0.001) | 0.002 / 0.001 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 18 of 18; verdicts {'captured': 17, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.0% | 444 / 321 | 0.60 | -0.73 | 0.49 to 0.74 | 0.48 to 0.77 | inconclusive | 0.000 | 0.53 | 5/17 |
| Pax6 | 0.9% | 536 / 298 | 0.74 | -0.43 | 0.62 to 0.90 | 0.63 to 0.89 | captured | 0.013 | 0.66 | 0/17 |
| Vip | 5.6% | 3,317 / 1,813 | 0.78 | -0.36 | 0.70 to 0.87 | 0.69 to 0.89 | captured | 0.000 | 0.69 | 0/17 |
| Sst | 5.7% | 3,616 / 1,891 | 0.84 | -0.25 | 0.78 to 0.90 | 0.76 to 0.94 | captured | 0.000 | 0.74 | 0/17 |
| Lamp5 | 2.7% | 1,878 / 874 | 0.86 | -0.21 | 0.76 to 0.99 | 0.75 to 1.00 | captured | 0.118 | 0.77 | 0/17 |
| Sncg | 2.1% | 1,427 / 688 | 0.90 | -0.15 | 0.80 to 1.02 | 0.79 to 1.05 | captured | 0.224 | 0.80 | 0/17 |
| Sst Chodl | 0.5% | 347 / 181 | 0.91 | -0.14 | 0.70 to 1.18 | 0.68 to 1.22 | captured | 0.688 | 0.80 | 0/17 |
| Lamp5 Lhx6 | 1.1% | 828 / 390 | 0.95 | -0.07 | 0.80 to 1.15 | 0.76 to 1.21 | captured | 0.840 | 0.84 | 0/17 |
| L6 IT | 5.0% | 3,732 / 1,562 | 0.98 | -0.03 | 0.83 to 1.16 | 0.83 to 1.16 | captured | 0.927 | 0.87 | 0/17 |
| Pvalb | 7.2% | 5,573 / 2,450 | 0.99 | -0.01 | 0.93 to 1.06 | 0.92 to 1.09 | captured | 0.927 | 0.88 | 0/17 |
| L2/3 IT | 29.8% | 23,064 / 10,177 | 1.00 | 0.00 | 0.93 to 1.07 | 1.00 to 1.01 | captured | 1.000 | 0.88 | 0/17 |
| L6b | 3.7% | 2,751 / 1,232 | 1.00 | 0.01 | 0.89 to 1.13 | 0.87 to 1.17 | captured | 0.993 | 0.89 | 0/17 |
| L5 ET | 1.3% | 1,060 / 505 | 1.03 | 0.04 | 0.85 to 1.24 | 0.83 to 1.29 | captured | 0.927 | 0.91 | 0/17 |
| L4 IT | 14.9% | 11,478 / 5,072 | 1.04 | 0.06 | 0.97 to 1.12 | 0.96 to 1.14 | captured | 0.419 | 0.92 | 0/17 |
| L5/6 NP | 2.3% | 1,896 / 790 | 1.07 | 0.10 | 0.94 to 1.23 | 0.93 to 1.24 | captured | 0.494 | 0.95 | 0/17 |
| L6 IT Car3 | 2.4% | 2,136 / 827 | 1.10 | 0.14 | 0.98 to 1.25 | 0.97 to 1.27 | captured | 0.224 | 0.98 | 0/17 |
| L5 IT | 9.5% | 7,551 / 2,881 | 1.10 | 0.14 | 1.01 to 1.21 | 1.01 to 1.22 | captured | 0.118 | 0.98 | 0/17 |
| L6 CT | 4.3% | 3,566 / 1,503 | 1.13 | 0.18 | 1.00 to 1.28 | 1.00 to 1.29 | captured | 0.131 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.07276952645199829, 'max_abs_log2': 0.372713677210348, 'n_interval_excludes_0': 0, 'n_subtypes': 18, 'median_sd_donor_null': 0.6490373974965091, 'median_sd_donor_paired': 0.49584885719151356}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.976 | 0.950 to 1.000 | 0.966 to 0.976 | 32 / 30 |
| jaccard | 0.959 | 0.938 to 0.980 | 0.952 to 0.961 | 32 / 30 |
| n_unsorted_only | 0.320 | 0.000 to 0.655 | 0.320 to 0.450 | 32 / 30 |
| n_sorted_only | 0.220 | 0.103 to 0.337 | 0.180 to 0.220 | 32 / 30 |
| n_present_unsorted | 12.810 |  to  | 12.810 to 12.810 | 32 / 30 |
| n_present_sorted | 12.710 | 12.289 to 13.131 | 12.540 to 12.710 | 32 / 30 |

Subtypes on one side only: none

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 17 of 18; verdicts {'captured': 16, 'depleted': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.4% | 460 / 484 | 0.34 | -1.55 | 0.26 to 0.45 | 0.25 to 0.46 | depleted | 0.000 | 0.30 | 6/16 |
| Sncg | 1.3% | 1,040 / 490 | 0.75 | -0.41 | 0.57 to 0.99 | 0.55 to 1.03 | captured | 0.106 | 0.66 | 3/16 |
| Sst | 5.4% | 3,584 / 2,003 | 0.78 | -0.35 | 0.66 to 0.93 | 0.64 to 0.97 | captured | 0.042 | 0.69 | 1/16 |
| Pax6 | 0.8% | 541 / 274 | 0.80 | -0.33 | 0.66 to 0.96 | 0.65 to 0.98 | captured | 0.063 | 0.70 | 1/16 |
| Vip | 6.9% | 4,803 / 2,368 | 0.82 | -0.28 | 0.77 to 0.88 | 0.75 to 0.90 | captured | 0.000 | 0.72 | 1/16 |
| Lamp5 | 3.6% | 2,653 / 1,232 | 0.89 | -0.17 | 0.78 to 1.01 | 0.77 to 1.03 | captured | 0.133 | 0.78 | 1/16 |
| Pvalb | 7.6% | 6,495 / 2,898 | 0.96 | -0.06 | 0.90 to 1.02 | 0.86 to 1.07 | captured | 0.220 | 0.84 | 0/16 |
| Lamp5 Lhx6 | 1.5% | 1,206 / 509 | 0.98 | -0.03 | 0.87 to 1.10 | 0.85 to 1.13 | captured | 0.804 | 0.86 | 1/16 |
| L2/3 IT | 30.8% | 26,917 / 11,193 | 1.00 | 0.00 | 0.93 to 1.07 |  | captured | 1.000 | 0.88 | 0/16 |
| L6b | 3.8% | 3,305 / 1,366 | 1.00 | 0.00 | 0.91 to 1.10 | 0.91 to 1.10 | captured | 1.000 | 0.88 | 0/16 |
| L5 IT | 10.8% | 9,516 / 3,995 | 1.02 | 0.03 | 0.96 to 1.09 | 0.95 to 1.10 | captured | 0.626 | 0.90 | 0/16 |
| L5/6 NP | 1.9% | 1,758 / 677 | 1.07 | 0.09 | 0.94 to 1.21 | 0.96 to 1.19 | captured | 0.442 | 0.93 | 0/16 |
| L6 IT | 6.6% | 6,148 / 2,342 | 1.08 | 0.11 | 0.99 to 1.17 | 0.99 to 1.17 | captured | 0.133 | 0.94 | 0/16 |
| L5 ET | 0.4% | 435 / 158 | 1.09 | 0.12 | 0.68 to 1.73 | 0.68 to 1.74 | captured | 0.804 | 0.95 | 0/16 |
| L4 IT | 12.0% | 10,772 / 4,214 | 1.09 | 0.12 | 1.02 to 1.17 | 1.03 to 1.15 | captured | 0.063 | 0.95 | 0/16 |
| L6 CT | 3.2% | 2,922 / 1,127 | 1.09 | 0.13 | 1.00 to 1.20 | 1.01 to 1.19 | captured | 0.117 | 0.96 | 0/16 |
| L6 IT Car3 | 1.7% | 1,587 / 590 | 1.14 | 0.19 | 1.02 to 1.28 | 1.00 to 1.30 | captured | 0.063 | 1.00 | 0/16 |
| Sst Chodl |  | 135 / 65 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.924 | 0.887 to 0.962 | 0.909 to 0.924 | 14 / 12 |
| jaccard | 0.907 | 0.870 to 0.945 | 0.896 to 0.913 | 14 / 12 |
| n_unsorted_only | 1.210 | 0.609 to 1.811 | 1.210 to 1.450 | 14 / 12 |
| n_sorted_only | 0.300 | 0.000 to 0.709 | 0.120 to 0.300 | 14 / 12 |
| n_present_unsorted | 15.910 |  to  | 15.910 to 15.910 | 14 / 12 |
| n_present_sorted | 15.000 | 14.190 to 15.810 | 14.700 to 15.000 | 14 / 12 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.20 / 1.00 of draws sorted / unsorted)

10x against Drop-seq at subclass: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 17}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.1% | 28,715 / 14,845 | 0.79 | -0.35 | 0.75 to 0.82 | 0.72 to 0.86 | captured | 0.000 | 0.79 | 0/1 |
| excitatory_neuron | 73.9% | 94,934 / 41,086 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.8% | 17,966 / 8,906 | 0.84 | -0.25 | 0.81 to 0.87 | 0.78 to 0.91 | captured | 0.000 | 0.84 | 0/1 |
| excitatory_neuron | 73.2% | 57,234 / 24,549 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.03099350708634781, 'max_abs_log2': 0.06198701417269562, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.19843139729496884, 'median_sd_donor_paired': 0.1447072685848093}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.7% | 20,917 / 10,323 | 0.81 | -0.31 | 0.77 to 0.84 | 0.74 to 0.88 | captured | 0.000 | 0.81 | 0/1 |
| excitatory_neuron | 71.3% | 63,360 / 25,662 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 75 of 109; verdicts {'captured': 58, 'not assessable': 34, 'inconclusive': 12, 'inconclusive (estimators disagree)': 4, 'depleted': 1}

Verdicts: {'captured': 58, 'not assessable': 34, 'inconclusive': 12, 'inconclusive (estimators disagree)': 4, 'depleted': 1}. Depleted: Chandelier_1 (0.23)

Verdicts that change under the other references: {'verdict_median': 12, 'verdict_wmean_capture': 5, 'verdict_gmean': 12}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.858 | 0.821 to 0.895 | 0.841 to 0.858 | 20 / 18 |
| jaccard | 0.802 | 0.769 to 0.835 | 0.793 to 0.806 | 20 / 18 |
| n_unsorted_only | 5.240 | 3.883 to 6.597 | 5.240 to 5.880 | 20 / 18 |
| n_sorted_only | 2.620 | 1.565 to 3.675 | 2.080 to 2.560 | 20 / 18 |
| n_present_unsorted | 36.770 |  to  | 36.770 to 36.770 | 20 / 18 |
| n_present_sorted | 34.150 | 32.127 to 36.173 | 33.120 to 34.030 | 20 / 18 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.52 / 0.05 of draws sorted / unsorted), Lamp5_1 (sorted only; present in 0.54 / 0.19 of draws sorted / unsorted), Vip_13 (not assessable; present in 0.20 / 0.89 of draws sorted / unsorted), Vip_4 (not assessable; present in 0.06 / 1.00 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 50 of 109; verdicts {'not assessable': 59, 'captured': 47, 'inconclusive': 3}

Verdicts: {'not assessable': 59, 'captured': 47, 'inconclusive': 3}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 0, 'verdict_gmean': 2}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.15113551652767118, 'max_abs_log2': 0.9372815836809737, 'n_interval_excludes_0': 3, 'n_subtypes': 50, 'median_sd_donor_null': 1.0345665408243414, 'median_sd_donor_paired': 0.811313454407738}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.983 | 0.945 to 1.000 | 0.971 to 0.983 | 32 / 30 |
| jaccard | 0.889 | 0.861 to 0.918 | 0.881 to 0.894 | 32 / 30 |
| n_unsorted_only | 0.260 | 0.000 to 0.829 | 0.260 to 0.440 | 32 / 30 |
| n_sorted_only | 1.610 | 1.073 to 2.147 | 1.410 to 1.610 | 32 / 30 |
| n_present_unsorted | 14.940 |  to  | 14.940 to 14.940 | 32 / 30 |
| n_present_sorted | 16.290 | 15.299 to 17.281 | 15.930 to 16.290 | 32 / 30 |

Subtypes on one side only: none

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 76 of 109; verdicts {'captured': 64, 'not assessable': 33, 'inconclusive': 11, 'depleted': 1}

Verdicts: {'captured': 64, 'not assessable': 33, 'inconclusive': 11, 'depleted': 1}. Depleted: Chandelier_1 (0.19)

Verdicts that change under the other references: {'verdict_median': 5, 'verdict_wmean_capture': 0, 'verdict_gmean': 7}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.873 | 0.834 to 0.913 | 0.853 to 0.872 | 14 / 12 |
| jaccard | 0.794 | 0.746 to 0.842 | 0.783 to 0.805 | 14 / 12 |
| n_unsorted_only | 4.340 | 3.000 to 5.680 | 4.390 to 5.030 | 14 / 12 |
| n_sorted_only | 3.400 | 2.258 to 4.542 | 2.730 to 3.290 | 14 / 12 |
| n_present_unsorted | 33.970 |  to  | 33.970 to 33.970 | 14 / 12 |
| n_present_sorted | 33.030 | 31.483 to 34.577 | 32.010 to 32.700 | 14 / 12 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L2/3 IT_2 (sorted only; present in 0.57 / 0.11 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.57 / 0.00 of draws sorted / unsorted), L6 IT_1 (sorted only; present in 0.98 / 0.34 of draws sorted / unsorted), Pvalb_1 (sorted only; present in 0.54 / 0.06 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 47}

### Pool, frontal_10x_subclass

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 3.156575438511098, "placebo_aitchison": [3.136, 2.509, 5.142], "sorted_weighted_jaccard": 0.7706246513656324, "placebo_weighted_jaccard": [0.722, 0.814, 0.625]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.6364765819950582, "spearman": 0.4730392156862746, "median_abs_diff": 0.3774245736718666, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg"], "median_abs_gate_effect_paired": 0.1266615267100432, "median_abs_study_effect_own_unsorted": 0.4229324374657787, "median_abs_placebo": 0.42270088099461356, "pearson_unpaired_vs_paired": 0.9858744006754033}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.5914495748714804, "spearman": 0.4852941176470589, "median_abs_diff": 0.36973530260745574, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg"], "median_abs_gate_effect_paired": 0.1233936933158694, "median_abs_study_effect_own_unsorted": 0.4229324374657787, "median_abs_placebo": 0.42270088099461356, "pearson_unpaired_vs_paired": 0.9884338003146622}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| Sst Chodl | 0.7% | -1.81 (-2.60 to -1.02) | -1.07 | -0.80 to 1.35 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Chandelier | 1.1% | -1.59 (-2.05 to -1.13) | -0.05 | -0.51 to 0.25 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| L5 ET | 2.2% | -1.40 (-2.24 to -0.56) | -1.46 | -0.75 to 1.04 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 1.4% | -1.35 (-1.76 to -0.94) | -0.95 | -0.33 to 0.29 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Sncg | 2.4% | -1.19 (-1.74 to -0.63) | -0.72 | -1.01 to 0.95 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Sst | 7.2% | -0.94 (-1.35 to -0.54) | -0.58 | -1.23 to 1.24 | 0.75 | within the range |
| L5/6 NP | 5.3% | -0.69 (-1.21 to -0.18) | -0.83 | -1.03 to 1.48 | 0.75 | within the range |
| Vip | 7.2% | -0.65 (-0.96 to -0.35) | -0.30 | -0.25 to 0.22 | 0.25 | outside the range, within the margin |
| L6 IT Car3 | 2.4% | -0.50 (-0.83 to -0.16) | -0.77 | -0.14 to 0.12 | 0.25 | outside the range, within the margin |
| Lamp5 | 3.4% | -0.27 (-0.59 to 0.05) | -0.03 | -0.40 to 0.59 | 0.75 | within the range |
| Pvalb | 6.4% | -0.22 (-0.54 to 0.09) | -0.23 | -0.34 to 0.18 | 0.50 | within the range |
| L6 CT | 3.5% | -0.20 (-0.61 to 0.22) | -0.42 | -0.60 to 0.37 | 0.75 | within the range |
| Lamp5 Lhx6 | 1.2% | -0.00 (-0.34 to 0.33) | 0.07 | -0.44 to 0.32 | 1.00 | within the range |
| L2/3 IT | 25.1% | 0.00 (-0.34 to 0.34) | 0.00 | -0.09 to 0.05 | 1.00 | within the range |
| L4 IT | 13.1% | 0.29 (-0.26 to 0.85) | 0.15 | -2.54 to 1.46 | 1.00 | within the range |
| L6b | 3.3% | 0.35 (-0.16 to 0.86) | 0.23 | -1.29 to 0.91 | 0.75 | within the range |
| L6 IT | 5.6% | 0.66 (0.10 to 1.22) | 0.45 | -2.16 to 1.20 | 1.00 | within the range |
| L5 IT | 8.7% | 0.68 (0.05 to 1.30) | 0.58 | -2.42 to 1.28 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.991 | 0.911 |
| GSE243292 | GSE263468|unsorted | 0.998 | 0.967 |
| GSE243292 | GSE284141 | 0.971 | 0.968 |
| GSE243292 | GSE303823 | 0.913 | 0.912 |
| GSE263468|neun_sorted | GSE243292 | 0.92 | 0.911 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.939 | 0.924 |
| GSE263468|neun_sorted | GSE284141 | 0.903 | 0.901 |
| GSE263468|neun_sorted | GSE303823 | 0.848 | 0.848 |
| GSE263468|unsorted | GSE243292 | 0.969 | 0.967 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.982 | 0.924 |
| GSE263468|unsorted | GSE284141 | 0.945 | 0.945 |
| GSE263468|unsorted | GSE303823 | 0.885 | 0.884 |
| GSE284141 | GSE243292 | 0.997 | 0.968 |
| GSE284141 | GSE263468|neun_sorted | 0.998 | 0.901 |
| GSE284141 | GSE263468|unsorted | 1.0 | 0.945 |
| GSE284141 | GSE303823 | 0.937 | 0.936 |
| GSE303823 | GSE243292 | 0.999 | 0.912 |
| GSE303823 | GSE263468|neun_sorted | 0.999 | 0.848 |
| GSE303823 | GSE263468|unsorted | 0.998 | 0.884 |
| GSE303823 | GSE284141 | 0.998 | 0.936 |

### Pool, frontal_10x_class

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 2, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 0.31463480113122244, "placebo_aitchison": [0.431, 0.194, 0.237], "sorted_weighted_jaccard": 0.8745234551995149, "placebo_weighted_jaccard": [0.836, 0.923, 0.906]}

Known answer: {}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| inhibitory_neuron | 30.8% | -0.44 (-0.56 to -0.33) | -0.08 | -0.61 to 0.33 | 0.50 | within the range |
| excitatory_neuron | 69.2% | 0.00 (-0.12 to 0.12) | 0.00 | 0.00 to 0.00 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE243292 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE243292 | GSE284141 | 1.0 | 1.0 |
| GSE243292 | GSE303823 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE243292 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE263468|unsorted | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE284141 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE303823 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE243292 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE263468|unsorted | GSE284141 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE303823 | 1.0 | 1.0 |
| GSE284141 | GSE243292 | 1.0 | 1.0 |
| GSE284141 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE284141 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE284141 | GSE303823 | 1.0 | 1.0 |
| GSE303823 | GSE243292 | 1.0 | 1.0 |
| GSE303823 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE303823 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE303823 | GSE284141 | 1.0 | 1.0 |

### Pool, frontal_10x_lowpath_subclass

Studies: {"controls": ["GSE284141", "GSE303823"], "K": 2, "donors": {"GSE243292": 2, "GSE263468|neun_sorted": 10, "GSE263468|unsorted": 7, "GSE284141": 4, "GSE303823": 4}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 2.454284756859348, "placebo_aitchison": [2.195, 2.195], "sorted_weighted_jaccard": 0.8317080120088008, "placebo_weighted_jaccard": [0.781, 0.781]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.8500070883267851, "spearman": 0.8406862745098039, "median_abs_diff": 0.3350365584515399, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier"], "median_abs_gate_effect_paired": 0.1266615267100432, "median_abs_study_effect_own_unsorted": 0.41905894122875376, "median_abs_placebo": 0.5263741886643352, "pearson_unpaired_vs_paired": 0.9149387335136759}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.790173181152347, "spearman": 0.7990196078431374, "median_abs_diff": 0.34039670499753627, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier"], "median_abs_gate_effect_paired": 0.1233936933158694, "median_abs_study_effect_own_unsorted": 0.41905894122875376, "median_abs_placebo": 0.5263741886643352, "pearson_unpaired_vs_paired": 0.9228270424762598}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| Chandelier | 1.2% | -1.11 (-1.72 to -0.51) | 0.46 | -0.19 to 0.73 | 0.33 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 0.9% | -0.67 (-1.30 to -0.04) | -0.31 | 0.26 to 0.28 | 0.33 | outside the range, within the margin |
| Sncg | 1.9% | -0.57 (-1.63 to 0.50) | -0.24 | 0.14 to 0.39 | 0.33 | outside the range, within the margin |
| Vip | 8.4% | -0.48 (-0.81 to -0.15) | -0.19 | -0.03 to 0.57 | 0.67 | outside the range, within the margin |
| Sst | 5.9% | -0.18 (-0.94 to 0.58) | 0.46 | -0.23 to 0.76 | 1.00 | within the range |
| L4 IT | 14.6% | -0.03 (-0.57 to 0.51) | -0.28 | -0.29 to 0.83 | 1.00 | within the range |
| Lamp5 | 3.6% | -0.02 (-0.38 to 0.35) | 0.23 | -0.14 to 0.67 | 1.00 | within the range |
| L2/3 IT | 33.3% | 0.00 (-0.42 to 0.42) | 0.00 | 0.00 to 0.53 | 1.00 | within the range |
| Sst Chodl | 0.1% | 0.04 (-0.73 to 0.81) | 0.85 | 0.19 to 0.35 | 1.00 | outside the range, within the margin |
| Pvalb | 6.4% | 0.28 (-0.01 to 0.57) | 0.43 | -0.02 to 0.55 | 0.67 | within the range |
| Lamp5 Lhx6 | 1.2% | 0.31 (-0.03 to 0.65) | 0.42 | 0.01 to 0.52 | 0.67 | within the range |
| L5 IT | 9.5% | 0.36 (0.02 to 0.70) | 0.30 | 0.00 to 0.53 | 0.67 | within the range |
| L5 ET | 0.3% | 0.41 (-1.01 to 1.82) | 0.85 | -1.24 to 1.78 | 1.00 | within the range |
| L6 IT Car3 | 1.5% | 0.57 (-0.07 to 1.22) | 0.27 | -0.44 to 0.97 | 0.67 | within the range |
| L6 IT | 4.9% | 0.74 (0.14 to 1.34) | 0.58 | -0.49 to 1.03 | 0.67 | within the range |
| L6b | 2.8% | 0.75 (-0.23 to 1.73) | 0.58 | -0.67 to 1.20 | 0.67 | within the range |
| L5/6 NP | 1.3% | 1.02 (0.34 to 1.70) | 0.80 | -0.98 to 1.51 | 0.67 | within the range |
| L6 CT | 2.0% | 1.08 (0.27 to 1.88) | 1.00 | -0.53 to 1.06 | 0.33 | higher: outside the range of the unsorted studies and beyond the margin |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE263468|neun_sorted | GSE263468|unsorted | 0.929 | 0.924 |
| GSE263468|neun_sorted | GSE284141 | 0.935 | 0.904 |
| GSE263468|neun_sorted | GSE303823 | 0.987 | 0.636 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.993 | 0.924 |
| GSE263468|unsorted | GSE284141 | 0.99 | 0.948 |
| GSE263468|unsorted | GSE303823 | 0.996 | 0.605 |
| GSE284141 | GSE263468|neun_sorted | 0.966 | 0.904 |
| GSE284141 | GSE263468|unsorted | 0.958 | 0.948 |
| GSE284141 | GSE303823 | 0.988 | 0.618 |
| GSE303823 | GSE263468|neun_sorted | 0.642 | 0.636 |
| GSE303823 | GSE263468|unsorted | 0.606 | 0.605 |
| GSE303823 | GSE284141 | 0.622 | 0.618 |

### Pool, any_region_10x_subclass

Studies: {"controls": ["GSE243292", "GSE284141", "GSE287652", "GSE303823"], "K": 4, "donors": {"GSE138852": 2, "GSE243292": 15, "GSE263468|neun_sorted": 25, "GSE263468|unsorted": 23, "GSE284141": 16, "GSE287652": 10, "GSE303823": 16}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 3.8174184504169038, "placebo_aitchison": [3.268, 2.783, 2.705, 4.2], "sorted_weighted_jaccard": 0.7176249589348018, "placebo_weighted_jaccard": [0.726, 0.782, 0.715, 0.672]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.578040387195786, "spearman": 0.5049019607843138, "median_abs_diff": 0.5241389858414021, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg", "Sst", "Vip"], "median_abs_gate_effect_paired": 0.1266615267100432, "median_abs_study_effect_own_unsorted": 0.4778441818278565, "median_abs_placebo": 0.46099243709783233, "pearson_unpaired_vs_paired": 0.9921630972764216}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.5186379130698348, "spearman": 0.48774509803921573, "median_abs_diff": 0.5671031430335675, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg", "Sst", "Vip"], "median_abs_gate_effect_paired": 0.1233936933158694, "median_abs_study_effect_own_unsorted": 0.4778441818278565, "median_abs_placebo": 0.46099243709783233, "pearson_unpaired_vs_paired": 0.9742507879330016}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| L5 ET | 2.5% | -2.12 (-2.82 to -1.42) | -2.24 | -1.13 to 1.26 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sst Chodl | 0.6% | -2.09 (-2.72 to -1.47) | -1.63 | -0.89 to 1.10 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 1.7% | -2.02 (-2.47 to -1.58) | -1.59 | -0.56 to 0.82 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sncg | 2.8% | -1.78 (-2.27 to -1.30) | -1.25 | -1.17 to 0.84 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Chandelier | 1.1% | -1.77 (-2.19 to -1.35) | -0.31 | -0.58 to 0.42 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sst | 6.8% | -1.08 (-1.41 to -0.74) | -0.73 | -1.00 to 1.23 | 0.40 | lower: outside the range of the unsorted studies and beyond the margin |
| Vip | 8.0% | -1.01 (-1.28 to -0.74) | -0.58 | -0.33 to 0.32 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| L5/6 NP | 4.6% | -0.88 (-1.29 to -0.47) | -1.14 | -0.82 to 1.49 | 0.40 | outside the range, within the margin |
| Lamp5 | 3.6% | -0.56 (-0.86 to -0.25) | -0.45 | -0.32 to 0.48 | 0.20 | outside the range, within the margin |
| L6 IT Car3 | 2.4% | -0.51 (-0.84 to -0.19) | -0.79 | -0.53 to 0.29 | 0.40 | within the range |
| L6 CT | 4.1% | -0.50 (-0.87 to -0.14) | -0.72 | -0.78 to 0.63 | 0.60 | within the range |
| Lamp5 Lhx6 | 1.3% | -0.30 (-0.58 to -0.02) | -0.31 | -0.44 to 0.26 | 0.40 | within the range |
| Pvalb | 6.1% | -0.24 (-0.51 to 0.04) | -0.26 | -0.52 to 0.38 | 0.60 | within the range |
| L6b | 3.5% | -0.14 (-0.56 to 0.28) | -0.34 | -1.29 to 0.63 | 0.80 | within the range |
| L2/3 IT | 26.2% | 0.00 (-0.34 to 0.34) | 0.00 | -0.13 to 0.08 | 1.00 | within the range |
| L5 IT | 8.2% | 0.54 (0.05 to 1.03) | 0.42 | -2.05 to 1.21 | 0.80 | within the range |
| L4 IT | 11.6% | 0.57 (0.08 to 1.05) | 0.48 | -1.92 to 1.60 | 1.00 | within the range |
| L6 IT | 4.9% | 0.68 (0.19 to 1.16) | 0.40 | -1.49 to 1.46 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.996 | 0.918 |
| GSE243292 | GSE263468|unsorted | 0.999 | 0.964 |
| GSE243292 | GSE284141 | 0.969 | 0.968 |
| GSE243292 | GSE287652 | 0.964 | 0.908 |
| GSE243292 | GSE303823 | 0.913 | 0.912 |
| GSE263468|neun_sorted | GSE243292 | 0.921 | 0.918 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.948 | 0.941 |
| GSE263468|neun_sorted | GSE284141 | 0.897 | 0.897 |
| GSE263468|neun_sorted | GSE287652 | 0.921 | 0.897 |
| GSE263468|neun_sorted | GSE303823 | 0.843 | 0.842 |
| GSE263468|unsorted | GSE243292 | 0.966 | 0.964 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.992 | 0.941 |
| GSE263468|unsorted | GSE284141 | 0.938 | 0.938 |
| GSE263468|unsorted | GSE287652 | 0.929 | 0.875 |
| GSE263468|unsorted | GSE303823 | 0.882 | 0.881 |
| GSE284141 | GSE243292 | 0.998 | 0.968 |
| GSE284141 | GSE263468|neun_sorted | 1.0 | 0.897 |
| GSE284141 | GSE263468|unsorted | 1.0 | 0.938 |
| GSE284141 | GSE287652 | 0.994 | 0.935 |
| GSE284141 | GSE303823 | 0.94 | 0.939 |
| GSE287652 | GSE243292 | 0.939 | 0.908 |
| GSE287652 | GSE263468|neun_sorted | 0.972 | 0.897 |
| GSE287652 | GSE263468|unsorted | 0.937 | 0.875 |
| GSE287652 | GSE284141 | 0.94 | 0.935 |
| GSE287652 | GSE303823 | 0.889 | 0.889 |
| GSE303823 | GSE243292 | 0.999 | 0.912 |
| GSE303823 | GSE263468|neun_sorted | 0.999 | 0.842 |
| GSE303823 | GSE263468|unsorted | 0.999 | 0.881 |
| GSE303823 | GSE284141 | 0.999 | 0.939 |
| GSE303823 | GSE287652 | 0.999 | 0.889 |

### Pool, frontal_10x_supertype

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 90, "subtypes_left_out": ["L6 CT_4", "L6b_3", "Lamp5_4", "Lamp5_6", "Pax6_3", "Pvalb_8", "Sncg_1", "Sncg_5", "Sncg_6", "Sst Chodl_1", "Sst Chodl_2", "Sst_11", "Sst_20", "Sst_22", "Sst_23", "Sst_25", "Sst_9", "Vip_14", "Vip_5"], "note": null}

Whole composition: {"sorted_aitchison": 7.622539307375383, "placebo_aitchison": [6.391, 6.628, 10.717], "sorted_weighted_jaccard": 0.6903871908262341, "placebo_weighted_jaccard": [0.679, 0.701, 0.514]}

Known answer: {"10x": {"n_subtypes": 72, "pearson": 0.49261012236002844, "spearman": 0.4170364653675478, "median_abs_diff": 0.4763052340110101, "paired_depleted": ["Chandelier_1"], "pool_lower_beyond_margin": ["Chandelier_1", "Chandelier_2", "Sncg_8", "Vip_21"], "median_abs_gate_effect_paired": 0.19806709119009713, "median_abs_study_effect_own_unsorted": 0.3906240094239864, "median_abs_placebo": 0.5679304550758777, "pearson_unpaired_vs_paired": 0.9113136463114441}, "10x_frontal": {"n_subtypes": 73, "pearson": 0.486811362257901, "spearman": 0.43709120078983105, "median_abs_diff": 0.46036725223825514, "paired_depleted": ["Chandelier_1"], "pool_lower_beyond_margin": ["Chandelier_1", "Chandelier_2", "Sncg_8", "Vip_21"], "median_abs_gate_effect_paired": 0.193281364518257, "median_abs_study_effect_own_unsorted": 0.39809720162922324, "median_abs_placebo": 0.5679304550758777, "pearson_unpaired_vs_paired": 0.967520927416818}}

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.895 | 0.784 |
| GSE243292 | GSE263468|unsorted | 0.873 | 0.785 |
| GSE243292 | GSE284141 | 0.799 | 0.731 |
| GSE243292 | GSE303823 | 0.66 | 0.578 |
| GSE263468|neun_sorted | GSE243292 | 0.864 | 0.784 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.858 | 0.785 |
| GSE263468|neun_sorted | GSE284141 | 0.756 | 0.685 |
| GSE263468|neun_sorted | GSE303823 | 0.638 | 0.561 |
| GSE263468|unsorted | GSE243292 | 0.886 | 0.785 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.903 | 0.785 |
| GSE263468|unsorted | GSE284141 | 0.825 | 0.763 |
| GSE263468|unsorted | GSE303823 | 0.625 | 0.526 |
| GSE284141 | GSE243292 | 0.897 | 0.731 |
| GSE284141 | GSE263468|neun_sorted | 0.879 | 0.685 |
| GSE284141 | GSE263468|unsorted | 0.911 | 0.763 |
| GSE284141 | GSE303823 | 0.651 | 0.521 |
| GSE303823 | GSE243292 | 0.823 | 0.578 |
| GSE303823 | GSE263468|neun_sorted | 0.824 | 0.561 |
| GSE303823 | GSE263468|unsorted | 0.768 | 0.526 |
| GSE303823 | GSE284141 | 0.723 | 0.521 |


## Source cus, QC g500

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.57% / 9.18% | 36.5 | 22.2 to 59.9 | 22.2 to 59.9 | True |
| 10x | endothelial | 21 | 26 | 0.01% / 0.04% | 3.3 | 1.9 to 5.5 | 1.9 to 5.5 | False |
| 10x | fibroblast | 21 | 26 | 0.01% / 0.03% | 3.2 | 1.9 to 5.3 | 1.9 to 5.3 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.01% | 2.8 | 2.1 to 3.9 | 2.1 to 3.9 | False |
| 10x | microglia | 21 | 26 | 0.12% / 3.42% | 56.4 | 29.1 to 109.3 | 29.1 to 109.3 | True |
| 10x | mural | 21 | 26 | 0.01% / 0.04% | 3.3 | 2.2 to 5.1 | 2.2 to 5.1 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.47% / 26.97% | 159.5 | 110.1 to 231.1 | 110.1 to 231.1 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.11% / 3.94% | 65.8 | 49.1 to 88.0 | 49.1 to 88.0 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.01% | 2.9 | 2.3 to 3.8 | 2.3 to 3.8 | False |
| dropseq | astrocyte | 32 | 54 | 0.66% / 7.39% | 13.6 | 10.0 to 18.6 | 10.0 to 18.6 | False |
| dropseq | endothelial | 32 | 54 | 0.11% / 0.13% | 1.7 | 1.2 to 2.5 | 1.2 to 2.5 | False |
| dropseq | fibroblast | 32 | 54 | 0.11% / 0.15% | 1.7 | 1.3 to 2.1 | 1.3 to 2.1 | False |
| dropseq | lymphoid | 32 | 54 | 0.04% / 0.06% | 1.9 | 1.4 to 2.5 | 1.4 to 2.5 | False |
| dropseq | microglia | 32 | 54 | 0.04% / 0.94% | 12.0 | 7.4 to 19.4 | 7.4 to 19.4 | False |
| dropseq | mural | 32 | 54 | 0.21% / 0.27% | 1.5 | 1.2 to 2.0 | 1.2 to 2.0 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.39% / 10.49% | 22.8 | 14.3 to 36.3 | 14.3 to 36.3 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.47% / 2.61% | 7.1 | 5.4 to 9.4 | 5.4 to 9.4 | False |
| dropseq | other_myeloid | 32 | 54 | 0.01% / 0.03% | 2.4 | 2.0 to 3.0 | 2.0 to 3.0 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.66% / 10.36% | 41.3 | 20.0 to 85.1 | 20.0 to 85.1 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.01% / 0.05% | 3.9 | 2.1 to 7.3 | 2.1 to 7.3 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.01% / 0.03% | 4.8 | 2.4 to 9.6 | 2.4 to 9.6 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.01% | 3.4 | 2.3 to 5.0 | 2.3 to 5.0 | False |
| 10x_frontal | microglia | 15 | 15 | 0.12% / 3.81% | 69.6 | 28.0 to 173.2 | 28.0 to 173.2 | True |
| 10x_frontal | mural | 15 | 15 | 0.02% / 0.05% | 4.1 | 2.3 to 7.2 | 2.3 to 7.2 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.53% / 30.01% | 176.1 | 107.0 to 289.8 | 107.0 to 289.8 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.12% / 4.13% | 66.7 | 51.2 to 87.1 | 51.2 to 87.1 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.00% | 3.1 | 2.2 to 4.2 | 2.2 to 4.2 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 36.5, "microglia": 56.4, "oligodendrocyte": 159.5, "oligodendrocyte_precursor": 65.8}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 13.6, "microglia": 12.0, "oligodendrocyte": 22.8, "oligodendrocyte_precursor": 7.1}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 41.3, "microglia": 69.6, "oligodendrocyte": 176.1, "oligodendrocyte_precursor": 66.7}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 17 of 18; verdicts {'captured': 15, 'depleted': 1, 'inconclusive (estimators disagree)': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.1% | 596 / 618 | 0.34 | -1.56 | 0.26 to 0.44 | 0.25 to 0.46 | depleted | 0.000 | 0.30 | 6/16 |
| Sncg | 1.1% | 1,287 / 639 | 0.67 | -0.57 | 0.51 to 0.88 | 0.49 to 0.93 | inconclusive (estimators disagree) | 0.023 | 0.60 | 16/16 |
| Vip | 6.5% | 6,466 / 3,463 | 0.71 | -0.49 | 0.63 to 0.81 | 0.60 to 0.84 | captured | 0.000 | 0.63 | 2/16 |
| Pax6 | 0.6% | 661 / 338 | 0.71 | -0.49 | 0.57 to 0.89 | 0.55 to 0.92 | captured | 0.023 | 0.63 | 3/16 |
| Sst | 5.0% | 5,061 / 2,971 | 0.76 | -0.40 | 0.66 to 0.87 | 0.64 to 0.90 | captured | 0.003 | 0.67 | 1/16 |
| Lamp5 | 3.0% | 3,486 / 1,640 | 0.90 | -0.16 | 0.82 to 0.99 | 0.81 to 1.00 | captured | 0.069 | 0.80 | 0/16 |
| Pvalb | 7.2% | 9,104 / 4,228 | 0.95 | -0.08 | 0.88 to 1.02 | 0.87 to 1.03 | captured | 0.233 | 0.84 | 0/16 |
| L6b | 3.1% | 3,971 / 1,675 | 0.99 | -0.02 | 0.92 to 1.06 | 0.91 to 1.07 | captured | 0.881 | 0.88 | 0/16 |
| Lamp5 Lhx6 | 1.3% | 1,615 / 711 | 0.99 | -0.01 | 0.88 to 1.12 | 0.88 to 1.11 | captured | 0.916 | 0.88 | 0/16 |
| L2/3 IT | 34.2% | 42,498 / 18,859 | 1.00 | 0.00 | 0.94 to 1.07 |  | captured | 1.000 | 0.89 | 0/16 |
| L5 IT | 10.1% | 13,471 / 5,820 | 1.01 | 0.02 | 0.95 to 1.08 | 0.96 to 1.07 | captured | 0.867 | 0.90 | 0/16 |
| L5 ET | 0.3% | 493 / 188 | 1.04 | 0.06 | 0.74 to 1.48 | 0.73 to 1.48 | captured | 0.914 | 0.93 | 0/16 |
| L4 IT | 14.3% | 17,536 / 7,677 | 1.05 | 0.07 | 0.97 to 1.14 | 1.00 to 1.11 | captured | 0.296 | 0.93 | 0/16 |
| L6 CT | 3.1% | 4,110 / 1,683 | 1.07 | 0.10 | 0.97 to 1.19 | 0.98 to 1.17 | captured | 0.256 | 0.95 | 0/16 |
| L6 IT | 5.6% | 7,991 / 3,143 | 1.09 | 0.13 | 1.01 to 1.18 | 1.01 to 1.18 | captured | 0.069 | 0.97 | 0/16 |
| L6 IT Car3 | 1.7% | 2,322 / 953 | 1.12 | 0.16 | 0.97 to 1.29 | 0.97 to 1.29 | captured | 0.230 | 1.00 | 0/16 |
| L5/6 NP | 1.6% | 2,335 / 921 | 1.12 | 0.17 | 0.97 to 1.31 | 0.99 to 1.28 | captured | 0.230 | 1.00 | 0/16 |
| Sst Chodl |  | 169 / 80 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 1, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.933 | 0.887 to 0.978 | 0.915 to 0.933 | 20 / 18 |
| jaccard | 0.920 | 0.887 to 0.952 | 0.909 to 0.920 | 20 / 18 |
| n_unsorted_only | 1.060 | 0.338 to 1.782 | 1.060 to 1.350 | 20 / 18 |
| n_sorted_only | 0.220 | 0.000 to 0.504 | 0.100 to 0.220 | 20 / 18 |
| n_present_unsorted | 15.680 |  to  | 15.680 to 15.680 | 20 / 18 |
| n_present_sorted | 14.840 | 13.864 to 15.816 | 14.430 to 14.840 | 20 / 18 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.21 / 1.00 of draws sorted / unsorted)

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| Chandelier | -1.33 (-1.79 to -0.87) | -1.18 (-2.32 to -0.05) | -2.05 (-2.66 to -1.44) | -0.66 (-1.36 to 0.03) | 0.437 |
| L2/3 IT | 0.00 (-0.11 to 0.11) | 0.00 (-0.15 to 0.15) | 0.00 (-0.24 to 0.24) | 0.05 (-0.19 to 0.30) | 0.827 |
| L4 IT | 0.06 (-0.07 to 0.19) | -0.01 (-0.24 to 0.22) | 0.14 (-0.09 to 0.37) | 0.14 (-0.11 to 0.38) | 0.460 |
| L5 ET | -0.49 (-1.92 to 0.95) | 0.18 (-0.72 to 1.09) | 0.45 (-0.06 to 0.95) | 0.99 (-0.47 to 2.44) | 0.442 |
| L5 IT | -0.07 (-0.13 to -0.00) | -0.02 (-0.23 to 0.19) | 0.12 (-0.01 to 0.26) | 0.24 (0.10 to 0.39) | 0.060 |
| L5/6 NP | 0.19 (-0.02 to 0.40) | 0.13 (-0.10 to 0.36) | 0.18 (-0.44 to 0.80) | 0.05 (-0.58 to 0.68) | 0.959 |
| L6 CT | 0.06 (-0.13 to 0.26) | 0.08 (-0.38 to 0.55) | 0.14 (-0.10 to 0.38) | 0.13 (-0.15 to 0.41) | 0.498 |
| L6 IT | 0.03 (-0.19 to 0.25) | 0.20 (-0.05 to 0.44) | 0.16 (-0.06 to 0.37) | 0.18 (-0.10 to 0.46) | 0.442 |
| L6 IT Car3 | 0.06 (-0.01 to 0.13) | 0.19 (-0.43 to 0.81) | 0.23 (-0.24 to 0.69) | 0.22 (-0.25 to 0.69) | 0.498 |
| L6b | 0.05 (-0.12 to 0.22) | -0.11 (-0.35 to 0.14) | -0.01 (-0.18 to 0.16) | -0.01 (-0.22 to 0.21) | 0.959 |
| Lamp5 | -0.29 (-0.52 to -0.07) | -0.02 (-0.22 to 0.18) | -0.14 (-0.48 to 0.19) | 0.21 (-0.16 to 0.57) | 0.460 |
| Lamp5 Lhx6 | 0.07 (-0.28 to 0.41) | -0.13 (-0.36 to 0.10) | -0.00 (-0.38 to 0.38) | -0.01 (-0.47 to 0.45) | 0.959 |
| Pax6 | -0.36 (-0.92 to 0.19) | 0.02 (-0.37 to 0.40) | -0.97 (-1.68 to -0.27) | -0.55 (-1.36 to 0.26) | 0.442 |
| Pvalb | -0.13 (-0.28 to 0.01) | 0.02 (-0.06 to 0.11) | -0.10 (-0.38 to 0.18) | 0.09 (-0.20 to 0.39) | 0.711 |
| Sncg | -0.29 (-0.60 to 0.01) | -0.16 (-0.52 to 0.20) | -1.13 (-2.17 to -0.08) | -0.78 (-1.83 to 0.28) | 0.442 |
| Sst | -0.52 (-0.92 to -0.11) | -0.17 (-0.66 to 0.33) | -0.48 (-0.86 to -0.09) | 0.10 (-0.41 to 0.60) | 0.835 |
| Vip | -0.38 (-0.67 to -0.08) | -0.18 (-0.36 to 0.01) | -0.82 (-1.20 to -0.44) | -0.39 (-0.82 to 0.05) | 0.437 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| Chandelier | 17 | 0.998 / 0.997 | 0.001 (-0.001 to 0.004) | 0.000 / 0.002 |
| L2/3 IT | 21 | 0.984 / 0.983 | 0.001 (-0.003 to 0.004) | 0.000 / 0.000 |
| L4 IT | 21 | 0.963 / 0.963 | -0.001 (-0.006 to 0.005) | 0.002 / 0.001 |
| L5 ET | 13 | 0.964 / 0.959 | 0.005 (-0.025 to 0.034) | 0.010 / 0.000 |
| L5 IT | 21 | 0.973 / 0.976 | -0.002 (-0.007 to 0.002) | 0.002 / 0.002 |
| L5/6 NP | 20 | 0.991 / 0.993 | -0.002 (-0.009 to 0.005) | 0.003 / 0.000 |
| L6 CT | 21 | 0.985 / 0.986 | -0.001 (-0.011 to 0.009) | 0.002 / 0.006 |
| L6 IT | 21 | 0.980 / 0.977 | 0.003 (-0.003 to 0.009) | 0.002 / 0.001 |
| L6 IT Car3 | 21 | 0.974 / 0.968 | 0.006 (-0.006 to 0.019) | 0.006 / 0.003 |
| L6b | 21 | 0.988 / 0.987 | 0.001 (-0.008 to 0.011) | 0.001 / 0.000 |
| Lamp5 | 21 | 0.995 / 0.995 | -0.000 (-0.002 to 0.002) | 0.000 / 0.000 |
| Lamp5 Lhx6 | 21 | 0.994 / 0.991 | 0.002 (-0.003 to 0.008) | 0.000 / 0.006 |
| Pax6 | 17 | 0.972 / 0.969 | 0.003 (-0.019 to 0.026) | 0.008 / 0.001 |
| Pvalb | 21 | 0.995 / 0.996 | -0.000 (-0.002 to 0.001) | 0.001 / 0.001 |
| Sncg | 19 | 0.958 / 0.972 | -0.013 (-0.032 to 0.005) | 0.008 / 0.006 |
| Sst | 21 | 0.991 / 0.990 | 0.001 (-0.008 to 0.010) | 0.001 / 0.004 |
| Sst Chodl | 8 | 0.945 / 0.966 | -0.021 (-0.087 to 0.046) | 0.026 / 0.000 |
| Vip | 21 | 0.994 / 0.994 | -0.001 (-0.003 to 0.001) | 0.002 / 0.001 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 18 of 18; verdicts {'captured': 17, 'inconclusive (estimators disagree)': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 0.9% | 420 / 302 | 0.61 | -0.71 | 0.50 to 0.75 | 0.48 to 0.78 | inconclusive (estimators disagree) | 0.000 | 0.55 | 17/17 |
| Pax6 | 0.8% | 491 / 270 | 0.77 | -0.37 | 0.63 to 0.94 | 0.64 to 0.94 | captured | 0.057 | 0.70 | 0/17 |
| Vip | 5.4% | 3,153 / 1,720 | 0.78 | -0.35 | 0.70 to 0.87 | 0.69 to 0.89 | captured | 0.000 | 0.71 | 0/17 |
| Sst | 5.5% | 3,359 / 1,773 | 0.83 | -0.27 | 0.77 to 0.89 | 0.75 to 0.92 | captured | 0.000 | 0.75 | 0/17 |
| Lamp5 | 2.7% | 1,804 / 841 | 0.86 | -0.21 | 0.76 to 0.98 | 0.75 to 0.99 | captured | 0.106 | 0.78 | 0/17 |
| Sst Chodl | 0.5% | 308 / 161 | 0.89 | -0.17 | 0.69 to 1.16 | 0.67 to 1.18 | captured | 0.565 | 0.80 | 0/17 |
| Sncg | 1.9% | 1,296 / 634 | 0.89 | -0.16 | 0.78 to 1.02 | 0.77 to 1.04 | captured | 0.234 | 0.81 | 0/17 |
| Lamp5 Lhx6 | 1.1% | 806 / 377 | 0.95 | -0.08 | 0.78 to 1.14 | 0.75 to 1.20 | captured | 0.678 | 0.85 | 0/17 |
| Pvalb | 7.2% | 5,312 / 2,367 | 0.98 | -0.03 | 0.92 to 1.05 | 0.89 to 1.07 | captured | 0.674 | 0.88 | 0/17 |
| L6 IT | 5.1% | 3,661 / 1,548 | 0.98 | -0.03 | 0.82 to 1.17 | 0.82 to 1.17 | captured | 0.926 | 0.88 | 0/17 |
| L2/3 IT | 30.1% | 22,649 / 10,040 | 1.00 | 0.00 | 0.93 to 1.07 |  | captured | 1.000 | 0.90 | 0/17 |
| L6b | 3.7% | 2,678 / 1,200 | 1.01 | 0.01 | 0.89 to 1.14 | 0.87 to 1.17 | captured | 0.960 | 0.91 | 0/17 |
| L4 IT | 15.1% | 11,198 / 4,995 | 1.04 | 0.05 | 0.96 to 1.11 | 0.95 to 1.13 | captured | 0.565 | 0.93 | 0/17 |
| L5/6 NP | 2.3% | 1,818 / 764 | 1.07 | 0.09 | 0.93 to 1.23 | 0.93 to 1.23 | captured | 0.565 | 0.96 | 0/17 |
| L5 ET | 1.3% | 1,017 / 489 | 1.08 | 0.11 | 0.86 to 1.35 | 0.83 to 1.40 | captured | 0.674 | 0.97 | 0/17 |
| L6 IT Car3 | 2.4% | 2,059 / 800 | 1.09 | 0.13 | 0.96 to 1.25 | 0.95 to 1.26 | captured | 0.351 | 0.99 | 0/17 |
| L5 IT | 9.5% | 7,360 / 2,827 | 1.10 | 0.14 | 1.00 to 1.21 | 1.00 to 1.21 | captured | 0.124 | 0.99 | 0/17 |
| L6 CT | 4.4% | 3,433 / 1,471 | 1.11 | 0.15 | 0.98 to 1.25 | 0.97 to 1.27 | captured | 0.228 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 1, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.07885386631813865, 'max_abs_log2': 0.3511390806311494, 'n_interval_excludes_0': 0, 'n_subtypes': 18, 'median_sd_donor_null': 0.646272942831715, 'median_sd_donor_paired': 0.5267889805555673}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.976 | 0.961 to 0.991 | 0.972 to 0.976 | 32 / 30 |
| jaccard | 0.948 | 0.931 to 0.965 | 0.945 to 0.952 | 32 / 30 |
| n_unsorted_only | 0.310 | 0.114 to 0.506 | 0.310 to 0.370 | 32 / 30 |
| n_sorted_only | 0.370 | 0.140 to 0.600 | 0.300 to 0.370 | 32 / 30 |
| n_present_unsorted | 12.450 |  to  | 12.450 to 12.450 | 32 / 30 |
| n_present_sorted | 12.510 | 12.149 to 12.871 | 12.380 to 12.510 | 32 / 30 |

Subtypes on one side only: Sncg (not assessable; present in 0.47 / 0.51 of draws sorted / unsorted)

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 17 of 18; verdicts {'captured': 16, 'depleted': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.4% | 458 / 480 | 0.34 | -1.55 | 0.26 to 0.45 | 0.25 to 0.46 | depleted | 0.000 | 0.30 | 6/16 |
| Sncg | 1.3% | 1,020 / 479 | 0.76 | -0.40 | 0.59 to 0.98 | 0.57 to 1.01 | captured | 0.087 | 0.66 | 1/16 |
| Sst | 5.4% | 3,536 / 1,975 | 0.79 | -0.35 | 0.66 to 0.94 | 0.64 to 0.97 | captured | 0.056 | 0.69 | 1/16 |
| Pax6 | 0.8% | 533 / 268 | 0.82 | -0.29 | 0.69 to 0.97 | 0.68 to 0.98 | captured | 0.067 | 0.71 | 1/16 |
| Vip | 6.9% | 4,759 / 2,355 | 0.82 | -0.29 | 0.77 to 0.87 | 0.75 to 0.90 | captured | 0.000 | 0.72 | 1/16 |
| Lamp5 | 3.6% | 2,634 / 1,226 | 0.89 | -0.17 | 0.78 to 1.01 | 0.77 to 1.03 | captured | 0.123 | 0.78 | 1/16 |
| Pvalb | 7.6% | 6,464 / 2,882 | 0.96 | -0.06 | 0.90 to 1.01 | 0.86 to 1.06 | captured | 0.202 | 0.84 | 0/16 |
| Lamp5 Lhx6 | 1.5% | 1,202 / 506 | 0.98 | -0.03 | 0.87 to 1.10 | 0.85 to 1.13 | captured | 0.811 | 0.86 | 1/16 |
| L2/3 IT | 30.9% | 26,872 / 11,157 | 1.00 | 0.00 | 0.93 to 1.07 |  | captured | 1.000 | 0.87 | 0/16 |
| L6b | 3.8% | 3,302 / 1,357 | 1.01 | 0.02 | 0.93 to 1.10 | 0.92 to 1.11 | captured | 0.836 | 0.88 | 0/16 |
| L5 IT | 10.8% | 9,501 / 3,986 | 1.02 | 0.03 | 0.96 to 1.09 | 0.95 to 1.10 | captured | 0.628 | 0.89 | 0/16 |
| L5/6 NP | 1.9% | 1,750 / 672 | 1.07 | 0.09 | 0.94 to 1.21 | 0.96 to 1.19 | captured | 0.421 | 0.93 | 0/16 |
| L6 IT | 6.6% | 6,142 / 2,335 | 1.08 | 0.11 | 0.99 to 1.18 | 0.99 to 1.17 | captured | 0.140 | 0.94 | 0/16 |
| L4 IT | 12.0% | 10,754 / 4,198 | 1.09 | 0.12 | 1.02 to 1.16 | 1.03 to 1.15 | captured | 0.056 | 0.95 | 0/16 |
| L6 CT | 3.2% | 2,913 / 1,121 | 1.10 | 0.13 | 1.00 to 1.21 | 1.01 to 1.20 | captured | 0.121 | 0.96 | 0/16 |
| L5 ET | 0.4% | 434 / 153 | 1.11 | 0.15 | 0.70 to 1.76 | 0.69 to 1.77 | captured | 0.780 | 0.97 | 0/16 |
| L6 IT Car3 | 1.7% | 1,580 / 585 | 1.14 | 0.19 | 1.02 to 1.28 | 1.01 to 1.30 | captured | 0.067 | 1.00 | 0/16 |
| Sst Chodl |  | 132 / 62 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.934 | 0.889 to 0.980 | 0.914 to 0.934 | 14 / 12 |
| jaccard | 0.919 | 0.870 to 0.968 | 0.900 to 0.927 | 14 / 12 |
| n_unsorted_only | 1.050 | 0.327 to 1.773 | 1.050 to 1.380 | 14 / 12 |
| n_sorted_only | 0.270 | 0.000 to 0.698 | 0.120 to 0.270 | 14 / 12 |
| n_present_unsorted | 15.900 |  to  | 15.900 to 15.900 | 14 / 12 |
| n_present_sorted | 15.120 | 14.257 to 15.983 | 14.760 to 15.120 | 14 / 12 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.27 / 1.00 of draws sorted / unsorted)

10x against Drop-seq at subclass: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 17}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.0% | 28,445 / 14,688 | 0.79 | -0.34 | 0.75 to 0.82 | 0.72 to 0.86 | captured | 0.000 | 0.79 | 0/1 |
| excitatory_neuron | 74.0% | 94,727 / 40,919 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.1% | 16,949 / 8,445 | 0.84 | -0.25 | 0.81 to 0.87 | 0.78 to 0.91 | captured | 0.000 | 0.84 | 0/1 |
| excitatory_neuron | 73.9% | 55,873 / 24,134 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.02327999134954198, 'max_abs_log2': 0.04655998269908396, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.2080176753749356, 'median_sd_donor_paired': 0.1448040087820846}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.6% | 20,738 / 10,233 | 0.81 | -0.31 | 0.77 to 0.85 | 0.74 to 0.89 | captured | 0.000 | 0.81 | 0/1 |
| excitatory_neuron | 71.4% | 63,248 / 25,564 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 74 of 109; verdicts {'captured': 58, 'not assessable': 35, 'inconclusive': 13, 'inconclusive (estimators disagree)': 2, 'depleted': 1}

Verdicts: {'captured': 58, 'not assessable': 35, 'inconclusive': 13, 'inconclusive (estimators disagree)': 2, 'depleted': 1}. Depleted: Chandelier_1 (0.24)

Verdicts that change under the other references: {'verdict_median': 6, 'verdict_wmean_capture': 4, 'verdict_gmean': 11}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.863 | 0.829 to 0.898 | 0.848 to 0.863 | 20 / 18 |
| jaccard | 0.808 | 0.777 to 0.839 | 0.799 to 0.813 | 20 / 18 |
| n_unsorted_only | 5.040 | 3.762 to 6.318 | 5.040 to 5.610 | 20 / 18 |
| n_sorted_only | 2.570 | 1.399 to 3.741 | 2.050 to 2.530 | 20 / 18 |
| n_present_unsorted | 36.720 |  to  | 36.720 to 36.720 | 20 / 18 |
| n_present_sorted | 34.250 | 32.189 to 36.311 | 33.200 to 34.150 | 20 / 18 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 0.99 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.53 / 0.02 of draws sorted / unsorted), Lamp5_1 (sorted only; present in 0.55 / 0.21 of draws sorted / unsorted), Vip_13 (not assessable; present in 0.18 / 0.87 of draws sorted / unsorted), Vip_4 (not assessable; present in 0.08 / 0.99 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 47 of 109; verdicts {'not assessable': 62, 'captured': 45, 'inconclusive': 1, 'inconclusive (estimators disagree)': 1}

Verdicts: {'not assessable': 62, 'captured': 45, 'inconclusive': 1, 'inconclusive (estimators disagree)': 1}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 1, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.15602384553491458, 'max_abs_log2': 1.0378357798620281, 'n_interval_excludes_0': 3, 'n_subtypes': 47, 'median_sd_donor_null': 1.0590766548765747, 'median_sd_donor_paired': 0.7310502794395569}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.977 | 0.949 to 1.000 | 0.965 to 0.977 | 32 / 30 |
| jaccard | 0.852 | 0.824 to 0.879 | 0.847 to 0.862 | 32 / 30 |
| n_unsorted_only | 0.350 | 0.000 to 0.765 | 0.350 to 0.530 | 32 / 30 |
| n_sorted_only | 2.170 | 1.484 to 2.856 | 1.910 to 2.170 | 32 / 30 |
| n_present_unsorted | 14.560 |  to  | 14.560 to 14.560 | 32 / 30 |
| n_present_sorted | 16.380 | 15.391 to 17.369 | 15.970 to 16.380 | 32 / 30 |

Subtypes on one side only: L5 IT_5 (sorted only; present in 1.00 / 0.47 of draws sorted / unsorted)

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 74 of 109; verdicts {'captured': 60, 'not assessable': 35, 'inconclusive': 11, 'inconclusive (estimators disagree)': 2, 'depleted': 1}

Verdicts: {'captured': 60, 'not assessable': 35, 'inconclusive': 11, 'inconclusive (estimators disagree)': 2, 'depleted': 1}. Depleted: Chandelier_1 (0.19)

Verdicts that change under the other references: {'verdict_median': 6, 'verdict_wmean_capture': 4, 'verdict_gmean': 8}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.879 | 0.844 to 0.915 | 0.862 to 0.878 | 14 / 12 |
| jaccard | 0.806 | 0.764 to 0.848 | 0.796 to 0.813 | 14 / 12 |
| n_unsorted_only | 4.110 | 2.916 to 5.304 | 4.160 to 4.710 | 14 / 12 |
| n_sorted_only | 3.120 | 1.898 to 4.342 | 2.420 to 3.000 | 14 / 12 |
| n_present_unsorted | 33.800 |  to  | 33.800 to 33.800 | 14 / 12 |
| n_present_sorted | 32.810 | 31.084 to 34.536 | 31.740 to 32.540 | 14 / 12 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 0.99 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.54 / 0.02 of draws sorted / unsorted), L6 IT_1 (sorted only; present in 0.95 / 0.44 of draws sorted / unsorted), Lamp5_1 (sorted only; present in 0.56 / 0.37 of draws sorted / unsorted), Vip_23 (not assessable; present in 0.17 / 0.55 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 45}

### Pool, frontal_10x_subclass

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 3.03669861713836, "placebo_aitchison": [3.412, 2.549, 5.326], "sorted_weighted_jaccard": 0.7808183172240295, "placebo_weighted_jaccard": [0.697, 0.809, 0.616]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.6429185306201151, "spearman": 0.46323529411764713, "median_abs_diff": 0.39409769068339867, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6"], "median_abs_gate_effect_paired": 0.1268983134583088, "median_abs_study_effect_own_unsorted": 0.42337317309105815, "median_abs_placebo": 0.45255124702785576, "pearson_unpaired_vs_paired": 0.9860785924930354}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.5882667647567991, "spearman": 0.44117647058823534, "median_abs_diff": 0.36047983995422267, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6"], "median_abs_gate_effect_paired": 0.1335073140661556, "median_abs_study_effect_own_unsorted": 0.42337317309105815, "median_abs_placebo": 0.45255124702785576, "pearson_unpaired_vs_paired": 0.9881247405141855}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| Sst Chodl | 0.6% | -1.76 (-2.54 to -0.98) | -1.03 | -0.77 to 1.40 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Chandelier | 1.1% | -1.54 (-2.02 to -1.06) | -0.00 | -0.45 to 0.22 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 1.3% | -1.27 (-1.68 to -0.86) | -0.90 | -0.50 to 0.38 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| L5 ET | 2.1% | -1.27 (-2.11 to -0.42) | -1.35 | -0.89 to 1.19 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Sncg | 2.2% | -1.08 (-1.64 to -0.53) | -0.62 | -1.23 to 1.09 | 0.75 | within the range |
| Sst | 7.0% | -0.88 (-1.29 to -0.47) | -0.52 | -1.41 to 1.31 | 0.75 | within the range |
| L5/6 NP | 5.3% | -0.66 (-1.18 to -0.15) | -0.80 | -1.06 to 1.48 | 0.75 | within the range |
| Vip | 7.0% | -0.60 (-0.90 to -0.29) | -0.25 | -0.41 to 0.25 | 0.25 | outside the range, within the margin |
| L6 IT Car3 | 2.4% | -0.48 (-0.82 to -0.14) | -0.75 | -0.18 to 0.11 | 0.25 | outside the range, within the margin |
| Lamp5 | 3.4% | -0.22 (-0.55 to 0.11) | 0.02 | -0.37 to 0.62 | 1.00 | within the range |
| L6 CT | 3.6% | -0.19 (-0.60 to 0.23) | -0.42 | -0.66 to 0.39 | 0.75 | within the range |
| Pvalb | 6.3% | -0.18 (-0.51 to 0.14) | -0.19 | -0.45 to 0.20 | 0.75 | within the range |
| L2/3 IT | 25.4% | 0.00 (-0.34 to 0.34) | 0.00 | -0.12 to 0.00 | 1.00 | within the range |
| Lamp5 Lhx6 | 1.2% | 0.05 (-0.30 to 0.41) | 0.13 | -0.40 to 0.18 | 1.00 | within the range |
| L4 IT | 13.3% | 0.29 (-0.27 to 0.85) | 0.15 | -2.59 to 1.47 | 1.00 | within the range |
| L6b | 3.3% | 0.38 (-0.14 to 0.89) | 0.24 | -1.31 to 0.91 | 0.75 | within the range |
| L6 IT | 5.8% | 0.64 (0.08 to 1.20) | 0.44 | -2.23 to 1.23 | 1.00 | within the range |
| L5 IT | 8.9% | 0.67 (0.05 to 1.30) | 0.58 | -2.48 to 1.30 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.986 | 0.926 |
| GSE243292 | GSE263468|unsorted | 0.996 | 0.986 |
| GSE243292 | GSE284141 | 0.971 | 0.968 |
| GSE243292 | GSE303823 | 0.894 | 0.892 |
| GSE263468|neun_sorted | GSE243292 | 0.939 | 0.926 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.944 | 0.93 |
| GSE263468|neun_sorted | GSE284141 | 0.921 | 0.916 |
| GSE263468|neun_sorted | GSE303823 | 0.852 | 0.851 |
| GSE263468|unsorted | GSE243292 | 0.99 | 0.986 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.985 | 0.93 |
| GSE263468|unsorted | GSE284141 | 0.966 | 0.966 |
| GSE263468|unsorted | GSE303823 | 0.888 | 0.886 |
| GSE284141 | GSE243292 | 0.997 | 0.968 |
| GSE284141 | GSE263468|neun_sorted | 0.994 | 0.916 |
| GSE284141 | GSE263468|unsorted | 0.999 | 0.966 |
| GSE284141 | GSE303823 | 0.919 | 0.917 |
| GSE303823 | GSE243292 | 0.998 | 0.892 |
| GSE303823 | GSE263468|neun_sorted | 0.999 | 0.851 |
| GSE303823 | GSE263468|unsorted | 0.998 | 0.886 |
| GSE303823 | GSE284141 | 0.998 | 0.917 |

### Pool, frontal_10x_class

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 2, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 0.2755862196369017, "placebo_aitchison": [0.538, 0.233, 0.305], "sorted_weighted_jaccard": 0.886490045762543, "placebo_weighted_jaccard": [0.806, 0.912, 0.885]}

Known answer: {}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| inhibitory_neuron | 30.0% | -0.39 (-0.51 to -0.27) | -0.03 | -0.76 to 0.43 | 0.75 | within the range |
| excitatory_neuron | 70.0% | 0.00 (-0.12 to 0.12) | 0.00 | 0.00 to 0.00 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE243292 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE243292 | GSE284141 | 1.0 | 1.0 |
| GSE243292 | GSE303823 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE243292 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE263468|unsorted | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE284141 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE303823 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE243292 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE263468|unsorted | GSE284141 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE303823 | 1.0 | 1.0 |
| GSE284141 | GSE243292 | 1.0 | 1.0 |
| GSE284141 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE284141 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE284141 | GSE303823 | 1.0 | 1.0 |
| GSE303823 | GSE243292 | 1.0 | 1.0 |
| GSE303823 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE303823 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE303823 | GSE284141 | 1.0 | 1.0 |

### Pool, frontal_10x_lowpath_subclass

Studies: {"controls": ["GSE284141", "GSE303823"], "K": 2, "donors": {"GSE243292": 2, "GSE263468|neun_sorted": 10, "GSE263468|unsorted": 7, "GSE284141": 4, "GSE303823": 4}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 2.4777495191128223, "placebo_aitchison": [2.095, 2.095], "sorted_weighted_jaccard": 0.8308540429272572, "placebo_weighted_jaccard": [0.782, 0.782]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.8486861374165227, "spearman": 0.8357843137254902, "median_abs_diff": 0.33733600970258004, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier"], "median_abs_gate_effect_paired": 0.1268983134583088, "median_abs_study_effect_own_unsorted": 0.42228908430862255, "median_abs_placebo": 0.5073610804723192, "pearson_unpaired_vs_paired": 0.9210365195043387}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.7861358178226399, "spearman": 0.8014705882352942, "median_abs_diff": 0.3391501427304848, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier"], "median_abs_gate_effect_paired": 0.1335073140661556, "median_abs_study_effect_own_unsorted": 0.42228908430862255, "median_abs_placebo": 0.5073610804723192, "pearson_unpaired_vs_paired": 0.9240261645575412}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| Chandelier | 1.2% | -1.11 (-1.71 to -0.50) | 0.48 | -0.17 to 0.70 | 0.33 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 0.9% | -0.68 (-1.30 to -0.06) | -0.31 | 0.26 to 0.27 | 0.33 | outside the range, within the margin |
| Sncg | 1.9% | -0.55 (-1.62 to 0.52) | -0.22 | 0.10 to 0.43 | 0.33 | outside the range, within the margin |
| Vip | 8.4% | -0.48 (-0.81 to -0.15) | -0.18 | -0.05 to 0.58 | 0.67 | outside the range, within the margin |
| Sst | 5.9% | -0.19 (-0.96 to 0.57) | 0.45 | -0.22 to 0.75 | 1.00 | within the range |
| L4 IT | 14.7% | -0.03 (-0.57 to 0.51) | -0.28 | -0.29 to 0.82 | 1.00 | within the range |
| Lamp5 | 3.6% | -0.01 (-0.38 to 0.35) | 0.24 | -0.15 to 0.68 | 1.00 | within the range |
| L2/3 IT | 33.4% | 0.00 (-0.43 to 0.43) | 0.00 | 0.00 to 0.53 | 1.00 | within the range |
| Sst Chodl | 0.1% | 0.01 (-0.75 to 0.78) | 0.79 | 0.17 to 0.36 | 1.00 | outside the range, within the margin |
| Pvalb | 6.4% | 0.27 (-0.02 to 0.56) | 0.42 | -0.02 to 0.55 | 0.67 | within the range |
| Lamp5 Lhx6 | 1.2% | 0.31 (-0.03 to 0.65) | 0.42 | 0.01 to 0.52 | 0.67 | within the range |
| L5 IT | 9.5% | 0.36 (0.02 to 0.70) | 0.30 | 0.00 to 0.53 | 0.67 | within the range |
| L5 ET | 0.3% | 0.51 (-0.90 to 1.92) | 0.91 | -1.04 to 1.57 | 1.00 | within the range |
| L6 IT Car3 | 1.5% | 0.58 (-0.07 to 1.23) | 0.27 | -0.42 to 0.95 | 0.67 | within the range |
| L6 IT | 4.9% | 0.74 (0.14 to 1.34) | 0.58 | -0.50 to 1.03 | 0.67 | within the range |
| L6b | 2.8% | 0.77 (-0.21 to 1.76) | 0.59 | -0.61 to 1.15 | 0.67 | within the range |
| L5/6 NP | 1.3% | 1.02 (0.34 to 1.70) | 0.80 | -0.97 to 1.50 | 0.67 | within the range |
| L6 CT | 2.0% | 1.09 (0.28 to 1.90) | 1.02 | -0.49 to 1.03 | 0.33 | higher: outside the range of the unsorted studies and beyond the margin |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE263468|neun_sorted | GSE263468|unsorted | 0.926 | 0.923 |
| GSE263468|neun_sorted | GSE284141 | 0.942 | 0.908 |
| GSE263468|neun_sorted | GSE303823 | 0.985 | 0.641 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.997 | 0.923 |
| GSE263468|unsorted | GSE284141 | 0.993 | 0.937 |
| GSE263468|unsorted | GSE303823 | 0.995 | 0.606 |
| GSE284141 | GSE263468|neun_sorted | 0.963 | 0.908 |
| GSE284141 | GSE263468|unsorted | 0.943 | 0.937 |
| GSE284141 | GSE303823 | 0.972 | 0.615 |
| GSE303823 | GSE263468|neun_sorted | 0.648 | 0.641 |
| GSE303823 | GSE263468|unsorted | 0.608 | 0.606 |
| GSE303823 | GSE284141 | 0.626 | 0.615 |

### Pool, any_region_10x_subclass

Studies: {"controls": ["GSE243292", "GSE284141", "GSE287652", "GSE303823"], "K": 4, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 25, "GSE263468|unsorted": 23, "GSE284141": 16, "GSE287652": 9, "GSE303823": 16}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 3.599111603370204, "placebo_aitchison": [3.43, 2.687, 2.501, 4.455], "sorted_weighted_jaccard": 0.7396492478230484, "placebo_weighted_jaccard": [0.715, 0.779, 0.709, 0.65]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.5991392473836897, "spearman": 0.5171568627450981, "median_abs_diff": 0.5079917051232681, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg"], "median_abs_gate_effect_paired": 0.1268983134583088, "median_abs_study_effect_own_unsorted": 0.4835742251672519, "median_abs_placebo": 0.4768056046907873, "pearson_unpaired_vs_paired": 0.9924205299499266}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.5262255467676293, "spearman": 0.45833333333333337, "median_abs_diff": 0.5374076791789109, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg"], "median_abs_gate_effect_paired": 0.1335073140661556, "median_abs_study_effect_own_unsorted": 0.4835742251672519, "median_abs_placebo": 0.4768056046907873, "pearson_unpaired_vs_paired": 0.9731791791946487}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| Sst Chodl | 0.6% | -1.96 (-2.57 to -1.34) | -1.50 | -0.86 to 1.23 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 1.6% | -1.89 (-2.33 to -1.44) | -1.48 | -0.64 to 0.98 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| L5 ET | 2.2% | -1.85 (-2.56 to -1.14) | -2.00 | -1.18 to 1.07 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Chandelier | 1.0% | -1.66 (-2.11 to -1.22) | -0.21 | -0.41 to 0.37 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sncg | 2.6% | -1.65 (-2.15 to -1.14) | -1.11 | -1.28 to 0.95 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sst | 6.6% | -0.94 (-1.28 to -0.61) | -0.61 | -1.08 to 1.34 | 0.60 | within the range |
| Vip | 7.8% | -0.92 (-1.19 to -0.64) | -0.48 | -0.42 to 0.54 | 0.20 | outside the range, within the margin |
| L5/6 NP | 4.6% | -0.79 (-1.21 to -0.37) | -1.04 | -0.87 to 1.54 | 0.60 | within the range |
| Lamp5 | 3.6% | -0.48 (-0.81 to -0.15) | -0.36 | -0.28 to 0.44 | 0.20 | outside the range, within the margin |
| L6 CT | 4.0% | -0.43 (-0.80 to -0.06) | -0.66 | -0.87 to 0.75 | 0.60 | within the range |
| L6 IT Car3 | 2.2% | -0.33 (-0.68 to 0.03) | -0.60 | -0.85 to 0.51 | 0.80 | within the range |
| Lamp5 Lhx6 | 1.3% | -0.23 (-0.54 to 0.07) | -0.25 | -0.43 to 0.59 | 0.60 | within the range |
| Pvalb | 6.1% | -0.17 (-0.46 to 0.11) | -0.19 | -0.24 to 0.39 | 0.80 | within the range |
| L6b | 3.4% | -0.04 (-0.46 to 0.39) | -0.23 | -1.22 to 0.75 | 0.80 | within the range |
| L2/3 IT | 27.2% | 0.00 (-0.34 to 0.34) | 0.00 | -0.27 to 0.39 | 1.00 | within the range |
| L4 IT | 11.8% | 0.58 (0.09 to 1.07) | 0.49 | -1.98 to 1.64 | 1.00 | within the range |
| L5 IT | 8.4% | 0.58 (0.08 to 1.08) | 0.46 | -2.07 to 1.28 | 0.80 | within the range |
| L6 IT | 5.0% | 0.65 (0.19 to 1.10) | 0.37 | -1.62 to 1.46 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.997 | 0.93 |
| GSE243292 | GSE263468|unsorted | 0.998 | 0.984 |
| GSE243292 | GSE284141 | 0.971 | 0.969 |
| GSE243292 | GSE287652 | 0.941 | 0.857 |
| GSE243292 | GSE303823 | 0.894 | 0.893 |
| GSE263468|neun_sorted | GSE243292 | 0.933 | 0.93 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.94 | 0.934 |
| GSE263468|neun_sorted | GSE284141 | 0.907 | 0.904 |
| GSE263468|neun_sorted | GSE287652 | 0.913 | 0.863 |
| GSE263468|neun_sorted | GSE303823 | 0.837 | 0.836 |
| GSE263468|unsorted | GSE243292 | 0.986 | 0.984 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.992 | 0.934 |
| GSE263468|unsorted | GSE284141 | 0.96 | 0.96 |
| GSE263468|unsorted | GSE287652 | 0.928 | 0.845 |
| GSE263468|unsorted | GSE303823 | 0.883 | 0.882 |
| GSE284141 | GSE243292 | 0.999 | 0.969 |
| GSE284141 | GSE263468|neun_sorted | 0.997 | 0.904 |
| GSE284141 | GSE263468|unsorted | 1.0 | 0.96 |
| GSE284141 | GSE287652 | 0.972 | 0.885 |
| GSE284141 | GSE303823 | 0.92 | 0.92 |
| GSE287652 | GSE243292 | 0.905 | 0.857 |
| GSE287652 | GSE263468|neun_sorted | 0.94 | 0.863 |
| GSE287652 | GSE263468|unsorted | 0.904 | 0.845 |
| GSE287652 | GSE284141 | 0.908 | 0.885 |
| GSE287652 | GSE303823 | 0.86 | 0.86 |
| GSE303823 | GSE243292 | 0.999 | 0.893 |
| GSE303823 | GSE263468|neun_sorted | 0.999 | 0.836 |
| GSE303823 | GSE263468|unsorted | 0.999 | 0.882 |
| GSE303823 | GSE284141 | 0.999 | 0.92 |
| GSE303823 | GSE287652 | 1.0 | 0.86 |

### Pool, frontal_10x_supertype

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 87, "subtypes_left_out": ["L6 CT_4", "L6 IT Car3_2", "L6b_3", "Lamp5_4", "Lamp5_5", "Lamp5_6", "Pax6_3", "Pvalb_8", "Sncg_1", "Sncg_5", "Sncg_6", "Sst Chodl_1", "Sst Chodl_2", "Sst_11", "Sst_20", "Sst_22", "Sst_23", "Sst_25", "Sst_9", "Vip_14", "Vip_5", "Vip_6"], "note": null}

Whole composition: {"sorted_aitchison": 7.241481446648548, "placebo_aitchison": [6.879, 6.619, 10.881], "sorted_weighted_jaccard": 0.6955446647203444, "placebo_weighted_jaccard": [0.663, 0.699, 0.508]}

Known answer: {"10x": {"n_subtypes": 71, "pearson": 0.46908774267388137, "spearman": 0.392823608316566, "median_abs_diff": 0.408025429031288, "paired_depleted": ["Chandelier_1"], "pool_lower_beyond_margin": ["Chandelier_1", "Chandelier_2", "L2/3 IT_7", "Lamp5_1", "Sncg_8", "Sst_5", "Vip_1", "Vip_21"], "median_abs_gate_effect_paired": 0.1909777756772647, "median_abs_study_effect_own_unsorted": 0.43560385970548476, "median_abs_placebo": 0.6361792735613845, "pearson_unpaired_vs_paired": 0.9125889539258117}, "10x_frontal": {"n_subtypes": 71, "pearson": 0.47576590601878327, "spearman": 0.42997987927565395, "median_abs_diff": 0.4527353335776559, "paired_depleted": ["Chandelier_1"], "pool_lower_beyond_margin": ["Chandelier_1", "Chandelier_2", "L2/3 IT_7", "Lamp5_1", "Sncg_8", "Vip_1", "Vip_21"], "median_abs_gate_effect_paired": 0.1801040278118715, "median_abs_study_effect_own_unsorted": 0.43560385970548476, "median_abs_placebo": 0.6361792735613845, "pearson_unpaired_vs_paired": 0.9669043675470232}}

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.887 | 0.786 |
| GSE243292 | GSE263468|unsorted | 0.863 | 0.787 |
| GSE243292 | GSE284141 | 0.782 | 0.709 |
| GSE243292 | GSE303823 | 0.651 | 0.575 |
| GSE263468|neun_sorted | GSE243292 | 0.874 | 0.786 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.853 | 0.78 |
| GSE263468|neun_sorted | GSE284141 | 0.753 | 0.674 |
| GSE263468|neun_sorted | GSE303823 | 0.636 | 0.559 |
| GSE263468|unsorted | GSE243292 | 0.9 | 0.787 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.902 | 0.78 |
| GSE263468|unsorted | GSE284141 | 0.831 | 0.761 |
| GSE263468|unsorted | GSE303823 | 0.629 | 0.529 |
| GSE284141 | GSE243292 | 0.884 | 0.709 |
| GSE284141 | GSE263468|neun_sorted | 0.863 | 0.674 |
| GSE284141 | GSE263468|unsorted | 0.901 | 0.761 |
| GSE284141 | GSE303823 | 0.637 | 0.51 |
| GSE303823 | GSE243292 | 0.83 | 0.575 |
| GSE303823 | GSE263468|neun_sorted | 0.822 | 0.559 |
| GSE303823 | GSE263468|unsorted | 0.769 | 0.529 |
| GSE303823 | GSE284141 | 0.719 | 0.51 |


## Source cus, QC g300_p50

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.58% / 9.19% | 36.7 | 22.4 to 60.0 | 22.4 to 60.0 | True |
| 10x | endothelial | 21 | 26 | 0.02% / 0.05% | 3.4 | 1.9 to 5.9 | 1.9 to 5.9 | False |
| 10x | fibroblast | 21 | 26 | 0.01% / 0.03% | 3.5 | 2.1 to 5.7 | 2.1 to 5.7 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.01% | 2.8 | 2.1 to 3.9 | 2.1 to 3.9 | False |
| 10x | microglia | 21 | 26 | 0.13% / 3.54% | 54.3 | 28.1 to 105.0 | 28.1 to 105.0 | True |
| 10x | mural | 21 | 26 | 0.01% / 0.04% | 3.6 | 2.2 to 5.8 | 2.2 to 5.8 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.50% / 27.93% | 155.7 | 109.5 to 221.4 | 109.5 to 221.4 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.11% / 3.92% | 62.3 | 48.6 to 79.9 | 48.6 to 79.9 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.01% | 3.1 | 2.4 to 4.0 | 2.4 to 4.0 | False |
| dropseq | astrocyte | 32 | 54 | 0.71% / 8.27% | 14.5 | 10.8 to 19.6 | 10.8 to 19.6 | True |
| dropseq | endothelial | 32 | 54 | 0.13% / 0.13% | 1.7 | 1.1 to 2.5 | 1.1 to 2.5 | False |
| dropseq | fibroblast | 32 | 54 | 0.13% / 0.17% | 1.7 | 1.3 to 2.2 | 1.3 to 2.2 | False |
| dropseq | lymphoid | 32 | 54 | 0.05% / 0.06% | 1.7 | 1.3 to 2.3 | 1.3 to 2.3 | False |
| dropseq | microglia | 32 | 54 | 0.05% / 1.40% | 18.7 | 12.6 to 27.8 | 12.6 to 27.8 | True |
| dropseq | mural | 32 | 54 | 0.22% / 0.29% | 1.6 | 1.2 to 2.2 | 1.2 to 2.2 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.43% / 12.13% | 26.1 | 16.8 to 40.5 | 16.8 to 40.5 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.53% / 2.96% | 7.6 | 5.9 to 9.8 | 5.9 to 9.8 | False |
| dropseq | other_myeloid | 32 | 54 | 0.02% / 0.03% | 2.4 | 1.9 to 3.0 | 1.9 to 3.0 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.66% / 10.28% | 41.5 | 20.1 to 85.6 | 20.1 to 85.6 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.02% / 0.05% | 4.3 | 2.2 to 8.4 | 2.2 to 8.4 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.01% / 0.04% | 5.4 | 2.8 to 10.2 | 2.8 to 10.2 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.01% | 3.4 | 2.3 to 5.0 | 2.3 to 5.0 | False |
| 10x_frontal | microglia | 15 | 15 | 0.13% / 3.95% | 64.4 | 26.1 to 158.7 | 26.1 to 158.7 | True |
| 10x_frontal | mural | 15 | 15 | 0.01% / 0.05% | 4.8 | 2.5 to 9.4 | 2.5 to 9.4 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.58% / 31.10% | 169.9 | 105.5 to 273.6 | 105.5 to 273.6 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.13% / 4.11% | 66.9 | 50.3 to 89.0 | 50.3 to 89.0 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.01% | 3.3 | 2.4 to 4.6 | 2.4 to 4.6 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 36.7, "microglia": 54.3, "oligodendrocyte": 155.7, "oligodendrocyte_precursor": 62.3}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 14.5, "microglia": 18.7, "oligodendrocyte": 26.1, "oligodendrocyte_precursor": 7.6}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 41.5, "microglia": 64.4, "oligodendrocyte": 169.9, "oligodendrocyte_precursor": 66.9}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 17 of 18; verdicts {'captured': 16, 'depleted': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.1% | 599 / 624 | 0.34 | -1.56 | 0.26 to 0.44 | 0.25 to 0.46 | depleted | 0.000 | 0.30 | 6/16 |
| Sncg | 1.2% | 1,308 / 657 | 0.68 | -0.56 | 0.53 to 0.88 | 0.50 to 0.92 | captured | 0.020 | 0.61 | 8/16 |
| Pax6 | 0.6% | 669 / 342 | 0.71 | -0.50 | 0.56 to 0.89 | 0.54 to 0.92 | captured | 0.020 | 0.63 | 5/16 |
| Vip | 6.6% | 6,519 / 3,486 | 0.71 | -0.49 | 0.63 to 0.81 | 0.60 to 0.84 | captured | 0.000 | 0.63 | 2/16 |
| Sst | 5.0% | 5,121 / 3,012 | 0.76 | -0.40 | 0.66 to 0.87 | 0.64 to 0.89 | captured | 0.002 | 0.67 | 1/16 |
| Lamp5 | 3.0% | 3,524 / 1,649 | 0.91 | -0.14 | 0.82 to 1.00 | 0.82 to 1.01 | captured | 0.119 | 0.81 | 0/16 |
| Pvalb | 7.2% | 9,152 / 4,253 | 0.95 | -0.07 | 0.88 to 1.02 | 0.87 to 1.03 | captured | 0.239 | 0.85 | 0/16 |
| L6b | 3.1% | 3,976 / 1,683 | 0.98 | -0.03 | 0.91 to 1.06 | 0.90 to 1.07 | captured | 0.755 | 0.87 | 0/16 |
| Lamp5 Lhx6 | 1.3% | 1,621 / 714 | 0.99 | -0.01 | 0.88 to 1.12 | 0.89 to 1.11 | captured | 0.988 | 0.89 | 0/16 |
| L2/3 IT | 34.1% | 42,554 / 18,925 | 1.00 | 0.00 | 0.94 to 1.07 |  | captured | 1.000 | 0.89 | 0/16 |
| L5 IT | 10.1% | 13,482 / 5,825 | 1.02 | 0.02 | 0.95 to 1.08 | 0.96 to 1.07 | captured | 0.755 | 0.90 | 0/16 |
| L5 ET | 0.3% | 495 / 195 | 1.04 | 0.05 | 0.73 to 1.46 | 0.73 to 1.47 | captured | 0.949 | 0.92 | 0/16 |
| L4 IT | 14.2% | 17,542 / 7,695 | 1.05 | 0.07 | 0.97 to 1.14 | 1.00 to 1.11 | captured | 0.293 | 0.94 | 0/16 |
| L6 CT | 3.0% | 4,116 / 1,690 | 1.08 | 0.10 | 0.97 to 1.19 | 0.98 to 1.18 | captured | 0.239 | 0.96 | 0/16 |
| L6 IT | 5.6% | 7,985 / 3,151 | 1.09 | 0.13 | 1.01 to 1.18 | 1.01 to 1.18 | captured | 0.078 | 0.97 | 0/16 |
| L6 IT Car3 | 1.7% | 2,327 / 955 | 1.12 | 0.16 | 0.97 to 1.29 | 0.97 to 1.29 | captured | 0.237 | 0.99 | 0/16 |
| L5/6 NP | 1.6% | 2,350 / 930 | 1.12 | 0.17 | 0.97 to 1.30 | 0.99 to 1.28 | captured | 0.237 | 1.00 | 0/16 |
| Sst Chodl |  | 170 / 83 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.928 | 0.892 to 0.965 | 0.913 to 0.928 | 20 / 18 |
| jaccard | 0.913 | 0.882 to 0.944 | 0.901 to 0.915 | 20 / 18 |
| n_unsorted_only | 1.130 | 0.545 to 1.715 | 1.130 to 1.370 | 20 / 18 |
| n_sorted_only | 0.260 | 0.032 to 0.488 | 0.180 to 0.260 | 20 / 18 |
| n_present_unsorted | 15.700 |  to  | 15.700 to 15.700 | 20 / 18 |
| n_present_sorted | 14.830 | 14.091 to 15.569 | 14.550 to 14.830 | 20 / 18 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.23 / 1.00 of draws sorted / unsorted)

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| Chandelier | -1.33 (-1.78 to -0.87) | -1.18 (-2.37 to -0.00) | -2.06 (-2.68 to -1.44) | -0.67 (-1.38 to 0.03) | 0.380 |
| L2/3 IT | 0.00 (-0.13 to 0.13) | 0.00 (-0.15 to 0.15) | 0.00 (-0.24 to 0.24) | 0.06 (-0.19 to 0.31) | 0.752 |
| L4 IT | 0.05 (-0.09 to 0.20) | -0.01 (-0.22 to 0.21) | 0.14 (-0.09 to 0.37) | 0.15 (-0.10 to 0.40) | 0.421 |
| L5 ET | -0.44 (-1.85 to 0.97) | 0.08 (-0.89 to 1.05) | 0.45 (-0.04 to 0.95) | 0.95 (-0.48 to 2.38) | 0.421 |
| L5 IT | -0.06 (-0.14 to 0.01) | -0.01 (-0.22 to 0.19) | 0.12 (-0.00 to 0.25) | 0.24 (0.11 to 0.38) | 0.036 |
| L5/6 NP | 0.19 (-0.02 to 0.40) | 0.12 (-0.10 to 0.34) | 0.19 (-0.42 to 0.80) | 0.06 (-0.56 to 0.68) | 0.907 |
| L6 CT | 0.06 (-0.14 to 0.27) | 0.09 (-0.39 to 0.57) | 0.15 (-0.08 to 0.39) | 0.15 (-0.13 to 0.43) | 0.458 |
| L6 IT | 0.03 (-0.20 to 0.25) | 0.20 (-0.04 to 0.44) | 0.15 (-0.05 to 0.36) | 0.18 (-0.09 to 0.45) | 0.421 |
| L6 IT Car3 | 0.06 (-0.03 to 0.15) | 0.19 (-0.43 to 0.81) | 0.22 (-0.24 to 0.68) | 0.22 (-0.24 to 0.68) | 0.458 |
| L6b | 0.03 (-0.16 to 0.22) | -0.11 (-0.37 to 0.14) | -0.01 (-0.18 to 0.16) | 0.02 (-0.21 to 0.25) | 0.907 |
| Lamp5 | -0.29 (-0.51 to -0.07) | 0.01 (-0.19 to 0.22) | -0.12 (-0.46 to 0.22) | 0.22 (-0.15 to 0.59) | 0.421 |
| Lamp5 Lhx6 | 0.06 (-0.29 to 0.42) | -0.13 (-0.37 to 0.10) | 0.02 (-0.33 to 0.38) | 0.02 (-0.43 to 0.46) | 0.936 |
| Pax6 | -0.31 (-0.87 to 0.24) | 0.00 (-0.37 to 0.37) | -1.04 (-1.77 to -0.31) | -0.67 (-1.50 to 0.16) | 0.421 |
| Pvalb | -0.13 (-0.29 to 0.03) | 0.03 (-0.06 to 0.12) | -0.10 (-0.38 to 0.18) | 0.09 (-0.21 to 0.39) | 0.733 |
| Sncg | -0.29 (-0.58 to -0.00) | -0.17 (-0.55 to 0.20) | -1.07 (-2.05 to -0.10) | -0.73 (-1.71 to 0.26) | 0.421 |
| Sst | -0.52 (-0.91 to -0.13) | -0.19 (-0.64 to 0.26) | -0.46 (-0.84 to -0.08) | 0.12 (-0.38 to 0.61) | 0.752 |
| Vip | -0.37 (-0.67 to -0.07) | -0.17 (-0.38 to 0.04) | -0.83 (-1.22 to -0.45) | -0.41 (-0.85 to 0.03) | 0.380 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| Chandelier | 17 | 0.997 / 0.997 | -0.000 (-0.003 to 0.002) | 0.000 / 0.000 |
| L2/3 IT | 21 | 0.984 / 0.983 | 0.001 (-0.002 to 0.004) | 0.000 / 0.000 |
| L4 IT | 21 | 0.963 / 0.963 | 0.000 (-0.005 to 0.005) | 0.000 / 0.000 |
| L5 ET | 13 | 0.966 / 0.955 | 0.011 (-0.018 to 0.041) | 0.000 / 0.000 |
| L5 IT | 21 | 0.974 / 0.977 | -0.003 (-0.007 to 0.002) | 0.000 / 0.000 |
| L5/6 NP | 20 | 0.992 / 0.992 | -0.001 (-0.007 to 0.006) | 0.000 / 0.000 |
| L6 CT | 21 | 0.985 / 0.989 | -0.003 (-0.011 to 0.004) | 0.000 / 0.000 |
| L6 IT | 21 | 0.980 / 0.977 | 0.003 (-0.003 to 0.010) | 0.000 / 0.000 |
| L6 IT Car3 | 21 | 0.976 / 0.969 | 0.008 (-0.006 to 0.021) | 0.000 / 0.000 |
| L6b | 21 | 0.988 / 0.986 | 0.002 (-0.007 to 0.012) | 0.000 / 0.000 |
| Lamp5 | 21 | 0.995 / 0.995 | -0.000 (-0.002 to 0.002) | 0.000 / 0.000 |
| Lamp5 Lhx6 | 21 | 0.994 / 0.994 | -0.000 (-0.005 to 0.004) | 0.000 / 0.000 |
| Pax6 | 17 | 0.974 / 0.966 | 0.007 (-0.010 to 0.024) | 0.000 / 0.000 |
| Pvalb | 21 | 0.996 / 0.996 | -0.000 (-0.002 to 0.002) | 0.000 / 0.000 |
| Sncg | 19 | 0.962 / 0.974 | -0.012 (-0.032 to 0.007) | 0.000 / 0.000 |
| Sst | 21 | 0.991 / 0.991 | -0.000 (-0.004 to 0.004) | 0.000 / 0.000 |
| Sst Chodl | 9 | 0.958 / 0.956 | 0.001 (-0.063 to 0.065) | 0.000 / 0.000 |
| Vip | 21 | 0.994 / 0.995 | -0.001 (-0.003 to 0.001) | 0.000 / 0.000 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 18 of 18; verdicts {'captured': 17, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.0% | 424 / 314 | 0.59 | -0.77 | 0.48 to 0.72 | 0.46 to 0.75 | inconclusive | 0.000 | 0.53 | 5/17 |
| Pax6 | 0.9% | 486 / 278 | 0.72 | -0.48 | 0.59 to 0.88 | 0.59 to 0.87 | captured | 0.008 | 0.64 | 1/17 |
| Vip | 5.5% | 3,224 / 1,778 | 0.76 | -0.39 | 0.68 to 0.86 | 0.67 to 0.87 | captured | 0.000 | 0.68 | 0/17 |
| Sst | 5.7% | 3,529 / 1,838 | 0.84 | -0.26 | 0.78 to 0.90 | 0.75 to 0.93 | captured | 0.000 | 0.75 | 0/17 |
| Lamp5 | 2.7% | 1,843 / 854 | 0.87 | -0.21 | 0.76 to 0.99 | 0.75 to 1.00 | captured | 0.128 | 0.78 | 0/17 |
| Sst Chodl | 0.5% | 305 / 165 | 0.90 | -0.15 | 0.72 to 1.14 | 0.70 to 1.17 | captured | 0.573 | 0.81 | 0/17 |
| Sncg | 2.0% | 1,346 / 641 | 0.91 | -0.14 | 0.80 to 1.02 | 0.79 to 1.04 | captured | 0.213 | 0.81 | 0/17 |
| Lamp5 Lhx6 | 1.1% | 813 / 381 | 0.96 | -0.06 | 0.80 to 1.15 | 0.77 to 1.21 | captured | 0.857 | 0.86 | 0/17 |
| L6 IT | 5.0% | 3,648 / 1,527 | 0.97 | -0.04 | 0.82 to 1.16 | 0.82 to 1.16 | captured | 0.901 | 0.87 | 0/17 |
| Pvalb | 7.3% | 5,485 / 2,413 | 0.99 | -0.02 | 0.93 to 1.05 | 0.90 to 1.08 | captured | 0.857 | 0.88 | 0/17 |
| L6b | 3.7% | 2,680 / 1,199 | 1.00 | -0.00 | 0.89 to 1.12 | 0.86 to 1.15 | captured | 1.000 | 0.89 | 0/17 |
| L2/3 IT | 30.0% | 22,822 / 10,051 | 1.00 | 0.00 | 0.93 to 1.07 |  | captured | 1.000 | 0.89 | 0/17 |
| L5 ET | 1.2% | 983 / 465 | 1.00 | 0.00 | 0.84 to 1.20 | 0.81 to 1.24 | captured | 1.000 | 0.90 | 0/17 |
| L4 IT | 15.0% | 11,292 / 4,993 | 1.04 | 0.06 | 0.97 to 1.12 | 0.96 to 1.13 | captured | 0.497 | 0.93 | 0/17 |
| L5/6 NP | 2.2% | 1,820 / 752 | 1.06 | 0.09 | 0.93 to 1.22 | 0.92 to 1.23 | captured | 0.573 | 0.95 | 0/17 |
| L5 IT | 9.5% | 7,436 / 2,834 | 1.10 | 0.14 | 1.00 to 1.21 | 1.00 to 1.21 | captured | 0.130 | 0.99 | 0/17 |
| L6 IT Car3 | 2.4% | 2,059 / 795 | 1.11 | 0.15 | 0.98 to 1.26 | 0.97 to 1.28 | captured | 0.202 | 1.00 | 0/17 |
| L6 CT | 4.3% | 3,465 / 1,464 | 1.12 | 0.16 | 0.99 to 1.26 | 0.98 to 1.28 | captured | 0.197 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.06220045325494536, 'max_abs_log2': 0.3098075840803114, 'n_interval_excludes_0': 0, 'n_subtypes': 18, 'median_sd_donor_null': 0.6946068633737695, 'median_sd_donor_paired': 0.49704527521978803}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.979 | 0.961 to 0.998 | 0.972 to 0.979 | 32 / 30 |
| jaccard | 0.947 | 0.937 to 0.957 | 0.944 to 0.948 | 32 / 30 |
| n_unsorted_only | 0.270 | 0.038 to 0.502 | 0.270 to 0.360 | 32 / 30 |
| n_sorted_only | 0.420 | 0.216 to 0.624 | 0.340 to 0.420 | 32 / 30 |
| n_present_unsorted | 12.360 |  to  | 12.360 to 12.360 | 32 / 30 |
| n_present_sorted | 12.510 | 12.094 to 12.926 | 12.340 to 12.510 | 32 / 30 |

Subtypes on one side only: Sncg (sorted only; present in 0.52 / 0.46 of draws sorted / unsorted)

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 17 of 18; verdicts {'captured': 16, 'depleted': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.4% | 460 / 484 | 0.34 | -1.55 | 0.26 to 0.45 | 0.25 to 0.46 | depleted | 0.000 | 0.30 | 6/16 |
| Sncg | 1.3% | 1,034 / 488 | 0.75 | -0.41 | 0.57 to 0.99 | 0.55 to 1.03 | captured | 0.110 | 0.66 | 4/16 |
| Sst | 5.4% | 3,583 / 2,002 | 0.79 | -0.34 | 0.67 to 0.93 | 0.64 to 0.97 | captured | 0.048 | 0.69 | 1/16 |
| Vip | 6.9% | 4,799 / 2,366 | 0.82 | -0.28 | 0.77 to 0.88 | 0.75 to 0.90 | captured | 0.000 | 0.72 | 1/16 |
| Pax6 | 0.8% | 541 / 270 | 0.82 | -0.28 | 0.69 to 0.98 | 0.68 to 0.99 | captured | 0.091 | 0.73 | 1/16 |
| Lamp5 | 3.6% | 2,652 / 1,231 | 0.89 | -0.17 | 0.79 to 1.01 | 0.77 to 1.03 | captured | 0.131 | 0.78 | 1/16 |
| Pvalb | 7.6% | 6,491 / 2,894 | 0.96 | -0.06 | 0.90 to 1.02 | 0.86 to 1.07 | captured | 0.246 | 0.84 | 0/16 |
| Lamp5 Lhx6 | 1.4% | 1,206 / 506 | 0.99 | -0.02 | 0.88 to 1.11 | 0.86 to 1.13 | captured | 0.930 | 0.87 | 0/16 |
| L2/3 IT | 30.8% | 26,903 / 11,187 | 1.00 | 0.00 | 0.93 to 1.07 |  | captured | 1.000 | 0.88 | 0/16 |
| L6b | 3.8% | 3,304 / 1,365 | 1.00 | 0.00 | 0.91 to 1.09 | 0.91 to 1.10 | captured | 1.000 | 0.88 | 0/16 |
| L5 IT | 10.8% | 9,508 / 3,990 | 1.02 | 0.03 | 0.96 to 1.09 | 0.95 to 1.10 | captured | 0.588 | 0.90 | 0/16 |
| L5/6 NP | 1.9% | 1,755 / 676 | 1.06 | 0.09 | 0.93 to 1.21 | 0.95 to 1.18 | captured | 0.461 | 0.94 | 0/16 |
| L6 IT | 6.6% | 6,139 / 2,340 | 1.08 | 0.11 | 0.99 to 1.17 | 0.99 to 1.17 | captured | 0.140 | 0.95 | 0/16 |
| L5 ET | 0.4% | 432 / 158 | 1.08 | 0.11 | 0.68 to 1.72 | 0.67 to 1.73 | captured | 0.879 | 0.95 | 0/16 |
| L4 IT | 12.0% | 10,758 / 4,212 | 1.09 | 0.12 | 1.02 to 1.16 | 1.03 to 1.15 | captured | 0.065 | 0.96 | 0/16 |
| L6 CT | 3.2% | 2,915 / 1,124 | 1.10 | 0.14 | 1.00 to 1.22 | 1.01 to 1.21 | captured | 0.125 | 0.97 | 0/16 |
| L6 IT Car3 | 1.7% | 1,581 / 589 | 1.13 | 0.18 | 1.01 to 1.27 | 0.99 to 1.30 | captured | 0.091 | 1.00 | 0/16 |
| Sst Chodl |  | 133 / 64 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.936 | 0.887 to 0.985 | 0.914 to 0.936 | 14 / 12 |
| jaccard | 0.918 | 0.866 to 0.970 | 0.899 to 0.925 | 14 / 12 |
| n_unsorted_only | 1.010 | 0.224 to 1.796 | 1.010 to 1.370 | 14 / 12 |
| n_sorted_only | 0.320 | 0.000 to 0.757 | 0.140 to 0.320 | 14 / 12 |
| n_present_unsorted | 15.790 |  to  | 15.790 to 15.790 | 14 / 12 |
| n_present_sorted | 15.100 | 14.160 to 16.040 | 14.690 to 15.100 | 14 / 12 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.23 / 1.00 of draws sorted / unsorted)

10x against Drop-seq at subclass: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 17}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.1% | 28,683 / 14,820 | 0.79 | -0.34 | 0.76 to 0.82 | 0.72 to 0.86 | captured | 0.000 | 0.79 | 0/1 |
| excitatory_neuron | 73.9% | 94,827 / 41,049 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.6% | 17,455 / 8,662 | 0.84 | -0.25 | 0.81 to 0.87 | 0.78 to 0.90 | captured | 0.000 | 0.84 | 0/1 |
| excitatory_neuron | 73.4% | 56,205 / 24,080 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.02496430278406262, 'max_abs_log2': 0.04992860556812524, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.2011881053077802, 'median_sd_donor_paired': 0.1474133613190307}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.6% | 20,899 / 10,305 | 0.81 | -0.30 | 0.77 to 0.85 | 0.74 to 0.89 | captured | 0.000 | 0.81 | 0/1 |
| excitatory_neuron | 71.4% | 63,295 / 25,641 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 75 of 109; verdicts {'captured': 58, 'not assessable': 34, 'inconclusive': 13, 'inconclusive (estimators disagree)': 3, 'depleted': 1}

Verdicts: {'captured': 58, 'not assessable': 34, 'inconclusive': 13, 'inconclusive (estimators disagree)': 3, 'depleted': 1}. Depleted: Chandelier_1 (0.24)

Verdicts that change under the other references: {'verdict_median': 18, 'verdict_wmean_capture': 5, 'verdict_gmean': 11}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.860 | 0.830 to 0.890 | 0.847 to 0.860 | 20 / 18 |
| jaccard | 0.802 | 0.773 to 0.831 | 0.795 to 0.807 | 20 / 18 |
| n_unsorted_only | 5.200 | 4.090 to 6.310 | 5.210 to 5.680 | 20 / 18 |
| n_sorted_only | 2.660 | 1.396 to 3.924 | 2.020 to 2.640 | 20 / 18 |
| n_present_unsorted | 36.810 |  to  | 36.810 to 36.810 | 20 / 18 |
| n_present_sorted | 34.270 | 32.250 to 36.290 | 33.310 to 34.220 | 20 / 18 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.51 / 0.02 of draws sorted / unsorted), Vip_13 (not assessable; present in 0.09 / 0.88 of draws sorted / unsorted), Vip_4 (not assessable; present in 0.07 / 0.97 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 48 of 109; verdicts {'not assessable': 61, 'captured': 42, 'inconclusive': 3, 'inconclusive (estimators disagree)': 3}

Verdicts: {'not assessable': 61, 'captured': 42, 'inconclusive': 3, 'inconclusive (estimators disagree)': 3}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 3, 'verdict_gmean': 5}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 18, 'donors': 15, 'median_abs_log2': 0.1522367606560146, 'max_abs_log2': 0.8982437444217446, 'n_interval_excludes_0': 2, 'n_subtypes': 48, 'median_sd_donor_null': 1.0384591678398911, 'median_sd_donor_paired': 0.7555360067035422}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.979 | 0.946 to 1.000 | 0.965 to 0.979 | 32 / 30 |
| jaccard | 0.875 | 0.846 to 0.904 | 0.872 to 0.883 | 32 / 30 |
| n_unsorted_only | 0.320 | 0.000 to 0.822 | 0.320 to 0.540 | 32 / 30 |
| n_sorted_only | 1.780 | 1.076 to 2.484 | 1.520 to 1.780 | 32 / 30 |
| n_present_unsorted | 14.820 |  to  | 14.820 to 14.820 | 32 / 30 |
| n_present_sorted | 16.280 | 15.185 to 17.375 | 15.830 to 16.270 | 32 / 30 |

Subtypes on one side only: none

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 76 of 109; verdicts {'captured': 62, 'not assessable': 33, 'inconclusive': 11, 'inconclusive (estimators disagree)': 2, 'depleted': 1}

Verdicts: {'captured': 62, 'not assessable': 33, 'inconclusive': 11, 'inconclusive (estimators disagree)': 2, 'depleted': 1}. Depleted: Chandelier_1 (0.19)

Verdicts that change under the other references: {'verdict_median': 4, 'verdict_wmean_capture': 2, 'verdict_gmean': 9}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.873 | 0.841 to 0.905 | 0.857 to 0.871 | 14 / 12 |
| jaccard | 0.801 | 0.759 to 0.844 | 0.789 to 0.809 | 14 / 12 |
| n_unsorted_only | 4.360 | 3.279 to 5.441 | 4.420 to 4.900 | 14 / 12 |
| n_sorted_only | 3.090 | 1.811 to 4.369 | 2.420 to 2.970 | 14 / 12 |
| n_present_unsorted | 34.050 |  to  | 34.050 to 34.050 | 14 / 12 |
| n_present_sorted | 32.780 | 31.206 to 34.354 | 31.850 to 32.550 | 14 / 12 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L2/3 IT_2 (sorted only; present in 0.52 / 0.09 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.51 / 0.00 of draws sorted / unsorted), L6 IT_1 (sorted only; present in 0.95 / 0.43 of draws sorted / unsorted), Lamp5_1 (sorted only; present in 0.50 / 0.27 of draws sorted / unsorted), Pvalb_1 (sorted only; present in 0.53 / 0.05 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 46}

### Pool, frontal_10x_subclass

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 3.1045885390741588, "placebo_aitchison": [3.202, 2.534, 5.247], "sorted_weighted_jaccard": 0.7710477377215705, "placebo_weighted_jaccard": [0.716, 0.815, 0.618]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.6388310162073512, "spearman": 0.4803921568627451, "median_abs_diff": 0.4333732476557797, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg"], "median_abs_gate_effect_paired": 0.1252424964666094, "median_abs_study_effect_own_unsorted": 0.424709937627081, "median_abs_placebo": 0.49510706959201367, "pearson_unpaired_vs_paired": 0.9852157233808232}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.5872344931451369, "spearman": 0.47794117647058826, "median_abs_diff": 0.40617852197676224, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg"], "median_abs_gate_effect_paired": 0.1222675731859064, "median_abs_study_effect_own_unsorted": 0.424709937627081, "median_abs_placebo": 0.49510706959201367, "pearson_unpaired_vs_paired": 0.9881432005740287}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| Sst Chodl | 0.6% | -1.72 (-2.52 to -0.93) | -1.01 | -0.85 to 1.49 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Chandelier | 1.1% | -1.56 (-2.03 to -1.10) | -0.02 | -0.56 to 0.28 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| L5 ET | 2.1% | -1.37 (-2.21 to -0.54) | -1.43 | -0.76 to 1.06 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 1.3% | -1.31 (-1.73 to -0.90) | -0.95 | -0.35 to 0.28 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Sncg | 2.3% | -1.18 (-1.74 to -0.62) | -0.71 | -1.02 to 0.95 | 0.25 | lower: outside the range of the unsorted studies and beyond the margin |
| Sst | 7.3% | -0.96 (-1.37 to -0.54) | -0.60 | -1.26 to 1.26 | 0.75 | within the range |
| L5/6 NP | 5.4% | -0.70 (-1.22 to -0.18) | -0.83 | -1.04 to 1.49 | 0.75 | within the range |
| Vip | 7.2% | -0.66 (-0.97 to -0.36) | -0.31 | -0.28 to 0.21 | 0.25 | outside the range, within the margin |
| L6 IT Car3 | 2.3% | -0.46 (-0.79 to -0.12) | -0.73 | -0.16 to 0.16 | 0.25 | outside the range, within the margin |
| Lamp5 | 3.4% | -0.25 (-0.58 to 0.07) | -0.02 | -0.47 to 0.61 | 0.75 | within the range |
| Pvalb | 6.4% | -0.23 (-0.54 to 0.09) | -0.24 | -0.36 to 0.17 | 0.50 | within the range |
| L6 CT | 3.5% | -0.19 (-0.60 to 0.23) | -0.42 | -0.57 to 0.37 | 0.75 | within the range |
| L2/3 IT | 25.0% | 0.00 (-0.33 to 0.33) | 0.00 | -0.07 to 0.01 | 1.00 | within the range |
| Lamp5 Lhx6 | 1.2% | 0.02 (-0.31 to 0.35) | 0.09 | -0.53 to 0.35 | 1.00 | within the range |
| L4 IT | 13.1% | 0.29 (-0.26 to 0.84) | 0.15 | -2.55 to 1.45 | 1.00 | within the range |
| L6b | 3.3% | 0.41 (-0.12 to 0.94) | 0.28 | -1.48 to 0.99 | 1.00 | within the range |
| L5 IT | 8.8% | 0.65 (0.04 to 1.25) | 0.55 | -2.37 to 1.24 | 1.00 | within the range |
| L6 IT | 5.7% | 0.66 (0.09 to 1.23) | 0.45 | -2.21 to 1.20 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.995 | 0.922 |
| GSE243292 | GSE263468|unsorted | 0.998 | 0.97 |
| GSE243292 | GSE284141 | 0.971 | 0.967 |
| GSE243292 | GSE303823 | 0.909 | 0.909 |
| GSE263468|neun_sorted | GSE243292 | 0.927 | 0.922 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.944 | 0.931 |
| GSE263468|neun_sorted | GSE284141 | 0.906 | 0.904 |
| GSE263468|neun_sorted | GSE303823 | 0.847 | 0.847 |
| GSE263468|unsorted | GSE243292 | 0.972 | 0.97 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.986 | 0.931 |
| GSE263468|unsorted | GSE284141 | 0.948 | 0.947 |
| GSE263468|unsorted | GSE303823 | 0.884 | 0.884 |
| GSE284141 | GSE243292 | 0.995 | 0.967 |
| GSE284141 | GSE263468|neun_sorted | 0.997 | 0.904 |
| GSE284141 | GSE263468|unsorted | 0.999 | 0.947 |
| GSE284141 | GSE303823 | 0.932 | 0.932 |
| GSE303823 | GSE243292 | 1.0 | 0.909 |
| GSE303823 | GSE263468|neun_sorted | 1.0 | 0.847 |
| GSE303823 | GSE263468|unsorted | 1.0 | 0.884 |
| GSE303823 | GSE284141 | 1.0 | 0.932 |

### Pool, frontal_10x_class

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 2, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 0.3147702356645047, "placebo_aitchison": [0.445, 0.187, 0.258], "sorted_weighted_jaccard": 0.8741492237802566, "placebo_weighted_jaccard": [0.831, 0.926, 0.898]}

Known answer: {}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| inhibitory_neuron | 30.9% | -0.45 (-0.56 to -0.33) | -0.08 | -0.63 to 0.37 | 0.50 | within the range |
| excitatory_neuron | 69.1% | 0.00 (-0.12 to 0.12) | 0.00 | 0.00 to 0.00 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE243292 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE243292 | GSE284141 | 1.0 | 1.0 |
| GSE243292 | GSE303823 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE243292 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE263468|unsorted | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE284141 | 1.0 | 1.0 |
| GSE263468|neun_sorted | GSE303823 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE243292 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE263468|unsorted | GSE284141 | 1.0 | 1.0 |
| GSE263468|unsorted | GSE303823 | 1.0 | 1.0 |
| GSE284141 | GSE243292 | 1.0 | 1.0 |
| GSE284141 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE284141 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE284141 | GSE303823 | 1.0 | 1.0 |
| GSE303823 | GSE243292 | 1.0 | 1.0 |
| GSE303823 | GSE263468|neun_sorted | 1.0 | 1.0 |
| GSE303823 | GSE263468|unsorted | 1.0 | 1.0 |
| GSE303823 | GSE284141 | 1.0 | 1.0 |

### Pool, frontal_10x_lowpath_subclass

Studies: {"controls": ["GSE284141", "GSE303823"], "K": 2, "donors": {"GSE243292": 2, "GSE263468|neun_sorted": 10, "GSE263468|unsorted": 7, "GSE284141": 4, "GSE303823": 4}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 2.4443510989511035, "placebo_aitchison": [2.191, 2.191], "sorted_weighted_jaccard": 0.8315615254759654, "placebo_weighted_jaccard": [0.78, 0.78]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.8504117743585897, "spearman": 0.8406862745098039, "median_abs_diff": 0.33402799146679574, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier"], "median_abs_gate_effect_paired": 0.1252424964666094, "median_abs_study_effect_own_unsorted": 0.4254316217890537, "median_abs_placebo": 0.5189118092885495, "pearson_unpaired_vs_paired": 0.9165756935606225}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.7855767398554282, "spearman": 0.7941176470588236, "median_abs_diff": 0.33864917549422296, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier"], "median_abs_gate_effect_paired": 0.1222675731859064, "median_abs_study_effect_own_unsorted": 0.4254316217890537, "median_abs_placebo": 0.5189118092885495, "pearson_unpaired_vs_paired": 0.9221476352866356}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| Chandelier | 1.2% | -1.11 (-1.72 to -0.50) | 0.46 | -0.19 to 0.72 | 0.33 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 0.9% | -0.63 (-1.28 to 0.01) | -0.27 | 0.26 to 0.27 | 0.33 | outside the range, within the margin |
| Sncg | 1.9% | -0.56 (-1.62 to 0.50) | -0.23 | 0.15 to 0.38 | 0.33 | outside the range, within the margin |
| Vip | 8.4% | -0.48 (-0.81 to -0.15) | -0.19 | -0.04 to 0.57 | 0.67 | outside the range, within the margin |
| Sst | 5.9% | -0.18 (-0.94 to 0.58) | 0.46 | -0.23 to 0.76 | 1.00 | within the range |
| L4 IT | 14.6% | -0.03 (-0.56 to 0.50) | -0.28 | -0.30 to 0.83 | 1.00 | within the range |
| Lamp5 | 3.6% | -0.01 (-0.38 to 0.35) | 0.24 | -0.14 to 0.67 | 1.00 | within the range |
| L2/3 IT | 33.3% | 0.00 (-0.42 to 0.42) | 0.00 | 0.00 to 0.53 | 1.00 | within the range |
| Sst Chodl | 0.1% | 0.10 (-0.65 to 0.85) | 0.93 | 0.16 to 0.37 | 1.00 | outside the range, within the margin |
| Pvalb | 6.4% | 0.28 (-0.01 to 0.57) | 0.43 | -0.03 to 0.56 | 0.67 | within the range |
| Lamp5 Lhx6 | 1.2% | 0.32 (-0.02 to 0.66) | 0.43 | 0.03 to 0.50 | 0.67 | within the range |
| L5 IT | 9.5% | 0.36 (0.01 to 0.70) | 0.30 | 0.00 to 0.53 | 0.67 | within the range |
| L5 ET | 0.3% | 0.41 (-1.00 to 1.83) | 0.86 | -1.23 to 1.76 | 1.00 | within the range |
| L6 IT Car3 | 1.5% | 0.57 (-0.08 to 1.22) | 0.27 | -0.44 to 0.97 | 0.67 | within the range |
| L6 IT | 4.9% | 0.74 (0.14 to 1.34) | 0.58 | -0.51 to 1.04 | 0.67 | within the range |
| L6b | 2.8% | 0.75 (-0.23 to 1.72) | 0.58 | -0.67 to 1.20 | 0.67 | within the range |
| L5/6 NP | 1.3% | 1.02 (0.35 to 1.70) | 0.81 | -0.97 to 1.51 | 0.67 | within the range |
| L6 CT | 2.0% | 1.08 (0.27 to 1.89) | 1.02 | -0.56 to 1.09 | 0.67 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE263468|neun_sorted | GSE263468|unsorted | 0.928 | 0.923 |
| GSE263468|neun_sorted | GSE284141 | 0.942 | 0.907 |
| GSE263468|neun_sorted | GSE303823 | 0.988 | 0.637 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.994 | 0.923 |
| GSE263468|unsorted | GSE284141 | 0.995 | 0.942 |
| GSE263468|unsorted | GSE303823 | 0.998 | 0.605 |
| GSE284141 | GSE263468|neun_sorted | 0.961 | 0.907 |
| GSE284141 | GSE263468|unsorted | 0.947 | 0.942 |
| GSE284141 | GSE303823 | 0.986 | 0.623 |
| GSE303823 | GSE263468|neun_sorted | 0.642 | 0.637 |
| GSE303823 | GSE263468|unsorted | 0.606 | 0.605 |
| GSE303823 | GSE284141 | 0.629 | 0.623 |

### Pool, any_region_10x_subclass

Studies: {"controls": ["GSE243292", "GSE284141", "GSE287652", "GSE303823"], "K": 4, "donors": {"GSE138852": 1, "GSE243292": 15, "GSE263468|neun_sorted": 25, "GSE263468|unsorted": 23, "GSE284141": 16, "GSE287652": 10, "GSE303823": 16}, "subtypes": 18, "subtypes_left_out": [], "note": null}

Whole composition: {"sorted_aitchison": 3.7664700264707176, "placebo_aitchison": [3.32, 2.801, 2.726, 4.305], "sorted_weighted_jaccard": 0.7194101582778506, "placebo_weighted_jaccard": [0.723, 0.784, 0.71, 0.664]}

Known answer: {"10x": {"n_subtypes": 17, "pearson": 0.5814497748310516, "spearman": 0.5098039215686275, "median_abs_diff": 0.5267892645204413, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg", "Sst", "Vip"], "median_abs_gate_effect_paired": 0.1252424964666094, "median_abs_study_effect_own_unsorted": 0.47428088632471566, "median_abs_placebo": 0.478184544228512, "pearson_unpaired_vs_paired": 0.9921224335460285}, "10x_frontal": {"n_subtypes": 17, "pearson": 0.5130627519744675, "spearman": 0.4803921568627451, "median_abs_diff": 0.5849949502755757, "paired_depleted": ["Chandelier"], "pool_lower_beyond_margin": ["Chandelier", "L5 ET", "Pax6", "Sncg", "Sst", "Vip"], "median_abs_gate_effect_paired": 0.1222675731859064, "median_abs_study_effect_own_unsorted": 0.47428088632471566, "median_abs_placebo": 0.478184544228512, "pearson_unpaired_vs_paired": 0.9726896586242999}}

| subtype | pool share | sorted deviation log2 (95% donor) | own unsorted deviation | placebo range | rank p | wording |
|---|---|---|---|---|---|---|
| L5 ET | 2.5% | -2.09 (-2.79 to -1.39) | -2.21 | -1.14 to 1.49 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sst Chodl | 0.6% | -2.00 (-2.64 to -1.37) | -1.55 | -0.93 to 1.28 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Pax6 | 1.6% | -2.00 (-2.45 to -1.54) | -1.58 | -0.58 to 1.07 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sncg | 2.8% | -1.77 (-2.26 to -1.29) | -1.24 | -1.17 to 1.05 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Chandelier | 1.1% | -1.74 (-2.17 to -1.31) | -0.28 | -0.34 to 0.44 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| Sst | 6.9% | -1.08 (-1.41 to -0.74) | -0.74 | -1.01 to 1.31 | 0.40 | lower: outside the range of the unsorted studies and beyond the margin |
| Vip | 8.0% | -1.02 (-1.28 to -0.75) | -0.58 | -0.34 to 0.54 | 0.20 | lower: outside the range of the unsorted studies and beyond the margin |
| L5/6 NP | 4.7% | -0.87 (-1.28 to -0.45) | -1.12 | -0.81 to 1.57 | 0.40 | outside the range, within the margin |
| Lamp5 | 3.6% | -0.54 (-0.85 to -0.23) | -0.43 | -0.34 to 0.50 | 0.20 | outside the range, within the margin |
| L6 CT | 4.1% | -0.49 (-0.85 to -0.12) | -0.71 | -0.76 to 0.84 | 0.60 | within the range |
| L6 IT Car3 | 2.3% | -0.48 (-0.81 to -0.16) | -0.76 | -0.26 to 0.31 | 0.20 | outside the range, within the margin |
| Lamp5 Lhx6 | 1.3% | -0.27 (-0.55 to 0.01) | -0.29 | -0.47 to 0.49 | 0.60 | within the range |
| Pvalb | 6.1% | -0.24 (-0.51 to 0.03) | -0.26 | -0.30 to 0.42 | 0.60 | within the range |
| L6b | 3.5% | -0.09 (-0.53 to 0.34) | -0.28 | -1.41 to 0.79 | 1.00 | within the range |
| L2/3 IT | 26.3% | 0.00 (-0.34 to 0.34) | 0.00 | -0.12 to 0.26 | 1.00 | within the range |
| L5 IT | 8.2% | 0.52 (0.05 to 0.99) | 0.40 | -1.95 to 1.19 | 0.80 | within the range |
| L4 IT | 11.6% | 0.56 (0.08 to 1.04) | 0.47 | -1.88 to 1.60 | 1.00 | within the range |
| L6 IT | 4.9% | 0.69 (0.20 to 1.18) | 0.41 | -1.48 to 1.47 | 1.00 | within the range |

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.996 | 0.919 |
| GSE243292 | GSE263468|unsorted | 0.999 | 0.969 |
| GSE243292 | GSE284141 | 0.971 | 0.968 |
| GSE243292 | GSE287652 | 0.961 | 0.904 |
| GSE243292 | GSE303823 | 0.909 | 0.908 |
| GSE263468|neun_sorted | GSE243292 | 0.923 | 0.919 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.943 | 0.932 |
| GSE263468|neun_sorted | GSE284141 | 0.902 | 0.902 |
| GSE263468|neun_sorted | GSE287652 | 0.921 | 0.898 |
| GSE263468|neun_sorted | GSE303823 | 0.841 | 0.84 |
| GSE263468|unsorted | GSE243292 | 0.97 | 0.969 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.988 | 0.932 |
| GSE263468|unsorted | GSE284141 | 0.945 | 0.945 |
| GSE263468|unsorted | GSE287652 | 0.929 | 0.875 |
| GSE263468|unsorted | GSE303823 | 0.881 | 0.88 |
| GSE284141 | GSE243292 | 0.996 | 0.968 |
| GSE284141 | GSE263468|neun_sorted | 1.0 | 0.902 |
| GSE284141 | GSE263468|unsorted | 1.0 | 0.945 |
| GSE284141 | GSE287652 | 0.988 | 0.929 |
| GSE284141 | GSE303823 | 0.933 | 0.932 |
| GSE287652 | GSE243292 | 0.939 | 0.904 |
| GSE287652 | GSE263468|neun_sorted | 0.973 | 0.898 |
| GSE287652 | GSE263468|unsorted | 0.937 | 0.875 |
| GSE287652 | GSE284141 | 0.94 | 0.929 |
| GSE287652 | GSE303823 | 0.889 | 0.887 |
| GSE303823 | GSE243292 | 0.998 | 0.908 |
| GSE303823 | GSE263468|neun_sorted | 0.998 | 0.84 |
| GSE303823 | GSE263468|unsorted | 0.998 | 0.88 |
| GSE303823 | GSE284141 | 0.998 | 0.932 |
| GSE303823 | GSE287652 | 0.998 | 0.887 |

### Pool, frontal_10x_supertype

Studies: {"controls": ["GSE243292", "GSE284141", "GSE303823"], "K": 3, "donors": {"GSE243292": 15, "GSE263468|neun_sorted": 20, "GSE263468|unsorted": 17, "GSE284141": 16, "GSE303823": 16}, "subtypes": 90, "subtypes_left_out": ["L6 CT_4", "L6b_3", "Lamp5_4", "Lamp5_6", "Pax6_3", "Pvalb_8", "Sncg_1", "Sncg_5", "Sncg_6", "Sst Chodl_1", "Sst Chodl_2", "Sst_11", "Sst_20", "Sst_22", "Sst_23", "Sst_25", "Sst_9", "Vip_14", "Vip_5"], "note": null}

Whole composition: {"sorted_aitchison": 7.510344761683836, "placebo_aitchison": [6.368, 6.545, 10.582], "sorted_weighted_jaccard": 0.6912802967111484, "placebo_weighted_jaccard": [0.676, 0.698, 0.512]}

Known answer: {"10x": {"n_subtypes": 72, "pearson": 0.5018100408781975, "spearman": 0.42964177760627703, "median_abs_diff": 0.4595752717459777, "paired_depleted": ["Chandelier_1"], "pool_lower_beyond_margin": ["Chandelier_1", "Chandelier_2", "Sncg_8", "Vip_21"], "median_abs_gate_effect_paired": 0.19545389087390713, "median_abs_study_effect_own_unsorted": 0.38929324797925097, "median_abs_placebo": 0.5711076041249094, "pearson_unpaired_vs_paired": 0.909825940689822}, "10x_frontal": {"n_subtypes": 73, "pearson": 0.49179577130999513, "spearman": 0.44406392694063934, "median_abs_diff": 0.4547433950521367, "paired_depleted": ["Chandelier_1"], "pool_lower_beyond_margin": ["Chandelier_1", "Chandelier_2", "Sncg_8", "Vip_21"], "median_abs_gate_effect_paired": 0.1903009417994661, "median_abs_study_effect_own_unsorted": 0.4272837456366526, "median_abs_placebo": 0.5711076041249094, "pearson_unpaired_vs_paired": 0.9676580777008759}}

Presence between studies (coverage of the reference's list, Jaccard):

| study_unit | reference_unit | coverage_of_reference | jaccard |
|---|---|---|---|
| GSE243292 | GSE263468|neun_sorted | 0.893 | 0.781 |
| GSE243292 | GSE263468|unsorted | 0.87 | 0.783 |
| GSE243292 | GSE284141 | 0.797 | 0.717 |
| GSE243292 | GSE303823 | 0.664 | 0.585 |
| GSE263468|neun_sorted | GSE243292 | 0.863 | 0.781 |
| GSE263468|neun_sorted | GSE263468|unsorted | 0.856 | 0.783 |
| GSE263468|neun_sorted | GSE284141 | 0.758 | 0.677 |
| GSE263468|neun_sorted | GSE303823 | 0.646 | 0.573 |
| GSE263468|unsorted | GSE243292 | 0.887 | 0.783 |
| GSE263468|unsorted | GSE263468|neun_sorted | 0.903 | 0.783 |
| GSE263468|unsorted | GSE284141 | 0.839 | 0.772 |
| GSE263468|unsorted | GSE303823 | 0.63 | 0.531 |
| GSE284141 | GSE243292 | 0.878 | 0.717 |
| GSE284141 | GSE263468|neun_sorted | 0.865 | 0.677 |
| GSE284141 | GSE263468|unsorted | 0.907 | 0.772 |
| GSE284141 | GSE303823 | 0.641 | 0.517 |
| GSE303823 | GSE243292 | 0.83 | 0.585 |
| GSE303823 | GSE263468|neun_sorted | 0.834 | 0.573 |
| GSE303823 | GSE263468|unsorted | 0.772 | 0.531 |
| GSE303823 | GSE284141 | 0.727 | 0.517 |


## Source f2, QC g300

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.56% / 9.04% | 35.6 | 21.6 to 58.4 | 21.6 to 58.4 | True |
| 10x | endothelial | 21 | 26 | 0.02% / 0.05% | 2.9 | 1.6 to 5.3 | 1.6 to 5.3 | False |
| 10x | fibroblast | 21 | 26 | 0.01% / 0.03% | 4.2 | 2.5 to 6.9 | 2.5 to 6.9 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.01% | 2.7 | 2.0 to 3.5 | 2.0 to 3.5 | False |
| 10x | microglia | 21 | 26 | 0.14% / 3.56% | 51.3 | 26.3 to 100.2 | 26.3 to 100.2 | True |
| 10x | mural | 21 | 26 | 0.02% / 0.06% | 3.6 | 2.1 to 6.1 | 2.1 to 6.1 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.50% / 27.47% | 151.8 | 105.8 to 217.7 | 105.8 to 217.7 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.13% / 3.86% | 59.4 | 43.2 to 81.6 | 43.2 to 81.6 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.01% | 3.3 | 2.4 to 4.4 | 2.4 to 4.4 | False |
| dropseq | astrocyte | 32 | 54 | 0.80% / 8.10% | 12.3 | 9.3 to 16.3 | 9.3 to 16.3 | False |
| dropseq | endothelial | 32 | 54 | 0.16% / 0.15% | 1.7 | 1.2 to 2.4 | 1.2 to 2.4 | False |
| dropseq | fibroblast | 32 | 54 | 0.11% / 0.12% | 1.6 | 1.3 to 2.0 | 1.3 to 2.0 | False |
| dropseq | lymphoid | 32 | 54 | 0.03% / 0.05% | 2.2 | 1.6 to 3.0 | 1.6 to 3.0 | False |
| dropseq | microglia | 32 | 54 | 0.08% / 1.48% | 15.7 | 11.6 to 21.3 | 11.6 to 21.3 | True |
| dropseq | mural | 32 | 54 | 0.32% / 0.39% | 1.6 | 1.2 to 2.2 | 1.2 to 2.2 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.41% / 11.63% | 26.1 | 17.5 to 39.1 | 17.5 to 39.1 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.74% / 3.16% | 5.7 | 4.6 to 7.0 | 4.6 to 7.0 | False |
| dropseq | other_myeloid | 32 | 54 | 0.04% / 0.04% | 1.7 | 1.3 to 2.3 | 1.3 to 2.3 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.65% / 10.11% | 40.9 | 19.8 to 84.8 | 19.8 to 84.8 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.02% / 0.06% | 3.6 | 1.7 to 7.4 | 1.7 to 7.4 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.00% / 0.04% | 6.1 | 3.4 to 11.1 | 3.4 to 11.1 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.01% | 3.2 | 2.3 to 4.4 | 2.3 to 4.4 | False |
| 10x_frontal | microglia | 15 | 15 | 0.14% / 3.98% | 61.0 | 24.4 to 152.7 | 24.4 to 152.7 | True |
| 10x_frontal | mural | 15 | 15 | 0.02% / 0.07% | 5.2 | 2.8 to 9.5 | 2.8 to 9.5 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.58% / 30.65% | 158.9 | 99.4 to 254.3 | 99.4 to 254.3 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.14% / 4.05% | 60.8 | 43.8 to 84.6 | 43.8 to 84.6 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.01% | 3.5 | 2.3 to 5.3 | 2.3 to 5.3 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 35.6, "microglia": 51.3, "oligodendrocyte": 151.8, "oligodendrocyte_precursor": 59.4}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 12.3, "microglia": 15.7, "oligodendrocyte": 26.1, "oligodendrocyte_precursor": 5.7}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 40.9, "microglia": 61.0, "oligodendrocyte": 158.9, "oligodendrocyte_precursor": 60.8}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 18 of 18; verdicts {'captured': 17, 'depleted': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.1% | 619 / 644 | 0.35 | -1.52 | 0.27 to 0.45 | 0.26 to 0.46 | depleted | 0.000 | 0.30 | 6/17 |
| Sncg | 1.2% | 1,345 / 679 | 0.70 | -0.51 | 0.55 to 0.89 | 0.53 to 0.93 | captured | 0.027 | 0.61 | 5/17 |
| Vip | 6.4% | 6,628 / 3,533 | 0.72 | -0.47 | 0.63 to 0.82 | 0.61 to 0.85 | captured | 0.000 | 0.63 | 2/17 |
| Sst Chodl | 0.2% | 181 / 93 | 0.74 | -0.43 | 0.55 to 1.00 | 0.54 to 1.01 | captured | 0.128 | 0.64 | 3/17 |
| Pax6 | 0.6% | 704 / 351 | 0.75 | -0.41 | 0.59 to 0.95 | 0.59 to 0.97 | captured | 0.076 | 0.65 | 3/17 |
| Sst | 5.1% | 5,333 / 3,097 | 0.76 | -0.39 | 0.67 to 0.87 | 0.65 to 0.90 | captured | 0.003 | 0.66 | 0/17 |
| Lamp5 | 3.0% | 3,646 / 1,705 | 0.91 | -0.14 | 0.82 to 1.00 | 0.82 to 1.01 | captured | 0.128 | 0.79 | 0/17 |
| Pvalb | 7.3% | 9,662 / 4,466 | 0.95 | -0.08 | 0.89 to 1.01 | 0.88 to 1.02 | captured | 0.179 | 0.82 | 0/17 |
| L6b | 3.1% | 4,120 / 1,744 | 0.99 | -0.01 | 0.92 to 1.07 | 0.91 to 1.09 | captured | 0.958 | 0.86 | 0/17 |
| L2/3 IT | 34.5% | 44,136 / 19,843 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.87 | 0/17 |
| Lamp5 Lhx6 | 1.3% | 1,673 / 741 | 1.00 | 0.01 | 0.89 to 1.13 | 0.89 to 1.13 | captured | 1.000 | 0.87 | 0/17 |
| L5 IT | 10.1% | 14,048 / 6,067 | 1.02 | 0.03 | 0.96 to 1.09 | 0.97 to 1.08 | captured | 0.528 | 0.89 | 0/17 |
| L4 IT | 13.8% | 17,746 / 7,742 | 1.06 | 0.08 | 0.98 to 1.15 | 1.00 to 1.12 | captured | 0.221 | 0.92 | 0/17 |
| L6 CT | 3.1% | 4,243 / 1,766 | 1.07 | 0.10 | 0.98 to 1.17 | 0.99 to 1.15 | captured | 0.206 | 0.93 | 0/17 |
| L6 IT | 5.7% | 8,275 / 3,310 | 1.07 | 0.10 | 0.99 to 1.16 | 0.98 to 1.18 | captured | 0.156 | 0.93 | 0/17 |
| L5 ET | 0.4% | 578 / 248 | 1.10 | 0.14 | 0.86 to 1.41 | 0.85 to 1.42 | captured | 0.528 | 0.96 | 0/17 |
| L6 IT Car3 | 1.7% | 2,414 / 981 | 1.13 | 0.17 | 0.99 to 1.28 | 0.99 to 1.29 | captured | 0.148 | 0.98 | 0/17 |
| L5/6 NP | 1.6% | 2,421 / 968 | 1.15 | 0.20 | 0.99 to 1.35 | 1.00 to 1.33 | captured | 0.148 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.932 | 0.886 to 0.979 | 0.914 to 0.932 | 20 / 18 |
| jaccard | 0.911 | 0.878 to 0.945 | 0.899 to 0.916 | 20 / 18 |
| n_unsorted_only | 1.060 | 0.323 to 1.797 | 1.060 to 1.360 | 20 / 18 |
| n_sorted_only | 0.370 | 0.000 to 0.929 | 0.150 to 0.370 | 20 / 18 |
| n_present_unsorted | 15.630 |  to  | 15.630 to 15.630 | 20 / 18 |
| n_present_sorted | 14.940 | 13.754 to 16.126 | 14.530 to 14.940 | 20 / 18 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.19 / 1.00 of draws sorted / unsorted)

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| Chandelier | -1.31 (-1.80 to -0.82) | -1.19 (-2.36 to -0.02) | -1.96 (-2.50 to -1.42) | -0.63 (-1.29 to 0.02) | 0.258 |
| L2/3 IT | 0.00 (-0.12 to 0.12) | 0.00 (-0.14 to 0.14) | 0.00 (-0.22 to 0.22) | 0.02 (-0.22 to 0.26) | 0.963 |
| L4 IT | 0.06 (-0.08 to 0.21) | -0.01 (-0.22 to 0.21) | 0.17 (-0.10 to 0.44) | 0.13 (-0.16 to 0.41) | 0.714 |
| L5 ET | -0.10 (-0.79 to 0.59) | 0.08 (-0.79 to 0.95) | 0.40 (-0.26 to 1.06) | 0.52 (-0.34 to 1.38) | 0.547 |
| L5 IT | -0.04 (-0.14 to 0.06) | 0.00 (-0.21 to 0.21) | 0.12 (-0.05 to 0.29) | 0.18 (0.00 to 0.36) | 0.258 |
| L5/6 NP | 0.24 (-0.05 to 0.53) | 0.09 (-0.11 to 0.30) | 0.25 (-0.37 to 0.88) | 0.04 (-0.61 to 0.68) | 0.963 |
| L6 CT | 0.09 (-0.09 to 0.28) | 0.05 (-0.33 to 0.43) | 0.13 (-0.11 to 0.38) | 0.07 (-0.21 to 0.34) | 0.963 |
| L6 IT | 0.03 (-0.18 to 0.23) | 0.21 (0.01 to 0.40) | 0.09 (-0.20 to 0.38) | 0.08 (-0.24 to 0.41) | 0.963 |
| L6 IT Car3 | 0.13 (0.02 to 0.25) | 0.20 (-0.35 to 0.74) | 0.19 (-0.24 to 0.62) | 0.07 (-0.36 to 0.51) | 0.963 |
| L6b | 0.04 (-0.16 to 0.24) | -0.09 (-0.35 to 0.16) | 0.01 (-0.15 to 0.17) | -0.01 (-0.24 to 0.22) | 0.963 |
| Lamp5 | -0.28 (-0.52 to -0.04) | 0.02 (-0.23 to 0.27) | -0.14 (-0.46 to 0.18) | 0.16 (-0.20 to 0.52) | 0.714 |
| Lamp5 Lhx6 | 0.07 (-0.29 to 0.43) | -0.10 (-0.37 to 0.17) | 0.03 (-0.35 to 0.41) | -0.02 (-0.49 to 0.46) | 0.963 |
| Pax6 | -0.27 (-0.81 to 0.28) | 0.03 (-0.32 to 0.38) | -0.86 (-1.65 to -0.08) | -0.57 (-1.44 to 0.30) | 0.530 |
| Pvalb | -0.09 (-0.26 to 0.08) | 0.02 (-0.07 to 0.12) | -0.14 (-0.39 to 0.11) | -0.03 (-0.31 to 0.25) | 0.963 |
| Sncg | -0.23 (-0.49 to 0.03) | -0.23 (-0.63 to 0.18) | -0.96 (-1.85 to -0.07) | -0.70 (-1.61 to 0.20) | 0.395 |
| Sst | -0.48 (-0.85 to -0.10) | -0.15 (-0.67 to 0.36) | -0.49 (-0.84 to -0.13) | 0.01 (-0.45 to 0.47) | 0.963 |
| Sst Chodl | -0.87 (-1.68 to -0.06) | -0.80 (-1.84 to 0.23) | 0.23 (-0.23 to 0.69) | 1.12 (0.26 to 1.98) | 0.258 |
| Vip | -0.36 (-0.66 to -0.07) | -0.14 (-0.32 to 0.04) | -0.82 (-1.21 to -0.43) | -0.44 (-0.88 to 0.01) | 0.258 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| Chandelier | 18 | 0.983 / 0.994 | -0.011 (-0.040 to 0.019) | 0.013 / 0.000 |
| L2/3 IT | 21 | 0.984 / 0.983 | 0.001 (-0.002 to 0.004) | 0.001 / 0.001 |
| L4 IT | 21 | 0.963 / 0.962 | 0.001 (-0.004 to 0.006) | 0.001 / 0.001 |
| L5 ET | 15 | 0.952 / 0.948 | 0.004 (-0.018 to 0.026) | 0.012 / 0.006 |
| L5 IT | 21 | 0.971 / 0.977 | -0.007 (-0.012 to -0.001) | 0.001 / 0.001 |
| L5/6 NP | 20 | 0.991 / 0.990 | 0.001 (-0.004 to 0.005) | 0.003 / 0.004 |
| L6 CT | 21 | 0.982 / 0.983 | -0.001 (-0.009 to 0.007) | 0.001 / 0.000 |
| L6 IT | 21 | 0.978 / 0.973 | 0.005 (0.000 to 0.009) | 0.001 / 0.005 |
| L6 IT Car3 | 21 | 0.970 / 0.972 | -0.002 (-0.011 to 0.007) | 0.004 / 0.002 |
| L6b | 21 | 0.988 / 0.989 | -0.001 (-0.007 to 0.006) | 0.002 / 0.001 |
| Lamp5 | 21 | 0.992 / 0.993 | -0.000 (-0.004 to 0.003) | 0.001 / 0.001 |
| Lamp5 Lhx6 | 21 | 0.993 / 0.993 | 0.000 (-0.004 to 0.004) | 0.002 / 0.001 |
| Pax6 | 17 | 0.961 / 0.965 | -0.004 (-0.028 to 0.020) | 0.011 / 0.013 |
| Pvalb | 21 | 0.995 / 0.994 | 0.001 (-0.001 to 0.003) | 0.001 / 0.000 |
| Sncg | 19 | 0.957 / 0.968 | -0.011 (-0.031 to 0.008) | 0.008 / 0.009 |
| Sst | 21 | 0.989 / 0.989 | 0.000 (-0.008 to 0.008) | 0.001 / 0.004 |
| Sst Chodl | 11 | 0.946 / 0.930 | 0.015 (-0.049 to 0.079) | 0.026 / 0.008 |
| Vip | 21 | 0.992 / 0.993 | -0.002 (-0.005 to 0.001) | 0.002 / 0.002 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 18 of 18; verdicts {'captured': 17, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 0.9% | 431 / 313 | 0.59 | -0.75 | 0.48 to 0.74 | 0.46 to 0.76 | inconclusive | 0.000 | 0.53 | 6/17 |
| Pax6 | 0.9% | 580 / 316 | 0.74 | -0.43 | 0.60 to 0.92 | 0.60 to 0.92 | captured | 0.038 | 0.67 | 0/17 |
| Vip | 5.3% | 3,185 / 1,772 | 0.77 | -0.38 | 0.69 to 0.85 | 0.68 to 0.87 | captured | 0.000 | 0.69 | 0/17 |
| Sst Chodl | 0.5% | 341 / 189 | 0.82 | -0.29 | 0.66 to 1.01 | 0.64 to 1.03 | captured | 0.158 | 0.73 | 0/17 |
| Sst | 5.8% | 3,721 / 1,967 | 0.84 | -0.25 | 0.78 to 0.91 | 0.76 to 0.94 | captured | 0.000 | 0.76 | 0/17 |
| Lamp5 | 2.7% | 1,879 / 896 | 0.85 | -0.23 | 0.76 to 0.96 | 0.75 to 0.97 | captured | 0.042 | 0.77 | 0/17 |
| Sncg | 2.0% | 1,487 / 685 | 0.93 | -0.10 | 0.82 to 1.06 | 0.82 to 1.07 | captured | 0.430 | 0.84 | 0/17 |
| Lamp5 Lhx6 | 1.1% | 863 / 406 | 0.97 | -0.04 | 0.80 to 1.18 | 0.77 to 1.22 | captured | 0.871 | 0.87 | 0/17 |
| Pvalb | 7.4% | 5,858 / 2,602 | 0.99 | -0.02 | 0.93 to 1.05 | 0.91 to 1.07 | captured | 0.788 | 0.88 | 0/17 |
| L6 IT | 5.2% | 3,990 / 1,665 | 0.99 | -0.01 | 0.85 to 1.16 | 0.86 to 1.15 | captured | 0.989 | 0.89 | 0/17 |
| L2/3 IT | 30.5% | 24,071 / 10,691 | 1.00 | 0.00 | 0.94 to 1.07 |  | captured | 1.000 | 0.90 | 0/17 |
| L5 ET | 1.3% | 1,118 / 522 | 1.05 | 0.07 | 0.88 to 1.25 | 0.85 to 1.30 | captured | 0.761 | 0.94 | 0/17 |
| L5/6 NP | 2.2% | 1,845 / 792 | 1.05 | 0.07 | 0.92 to 1.21 | 0.90 to 1.22 | captured | 0.648 | 0.94 | 0/17 |
| L6b | 3.5% | 2,781 / 1,191 | 1.06 | 0.08 | 0.96 to 1.18 | 0.94 to 1.19 | captured | 0.428 | 0.95 | 0/17 |
| L4 IT | 14.0% | 11,072 / 4,812 | 1.07 | 0.10 | 0.99 to 1.15 | 0.98 to 1.16 | captured | 0.168 | 0.96 | 0/17 |
| L6 CT | 4.4% | 3,493 / 1,539 | 1.09 | 0.12 | 0.97 to 1.22 | 0.96 to 1.23 | captured | 0.288 | 0.97 | 0/17 |
| L5 IT | 9.5% | 7,655 / 2,986 | 1.09 | 0.12 | 0.99 to 1.20 | 0.99 to 1.19 | captured | 0.182 | 0.97 | 0/17 |
| L6 IT Car3 | 2.4% | 2,158 / 837 | 1.12 | 0.16 | 1.00 to 1.25 | 0.99 to 1.25 | captured | 0.158 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.07204125304069489, 'max_abs_log2': 0.393456462174059, 'n_interval_excludes_0': 0, 'n_subtypes': 18, 'median_sd_donor_null': 0.681275764483217, 'median_sd_donor_paired': 0.47201450290367886}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.978 | 0.952 to 1.000 | 0.968 to 0.978 | 32 / 30 |
| jaccard | 0.949 | 0.927 to 0.972 | 0.941 to 0.953 | 32 / 30 |
| n_unsorted_only | 0.290 | 0.000 to 0.623 | 0.290 to 0.420 | 32 / 30 |
| n_sorted_only | 0.380 | 0.159 to 0.601 | 0.320 to 0.380 | 32 / 30 |
| n_present_unsorted | 12.590 |  to  | 12.590 to 12.590 | 32 / 30 |
| n_present_sorted | 12.680 | 12.199 to 13.161 | 12.530 to 12.680 | 32 / 30 |

Subtypes on one side only: none

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 18 of 18; verdicts {'captured': 16, 'depleted': 1, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.4% | 479 / 498 | 0.34 | -1.54 | 0.26 to 0.46 | 0.26 to 0.46 | depleted | 0.000 | 0.29 | 6/17 |
| Sst Chodl | 0.2% | 142 / 71 | 0.72 | -0.48 | 0.48 to 1.07 | 0.47 to 1.09 | inconclusive | 0.193 | 0.61 | 6/17 |
| Sst | 5.5% | 3,742 / 2,068 | 0.78 | -0.35 | 0.66 to 0.93 | 0.64 to 0.95 | captured | 0.045 | 0.67 | 1/17 |
| Sncg | 1.3% | 1,066 / 501 | 0.81 | -0.30 | 0.67 to 0.98 | 0.66 to 1.00 | captured | 0.086 | 0.70 | 0/17 |
| Vip | 6.7% | 4,883 / 2,394 | 0.83 | -0.28 | 0.77 to 0.88 | 0.75 to 0.90 | captured | 0.000 | 0.71 | 0/17 |
| Pax6 | 0.7% | 565 / 277 | 0.85 | -0.23 | 0.72 to 1.01 | 0.72 to 1.01 | captured | 0.145 | 0.73 | 0/17 |
| Lamp5 | 3.6% | 2,753 / 1,268 | 0.90 | -0.14 | 0.79 to 1.03 | 0.78 to 1.05 | captured | 0.210 | 0.78 | 0/17 |
| Pvalb | 7.8% | 6,926 / 3,057 | 0.95 | -0.07 | 0.90 to 1.01 | 0.87 to 1.04 | captured | 0.210 | 0.82 | 0/17 |
| Lamp5 Lhx6 | 1.5% | 1,246 / 531 | 0.98 | -0.03 | 0.87 to 1.10 | 0.85 to 1.13 | captured | 0.804 | 0.84 | 0/17 |
| L2/3 IT | 30.9% | 27,784 / 11,628 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.86 | 0/17 |
| L6b | 3.7% | 3,407 / 1,403 | 1.01 | 0.02 | 0.92 to 1.11 | 0.92 to 1.12 | captured | 0.804 | 0.87 | 0/17 |
| L5 IT | 10.8% | 9,893 / 4,139 | 1.03 | 0.04 | 0.97 to 1.08 | 0.96 to 1.09 | captured | 0.446 | 0.88 | 0/17 |
| L6 IT | 6.7% | 6,324 / 2,453 | 1.04 | 0.06 | 0.95 to 1.15 | 0.95 to 1.15 | captured | 0.446 | 0.90 | 0/17 |
| L5 ET | 0.6% | 496 / 207 | 1.08 | 0.11 | 0.79 to 1.47 | 0.78 to 1.49 | captured | 0.739 | 0.92 | 0/17 |
| L5/6 NP | 1.9% | 1,807 / 702 | 1.08 | 0.12 | 0.94 to 1.25 | 0.95 to 1.23 | captured | 0.383 | 0.93 | 0/17 |
| L4 IT | 11.9% | 10,970 / 4,329 | 1.08 | 0.12 | 1.01 to 1.16 | 1.02 to 1.15 | captured | 0.086 | 0.93 | 0/17 |
| L6 CT | 3.2% | 2,989 / 1,159 | 1.09 | 0.13 | 0.99 to 1.20 | 1.02 to 1.17 | captured | 0.145 | 0.94 | 0/17 |
| L6 IT Car3 | 1.7% | 1,643 / 602 | 1.17 | 0.22 | 1.04 to 1.30 | 1.02 to 1.33 | captured | 0.047 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 2}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.911 | 0.879 to 0.943 | 0.897 to 0.911 | 14 / 12 |
| jaccard | 0.894 | 0.866 to 0.922 | 0.882 to 0.895 | 14 / 12 |
| n_unsorted_only | 1.450 | 0.924 to 1.976 | 1.450 to 1.670 | 14 / 12 |
| n_sorted_only | 0.310 | 0.000 to 0.659 | 0.150 to 0.310 | 14 / 12 |
| n_present_unsorted | 16.150 |  to  | 16.150 to 16.150 | 14 / 12 |
| n_present_sorted | 15.010 | 14.248 to 15.772 | 14.690 to 15.000 | 14 / 12 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.17 / 1.00 of draws sorted / unsorted)

10x against Drop-seq at subclass: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 18}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.1% | 29,791 / 15,309 | 0.80 | -0.33 | 0.76 to 0.83 | 0.73 to 0.87 | captured | 0.000 | 0.80 | 0/1 |
| excitatory_neuron | 73.9% | 97,981 / 42,669 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.9% | 18,345 / 9,146 | 0.84 | -0.25 | 0.81 to 0.87 | 0.78 to 0.90 | captured | 0.000 | 0.84 | 0/1 |
| excitatory_neuron | 73.1% | 58,183 / 25,035 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.030918214600941872, 'max_abs_log2': 0.061836429201883744, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.2213014066835593, 'median_sd_donor_paired': 0.143379112694062}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.7% | 21,802 / 10,665 | 0.82 | -0.29 | 0.78 to 0.85 | 0.75 to 0.89 | captured | 0.000 | 0.82 | 0/1 |
| excitatory_neuron | 71.3% | 65,313 / 26,622 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 76 of 109; verdicts {'captured': 60, 'not assessable': 33, 'inconclusive': 12, 'inconclusive (estimators disagree)': 3, 'depleted': 1}

Verdicts: {'captured': 60, 'not assessable': 33, 'inconclusive': 12, 'inconclusive (estimators disagree)': 3, 'depleted': 1}. Depleted: Chandelier_1 (0.25)

Verdicts that change under the other references: {'verdict_median': 8, 'verdict_wmean_capture': 3, 'verdict_gmean': 8}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.874 | 0.841 to 0.907 | 0.858 to 0.873 | 20 / 18 |
| jaccard | 0.804 | 0.777 to 0.832 | 0.796 to 0.809 | 20 / 18 |
| n_unsorted_only | 4.570 | 3.395 to 5.745 | 4.590 to 5.140 | 20 / 18 |
| n_sorted_only | 3.110 | 2.013 to 4.207 | 2.620 to 3.030 | 20 / 18 |
| n_present_unsorted | 35.820 |  to  | 35.820 to 35.820 | 20 / 18 |
| n_present_sorted | 34.360 | 32.396 to 36.324 | 33.330 to 34.230 | 20 / 18 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.02 / 1.00 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.53 / 0.03 of draws sorted / unsorted), Vip_4 (not assessable; present in 0.09 / 0.97 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 52 of 109; verdicts {'not assessable': 57, 'captured': 49, 'inconclusive': 2, 'inconclusive (estimators disagree)': 1}

Verdicts: {'not assessable': 57, 'captured': 49, 'inconclusive': 2, 'inconclusive (estimators disagree)': 1}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 2, 'verdict_wmean_capture': 1, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.1422757256069539, 'max_abs_log2': 0.8108971571437802, 'n_interval_excludes_0': 5, 'n_subtypes': 52, 'median_sd_donor_null': 1.0380118862722192, 'median_sd_donor_paired': 0.7360365148180474}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.969 | 0.946 to 0.993 | 0.962 to 0.969 | 32 / 30 |
| jaccard | 0.879 | 0.860 to 0.898 | 0.877 to 0.884 | 32 / 30 |
| n_unsorted_only | 0.470 | 0.114 to 0.826 | 0.470 to 0.590 | 32 / 30 |
| n_sorted_only | 1.540 | 1.075 to 2.005 | 1.370 to 1.540 | 32 / 30 |
| n_present_unsorted | 14.790 |  to  | 14.790 to 14.790 | 32 / 30 |
| n_present_sorted | 15.860 | 15.111 to 16.609 | 15.590 to 15.860 | 32 / 30 |

Subtypes on one side only: none

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 77 of 109; verdicts {'captured': 60, 'not assessable': 32, 'inconclusive': 12, 'inconclusive (estimators disagree)': 4, 'depleted': 1}

Verdicts: {'captured': 60, 'not assessable': 32, 'inconclusive': 12, 'inconclusive (estimators disagree)': 4, 'depleted': 1}. Depleted: Chandelier_1 (0.20)

Verdicts that change under the other references: {'verdict_median': 7, 'verdict_wmean_capture': 5, 'verdict_gmean': 11}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.876 | 0.842 to 0.911 | 0.859 to 0.875 | 14 / 12 |
| jaccard | 0.800 | 0.762 to 0.838 | 0.788 to 0.807 | 14 / 12 |
| n_unsorted_only | 4.190 | 3.049 to 5.331 | 4.250 to 4.780 | 14 / 12 |
| n_sorted_only | 3.200 | 1.981 to 4.419 | 2.580 to 3.110 | 14 / 12 |
| n_present_unsorted | 33.480 |  to  | 33.480 to 33.480 | 14 / 12 |
| n_present_sorted | 32.490 | 30.693 to 34.287 | 31.490 to 32.260 | 14 / 12 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.53 / 0.00 of draws sorted / unsorted), L6 IT_1 (sorted only; present in 0.88 / 0.42 of draws sorted / unsorted), Vip_23 (not assessable; present in 0.13 / 0.50 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 49}


## Source f2, QC g500

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.56% / 9.01% | 35.2 | 21.3 to 58.2 | 21.3 to 58.2 | True |
| 10x | endothelial | 21 | 26 | 0.02% / 0.04% | 2.9 | 1.6 to 5.1 | 1.6 to 5.1 | False |
| 10x | fibroblast | 21 | 26 | 0.01% / 0.03% | 4.0 | 2.5 to 6.5 | 2.5 to 6.5 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.01% | 2.7 | 2.0 to 3.5 | 2.0 to 3.5 | False |
| 10x | microglia | 21 | 26 | 0.12% / 3.35% | 53.2 | 27.1 to 104.5 | 27.1 to 104.5 | True |
| 10x | mural | 21 | 26 | 0.02% / 0.05% | 3.4 | 2.1 to 5.5 | 2.1 to 5.5 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.46% / 26.48% | 157.2 | 106.6 to 231.8 | 106.6 to 231.8 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.12% / 3.88% | 59.7 | 43.7 to 81.6 | 43.7 to 81.6 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.01% | 3.3 | 2.4 to 4.4 | 2.4 to 4.4 | False |
| dropseq | astrocyte | 32 | 54 | 0.74% / 7.33% | 11.4 | 8.3 to 15.7 | 8.3 to 15.7 | False |
| dropseq | endothelial | 32 | 54 | 0.13% / 0.14% | 1.7 | 1.2 to 2.4 | 1.2 to 2.4 | False |
| dropseq | fibroblast | 32 | 54 | 0.10% / 0.10% | 1.5 | 1.2 to 2.0 | 1.2 to 2.0 | False |
| dropseq | lymphoid | 32 | 54 | 0.02% / 0.04% | 2.2 | 1.6 to 3.0 | 1.6 to 3.0 | False |
| dropseq | microglia | 32 | 54 | 0.06% / 0.97% | 10.6 | 6.9 to 16.2 | 6.9 to 16.2 | False |
| dropseq | mural | 32 | 54 | 0.28% / 0.35% | 1.6 | 1.2 to 2.2 | 1.2 to 2.2 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.37% / 10.19% | 23.2 | 15.0 to 36.0 | 15.0 to 36.0 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.68% / 2.85% | 5.4 | 4.3 to 6.7 | 4.3 to 6.7 | False |
| dropseq | other_myeloid | 32 | 54 | 0.03% / 0.04% | 1.8 | 1.4 to 2.3 | 1.4 to 2.3 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.64% / 10.17% | 40.7 | 19.7 to 84.2 | 19.7 to 84.2 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.02% / 0.05% | 3.4 | 1.8 to 6.4 | 1.8 to 6.4 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.00% / 0.03% | 5.3 | 3.0 to 9.6 | 3.0 to 9.6 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.01% | 3.1 | 2.3 to 4.3 | 2.3 to 4.3 | False |
| 10x_frontal | microglia | 15 | 15 | 0.12% / 3.75% | 64.1 | 25.0 to 164.5 | 25.0 to 164.5 | True |
| 10x_frontal | mural | 15 | 15 | 0.02% / 0.06% | 5.0 | 2.7 to 9.1 | 2.7 to 9.1 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.52% / 29.53% | 167.5 | 99.5 to 282.1 | 99.5 to 282.1 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.13% / 4.07% | 60.7 | 44.5 to 82.7 | 44.5 to 82.7 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.01% | 3.5 | 2.3 to 5.3 | 2.3 to 5.3 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 35.2, "microglia": 53.2, "oligodendrocyte": 157.2, "oligodendrocyte_precursor": 59.7}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 11.4, "microglia": 10.6, "oligodendrocyte": 23.2, "oligodendrocyte_precursor": 5.4}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 40.7, "microglia": 64.1, "oligodendrocyte": 167.5, "oligodendrocyte_precursor": 60.7}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 17 of 18; verdicts {'captured': 16, 'depleted': 1, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.1% | 615 / 633 | 0.35 | -1.52 | 0.27 to 0.44 | 0.26 to 0.46 | depleted | 0.000 | 0.30 | 5/16 |
| Sncg | 1.1% | 1,318 / 654 | 0.71 | -0.49 | 0.56 to 0.91 | 0.54 to 0.94 | captured | 0.033 | 0.62 | 4/16 |
| Vip | 6.4% | 6,563 / 3,505 | 0.72 | -0.47 | 0.64 to 0.82 | 0.61 to 0.84 | captured | 0.000 | 0.62 | 2/16 |
| Pax6 | 0.6% | 691 / 347 | 0.75 | -0.41 | 0.60 to 0.95 | 0.59 to 0.97 | captured | 0.066 | 0.65 | 3/16 |
| Sst | 5.0% | 5,266 / 3,052 | 0.77 | -0.38 | 0.67 to 0.88 | 0.65 to 0.90 | captured | 0.004 | 0.66 | 1/16 |
| Lamp5 | 3.0% | 3,604 / 1,695 | 0.90 | -0.16 | 0.81 to 0.99 | 0.81 to 1.00 | captured | 0.074 | 0.77 | 0/16 |
| Pvalb | 7.3% | 9,603 / 4,437 | 0.95 | -0.08 | 0.89 to 1.01 | 0.88 to 1.02 | captured | 0.161 | 0.82 | 0/16 |
| L6b | 3.1% | 4,112 / 1,737 | 1.00 | -0.00 | 0.93 to 1.07 | 0.91 to 1.09 | captured | 1.000 | 0.86 | 0/16 |
| L2/3 IT | 34.5% | 44,049 / 19,760 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.86 | 0/16 |
| Lamp5 Lhx6 | 1.3% | 1,665 / 736 | 1.00 | 0.00 | 0.89 to 1.13 | 0.89 to 1.13 | captured | 1.000 | 0.87 | 0/16 |
| L5 IT | 10.2% | 14,021 / 6,057 | 1.02 | 0.03 | 0.95 to 1.09 | 0.97 to 1.07 | captured | 0.644 | 0.88 | 0/16 |
| L4 IT | 13.8% | 17,704 / 7,718 | 1.06 | 0.08 | 0.97 to 1.15 | 1.00 to 1.12 | captured | 0.244 | 0.91 | 0/16 |
| L6 CT | 3.1% | 4,228 / 1,757 | 1.07 | 0.10 | 0.98 to 1.17 | 0.99 to 1.16 | captured | 0.218 | 0.93 | 0/16 |
| L6 IT | 5.8% | 8,264 / 3,298 | 1.07 | 0.10 | 0.98 to 1.17 | 0.98 to 1.18 | captured | 0.189 | 0.93 | 0/16 |
| L6 IT Car3 | 1.7% | 2,397 / 973 | 1.12 | 0.17 | 0.99 to 1.28 | 0.98 to 1.28 | captured | 0.161 | 0.97 | 0/16 |
| L5 ET | 0.4% | 572 / 238 | 1.13 | 0.17 | 0.88 to 1.45 | 0.88 to 1.45 | captured | 0.422 | 0.98 | 0/16 |
| L5/6 NP | 1.6% | 2,402 / 952 | 1.16 | 0.21 | 0.99 to 1.35 | 1.00 to 1.33 | captured | 0.161 | 1.00 | 0/16 |
| Sst Chodl |  | 178 / 88 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.931 | 0.897 to 0.965 | 0.918 to 0.931 | 20 / 18 |
| jaccard | 0.904 | 0.872 to 0.937 | 0.898 to 0.913 | 20 / 18 |
| n_unsorted_only | 1.080 | 0.547 to 1.613 | 1.080 to 1.280 | 20 / 18 |
| n_sorted_only | 0.470 | 0.000 to 1.134 | 0.230 to 0.470 | 20 / 18 |
| n_present_unsorted | 15.570 |  to  | 15.570 to 15.570 | 20 / 18 |
| n_present_sorted | 14.960 | 13.902 to 16.018 | 14.610 to 14.960 | 20 / 18 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.16 / 1.00 of draws sorted / unsorted)

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| Chandelier | -1.29 (-1.75 to -0.84) | -1.24 (-2.38 to -0.09) | -1.93 (-2.48 to -1.39) | -0.56 (-1.19 to 0.08) | 0.550 |
| L2/3 IT | 0.00 (-0.10 to 0.10) | 0.00 (-0.18 to 0.18) | 0.00 (-0.20 to 0.20) | 0.08 (-0.13 to 0.30) | 0.621 |
| L4 IT | 0.06 (-0.05 to 0.18) | -0.01 (-0.25 to 0.23) | 0.16 (-0.08 to 0.41) | 0.18 (-0.07 to 0.44) | 0.550 |
| L5 ET | -0.08 (-0.81 to 0.65) | 0.19 (-0.62 to 1.01) | 0.38 (-0.29 to 1.05) | 0.55 (-0.34 to 1.44) | 0.575 |
| L5 IT | -0.04 (-0.13 to 0.04) | -0.00 (-0.25 to 0.24) | 0.12 (-0.04 to 0.28) | 0.25 (0.08 to 0.41) | 0.142 |
| L5/6 NP | 0.24 (-0.02 to 0.50) | 0.11 (-0.09 to 0.32) | 0.26 (-0.37 to 0.88) | 0.10 (-0.54 to 0.74) | 0.863 |
| L6 CT | 0.08 (-0.06 to 0.23) | 0.06 (-0.35 to 0.47) | 0.14 (-0.10 to 0.37) | 0.13 (-0.12 to 0.39) | 0.589 |
| L6 IT | 0.03 (-0.15 to 0.21) | 0.20 (-0.03 to 0.42) | 0.09 (-0.22 to 0.40) | 0.15 (-0.18 to 0.48) | 0.592 |
| L6 IT Car3 | 0.12 (0.01 to 0.24) | 0.20 (-0.36 to 0.75) | 0.19 (-0.24 to 0.61) | 0.14 (-0.29 to 0.57) | 0.654 |
| L6b | 0.06 (-0.13 to 0.25) | -0.09 (-0.35 to 0.16) | 0.00 (-0.16 to 0.16) | 0.03 (-0.20 to 0.25) | 0.863 |
| Lamp5 | -0.29 (-0.54 to -0.03) | -0.01 (-0.22 to 0.21) | -0.16 (-0.47 to 0.15) | 0.21 (-0.16 to 0.57) | 0.575 |
| Lamp5 Lhx6 | 0.07 (-0.28 to 0.43) | -0.10 (-0.35 to 0.15) | 0.02 (-0.36 to 0.39) | 0.03 (-0.44 to 0.49) | 0.903 |
| Pax6 | -0.31 (-0.83 to 0.21) | 0.03 (-0.31 to 0.36) | -0.82 (-1.64 to 0.00) | -0.42 (-1.31 to 0.47) | 0.592 |
| Pvalb | -0.10 (-0.25 to 0.06) | 0.02 (-0.08 to 0.13) | -0.14 (-0.39 to 0.10) | 0.04 (-0.23 to 0.30) | 0.863 |
| Sncg | -0.23 (-0.55 to 0.09) | -0.18 (-0.53 to 0.17) | -0.94 (-1.85 to -0.03) | -0.62 (-1.55 to 0.30) | 0.550 |
| Sst | -0.47 (-0.85 to -0.09) | -0.14 (-0.65 to 0.38) | -0.49 (-0.86 to -0.11) | 0.07 (-0.41 to 0.55) | 0.863 |
| Vip | -0.37 (-0.68 to -0.06) | -0.15 (-0.29 to -0.01) | -0.81 (-1.19 to -0.43) | -0.35 (-0.80 to 0.09) | 0.550 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| Chandelier | 17 | 0.997 / 0.994 | 0.003 (-0.002 to 0.009) | 0.002 / 0.000 |
| L2/3 IT | 21 | 0.984 / 0.983 | 0.001 (-0.002 to 0.003) | 0.001 / 0.001 |
| L4 IT | 21 | 0.963 / 0.962 | 0.001 (-0.005 to 0.006) | 0.001 / 0.001 |
| L5 ET | 15 | 0.956 / 0.954 | 0.002 (-0.018 to 0.022) | 0.010 / 0.000 |
| L5 IT | 21 | 0.971 / 0.977 | -0.006 (-0.012 to -0.001) | 0.001 / 0.001 |
| L5/6 NP | 20 | 0.992 / 0.992 | -0.001 (-0.004 to 0.002) | 0.003 / 0.003 |
| L6 CT | 21 | 0.983 / 0.984 | -0.001 (-0.009 to 0.007) | 0.001 / 0.000 |
| L6 IT | 21 | 0.978 / 0.974 | 0.004 (-0.000 to 0.009) | 0.001 / 0.005 |
| L6 IT Car3 | 21 | 0.970 / 0.973 | -0.002 (-0.011 to 0.006) | 0.004 / 0.002 |
| L6b | 21 | 0.989 / 0.990 | -0.001 (-0.007 to 0.005) | 0.001 / 0.001 |
| Lamp5 | 21 | 0.993 / 0.993 | -0.001 (-0.004 to 0.003) | 0.001 / 0.001 |
| Lamp5 Lhx6 | 21 | 0.994 / 0.994 | -0.000 (-0.004 to 0.004) | 0.002 / 0.001 |
| Pax6 | 17 | 0.963 / 0.967 | -0.004 (-0.027 to 0.020) | 0.011 / 0.013 |
| Pvalb | 21 | 0.995 / 0.994 | 0.001 (-0.001 to 0.003) | 0.001 / 0.000 |
| Sncg | 19 | 0.957 / 0.972 | -0.015 (-0.038 to 0.007) | 0.007 / 0.006 |
| Sst | 21 | 0.989 / 0.990 | -0.001 (-0.009 to 0.007) | 0.002 / 0.004 |
| Sst Chodl | 9 | 0.966 / 0.937 | 0.029 (-0.012 to 0.069) | 0.014 / 0.010 |
| Vip | 21 | 0.992 / 0.994 | -0.001 (-0.004 to 0.002) | 0.002 / 0.002 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 18 of 18; verdicts {'captured': 17, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 0.9% | 412 / 293 | 0.60 | -0.73 | 0.49 to 0.75 | 0.47 to 0.77 | inconclusive | 0.000 | 0.55 | 6/17 |
| Vip | 5.2% | 3,035 / 1,686 | 0.78 | -0.37 | 0.70 to 0.86 | 0.68 to 0.88 | captured | 0.000 | 0.70 | 0/17 |
| Pax6 | 0.8% | 539 / 285 | 0.79 | -0.34 | 0.64 to 0.98 | 0.64 to 0.98 | captured | 0.098 | 0.72 | 0/17 |
| Sst Chodl | 0.5% | 305 / 170 | 0.80 | -0.33 | 0.65 to 0.97 | 0.64 to 0.99 | captured | 0.090 | 0.72 | 0/17 |
| Sst | 5.6% | 3,461 / 1,842 | 0.84 | -0.26 | 0.77 to 0.91 | 0.75 to 0.94 | captured | 0.001 | 0.76 | 0/17 |
| Lamp5 | 2.7% | 1,801 / 863 | 0.85 | -0.23 | 0.76 to 0.96 | 0.75 to 0.96 | captured | 0.040 | 0.77 | 0/17 |
| Sncg | 1.9% | 1,344 / 620 | 0.93 | -0.10 | 0.81 to 1.08 | 0.81 to 1.08 | captured | 0.522 | 0.85 | 0/17 |
| Lamp5 Lhx6 | 1.1% | 837 / 392 | 0.97 | -0.05 | 0.80 to 1.17 | 0.77 to 1.22 | captured | 0.833 | 0.88 | 0/17 |
| Pvalb | 7.4% | 5,598 / 2,517 | 0.98 | -0.04 | 0.92 to 1.04 | 0.90 to 1.06 | captured | 0.572 | 0.88 | 0/17 |
| L6 IT | 5.3% | 3,914 / 1,647 | 0.99 | -0.02 | 0.85 to 1.15 | 0.85 to 1.15 | captured | 0.931 | 0.89 | 0/17 |
| L2/3 IT | 30.9% | 23,648 / 10,549 | 1.00 | 0.00 | 0.94 to 1.07 |  | captured | 1.000 | 0.91 | 0/17 |
| L5/6 NP | 2.2% | 1,781 / 769 | 1.05 | 0.07 | 0.92 to 1.21 | 0.91 to 1.22 | captured | 0.572 | 0.95 | 0/17 |
| L4 IT | 14.2% | 10,806 / 4,742 | 1.06 | 0.08 | 0.98 to 1.14 | 0.97 to 1.15 | captured | 0.254 | 0.96 | 0/17 |
| L6b | 3.5% | 2,713 / 1,163 | 1.06 | 0.09 | 0.96 to 1.18 | 0.94 to 1.20 | captured | 0.422 | 0.96 | 0/17 |
| L6 CT | 4.4% | 3,357 / 1,502 | 1.07 | 0.10 | 0.96 to 1.21 | 0.95 to 1.22 | captured | 0.403 | 0.97 | 0/17 |
| L5 ET | 1.3% | 1,072 / 509 | 1.08 | 0.11 | 0.86 to 1.35 | 0.83 to 1.40 | captured | 0.585 | 0.98 | 0/17 |
| L5 IT | 9.7% | 7,457 / 2,935 | 1.08 | 0.11 | 0.98 to 1.19 | 0.98 to 1.19 | captured | 0.245 | 0.98 | 0/17 |
| L6 IT Car3 | 2.4% | 2,074 / 812 | 1.10 | 0.14 | 0.99 to 1.24 | 0.98 to 1.24 | captured | 0.214 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.07108042322374733, 'max_abs_log2': 0.4630581491968246, 'n_interval_excludes_0': 0, 'n_subtypes': 18, 'median_sd_donor_null': 0.6687979240203581, 'median_sd_donor_paired': 0.4693833885338059}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.985 | 0.971 to 1.000 | 0.980 to 0.985 | 32 / 30 |
| jaccard | 0.944 | 0.923 to 0.965 | 0.942 to 0.950 | 32 / 30 |
| n_unsorted_only | 0.190 | 0.005 to 0.375 | 0.190 to 0.250 | 32 / 30 |
| n_sorted_only | 0.550 | 0.162 to 0.938 | 0.440 to 0.550 | 32 / 30 |
| n_present_unsorted | 12.190 |  to  | 12.190 to 12.190 | 32 / 30 |
| n_present_sorted | 12.550 | 12.021 to 13.079 | 12.380 to 12.550 | 32 / 30 |

Subtypes on one side only: Sncg (sorted only; present in 0.50 / 0.22 of draws sorted / unsorted)

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 18 of 18; verdicts {'captured': 16, 'depleted': 1, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.3% | 476 / 491 | 0.34 | -1.55 | 0.26 to 0.45 | 0.25 to 0.46 | depleted | 0.000 | 0.29 | 6/17 |
| Sst Chodl | 0.2% | 139 / 68 | 0.72 | -0.48 | 0.49 to 1.06 | 0.48 to 1.08 | inconclusive | 0.182 | 0.62 | 6/17 |
| Sst | 5.4% | 3,692 / 2,038 | 0.78 | -0.35 | 0.66 to 0.94 | 0.64 to 0.96 | captured | 0.057 | 0.67 | 1/17 |
| Sncg | 1.3% | 1,047 / 489 | 0.81 | -0.31 | 0.67 to 0.97 | 0.65 to 1.00 | captured | 0.086 | 0.70 | 1/17 |
| Vip | 6.7% | 4,836 / 2,380 | 0.82 | -0.28 | 0.77 to 0.88 | 0.75 to 0.90 | captured | 0.000 | 0.71 | 0/17 |
| Pax6 | 0.7% | 556 / 274 | 0.86 | -0.22 | 0.72 to 1.03 | 0.72 to 1.03 | captured | 0.182 | 0.74 | 0/17 |
| Lamp5 | 3.6% | 2,733 / 1,262 | 0.90 | -0.15 | 0.79 to 1.03 | 0.77 to 1.05 | captured | 0.192 | 0.77 | 0/17 |
| Pvalb | 7.8% | 6,892 / 3,044 | 0.95 | -0.07 | 0.90 to 1.01 | 0.87 to 1.04 | captured | 0.189 | 0.82 | 0/17 |
| Lamp5 Lhx6 | 1.5% | 1,240 / 528 | 0.98 | -0.03 | 0.87 to 1.10 | 0.85 to 1.13 | captured | 0.756 | 0.84 | 0/17 |
| L2/3 IT | 30.9% | 27,736 / 11,588 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.86 | 0/17 |
| L6b | 3.7% | 3,404 / 1,397 | 1.02 | 0.03 | 0.94 to 1.11 | 0.93 to 1.12 | captured | 0.677 | 0.88 | 0/17 |
| L5 IT | 10.9% | 9,877 / 4,132 | 1.02 | 0.03 | 0.97 to 1.08 | 0.96 to 1.09 | captured | 0.487 | 0.88 | 0/17 |
| L6 IT | 6.7% | 6,316 / 2,444 | 1.04 | 0.06 | 0.95 to 1.15 | 0.94 to 1.16 | captured | 0.487 | 0.90 | 0/17 |
| L4 IT | 11.9% | 10,949 / 4,316 | 1.08 | 0.12 | 1.01 to 1.16 | 1.02 to 1.15 | captured | 0.075 | 0.93 | 0/17 |
| L5/6 NP | 1.9% | 1,799 / 695 | 1.08 | 0.12 | 0.94 to 1.25 | 0.96 to 1.23 | captured | 0.357 | 0.93 | 0/17 |
| L6 CT | 3.2% | 2,980 / 1,152 | 1.09 | 0.13 | 0.99 to 1.21 | 1.02 to 1.18 | captured | 0.170 | 0.94 | 0/17 |
| L5 ET | 0.6% | 493 / 200 | 1.10 | 0.14 | 0.80 to 1.50 | 0.79 to 1.53 | captured | 0.636 | 0.94 | 0/17 |
| L6 IT Car3 | 1.7% | 1,633 / 598 | 1.16 | 0.22 | 1.04 to 1.30 | 1.02 to 1.33 | captured | 0.057 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.920 | 0.883 to 0.957 | 0.905 to 0.920 | 14 / 12 |
| jaccard | 0.902 | 0.870 to 0.933 | 0.889 to 0.904 | 14 / 12 |
| n_unsorted_only | 1.300 | 0.680 to 1.920 | 1.300 to 1.550 | 14 / 12 |
| n_sorted_only | 0.330 | 0.000 to 0.724 | 0.180 to 0.330 | 14 / 12 |
| n_present_unsorted | 16.190 |  to  | 16.190 to 16.190 | 14 / 12 |
| n_present_sorted | 15.220 | 14.329 to 16.111 | 14.830 to 15.220 | 14 / 12 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.25 / 1.00 of draws sorted / unsorted)

10x against Drop-seq at subclass: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 17}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 25.9% | 29,503 / 15,147 | 0.80 | -0.33 | 0.76 to 0.83 | 0.73 to 0.87 | captured | 0.000 | 0.80 | 0/1 |
| excitatory_neuron | 74.1% | 97,749 / 42,490 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.1% | 17,332 / 8,668 | 0.84 | -0.24 | 0.82 to 0.88 | 0.79 to 0.91 | captured | 0.000 | 0.84 | 0/1 |
| excitatory_neuron | 73.9% | 56,822 / 24,628 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.020186663349729083, 'max_abs_log2': 0.040373326699458166, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.22815944492337004, 'median_sd_donor_paired': 0.14359924398017482}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.5% | 21,611 / 10,574 | 0.82 | -0.29 | 0.78 to 0.85 | 0.75 to 0.89 | captured | 0.000 | 0.82 | 0/1 |
| excitatory_neuron | 71.5% | 65,187 / 26,522 | 1.00 | 0.00 | 0.96 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 74 of 109; verdicts {'captured': 58, 'not assessable': 35, 'inconclusive': 12, 'inconclusive (estimators disagree)': 3, 'depleted': 1}

Verdicts: {'captured': 58, 'not assessable': 35, 'inconclusive': 12, 'inconclusive (estimators disagree)': 3, 'depleted': 1}. Depleted: Chandelier_1 (0.25)

Verdicts that change under the other references: {'verdict_median': 5, 'verdict_wmean_capture': 3, 'verdict_gmean': 10}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.867 | 0.830 to 0.903 | 0.850 to 0.866 | 20 / 18 |
| jaccard | 0.797 | 0.764 to 0.831 | 0.787 to 0.804 | 20 / 18 |
| n_unsorted_only | 4.830 | 3.530 to 6.130 | 4.860 to 5.420 | 20 / 18 |
| n_sorted_only | 3.160 | 2.031 to 4.289 | 2.580 to 3.090 | 20 / 18 |
| n_present_unsorted | 35.910 |  to  | 35.910 to 35.910 | 20 / 18 |
| n_present_sorted | 34.240 | 32.254 to 36.226 | 33.260 to 34.140 | 20 / 18 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.59 / 0.04 of draws sorted / unsorted), Vip_4 (not assessable; present in 0.03 / 0.99 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 48 of 109; verdicts {'not assessable': 61, 'captured': 42, 'inconclusive': 3, 'inconclusive (estimators disagree)': 3}

Verdicts: {'not assessable': 61, 'captured': 42, 'inconclusive': 3, 'inconclusive (estimators disagree)': 3}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 3, 'verdict_wmean_capture': 3, 'verdict_gmean': 4}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.15008399001052664, 'max_abs_log2': 0.852496875555643, 'n_interval_excludes_0': 3, 'n_subtypes': 48, 'median_sd_donor_null': 1.0747991169877882, 'median_sd_donor_paired': 0.7017810637154102}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.969 | 0.934 to 1.000 | 0.957 to 0.969 | 32 / 30 |
| jaccard | 0.872 | 0.850 to 0.893 | 0.865 to 0.875 | 32 / 30 |
| n_unsorted_only | 0.480 | 0.000 to 1.002 | 0.480 to 0.670 | 32 / 30 |
| n_sorted_only | 1.660 | 1.186 to 2.134 | 1.460 to 1.660 | 32 / 30 |
| n_present_unsorted | 14.810 |  to  | 14.810 to 14.810 | 32 / 30 |
| n_present_sorted | 15.990 | 15.063 to 16.917 | 15.600 to 15.980 | 32 / 30 |

Subtypes on one side only: none

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 74 of 109; verdicts {'captured': 59, 'not assessable': 35, 'inconclusive': 12, 'inconclusive (estimators disagree)': 2, 'depleted': 1}

Verdicts: {'captured': 59, 'not assessable': 35, 'inconclusive': 12, 'inconclusive (estimators disagree)': 2, 'depleted': 1}. Depleted: Chandelier_1 (0.20)

Verdicts that change under the other references: {'verdict_median': 5, 'verdict_wmean_capture': 4, 'verdict_gmean': 8}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.879 | 0.830 to 0.928 | 0.854 to 0.878 | 14 / 12 |
| jaccard | 0.800 | 0.741 to 0.859 | 0.784 to 0.808 | 14 / 12 |
| n_unsorted_only | 4.100 | 2.459 to 5.741 | 4.130 to 4.940 | 14 / 12 |
| n_sorted_only | 3.340 | 1.953 to 4.727 | 2.670 to 3.240 | 14 / 12 |
| n_present_unsorted | 33.540 |  to  | 33.540 to 33.540 | 14 / 12 |
| n_present_sorted | 32.780 | 30.848 to 34.712 | 31.590 to 32.550 | 14 / 12 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.51 / 0.02 of draws sorted / unsorted), L6 IT_1 (sorted only; present in 0.92 / 0.35 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 46}


## Source f2, QC g300_p50

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.56% / 9.04% | 35.7 | 21.7 to 58.7 | 21.7 to 58.7 | True |
| 10x | endothelial | 21 | 26 | 0.02% / 0.05% | 2.9 | 1.6 to 5.3 | 1.6 to 5.3 | False |
| 10x | fibroblast | 21 | 26 | 0.01% / 0.03% | 4.3 | 2.7 to 7.0 | 2.7 to 7.0 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.01% | 2.7 | 2.0 to 3.5 | 2.0 to 3.5 | False |
| 10x | microglia | 21 | 26 | 0.14% / 3.56% | 51.4 | 26.3 to 100.2 | 26.3 to 100.2 | True |
| 10x | mural | 21 | 26 | 0.02% / 0.06% | 3.5 | 2.1 to 5.9 | 2.1 to 5.9 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.50% / 27.49% | 156.2 | 108.3 to 225.5 | 108.3 to 225.5 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.13% / 3.86% | 59.7 | 43.4 to 82.0 | 43.4 to 82.0 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.01% | 3.3 | 2.4 to 4.4 | 2.4 to 4.4 | False |
| dropseq | astrocyte | 32 | 54 | 0.81% / 8.23% | 12.4 | 9.3 to 16.4 | 9.3 to 16.4 | False |
| dropseq | endothelial | 32 | 54 | 0.15% / 0.15% | 1.7 | 1.2 to 2.5 | 1.2 to 2.5 | False |
| dropseq | fibroblast | 32 | 54 | 0.11% / 0.12% | 1.6 | 1.3 to 2.0 | 1.3 to 2.0 | False |
| dropseq | lymphoid | 32 | 54 | 0.02% / 0.04% | 2.2 | 1.6 to 3.0 | 1.6 to 3.0 | False |
| dropseq | microglia | 32 | 54 | 0.07% / 1.50% | 16.5 | 12.2 to 22.2 | 12.2 to 22.2 | True |
| dropseq | mural | 32 | 54 | 0.31% / 0.39% | 1.6 | 1.2 to 2.2 | 1.2 to 2.2 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.40% / 11.81% | 26.9 | 17.9 to 40.3 | 17.9 to 40.3 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.74% / 3.18% | 5.8 | 4.7 to 7.2 | 4.7 to 7.2 | False |
| dropseq | other_myeloid | 32 | 54 | 0.04% / 0.04% | 1.8 | 1.3 to 2.4 | 1.3 to 2.4 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.65% / 10.11% | 40.9 | 19.8 to 84.8 | 19.8 to 84.8 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.02% / 0.06% | 3.6 | 1.7 to 7.4 | 1.7 to 7.4 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.00% / 0.04% | 6.1 | 3.4 to 11.1 | 3.4 to 11.1 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.01% | 3.2 | 2.3 to 4.4 | 2.3 to 4.4 | False |
| 10x_frontal | microglia | 15 | 15 | 0.14% / 3.98% | 61.0 | 24.4 to 152.6 | 24.4 to 152.6 | True |
| 10x_frontal | mural | 15 | 15 | 0.02% / 0.07% | 5.1 | 2.8 to 9.4 | 2.8 to 9.4 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.57% / 30.66% | 160.1 | 100.2 to 255.8 | 100.2 to 255.8 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.14% / 4.05% | 61.2 | 44.0 to 85.2 | 44.0 to 85.2 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.01% | 3.5 | 2.3 to 5.3 | 2.3 to 5.3 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 35.7, "microglia": 51.4, "oligodendrocyte": 156.2, "oligodendrocyte_precursor": 59.7}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 12.4, "microglia": 16.5, "oligodendrocyte": 26.9, "oligodendrocyte_precursor": 5.8}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 40.9, "microglia": 61.0, "oligodendrocyte": 160.1, "oligodendrocyte_precursor": 61.2}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 18 of 18; verdicts {'captured': 17, 'depleted': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.1% | 617 / 644 | 0.34 | -1.54 | 0.27 to 0.45 | 0.26 to 0.46 | depleted | 0.000 | 0.30 | 6/17 |
| Sncg | 1.1% | 1,335 / 674 | 0.71 | -0.49 | 0.56 to 0.90 | 0.54 to 0.93 | captured | 0.028 | 0.62 | 4/17 |
| Vip | 6.4% | 6,619 / 3,527 | 0.72 | -0.47 | 0.63 to 0.82 | 0.61 to 0.85 | captured | 0.000 | 0.63 | 2/17 |
| Sst Chodl | 0.1% | 177 / 91 | 0.74 | -0.43 | 0.55 to 1.00 | 0.55 to 1.01 | captured | 0.127 | 0.65 | 2/17 |
| Pax6 | 0.6% | 700 / 348 | 0.75 | -0.41 | 0.60 to 0.95 | 0.59 to 0.96 | captured | 0.071 | 0.66 | 3/17 |
| Sst | 5.1% | 5,327 / 3,093 | 0.77 | -0.39 | 0.67 to 0.88 | 0.65 to 0.90 | captured | 0.003 | 0.67 | 0/17 |
| Lamp5 | 3.0% | 3,644 / 1,703 | 0.91 | -0.14 | 0.82 to 1.00 | 0.82 to 1.01 | captured | 0.127 | 0.79 | 0/17 |
| Pvalb | 7.3% | 9,651 / 4,463 | 0.95 | -0.08 | 0.89 to 1.01 | 0.88 to 1.02 | captured | 0.165 | 0.83 | 0/17 |
| L6b | 3.1% | 4,111 / 1,743 | 0.99 | -0.01 | 0.92 to 1.07 | 0.91 to 1.09 | captured | 0.924 | 0.87 | 0/17 |
| L2/3 IT | 34.5% | 44,106 / 19,827 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.87 | 0/17 |
| Lamp5 Lhx6 | 1.3% | 1,671 / 740 | 1.00 | 0.00 | 0.89 to 1.13 | 0.89 to 1.13 | captured | 1.000 | 0.88 | 0/17 |
| L5 IT | 10.2% | 14,037 / 6,061 | 1.02 | 0.03 | 0.96 to 1.09 | 0.97 to 1.08 | captured | 0.537 | 0.89 | 0/17 |
| L4 IT | 13.8% | 17,730 / 7,733 | 1.06 | 0.08 | 0.98 to 1.15 | 1.00 to 1.12 | captured | 0.211 | 0.93 | 0/17 |
| L6 CT | 3.1% | 4,238 / 1,765 | 1.07 | 0.10 | 0.97 to 1.17 | 0.99 to 1.15 | captured | 0.211 | 0.93 | 0/17 |
| L6 IT | 5.7% | 8,272 / 3,301 | 1.08 | 0.11 | 0.99 to 1.17 | 0.98 to 1.18 | captured | 0.130 | 0.94 | 0/17 |
| L5 ET | 0.4% | 574 / 247 | 1.10 | 0.13 | 0.86 to 1.40 | 0.85 to 1.42 | captured | 0.537 | 0.96 | 0/17 |
| L6 IT Car3 | 1.7% | 2,403 / 980 | 1.12 | 0.17 | 0.99 to 1.28 | 0.98 to 1.29 | captured | 0.130 | 0.98 | 0/17 |
| L5/6 NP | 1.6% | 2,411 / 965 | 1.14 | 0.20 | 0.99 to 1.33 | 1.00 to 1.31 | captured | 0.130 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.931 | 0.883 to 0.980 | 0.911 to 0.931 | 20 / 18 |
| jaccard | 0.911 | 0.871 to 0.952 | 0.897 to 0.918 | 20 / 18 |
| n_unsorted_only | 1.080 | 0.306 to 1.854 | 1.080 to 1.400 | 20 / 18 |
| n_sorted_only | 0.360 | 0.000 to 0.989 | 0.130 to 0.360 | 20 / 18 |
| n_present_unsorted | 15.690 |  to  | 15.690 to 15.690 | 20 / 18 |
| n_present_sorted | 14.970 | 13.734 to 16.206 | 14.550 to 14.970 | 20 / 18 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.22 / 1.00 of draws sorted / unsorted)

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| Chandelier | -1.31 (-1.81 to -0.82) | -1.24 (-2.46 to -0.02) | -1.96 (-2.51 to -1.42) | -0.62 (-1.28 to 0.04) | 0.284 |
| L2/3 IT | 0.00 (-0.12 to 0.12) | 0.00 (-0.14 to 0.14) | 0.00 (-0.22 to 0.22) | 0.03 (-0.21 to 0.26) | 0.961 |
| L4 IT | 0.06 (-0.08 to 0.21) | -0.01 (-0.22 to 0.21) | 0.17 (-0.10 to 0.43) | 0.13 (-0.15 to 0.41) | 0.684 |
| L5 ET | -0.09 (-0.80 to 0.62) | 0.08 (-0.78 to 0.94) | 0.37 (-0.30 to 1.04) | 0.48 (-0.39 to 1.36) | 0.657 |
| L5 IT | -0.04 (-0.14 to 0.06) | -0.00 (-0.20 to 0.20) | 0.12 (-0.05 to 0.29) | 0.19 (0.01 to 0.37) | 0.284 |
| L5/6 NP | 0.24 (-0.04 to 0.52) | 0.09 (-0.13 to 0.31) | 0.23 (-0.36 to 0.82) | 0.02 (-0.59 to 0.63) | 0.961 |
| L6 CT | 0.09 (-0.10 to 0.28) | 0.05 (-0.35 to 0.44) | 0.14 (-0.11 to 0.38) | 0.07 (-0.21 to 0.35) | 0.961 |
| L6 IT | 0.03 (-0.18 to 0.23) | 0.21 (0.03 to 0.40) | 0.10 (-0.19 to 0.38) | 0.09 (-0.23 to 0.42) | 0.961 |
| L6 IT Car3 | 0.14 (0.01 to 0.26) | 0.18 (-0.34 to 0.71) | 0.19 (-0.24 to 0.61) | 0.07 (-0.36 to 0.51) | 0.961 |
| L6b | 0.04 (-0.17 to 0.24) | -0.10 (-0.35 to 0.14) | 0.02 (-0.15 to 0.18) | 0.01 (-0.23 to 0.24) | 0.961 |
| Lamp5 | -0.28 (-0.52 to -0.04) | 0.02 (-0.22 to 0.26) | -0.14 (-0.45 to 0.18) | 0.16 (-0.20 to 0.52) | 0.684 |
| Lamp5 Lhx6 | 0.07 (-0.29 to 0.43) | -0.10 (-0.38 to 0.17) | 0.03 (-0.36 to 0.41) | -0.01 (-0.49 to 0.46) | 0.961 |
| Pax6 | -0.24 (-0.75 to 0.27) | 0.02 (-0.32 to 0.35) | -0.87 (-1.64 to -0.10) | -0.60 (-1.45 to 0.24) | 0.438 |
| Pvalb | -0.09 (-0.25 to 0.08) | 0.02 (-0.09 to 0.13) | -0.14 (-0.39 to 0.10) | -0.03 (-0.30 to 0.24) | 0.961 |
| Sncg | -0.23 (-0.47 to 0.01) | -0.24 (-0.65 to 0.18) | -0.92 (-1.80 to -0.04) | -0.67 (-1.56 to 0.22) | 0.438 |
| Sst | -0.48 (-0.86 to -0.10) | -0.16 (-0.68 to 0.36) | -0.48 (-0.82 to -0.13) | 0.03 (-0.43 to 0.49) | 0.961 |
| Sst Chodl | -0.87 (-1.68 to -0.06) | -0.72 (-1.80 to 0.36) | 0.19 (-0.25 to 0.63) | 1.08 (0.23 to 1.94) | 0.284 |
| Vip | -0.36 (-0.66 to -0.06) | -0.14 (-0.34 to 0.05) | -0.82 (-1.20 to -0.43) | -0.43 (-0.87 to 0.02) | 0.284 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| Chandelier | 17 | 0.998 / 0.993 | 0.004 (-0.001 to 0.009) | 0.000 / 0.000 |
| L2/3 IT | 21 | 0.984 / 0.983 | 0.001 (-0.002 to 0.004) | 0.000 / 0.000 |
| L4 IT | 21 | 0.963 / 0.962 | 0.001 (-0.004 to 0.006) | 0.000 / 0.000 |
| L5 ET | 15 | 0.957 / 0.950 | 0.007 (-0.014 to 0.028) | 0.000 / 0.000 |
| L5 IT | 21 | 0.971 / 0.978 | -0.007 (-0.012 to -0.001) | 0.000 / 0.000 |
| L5/6 NP | 20 | 0.992 / 0.992 | -0.000 (-0.003 to 0.003) | 0.000 / 0.000 |
| L6 CT | 21 | 0.983 / 0.983 | -0.001 (-0.008 to 0.007) | 0.000 / 0.000 |
| L6 IT | 21 | 0.978 / 0.975 | 0.003 (-0.001 to 0.007) | 0.000 / 0.000 |
| L6 IT Car3 | 21 | 0.972 / 0.973 | -0.001 (-0.010 to 0.008) | 0.000 / 0.000 |
| L6b | 21 | 0.990 / 0.989 | 0.000 (-0.006 to 0.006) | 0.000 / 0.000 |
| Lamp5 | 21 | 0.993 / 0.993 | -0.001 (-0.004 to 0.003) | 0.000 / 0.000 |
| Lamp5 Lhx6 | 21 | 0.994 / 0.994 | 0.000 (-0.003 to 0.004) | 0.000 / 0.000 |
| Pax6 | 17 | 0.966 / 0.972 | -0.005 (-0.020 to 0.010) | 0.000 / 0.000 |
| Pvalb | 21 | 0.995 / 0.994 | 0.001 (-0.001 to 0.003) | 0.000 / 0.000 |
| Sncg | 19 | 0.961 / 0.973 | -0.012 (-0.032 to 0.008) | 0.000 / 0.000 |
| Sst | 21 | 0.990 / 0.991 | -0.001 (-0.006 to 0.004) | 0.000 / 0.000 |
| Sst Chodl | 11 | 0.957 / 0.934 | 0.023 (-0.029 to 0.074) | 0.000 / 0.000 |
| Vip | 21 | 0.993 / 0.995 | -0.002 (-0.004 to 0.000) | 0.000 / 0.000 |

### Paired, subclass, dropseq

Units 54, donors 32, units set aside 2, assessable 18 of 18; verdicts {'captured': 17, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 0.9% | 411 / 300 | 0.58 | -0.79 | 0.46 to 0.72 | 0.45 to 0.75 | inconclusive | 0.000 | 0.53 | 5/17 |
| Pax6 | 0.9% | 531 / 297 | 0.72 | -0.48 | 0.56 to 0.92 | 0.57 to 0.91 | captured | 0.047 | 0.65 | 5/17 |
| Vip | 5.3% | 3,124 / 1,726 | 0.77 | -0.38 | 0.69 to 0.86 | 0.68 to 0.88 | captured | 0.000 | 0.70 | 0/17 |
| Sst Chodl | 0.5% | 306 / 173 | 0.81 | -0.30 | 0.66 to 1.00 | 0.64 to 1.03 | captured | 0.165 | 0.74 | 0/17 |
| Sst | 5.8% | 3,624 / 1,911 | 0.84 | -0.25 | 0.78 to 0.90 | 0.76 to 0.93 | captured | 0.000 | 0.76 | 0/17 |
| Lamp5 | 2.7% | 1,825 / 871 | 0.86 | -0.22 | 0.76 to 0.97 | 0.75 to 0.97 | captured | 0.050 | 0.78 | 0/17 |
| Sncg | 2.0% | 1,402 / 651 | 0.92 | -0.11 | 0.81 to 1.05 | 0.81 to 1.06 | captured | 0.352 | 0.84 | 0/17 |
| Lamp5 Lhx6 | 1.1% | 835 / 396 | 0.97 | -0.04 | 0.79 to 1.18 | 0.77 to 1.23 | captured | 0.878 | 0.88 | 0/17 |
| Pvalb | 7.5% | 5,763 / 2,564 | 0.98 | -0.02 | 0.93 to 1.05 | 0.90 to 1.07 | captured | 0.804 | 0.89 | 0/17 |
| L6 IT | 5.2% | 3,917 / 1,623 | 0.99 | -0.01 | 0.85 to 1.16 | 0.85 to 1.16 | captured | 0.984 | 0.90 | 0/17 |
| L2/3 IT | 30.9% | 23,846 / 10,594 | 1.00 | 0.00 | 0.94 to 1.07 |  | captured | 1.000 | 0.91 | 0/17 |
| L5 ET | 1.3% | 1,034 / 483 | 1.03 | 0.04 | 0.85 to 1.23 | 0.83 to 1.27 | captured | 0.878 | 0.93 | 0/17 |
| L6b | 3.5% | 2,713 / 1,155 | 1.06 | 0.09 | 0.96 to 1.18 | 0.94 to 1.19 | captured | 0.364 | 0.96 | 0/17 |
| L5/6 NP | 2.2% | 1,768 / 747 | 1.06 | 0.09 | 0.93 to 1.22 | 0.91 to 1.24 | captured | 0.528 | 0.96 | 0/17 |
| L4 IT | 14.1% | 10,893 / 4,725 | 1.07 | 0.09 | 0.99 to 1.15 | 0.98 to 1.16 | captured | 0.181 | 0.97 | 0/17 |
| L5 IT | 9.6% | 7,531 / 2,932 | 1.09 | 0.12 | 0.99 to 1.20 | 0.99 to 1.19 | captured | 0.181 | 0.99 | 0/17 |
| L6 CT | 4.3% | 3,397 / 1,496 | 1.10 | 0.14 | 0.98 to 1.23 | 0.97 to 1.25 | captured | 0.181 | 1.00 | 0/17 |
| L6 IT Car3 | 2.4% | 2,065 / 798 | 1.10 | 0.14 | 0.98 to 1.24 | 0.98 to 1.25 | captured | 0.181 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.07837768109726115, 'max_abs_log2': 0.3694540538320056, 'n_interval_excludes_0': 0, 'n_subtypes': 18, 'median_sd_donor_null': 0.6796516702423924, 'median_sd_donor_paired': 0.47877992694733457}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.980 | 0.954 to 1.000 | 0.971 to 0.980 | 32 / 30 |
| jaccard | 0.950 | 0.934 to 0.967 | 0.947 to 0.952 | 32 / 30 |
| n_unsorted_only | 0.260 | 0.000 to 0.597 | 0.260 to 0.380 | 32 / 30 |
| n_sorted_only | 0.390 | 0.143 to 0.637 | 0.300 to 0.390 | 32 / 30 |
| n_present_unsorted | 12.460 |  to  | 12.460 to 12.460 | 32 / 30 |
| n_present_sorted | 12.590 | 12.040 to 13.140 | 12.380 to 12.590 | 32 / 30 |

Subtypes on one side only: none

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 18 of 18; verdicts {'captured': 16, 'depleted': 1, 'inconclusive': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Chandelier | 1.4% | 477 / 498 | 0.34 | -1.56 | 0.25 to 0.45 | 0.25 to 0.46 | depleted | 0.000 | 0.29 | 6/17 |
| Sst Chodl | 0.2% | 140 / 70 | 0.71 | -0.49 | 0.48 to 1.06 | 0.47 to 1.08 | inconclusive | 0.182 | 0.61 | 5/17 |
| Sst | 5.5% | 3,738 / 2,066 | 0.78 | -0.35 | 0.66 to 0.93 | 0.65 to 0.95 | captured | 0.048 | 0.67 | 1/17 |
| Sncg | 1.3% | 1,057 / 497 | 0.82 | -0.29 | 0.69 to 0.97 | 0.68 to 0.99 | captured | 0.067 | 0.70 | 0/17 |
| Vip | 6.7% | 4,879 / 2,389 | 0.83 | -0.27 | 0.77 to 0.88 | 0.76 to 0.91 | captured | 0.000 | 0.71 | 0/17 |
| Pax6 | 0.7% | 564 / 275 | 0.86 | -0.22 | 0.73 to 1.01 | 0.73 to 1.02 | captured | 0.158 | 0.74 | 0/17 |
| Lamp5 | 3.6% | 2,751 / 1,267 | 0.90 | -0.14 | 0.79 to 1.03 | 0.78 to 1.05 | captured | 0.207 | 0.78 | 0/17 |
| Pvalb | 7.8% | 6,921 / 3,057 | 0.95 | -0.07 | 0.90 to 1.01 | 0.87 to 1.04 | captured | 0.207 | 0.82 | 0/17 |
| Lamp5 Lhx6 | 1.5% | 1,245 / 531 | 0.98 | -0.03 | 0.87 to 1.10 | 0.85 to 1.13 | captured | 0.817 | 0.84 | 0/17 |
| L2/3 IT | 30.9% | 27,772 / 11,622 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.86 | 0/17 |
| L6b | 3.7% | 3,401 / 1,403 | 1.01 | 0.02 | 0.92 to 1.11 | 0.91 to 1.12 | captured | 0.828 | 0.87 | 0/17 |
| L5 IT | 10.8% | 9,886 / 4,137 | 1.03 | 0.04 | 0.97 to 1.08 | 0.96 to 1.09 | captured | 0.456 | 0.88 | 0/17 |
| L6 IT | 6.7% | 6,321 / 2,447 | 1.05 | 0.07 | 0.95 to 1.15 | 0.95 to 1.16 | captured | 0.423 | 0.90 | 0/17 |
| L5 ET | 0.6% | 494 / 206 | 1.08 | 0.11 | 0.79 to 1.47 | 0.78 to 1.50 | captured | 0.731 | 0.93 | 0/17 |
| L5/6 NP | 1.9% | 1,800 / 700 | 1.08 | 0.11 | 0.94 to 1.25 | 0.95 to 1.23 | captured | 0.381 | 0.93 | 0/17 |
| L4 IT | 11.9% | 10,962 / 4,324 | 1.08 | 0.12 | 1.01 to 1.16 | 1.02 to 1.15 | captured | 0.067 | 0.93 | 0/17 |
| L6 CT | 3.2% | 2,984 / 1,158 | 1.09 | 0.13 | 0.99 to 1.20 | 1.01 to 1.17 | captured | 0.158 | 0.94 | 0/17 |
| L6 IT Car3 | 1.7% | 1,637 / 601 | 1.17 | 0.22 | 1.04 to 1.31 | 1.02 to 1.33 | captured | 0.054 | 1.00 | 0/17 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.922 | 0.881 to 0.962 | 0.903 to 0.922 | 14 / 12 |
| jaccard | 0.899 | 0.860 to 0.939 | 0.884 to 0.905 | 14 / 12 |
| n_unsorted_only | 1.280 | 0.616 to 1.944 | 1.280 to 1.580 | 14 / 12 |
| n_sorted_only | 0.390 | 0.000 to 0.850 | 0.220 to 0.390 | 14 / 12 |
| n_present_unsorted | 16.080 |  to  | 16.080 to 16.080 | 14 / 12 |
| n_present_sorted | 15.190 | 14.264 to 16.116 | 14.840 to 15.190 | 14 / 12 |

Subtypes on one side only: Chandelier (absent from sorted; present in 0.26 / 1.00 of draws sorted / unsorted)

10x against Drop-seq at subclass: {'agree': False, 'n_differ_bh': 1, 'n_opposite': 0, 'n_common': 18}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.0% | 29,741 / 15,283 | 0.80 | -0.33 | 0.76 to 0.83 | 0.73 to 0.87 | captured | 0.000 | 0.80 | 0/1 |
| excitatory_neuron | 74.0% | 97,882 / 42,622 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 54, donors 32, units set aside 2, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.7% | 17,821 / 8,889 | 0.84 | -0.25 | 0.81 to 0.87 | 0.78 to 0.90 | captured | 0.000 | 0.84 | 0/1 |
| excitatory_neuron | 73.3% | 57,164 / 24,553 | 1.00 | 0.00 | 0.97 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.03408140228015179, 'max_abs_log2': 0.06816280456030357, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.21947922298688766, 'median_sd_donor_paired': 0.1416657836243394}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.6% | 21,772 / 10,650 | 0.82 | -0.29 | 0.78 to 0.86 | 0.75 to 0.89 | captured | 0.000 | 0.82 | 0/1 |
| excitatory_neuron | 71.4% | 65,257 / 26,598 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}

### Paired, supertype, 10x

Units 26, donors 21, units set aside 0, assessable 76 of 109; verdicts {'captured': 60, 'not assessable': 33, 'inconclusive': 12, 'inconclusive (estimators disagree)': 3, 'depleted': 1}

Verdicts: {'captured': 60, 'not assessable': 33, 'inconclusive': 12, 'inconclusive (estimators disagree)': 3, 'depleted': 1}. Depleted: Chandelier_1 (0.25)

Verdicts that change under the other references: {'verdict_median': 8, 'verdict_wmean_capture': 3, 'verdict_gmean': 8}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.869 | 0.834 to 0.903 | 0.853 to 0.869 | 20 / 18 |
| jaccard | 0.800 | 0.769 to 0.831 | 0.792 to 0.807 | 20 / 18 |
| n_unsorted_only | 4.800 | 3.558 to 6.042 | 4.800 to 5.350 | 20 / 18 |
| n_sorted_only | 3.140 | 1.892 to 4.388 | 2.490 to 3.100 | 20 / 18 |
| n_present_unsorted | 36.200 |  to  | 36.200 to 36.200 | 20 / 18 |
| n_present_sorted | 34.540 | 32.425 to 36.655 | 33.490 to 34.470 | 20 / 18 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.56 / 0.01 of draws sorted / unsorted), Vip_4 (not assessable; present in 0.06 / 0.98 of draws sorted / unsorted)

### Paired, supertype, dropseq

Units 54, donors 32, units set aside 2, assessable 49 of 109; verdicts {'not assessable': 60, 'captured': 46, 'inconclusive': 2, 'inconclusive (estimators disagree)': 1}

Verdicts: {'not assessable': 60, 'captured': 46, 'inconclusive': 2, 'inconclusive (estimators disagree)': 1}. Depleted: 

Verdicts that change under the other references: {'verdict_median': 1, 'verdict_wmean_capture': 1, 'verdict_gmean': 1}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 19, 'donors': 15, 'median_abs_log2': 0.1590233412972805, 'max_abs_log2': 0.7711246572080759, 'n_interval_excludes_0': 5, 'n_subtypes': 49, 'median_sd_donor_null': 1.0268114190623467, 'median_sd_donor_paired': 0.7390980701925634}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.973 | 0.943 to 1.000 | 0.961 to 0.973 | 32 / 30 |
| jaccard | 0.875 | 0.846 to 0.904 | 0.872 to 0.883 | 32 / 30 |
| n_unsorted_only | 0.420 | 0.000 to 0.880 | 0.420 to 0.600 | 32 / 30 |
| n_sorted_only | 1.680 | 0.988 to 2.372 | 1.410 to 1.680 | 32 / 30 |
| n_present_unsorted | 14.840 |  to  | 14.840 to 14.840 | 32 / 30 |
| n_present_sorted | 16.100 | 15.056 to 17.144 | 15.730 to 16.100 | 32 / 30 |

Subtypes on one side only: L2/3 IT_7 (sorted only; present in 0.75 / 0.49 of draws sorted / unsorted)

### Paired, supertype, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 77 of 109; verdicts {'captured': 62, 'not assessable': 32, 'inconclusive': 12, 'inconclusive (estimators disagree)': 2, 'depleted': 1}

Verdicts: {'captured': 62, 'not assessable': 32, 'inconclusive': 12, 'inconclusive (estimators disagree)': 2, 'depleted': 1}. Depleted: Chandelier_1 (0.20)

Verdicts that change under the other references: {'verdict_median': 7, 'verdict_wmean_capture': 3, 'verdict_gmean': 9}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.879 | 0.845 to 0.913 | 0.862 to 0.878 | 14 / 12 |
| jaccard | 0.797 | 0.753 to 0.842 | 0.785 to 0.806 | 14 / 12 |
| n_unsorted_only | 4.080 | 2.959 to 5.201 | 4.130 to 4.660 | 14 / 12 |
| n_sorted_only | 3.450 | 1.883 to 5.017 | 2.730 to 3.350 | 14 / 12 |
| n_present_unsorted | 33.420 |  to  | 33.420 to 33.420 | 14 / 12 |
| n_present_sorted | 32.790 | 30.823 to 34.757 | 31.700 to 32.490 | 14 / 12 |

Subtypes on one side only: Chandelier_1 (absent from sorted; present in 0.00 / 1.00 of draws sorted / unsorted), L2/3 IT_2 (sorted only; present in 0.56 / 0.10 of draws sorted / unsorted), L5/6 NP_2 (sorted only; present in 0.61 / 0.00 of draws sorted / unsorted), L6 IT_1 (sorted only; present in 0.93 / 0.40 of draws sorted / unsorted)

10x against Drop-seq at supertype: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 46}


## Source fab, QC g300

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.52% / 9.38% | 43.4 | 25.6 to 73.6 | 25.6 to 73.6 | True |
| 10x | endothelial | 21 | 26 | 0.00% / 0.03% | 3.4 | 2.3 to 4.8 | 2.3 to 4.8 | False |
| 10x | ependymal | 21 | 26 | 0.00% / 0.01% | 2.4 | 1.8 to 3.2 | 1.8 to 3.2 | False |
| 10x | fibroblast | 21 | 26 | 0.00% / 0.02% | 3.6 | 2.5 to 5.2 | 2.5 to 5.2 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.02% | 3.6 | 2.4 to 5.4 | 2.4 to 5.4 | False |
| 10x | microglia | 21 | 26 | 0.10% / 3.52% | 72.7 | 35.0 to 150.8 | 35.0 to 150.8 | True |
| 10x | mural | 21 | 26 | 0.00% / 0.02% | 3.5 | 2.4 to 5.0 | 2.4 to 5.0 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.41% / 28.09% | 192.4 | 128.9 to 287.4 | 128.9 to 287.4 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.07% / 4.00% | 126.0 | 89.4 to 177.5 | 89.4 to 177.5 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.22% | 19.8 | 10.5 to 37.2 | 10.5 to 37.2 | True |
| dropseq | astrocyte | 32 | 54 | 0.24% / 8.55% | 53.2 | 35.1 to 80.6 | 35.1 to 80.6 | True |
| dropseq | endothelial | 32 | 54 | 0.01% / 0.04% | 2.6 | 2.0 to 3.2 | 2.0 to 3.2 | False |
| dropseq | ependymal | 32 | 54 | 0.00% / 0.00% | 2.3 | 2.0 to 2.7 | 2.0 to 2.7 | False |
| dropseq | fibroblast | 32 | 54 | 0.00% / 0.01% | 2.6 | 2.1 to 3.1 | 2.1 to 3.1 | False |
| dropseq | lymphoid | 32 | 54 | 0.00% / 0.01% | 2.5 | 2.1 to 2.9 | 2.1 to 2.9 | False |
| dropseq | microglia | 32 | 54 | 0.04% / 1.59% | 24.0 | 16.7 to 34.6 | 16.7 to 34.6 | True |
| dropseq | mural | 32 | 54 | 0.01% / 0.05% | 3.0 | 2.4 to 3.8 | 2.4 to 3.8 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.18% / 13.10% | 75.4 | 50.3 to 113.0 | 50.3 to 113.0 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.04% / 2.98% | 57.0 | 42.1 to 77.2 | 42.1 to 77.2 | True |
| dropseq | other_myeloid | 32 | 54 | 0.00% / 0.06% | 3.2 | 2.5 to 3.9 | 2.5 to 3.9 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.62% / 10.45% | 49.0 | 22.6 to 106.2 | 22.6 to 106.2 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.00% / 0.04% | 4.9 | 3.0 to 7.8 | 3.0 to 7.8 | False |
| 10x_frontal | ependymal | 15 | 15 | 0.00% / 0.01% | 2.8 | 1.8 to 4.3 | 1.8 to 4.3 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.00% / 0.03% | 5.4 | 3.3 to 8.9 | 3.3 to 8.9 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.02% | 4.5 | 2.8 to 7.2 | 2.8 to 7.2 | False |
| 10x_frontal | microglia | 15 | 15 | 0.10% / 3.94% | 99.6 | 37.1 to 267.1 | 37.1 to 267.1 | True |
| 10x_frontal | mural | 15 | 15 | 0.00% / 0.03% | 4.5 | 2.5 to 8.1 | 2.5 to 8.1 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.46% / 31.13% | 206.9 | 115.1 to 371.9 | 115.1 to 371.9 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.08% / 4.21% | 130.7 | 87.4 to 195.5 | 87.4 to 195.5 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.22% | 22.9 | 9.8 to 53.6 | 9.8 to 53.6 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 43.4, "microglia": 72.7, "oligodendrocyte": 192.4, "oligodendrocyte_precursor": 126.0}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 53.2, "microglia": 24.0, "oligodendrocyte": 75.4, "oligodendrocyte_precursor": 57.0}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 49.0, "microglia": 99.6, "oligodendrocyte": 206.9, "oligodendrocyte_precursor": 130.7}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 12 of 13; verdicts {'captured': 12, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Vip | 7.7% | 7,287 / 3,964 | 0.69 | -0.53 | 0.58 to 0.82 | 0.58 to 0.83 | captured | 0.001 | 0.45 | 2/11 |
| Sst | 5.1% | 4,793 / 2,887 | 0.76 | -0.40 | 0.67 to 0.86 | 0.64 to 0.90 | captured | 0.001 | 0.50 | 1/11 |
| Pvalb | 8.4% | 9,046 / 4,696 | 0.85 | -0.24 | 0.79 to 0.90 | 0.78 to 0.92 | captured | 0.000 | 0.55 | 1/11 |
| Lamp5 | 4.9% | 5,385 / 2,594 | 0.89 | -0.16 | 0.84 to 0.95 | 0.83 to 0.97 | captured | 0.004 | 0.58 | 1/11 |
| L2/3 IT | 37.0% | 43,130 / 19,504 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.65 | 1/11 |
| L6 CT | 3.2% | 3,973 / 1,704 | 1.03 | 0.04 | 0.94 to 1.13 | 0.94 to 1.13 | captured | 0.565 | 0.67 | 1/11 |
| L5 IT | 12.0% | 15,283 / 6,584 | 1.03 | 0.05 | 0.98 to 1.08 | 0.98 to 1.08 | captured | 0.260 | 0.67 | 1/11 |
| L6b | 2.8% | 3,595 / 1,492 | 1.04 | 0.05 | 0.94 to 1.14 | 0.94 to 1.15 | captured | 0.511 | 0.68 | 1/11 |
| L4 IT | 9.9% | 11,612 / 5,184 | 1.05 | 0.07 | 0.98 to 1.12 | 0.99 to 1.11 | captured | 0.260 | 0.68 | 1/11 |
| L6 IT | 5.8% | 7,684 / 3,062 | 1.08 | 0.11 | 0.99 to 1.18 | 0.98 to 1.20 | captured | 0.171 | 0.71 | 1/11 |
| L6 IT Car3 | 1.5% | 1,943 / 811 | 1.11 | 0.15 | 0.94 to 1.30 | 0.94 to 1.31 | captured | 0.260 | 0.72 | 1/11 |
| L5/6 NP | 1.5% | 2,206 / 863 | 1.53 | 0.62 | 1.10 to 2.14 | 1.06 to 2.22 | captured | 0.035 | 1.00 | 0/11 |
| L5 ET |  | 389 / 70 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 1.000 |  to  | 1.000 to 1.000 | 20 / 17 |
| jaccard | 0.999 | 0.997 to 1.000 | 0.999 to 1.000 | 20 / 17 |
| n_unsorted_only | 0.000 |  to  | 0.000 to 0.000 | 20 / 17 |
| n_sorted_only | 0.010 | 0.000 to 0.043 | 0.000 to 0.010 | 20 / 17 |
| n_present_unsorted | 12.000 |  to  | 12.000 to 12.000 | 20 / 17 |
| n_present_sorted | 12.010 | 11.977 to 12.043 | 12.000 to 12.010 | 20 / 17 |

Subtypes on one side only: none

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| L2/3 IT | 0.01 (-0.14 to 0.15) | 0.00 (-0.11 to 0.11) | 0.00 (-0.21 to 0.21) | -0.13 (-0.37 to 0.10) | 0.726 |
| L4 IT | 0.00 (-0.10 to 0.10) | 0.00 (-0.16 to 0.16) | 0.18 (-0.06 to 0.42) | 0.05 (-0.19 to 0.30) | 0.995 |
| L5 IT | -0.02 (-0.09 to 0.05) | 0.01 (-0.16 to 0.19) | 0.13 (-0.03 to 0.29) | 0.02 (-0.14 to 0.19) | 0.995 |
| L5/6 NP | 0.21 (-0.08 to 0.50) | 0.16 (-0.21 to 0.53) | 1.32 (0.07 to 2.57) | 0.98 (-0.28 to 2.23) | 0.549 |
| L6 CT | -0.03 (-0.15 to 0.09) | 0.06 (-0.43 to 0.56) | 0.09 (-0.12 to 0.31) | 0.00 (-0.23 to 0.23) | 0.995 |
| L6 IT | 0.02 (-0.18 to 0.21) | 0.22 (-0.00 to 0.44) | 0.12 (-0.21 to 0.46) | -0.02 (-0.38 to 0.34) | 0.995 |
| L6 IT Car3 | 0.05 (0.00 to 0.10) | 0.21 (-0.60 to 1.02) | 0.19 (-0.27 to 0.65) | 0.01 (-0.45 to 0.47) | 0.995 |
| L6b | 0.07 (-0.09 to 0.23) | -0.03 (-0.29 to 0.22) | 0.11 (-0.24 to 0.45) | -0.09 (-0.45 to 0.27) | 0.995 |
| Lamp5 | -0.22 (-0.41 to -0.03) | -0.09 (-0.25 to 0.07) | -0.15 (-0.35 to 0.04) | -0.06 (-0.30 to 0.19) | 0.995 |
| Pvalb | -0.28 (-0.37 to -0.19) | -0.10 (-0.21 to 0.01) | -0.31 (-0.52 to -0.10) | -0.16 (-0.38 to 0.06) | 0.549 |
| Sst | -0.57 (-0.94 to -0.20) | -0.18 (-0.65 to 0.28) | -0.40 (-0.71 to -0.09) | 0.04 (-0.39 to 0.48) | 0.995 |
| Vip | -0.37 (-0.70 to -0.04) | -0.21 (-0.45 to 0.03) | -0.90 (-1.42 to -0.38) | -0.65 (-1.22 to -0.09) | 0.329 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| L2/3 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L4 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5 ET | 4 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5/6 NP | 19 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 CT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 IT Car3 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6b | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Lamp5 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Pvalb | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Sst | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Vip | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |

### Paired, subclass, dropseq

Units 53, donors 32, units set aside 3, assessable 12 of 13; verdicts {'captured': 12, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Vip | 6.3% | 3,295 / 1,771 | 0.70 | -0.52 | 0.62 to 0.79 | 0.61 to 0.80 | captured | 0.000 | 0.63 | 0/11 |
| Sst | 4.6% | 2,470 / 1,280 | 0.78 | -0.35 | 0.68 to 0.90 | 0.66 to 0.93 | captured | 0.005 | 0.71 | 0/11 |
| Lamp5 | 3.8% | 2,424 / 1,079 | 0.85 | -0.23 | 0.78 to 0.93 | 0.76 to 0.95 | captured | 0.005 | 0.77 | 0/11 |
| Pvalb | 7.9% | 5,286 / 2,373 | 0.93 | -0.11 | 0.86 to 0.99 | 0.85 to 1.01 | captured | 0.075 | 0.84 | 0/11 |
| L6 IT Car3 | 1.4% | 1,046 / 401 | 0.96 | -0.06 | 0.86 to 1.07 | 0.84 to 1.09 | captured | 0.544 | 0.87 | 0/11 |
| L4 IT | 11.1% | 7,545 / 3,487 | 0.97 | -0.05 | 0.90 to 1.04 | 0.91 to 1.04 | captured | 0.515 | 0.88 | 0/11 |
| L2/3 IT | 38.9% | 28,114 / 11,807 | 1.00 | 0.00 | 0.95 to 1.05 |  | captured | 1.000 | 0.91 | 0/11 |
| L6 CT | 4.6% | 3,091 / 1,354 | 1.00 | 0.01 | 0.92 to 1.09 | 0.92 to 1.10 | captured | 1.000 | 0.91 | 0/11 |
| L5 IT | 11.4% | 8,323 / 3,281 | 1.05 | 0.07 | 0.96 to 1.14 | 0.97 to 1.13 | captured | 0.463 | 0.95 | 0/11 |
| L6 IT | 5.9% | 4,167 / 1,619 | 1.06 | 0.08 | 0.93 to 1.20 | 0.92 to 1.21 | captured | 0.515 | 0.96 | 0/11 |
| L5/6 NP | 1.9% | 1,480 / 540 | 1.09 | 0.12 | 0.97 to 1.22 | 0.96 to 1.24 | captured | 0.318 | 0.99 | 0/11 |
| L6b | 2.1% | 1,566 / 600 | 1.10 | 0.14 | 0.96 to 1.27 | 0.94 to 1.29 | captured | 0.318 | 1.00 | 0/11 |
| L5 ET |  | 111 / 20 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 16, 'donors': 13, 'median_abs_log2': 0.06147244393434731, 'max_abs_log2': 0.44095834891781394, 'n_interval_excludes_0': 1, 'n_subtypes': 12, 'median_sd_donor_null': 0.605006160303444, 'median_sd_donor_paired': 0.4055565920850104}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.996 | 0.985 to 1.000 | 0.993 to 0.996 | 32 / 30 |
| jaccard | 0.903 | 0.887 to 0.918 | 0.901 to 0.908 | 32 / 30 |
| n_unsorted_only | 0.040 | 0.000 to 0.161 | 0.040 to 0.080 | 32 / 30 |
| n_sorted_only | 1.040 | 0.822 to 1.258 | 0.960 to 1.040 | 32 / 30 |
| n_present_unsorted | 10.010 |  to  | 10.010 to 10.010 | 32 / 30 |
| n_present_sorted | 11.010 | 10.711 to 11.309 | 10.910 to 11.010 | 32 / 30 |

Subtypes on one side only: L5/6 NP (sorted only; present in 0.95 / 0.29 of draws sorted / unsorted)

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 12 of 13; verdicts {'captured': 12, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Sst | 5.5% | 3,353 / 1,947 | 0.76 | -0.39 | 0.65 to 0.89 | 0.62 to 0.94 | captured | 0.010 | 0.59 | 1/11 |
| Vip | 8.3% | 5,500 / 2,755 | 0.80 | -0.31 | 0.75 to 0.86 | 0.73 to 0.88 | captured | 0.000 | 0.63 | 1/11 |
| Pvalb | 9.2% | 6,466 / 3,264 | 0.82 | -0.28 | 0.77 to 0.88 | 0.74 to 0.91 | captured | 0.000 | 0.64 | 1/11 |
| Lamp5 | 5.8% | 4,094 / 1,934 | 0.88 | -0.19 | 0.81 to 0.95 | 0.78 to 0.98 | captured | 0.010 | 0.68 | 1/11 |
| L2/3 IT | 33.3% | 27,809 / 11,604 | 1.00 | 0.00 | 0.93 to 1.08 |  | captured | 1.000 | 0.78 | 0/11 |
| L5 IT | 12.4% | 10,608 / 4,408 | 1.03 | 0.04 | 0.97 to 1.09 | 0.96 to 1.10 | captured | 0.470 | 0.80 | 0/11 |
| L6b | 3.5% | 3,005 / 1,226 | 1.03 | 0.04 | 0.94 to 1.13 | 0.95 to 1.12 | captured | 0.607 | 0.80 | 0/11 |
| L6 IT | 6.8% | 5,920 / 2,268 | 1.03 | 0.05 | 0.92 to 1.15 | 0.93 to 1.15 | captured | 0.607 | 0.80 | 0/11 |
| L6 CT | 3.4% | 2,839 / 1,135 | 1.03 | 0.05 | 0.94 to 1.14 | 0.94 to 1.14 | captured | 0.607 | 0.81 | 0/11 |
| L4 IT | 8.2% | 6,906 / 2,785 | 1.05 | 0.07 | 1.00 to 1.11 | 0.98 to 1.13 | captured | 0.097 | 0.82 | 0/11 |
| L6 IT Car3 | 1.5% | 1,323 / 487 | 1.11 | 0.15 | 0.97 to 1.26 | 0.97 to 1.27 | captured | 0.231 | 0.86 | 0/11 |
| L5/6 NP | 1.8% | 1,660 / 644 | 1.28 | 0.36 | 0.91 to 1.81 | 0.86 to 1.90 | captured | 0.249 | 1.00 | 0/11 |
| L5 ET |  | 358 / 66 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 1.000 |  to  | 1.000 to 1.000 | 14 / 12 |
| jaccard | 0.995 | 0.983 to 1.000 | 0.995 to 0.999 | 14 / 12 |
| n_unsorted_only | 0.000 |  to  | 0.000 to 0.000 | 14 / 12 |
| n_sorted_only | 0.070 | 0.000 to 0.225 | 0.010 to 0.070 | 14 / 12 |
| n_present_unsorted | 12.000 |  to  | 12.000 to 12.000 | 14 / 12 |
| n_present_sorted | 12.070 | 11.915 to 12.225 | 12.010 to 12.070 | 14 / 12 |

Subtypes on one side only: none

10x against Drop-seq at subclass: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 12}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.1% | 26,513 / 14,141 | 0.78 | -0.37 | 0.74 to 0.81 | 0.71 to 0.85 | captured | 0.000 | 0.78 | 0/1 |
| excitatory_neuron | 73.9% | 89,815 / 39,275 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 53, donors 32, units set aside 3, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 22.6% | 13,478 / 6,503 | 0.82 | -0.29 | 0.78 to 0.85 | 0.75 to 0.89 | captured | 0.000 | 0.82 | 0/1 |
| excitatory_neuron | 77.4% | 55,443 / 23,109 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 16, 'donors': 13, 'median_abs_log2': 0.021003368864339924, 'max_abs_log2': 0.04200673772867985, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.3134320539878083, 'median_sd_donor_paired': 0.16921867837948562}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.8% | 19,415 / 9,900 | 0.79 | -0.34 | 0.75 to 0.83 | 0.72 to 0.87 | captured | 0.000 | 0.79 | 0/1 |
| excitatory_neuron | 71.2% | 60,428 / 24,624 | 1.00 | 0.00 | 0.95 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}


## Source fab, QC g500

### Positive control

| stratum | class | donors | units | share sorted / unsorted | fold depletion vs neurons | 95% t (fold) | 95% jackknife (fold) | passes tenfold |
|---|---|---|---|---|---|---|---|---|
| 10x | astrocyte | 21 | 26 | 0.52% / 9.36% | 42.9 | 25.1 to 73.3 | 25.1 to 73.3 | True |
| 10x | endothelial | 21 | 26 | 0.00% / 0.03% | 3.2 | 2.3 to 4.6 | 2.3 to 4.6 | False |
| 10x | ependymal | 21 | 26 | 0.00% / 0.01% | 2.4 | 1.8 to 3.2 | 1.8 to 3.2 | False |
| 10x | fibroblast | 21 | 26 | 0.00% / 0.02% | 3.5 | 2.5 to 4.9 | 2.5 to 4.9 | False |
| 10x | lymphoid | 21 | 26 | 0.00% / 0.01% | 3.4 | 2.3 to 4.9 | 2.3 to 4.9 | False |
| 10x | microglia | 21 | 26 | 0.09% / 3.31% | 66.9 | 32.6 to 137.0 | 32.6 to 137.0 | True |
| 10x | mural | 21 | 26 | 0.00% / 0.02% | 3.4 | 2.4 to 4.8 | 2.4 to 4.8 | False |
| 10x | oligodendrocyte | 21 | 26 | 0.40% / 27.07% | 187.3 | 123.5 to 284.1 | 123.5 to 284.1 | True |
| 10x | oligodendrocyte_precursor | 21 | 26 | 0.07% / 4.01% | 122.4 | 87.5 to 171.2 | 87.5 to 171.2 | True |
| 10x | other_myeloid | 21 | 26 | 0.00% / 0.22% | 18.1 | 9.7 to 33.8 | 9.7 to 33.8 | False |
| dropseq | astrocyte | 32 | 54 | 0.23% / 7.66% | 45.5 | 29.9 to 69.2 | 29.9 to 69.2 | True |
| dropseq | endothelial | 32 | 54 | 0.01% / 0.02% | 2.4 | 2.0 to 2.9 | 2.0 to 2.9 | False |
| dropseq | ependymal | 32 | 54 | 0.00% / 0.01% | 2.3 | 2.0 to 2.6 | 2.0 to 2.6 | False |
| dropseq | fibroblast | 32 | 54 | 0.00% / 0.01% | 2.5 | 2.1 to 3.0 | 2.1 to 3.0 | False |
| dropseq | lymphoid | 32 | 54 | 0.00% / 0.01% | 2.3 | 2.0 to 2.7 | 2.0 to 2.7 | False |
| dropseq | microglia | 32 | 54 | 0.03% / 1.00% | 13.9 | 9.4 to 20.6 | 9.4 to 20.6 | False |
| dropseq | mural | 32 | 54 | 0.01% / 0.04% | 2.7 | 2.2 to 3.3 | 2.2 to 3.3 | False |
| dropseq | oligodendrocyte | 32 | 54 | 0.16% / 11.42% | 65.4 | 41.5 to 103.1 | 41.5 to 103.1 | True |
| dropseq | oligodendrocyte_precursor | 32 | 54 | 0.04% / 2.60% | 47.3 | 32.7 to 68.4 | 32.7 to 68.4 | True |
| dropseq | other_myeloid | 32 | 54 | 0.00% / 0.05% | 2.8 | 2.3 to 3.5 | 2.3 to 3.5 | False |
| 10x_frontal | astrocyte | 15 | 15 | 0.61% / 10.53% | 48.1 | 22.3 to 103.7 | 22.3 to 103.7 | True |
| 10x_frontal | endothelial | 15 | 15 | 0.00% / 0.04% | 4.4 | 2.9 to 6.8 | 2.9 to 6.8 | False |
| 10x_frontal | ependymal | 15 | 15 | 0.00% / 0.01% | 2.8 | 1.9 to 4.3 | 1.9 to 4.3 | False |
| 10x_frontal | fibroblast | 15 | 15 | 0.00% / 0.02% | 5.2 | 3.3 to 8.2 | 3.3 to 8.2 | False |
| 10x_frontal | lymphoid | 15 | 15 | 0.00% / 0.02% | 4.4 | 2.8 to 6.9 | 2.8 to 6.9 | False |
| 10x_frontal | microglia | 15 | 15 | 0.10% / 3.71% | 88.7 | 33.8 to 232.4 | 33.8 to 232.4 | True |
| 10x_frontal | mural | 15 | 15 | 0.00% / 0.03% | 4.3 | 2.5 to 7.4 | 2.5 to 7.4 | False |
| 10x_frontal | oligodendrocyte | 15 | 15 | 0.45% / 29.98% | 203.5 | 111.1 to 372.8 | 111.1 to 372.8 | True |
| 10x_frontal | oligodendrocyte_precursor | 15 | 15 | 0.08% / 4.23% | 125.8 | 85.4 to 185.5 | 85.4 to 185.5 | True |
| 10x_frontal | other_myeloid | 15 | 15 | 0.00% / 0.21% | 20.7 | 8.9 to 48.4 | 8.9 to 48.4 | False |

Summary: {"10x": {"units": 26, "donors": 21, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 42.9, "microglia": 66.9, "oligodendrocyte": 187.3, "oligodendrocyte_precursor": 122.4}}, "dropseq": {"units": 54, "donors": 32, "units_set_aside": 2, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": false, "fold_depletion": {"astrocyte": 45.5, "microglia": 13.9, "oligodendrocyte": 65.4, "oligodendrocyte_precursor": 47.3}}, "10x_frontal": {"units": 15, "donors": 15, "units_set_aside": 0, "glia_found": ["astrocyte", "microglia", "oligodendrocyte", "oligodendrocyte_precursor"], "pass": true, "fold_depletion": {"astrocyte": 48.1, "microglia": 88.7, "oligodendrocyte": 203.5, "oligodendrocyte_precursor": 125.8}}}

### Paired, subclass, 10x

Units 26, donors 21, units set aside 0, assessable 12 of 13; verdicts {'captured': 12, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Vip | 7.7% | 7,254 / 3,936 | 0.69 | -0.53 | 0.58 to 0.82 | 0.58 to 0.83 | captured | 0.001 | 0.45 | 2/11 |
| Sst | 5.0% | 4,781 / 2,858 | 0.76 | -0.39 | 0.67 to 0.87 | 0.65 to 0.90 | captured | 0.001 | 0.50 | 1/11 |
| Pvalb | 8.4% | 9,024 / 4,677 | 0.84 | -0.25 | 0.79 to 0.90 | 0.78 to 0.92 | captured | 0.000 | 0.55 | 1/11 |
| Lamp5 | 4.9% | 5,370 / 2,586 | 0.89 | -0.17 | 0.83 to 0.95 | 0.82 to 0.96 | captured | 0.003 | 0.58 | 1/11 |
| L2/3 IT | 37.0% | 43,055 / 19,383 | 1.00 | 0.00 | 0.94 to 1.06 |  | captured | 1.000 | 0.65 | 1/11 |
| L5 IT | 12.0% | 15,280 / 6,577 | 1.03 | 0.04 | 0.98 to 1.08 | 0.98 to 1.08 | captured | 0.290 | 0.67 | 1/11 |
| L6 CT | 3.2% | 3,970 / 1,694 | 1.03 | 0.05 | 0.94 to 1.13 | 0.94 to 1.13 | captured | 0.518 | 0.67 | 1/11 |
| L6b | 2.9% | 3,595 / 1,492 | 1.03 | 0.05 | 0.94 to 1.14 | 0.94 to 1.14 | captured | 0.518 | 0.68 | 1/11 |
| L4 IT | 9.9% | 11,610 / 5,174 | 1.05 | 0.06 | 0.98 to 1.12 | 0.99 to 1.11 | captured | 0.286 | 0.68 | 1/11 |
| L6 IT | 5.8% | 7,684 / 3,062 | 1.08 | 0.11 | 0.98 to 1.18 | 0.97 to 1.19 | captured | 0.200 | 0.70 | 1/11 |
| L6 IT Car3 | 1.5% | 1,942 / 810 | 1.10 | 0.14 | 0.94 to 1.30 | 0.94 to 1.30 | captured | 0.290 | 0.72 | 1/11 |
| L5/6 NP | 1.5% | 2,201 / 859 | 1.53 | 0.61 | 1.10 to 2.14 | 1.06 to 2.22 | captured | 0.036 | 1.00 | 0/11 |
| L5 ET |  | 389 / 70 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 1.000 |  to  | 1.000 to 1.000 | 20 / 17 |
| jaccard | 0.999 | 0.997 to 1.000 | 0.999 to 1.000 | 20 / 17 |
| n_unsorted_only | 0.000 |  to  | 0.000 to 0.000 | 20 / 17 |
| n_sorted_only | 0.010 | 0.000 to 0.043 | 0.000 to 0.010 | 20 / 17 |
| n_present_unsorted | 12.000 |  to  | 12.000 to 12.000 | 20 / 17 |
| n_present_sorted | 12.010 | 11.977 to 12.043 | 12.000 to 12.010 | 20 / 17 |

Subtypes on one side only: none

By pathology group (log2 relative capture, 95% t interval):

| subtype | low | intermediate | high | high_minus_low | q high-low |
|---|---|---|---|---|---|
| L2/3 IT | 0.01 (-0.14 to 0.16) | 0.00 (-0.11 to 0.11) | 0.00 (-0.21 to 0.21) | -0.13 (-0.37 to 0.10) | 0.721 |
| L4 IT | 0.00 (-0.10 to 0.10) | -0.00 (-0.16 to 0.15) | 0.18 (-0.06 to 0.41) | 0.05 (-0.20 to 0.30) | 0.990 |
| L5 IT | -0.02 (-0.09 to 0.05) | 0.01 (-0.17 to 0.18) | 0.13 (-0.03 to 0.29) | 0.02 (-0.14 to 0.19) | 0.990 |
| L5/6 NP | 0.21 (-0.08 to 0.50) | 0.16 (-0.24 to 0.55) | 1.32 (0.07 to 2.57) | 0.98 (-0.27 to 2.24) | 0.546 |
| L6 CT | -0.03 (-0.14 to 0.09) | 0.07 (-0.43 to 0.57) | 0.10 (-0.12 to 0.32) | -0.00 (-0.23 to 0.23) | 0.990 |
| L6 IT | 0.01 (-0.18 to 0.21) | 0.21 (-0.02 to 0.44) | 0.12 (-0.21 to 0.45) | -0.02 (-0.37 to 0.34) | 0.990 |
| L6 IT Car3 | 0.05 (-0.01 to 0.10) | 0.20 (-0.61 to 1.02) | 0.19 (-0.27 to 0.65) | 0.02 (-0.44 to 0.47) | 0.990 |
| L6b | 0.07 (-0.09 to 0.23) | -0.04 (-0.31 to 0.22) | 0.10 (-0.24 to 0.45) | -0.09 (-0.45 to 0.27) | 0.990 |
| Lamp5 | -0.23 (-0.42 to -0.04) | -0.11 (-0.28 to 0.06) | -0.16 (-0.36 to 0.04) | -0.06 (-0.31 to 0.19) | 0.990 |
| Pvalb | -0.28 (-0.37 to -0.19) | -0.11 (-0.21 to -0.00) | -0.31 (-0.52 to -0.10) | -0.16 (-0.37 to 0.06) | 0.546 |
| Sst | -0.56 (-0.93 to -0.20) | -0.16 (-0.65 to 0.32) | -0.41 (-0.71 to -0.10) | 0.03 (-0.40 to 0.46) | 0.990 |
| Vip | -0.38 (-0.71 to -0.05) | -0.21 (-0.44 to 0.01) | -0.89 (-1.41 to -0.37) | -0.64 (-1.21 to -0.07) | 0.362 |

Classifier confidence by fraction:

| subtype | donors | mean probability sorted / unsorted | difference (95%) | share below 0.5 sorted / unsorted |
|---|---|---|---|---|
| L2/3 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L4 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5 ET | 4 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L5/6 NP | 19 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 CT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 IT | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6 IT Car3 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| L6b | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Lamp5 | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Pvalb | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Sst | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |
| Vip | 21 | 0.000 / 0.000 | 0.000 (0.000 to 0.000) | 0.000 / 0.000 |

### Paired, subclass, dropseq

Units 53, donors 32, units set aside 3, assessable 12 of 13; verdicts {'captured': 12, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Vip | 6.3% | 3,187 / 1,726 | 0.70 | -0.51 | 0.62 to 0.80 | 0.62 to 0.81 | captured | 0.000 | 0.63 | 0/11 |
| Sst | 4.5% | 2,322 / 1,213 | 0.78 | -0.36 | 0.68 to 0.89 | 0.67 to 0.91 | captured | 0.005 | 0.70 | 0/11 |
| Lamp5 | 3.9% | 2,353 / 1,054 | 0.85 | -0.23 | 0.78 to 0.93 | 0.77 to 0.95 | captured | 0.005 | 0.76 | 0/11 |
| Pvalb | 7.9% | 5,067 / 2,310 | 0.92 | -0.12 | 0.86 to 0.99 | 0.84 to 1.01 | captured | 0.070 | 0.82 | 0/11 |
| L4 IT | 11.2% | 7,336 / 3,421 | 0.97 | -0.05 | 0.90 to 1.04 | 0.91 to 1.03 | captured | 0.494 | 0.87 | 0/11 |
| L6 IT Car3 | 1.4% | 1,033 / 399 | 0.97 | -0.04 | 0.87 to 1.08 | 0.86 to 1.10 | captured | 0.733 | 0.87 | 0/11 |
| L2/3 IT | 38.7% | 26,848 / 11,491 | 1.00 | 0.00 | 0.95 to 1.05 |  | captured | 1.000 | 0.89 | 0/11 |
| L6 CT | 4.6% | 3,009 / 1,326 | 1.01 | 0.01 | 0.93 to 1.10 | 0.93 to 1.09 | captured | 0.917 | 0.90 | 0/11 |
| L5 IT | 11.6% | 8,167 / 3,240 | 1.06 | 0.08 | 0.98 to 1.15 | 0.98 to 1.14 | captured | 0.285 | 0.95 | 0/11 |
| L6 IT | 6.0% | 4,118 / 1,600 | 1.08 | 0.10 | 0.95 to 1.22 | 0.94 to 1.23 | captured | 0.389 | 0.96 | 0/11 |
| L5/6 NP | 1.8% | 1,331 / 488 | 1.10 | 0.14 | 0.97 to 1.25 | 0.96 to 1.27 | captured | 0.232 | 0.99 | 0/11 |
| L6b | 2.2% | 1,564 / 599 | 1.12 | 0.16 | 0.97 to 1.29 | 0.96 to 1.31 | captured | 0.232 | 1.00 | 0/11 |
| L5 ET |  | 111 / 20 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 16, 'donors': 13, 'median_abs_log2': 0.05676872422135648, 'max_abs_log2': 0.47466194480640833, 'n_interval_excludes_0': 1, 'n_subtypes': 12, 'median_sd_donor_null': 0.5964492736935154, 'median_sd_donor_paired': 0.397647559488032}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 0.998 | 0.991 to 1.000 | 0.996 to 0.998 | 32 / 29 |
| jaccard | 0.904 | 0.873 to 0.935 | 0.903 to 0.913 | 32 / 29 |
| n_unsorted_only | 0.020 | 0.000 to 0.091 | 0.020 to 0.040 | 32 / 29 |
| n_sorted_only | 1.050 | 0.645 to 1.455 | 0.930 to 1.050 | 32 / 29 |
| n_present_unsorted | 9.830 |  to  | 9.830 to 9.830 | 32 / 29 |
| n_present_sorted | 10.860 | 10.405 to 11.315 | 10.730 to 10.860 | 32 / 29 |

Subtypes on one side only: L5/6 NP (sorted only; present in 0.78 / 0.09 of draws sorted / unsorted)

### Paired, subclass, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 12 of 13; verdicts {'captured': 12, 'not assessable': 1}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| Sst | 5.5% | 3,345 / 1,925 | 0.77 | -0.38 | 0.65 to 0.90 | 0.62 to 0.95 | captured | 0.011 | 0.60 | 1/11 |
| Vip | 8.3% | 5,476 / 2,739 | 0.80 | -0.32 | 0.75 to 0.86 | 0.73 to 0.88 | captured | 0.000 | 0.63 | 1/11 |
| Pvalb | 9.2% | 6,452 / 3,252 | 0.82 | -0.29 | 0.76 to 0.88 | 0.74 to 0.91 | captured | 0.000 | 0.64 | 1/11 |
| Lamp5 | 5.8% | 4,091 / 1,928 | 0.88 | -0.19 | 0.81 to 0.95 | 0.78 to 0.98 | captured | 0.011 | 0.68 | 1/11 |
| L2/3 IT | 33.3% | 27,760 / 11,535 | 1.00 | 0.00 | 0.93 to 1.08 |  | captured | 1.000 | 0.78 | 0/11 |
| L6b | 3.5% | 3,005 / 1,226 | 1.03 | 0.04 | 0.93 to 1.13 | 0.94 to 1.12 | captured | 0.647 | 0.80 | 0/11 |
| L5 IT | 12.4% | 10,605 / 4,401 | 1.03 | 0.04 | 0.97 to 1.09 | 0.96 to 1.10 | captured | 0.507 | 0.80 | 0/11 |
| L6 IT | 6.9% | 5,920 / 2,268 | 1.03 | 0.04 | 0.92 to 1.15 | 0.93 to 1.14 | captured | 0.647 | 0.80 | 0/11 |
| L6 CT | 3.4% | 2,836 / 1,128 | 1.04 | 0.06 | 0.94 to 1.15 | 0.94 to 1.14 | captured | 0.579 | 0.81 | 0/11 |
| L4 IT | 8.2% | 6,905 / 2,778 | 1.05 | 0.07 | 1.00 to 1.11 | 0.98 to 1.13 | captured | 0.104 | 0.82 | 0/11 |
| L6 IT Car3 | 1.5% | 1,322 / 487 | 1.10 | 0.14 | 0.97 to 1.26 | 0.96 to 1.27 | captured | 0.256 | 0.86 | 0/11 |
| L5/6 NP | 1.8% | 1,659 / 643 | 1.28 | 0.36 | 0.91 to 1.81 | 0.86 to 1.90 | captured | 0.256 | 1.00 | 0/11 |
| L5 ET |  | 358 / 66 |  |  |  |  | not assessable |  |  |  |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

Presence after rarefaction:

| statistic | estimate | jackknife 95% | leave-one-donor-out range | donors sorted / unsorted |
|---|---|---|---|---|
| coverage | 1.000 |  to  | 1.000 to 1.000 | 14 / 12 |
| jaccard | 0.992 | 0.973 to 1.000 | 0.992 to 1.000 | 14 / 12 |
| n_unsorted_only | 0.000 |  to  | 0.000 to 0.000 | 14 / 12 |
| n_sorted_only | 0.100 | 0.000 to 0.356 | 0.000 to 0.100 | 14 / 12 |
| n_present_unsorted | 12.000 |  to  | 12.000 to 12.000 | 14 / 12 |
| n_present_sorted | 12.100 | 11.844 to 12.356 | 12.000 to 12.100 | 14 / 12 |

Subtypes on one side only: none

10x against Drop-seq at subclass: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 12}

### Paired, class, 10x

Units 26, donors 21, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 26.1% | 26,431 / 14,057 | 0.78 | -0.37 | 0.74 to 0.81 | 0.71 to 0.85 | captured | 0.000 | 0.78 | 0/1 |
| excitatory_neuron | 73.9% | 89,726 / 39,122 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

### Paired, class, dropseq

Units 53, donors 32, units set aside 3, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 22.5% | 12,932 / 6,303 | 0.82 | -0.29 | 0.78 to 0.85 | 0.75 to 0.89 | captured | 0.000 | 0.82 | 0/1 |
| excitatory_neuron | 77.5% | 53,517 / 22,584 | 1.00 | 0.00 | 0.96 to 1.04 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 26, 'units_kept': 16, 'donors': 13, 'median_abs_log2': 0.019281579992276532, 'max_abs_log2': 0.038563159984553064, 'n_interval_excludes_0': 0, 'n_subtypes': 2, 'median_sd_donor_null': 0.3094338058882289, 'median_sd_donor_paired': 0.17320945939029914}

### Paired, class, 10x_frontal

Units 15, donors 15, units set aside 0, assessable 2 of 2; verdicts {'captured': 2}

| subtype | unsorted share | cells sorted / unsorted | relative capture | log2 | 95% t interval | 95% jackknife | verdict (BH) | q (RC = 1) | abs. capture at most | verdict changes / references |
|---|---|---|---|---|---|---|---|---|---|---|
| inhibitory_neuron | 28.8% | 19,366 / 9,844 | 0.79 | -0.34 | 0.75 to 0.83 | 0.72 to 0.87 | captured | 0.000 | 0.79 | 0/1 |
| excitatory_neuron | 71.2% | 60,370 / 24,533 | 1.00 | 0.00 | 0.95 to 1.05 |  | captured | 1.000 | 1.00 | 0/1 |

Verdicts that change under the other references: {'verdict_median': 0, 'verdict_wmean_capture': 0, 'verdict_gmean': 0}

Null (unsorted against unsorted): {'units_with_2plus_unsorted_libraries': 0}

10x against Drop-seq at class: {'agree': True, 'n_differ_bh': 0, 'n_opposite': 0, 'n_common': 2}
