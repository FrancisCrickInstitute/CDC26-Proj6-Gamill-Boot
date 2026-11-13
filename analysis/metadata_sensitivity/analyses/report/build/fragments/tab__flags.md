[]{#tbl-flags}

| Flag | Groups | Unit | Rule | Donors with a value | Studies |
|--------|------------|------|--------------------------------------------------|--------|------|
| Sex | female; male | donor | recorded sex; where not recorded, the custom team's XIST/chrY call | 184 of 184 | 7 of 7 |
| Chemistry | 10x v3; other | library | 10x v3 against any other chemistry (10x v2, Drop-seq) | 184 of 184 | 7 of 7 |
| Region | frontal; other | library | frontal = BA9, DLPFC, prefrontal, frontal (BA10); other = BA7, BA17, inferior temporal gyrus, entorhinal cortex | 184 of 184 | 7 of 7 |
| Sort | sorted; unsorted | library | sorted = GSE263468's NeuN+ fraction and all of GSE327289; nuclei-only (DAPI, DyeCycle) sorts count as unsorted | 184 of 184 | 7 of 7 |
| APOE4 | ε4 carrier; no ε4 | donor | at least one ε4 allele, none; recorded genotypes only | 83 of 184 | 3 of 7 |
| Age | ≥ median; < median | donor | at or above the pool's donor median: ALL 73.0 y, excGSE263468 72.0 y | 133 of 184 | 3 of 7 |
| PMI | ≥ median; < median | donor | at or above the pool's donor median: ALL 15.5 h, excGSE263468 26.5 h | 61 of 184 | 2 of 7 |
| Study left out | without S; S alone | donor | each study left out in turn | 184 of 184 | 7 of 7 |

: **Table 1.3.** The eight metadata flags: groups, unit, rule and coverage (all 184 donors, ALL pool).

::: {.tablenote}
Definitions are the shared ones, as B1 applied them (`analyses/metadata_structure/README.md`). A library-level flag can put one donor in both groups: in GSE263468 one donor has several libraries that differ in chemistry, region and fraction. Table file: `analyses/report/tables/tab1-3_flags.tsv`.
:::
