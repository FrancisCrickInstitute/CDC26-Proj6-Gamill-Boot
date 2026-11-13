"""B3 step 17 (post hoc, after the review's follow-up): compare version 2's corrected fits with the same fits under a
study-level minimum of 20 nuclei (median per unit) per class (step 12 run with the argument 20). Formatting and comparison only.
Inputs: tables/corr_full.tsv, corr_full{SUF}.tsv, corr_interactions.tsv, corr_interactions{SUF}.tsv
Output: tables/mincount_comparison{SUF}.tsv, tables/md_mincount{SUF}.md
"""
import sys

import numpy as np
import pandas as pd

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SUF = sys.argv[2] if len(sys.argv) > 2 else "_studymin20"
LN2 = np.log(2)
TEAM = {"cus": "custom", "fab": "fable5.1", "cla": "ClawBio"}


def verdict(r):
    if pd.isna(r.p):
        return "not assessable"
    if r.q_within < 0.05 and r.q_pool < 0.05:
        return "matters"
    return "candidate" if r.q_within < 0.05 else "no detectable modification"


def main():
    a = pd.read_csv(f"{OUT}/tables/corr_full.tsv", sep="\t")
    b = pd.read_csv(f"{OUT}/tables/corr_full{SUF}.tsv", sep="\t")
    k = ["source", "pool", "model", "cls"]
    m = a.merge(b, on=k, suffixes=("_v2", "_min20"))
    m = m[m.model == "clr"]
    m["d"] = (m.estimate_min20 - m.estimate_v2) / LN2
    ia = pd.read_csv(f"{OUT}/tables/corr_interactions.tsv", sep="\t")
    ib = pd.read_csv(f"{OUT}/tables/corr_interactions{SUF}.tsv", sep="\t")
    for x in (ia, ib):
        x["verdict"] = x.apply(verdict, axis=1)
    ia = ia[ia.separable == True]  # noqa: E712
    j = ia.merge(ib, on=["source", "pool", "flag", "cls"], suffixes=("_v2", "_min20"))
    ch = j[j.verdict_v2 != j.verdict_min20]
    rows = ["| What | Labelling (pool) | Class | Version 2 | Study-level minimum: median ≥ 20 nuclei per unit |", "|---|---|---|---|---|"]
    for _, r in m.iterrows():
        if r.cls in ("gaba", "micro"):
            rows.append(f"| full-data effect | {TEAM[r.source[:3]]} ({r.pool}) | {r.cls} | {r.estimate_v2 / LN2:+.2f}, q={r.q_within_v2:.3f} | "
                        f"{r.estimate_min20 / LN2:+.2f}, q={r.q_within_min20:.3f} |".replace("-", "−").replace("q=0.000", "q<0.001"))
    for _, r in ch.iterrows():
        rows.append(f"| verdict change: {r.flag} | {TEAM[r.source[:3]]} ({r.pool}) | {r.cls} | {r.verdict_v2} (q {r.q_within_v2:.3f} · {r.q_pool_v2:.3f}) | "
                    f"{r.verdict_min20}" + ("" if pd.isna(r.q_within_min20) else f" (q {r.q_within_min20:.3f} · {r.q_pool_min20:.3f})") + " |")
    open(f"{OUT}/tables/md_mincount{SUF}.md", "w").write("\n".join(rows) + "\n")
    m.to_csv(f"{OUT}/tables/mincount_comparison{SUF}.tsv", sep="\t", index=False)
    print("max |change| in a full-data effect (log2):", round(m.d.abs().max(), 3), m.loc[m.d.abs().idxmax(), ["source", "cls"]].tolist())
    print(ch[["source", "pool", "flag", "cls", "verdict_v2", "verdict_min20"]].to_string())
    print(ib.verdict.value_counts().to_dict(), ia.verdict.value_counts().to_dict())


if __name__ == "__main__":
    main()
