"""Per-cell statuses (spec 6.4) of GSE263468 against RBFOX3 (NeuN) detection (agent F3, Mrinal's request).

Inputs : --per-cell  out/a13/status_primary/per_cell_status.tsv.gz  (f3_status.py --per-cell-out)
         --rbfox3    profiles/rbfox3_per_cell.tsv.gz (F6: cell_key, rbfox3_count, total_counts_all, ...)
Output : --out rbfox3_by_status.tsv, one row per labelling x fraction x stratum x status x class:
  n, n_detected (RBFOX3 count >= 1), share_detected with Korn-Graubard interval over donors,
  rate_per_1000 = 1000 x sum(RBFOX3) / sum(total counts),
  expected_share_at_1000 = 1 - exp(-rate x 1000)                (Poisson, no overdispersion),
  expected_share_at_neuron_rate = mean over the group's nuclei of 1 - exp(-N_i x r_on), r_on the rate of the
      same labelling's on-target nuclei in the same fraction and stratum (what the group would show if it carried
      RBFOX3 like neurons, at its own depths),
  median_total_counts. Depth is F6's total_counts_all.
Descriptive only; no threshold is applied.
"""

from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f3_stats as st  # noqa: E402

OFF_STATUSES = ["confirmed", "hybrid", "unsupported", "unresolved"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-cell", required=True)
    ap.add_argument("--rbfox3", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    pc = pd.read_csv(a.per_cell, sep="\t", dtype=str, keep_default_na=False)
    rb = pd.read_csv(a.rbfox3, sep="\t", dtype={"cell_key": str}, keep_default_na=False,
                     usecols=lambda c: c in ("cell_key", "rbfox3_count", "total_counts_all"))
    rb = rb.drop_duplicates("cell_key").set_index("cell_key")
    x = pd.to_numeric(pc["cell_key"].map(rb["rbfox3_count"]), errors="coerce").to_numpy(dtype=float)
    N = pd.to_numeric(pc["cell_key"].map(rb["total_counts_all"]), errors="coerce").to_numpy(dtype=float)
    ok = np.isfinite(x) & np.isfinite(N)
    print(f"per-cell rows {len(pc):,}; with RBFOX3 {int(ok.sum()):,}", flush=True)
    labs = [c[len("status_"):] for c in pc.columns if c.startswith("status_")]
    donor = pd.Categorical(pc["donor"])
    dcode, nd = donor.codes.astype(np.int64), len(donor.categories)
    fam = pc["chemistry_family"].to_numpy()
    frac = pc["fraction"].to_numpy()
    det = (x >= 1)
    rows = []
    for lab in labs:
        status = pc[f"status_{lab}"].to_numpy()
        cls = pc[f"class_{lab}"].to_numpy()
        for fr in sorted(set(frac)):
            for sname, sm in (("all", np.ones(len(pc), bool)), ("10x", fam == "10x"), ("dropseq", fam == "dropseq")):
                base = ok & (frac == fr) & sm
                on = base & (status == "on_target")
                r_on = x[on].sum() / N[on].sum() if on.any() and N[on].sum() > 0 else np.nan
                groups = [(s_, "all_classes", base & (status == s_)) for s_ in
                          ["on_target"] + OFF_STATUSES + ["unlabelled"]]
                for k in sorted(set(cls[base & np.isin(status, OFF_STATUSES)])):
                    for s_ in OFF_STATUSES + ["any_status"]:
                        g = base & (cls == k) & (np.isin(status, OFF_STATUSES) if s_ == "any_status" else status == s_)
                        groups.append((s_, k, g))
                for s_, k, g in groups:
                    n = int(g.sum())
                    if n == 0:
                        continue
                    pr = st.clustered_proportion(np.bincount(dcode[g & det], minlength=nd), np.bincount(dcode[g], minlength=nd))
                    rate = x[g].sum() / N[g].sum() if N[g].sum() > 0 else np.nan
                    rows.append({"study": "GSE263468", "labelling": lab, "fraction": fr, "stratum": sname, "status": s_,
                                 "class": k, "n": n, "n_detected": int((g & det).sum()), "share_detected": pr["estimate"],
                                 "kg_lo": pr["kg_lo"], "kg_hi": pr["kg_hi"], "n_donors": pr["n_donors"],
                                 "rate_per_1000": 1000 * rate,
                                 "expected_share_at_1000": 1 - np.exp(-1000 * rate) if rate == rate else np.nan,
                                 "expected_share_at_neuron_rate": float(np.mean(1 - np.exp(-N[g] * r_on))) if r_on == r_on else np.nan,
                                 "on_target_rate_per_1000": 1000 * r_on, "median_total_counts": float(np.median(N[g]))})
    pd.DataFrame(rows).to_csv(a.out, sep="\t", index=False, float_format="%.6g")
    print("done", len(rows), "rows")


if __name__ == "__main__":
    main()
