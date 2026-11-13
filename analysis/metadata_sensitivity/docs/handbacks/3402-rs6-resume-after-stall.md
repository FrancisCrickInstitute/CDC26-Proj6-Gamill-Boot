---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3402
received: 2026-11-13T14:02Z
agent_session: ses_e2adcd6e1ffez5oyU5N0BlXd5E
state: completed
description: RS6 resume after stall
---
<subagent sessionID="ses_e2adcd6e1ffez5oyU5N0BlXd5E" state="completed" description="RS6 resume after stall">
Section 6's script is ready. Once B2's tables are in its local `tables/` folder and B2 is marked included in `analyses.json`, running `s6_de.py` produces the whole section. Until then it writes the standard "Running: B2" pending block, which I've run on the real build. The template's section 6 is already just `{{insert:frag:s6_body}}`, so it fits without changes.

**What it does**
- **Table 6.1 (`de-headline`)**: one row per pool and flag, plus one per study left out. Each row gives the donors per half, the verdict for each cell type, and the cell types that meet criterion (a) (replication) or (b) (interaction), with r, the random-subset 5th percentile and P, or the gene count, permutation 95th percentile and P. The TSV keeps every class and flag.
- **Figure 6.1 (`de-replication`)**: each tested half's r against the 5th percentile to median of the random subsets, one panel per cell type, both pools.
- **Figure 6.2 (`de-interaction`)**: genes at interaction FDR < 0.05, and π1 (the estimated share of genes with a real interaction), each against its permutation null.
- **Figure 6.3 (`de-verdicts`)**: the flag-by-cell-type verdict grid, with "one criterion only" marked a or b.
- **Section text, values and summary verdicts**: the text is drafted from the tables for now; I'll rewrite it from B2's `report.md` when it lands. The script also writes the `s6.*` values, `build/verdicts/B2.tsv` for the summary matrix and `build/plotdata/s6.tsv`.
- **Rule check**: it recomputes every verdict with B2's rule and states any disagreement in the text without overriding B2. A deliberately altered verdict was caught.

**Testing**
- I made synthetic tables in the shape of B2's raw outputs, with planted cases, and ran them through B2's own summariser. Everything is under `scripts/test_data/s6/`, with the generator `make_test_tables.py`.
- Every planted case gave the expected verdict, including those with only one criterion met. Recomputed verdicts agreed with the summariser in every row.
- Also tested: one pool missing, the optional extra items registered, and all placeholders resolving.
- To confirm the column names I read the first rows of B2's partial tables on NEMO. Nothing from them is used.

**Table formats it expects** (in `analyses/metadata_sensitivity_de/tables/`, one set per pool, `exc` and `all`)
- `verdicts_<pool>.tsv`, as B2's `05_summarise.py` writes it: `pool, class, flag, contrast, AD_A, C_A, AD_B, C_B, null_used, r_/null_med_/null_q05_/p_ {A,B}, int_nsig, int_perm_q95, int_p_nsig, int_pi1_ref, int_p_pi1, r_AB, p_r_AB, crit_a, crit_b, verdict, note`. Study rows have `flag = study` and `contrast = "leave out GSE…"`.
- `interactions_<pool>.tsv`: I use `estimable` and `perm_pi1_ref_q95`.
- `full_de_<pool>.tsv`: `n_AD, n_Control, n_sig, n_up, n_down, r_logFC_limma_edgeR, jaccard_limma_edgeR, ref_set, status`.
- `subsets_<pool>.tsv` and `crosstabs_<pool>.tsv` are listed as sources only.

B2's local `05_summarise.py` is newer than its NEMO copy: it merges the `exc2`, `all2_A` and `all2_B` runs with the sex re-runs. The report reads only the local `tables/`, so B2 has to write or copy them there.

**Changes needed in shared files**
1. **`analyses.json`**: set `B2.included` to true when B2 hands back. The script waits for that switch, so the section and the summary matrix change together.
2. **`NUMBERING` in `rcommon.py`** (optional but recommended):
   - Add `("fig", "de-full", "6", "Differential expression: the full-data AD-against-control genes per cell type, both pools")` as the first section 6 figure. It shows the finding being tested, as `comp-full` does for composition.
   - Add `("tab", "de-full-table", "A", "Differential expression: every flag, cell type and pool")`.
   - Consider moving `de-verdicts` first among the section 6 figures, so the headline figure comes first.

   The script writes the two new items as soon as they are registered (both tested), and the text follows whatever figure order is set.
3. **`check_outputs.py`** has no section 6 check. `build/plotdata/s6.tsv` (columns `figure, pool, class, flag, level, quantity, value, axis_label, x_label`) can be compared with `verdicts_<pool>.tsv` (`r_A`/`r_B`, `int_nsig`, `int_pi1_ref`) and `full_de_<pool>.tsv` (`n_sig`).
4. **`build/test_out/` is shared**: another agent's test run deleted it in the middle of mine, twice. One subfolder per section would stop that.
</subagent>
