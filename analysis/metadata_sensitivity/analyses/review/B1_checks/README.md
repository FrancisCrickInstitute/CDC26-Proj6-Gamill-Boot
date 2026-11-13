# Reviewer's checks of B1 (metadata structure)

Code and outputs behind `../B1_structure_review.md`. Everything reads B1's files read-only:

- B1's extracted `obs`. These are the local copies in the session temp folder `b1/work/`, md5-identical to NEMO's `metadata_structure/work/`.
- B1's `tables/`.
- On NEMO, B1's embeddings, read through B1's own Python environment.

Nothing was written in `analyses/metadata_structure/` or in B1's NEMO folder.

| File | What it does | Where it ran |
|---|---|---|
| `rv_perm.py`, `rv_run.sh`, `rv_common.py` | Variance explained within unit with restricted permutation. It reproduces B1, then repeats each test with the library design held fixed (study × batch × chemistry × region × sort strata; donors permuted within study, or within study × batch). Library-level covariates are tested with the other two held fixed. It also gives the per-study share of the AD sum of squares and the depth slope within class, class × study and class × library | NEMO jobs 63973615–63973617 (`ncpu`, 4 CPUs, 999 permutations; output in `results/sort_audit/analyses/review/b1/out/`) for EXC custom, EXC fable5.1, ALL custom and ALL fable5.1. EXC ClawBio ran locally with 199 permutations |
| `rv_perm_all_objects.tsv` | Output of the above, five objects | |
| `astro.py` → `astro_checks.tsv`, `astro_per_donor_both_teams.tsv` | Reproduces the astrocyte test (4,999 permutations). Adds batch blocks, per-study effects, leave-one-study-out, an adjustment for the donor's oligodendrocyte share, and the cross-team correlation of per-donor shares | local |
| `astro_lodo.py` | Leave-one-donor-out for the astrocyte test, and the donors whose astrocytes fall wholly in the GFAP-high cluster (printed output only) | local |
| `astro_all2.py` | The same split in the ALL custom object (`leiden_r1.5`), tested in GSE263468's donors (printed output only; numbers in the review) | local |
| `rule_null.py` → `cluster_rule_null.tsv` | How often B1's 90% / 75% / 50% cluster rule fires for sex, condition and APOE values permuted across donors within study (200 permutations), before and after B1's nesting | local |
| `fields.py` | Which `obs` field carries the condition in each object, cross-tabulated against B1's `condition` per donor (printed output only) | local |
