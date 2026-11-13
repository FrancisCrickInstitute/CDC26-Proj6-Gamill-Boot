"""B3 follow-up, step 11: the astrocyte GFAP-high test, assembled. Verdicts by the rule fixed at 13:10Z for the
broad classes (q = p for the single response), as pre-specified at 13:40Z.

Inputs: tables/astro_models.tsv (step 10), astro_effects.tsv, astro_calibration.tsv, astro_flag_design.tsv (step 5)
Outputs: tables/astro_verdicts.tsv, tables/astro_full.md, tables/astro_flags.md
Effects: log2 odds of an astrocyte being GFAP-high (OLS on the log-ratio, t interval); the step-5 CLR effect of
"gfap" is half the log-ratio, so bootstrap intervals are doubled before conversion.
"""
import sys

import numpy as np
import pandas as pd
from scipy import stats

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
LN2 = np.log(2)
TEAM = {"cus_exc": "custom", "fab_exc": "fable5.1", "fab_exc_ieg": "fable5.1 (IEG GFAP-high counted)"}


def f(x, nd=2):
    return "–" if pd.isna(x) else f"{x:+.{nd}f}".replace("-", "−")


def fp(p):
    return "–" if pd.isna(p) else (f"{p:.3f}" if p >= 0.001 else f"{p:.0e}")


