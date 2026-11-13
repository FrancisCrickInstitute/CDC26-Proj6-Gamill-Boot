"""Step 06 (local): format the aggregated TSVs into markdown tables for report.md.

Usage (local): uv run --with pandas --with tabulate python scripts/06_report_tables.py tables/EXC_custom > tables/EXC_custom/report_tables.md
"""
import sys

import numpy as np
import pandas as pd

T = sys.argv[1]
H = pd.read_csv(f"{T}/headline.tsv", sep="\t", keep_default_na=False, na_values=[""])


def f(x, d=3):
    try:
        return f"{float(x):.{d}f}"
    except (TypeError, ValueError):
        return ""


def cell(r, m, arm):
    if pd.isna(r.get(f"{m}_{arm}")):
        return ""
    s = f(r[f"{m}_{arm}"])
    if f"{m}_{arm}_pct" in r and not pd.isna(r.get(f"{m}_{arm}_pct")):
        s += f" ({f(r[f'{m}_{arm}_null_median'])}; {f(r[f'{m}_{arm}_pct'], 0)}th)"
    return s


rows = []
for _, r in H.iterrows():
    rows.append({
        "Flag": r["flag"], "Half": r["group"], "Units": f"{int(r['n_units'])} {r['unit']}s",
        "Cells (run)": f"{int(r['n_cells']):,} ({int(r['n_cells_run']):,})" if not pd.isna(r.get("n_cells_run")) else f"{int(r['n_cells']):,}",
        "Null": f"{r.get('null_kind', '')} ×{int(r['n_null'])}" if not pd.isna(r.get("n_null")) else "",
        "AMI, H (null median; pct)": cell(r, "ami", "H"),
        "kNN pres., H (null median; pct)": cell(r, "knn_pres", "H"),
        "Mean best J, H (null median; pct)": cell(r, "mean_best_jaccard", "H"),
        "AMI, U (null median; pct)": cell(r, "ami", "U"),
        "kNN pres., U (null median; pct)": cell(r, "knn_pres", "U"),
        "Verdict (H)": r.get("verdict_H", ""), "Verdict (U)": r.get("verdict_U", ""),
        "Studies split / whole": f"{r.get('studies_split', '')} / {r.get('studies_whole', '')}",
    })
print(pd.DataFrame(rows).to_markdown(index=False))
print()
C = pd.read_csv(f"{T}/cluster_recovery.tsv", sep="\t", keep_default_na=False, na_values=[""])
C = C[C["arm"] == "H"]
sel = C[C["fate"].isin(["lost with the flag", "lost with size", "dissolved, within the null range",
                        "dissolved (no matched null)"])]
cols = ["half_id", "name", "n_in_half", "best_J", "cls", "reciprocal", "null_median_J", "null_p05_J", "J_pct", "fate"]
print(sel[cols].to_markdown(index=False))
