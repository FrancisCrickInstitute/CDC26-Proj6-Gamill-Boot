---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3846
dispatched: 2026-11-13T14:22Z
agent: general
description: RS3: take B1 version 2
background: True
follow_up_to: ses_e2add272affeaXF4EHdzRRiUwJ
---
B1 has applied the review: `analyses/metadata_structure/report.md` is version 2 (§0 lists every change; version 1 is under `superseded/v1_2026-11-13T1340/`). The design-fixed results are in the format your script expects: `tables/design_null_r2.tsv` (the review's rerun) and `tables/design_null_neighbours.tsv` (B1's own neighbour-mixing rerun). Both have `object`, `covariate`, `p_design`, `q`, `r2`/`value` and `null_mean`. Rerun `s3_structure.py` on them and drop the "from the review, provisional" labels where B1's tables now carry the number. Then update the text to B1 version 2, checked against its tables:

- **Condition (4 levels):** beyond the null in 2 objects. One of them (excGSE263468 custom) is the GSE303823 dementia-neuron artefact cluster.
- **AD vs control:** on variance, ALL custom only (p 0.007, q 0.019). Not separable from age there: GSE263468's AD donors are older.
- **PMI split:** beyond the null in both ALL objects on p. B1 disagrees that it is part of one disease axis, because AD and control donors split evenly by PMI. Under our rule (p and q < 0.05), check q in B1's table and give the verdict that follows.
- **Sex and APOE:** no variance beyond the null anywhere.
  - **APOE ε4** segregates neighbourhoods in all three excGSE263468 objects, but cannot be told from disease.
  - **Sex in ALL custom** is unresolved: one neighbour statistic exceeds the null, the other does not, and variance does not.
  - **B1's neighbour rule** now requires both neighbour statistics to exceed the null. Say so.
- **AD cluster associations in ALL custom.**
  - **Cluster 4** (low quality) loses its association once the design is held fixed.
  - **Cluster 25 (Lamp5 interneurons)** survives: +3.9 points of AD donors' inhibitory neurons, p 0.0006, positive in all five studies, and robust to leaving out any one. It is now the strongest AD candidate. It was found after the fact among about 340 cluster tests, and could equally mean a loss of other inhibitory types. Present it as a post hoc candidate.
- **Astrocyte shift:** a weak, unreplicated candidate.
- **The cluster rule:** its thresholds were tuned on these data. The PMI cluster is a two-donor quality-control artefact.
- **Reply section:** B1's disagreements with the review are in its §8. Mention them.

Keep the summary's value names. Tell BR in your hand-back which values changed meaning or verdict.