def main():
    m = pd.read_csv(f"{OUT}/tables/astro_models.tsv", sep="\t")
    e = pd.read_csv(f"{OUT}/tables/astro_effects.tsv", sep="\t")
    c = pd.read_csv(f"{OUT}/tables/astro_calibration.tsv", sep="\t")
    fd = pd.read_csv(f"{OUT}/tables/astro_flag_design.tsv", sep="\t", keep_default_na=False)
    # full data
    rows = ["| Teams' clusters | Data | AD/control donors | Log-ratio GFAP-high : other astrocytes, log2 [95% t CI], p | Share, percentage points [95% t CI], p | Quasi-binomial, log2, p |",
            "|---|---|---|---|---|---|"]
    for src in ["cus_exc", "fab_exc"]:
        for var, lab in [("primary", "sorted excluded (primary)"), ("with_sorted", "GSE327289 included (B1's setting)")]:
            g = m[(m.source == src) & (m.variant == var) & (m.analysis == "full")].set_index("model")
            out = []
            for mod, scale in [("ols_logratio", 1 / LN2), ("ols_share", 100), ("quasibinomial", 1 / LN2)]:
                r = g.loc[mod]
                q = stats.t.ppf(0.975, r.df)
                lo, hi = (r.estimate - q * r.se) * scale, (r.estimate + q * r.se) * scale
                out.append((r.estimate * scale, lo, hi, r.p))
            n = f"{int(g.iloc[0].n_ad)}/{int(g.iloc[0].n_ctrl)}"
            rows.append(f"| {TEAM[src]} | {lab} | {n} | {f(out[0][0])} [{f(out[0][1])}, {f(out[0][2])}], p={fp(out[0][3])} | "
                        f"{f(out[1][0], 1)} [{f(out[1][1], 1)}, {f(out[1][2], 1)}], p={fp(out[1][3])} | {f(out[2][0])}, p={fp(out[2][3])} |")
    open(f"{OUT}/tables/astro_full.md", "w").write("\n".join(rows) + "\n")
    # flags, by the pre-specified rule
    vrows = []
    for _, r in fd.iterrows():
        src, var, flag = r.source, r.variant, r.flag
        is_study = flag.startswith("study:")
        levels = ["without", "only"] if is_study else sorted(set(m[(m.source == src) & (m.variant == var) & (m.flag == flag) & (m.analysis == "half")].level))
        mode = "cond" if is_study else "strat"
        d = dict(source=src, team=TEAM[src], variant=var, flag=flag, halves=r.halves, assessable=r.assessable == "True" or r.assessable is True,
                 separable=r.separable == "True" or r.separable is True)
        ef = e[(e.source == src) & (e.variant == var) & (e.flag == "none") & (e.cls == "gfap")].iloc[0]
        d["full"] = 2 * ef.effect / LN2
        for i, lv in enumerate(levels, 1):
            h = m[(m.source == src) & (m.variant == var) & (m.flag == flag) & (m.level == lv) & (m.model == "ols_logratio")]
            cc = c[(c.source == src) & (c.variant == var) & (c.flag == flag) & (c.level == lv) & (c.cls == "gfap") & (c.matching == mode)]
            d[f"level{i}"] = lv
            d[f"h{i}"] = h.estimate.iloc[0] / LN2 if len(h) and h.status.iloc[0] == "ok" else np.nan
            d[f"h{i}_p"] = h.p.iloc[0] if len(h) else np.nan
            d[f"h{i}_pcal"] = cc.p_cal.iloc[0] if len(cc) else np.nan
        it = m[(m.source == src) & (m.variant == var) & (m.flag == flag) & (m.analysis == "inter")]
        ok = len(it) and it.status.iloc[0] == "ok"
        d["inter"] = it.estimate.iloc[0] / LN2 if ok else np.nan
        d["inter_p"] = it.p.iloc[0] if ok else np.nan
        pc = [d.get("h1_pcal")] if is_study else [d.get("h1_pcal"), d.get("h2_pcal")]
        cal_hit = any(pd.notna(p) and p < 0.05 for p in pc)
        if not d["assessable"]:
            v = "not assessable"
        elif not d["separable"]:
            v = "not separable"
        elif not ok:
            v = "not assessable"
        elif d["inter_p"] < 0.05 and cal_hit:
            v = "matters"
        else:
            v = "does not matter detectably"
        d["verdict"] = v
        d["note"] = ("interaction p<0.05 only" if v == "does not matter detectably" and d["inter_p"] < 0.05 else
                     "outside the random-subset range only" if v == "does not matter detectably" and cal_hit else "")
        vrows.append(d)
    v = pd.DataFrame(vrows)
    v.to_csv(f"{OUT}/tables/astro_verdicts.tsv", sep="\t", index=False)
    out = ["| Flag | Halves: AD/control donors | custom: half 1; half 2 (log2) | custom: interaction log2, p | custom: calibration p | fable5.1: half 1; half 2 | fable5.1: interaction, p | fable5.1: calibration p | Verdict (custom; fable5.1) |",
           "|---|---|---|---|---|---|---|---|---|"]
    order = ["sex", "chemistry", "region", "apoe4", "age", "pmi", "sort"] + sorted(f for f in set(v.flag) if f.startswith("study:"))
    for flag in order:
        a = v[(v.flag == flag) & (v.source == "cus_exc")]
        b = v[(v.flag == flag) & (v.source == "fab_exc")]
        if a.empty:
            continue
        a, b = a.iloc[0], b.iloc[0]
        lab = flag.replace("study:", "study left out: ") + (" (GSE327289 included)" if flag == "sort" else "")
        if a.verdict in ("not separable", "not assessable") and b.verdict == a.verdict:
            out.append(f"| {lab} | {a.halves.replace(' control', '').replace(' AD /', '/')} | | | | | | | {a.verdict} (both) |")
            continue
        pcs = lambda r: fp(r.h1_pcal) + ("" if flag.startswith("study:") else "; " + fp(r.h2_pcal))
        out.append(f"| {lab} | {a.halves.replace(' control', '').replace(' AD /', '/')} | {f(a.h1)}; {f(a.h2)} | {f(a.inter)}, p={fp(a.inter_p)} | {pcs(a)} | "
                   f"{f(b.h1)}; {f(b.h2)} | {f(b.inter)}, p={fp(b.inter_p)} | {pcs(b)} | {a.verdict}; {b.verdict} |")
    open(f"{OUT}/tables/astro_flags.md", "w").write("\n".join(out) + "\n")
    print(v[["team", "variant", "flag", "verdict", "note"]].to_string())


if __name__ == "__main__":
    main()
