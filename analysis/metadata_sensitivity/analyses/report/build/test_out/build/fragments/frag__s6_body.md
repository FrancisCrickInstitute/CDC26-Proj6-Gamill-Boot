**The finding being tested.** For each cell type, the genes that differ between AD and control donors in the pooled data: donor pseudobulk of the custom team's labels, limma-voom with study as a covariate, AD against control (B2 `methods.md`). In excGSE263468, 4 cell types could be tested (22–40 AD and 11–20 control donors per cell type); genes at FDR < 0.05: Glutamatergic 226 (113 higher, 113 lower in AD); Astrocyte 840 (420 higher, 420 lower in AD); Microglia (+PVM) 753 (376 higher, 377 lower in AD); T cell (+NK) 501 (250 higher, 251 lower in AD). Not tested (fewer than 3 AD or 3 control donors with 10 nuclei): Ependymal. In ALL, 5 cell types could be tested (16–46 AD and 8–23 control donors per cell type); genes at FDR < 0.05: Glutamatergic 577 (288 higher, 289 lower in AD); Astrocyte 321 (160 higher, 161 lower in AD); Microglia (+PVM) 588 (294 higher, 294 lower in AD); T cell (+NK) 894 (447 higher, 447 lower in AD); Smooth muscle 866 (433 higher, 433 lower in AD). Not tested (fewer than 3 AD or 3 control donors with 10 nuclei): Ependymal.

**Does it hold in each half?** In excGSE263468, 43 flag-and-cell-type tests were set up (each study left out counts as one flag). 1 met both criteria of the rule (Study left out: GSE327289 for Microglia (+PVM)), 21 showed no detectable effect, 12 were not separable from study and 9 not assessable. One criterion only: the replication criterion in 1 (Sex for Astrocyte), the interaction criterion in 1 (Study left out: GSE284141 for Astrocyte). With no flag mattering, about 1.1 of the 22 tested rows would meet the replication criterion by chance at the 5% level. Not separable from study in every cell type: Chemistry, Region and Sort. Not assessable in every cell type: APOE4 and PMI. In ALL, 54 flag-and-cell-type tests were set up (each study left out counts as one flag). 1 met both criteria of the rule (Age for Microglia (+PVM)), 42 showed no detectable effect, 6 were not separable from study and 5 not assessable. One criterion only: the replication criterion in 1 (Sort for Astrocyte), the interaction criterion in 1 (Region for Glutamatergic). With no flag mattering, about 2.1 of the 43 tested rows would meet the replication criterion by chance at the 5% level. The verdicts were recomputed for this report from B2's numbers with B2's rule and agree in every row.

{{insert:tab:de-headline}}

Criterion (a), replication of the full data by each half against random donor subsets of the same size, is in {{fig:de-replication}}.

{{insert:fig:de-replication}}

Criterion (b), the direct test of whether the AD effect differs between the halves, is in {{fig:de-interaction}}.

{{insert:fig:de-interaction}}

{{fig:de-verdicts}} shows every verdict; the rows behind it, with donors and the criteria met, are in {{tab:de-headline}}.

{{insert:fig:de-verdicts}}

**Caveats specific to this analysis.**

- The labels are the custom team's, made by a pipeline that saw study, sort and diagnosis; nothing here is blind. Only one team's labels were used.
- The random subsets of criterion (a) match each half's numbers of AD and control donors, not their studies; B2's study-matched permutations, which do, are its secondary null (in its tables).
- P values come from 100 draws or permutations (resolution about 0.01) and are not corrected across the 65 tested rows.
- A flag that is not separable or not assessable is untested, not robust.
