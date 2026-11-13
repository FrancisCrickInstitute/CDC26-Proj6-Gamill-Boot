---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3923
received: 2026-11-13T14:12Z
agent_session: ses_e2ac7b322ffeeWYY1as2VvxnRr
state: completed
description: Report: add F8 and F3 finals
---
<subagent sessionID="ses_e2ac7b322ffeeWYY1as2VvxnRr" state="completed" description="Report: add F8 and F3 finals">
F8 is folded into the report and the report is rebuilt. F3's sensitivity analyses aren't in yet, so I stopped there.

**Build:** `REPORT.pdf` is now 75 pages (up from 67) with 14 figures. The PDF has 14 images, the HTML has 14 data URIs, and all 14 figures referenced in `REPORT.md` are embedded.

**The 5.7 headline as the report states it:** "Chandelier cells: the label-free check agrees, so they were missed by the sort."
- Chandelier capture is 0.29 (0.23 to 0.38) in the primary analysis and 0.31 to 0.39 in four others, against F5's label-based 0.34.
- The report says "about 0.3 to 0.4, against a null of about 0.9 to 1.1", not an exact 95% interval, because in the shuffles 8 of 30 intervals excluded 1 against about 1.5 expected.
- Chandelier capture doesn't follow library depth.
- No other subclass shows a loss once depth is removed: the 257 apparent losses were a sequencing-depth artefact. With depth removed, Sst, Sncg, Pax6 and Vip come back at 0.75 to 0.85, inside the twofold margin.
- The marker prediction is credited to F6 rather than repeating F8's "pending": RBFOX3 doesn't significantly predict capture (Spearman 0.35, p = 0.083), but chandelier cells have the lowest RBFOX3.

**Other updates:**
- **New figure:** Figure 8 in 5.7, made by `figures/scripts/fig8_neighbourhood.py` from tables copied into `data/f8/`. It has three panels: the chandelier forest plot with shuffle values, library depth against capture per unit, and capture per subclass from F5's labels, F8's own embedding and F8's depth-capped embedding. It's numbered 8 even though it comes before Figures 6 and 7, because `build_report.py` already expected it and `docs/prompts/dispatched/3563-report-fix-fig6b-error-bars.md` refers to `fig6b` by name.
- **Section 1:** chandelier "missed by the sort" is now under "Now settled", with F8's caveats. The RBFOX3-is-transcript point stays under "Not yet settled". The headline numbers still match the slide (0.995, 0.7 to 0.8%, 0.34 confirmed at 0.29, 5.5-fold).
- **Status table, section 6 and 7:** F8 is marked Done. Section 6 has new paragraphs on depth as a confounder, F8's narrow intervals and the label-defined neuron set. Sections 7.1 to 7.3 now carry F8's rules, tools and job IDs.
- **Other files:** `00_collect_data.sh` now copies F8's tables. The appendix's F8 part now has four short tables instead of every F8 table in raw form. `README.md` is updated to match.

Two of F8's analyses that its own report table leaves out are disclosed in 5.7 and Figure 8a. The second embedding at the smaller neighbourhood size (k = 50) "does not agree" by F8's rule, although its estimate is 0.27, because fewer than half its chandelier neighbourhoods pass the significance cut. Separately, the depth-capped embedding puts Lamp5 Lhx6 at 0.80 against F5's 0.99.

**Not done:** F3's `REPORT.md` (13:44) and `tidy/` haven't changed. Its section 8 still lists job 63973544 as running, and there's no section on the comparison against unsorted studies or the 1/99 and 10/90 quantile settings. Section 4 is still marked pending. Tell me when F3 lands.
</subagent>
