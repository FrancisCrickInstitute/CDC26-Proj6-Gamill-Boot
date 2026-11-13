[]{#tbl-separability}

| Pool | Flag | Unit | Studies recording it | Studies with both halves × both conditions | … with ≥ 3 donors in each | Cramér's V (study × half) | Reading |
|------------|---------|-------|-------|------------------------------|-------|-------|----------------------------------------|
| ALL | Sex | donor | 7 | 5 (GSE138852, GSE263468, GSE284141, GSE303823, GSE327289) | 2 | 0.34 | separable within GSE263468 and GSE327289 |
| ALL | Chemistry | library | 7 | 1 (GSE263468) | 1 | 0.73 | separable within GSE263468 |
| ALL | Region | library | 7 | 1 (GSE263468) | 1 | 0.57 | separable within GSE263468 |
| ALL | Sort | library | 7 | 1 (GSE263468) | 1 | 0.57 | separable within GSE263468 |
| ALL | APOE4 | donor | 3 | 1 (GSE263468) | 1 | 0.20 | separable within GSE263468 |
| ALL | Age | donor | 3 | 2 (GSE263468, GSE327289) | 0 | 0.60 | separable only within GSE263468 and GSE327289, with fewer than 3 donors of a condition in a half there |
| ALL | PMI | donor | 2 | 1 (GSE263468) | 1 | 0.30 | separable within GSE263468 |
| excGSE263468 | Sex | donor | 6 | 4 (GSE138852, GSE284141, GSE303823, GSE327289) | 1 | 0.41 | separable within GSE327289 |
| excGSE263468 | Chemistry | library | 6 | 0 | 0 | 1.00 | not separable from study |
| excGSE263468 | Region | library | 6 | 0 | 0 | 1.00 | not separable from study |
| excGSE263468 | Sort | library | 6 | 0 | 0 | 1.00 | not separable from study |
| excGSE263468 | APOE4 | donor | 2 | 0 | 0 | 0.28 | not separable from study |
| excGSE263468 | Age | donor | 2 | 1 (GSE327289) | 0 | 0.86 | separable only within GSE327289, with fewer than 3 donors of a condition in a half there |
| excGSE263468 | PMI | donor | 1 | 1 (GSE284141) | 0 | NA | separable only within GSE284141, with fewer than 3 donors of a condition in a half there |

: **Table 1.5.** Which flags split along study lines.

::: {.tablenote}
A flag is separable from study only where it varies inside a study that holds both conditions: only there can a flag-by-condition interaction be told apart from a study-by-condition difference. Counts use AD and control donors with a recorded value (for library-level flags, a donor's libraries, so in GSE263468 the comparison is within donors). Cramér's V is descriptive: 1 means the half is fully determined by study. The study flag is not listed: leaving a study out is a study effect by definition. Table file: `analyses/report/tables/tab1-5_separability.tsv`.
:::
