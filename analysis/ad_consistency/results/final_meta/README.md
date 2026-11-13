# Final meta-analysis forest plot

`ad_meta_forest` is available as PDF, PNG and editable SVG. It uses the same typography, colours and transparent background as the final Sankey. Only essential labels appear on the plot. Green means expected direction with nominal P < 0.05; blue means expected direction without nominal significance. `k` is the number of contributing study estimates. Bars show 95% confidence intervals. All panels use the same axis scale and claim order.

The plot uses the completed REML random-effects meta-analyses, with modified Hartung–Knapp intervals and t(k−1) inference. The scenarios remain separate: clinical AD/control; AD plus EOAD; AD plus EOAD and preclinical pathology; and AD plus DSAD and preclinical pathology. EOAD and DSAD are never treated as independent Farrell studies. Shared controls are not double-counted within a scenario.

Six claims have a clinical AD/control meta-estimate. Nine have one after adding EOAD. Eleven have one in each expanded preclinical scenario. HSPA1A in oligodendrocytes has nominal support in all three expanded scenarios. NFKBIA in endothelium also has nominal support in the DSAD/preclinical scenario. None passes the existing panel-level FDR correction. These scenario-wise nominal tests do not correct for multiple scenarios.

The current registry has 42 claims. Thirty-one lack at least two eligible study estimates for their specified population and contrast, including all 16 new Farrell/Rodriguez claims. Those new claims have completed original and retained DE results but cannot be represented as new independent meta-estimates. `panel_coverage.csv` lists all 42 claims and availability. No new meta-models were invented for single-study claims.

This is a visual refresh of completed estimates in `expanded/results/meta_sensitivity.csv`. It is not the joint final-dataset model in the Sankey. Primary and expanded case definitions differ; the new Rodriguez paper-specific tests use a stricter original-paper sample selection than the existing broad preclinical sensitivity. Cohort overlap remains unresolved, so distinct study estimates do not prove donor independence.

`plotted_estimates.csv` contains exact numerical results and nominal support categories. `PROVENANCE.json` hashes inputs and code. Rebuild with `python analysis/ad_consistency/meta_forest.py`.
