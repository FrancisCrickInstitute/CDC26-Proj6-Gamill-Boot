"""F5 step 4: markdown tables for REPORT.md from the outputs of steps 2 and 3.

Usage: python 04_report_tables.py --tables tables --out report_tables.md
Reads tables/<source>/<qc>/{paired,pool}/ for every source and QC variant present.
"""
import argparse
import json
import os

import numpy as np
import pandas as pd


def f(x, d=2):
    try:
        if x is None or (isinstance(x, float) and np.isnan(x)):
            return ""
        return f"{float(x):.{d}f}"
    except (TypeError, ValueError):
        return str(x)


def rc_int(lo, hi):
    if lo == "" or hi == "" or pd.isna(lo) or pd.isna(hi):
        return ""
    return f"{2 ** float(lo):.2f} to {2 ** float(hi):.2f}"


def md(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(out)


def read(p):
    return pd.read_csv(p, sep="\t", keep_default_na=False) if os.path.exists(p) else None


def num(df, cols):
    for c in cols:
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def paired_table(t):
    t = num(t.copy(), ["log2_rc", "t_lo", "t_hi", "jk_lo", "jk_hi", "unsorted_share", "abs_capture_upper_bound",
                       "n_sorted", "n_unsorted", "n_verdict_changes", "n_references", "q_margin_t", "q_even_t",
                       "loo_min", "loo_max"])
    t = t.sort_values(["verdict", "log2_rc"], key=lambda s: s.map(
        {"depleted": 0, "inconclusive (estimators disagree)": 1, "inconclusive": 2, "captured": 3,
         "not assessable": 4}) if s.name == "verdict" else s)
    rows = []
    for _, r in t.iterrows():
        rows.append({"subtype": r["label"],
                     "unsorted share": f(100 * r["unsorted_share"], 1) + "%" if not pd.isna(r.get("unsorted_share")) else "",
                     "cells sorted / unsorted": f"{int(r['n_sorted']):,} / {int(r['n_unsorted']):,}",
                     "relative capture": f(2 ** r["log2_rc"]) if not pd.isna(r["log2_rc"]) else "",
                     "log2": f(r["log2_rc"]),
                     "95% t interval": rc_int(r["t_lo"], r["t_hi"]),
                     "95% jackknife": rc_int(r["jk_lo"], r["jk_hi"]),
                     "verdict (BH)": r["verdict"],
                     "q (RC = 1)": f(r.get("q_even_t"), 3),
                     "abs. capture at most": f(r["abs_capture_upper_bound"]),
                     "verdict changes / references": (f"{int(r['n_verdict_changes'])}/{int(r['n_references'])}"
                                                      if not pd.isna(r.get("n_verdict_changes")) else "")})
    return md(pd.DataFrame(rows))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = []
    for src in sorted(os.listdir(a.tables)):
        sd = os.path.join(a.tables, src)
        if not os.path.isdir(sd):
            continue
        for qc in ["g300", "g500", "g300_p50"]:
            pdir = os.path.join(sd, qc, "paired")
            if not os.path.isdir(pdir):
                continue
            out.append(f"\n## Source {src}, QC {qc}\n")
            s = json.load(open(os.path.join(pdir, "summary.json")))
            pc = read(os.path.join(pdir, "positive_control.tsv"))
            if pc is not None:
                pc = num(pc, ["log2_rc_vs_neuron", "t_lo", "t_hi", "jk_lo", "jk_hi", "fold_depletion",
                              "sorted_share", "unsorted_share"])
                rows = []
                for _, r in pc[pc["class"] != "neuron"].iterrows():
                    rows.append({"stratum": r["stratum"], "class": r["class"], "donors": r["n_donors"],
                                 "units": r["n_units"],
                                 "share sorted / unsorted": f"{100 * r['sorted_share']:.2f}% / {100 * r['unsorted_share']:.2f}%",
                                 "fold depletion vs neurons": f(r["fold_depletion"], 1),
                                 "95% t (fold)": f"{2 ** -r['t_hi']:.1f} to {2 ** -r['t_lo']:.1f}",
                                 "95% jackknife (fold)": f"{2 ** -r['jk_hi']:.1f} to {2 ** -r['jk_lo']:.1f}",
                                 "passes tenfold": r["pass_tenfold"]})
                out.append("### Positive control\n\n" + md(pd.DataFrame(rows)) + "\n")
                out.append("Summary: " + json.dumps(s.get("positive_control"), default=str) + "\n")
            if s.get("stopped"):
                out.append(f"**STOPPED:** {s['stopped']}\n")
                continue
            for level in ["subclass", "class", "supertype"]:
                for st in ["10x", "dropseq", "10x_frontal"]:
                    t = read(os.path.join(pdir, f"paired_{level}_{st}.tsv"))
                    if t is None:
                        continue
                    info = s.get(f"{level}_{st}", {})
                    out.append(f"### Paired, {level}, {st}\n")
                    if isinstance(info, dict):
                        out.append(f"Units {info.get('units')}, donors {info.get('donors')}, units set aside "
                                   f"{info.get('units_set_aside')}, assessable {info.get('assessable')} of "
                                   f"{info.get('labels')}; verdicts {info.get('verdicts')}\n")
                    if level == "supertype":
                        t2 = num(t.copy(), ["log2_rc"])
                        vc = t2["verdict"].value_counts().to_dict()
                        dep = t2[t2["verdict"] == "depleted"]
                        out.append(f"Verdicts: {vc}. Depleted: " + ", ".join(
                            f"{l} ({2 ** v:.2f})" for l, v in zip(dep["label"], dep["log2_rc"])) + "\n")
                    else:
                        out.append(paired_table(t) + "\n")
                    # rotation summary
                    t2 = num(t.copy(), ["log2_rc"])
                    rot = [c for c in t2.columns if c.startswith("verdict_") and c not in
                           ("verdict_t_95", "verdict_jk_95", "verdict_t_bh", "verdict_jk_bh")]
                    if rot:
                        ch = {c: int(((t2[c] != t2["verdict"]) & (t2["verdict"] != "not assessable")).sum()) for c in rot}
                        out.append(f"Verdicts that change under the other references: {ch}\n")
                    if isinstance(info, dict) and info.get("null"):
                        out.append(f"Null (unsorted against unsorted): {info['null']}\n")
                    if isinstance(info, dict) and info.get("presence"):
                        pr = read(os.path.join(pdir, f"presence_{level}_{st}.tsv"))
                        if pr is not None:
                            pr = num(pr, ["estimate", "jk_lo", "jk_hi", "loo_min", "loo_max"])
                            rows = [{"statistic": r["statistic"], "estimate": f(r["estimate"], 3),
                                     "jackknife 95%": f"{f(r['jk_lo'], 3)} to {f(r['jk_hi'], 3)}",
                                     "leave-one-donor-out range": f"{f(r['loo_min'], 3)} to {f(r['loo_max'], 3)}",
                                     "donors sorted / unsorted": f"{r['n_donors_sorted']} / {r['n_donors_unsorted']}"}
                                    for _, r in pr.iterrows()]
                            out.append("Presence after rarefaction:\n\n" + md(pd.DataFrame(rows)) + "\n")
                        pl = read(os.path.join(pdir, f"presence_per_label_{level}_{st}.tsv"))
                        if pl is not None:
                            odd = pl[~pl["call"].isin(["both", "neither"])]
                            out.append("Subtypes on one side only: " + (", ".join(
                                f"{r['label']} ({r['call']}; present in {float(r['freq_present_sorted']):.2f} / "
                                f"{float(r['freq_present_unsorted']):.2f} of draws sorted / unsorted)"
                                for _, r in odd.iterrows()) or "none") + "\n")
                    pa = read(os.path.join(pdir, f"pathology_{level}_{st}.tsv"))
                    if pa is not None and level == "subclass" and st == "10x":
                        pa = num(pa, ["log2_rc", "t_lo", "t_hi", "q_bh"])
                        piv = pa.pivot_table(index="label", columns="pathology_group", values="log2_rc")
                        lo = pa.pivot_table(index="label", columns="pathology_group", values="t_lo")
                        hi = pa.pivot_table(index="label", columns="pathology_group", values="t_hi")
                        rows = []
                        for l in piv.index:
                            r = {"subtype": l}
                            for g in ["low", "intermediate", "high", "high_minus_low"]:
                                if g in piv.columns:
                                    r[g] = f"{f(piv.loc[l, g])} ({f(lo.loc[l, g])} to {f(hi.loc[l, g])})"
                            hm = pa[(pa["pathology_group"] == "high_minus_low") & (pa["label"] == l)]
                            r["q high-low"] = f(hm["q_bh"].iloc[0], 3) if len(hm) else ""
                            rows.append(r)
                        out.append("By pathology group (log2 relative capture, 95% t interval):\n\n" +
                                   md(pd.DataFrame(rows)) + "\n")
                    cf = read(os.path.join(pdir, f"confidence_{level}_{st}.tsv"))
                    if cf is not None and level == "subclass" and st == "10x":
                        cf = num(cf, ["mean_prob_sorted", "mean_prob_unsorted", "diff", "diff_lo", "diff_hi",
                                      "lowprob_frac_sorted", "lowprob_frac_unsorted"])
                        rows = [{"subtype": r["label"], "donors": r["n_donors"],
                                 "mean probability sorted / unsorted": f"{f(r['mean_prob_sorted'], 3)} / {f(r['mean_prob_unsorted'], 3)}",
                                 "difference (95%)": f"{f(r['diff'], 3)} ({f(r['diff_lo'], 3)} to {f(r['diff_hi'], 3)})",
                                 "share below 0.5 sorted / unsorted": f"{f(r['lowprob_frac_sorted'], 3)} / {f(r['lowprob_frac_unsorted'], 3)}"}
                                for _, r in cf.iterrows()]
                        out.append("Classifier confidence by fraction:\n\n" + md(pd.DataFrame(rows)) + "\n")
                sa = s.get(f"{level}_strata_agreement")
                if sa:
                    out.append(f"10x against Drop-seq at {level}: {sa}\n")
            pool = os.path.join(sd, qc, "pool")
            if os.path.isdir(pool):
                ps = json.load(open(os.path.join(pool, "pool_summary.json")))
                for key in ["frontal_10x_subclass", "frontal_10x_class", "frontal_10x_lowpath_subclass",
                            "any_region_10x_subclass", "frontal_10x_supertype"]:
                    info = ps.get(key)
                    if not info:
                        continue
                    out.append(f"### Pool, {key}\n")
                    out.append("Studies: " + json.dumps({k: info.get(k) for k in ("controls", "K", "donors", "subtypes",
                                                                                "subtypes_left_out", "note")}, default=str) + "\n")
                    out.append("Whole composition: " + json.dumps(info.get("whole"), default=str) + "\n")
                    out.append("Known answer: " + json.dumps(info.get("known_answer"), default=str) + "\n")
                    dv = read(os.path.join(pool, f"pool_deviation_{key}.tsv"))
                    if dv is not None and not key.endswith("supertype"):
                        dv = num(dv, ["dev_sorted", "dev_sorted_lo", "dev_sorted_hi", "dev_own_unsorted", "placebo_min",
                                      "placebo_max", "p_rank_abs", "weight"])
                        rows = [{"subtype": r["label"], "pool share": f(100 * r["weight"], 1) + "%",
                                 "sorted deviation log2 (95% donor)": f"{f(r['dev_sorted'])} ({f(r['dev_sorted_lo'])} to {f(r['dev_sorted_hi'])})",
                                 "own unsorted deviation": f(r["dev_own_unsorted"]),
                                 "placebo range": f"{f(r['placebo_min'])} to {f(r['placebo_max'])}",
                                 "rank p": f(r["p_rank_abs"]), "wording": r["wording"]}
                                for _, r in dv.sort_values("dev_sorted").iterrows()]
                        out.append(md(pd.DataFrame(rows)) + "\n")
                    pp = read(os.path.join(pool, f"pool_presence_{key}.tsv"))
                    if pp is not None:
                        pp = num(pp, ["coverage_of_reference", "jaccard"])
                        out.append("Presence between studies (coverage of the reference's list, Jaccard):\n\n" + md(
                            pp.assign(coverage_of_reference=pp["coverage_of_reference"].round(3),
                                      jaccard=pp["jaccard"].round(3))[["study_unit", "reference_unit",
                                                                       "coverage_of_reference", "jaccard"]]) + "\n")
    with open(a.out, "w") as fh:
        fh.write("\n".join(out))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
