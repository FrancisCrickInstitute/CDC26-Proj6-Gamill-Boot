"""Step 08 (after the review): neighbour-mixing and cluster nulls with the library design held fixed.

The review (analyses/review/B1_structure_review.md, findings 1 and 3) showed that permuting donors within study ignores
batch and library design (chemistry, region, sort), and that the plain mixing ratio compresses covariates with many
levels. This step, for one object, on the team's kNN graph (within-class edges) and resolution-1 clusters:

  * neighbour statistics per covariate: observed same-value fraction o, expectation e (random within class and unit),
    mixing = (1 - o) / (1 - e) and enrichment = o / e (comparable across covariates with different numbers of levels);
  * cNMI = I(cluster; V | class, stratum) / H(V | class, stratum);
  * donor-level covariates under three schemes (the review's, applied to these statistics):
      B1      unit study,                            donors permuted within study (reproduces step 02)
      design  unit study x batch x chem x region x sort, donors permuted within study
      design+batch  same unit, donors permuted within study x batch where every donor of the study sits in one batch
  * library-level covariates (vary inside GSE263468 donors) under two:
      B1      unit donor, libraries permuted within donor
      partial unit and blocks donor x the other two of chemistry / region / sort
  * enrichment over all within-class edges for every covariate, including donor, library and study (descriptive).
999 permutations for neighbour statistics, 199 for cNMI.
Usage: python 08_mixing_design_null.py <tag> [--perm 999] [--workdir work] [--tables tables] [--out results_v2/<tag>]
"""
import argparse
import os
import re
import sys
import time

import numpy as np
import pandas as pd
from scipy import sparse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import OBJECTS, harmonised_sample_id  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("tag")
ap.add_argument("--perm", type=int, default=999)
ap.add_argument("--perm-cnmi", type=int, default=199)
ap.add_argument("--workdir", default="work")
ap.add_argument("--tables", default="tables")
ap.add_argument("--out", default=None)
args = ap.parse_args()
TAG = args.tag
POOL, TEAM, PATH, SC, DC, LC = OBJECTS[TAG]
WD = os.path.join(args.workdir, TAG)
OUT = args.out or os.path.join("results_v2", TAG)
os.makedirs(OUT, exist_ok=True)
T0 = time.time()


def log(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)


CLUSTER = {"EXC_custom": "leiden_r1", "EXC_fable": "leiden_int_r1.0", "EXC_clawbio": "atlas_leiden",
           "ALL_custom": "leiden_r1", "ALL_fable": "leiden_r1.0"}[TAG]
LABEL = {"EXC_custom": "cell_type", "EXC_fable": "cell_type_coarse", "EXC_clawbio": "cell_type",
         "ALL_custom": "cell_type", "ALL_fable": "cell_type_coarse"}[TAG]
src = open(os.path.join(HERE, "02_structure_metrics.py")).read()
BROAD = eval(re.search(r"BROAD = (\{.*?\n\})", src, re.S).group(1))

