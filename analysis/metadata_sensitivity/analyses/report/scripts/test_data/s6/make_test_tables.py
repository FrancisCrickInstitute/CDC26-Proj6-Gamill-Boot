"""SYNTHETIC test tables for s6_de.py (section 6, B2). Never real results.

Writes, under test_data/s6/results/<run>/, small tables with exactly the columns that B2's
scripts/04_de_sensitivity.R writes (summary_full.tsv, summary_subsets.tsv, summary_interactions.tsv,
crosstabs.tsv), in B2's run folders (exc2; all2_A, all2_B; exc_sex, all_sex for the sex re-run). The design
(which flags are estimable or assessable in which class) follows the shape of the real runs; every number is
random, with a few cases planted so that each verdict and each 'one criterion only' path is exercised.

Then B2's own 05_summarise.py (copied read-only from NEMO, never edited) turns them into the tables the report
reads, test_data/s6/tables/{verdicts,full_de,subsets,interactions,crosstabs}_{exc,all}.tsv:

    python make_test_tables.py
    python <copy of B2's 05_summarise.py> --res test_data/s6/results --out test_data/s6
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
rng = np.random.default_rng(20261113)

LEVELS = {"sex": ("female", "male"), "apoe4": ("e4_carrier", "no_e4"), "age": ("ge_median", "lt_median"),
          "pmi": ("ge_median", "lt_median"), "chemistry": ("10x_v3", "other"), "region": ("frontal", "other"),
          "sort": ("sorted", "unsorted")}
LIB = {"chemistry", "region", "sort"}
SUB_COLS = ["class", "flag", "level", "n_AD", "n_Control", "n_studies", "r", "rho", "sign", "pi1", "rep_rate",
            "jaccard", "n_sig", "n_ref", "null_size_r_q05", "null_size_r_q50", "null_size_r_q95", "p_size_r",
            "null_size_J_q025", "null_size_J_q975", "p_size_J", "null_size_pi1_q05", "p_size_pi1", "status",
            "null_study_r_q05", "null_study_r_q50", "p_study_r", "null_study_J_q025", "null_study_J_q975",
            "p_study_J", "null_study_degenerate"]
INT_COLS = ["class", "flag", "contrast", "estimable", "n_units", "n_donors", "repeated_donors", "n_AD_A", "n_C_A",
            "n_AD_B", "n_C_B", "assessable", "r_AB", "sign_AB", "dup_cor", "n_sig_int", "n_sig_int_fdr10",
            "pi1_int_all", "pi1_int_ref", "perm_n_sig_q95", "p_perm_n_sig", "perm_pi1_ref_q95", "p_perm_pi1_ref",
            "perm_r_AB_q05", "p_perm_r_AB", "n_perm", "status"]
FULL_COLS = ["class", "n_AD", "n_Control", "n_studies", "studies", "n_genes", "n_sig", "n_up", "n_down",
             "n_sig_edgeR", "r_logFC_limma_edgeR", "jaccard_limma_edgeR", "ref_set", "n_ref", "status"]

# class -> informative studies, per pool; flags: (estimable, AD_A, C_A, AD_B, C_B)
CLASSES = {
    "exc": {"astrocyte": ["GSE138852", "GSE243292", "GSE284141", "GSE303823", "GSE327289"],
            "glutamatergic neuron": ["GSE243292", "GSE284141", "GSE303823"],
            "microglial cell": ["GSE138852", "GSE243292", "GSE284141", "GSE303823", "GSE327289"],
            "T cell": ["GSE284141", "GSE327289"],
            "ependymal cell": []},
    "all": {"astrocyte": ["GSE138852", "GSE243292", "GSE263468", "GSE284141", "GSE303823", "GSE327289"],
            "glutamatergic neuron": ["GSE243292", "GSE263468", "GSE284141", "GSE303823"],
            "microglial cell": ["GSE138852", "GSE243292", "GSE263468", "GSE284141", "GSE303823", "GSE327289"],
            "T cell": ["GSE284141", "GSE327289"],
            "smooth muscle cell": ["GSE327289"],
            "ependymal cell": []},
}
RUN_OF = {"exc": {c: "exc2" for c in CLASSES["exc"]},
          "all": {"astrocyte": "all2_A", "glutamatergic neuron": "all2_A", "microglial cell": "all2_A",
                  "T cell": "all2_B", "smooth muscle cell": "all2_B", "ependymal cell": "all2_B"}}
SEX_RUN = {"exc": "exc_sex", "all": "all_sex"}

# planted cases: (pool, class, flag, level or contrast) -> overrides
PLANT_SUB = {
    ("exc", "astrocyte", "sex", "male"): {"p_size_r": 0.0099},                     # (a) only
    ("all", "microglial cell", "age", "ge_median"): {"p_size_r": 0.0099},          # (a) ...
    ("all", "astrocyte", "sort", "unsorted"): {"p_study_r": 0.0099},               # (a) via study-matched null
    ("exc", "microglial cell", "study", "leave out GSE327289"): {"p_size_r": 0.0297},
}
PLANT_INT = {
    ("all", "microglial cell", "age"): {"n_sig_int": 14, "p_perm_n_sig": 0.0198},  # ... and (b): matters
    ("all", "glutamatergic neuron", "region"): {"p_perm_pi1_ref": 0.0297},         # (b) only, via pi1
    ("exc", "microglial cell", "study", "GSE327289 vs rest"): {"n_sig_int": 2},    # study: matters
    ("exc", "astrocyte", "study", "GSE284141 vs rest"): {"n_sig_int": 1},          # study: interaction only
}


def design(pool, cl, flag, studies):
    """(estimable, counts AD_A, C_A, AD_B, C_B) in the shape of the real runs."""
    has = set(studies)
    big = "GSE263468" in has
    if flag == "sex":
        return bool(has & {"GSE284141", "GSE303823", "GSE327289", "GSE263468"}), (15, 7, 17, 9)
    if flag == "apoe4":
        return (big, (17, 3, 18, 22)) if big else (False, (13, 0, 11, 9))
    if flag == "age":
        if "GSE327289" in has or big:
            return True, (14, 6, 15, 5)
        return False, (0, 0, 12, 4)
    if flag == "pmi":
        return (True, (15, 12, 15, 9)) if big else ("GSE284141" in has, (7, 1, 5, 3))
    # library flags
    if big:
        return True, (12, 9, 20, 14)
    return False, (16, 7, 23, 9)


def rnum(lo, hi):
    return float(rng.uniform(lo, hi))


def sub_row(pool, cl, flag, level, nA, nC, nst, lib_all):
    r = {"class": cl, "flag": flag, "level": level, "n_AD": nA, "n_Control": nC, "n_studies": nst}
    if nA < 3 or nC < 3:
        r["status"] = "not assessable"
        return r
    rr = rnum(0.80, 0.99)
    med = min(0.995, rr + rnum(-0.03, 0.03))
    r.update(r=rr, rho=rr - 0.03, sign=rnum(0.95, 1), pi1=rnum(0.6, 1), rep_rate=rnum(0.3, 0.9),
             jaccard=rnum(0, 0.5), n_sig=int(rng.integers(0, 300)), n_ref=300, null_size_r_q05=med - 0.06,
             null_size_r_q50=med, null_size_r_q95=min(0.999, med + 0.02), p_size_r=round(rnum(0.06, 1) * 101) / 101,
             null_size_J_q025=0, null_size_J_q975=rnum(0.2, 0.5), p_size_J=rnum(0.1, 1), null_size_pi1_q05=0.5,
             p_size_pi1=rnum(0.1, 1), status="tested")
    if flag != "study":
        smed = min(0.995, rr + rnum(-0.02, 0.03))
        r.update(null_study_r_q05=smed - 0.04, null_study_r_q50=smed, p_study_r=round(rnum(0.06, 1) * 101) / 101,
                 null_study_J_q025=0, null_study_J_q975=rnum(0.2, 0.5), p_study_J=rnum(0.1, 1),
                 null_study_degenerate=False)
    r.update(PLANT_SUB.get((pool, cl, flag, level), {}))
    if lib_all and "p_study_r" in PLANT_SUB.get((pool, cl, flag, level), {}):
        r["p_size_r"] = 0.3
    return r


def int_row(pool, cl, flag, est, cnt, nunits, lib_all):
    A, B = LEVELS[flag]
    r = {"class": cl, "flag": flag, "contrast": f"{A} vs {B} x AD", "estimable": est, "n_units": nunits,
         "n_donors": nunits if not lib_all else nunits - 20, "repeated_donors": bool(lib_all and est),
         "n_AD_A": cnt[0], "n_C_A": cnt[1], "n_AD_B": cnt[2], "n_C_B": cnt[3], "assessable": min(cnt) >= 3}
    if min(cnt) >= 3:
        r.update(r_AB=rnum(0.6, 0.9), sign_AB=rnum(0.9, 1))
    if not est:
        r["status"] = "not separable (flag does not vary within any study holding both conditions)"
        return r
    q95 = float(rng.integers(1, 30))
    r.update(dup_cor=rnum(0.2, 0.6) if lib_all else np.nan, n_sig_int=int(rng.poisson(1)), n_sig_int_fdr10=2,
             pi1_int_all=rnum(0, 0.2), pi1_int_ref=rnum(0, 0.3), perm_n_sig_q95=q95,
             p_perm_n_sig=round(rnum(0.1, 1) * 101) / 101, perm_pi1_ref_q95=rnum(0.3, 0.6),
             p_perm_pi1_ref=round(rnum(0.1, 1) * 101) / 101, perm_r_AB_q05=rnum(0.5, 0.8),
             p_perm_r_AB=rnum(0.1, 1), n_perm=100, status="tested")
    r.update(PLANT_INT.get((pool, cl, flag), {}))
    return r


def write(df, path, cols):
    path.parent.mkdir(parents=True, exist_ok=True)
    df = df.reindex(columns=cols)
    for c in df.columns:
        if df[c].dtype == object and df[c].map(lambda x: isinstance(x, (bool, np.bool_))).any():
            df[c] = df[c].map(lambda x: "TRUE" if x is True or x is np.True_ else ("FALSE" if x is False or
                                                                                    x is np.False_ else x))
        elif df[c].dtype == bool:
            df[c] = df[c].map({True: "TRUE", False: "FALSE"})
    df.to_csv(path, sep="\t", index=False, na_rep="")


def main():
    for pool, classes in CLASSES.items():
        out = {}  # run -> lists
        for cl, studies in classes.items():
            run = RUN_OF[pool][cl]
            d = out.setdefault(run, {"full": [], "sub": [], "int": [], "xt": []})
            nA, nC = 10 + 6 * len(studies), 5 + 3 * len(studies)
            if not studies:
                d["full"].append({"class": cl, "n_AD": 0, "n_Control": 0, "n_studies": 0,
                                  "status": "not assessable (fewer than 3 donors of a condition)"})
                continue
            nsig = int(rng.integers(0, 900))
            d["full"].append({"class": cl, "n_AD": nA, "n_Control": nC, "n_studies": len(studies),
                              "studies": ",".join(studies), "n_genes": int(rng.integers(4000, 20000)), "n_sig": nsig,
                              "n_up": nsig // 2, "n_down": nsig - nsig // 2, "n_sig_edgeR": int(nsig * 1.1),
                              "r_logFC_limma_edgeR": rnum(0.92, 0.97), "jaccard_limma_edgeR": rnum(0.3, 0.6),
                              "ref_set": "FDR<0.05" if nsig >= 20 else "top 100 by P (fewer than 20 at FDR<0.05)",
                              "n_ref": nsig if nsig >= 20 else 100, "status": "tested"})
            for flag in ["sex", "apoe4", "age", "pmi", "chemistry", "region", "sort", "study"]:
                if flag == "study":
                    for s in studies:
                        k = len(studies) - 1
                        sA, sC = (nA - 6, nC - 3) if k else (0, 0)
                        d["sub"].append(sub_row(pool, cl, "study", f"leave out {s}", sA, sC, k, False))
                        if len(studies) > 1:
                            ir = {"class": cl, "flag": "study", "contrast": f"{s} vs rest", "estimable": True,
                                  "n_units": nA + nC, "n_sig_int": 0, "n_sig_int_fdr10": 0,
                                  "pi1_int_all": rnum(0, 0.1), "pi1_int_ref": rnum(0, 0.2)}
                            ir.update(PLANT_INT.get((pool, cl, "study", f"{s} vs rest"), {}))
                            d["int"].append(ir)
                    continue
                lib_all = pool == "all" and flag in LIB
                est, cnt = design(pool, cl, flag, studies)
                A, B = LEVELS[flag]
                d["sub"].append(sub_row(pool, cl, flag, A, cnt[0], cnt[1], 2, lib_all))
                d["sub"].append(sub_row(pool, cl, flag, B, cnt[2], cnt[3], 2, lib_all))
                d["int"].append(int_row(pool, cl, flag, est, cnt, sum(cnt), lib_all))
                for s in studies:
                    for cond in ["AD", "Control"]:
                        d["xt"].append({"class": cl, "flag": flag, "study": s, "condition": cond, "level": A,
                                        "units": 2, "donors": 2})
        for run, d in out.items():
            write(pd.DataFrame(d["full"]), RES / run / "summary_full.tsv", FULL_COLS)
            write(pd.DataFrame(d["sub"]), RES / run / "summary_subsets.tsv", SUB_COLS)
            write(pd.DataFrame(d["int"]), RES / run / "summary_interactions.tsv", INT_COLS)
            write(pd.DataFrame(d["xt"]), RES / run / "crosstabs.tsv",
                  ["class", "flag", "study", "condition", "level", "units", "donors"])
        # the sex re-run: the sex rows again (same numbers), as B2's exc_sex / all_sex runs
        runs = sorted(set(RUN_OF[pool].values()))
        tabs = {k: pd.concat([pd.read_csv(RES / r / f"{k}.tsv", sep="\t", keep_default_na=False) for r in runs])
                for k in ["summary_subsets", "summary_interactions", "crosstabs", "summary_full"]}
        for k, df in tabs.items():
            x = df if k == "summary_full" else df[df["flag"] == "sex"]
            (RES / SEX_RUN[pool]).mkdir(parents=True, exist_ok=True)
            x.to_csv(RES / SEX_RUN[pool] / f"{k}.tsv", sep="\t", index=False)
    print("synthetic B2 run tables written under", RES)


if __name__ == "__main__":
    main()
