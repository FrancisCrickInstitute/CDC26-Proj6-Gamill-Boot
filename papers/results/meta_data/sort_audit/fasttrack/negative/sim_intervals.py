"""Coverage of the proportion intervals in F3's regime (spec 6.6, 'the interval simulation'). Uses no data.

Donor sizes: lognormal, median 4,000 cells, log-sd 0.9 (GSE263468's NeuN fraction: 259,454 nuclei over 46 donors,
libraries 57 to 11,522). True protocol fraction p in {0.002, 0.005, 0.01, 0.02}; D in {15, 30, 46}.
Scenarios for how the off-target fraction varies between donors:
  even       donor fractions Beta with mean p, intraclass correlation 0.001
  dispersed  the same with intraclass correlation 0.01
  one_donor  every donor at p/2 except one random donor that carries the rest of an expected total of p
  quarter    a random quarter of donors at 4p - 3*(p/10), the rest at p/10
The target is p (the superpopulation fraction, Korn and Graubard 1998). Reported per scenario: coverage and
median width of Korn-Graubard, Wilson on the same n_eff, Korn-Graubard on the bias-reduced Satterthwaite n_eff,
the share of replicates in which the pooled interval would be suppressed (top donor > 0.5 of events), and
Korn-Graubard coverage among replicates not suppressed.
Output: --out TSV.
"""

from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f3_stats as st  # noqa: E402


def donor_rates(rng, scen: str, p: float, d: int) -> np.ndarray:
    if scen in ("even", "dispersed"):
        icc = 0.001 if scen == "even" else 0.01
        s = (1 - icc) / icc
        return rng.beta(p * s, (1 - p) * s, size=d)
    if scen == "one_donor":
        r = np.full(d, p / 2)
        r[rng.integers(d)] = min(1.0, p / 2 + p / 2 * d)
        return r
    if scen == "quarter":
        k = max(1, d // 4)
        r = np.full(d, p / 10)
        idx = rng.choice(d, size=k, replace=False)
        r[idx] = (p * d - (d - k) * p / 10) / k
        return np.clip(r, 0, 1)
    raise ValueError(scen)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--reps", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=20261113)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    rows = []
    for d in (15, 30, 46):
        for p in (0.002, 0.005, 0.01, 0.02):
            for scen in ("even", "dispersed", "one_donor", "quarter"):
                hit = {k: [] for k in ("kg", "wilson", "kg_bm")}
                width = {k: [] for k in hit}
                supp, hit_ns, zero = [], [], 0
                for _ in range(a.reps):
                    m = np.maximum(20, rng.lognormal(np.log(4000), 0.9, size=d).round())
                    r = donor_rates(rng, scen, p, d)
                    y = rng.binomial(m.astype(int), r)
                    if y.sum() == 0:
                        zero += 1
                        continue
                    o = st.clustered_proportion(y, m)
                    for k, (lo, hi) in {"kg": (o["kg_lo"], o["kg_hi"]), "wilson": (o["wilson_lo"], o["wilson_hi"]),
                                        "kg_bm": (o["kg_bm_lo"], o["kg_bm_hi"])}.items():
                        if lo == lo:
                            hit[k].append(lo <= p <= hi)
                            width[k].append(hi - lo)
                    supp.append(o["suppressed"])
                    if not o["suppressed"] and o["kg_lo"] == o["kg_lo"]:
                        hit_ns.append(o["kg_lo"] <= p <= o["kg_hi"])
                row = {"D": d, "p": p, "scenario": scen, "reps": a.reps, "zero_events": zero,
                       "share_suppressed": float(np.mean(supp)) if supp else np.nan,
                       "kg_coverage_not_suppressed": float(np.mean(hit_ns)) if hit_ns else np.nan}
                for k in hit:
                    row[f"{k}_coverage"] = float(np.mean(hit[k])) if hit[k] else np.nan
                    row[f"{k}_median_width"] = float(np.median(width[k])) if width[k] else np.nan
                rows.append(row)
                print(row, flush=True)
    pd.DataFrame(rows).to_csv(a.out, sep="\t", index=False, float_format="%.4g")


if __name__ == "__main__":
    main()