obs = pd.read_parquet(os.path.join(WD, "obs.parquet"), columns=[SC, LC, LABEL, CLUSTER])
n = len(obs)
study_cell = obs[SC].astype(str).to_numpy()
lib_cell = np.array([harmonised_sample_id(TAG, a, b) for a, b in zip(study_cell, obs[LC].astype(str))], dtype=object)
libf = pd.read_csv(os.path.join(args.tables, "library_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
donf = pd.read_csv(os.path.join(args.tables, "donor_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
libs = np.array(sorted(set(lib_cell)), dtype=object)
L = len(libs)
lib_idx = pd.Index(libs).get_indexer(lib_cell)
lf = libf.loc[libs]
lib_donor = lf["donor_id"].to_numpy()
lib_study = lf["study"].to_numpy()
donors = np.array(sorted(set(lib_donor)), dtype=object)
lib_donor_idx = pd.Index(donors).get_indexer(lib_donor)
dfl = donf.loc[lib_donor]
cls_cell = np.array([BROAD[x] for x in obs[LABEL].astype(str)], dtype=object)
classes = np.array(sorted(set(cls_cell)), dtype=object)
C = len(classes)
cls_idx = pd.Index(classes).get_indexer(cls_cell)
clus = obs[CLUSTER].astype(str).to_numpy()
K = len(set(clus))
clus_idx = pd.factorize(pd.Series(clus))[0]


def clean(v):
    return np.array(["" if (x is None or str(x) in ("nan", "None")) else str(x) for x in v], dtype=object)


def chem3(row):  # step 02's definition
    c = row["chemistry_from_barcodes"] if row["chemistry_from_barcodes"].startswith("10x") else row["chemistry"]
    if row["chemistry"] == "dropseq":
        return "dropseq"
    return {"10x_3p_v3": "10x_v3", "10x_3p_v2": "10x_v2"}.get(c, "")


chem = clean([chem3(r) for _, r in lf.iterrows()])
region = clean(lf["region_flag"].to_numpy())
sortf = clean(lf["sort_flag"].to_numpy())
batch = clean(lf["batch"].to_numpy())
pool = "ALL" if POOL == "ALL" else "excGSE263468"
DCOV = {
    "AD_vs_Control": clean(np.where(np.isin(dfl["condition"], ["AD", "Control"]), dfl["condition"], "")),
    "condition": clean(dfl["condition"].to_numpy()),
    "sex": clean(dfl["sex_flag"].to_numpy()),
    "apoe4": clean(dfl["apoe4_flag"].to_numpy()),
    "age_flag": clean(dfl[f"age_flag_{pool}"].to_numpy()),
    "pmi_flag": clean(dfl[f"pmi_flag_{pool}"].to_numpy()),
}
LCOV = {"chemistry": chem, "region": region, "sort": sortf}


def codes(keys):
    return pd.factorize(pd.Series(keys))[0]


study_codes = codes(lib_study)
donor_codes = lib_donor_idx
design_codes = codes([f"{s}|{b}|{c}|{r}|{o}" for s, b, c, r, o in zip(lib_study, batch, chem, region, sortf)])
don_study = pd.Series(lib_study).groupby(lib_donor_idx).first().to_numpy()
don_batches = pd.Series(batch).groupby(lib_donor_idx).agg(lambda s: "|".join(sorted(set(s)))).to_numpy()
blk = don_study.copy().astype(object)
for s in np.unique(don_study):
    ii = don_study == s
    if all("|" not in b for b in don_batches[ii]) and len(set(don_batches[ii])) > 1:
        blk[ii] = np.array([f"{s}#{b}" for b in don_batches[ii]], dtype=object)
blk_study = codes(don_study)
blk_batch = codes(blk)

# ------------------------------------------------------------------ graph: within-class edge counts library x library
g = np.load(os.path.join(WD, "obsp_distances.npz"))
G_ = sparse.csr_matrix((g["data"], g["indices"], g["indptr"]), shape=tuple(g["shape"]))
rows = np.repeat(np.arange(n), np.diff(G_.indptr))
cols = G_.indices
keep = (cls_idx[rows] == cls_idx[cols]) & (rows != cols)
er, ec = rows[keep], cols[keep]
EM = np.bincount((cls_idx[er] * L + lib_idx[er]) * L + lib_idx[ec], minlength=C * L * L).reshape(C, L, L).astype(float)
del rows, cols, keep, er, ec, G_
NC = np.bincount(lib_idx * C + cls_idx, minlength=L * C).reshape(L, C).astype(float).T  # C x L
TC = np.bincount((clus_idx * L + lib_idx) * C + cls_idx, minlength=K * L * C).reshape(K, L, C).astype(float)
log(TAG, "cells", n, "libraries", L, "classes", C, "clusters", K)


def neigh(v, unit):
    """o, e, mixing, enrichment on within-class edges whose two ends share `unit` (codes per library)."""
    valid = v != ""
    cd = codes(np.where(valid, v, "\x00"))
    V = int(cd.max()) + 1
    same_u = unit[:, None] == unit[None, :]
    vm = valid[:, None] & valid[None, :] & same_u
    eq = (cd[:, None] == cd[None, :]) & vm
    o_num = (EM * eq[None]).sum()
    out = (EM * vm[None]).sum(axis=2)
    tot = out.sum()
    if tot == 0:
        return np.nan, np.nan, np.nan, np.nan
    U = int(unit.max()) + 1
    nc = NC * valid[None, :]
    key = unit * V + cd
    num = np.stack([np.bincount(key, weights=nc[c], minlength=U * V) for c in range(C)])
    den = np.stack([np.bincount(unit, weights=nc[c], minlength=U) for c in range(C)])
    p = np.divide(num[:, key], den[:, unit], out=np.zeros((C, L)), where=den[:, unit] > 0)
    e = float((out * p).sum() / tot)
    o = float(o_num / tot)
    return o, e, ((1 - o) / (1 - e) if e < 1 else np.nan), (o / e if e > 0 else np.nan)


def _mi_h(t):
    N = t.sum()
    if N == 0:
        return 0.0, 0.0
    p = t / N
    pr, pc = p.sum(1), p.sum(0)
    nz = p > 0
    mi = float((p[nz] * np.log(p[nz] / (pr[:, None] * pc[None, :])[nz])).sum())
    hc = float(-(pc[pc > 0] * np.log(pc[pc > 0])).sum())
    return mi, hc


def cnmi(v, strata):
    valid = v != ""
    cd = codes(np.where(valid, v, "\x00"))
    V = int(cd.max()) + 1
    S = int(strata.max()) + 1
    key = strata * V + cd
    oh = np.zeros((L, S * V))
    oh[np.flatnonzero(valid), key[valid]] = 1.0
    num = den = 0.0
    for c in range(C):
        tab = TC[:, :, c] @ oh  # K x (S*V)
        tab = tab.reshape(K, S, V)
        for s in range(S):
            t = tab[:, s, :]
            w = t.sum()
            if w == 0:
                continue
            m_, h_ = _mi_h(t)
            num += w * m_
            den += w * h_
    return num / den if den > 0 else np.nan


def perm_donor(v, blocks, r):
    dv = pd.Series(v).groupby(lib_donor_idx).first().reindex(range(len(donors))).to_numpy()
    new = dv.copy()
    for b in np.unique(blocks):
        idx = np.flatnonzero(blocks == b)
        ok = idx[np.array([dv[i] != "" for i in idx], dtype=bool)]
        new[ok] = dv[r.permutation(ok)]
    return new[lib_donor_idx]


def perm_lib(v, blocks, r):
    out = v.copy()
    for b in np.unique(blocks):
        idx = np.flatnonzero(blocks == b)
        if len(idx) > 1:
            out[idx] = v[r.permutation(idx)]
    return out


def run(name, v, unit, permfun, scheme):
    o, e, mx, en = neigh(v, unit)
    cn = cnmi(v, unit)
    r = np.random.default_rng(17)
    nm, ne, nc = [], [], []
    for b in range(args.perm):
        pv = permfun(r)
        _, _, m_, e_ = neigh(pv, unit)
        nm.append(m_)
        ne.append(e_)
        if b < args.perm_cnmi:
            nc.append(cnmi(pv, unit))
    nm, ne, nc = np.array(nm), np.array(ne), np.array(nc)
    ok = lambda a: np.sum(~np.isnan(a))  # noqa: E731
    return dict(object=TAG, covariate=name, scheme=scheme, obs_same=o, exp_same=e, mixing=mx, enrichment=en,
                mixing_null_mean=np.nanmean(nm), p_mixing=(1 + np.sum(nm <= mx)) / (1 + ok(nm)),
                enrichment_null_mean=np.nanmean(ne), p_enrichment=(1 + np.sum(ne >= en)) / (1 + ok(ne)),
                cnmi=cn, cnmi_null_mean=np.nanmean(nc), p_cnmi=(1 + np.sum(nc >= cn)) / (1 + ok(nc)),
                n_perm=args.perm, n_perm_cnmi=len(nc))


out = []
for name, v in DCOV.items():
    if len(set(v) - {""}) < 2:
        continue
    out.append(run(name, v, study_codes, lambda r: perm_donor(v, blk_study, r), "B1: unit study; donors within study"))
    out.append(run(name, v, design_codes, lambda r: perm_donor(v, blk_study, r), "design: unit study x design cell; donors within study"))
    out.append(run(name, v, design_codes, lambda r: perm_donor(v, blk_batch, r), "design+batch: unit study x design cell; donors within study x batch"))
    log(name, *[f"{x['scheme'].split(':')[0]} mix {x['mixing']:.3f} p {x['p_mixing']:.3f} enr {x['enrichment']:.3f} p {x['p_enrichment']:.3f} cnmi p {x['p_cnmi']:.3f}" for x in out[-3:]])
for name, v in LCOV.items():
    varies = (pd.DataFrame({"d": lib_donor_idx, "v": v}).groupby("d").v.nunique() > 1).any()
    if not varies:
        continue
    out.append(run(name, v, donor_codes, lambda r: perm_lib(v, donor_codes, r), "B1: unit donor; libraries within donor"))
    oth = [o for o in LCOV if o != name]
    blk_l = codes([f"{d}|{LCOV[oth[0]][i]}|{LCOV[oth[1]][i]}" for i, d in enumerate(lib_donor_idx)])
    out.append(run(name, v, blk_l, lambda r: perm_lib(v, blk_l, r), f"partial: unit and blocks donor x {oth[0]} x {oth[1]}"))
    log(name, *[f"{x['scheme'].split(':')[0]} mix {x['mixing']:.3f} p {x['p_mixing']:.3f} enr {x['enrichment']:.3f}" for x in out[-2:]])
res = pd.DataFrame(out)
res.to_csv(os.path.join(OUT, "mixing_design_null.tsv"), sep="\t", index=False)

# descriptive enrichment over all within-class edges, every covariate (comparable across numbers of levels)
desc = []
allunit = np.zeros(L, dtype=int)
for name, v in {"study": clean(lib_study), "donor": clean(lib_donor), "library": clean(libs), "batch_within_study": batch,
                **LCOV, **DCOV}.items():
    if len(set(v) - {""}) < 2:
        continue
    o, e, mx, en = neigh(v, allunit)
    desc.append(dict(object=TAG, covariate=name, n_levels=len(set(v) - {""}), obs_same=o, exp_same=e, mixing=mx, enrichment=en))
pd.DataFrame(desc).to_csv(os.path.join(OUT, "neighbour_enrichment_all_edges.tsv"), sep="\t", index=False)
log("DONE")
