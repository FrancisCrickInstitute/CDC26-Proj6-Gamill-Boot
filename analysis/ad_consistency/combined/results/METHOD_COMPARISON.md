# Updated meta-analysis versus joint-model comparison

The PDF contains two pages with 11 paired claims each. Page 1 compares completed AD + EOAD + preclinical/control estimates. Page 2 uses AD + DSAD + preclinical/control. Case definitions are matched across methods within each page; the broad joint model that pools both EOAD and DSAD is not substituted for either meta-analysis.

Diamonds show REML random-effects meta-analysis with modified Hartung–Knapp intervals. Circles show study-region-adjusted donor/pool limma-voom. Bars are 95% intervals. All panels share the same axis limits, without interval clipping. Green means the expected direction with nominal P < 0.05; blue means the expected direction without nominal significance. FDR remains in the table. No models were rerun for this update.

The expanded meta-analysis now supports 11 paired claims, versus six in the earlier clinical AD/control plot. The 42-claim registry is checked in `method_comparison_coverage.csv`. The 16 new Farrell/Rodriguez claims retain their exact single-study populations and disease contrasts; they have no eligible multi-study meta-estimates. They must not be added as independent replications. Their original/retained tests remain in `../../added_claims/results/claim_effects.csv`.

Among the 11 plotted claims, nominal support is 1 meta / 7 joint on the EOAD page, and 2 meta / 8 joint on the DSAD page. This does not show that the joint model reproduces seven or eight results independently. Study coverage differs between methods, individual-study gene filtering can exclude estimates, and study-level intervals are wider. Cohort overlap remains unresolved. None of these meta-estimates passes the existing panel FDR.

`method_comparison.csv` contains all 44 plotted estimates, their studies, effects, intervals, nominal P and FDR. `method_comparison_provenance.json` hashes the inputs. The clinical AD/control tables and `joint_summary.csv` retain their earlier meaning. The old six-claim figure is preserved in Git history. The first page is exported as `ad_meta_vs_joint.png/svg`; the second as `ad_meta_vs_joint_DSAD.png/svg`.

Rebuild with `python analysis/ad_consistency/combined/report.py`.

## Slide version

`ad_meta_vs_joint_slides.pdf` has two 16:9 pages, one per scenario. Each page uses one aligned forest plot, larger labels and paired diamond/circle markers. The slides show only claims whose expected-direction nominal support differs between meta and joint analysis: six per scenario. Each is direction-only in meta-analysis and nominally supported in joint analysis. Complete confidence intervals remain visible. The selection compares the two estimators; it does not compare old and new dataset versions. The full 11-claim comparison remains in the detailed report. Dense numerical annotations are reserved for the detailed report above. PNG and editable SVG exports are `ad_meta_vs_joint_slide_EOAD` and `ad_meta_vs_joint_slide_DSAD`. Rebuild with `python analysis/ad_consistency/combined/slide_comparison.py`. The input is the same verified `method_comparison.csv`; no statistical estimates change. The selected rows are saved as `changed_comparison_AD_EOAD_preclinical.csv` and `changed_comparison_AD_DSAD_preclinical.csv`.
