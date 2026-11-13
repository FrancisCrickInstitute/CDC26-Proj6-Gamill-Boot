::: {.landscape}
[]{#tbl-objects}

| Object | Team | Pool | Nuclei | Donors | Libraries | Genes | Graph built on | Annotated from | GB | Modified (UTC) | Path under results/ |
|-----------|--------|------------|-------:|-----:|-----:|-----:|----------------|--------------|----:|--------------|----------------------------------------|
| EXC_custom | custom | excGSE263468 | 401,767 | 138 | 143 | 35,707 | X_pca_harmony (k=20) | leiden_r1 | 10.4 | 2026-11-12 21:57 | skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad |
| EXC_fable | fable5.1 | excGSE263468 | 396,375 | 138 | 143 | 34,221 | X_pca_harmony (k=15) | leiden_int_r1.0 | 9.1 | 2026-11-12 22:50 | fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad |
| EXC_clawbio | ClawBio | excGSE263468 | 355,586 | 78 | 83 | 9,614 | X_scvi (k=15) |  | 5.0 | 2026-11-13 00:14 | clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad |
| ALL_custom | custom | ALL | 831,505 | 184 | 386 | 45,019 | X_pca_harmony (k=20) | leiden_r1 | 34.8 | 2026-11-12 22:02 | skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad |
| ALL_fable | fable5.1 | ALL | 795,981 | 184 | 386 | 40,875 | X_pca_harmony (k=15) |  | 36.6 | 2026-11-12 21:04 | fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad |

: **Table 1.1.** The pooled objects behind every analysis: one row per team and pool. All are after each team's quality control, so the teams kept different nuclei.

::: {.tablenote}
Nuclei and donors (a donor counts when it has at least one nucleus in the object) from `donor_flags.tsv`, checked equal to `object_keys.tsv`; size and modification time read on NEMO with `stat` at 2026-11-13 13:19 UTC (`inputs/nemo_object_stat.tsv`). ClawBio's ALL object (`clawbio_skill/TIER1_TIER2/data/final/`) was not present at that check, so B1's inventory covers five objects. Table file: `analyses/report/tables/tab1-1_objects.tsv`.
:::
:::
