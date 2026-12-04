"""F5 step 6: the positive control and the neuronal results, F1's provisional class reading against A13's.

Usage: python 06_compare_a13.py --old f1_provisional/tables --new tables/a13 --out tables/a13
Writes positive_control_f1_vs_a13.tsv and neuronal_unchanged_check.tsv into --out.
"""
import argparse
import os

import numpy as np
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    pcs, neu = [], []
    for src in ("cus", "f2"):
        for qc in ("g300", "g500", "g300_p50"):
            od, nd = os.path.join(a.old, src, qc, "paired"), os.path.join(a.new, src, qc, "paired")
            if not (os.path.isdir(od) and os.path.isdir(nd)):
                continue
            o = pd.read_csv(os.path.join(od, "positive_control.tsv"), sep="\t")
            n = pd.read_csv(os.path.join(nd, "positive_control.tsv"), sep="\t")
            m = o.merge(n, on=["stratum", "class"], how="outer", suffixes=("_f1", "_a13"))
            m.insert(0, "qc", qc)
            m.insert(0, "source", src)
            pcs.append(m[["source", "qc", "stratum", "class", "n_donors_f1", "n_donors_a13", "n_sorted_f1",
                          "n_sorted_a13", "n_unsorted_f1", "n_unsorted_a13", "fold_depletion_f1",
                          "fold_depletion_a13", "t_lo_a13", "t_hi_a13", "jk_lo_a13", "jk_hi_a13",
                          "pass_tenfold_f1", "pass_tenfold_a13"]])
            for f in sorted(os.listdir(od)):
                if not (f.startswith("paired_") and f.endswith(".tsv")):
                    continue
                if not os.path.exists(os.path.join(nd, f)):
                    continue
                x = pd.read_csv(os.path.join(od, f), sep="\t", keep_default_na=False)
                y = pd.read_csv(os.path.join(nd, f), sep="\t", keep_default_na=False)
                mm = x.merge(y, on="label", how="outer", suffixes=("_f1", "_a13"), indicator=True)
                diffs = {}
                for c in ("log2_rc", "t_lo", "t_hi", "jk_lo", "jk_hi", "n_sorted", "n_unsorted"):
                    u = pd.to_numeric(mm[f"{c}_f1"], errors="coerce")
                    v = pd.to_numeric(mm[f"{c}_a13"], errors="coerce")
                    d = np.abs(u - v)
                    diffs[f"max_abs_diff_{c}"] = float(np.nanmax(d)) if d.notna().any() else 0.0
                neu.append({"source": src, "qc": qc, "table": f, "labels_f1": len(x), "labels_a13": len(y),
                            "labels_only_one_side": int((mm["_merge"] != "both").sum()),
                            "verdicts_differ": int((mm["verdict_f1"] != mm["verdict_a13"]).sum()), **diffs})
    pc = pd.concat(pcs)
    pc.to_csv(os.path.join(a.out, "positive_control_f1_vs_a13.tsv"), sep="\t", index=False)
    nt = pd.DataFrame(neu)
    nt.to_csv(os.path.join(a.out, "neuronal_unchanged_check.tsv"), sep="\t", index=False)
    g = pc[pc["class"].isin(["oligodendrocyte", "oligodendrocyte_precursor", "microglia", "astrocyte"])]
    print(g[["source", "qc", "stratum", "class", "fold_depletion_f1", "fold_depletion_a13", "pass_tenfold_f1",
             "pass_tenfold_a13"]].round(1).to_string(index=False))
    print("neuronal tables compared:", len(nt), "| any verdict differs:", int(nt["verdicts_differ"].sum()),
          "| max |diff| log2_rc:", nt["max_abs_diff_log2_rc"].max(), "| max |diff| counts:",
          max(nt["max_abs_diff_n_sorted"].max(), nt["max_abs_diff_n_unsorted"].max()))


if __name__ == "__main__":
    main()
