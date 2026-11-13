"""Verdicts, version 2 (after the independent review, 15:05 UTC), headline tables and figures.

Changes from version 1 (kept in superseded/v1_interim_1450/scripts/05_summarise.py), each from the review:
  - criterion (a) for two-level flags is the agreement of the two halves with each other (r_AB, independent donors)
    against its within-study relabelling null, not the subset-against-full correlation (which measures data share);
  - study rows: the decision is the study x AD interaction against the pseudo-study null (a check added after the first
    results); where none can be drawn the row is "not assessable"; the other real studies' counts are shown beside it;
  - every interaction count carries a SAM-style false-discovery estimate (mean null count / observed count);
  - ALL chemistry (paired within GSE263468 donors) is "not separable": it is confounded with Drop-seq against 10x v2,
    region and depth (review finding 2);
  - microglia: GSE327289 is taken out of the class (its microglia-class nuclei are perivascular macrophages, review
    finding 1); GSE327289's class is reported separately as "perivascular macrophage (GSE327289)";
  - per row, the chance of a false "matters" is estimated from the permutations themselves.
Version 2.1 (16:00 UTC, after the reviewer's follow-up): SAM-style FDR capped at 1 with a median-based version beside it
(both warnings, used by no verdict); the null median of the interaction count; expected false "matters" for study rows
from the pseudo-study draws themselves (leave-one-draw-out), not 0.05 per row; null_false_matters only on decided rows;
OPC x leave out GSE138852 annotated (carried by one control library; review follow-up, r5_opc.R).
Usage: 05_summarise.py --res <folder with the run folders> --pb <folder with pb/<pool>/pb_groups_class13.tsv> --out <analysis folder>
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
PVM = "perivascular macrophage (GSE327289)"
SHORT = {"glutamatergic neuron": "Exc", "GABAergic interneuron": "Inh", "astrocyte": "Ast", "oligodendrocyte": "Oli",
         "oligodendrocyte precursor cell": "OPC", "microglial cell": "Mic", "endothelial cell": "End",
         "pericyte": "Per", "fibroblast": "Fib", "T cell": "T", "smooth muscle cell": "SMC", PVM: "PVM*"}
CLASS_ORDER = list(SHORT)
# primary runs; then class-level replacements: (run folders, class in that run, class name to report)
RUNS = {"exc": {"main": ["exc3"], "replace": [(["exc3_mic_no327289"], "microglial cell", "microglial cell"),
                                              (["exc3_pvm_gse327289"], "microglial cell", PVM)],
                "studynull": ["exc3_studynull"], "studynull_replace": [(["exc3_mic_no327289_studynull"], "microglial cell")]},
        "all": {"main": ["all3_A", "all3_B"], "replace": [(["all3_mic_no327289"], "microglial cell", "microglial cell")],
                "studynull": ["all3_studynull"], "studynull_replace": [(["all3_mic_no327289_studynull"], "microglial cell")]}}
OPC_NOTE = ("chance level; carried by one control library: leaving out AD1_AD2 or Ct1_Ct2 removes every gene, and CNDP2 "
            "and ZMIZ2 have almost no counts in Ct1_Ct2 (review follow-up, r5_opc.R); not a finding")
CONFOUND_REGION = ("not separable (in the paired GSE263468 controls the frontal units hold 28-44% less Drop-seq material than "
                   "the other-region units, in AD donors 0-2%: region x AD is confounded with chemistry; B2 check after the review)")
CONFOUND_CHEM = ("not separable (chemistry within GSE263468 donors is Drop-seq in every AD donor and mostly 10x v2 in the "
                 "controls, and differs in region and depth: a technical contrast, review finding 2)")


def read(fs):
    fs = [f for f in fs if f.exists()]
    return pd.concat([pd.read_csv(f, sep="\t") for f in fs], ignore_index=True) if fs else pd.DataFrame()


def load(res, pool):
    R = RUNS[pool]
    out = {}
    for k in ["summary_full", "summary_subsets", "summary_interactions", "crosstabs"]:
        d = read([res / p / f"{k}.tsv" for p in R["main"]])
        for parts, cl_in, cl_out in R["replace"]:
            x = read([res / p / f"{k}.tsv" for p in parts])
            if cl_out == "microglial cell":
                d = d[d["class"] != "microglial cell"]
            if len(x):
                x = x[x["class"] == cl_in].copy(); x["class"] = cl_out
                d = pd.concat([d, x], ignore_index=True)
        out[k] = d
    # permutation null files
    perms = {}
    srcs = [(p, None, None) for p in R["main"]] + [(p, cl_in, cl_out) for parts, cl_in, cl_out in R["replace"] for p in parts]
    for p, cl_in, cl_out in srcs:
        for f in (res / p / "null").glob("perm_*.tsv"):
            x = pd.read_csv(f, sep="\t")
            if not len(x):
                continue
            cl, fl = x["class"].iloc[0], x["flag"].iloc[0]
            if cl_in is None and cl == "microglial cell":
                continue  # replaced
            if cl_in is not None:
                if cl != cl_in:
                    continue
                cl = cl_out
            perms[(cl, fl)] = x
    out["perms"] = perms
    # pseudo-study nulls
    sn = {}
    def add_sn(parts, only=None):
        for p in parts:
            f = res / p / "study_interaction_null.tsv"
            if not f.exists():
                continue
            d = pd.read_csv(f, sep="\t", dtype={"draws": str})
            for _, r in d.iterrows():
                if only and r["class"] != only:
                    continue
                if r.get("status") != "tested" or not isinstance(r.get("draws"), str):
                    continue
                sn[(r["class"], r["study"])] = np.array([float(v) for v in r["draws"].split(",") if v not in ("NA", "")])
    add_sn(R["studynull"])
    for k in [k for k in sn if k[0] == "microglial cell"]:
        del sn[k]
    for parts, cl in R["studynull_replace"]:
        add_sn(parts, only=cl)
    out["studynull"] = sn
    return out


def study_shares(pbdir, pool, exclude):
    """Each study's share of the class's counts over AD and control units with >= 10 nuclei (after exclusions)."""
    g = pd.read_csv(pbdir / pool / "pb_groups_class13.tsv", sep="\t")
    g = g[~g["sample_id_harmonised"].isin(exclude) & g["condition"].isin(["AD", "Control"])]
    u = g.groupby(["cell_type_label", "donor_id", "study"]).agg(n=("n_cells", "sum"), lib=("lib_size", "sum")).reset_index()
    u = u[u["n"] >= 10]
    u = u[~((u["cell_type_label"] == "microglial cell") & (u["study"] == "GSE327289"))]  # its class is PVM, reported apart
    tot = u.groupby("cell_type_label")["lib"].sum()
    sh = u.groupby(["cell_type_label", "study"])["lib"].sum().div(tot, level=0).rename("share").reset_index()
    out = {(r.cell_type_label, r.study): r.share for r in sh.itertuples()}
    out[(PVM, "GSE327289")] = 1.0
    return out


def null_false_matters(P):
    """Share of permutations that would themselves be called 'matters' against the other permutations."""
    need = {"r_AB", "n_sig_int", "pi1_int_ref"}
    if P is None or not need <= set(P.columns) or len(P) < 10:
        return np.nan
    r, n, pi = P["r_AB"].to_numpy(float), P["n_sig_int"].to_numpy(float), P["pi1_int_ref"].to_numpy(float)
    m = len(P); hits = 0; used = 0
    for j in range(m):
        o = np.arange(m) != j
        ro, no, po = r[o], n[o], pi[o]
        if not (np.isfinite(r[j]) and np.isfinite(n[j])):
            continue
        used += 1
        pa = (1 + np.sum(ro[np.isfinite(ro)] <= r[j])) / (1 + np.isfinite(ro).sum())
        pn = (1 + np.sum(no[np.isfinite(no)] >= n[j])) / (1 + np.isfinite(no).sum())
        pp = (1 + np.sum(po[np.isfinite(po)] >= pi[j])) / (1 + np.isfinite(po).sum()) if np.isfinite(pi[j]) else 1
        hits += (pa < 0.05) and ((pn < 0.05 and n[j] >= 1) or pp < 0.05)
    return hits / used if used else np.nan


def sam(null_stat, obs):
    """SAM-style false-discovery estimate, null count / observed count, capped at 1. A warning; no verdict uses it.
    Biased low: null fits are counted at their own BH cut-offs (review follow-up 2c)."""
    if obs is None or pd.isna(obs) or obs <= 0 or pd.isna(null_stat):
        return np.nan
    return float(min(1.0, null_stat / obs))


def study_false_matters(x):
    """Chance that a pseudo-study draw would itself be called 'matters' against the other draws."""
    x = np.asarray(x, float); m = len(x); hits = 0
    for j in range(m):
        o = np.delete(x, j)
        p = (1 + np.sum(o >= x[j])) / (1 + len(o))
        hits += (p < 0.05) and x[j] >= 1
    return hits / m if m else np.nan


def fmt(x, d=2):
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) or pd.isna(x) else f"{x:.{d}f}"


def verdict_rows(pool, D, shares):
    sub, it, full, perms, sn = D["summary_subsets"], D["summary_interactions"], D["summary_full"], D["perms"], D["studynull"]
    rows = []
    for cl in CLASS_ORDER:
        if cl not in set(full["class"]):
            continue
        fr = full[full["class"] == cl].iloc[0]
        for fl in FLAG_ORDER:
            if fl == "study":
                srow = sub[(sub["class"] == cl) & (sub["flag"] == "study")]
                others = {}
                for _, s in srow.iterrows():
                    st = s["level"].replace("leave out ", "")
                    ir = it[(it["class"] == cl) & (it["flag"] == "study") & (it["contrast"] == f"{st} vs rest")]
                    others[st] = ir["n_sig_int"].iloc[0] if len(ir) else np.nan
                for _, s in srow.iterrows():
                    st = s["level"].replace("leave out ", "")
                    r = {"pool": pool, "class": cl, "flag": "study", "contrast": s["level"], "AD_A": s["n_AD"], "C_A": s["n_Control"],
                         "study_share_of_counts": shares.get((cl, st), np.nan)}
                    if s["status"] != "tested":
                        r["verdict"] = "not assessable"; r["reason"] = "fewer than 3 donors of a condition without the study"; rows.append(r); continue
                    nsig = others.get(st, np.nan)
                    r.update(r_full_A=s["r"], null_med_A=s["null_size_r_q50"], null_q05_A=s["null_size_r_q05"], p_size_A=s["p_size_r"],
                             int_nsig=nsig, other_studies_nsig="; ".join(f"{k}:{int(v)}" for k, v in others.items() if k != st and pd.notna(v)))
                    x = sn.get((cl, st))
                    if x is None or not len(x) or pd.isna(nsig):
                        r["verdict"] = "not assessable"
                        r["reason"] = "no pseudo-study null (the study is larger than the donors outside it)" if x is None else "no interaction fit"
                        rows.append(r); continue
                    r.update(int_null="pseudo-study (added after the first results)", int_null_mean=float(np.mean(x)),
                             int_null_q95=float(np.quantile(x, 0.95)), int_null_p_ge1=float(np.mean(x >= 1)),
                             int_p=(1 + (x >= nsig).sum()) / (1 + len(x)),
                             sam_fdr=sam(np.mean(x), nsig), int_null_median=float(np.median(x)),
                             sam_fdr_median=sam(np.median(x), nsig), null_false_matters=study_false_matters(x))
                    r["crit_b"] = (r["int_p"] < 0.05) and nsig >= 1
                    r["verdict"] = "matters" if r["crit_b"] else "does not matter detectably"
                    if (cl, st) == ("oligodendrocyte precursor cell", "GSE138852") and r["verdict"] == "matters":
                        r["note"] = OPC_NOTE
                    rows.append(r)
                continue
            ir = it[(it["class"] == cl) & (it["flag"] == fl)]
            if not len(ir):
                continue
            ir = ir.iloc[0]
            A, B = LEVELS[fl]
            r = {"pool": pool, "class": cl, "flag": fl, "contrast": f"{A} vs {B}",
                 "AD_A": ir["n_AD_A"], "C_A": ir["n_C_A"], "AD_B": ir["n_AD_B"], "C_B": ir["n_C_B"],
                 "int_method": ir.get("int_method", "")}
            if ir.get("int_method", "") == "paired within-donor differences":
                r["paired_donors"] = f"{int(ir['n_pair_AD'])}/{int(ir['n_pair_C'])}"
            for lv, sfx in [(A, "A"), (B, "B")]:
                s = sub[(sub["class"] == cl) & (sub["flag"] == fl) & (sub["level"] == lv)]
                if len(s) and s.iloc[0]["status"] == "tested":
                    s = s.iloc[0]
                    r.update({f"r_full_{sfx}": s["r"], f"null_med_{sfx}": s["null_size_r_q50"], f"p_size_{sfx}": s["p_size_r"],
                              f"p_study_{sfx}": s.get("p_study_r")})
            P = perms.get((cl, fl))
            r.update(r_AB=ir.get("r_AB"), r_AB_null_q05=ir.get("perm_r_AB_q05"), p_r_AB=ir.get("p_perm_r_AB"),
                     int_nsig=ir.get("n_sig_int"), int_null_q95=ir.get("perm_n_sig_q95"), int_p=ir.get("p_perm_n_sig"),
                     int_pi1_ref=ir.get("pi1_int_ref"), int_p_pi1=ir.get("p_perm_pi1_ref"),
                     n_perm=ir.get("n_perm"))
            if P is not None and "n_sig_int" in P:
                x = P["n_sig_int"].to_numpy(float); x = x[np.isfinite(x)]
                r["int_null_mean"] = float(np.mean(x)) if len(x) else np.nan
                r["int_null_p_ge1"] = float(np.mean(x >= 1)) if len(x) else np.nan
                r["sam_fdr"] = sam(r["int_null_mean"], r["int_nsig"])
                r["int_null_median"] = float(np.median(x)) if len(x) else np.nan
                r["sam_fdr_median"] = sam(r["int_null_median"], r["int_nsig"])
                r["null_false_matters"] = null_false_matters(P)
            assess = all(ir[c] >= 3 for c in ["n_AD_A", "n_C_A", "n_AD_B", "n_C_B"])
            if r.get("paired_donors"):
                assess = assess and ir["n_pair_AD"] >= 3 and ir["n_pair_C"] >= 3
            if not assess:
                r["verdict"] = "not assessable"
                r["reason"] = "fewer than 3 donors of a condition in a level" + (" (or with both levels)" if r.get("paired_donors") else "")
            elif pool == "all" and fl == "chemistry" and r.get("paired_donors"):
                r["verdict"] = "not separable"; r["reason"] = CONFOUND_CHEM
            elif pool == "all" and fl == "region" and r.get("paired_donors"):
                r["verdict"] = "not separable"; r["reason"] = CONFOUND_REGION
            elif not bool(ir["estimable"]):
                r["verdict"] = "not separable"; r["reason"] = "flag constant within every study holding both conditions"
            else:
                a = pd.notna(r["p_r_AB"]) and r["p_r_AB"] < 0.05
                b = ((pd.notna(r["int_p"]) and r["int_p"] < 0.05 and r["int_nsig"] >= 1)
                     or (pd.notna(r["int_p_pi1"]) and r["int_p_pi1"] < 0.05))
                r["crit_a"], r["crit_b"] = a, b
                r["verdict"] = "matters" if (a and b) else "does not matter detectably"
                if a != b:
                    r["note"] = "halves disagree only" if a else "interaction only"
            rows.append(r)
    V = pd.DataFrame(rows)
    return V


def headline_md(V):
    two = V[V["flag"] != "study"]
    lines = ["| Flag | Class | Donors AD/Ctrl (A; B) | Halves agree: r_AB [relabelled 5th pct] (P) | Interaction genes FDR<0.05 (null mean; median; 95th) | SAM FDR, mean / median (capped at 1; warning only) | π1 (P) | Subset vs full r (A; B) [random median] | Verdict |",
             "|---|---|---|---|---|---|---|---|---|"]
    for _, r in two.iterrows():
        don = f"{int(r['AD_A'])}/{int(r['C_A'])}; {int(r['AD_B'])}/{int(r['C_B'])}" + (f" [paired {r['paired_donors']}]" if isinstance(r.get("paired_donors"), str) else "")
        tech = ("chemistry within" in str(r.get("reason"))) or ("confounded with chemistry" in str(r.get("reason")))
        if r["verdict"] in ("not assessable",) or (r["verdict"] == "not separable" and not tech):
            ab = it = sam = pi = rf = "–"
        else:
            ab = f"{fmt(r.get('r_AB'))} [{fmt(r.get('r_AB_null_q05'))}] ({fmt(r.get('p_r_AB'), 2)})" if pd.notna(r.get("r_AB")) else "–"
            it = f"{int(r['int_nsig'])} ({fmt(r.get('int_null_mean'), 1)}; {fmt(r.get('int_null_median'), 0)}; {fmt(r.get('int_null_q95'), 0)})" if pd.notna(r.get("int_nsig")) else "–"
            sam = (f"{fmt(r.get('sam_fdr'))} / {fmt(r.get('sam_fdr_median'))}" if pd.notna(r.get("sam_fdr")) else "–")
            pi = f"{fmt(r.get('int_pi1_ref'))} ({fmt(r.get('int_p_pi1'), 2)})" if pd.notna(r.get("int_pi1_ref")) else "–"
            rf = "; ".join(fmt(r.get(f"r_full_{s}")) or "–" for s in "AB") + " [" + "; ".join(fmt(r.get(f"null_med_{s}")) or "–" for s in "AB") + "]"
        v = r["verdict"] + (f" ({r['note']})" if isinstance(r.get("note"), str) else "")
        if r["verdict"] == "not separable" and tech:
            v = "not separable (technical confound)"
        lines.append(f"| {r['flag']}: {r['contrast']} | {SHORT.get(r['class'], r['class'])} | {don} | {ab} | {it} | {sam} | {pi} | {rf} | {v} |")
    st = V[V["flag"] == "study"]
    lines += ["", "| Left-out study | Class | Donors AD/Ctrl without it | Its share of the class's counts | Interaction genes FDR<0.05 | Pseudo-study null: mean (median); 95th; P(≥1 gene) | P (post hoc null) | SAM FDR, mean / median (capped; warning only) | Other studies' counts | Subset vs full r [random median] | Verdict |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in st.iterrows():
        nul = (f"{fmt(r.get('int_null_mean'), 1)} (median {fmt(r.get('int_null_median'), 0)}); {fmt(r.get('int_null_q95'), 0)}; {fmt(r.get('int_null_p_ge1'), 2)}"
               if pd.notna(r.get("int_null_mean")) else "none")
        v = r["verdict"] + (f" ({r['reason']})" if isinstance(r.get("reason"), str) else "")
        lines.append(f"| {r['contrast'].replace('leave out ', '')} | {SHORT.get(r['class'], r['class'])} | {int(r['AD_A'])}/{int(r['C_A'])} | "
                     f"{fmt(r.get('study_share_of_counts'))} | {'' if pd.isna(r.get('int_nsig')) else int(r['int_nsig'])} | {nul} | "
                     f"{fmt(r.get('int_p'), 3)} | {(fmt(r.get('sam_fdr')) + ' / ' + fmt(r.get('sam_fdr_median'))) if pd.notna(r.get('sam_fdr')) else ''} | {r.get('other_studies_nsig', '') if isinstance(r.get('other_studies_nsig'), str) else ''} | "
                     f"{fmt(r.get('r_full_A'))} [{fmt(r.get('null_med_A'))}] | {v} |")
    return "\n".join(lines)


def grid_md(V):
    code = {"not assessable": "n/a", "not separable": "n.s.", "does not matter detectably": "no", "matters": "MATTERS"}
    M = V.copy()
    M["cell"] = M["verdict"].map(code) + M["note"].fillna("").map(lambda x: "*" if x else "") if "note" in M else M["verdict"].map(code)
    M.loc[M["reason"].astype(str).str.contains("chemistry within|confounded with chemistry"), "cell"] = "n.s.†"
    M.loc[M["note"].astype(str).str.contains("not a finding"), "cell"] = "matters‡"
    M["c"] = M["class"].map(SHORT)
    M["row"] = M.apply(lambda r: r["flag"] if r["flag"] != "study" else r["contrast"].replace("leave out ", "study −"), axis=1)
    cols = [SHORT[c] for c in CLASS_ORDER if c in set(M["class"])]
    P = M.pivot_table(index="row", columns="c", values="cell", aggfunc="first").reindex(columns=cols).fillna("–")
    order = [f for f in FLAG_ORDER if f in P.index] + sorted(r for r in P.index if r.startswith("study"))
    P = P.reindex(order)
    out = ["| Flag | " + " | ".join(P.columns) + " |", "|---" * (len(P.columns) + 1) + "|"]
    for i, r in P.iterrows():
        out.append(f"| {i} | " + " | ".join(r.values) + " |")
    return "\n".join(out)


def figures(V, D, pool, figdir):
    from matplotlib.colors import ListedColormap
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
    ax.imshow(G, cmap=ListedColormap(colr), vmin=-0.5, vmax=3.5, aspect="auto")
    ax.set_xticks(range(len(cols))); ax.set_xticklabels([SHORT[c] for c in cols])
    ax.set_yticks(range(len(flags))); ax.set_yticklabels(flags)
    ax.legend([plt.Rectangle((0, 0), 1, 1, color=colr[k]) for k in range(4)], list(code), loc="upper left",
              bbox_to_anchor=(1.01, 1), fontsize=8, frameon=False)
    ax.set_title(f"{pool}: verdict per flag and class (v2 rule; PVM* = GSE327289's microglia-class nuclei)", fontsize=9)
    fig.tight_layout(); fig.savefig(figdir / f"verdicts_{pool}.png", dpi=150); plt.close(fig)
    F = D["summary_full"]
    F = F[F["status"] == "tested"].set_index("class").reindex([c for c in CLASS_ORDER if c in set(F["class"])]).dropna(subset=["n_up"])
    fig, ax = plt.subplots(figsize=(6.5, 3))
    x = np.arange(len(F))
    ax.bar(x, F["n_up"], color="#de2d26", label="up in AD"); ax.bar(x, -F["n_down"], color="#3182bd", label="down in AD")
    ax.set_xticks(x); ax.set_xticklabels([SHORT[c] for c in F.index]); ax.axhline(0, color="k", lw=0.5)
    ax.set_ylabel("genes, FDR < 0.05"); ax.legend(fontsize=7, frameon=False); ax.set_title(f"{pool}: AD against control, full data", fontsize=9)
    fig.tight_layout(); fig.savefig(figdir / f"full_de_counts_{pool}.png", dpi=150); plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--res", required=True)
    ap.add_argument("--pb", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    res, out = Path(a.res), Path(a.out)
    (out / "tables").mkdir(parents=True, exist_ok=True); (out / "figures").mkdir(parents=True, exist_ok=True)
    excl = [x.strip() for x in open(out / "ref" / "exclude_gse327289_tauopathy_batch_controls.txt") if x.strip()]
    for pool in ["exc", "all"]:
        D = load(res, pool)
        if D["summary_full"].empty:
            continue
        sh = study_shares(Path(a.pb), pool, excl)
        V = verdict_rows(pool, D, sh)
        F = D["summary_full"].copy()
        F["largest_study_share"] = F["class"].map(lambda c: max([v for (cc, s), v in sh.items() if cc == c] or [np.nan]))
        F["largest_study"] = F["class"].map(lambda c: max([(v, s) for (cc, s), v in sh.items() if cc == c] or [(np.nan, "")])[1])
        V.to_csv(out / "tables" / f"verdicts_{pool}.tsv", sep="\t", index=False)
        F.to_csv(out / "tables" / f"full_de_{pool}.tsv", sep="\t", index=False)
        D["summary_subsets"].to_csv(out / "tables" / f"subsets_{pool}.tsv", sep="\t", index=False)
        D["summary_interactions"].to_csv(out / "tables" / f"interactions_{pool}.tsv", sep="\t", index=False)
        D["crosstabs"].to_csv(out / "tables" / f"crosstabs_{pool}.tsv", sep="\t", index=False)
        (out / "tables" / f"headline_{pool}.md").write_text(headline_md(V) + "\n\n" + grid_md(V) + "\n")
        figures(V, D, pool, out / "figures")
        dec = V["verdict"].isin(["matters", "does not matter detectably"])
        V.loc[~dec, "null_false_matters"] = np.nan  # only decided rows can be called "matters"
        V.to_csv(out / "tables" / f"verdicts_{pool}.tsv", sep="\t", index=False)
        exp_two = V.loc[dec & (V["flag"] != "study"), "null_false_matters"].sum()
        exp_st = V.loc[dec & (V["flag"] == "study"), "null_false_matters"].sum()
        print(pool, V["verdict"].value_counts().to_dict(), f"expected false 'matters': two-level {exp_two:.2f}, study {exp_st:.2f}")


if __name__ == "__main__":
    main()
