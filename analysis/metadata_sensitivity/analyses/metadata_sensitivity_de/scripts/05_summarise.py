"""Verdicts (methods.md section 6), the headline table and figures, from the summary tables of 04_de_sensitivity.R.

Reads results/<pool>/summary_{full,subsets,interactions}.tsv and crosstabs.tsv (ALL is run in two class halves,
all_A and all_B, merged here). Writes tables/*.tsv, tables/headline_<pool>.md and figures/*.png.
Usage: 05_summarise.py --res <folder holding exc/, all_A/, all_B/> --out <analysis folder>
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

LIB_FLAGS = {"chemistry", "region", "sort"}
FLAG_ORDER = ["sex", "apoe4", "age", "pmi", "chemistry", "region", "sort", "study"]
LEVELS = {"sex": ("female", "male"), "apoe4": ("e4_carrier", "no_e4"), "age": ("ge_median", "lt_median"),
          "pmi": ("ge_median", "lt_median"), "chemistry": ("10x_v3", "other"), "region": ("frontal", "other"),
          "sort": ("sorted", "unsorted")}
SHORT = {"glutamatergic neuron": "Exc", "GABAergic interneuron": "Inh", "astrocyte": "Ast", "oligodendrocyte": "Oli",
         "oligodendrocyte precursor cell": "OPC", "microglial cell": "Mic", "endothelial cell": "End",
         "pericyte": "Per", "fibroblast": "Fib", "T cell": "T", "smooth muscle cell": "SMC", "ependymal cell": "Epd"}
CLASS_ORDER = list(SHORT)


# main runs, then re-runs whose rows replace the main runs' rows for the same flags:
#   sex: re-run on B1's 13:18 tables (GSE138852's pooled libraries now have a sex);
#   chemistry/region/sort in ALL: re-run with the paired within-donor interaction test (the first run's
#   duplicateCorrelation permutation null was invalid, see actions_reasons_log.txt).
RUNS_SETS = {
    # primary: GSE327289 restricted to its shared sequencing batch (--exclude), B1's 13:18 tables, paired library-flag test
    "primary": {"exc": (["exc3"], []), "all": (["all3_A", "all3_B"], [])},
    # unrestricted: the first runs (GSE327289 controls summed over both batches), with their re-runs merged in
    "unrestricted": {"exc": (["exc2"], [(["exc_sex"], {"sex"})]),
                     "all": (["all2_A", "all2_B"], [(["all_sex"], {"sex"}), (["all_lib_A", "all_lib_B"], {"chemistry", "region", "sort"})])},
}
RUNS = RUNS_SETS["primary"]
STUDY_NULL = {"primary": {"exc": "exc3_studynull", "all": "all3_studynull"},
              "unrestricted": {"exc": "exc_studynull", "all": "all_studynull"}}
SN = STUDY_NULL["primary"]


def study_null(res, pool):
    f = res / SN[pool] / "study_interaction_null.tsv"
    if not f.exists():
        return {}
    d = pd.read_csv(f, sep="\t", dtype={"draws": str})
    out = {}
    for _, r in d.iterrows():
        if r.get("status") != "tested" or not isinstance(r.get("draws"), str):
            continue
        x = np.array([float(v) for v in r["draws"].split(",") if v not in ("NA", "")])
        out[(r["class"], r["study"])] = x
    return out


def load(res, pool):
    parts, overrides = RUNS[pool]
    out = {}
    for k in ["summary_full", "summary_subsets", "summary_interactions", "crosstabs"]:
        fs = [res / p / f"{k}.tsv" for p in parts if (res / p / f"{k}.tsv").exists()]
        d = pd.concat([pd.read_csv(f, sep="\t") for f in fs], ignore_index=True) if fs else pd.DataFrame()
        for oparts, oflags in overrides:
            fx = [res / p / f"{k}.tsv" for p in oparts if (res / p / f"{k}.tsv").exists()]
            if k == "summary_full" or not fx or not len(d):
                continue
            x = pd.concat([pd.read_csv(f, sep="\t") for f in fx], ignore_index=True)
            d = pd.concat([d[~d["flag"].isin(oflags)], x[x["flag"].isin(oflags)]], ignore_index=True)
        out[k] = d
    return out


def fmt(x, d=2):
    return "" if pd.isna(x) else f"{x:.{d}f}"


def verdict_rows(pool, D, SNULL=None):
    SNULL = SNULL or {}
    sub, it, full = D["summary_subsets"], D["summary_interactions"], D["summary_full"]
    rows = []
    tested_classes = set(full.loc[full["status"] == "tested", "class"])
    for cl in CLASS_ORDER:
        if cl not in set(full["class"]):
            continue
        for fl in FLAG_ORDER:
            if fl == "study":
                for _, s in sub[(sub["class"] == cl) & (sub["flag"] == "study")].iterrows():
                    st = s["level"].replace("leave out ", "")
                    ir = it[(it["class"] == cl) & (it["flag"] == "study") & (it["contrast"] == f"{st} vs rest")]
                    r = {"pool": pool, "class": cl, "flag": "study", "contrast": s["level"],
                         "AD_A": s["n_AD"], "C_A": s["n_Control"]}
                    if s["status"] != "tested":
                        r["verdict"] = "not assessable"; rows.append(r); continue
                    r.update(r_A=s["r"], null_med_A=s["null_size_r_q50"], null_q05_A=s["null_size_r_q05"], p_A=s["p_size_r"],
                             J_A=s["jaccard"], J_lo_A=s["null_size_J_q025"], J_hi_A=s["null_size_J_q975"], pi1_A=s["pi1"],
                             null_used="size-matched")
                    nsig = ir["n_sig_int"].iloc[0] if len(ir) else np.nan
                    r.update(int_nsig=nsig, int_pi1_ref=ir["pi1_int_ref"].iloc[0] if len(ir) else np.nan)
                    x = SNULL.get((cl, st))
                    if x is not None and len(x) and pd.notna(nsig):
                        r.update(int_perm_q95=float(np.quantile(x, 0.95)), int_p_nsig=(1 + (x >= nsig).sum()) / (1 + len(x)),
                                 int_null="pseudo-study")
                    a = s["p_size_r"] < 0.05
                    b = (nsig >= 1) if pd.notna(nsig) else False
                    r["crit_a"], r["crit_b"] = a, b
                    r["verdict"] = "matters" if (a and b) else "does not matter detectably"
                    if a != b:
                        r["note"] = "replication below random only" if a else "interaction only"
                    rows.append(r)
                continue
            ir = it[(it["class"] == cl) & (it["flag"] == fl)]
            if not len(ir):
                continue
            ir = ir.iloc[0]
            A, B = LEVELS[fl]
            r = {"pool": pool, "class": cl, "flag": fl, "contrast": f"{A} vs {B}",
                 "AD_A": ir["n_AD_A"], "C_A": ir["n_C_A"], "AD_B": ir["n_AD_B"], "C_B": ir["n_C_B"],
                 "repeated_donors": ir.get("repeated_donors", False)}
            use_study_null = pool == "all" and fl in LIB_FLAGS
            r["null_used"] = "study-matched (within-donor swap)" if use_study_null else "size-matched"
            pa = []
            for lv, sfx in [(A, "A"), (B, "B")]:
                s = sub[(sub["class"] == cl) & (sub["flag"] == fl) & (sub["level"] == lv)]
                if not len(s) or s.iloc[0]["status"] != "tested":
                    continue
                s = s.iloc[0]
                if use_study_null:
                    r.update({f"r_{sfx}": s["r"], f"null_med_{sfx}": s.get("null_study_r_q50"), f"null_q05_{sfx}": s.get("null_study_r_q05"),
                              f"p_{sfx}": s.get("p_study_r"), f"J_lo_{sfx}": s.get("null_study_J_q025"), f"J_hi_{sfx}": s.get("null_study_J_q975")})
                else:
                    r.update({f"r_{sfx}": s["r"], f"null_med_{sfx}": s["null_size_r_q50"], f"null_q05_{sfx}": s["null_size_r_q05"],
                              f"p_{sfx}": s["p_size_r"], f"J_lo_{sfx}": s["null_size_J_q025"], f"J_hi_{sfx}": s["null_size_J_q975"]})
                r.update({f"J_{sfx}": s["jaccard"], f"pi1_{sfx}": s["pi1"], f"sign_{sfx}": s["sign"],
                          f"p_study_{sfx}": s.get("p_study_r"), f"p_size_{sfx}": s["p_size_r"]})
                pa.append(r[f"p_{sfx}"])
            r.update(int_nsig=ir.get("n_sig_int"), int_perm_q95=ir.get("perm_n_sig_q95"), int_p_nsig=ir.get("p_perm_n_sig"),
                     int_pi1_ref=ir.get("pi1_int_ref"), int_p_pi1=ir.get("p_perm_pi1_ref"), r_AB=ir.get("r_AB"),
                     r_AB_perm_q05=ir.get("perm_r_AB_q05"), p_r_AB=ir.get("p_perm_r_AB"))
            assess = all(ir[c] >= 3 for c in ["n_AD_A", "n_C_A", "n_AD_B", "n_C_B"])
            if ir.get("int_method", "") == "paired within-donor differences":
                assess = assess and ir["n_pair_AD"] >= 3 and ir["n_pair_C"] >= 3
                r["paired_donors"] = f"{int(ir['n_pair_AD'])}/{int(ir['n_pair_C'])}"
            if not assess:
                r["verdict"] = "not assessable"
            elif not bool(ir["estimable"]):
                r["verdict"] = "not separable"
            else:
                a = any(pd.notna(p) and p < 0.025 for p in pa)
                b = ((pd.notna(r["int_p_nsig"]) and r["int_p_nsig"] < 0.05 and r["int_nsig"] >= 1)
                     or (pd.notna(r["int_p_pi1"]) and r["int_p_pi1"] < 0.05))
                r["crit_a"], r["crit_b"] = a, b
                r["verdict"] = "matters" if (a and b) else "does not matter detectably"
                if a != b:
                    r["note"] = "replication below random only" if a else "interaction only"
            rows.append(r)
    return pd.DataFrame(rows)


def headline_md(V, pool):
    lines = ["| Flag | Class | Donors AD/Ctrl (A; B) | r with full data (A; B) | Random same size: median [5th pct] (A; B) | P (A; B) | Interaction: genes FDR<0.05 (perm. 95th) | π1 interaction (perm. P) | Verdict |",
             "|---|---|---|---|---|---|---|---|---|"]
    for _, r in V.iterrows():
        if r["flag"] == "study":
            don = f"{int(r['AD_A'])}/{int(r['C_A'])}"
            rr = fmt(r.get("r_A")); nul = f"{fmt(r.get('null_med_A'))} [{fmt(r.get('null_q05_A'))}]" if pd.notna(r.get("null_med_A")) else ""
            pp = fmt(r.get("p_A"), 3); it = "" if pd.isna(r.get("int_nsig")) else (f"{int(r['int_nsig'])} (no perm.)" if pd.isna(r.get("int_perm_q95")) else f"{int(r['int_nsig'])} ({fmt(r['int_perm_q95'], 0)} pseudo-study)")
            pi = fmt(r.get("int_pi1_ref"))
            fl = f"study: {r['contrast']}"
        else:
            don = f"{int(r['AD_A'])}/{int(r['C_A'])}; {int(r['AD_B'])}/{int(r['C_B'])}"
            rr = "; ".join(fmt(r.get(f"r_{s}")) or "–" for s in "AB")
            nul = "; ".join((f"{fmt(r.get(f'null_med_{s}'))} [{fmt(r.get(f'null_q05_{s}'))}]" if pd.notna(r.get(f"null_med_{s}")) else "–") for s in "AB")
            pp = "; ".join(fmt(r.get(f"p_{s}"), 3) or "–" for s in "AB")
            if r["verdict"] in ("not assessable", "not separable"):
                it, pi = "–", "–"
            else:
                it = "–" if pd.isna(r.get("int_nsig")) else f"{int(r['int_nsig'])} ({fmt(r['int_perm_q95'], 0)})"
                pi = f"{fmt(r['int_pi1_ref'])} ({fmt(r['int_p_pi1'], 2)})"
            fl = f"{r['flag']}: {r['contrast']}" + (" †" if r.get("null_used", "").startswith("study") else "")
        v = r["verdict"] + (f" ({r['note']})" if isinstance(r.get("note"), str) else "")
        lines.append(f"| {fl} | {SHORT.get(r['class'], r['class'])} | {don} | {rr} | {nul} | {pp} | {it} | {pi} | {v} |")
    return "\n".join(lines)


def figures(V, D, pool, figdir):
    # verdict grid
    cols = [c for c in CLASS_ORDER if c in set(V["class"])]
    flags = [f for f in FLAG_ORDER if f != "study"]
    code = {"not assessable": 0, "not separable": 1, "does not matter detectably": 2, "matters": 3}
    colr = ["#d9d9d9", "#9ecae1", "#a1d99b", "#de2d26"]
    G = np.full((len(flags), len(cols)), np.nan)
    for i, f in enumerate(flags):
        for j, c in enumerate(cols):
            v = V[(V["flag"] == f) & (V["class"] == c)]
            if len(v):
                G[i, j] = code[v.iloc[0]["verdict"]]
    fig, ax = plt.subplots(figsize=(3.5 + 0.6 * len(cols), 1.0 + 0.45 * len(flags)))
    from matplotlib.colors import ListedColormap
    ax.imshow(G, cmap=ListedColormap(colr), vmin=-0.5, vmax=3.5, aspect="auto")
    for i, f in enumerate(flags):
        for j, c in enumerate(cols):
            v = V[(V["flag"] == f) & (V["class"] == c)]
            if len(v) and isinstance(v.iloc[0].get("note"), str):
                ax.text(j, i, "*", ha="center", va="center", fontsize=12)
    ax.set_xticks(range(len(cols))); ax.set_xticklabels([SHORT[c] for c in cols])
    ax.set_yticks(range(len(flags))); ax.set_yticklabels(flags)
    handles = [plt.Rectangle((0, 0), 1, 1, color=colr[k]) for k in range(4)]
    ax.legend(handles, list(code), loc="upper left", bbox_to_anchor=(1.01, 1), fontsize=8, frameon=False)
    ax.set_title(f"{pool}: verdict per flag and class (* one criterion met)", fontsize=9)
    fig.tight_layout(); fig.savefig(figdir / f"verdicts_{pool}.png", dpi=150); plt.close(fig)

    # observed r against the random-subset null
    S = V[V["flag"] != "study"].copy()
    recs = []
    for _, r in S.iterrows():
        for s in "AB":
            if pd.notna(r.get(f"r_{s}")):
                recs.append((f"{r['flag']}:{LEVELS[r['flag']][0 if s == 'A' else 1]}", r["class"], r[f"r_{s}"], r.get(f"null_med_{s}"), r.get(f"null_q05_{s}")))
    for _, r in V[V["flag"] == "study"].iterrows():
        if pd.notna(r.get("r_A")):
            recs.append((r["contrast"].replace("leave out ", "LO "), r["class"], r["r_A"], r.get("null_med_A"), r.get("null_q05_A")))
    R = pd.DataFrame(recs, columns=["subset", "class", "r", "null_med", "null_q05"])
    if len(R):
        fig, ax = plt.subplots(figsize=(6, 6))
        for k, c in enumerate([c for c in CLASS_ORDER if c in set(R["class"])]):
            x = R[R["class"] == c]
            ax.scatter(x["null_med"], x["r"], s=14, label=SHORT[c])
        lo = np.nanmin(R[["r", "null_med"]].to_numpy()); ax.plot([lo, 1], [lo, 1], "k--", lw=0.6)
        ax.set_xlabel("r of random subsets of the same size (median)"); ax.set_ylabel("r of the flag subset")
        ax.set_title(f"{pool}: replication of the full-data log fold changes", fontsize=9)
        ax.legend(fontsize=7, ncol=2, frameon=False)
        fig.tight_layout(); fig.savefig(figdir / f"replication_vs_null_{pool}.png", dpi=150); plt.close(fig)

    # DE genes per class in the full data
    F = D["summary_full"]
    F = F[F["status"] == "tested"].set_index("class").reindex([c for c in CLASS_ORDER if c in set(F["class"])]).dropna(subset=["n_up"])
    fig, ax = plt.subplots(figsize=(6, 3))
    x = np.arange(len(F))
    ax.bar(x, F["n_up"], color="#de2d26", label="up in AD"); ax.bar(x, -F["n_down"], color="#3182bd", label="down in AD")
    ax.set_xticks(x); ax.set_xticklabels([SHORT[c] for c in F.index]); ax.axhline(0, color="k", lw=0.5)
    ax.set_ylabel("genes, FDR < 0.05"); ax.legend(fontsize=7, frameon=False); ax.set_title(f"{pool}: AD against control, full data", fontsize=9)
    fig.tight_layout(); fig.savefig(figdir / f"full_de_counts_{pool}.png", dpi=150); plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--res", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--set", choices=list(RUNS_SETS), default="primary")
    a = ap.parse_args()
    global RUNS, SN
    RUNS = RUNS_SETS[a.set]
    SN = STUDY_NULL[a.set]
    sfx = "" if a.set == "primary" else f"_{a.set}"
    res, out = Path(a.res), Path(a.out)
    (out / "tables").mkdir(parents=True, exist_ok=True); (out / "figures").mkdir(parents=True, exist_ok=True)
    for pool in ["exc", "all"]:
        D = load(res, pool)
        if D["summary_full"].empty:
            continue
        V = verdict_rows(pool, D, study_null(res, pool))
        V.to_csv(out / "tables" / f"verdicts_{pool}{sfx}.tsv", sep="\t", index=False)
        D["summary_full"].to_csv(out / "tables" / f"full_de_{pool}{sfx}.tsv", sep="\t", index=False)
        D["summary_subsets"].to_csv(out / "tables" / f"subsets_{pool}{sfx}.tsv", sep="\t", index=False)
        D["summary_interactions"].to_csv(out / "tables" / f"interactions_{pool}{sfx}.tsv", sep="\t", index=False)
        D["crosstabs"].to_csv(out / "tables" / f"crosstabs_{pool}{sfx}.tsv", sep="\t", index=False)
        (out / "tables" / f"headline_{pool}{sfx}.md").write_text(headline_md(V, pool) + "\n")
        if not sfx:
            figures(V, D, pool, out / "figures")
        print(pool, V["verdict"].value_counts().to_dict())


if __name__ == "__main__":
    main()
