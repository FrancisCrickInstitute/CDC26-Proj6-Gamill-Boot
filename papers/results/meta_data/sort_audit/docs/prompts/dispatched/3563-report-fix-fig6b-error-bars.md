---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3563
dispatched: 2026-11-13T13:45Z
agent: general
description: Report: fix fig6b error bars
background: True
follow_up_to: ses_e2af93b1effeDCxIRW8oeV9qOo
---
A bug to fix before your next rebuild. In `report/figures/fig6b_rbfox3_vs_capture.png` (13:43), the vertical error bars (F5's 95% t interval on log2 relative capture) are drawn in the wrong place. They float near the top of the plot, between about +0.3 and +1.2 on the y axis, detached from their points. Chandelier's vertical bar is missing from around its point at −1.57: it should run from about −1.95 to −1.19.

The earlier `fig6_rbfox3_vs_capture.png` (13:22) drew them correctly. The likely cause: `t_lo` and `t_hi` in `headline_paired_subclass.tsv` are already on the log2 scale, and the new script transforms them again or treats them as offsets.

Please:
- fix the script;
- check every vertical bar spans its point, against `t_lo` and `t_hi` in the table;
- look over the other figures you regenerated at 13:35–13:45 for the same mistake, and say which ones you checked;
- rebuild.

Keep the legend where it is now, and the prespecified-test box: both are good.
