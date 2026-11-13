---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3426
dispatched: 2026-11-13T14:04Z
agent: general
description: BS1: more B1 discrepancies
background: True
follow_up_to: ses_e2adcad79ffeoleZp4BMXVgbYl
---
More for your B1 review. While writing section 3, RS3 found these discrepancies between B1's tables and its report. Verify each and include the ones that hold.

1. **PMI cluster.** The defined cluster (custom excGSE263468 cluster 4) is 60% GSE284141, not all of it, and only those nuclei carry a PMI value. Its expected share differs between B1's two tables: 54% in `clusters_defined_by_metadata.tsv`, 94% in `cluster_composition_all.tsv`. At 94% it would fail the rule's 75% limit.
2. **Mixing.** The report says mixing agrees with the variance ranking "in order and direction". The plain mixing ratio puts donor and library among the most mixed. Eight mixing tests fall below their null where the variance test does not, four with q < 0.05: sex in ALL custom (q = 0.002); APOE and age in excGSE263468 custom; AD vs control in ALL fable5.1.
3. **Donor-defined clusters.** The report says each one's best match in another team has Jaccard ≤ 0.06. ClawBio clusters 27 and 28 reach 0.18, and lie 99% and 96% inside custom's GFAP-high astrocyte cluster.
4. **ClawBio astrocytes.** The report says one astrocyte cluster. ClawBio has one large and three small.
5. **Two AD associations missing from the report**, both q = 0.035 in ALL custom: cluster 4 (low-quality/mixed) and cluster 25 (Lamp5).
6. **NeuN sort.** The report says sorted and unsorted nuclei "mix more than chance". They mix more than the null predicts, but less than chance.

Finish within about 30 minutes if you can.
