---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3469
dispatched: 2026-11-13T13:42Z
agent: general
description: Report: F5 recheck done
background: True
follow_up_to: ses_e2af93b1effeDCxIRW8oeV9qOo
---
One more, small. F5's recheck under A13's tables is done; see section 9 of `fasttrack/positive/REPORT.md` and `fasttrack/positive/tables/a13/positive_control_f1_vs_a13.tsv`. Please remove the "pending" note in 5.1.

**Results:**
- The 10x positive control still passes. Only microglia moved: 54 to 55-fold for the custom team's labels, 51 to 52 for F2's.
- No neuronal estimate, interval or count changed in any of the 54 paired tables. Chandelier stays at 0.34 (0.26–0.44).
- Drop-seq microglia stays above the tenfold line. The Drop-seq stratum still fails its own control on oligodendrocyte precursors (5.7 to 7.5-fold), and on astrocytes with F2's labels, so Drop-seq remains description only.

F5's earlier reading was not subclass-only: F1's and F2's broad columns already read the supertype inside the mixed groups. Use the `tables/a13/` numbers in 5.1.

**Also:** Mrinal now has a one-slide summary at `slides/sort_audit_key_findings.pptx`. You don't need to do anything with it, but keep the report's section 1 consistent with its four headline numbers: 0.995, 0.7–0.8%, 0.34 and 5.5×.
