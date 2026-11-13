"""Step 09 (after the review): do the AD associations of ALL custom clusters 4 and 25 survive with the design held fixed?

Step 02 F compared, per cluster, the share of each donor's class-matched nuclei that fall in the cluster, AD against
Control, within study, labels permuted within study. In ALL the GSE263468 donors' libraries differ in chemistry, region
and sort, and that mix differs by condition (review finding 1). Here:
  B1      unit donor; strata study; donors permuted within study (reproduces step 02)
  design  unit donor x library design cell (batch, chemistry, region, sort); strata study x design cell;
          donor labels permuted within study x batch blocks (study where donors span batches), the same permutation
          applied to every stratum a donor appears in
plus per-study effects and leave-one-study-out under the design scheme. 4,999 permutations.
Usage: python 09_cluster_ad_design.py <workdir> <tables> <out.tsv> [clusters...]
"""
import os
import re
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import harmonised_sample_id  # noqa: E402

WORK, TAB, OUTF = sys.argv[1:4]
CLS = sys.argv[4:] or ["4", "25"]
TAG = "ALL_custom"
NP = 4999
MIN = 20
src = open(os.path.join(HERE, "02_structure_metrics.py")).read()
BROAD = eval(re.search(r"BROAD = (\{.*?\n\})", src, re.S).group(1))
obs = pd.read_parquet(os.path.join(WORK, TAG, "obs.parquet"), columns=["study", "sample_id", "cell_type", "leiden_r1"])
lib = np.array([harmonised_sample_id(TAG, a, b) for a, b in zip(obs["study"].astype(str), obs["sample_id"].astype(str))])
lf = pd.read_csv(os.path.join(TAB, "library_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
df = pd.read_csv(os.path.join(TAB, "donor_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")


def chem3(r):
    c = r["chemistry_from_barcodes"] if r["chemistry_from_barcodes"].startswith("10x") else r["chemistry"]
    return "dropseq" if r["chemistry"] == "dropseq" else {"10x_3p_v3": "10x_v3", "10x_3p_v2": "10x_v2"}.get(c, "")


lf["chem3"] = [chem3(r) for _, r in lf.iterrows()]
lf["design"] = lf["study"] + "|" + lf["batch"] + "|" + lf["chem3"] + "|" + lf["region_flag"] + "|" + lf["sort_flag"]
cells = pd.DataFrame({"lib": lib, "cls": obs["cell_type"].astype(str).map(BROAD).to_numpy(),
                      "k": obs["leiden_r1"].astype(str).to_numpy()})
cells["donor"] = lf.loc[cells["lib"], "donor_id"].to_numpy()
cells["study"] = lf.loc[cells["lib"], "study"].to_numpy()
cells["design"] = lf.loc[cells["lib"], "design"].to_numpy()
cond = df["condition"]
donors = sorted(set(cells["donor"]))
dstudy = cells.groupby("donor")["study"].first()
dbatch = lf.groupby("donor_id")["batch"].agg(lambda s: "|".join(sorted(set(s))))
block = {}
for s in dstudy.unique():
    ds = dstudy.index[dstudy == s]
    single = all("|" not in dbatch[d] for d in ds) and dbatch[ds].nunique() > 1
    for d in ds:
        block[d] = f"{s}#{dbatch[d]}" if single else s


def table(k, unit_cols):
    maj = cells.loc[cells["k"] == k, "cls"].value_counts().index[0]
    sub = cells[cells["cls"] == maj]
    g = sub.groupby(unit_cols).agg(n=("k", "size"), hit=("k", lambda x: (x == k).sum())).reset_index()
    g = g[g["n"] >= MIN]
    g["prop"] = g["hit"] / g["n"]
    g["cond"] = cond.loc[g["donor"]].to_numpy()
    g = g[g["cond"].isin(["AD", "Control"])]
    return maj, g


DIDX = {d: i for i, d in enumerate(donors)}
LAB0 = np.array([{"AD": 1, "Control": 0}.get(cond.get(d, ""), -1) for d in donors])


def prep(g, stratum_col, studies=None):
    """per stratum: donor indices, proportions, study"""
    out = []
    for s_, sub in g.groupby(stratum_col):
        st = sub["study"].iloc[0]
        if studies is not None and st not in studies:
            continue
        out.append((np.array([DIDX[d] for d in sub["donor"]]), sub["prop"].to_numpy(), st))
    return out


def stat(strata, lab):
    num = den = 0.0
    per = {}
    for di, pr, st in strata:
        l = lab[di]
        a, b = pr[l == 1], pr[l == 0]
        if len(a) < 2 or len(b) < 2:
            continue
        w = len(a) * len(b) / (len(a) + len(b))
        num += w * (a.mean() - b.mean())
        den += w
        x = per.setdefault(st, [0.0, 0.0])
        x[0] += w * (a.mean() - b.mean())
        x[1] += w
    return (num / den if den else np.nan), {k_: v[0] / v[1] for k_, v in per.items()}


def perm_test(g, stratum_col, blocks, studies=None, seed=5):
    strata = prep(g, stratum_col, studies)
    t0, per = stat(strata, LAB0)
    r = np.random.default_rng(seed)
    bl = np.array([blocks[d] for d in donors])
    groups = [np.flatnonzero((bl == b) & (LAB0 >= 0)) for b in np.unique(bl)]
    null = []
    for _ in range(NP):
        lab = LAB0.copy()
        for ii in groups:
            lab[ii] = LAB0[r.permutation(ii)]
        null.append(stat(strata, lab)[0])
    null = np.abs(np.array(null))
    return t0, (1 + np.sum(null >= abs(t0))) / (1 + np.sum(~np.isnan(null))), per


rows = []
for k in CLS:
    maj, gd = table(k, ["donor", "study"])
    _, gu = table(k, ["donor", "study", "design"])
    t, p, per = perm_test(gd, "study", {d: dstudy[d] for d in donors})
    rows.append(dict(cluster=k, majority_class=maj, scheme="B1: unit donor; strata study; donors within study",
                     diff_AD_minus_Control=t, p=p, n_units=len(gd), per_study=per))
    t, p, per = perm_test(gu, "design", block)
    rows.append(dict(cluster=k, majority_class=maj, scheme="design: unit donor x design cell; strata study x design; donors within study x batch",
                     diff_AD_minus_Control=t, p=p, n_units=len(gu), per_study=per))
    for s in sorted(per):
        t3, p3, _ = perm_test(gu, "design", block, studies={s})
        rows.append(dict(cluster=k, majority_class=maj, scheme=f"design, {s} only", diff_AD_minus_Control=t3, p=p3,
                         n_units=len(gu)))
        keep = [x for x in per if x != s]
        t2, p2, _ = perm_test(gu, "design", block, studies=set(keep))
        rows.append(dict(cluster=k, majority_class=maj, scheme=f"design, leave out {s}", diff_AD_minus_Control=t2, p=p2,
                         n_units=len(gu)))
    print(k, maj, [(r_["scheme"][:22], round(r_["diff_AD_minus_Control"], 4), r_["p"]) for r_ in rows if r_["cluster"] == k], flush=True)
out = pd.DataFrame(rows)
out["per_study"] = out["per_study"].apply(lambda d: "; ".join(f"{k_} {v:+.3f}" for k_, v in d.items()) if isinstance(d, dict) else "")
out.to_csv(OUTF, sep="\t", index=False)
