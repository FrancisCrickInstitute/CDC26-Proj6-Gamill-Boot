"""SYNTHETIC test tables for s6_de.py (section 6, B2). Never real results.

Writes, under test_data/s6/results/<run>/, small tables with exactly the columns that B2's
scripts/04_de_sensitivity.R writes (summary_full.tsv, summary_subsets.tsv, summary_interactions.tsv with the paired
library-flag columns, crosstabs.tsv) and B2's scripts/06_study_null.R writes (study_interaction_null.tsv), in B2's
run folders as of its 14:45 UTC hand-back: primary exc3, all3_A, all3_B, exc3_studynull, all3_studynull; unrestricted
exc2, all2_A, all2_B, exc_studynull, all_studynull. The design (which flags are estimable or assessable in which
class) follows the shape of the real runs; every number is random, with a few cases planted so that each verdict,
each 'one criterion only' path, the pseudo-study null and the paired test are exercised. As in the real hand-back,
one ALL class (glutamatergic neuron) is still running: it is absent from all3_A, and tables/README.md says
'pending'. Also writes tables/batch_restriction_effect.tsv (as B2's 07_compare_batch.py), tables/README.md and a
short report.md with the sentences s6_de.py reads.

Then B2's own 05_summarise.py (a copy, never edited) turns the run tables into the tables the report reads:

    python make_test_tables.py
    python <copy of B2's 05_summarise.py> --res test_data/s6/results --out test_data/s6 --set primary
    python <copy of B2's 05_summarise.py> --res test_data/s6/results --out test_data/s6 --set unrestricted
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
TAB = HERE / "tables"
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
INT_COLS = ["class", "flag", "contrast", "estimable", "int_method", "n_pair_AD", "n_pair_C", "n_units", "n_donors",
            "repeated_donors", "n_AD_A", "n_C_A", "n_AD_B", "n_C_B", "assessable", "r_AB", "sign_AB", "n_sig_int",
            "n_sig_int_fdr10", "pi1_int_all", "pi1_int_ref", "perm_n_sig_q95", "p_perm_n_sig", "perm_pi1_ref_q95",
            "p_perm_pi1_ref", "perm_r_AB_q05", "p_perm_r_AB", "n_perm", "status"]
FULL_COLS = ["class", "n_AD", "n_Control", "n_studies", "studies", "n_genes", "n_sig", "n_up", "n_down",
             "n_sig_edgeR", "r_logFC_limma_edgeR", "jaccard_limma_edgeR", "ref_set", "n_ref", "status"]
XT_COLS = ["class", "flag", "study", "condition", "level", "units", "donors"]

# class -> informative studies, per pool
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
RUN_OF = {"exc": {c: "exc3" for c in CLASSES["exc"]},
          "all": {"astrocyte": "all3_A", "glutamatergic neuron": "all3_A", "microglial cell": "all3_A",
                  "T cell": "all3_B", "smooth muscle cell": "all3_B", "ependymal cell": "all3_B"}}
PENDING = {("all", "glutamatergic neuron")}  # still running in the synthetic hand-back
UNRESTRICTED = {"exc3": "exc2", "all3_A": "all2_A", "all3_B": "all2_B"}
STUDYNULL = {"exc": ("exc3_studynull", "exc_studynull"), "all": ("all3_studynull", "all_studynull")}

# planted cases: (pool, class, flag, level or contrast) -> overrides
PLANT_SUB = {
    ("exc", "astrocyte", "sex", "male"): {"p_size_r": 0.0099},                     # (a) only
    ("all", "microglial cell", "age", "ge_median"): {"p_size_r": 0.0099},          # (a) ...
    ("all", "astrocyte", "sort", "unsorted"): {"p_study_r": 0.0099},               # (a) via study-matched null
    ("exc", "microglial cell", "study", "leave out GSE327289"): {"p_size_r": 0.0297},
    ("all", "astrocyte", "study", "leave out GSE263468"): {"p_size_r": 0.0396},
}
PLANT_INT = {
    ("all", "microglial cell", "age"): {"n_sig_int": 14, "p_perm_n_sig": 0.0198},  # ... and (b): matters
    ("all", "microglial cell", "region"): {"n_sig_int": 60, "perm_n_sig_q95": 40,  # (b) only, paired test
                                           "p_perm_n_sig": 0.0396},
    ("exc", "microglial cell", "study", "GSE327289 vs rest"): {"n_sig_int": 11},   # study: matters, calibrated
    ("exc", "astrocyte", "study", "GSE284141 vs rest"): {"n_sig_int": 1},          # study: interaction only
    ("all", "astrocyte", "study", "GSE263468 vs rest"): {"n_sig_int": 2},          # study: matters, no null
}
NO_STUDY_NULL = {("all", "astrocyte", "GSE263468")}  # larger than the donors outside it
PAIRS = {("all", "astrocyte", "chemistry"): (4, 2)}  # too few paired donors: not assessable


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
    if lib_all and est:
        pa, pc = PAIRS.get((pool, cl, flag), (11, 6))
        r.update(int_method="paired within-donor differences", n_pair_AD=pa, n_pair_C=pc)
    else:
        r["int_method"] = "within-study interaction"
    if min(cnt) >= 3:
        r.update(r_AB=rnum(0.6, 0.9), sign_AB=rnum(0.9, 1))
    if not est:
        r["status"] = "not separable (flag does not vary within any study holding both conditions)"
        return r
    q95 = float(rng.integers(1, 30))
    r.update(n_sig_int=int(rng.poisson(1)), n_sig_int_fdr10=2, pi1_int_all=rnum(0, 0.2), pi1_int_ref=rnum(0, 0.3),
             perm_n_sig_q95=q95, p_perm_n_sig=round(rnum(0.1, 1) * 101) / 101, perm_pi1_ref_q95=rnum(0.3, 0.6),
             p_perm_pi1_ref=round(rnum(0.1, 1) * 101) / 101, perm_r_AB_q05=rnum(0.5, 0.8),
             p_perm_r_AB=rnum(0.1, 1), n_perm=100, status="tested")
    r.update(PLANT_INT.get((pool, cl, flag), {}))
    return r


def write(df, path, cols):
    path.parent.mkdir(parents=True, exist_ok=True)
    df = df.reindex(columns=cols)
    for c in df.columns:
        if df[c].map(lambda x: isinstance(x, (bool, np.bool_))).any():
            df[c] = df[c].map(lambda x: ("TRUE" if x else "FALSE") if isinstance(x, (bool, np.bool_)) else x)
    df.to_csv(path, sep="\t", index=False, na_rep="")


def main():
    for pool, classes in CLASSES.items():
        out = {}
        snull = []
        for cl, studies in classes.items():
            if (pool, cl) in PENDING:
                continue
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
                            if (pool, cl, s) in NO_STUDY_NULL:
                                snull.append({"class": cl, "study": s, "status": "study larger than the rest",
                                              "draws": ""})
                            else:
                                draws = rng.poisson(0.2, 100)
                                snull.append({"class": cl, "study": s, "status": "tested",
                                              "draws": ",".join(str(int(x)) for x in draws)})
                    continue
                lib_all = pool == "all" and flag in LIB
                est, cnt = design(pool, cl, flag, studies)
                A, B = LEVELS[flag]
                d["sub"].append(sub_row(pool, cl, flag, A, cnt[0], cnt[1], 2, lib_all))
                d["sub"].append(sub_row(pool, cl, flag, B, cnt[2], cnt[3], 2, lib_all))
                d["int"].append(int_row(pool, cl, flag, est, cnt, sum(cnt), lib_all))
                for s in studies:
                    for cond in ["AD", "Control"]:
                        for lev in ((A, B) if s in ("GSE327289", "GSE263468") else (A,)):
                            d["xt"].append({"class": cl, "flag": flag, "study": s, "condition": cond, "level": lev,
                                            "units": 2, "donors": 2})
        for run, d in out.items():
            for rdir, bump in [(run, 0), (UNRESTRICTED[run], 1)]:
                ints = pd.DataFrame(d["int"])
                if bump:  # the unrestricted runs: more heterogeneity for the planted study row
                    m = (ints["flag"] == "study") & (ints["n_sig_int"] > 0)
                    ints.loc[m, "n_sig_int"] = ints.loc[m, "n_sig_int"] * 9
                write(pd.DataFrame(d["full"]), RES / rdir / "summary_full.tsv", FULL_COLS)
                write(pd.DataFrame(d["sub"]), RES / rdir / "summary_subsets.tsv", SUB_COLS)
                write(ints, RES / rdir / "summary_interactions.tsv", INT_COLS)
                write(pd.DataFrame(d["xt"]), RES / rdir / "crosstabs.tsv", XT_COLS)
        for rdir in STUDYNULL[pool]:
            write(pd.DataFrame(snull), RES / rdir / "study_interaction_null.tsv", ["class", "study", "status", "draws"])
    # 07_compare_batch.py's table
    TAB.mkdir(parents=True, exist_ok=True)
    rows = []
    for pool, classes in CLASSES.items():
        for cl, st in classes.items():
            if not st or (pool, cl) in PENDING:
                continue
            a = int(rng.integers(5, 600))
            b = a if "GSE327289" not in st else int(a * rnum(0.3, 1.2))
            rows.append({"pool": pool, "class": cl, "n_sig_unrestricted": a, "n_sig_restricted": b,
                         "n_both": min(a, b), "jaccard": min(a, b) / max(a, b, 1),
                         "r_logFC_union": 1.0 if a == b else rnum(0.985, 0.999)})
    pd.DataFrame(rows).to_csv(TAB / "batch_restriction_effect.tsv", sep="\t", index=False)
    (TAB / "README.md").write_text(
        "# B2 tables: SYNTHETIC test state\n\n"
        "| File | Pool | State | Runs merged |\n|---|---|---|---|\n"
        "| `verdicts_exc.tsv`, `interactions_exc.tsv` | excGSE263468 | **final** (4 classes; ependymal not testable) "
        "| `exc3` (job 11111111) |\n"
        "| `verdicts_all.tsv`, `interactions_all.tsv` | ALL | **partial**: 4 classes final (astrocyte, microglial "
        "cell, T cell, smooth muscle cell); **glutamatergic neuron pending** | `all3_B` (22222222, done) + `all3_A` "
        "(33333333, running; expected about 99:99 UTC) |\n"
        "| `*_exc_unrestricted.*` | excGSE263468 | final (superseded by primary) | `exc2` |\n")
    (HERE / "report.md").write_text(
        "# B2: SYNTHETIC test report (interim)\n\nAgent B2, **interim report written 99:98 UTC**.\n\n"
        "## 2. What it says (excGSE263468)\n\n"
        "**GSE327289 changes the microglial findings.** Without it, 11 genes have a different AD effect in GSE327289 "
        "than elsewhere, where random pseudo-studies of its size give at most 1 at the 95th percentile (P = 0.02): "
        "GENEA, GENEB (all weaker AD effects there), GENEC (stronger).\n\n"
        "## 3. ALL pool (seven studies, with GSE263468): interim\n\n"
        "- **Chemistry in GABAergic interneurons:** synthetic. In the glutamatergic neurons, the pending run shows "
        "777 interaction genes against a null 95th percentile of 7 (verdict pending).\n")
    write_review()
    print("synthetic B2 run tables written under", RES)


def write_review():
    """A SYNTHETIC review of B2, with the sentences s6_de.py reads from the real review's prose and checks."""
    d = HERE / "review"
    (d / "B2_checks").mkdir(parents=True, exist_ok=True)
    (d / "B2_de_review.md").write_text(
        "# SYNTHETIC review of B2\n\n## Verdict\n\n**Sound with corrections, and two of them are major.** Synthetic.\n\n"
        "For 9 of the 11 exc interaction genes, the AD effect in GSE327289 has the opposite sign to the rest; "
        "GENEA is near zero there (−0.1).\n\n"
        "- Leaving out one GSE327289 donor gives anywhere from 0 to 9 genes.\n"
        "- Dropping any one of two donors (synthetic) gives none at all.\n"
        "- **ALL.** The 14 genes are stable: 10–20 when one donor is left out.\n\n"
        "Without GSE327289 every one of the 252 full-data microglia genes keeps its sign. In ALL, all 462 genes "
        "keep their sign.\n\n"
        "**Who is in the test.** Only donors with both levels: **11 AD and 6 control**, for both classes.\n\n"
        "In 5 of the 8 donors the v3 and \"other\" units come from different regions. The ratio of v3 to \"other\" "
        "UMIs ranges from 0.5 to 99 across the eight donors.\n\n"
        "A random donor group of the study's size gives at least one FDR < 0.05 gene with probability 2% to 40% "
        "(median 9%). For GABAergic interneurons in ALL it is 15–30%.\n\n"
        "**Criterion (a).** GSE263468 holds 50% of the class's counts.\n\n"
        "The shortfall correlates with the share: Spearman 0.61 (exc, 30 rows) and 0.66 (ALL, 20 rows).\n\n"
        "GSE327289 holds 70% of the endothelial counts, 60% of the pericyte counts and 75% of the fibroblast counts, "
        "and all of the T cells.\n\n- Across the sets, 50–100% give no gene, yet the maxima reach 1,234 genes.\n")
    (d / "B2_checks" / "out_r3b_chem_indep.txt").write_text(
        "GABAergic interneuron : r(...) all genes 0.4 ; FDR<0.05 genes 0.85 ; same sign 0.9\n"
        "glutamatergic neuron : r(...) all genes 0.4 ; FDR<0.05 genes 0.88 ; same sign 0.9\n")
    (d / "B2_checks" / "out_p_checks.txt").write_text(
        "== 1a synthetic\nsets 40 P(>=1) median 0.08 share of sets with P(>=1) > 0.05: 0.6\n")


if __name__ == "__main__":
    main()
