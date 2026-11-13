"""Reviewer's check of B1 step 02, part A/D (variance explained within unit and its restricted-permutation null).

Reads B1's extracted obs and primary embedding and B1's flag tables (read-only). Writes one TSV to <out>.
For each object:
  1. reproduces B1's r2_within_unit and p for donor-level covariates (strata = study, donors permuted within study)
     and library-level covariates (strata = donor, libraries permuted within donor);
  2. donor-level covariates with the library design held fixed: strata = study x design cell (batch, chemistry,
     region, sort), donors permuted within study, or within study x batch where every donor of the study sits in one
     batch (GSE327289, GSE284141);
  3. library-level covariates each with the other two held fixed (strata and permutation blocks = donor x the others);
  4. per-study share of the AD_vs_Control between-group sum of squares;
  5. nuclear depth (log genes): slope within class (B1), within class x study, within class x library.
Usage: python rv_perm.py <tag> <b1_dir> <out_dir> [n_perm]
"""
import os
import sys

import numpy as np
import pandas as pd

TAG, B1, OUTD = sys.argv[1], sys.argv[2], sys.argv[3]
NP = int(sys.argv[4]) if len(sys.argv) > 4 else 999
os.makedirs(OUTD, exist_ok=True)

OBJ = {  # study col, library col, embedding, label col, n_genes col
    "EXC_custom": ("study", "sample_id", "X_pca_harmony", "cell_type", "n_genes_by_counts"),
    "EXC_fable": ("study", "sample", "X_pca_harmony", "cell_type_coarse", "n_genes_by_counts"),
    "EXC_clawbio": ("dataset", "sample", "X_scvi", "cell_type", "n_genes_by_counts"),
    "ALL_custom": ("study", "sample_id", "X_pca_harmony", "cell_type", "n_genes_by_counts"),
    "ALL_fable": ("study", "sample_id", "X_pca_harmony", "cell_type_coarse", "n_genes_by_counts"),
}
SC, LC, EMB, LAB, NG = OBJ[TAG]


def harmonised_sample_id(tag, study, sample):  # copied from B1 scripts/common.py
    s = str(sample)
    if tag == "EXC_custom":
        s = s.split(":", 1)[1]
        if study == "GSE243292":
            s = "S" + s.replace("sample", "")
        elif study == "GSE284141":
            s = "S%02d" % int(s.lstrip("S"))
        return f"{study}_{s}"
    if tag == "EXC_clawbio":
        return f"{study}_{s}"
    rest = s.split("_", 1)[1]
    if study == "GSE243292" and not rest.startswith("S"):
        rest = "S" + rest
    if study == "GSE284141" and not rest.startswith("S"):
        rest = "S%02d" % int(rest)
    return f"{study}_{rest}"


# broad classes: B1's BROAD dict, read from its script so the classes are identical
src = open(os.path.join(B1, "scripts", "02_structure_metrics.py")).read()
i0 = src.index("BROAD = {")
i1 = src.index("}\n", i0) + 1
ns = {}
exec(src[i0:i1], ns)
BROAD = ns["BROAD"]

cols = [SC, LC, LAB] + ([NG] if NG else [])
obs = pd.read_parquet(os.path.join(B1, "work", TAG, "obs.parquet"), columns=cols)
n = len(obs)
study_cell = obs[SC].astype(str).to_numpy()
lib_cell = np.array([harmonised_sample_id(TAG, a, b) for a, b in zip(study_cell, obs[LC].astype(str))], dtype=object)
libf = pd.read_csv(os.path.join(B1, "tables", "library_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
donf = pd.read_csv(os.path.join(B1, "tables", "donor_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
libs = np.array(sorted(set(lib_cell)), dtype=object)
L = len(libs)
lib_idx = pd.Index(libs).get_indexer(lib_cell)
lf = libf.loc[libs]
lib_donor = lf["donor_id"].to_numpy()
lib_study = lf["study"].to_numpy()
donors = np.array(sorted(set(lib_donor)), dtype=object)
lib_donor_idx = pd.Index(donors).get_indexer(lib_donor)
dfl = donf.loc[lib_donor]
cls_cell = np.array([BROAD[x] for x in obs[LAB].astype(str)], dtype=object)
classes = np.array(sorted(set(cls_cell)), dtype=object)
C = len(classes)
cls_idx = pd.Index(classes).get_indexer(cls_cell)


def chem3(row):  # B1's definition
    c = row["chemistry_from_barcodes"] if row["chemistry_from_barcodes"].startswith("10x") else row["chemistry"]
    if row["chemistry"] == "dropseq":
        return "dropseq"
    return {"10x_3p_v3": "10x_v3", "10x_3p_v2": "10x_v2"}.get(c, "")


def clean(v):
    return np.array(["" if (x is None or str(x) in ("nan", "None")) else str(x) for x in v], dtype=object)


chem = clean([chem3(r) for _, r in lf.iterrows()])
region = clean(lf["region_flag"].to_numpy())
sortf = clean(lf["sort_flag"].to_numpy())
batch = clean(lf["batch"].to_numpy())
pool = "ALL" if TAG.startswith("ALL") else "excGSE263468"
COV = {
    "AD_vs_Control": (clean(np.where(np.isin(dfl["condition"], ["AD", "Control"]), dfl["condition"], "")), "cat"),
    "condition": (clean(dfl["condition"].to_numpy()), "cat"),
    "sex": (clean(dfl["sex_flag"].to_numpy()), "cat"),
    "apoe4": (clean(dfl["apoe4_flag"].to_numpy()), "cat"),
    "age_flag": (clean(dfl[f"age_flag_{pool}"].to_numpy()), "cat"),
    "pmi_flag": (clean(dfl[f"pmi_flag_{pool}"].to_numpy()), "cat"),
}
pooled = dfl["donor_pooled"].to_numpy() == "True"
for nm, col in [("age", "age"), ("pmi", "pmi_h")]:
    v = pd.to_numeric(dfl[col], errors="coerce").to_numpy(dtype=float)
    COV[nm] = (np.where(pooled, np.nan, v), "num")


def codes_of(keys):
    return pd.factorize(pd.Series(keys))[0]


study_codes = codes_of(lib_study)
donor_codes = lib_donor_idx
design = np.array([f"{s}|{b}|{c}|{r}|{o}" for s, b, c, r, o in zip(lib_study, batch, chem, region, sortf)], dtype=object)
design_codes = codes_of(design)

# donor permutation blocks: study, or study x batch when every donor of the study has a single batch
don_study = pd.Series(lib_study).groupby(lib_donor_idx).first().to_numpy()
don_batches = pd.Series(batch).groupby(lib_donor_idx).agg(lambda s: "|".join(sorted(set(s)))).to_numpy()
blk = don_study.copy().astype(object)
for s in np.unique(don_study):
    ii = don_study == s
    if all("|" not in b for b in don_batches[ii]) and len(set(don_batches[ii])) > 1:
        blk[ii] = np.array([f"{s}#{b}" for b in don_batches[ii]], dtype=object)
blk_study = codes_of(don_study)
blk_batch = codes_of(blk)

x = np.load(os.path.join(B1, "work", TAG, f"obsm_{EMB}.npy")).astype(np.float64)
x -= x.mean(0)
gi = lib_idx * C + cls_idx
A_n = np.bincount(gi, minlength=L * C).reshape(L, C).astype(float)
A_sum = np.zeros((L * C, x.shape[1]))
np.add.at(A_sum, gi, x)
A_sum = A_sum.reshape(L, C, -1)
A_ss = np.bincount(gi, weights=(x * x).sum(1), minlength=L * C).reshape(L, C)


def _group_ss(n_, s_, gid, G):
    gn = np.bincount(gid, weights=n_, minlength=G)
    gs = np.zeros((G, s_.shape[1]))
    np.add.at(gs, gid, s_)
    ok = gn > 0
    return float(((gs[ok] ** 2).sum(1) / gn[ok]).sum())


def r2(v, kind, strata, per_study=False):
    """B1's r2_stats (SSB/SST pooled over classes) with arbitrary per-library strata."""
    if kind == "cat":
        valid = np.array([t != "" for t in v])
        cd = pd.factorize(pd.Series(v).where(valid, None))[0]
    else:
        valid = ~np.isnan(v)
    S = int(strata.max()) + 1
    ssb = sst = 0.0
    by_study = {}
    for c in range(C):
        m = valid & (A_n[:, c] > 0)
        if m.sum() < 2:
            continue
        n_, s_, q_ = A_n[m, c], A_sum[m, c], A_ss[m, c]
        st = strata[m]
        base = _group_ss(n_, s_, st, S)
        sst += q_.sum() - base
        if kind == "cat":
            g = cd[m]
            G = int(g.max()) + 1
            ssb += _group_ss(n_, s_, st * G + g, S * G) - base
            if per_study:
                for sname in np.unique(lib_study[m]):
                    mm = lib_study[m] == sname
                    b0 = _group_ss(n_[mm], s_[mm], st[mm], S)
                    by_study[sname] = by_study.get(sname, 0.0) + _group_ss(n_[mm], s_[mm], st[mm] * G + g[mm], S * G) - b0
        else:
            vv = v[m]
            for s in np.unique(st):
                mm = st == s
                if mm.sum() < 2:
                    continue
                w = n_[mm]
                vb = (w * vv[mm]).sum() / w.sum()
                dv = vv[mm] - vb
                svv = (w * dv * dv).sum()
                if svv <= 0:
                    continue
                sxv = (dv[:, None] * s_[mm]).sum(0)
                ssb += float((sxv ** 2).sum() / svv)
    if per_study:
        return ssb / sst, {k: b / sst for k, b in by_study.items()}
    return ssb / sst if sst > 0 else np.nan


def perm_donor(v, kind, blocks, r):
    dv = pd.Series(v).groupby(lib_donor_idx).first().reindex(range(len(donors))).to_numpy()
    new = dv.copy()
    for b in np.unique(blocks):
        idx = np.flatnonzero(blocks == b)
        ok = idx[np.array([dv[i] != "" for i in idx], dtype=bool)] if kind == "cat" else idx[~np.isnan(dv[idx].astype(float))]
        new[ok] = dv[r.permutation(ok)]
    return new[lib_donor_idx]


def perm_lib(v, blocks, r):
    out = v.copy()
    for b in np.unique(blocks):
        idx = np.flatnonzero(blocks == b)
        if len(idx) > 1:
            out[idx] = v[r.permutation(idx)]
    return out


def test(name, v, kind, strata, permfun):
    o = r2(v, kind, strata)
    r = np.random.default_rng(17)
    nul = np.array([r2(permfun(r), kind, strata) for _ in range(NP)])
    return dict(r2=o, null_mean=np.nanmean(nul), null_q95=np.nanquantile(nul, 0.95),
                p=(1 + np.sum(nul >= o)) / (1 + np.sum(~np.isnan(nul))))


rows = []
for nm, (v, kind) in COV.items():
    a = test(nm, v, kind, study_codes, lambda r: perm_donor(v, kind, blk_study, r))
    rows.append(dict(object=TAG, covariate=nm, variant="B1: strata study; donors within study", **a))
    b = test(nm, v, kind, design_codes, lambda r: perm_donor(v, kind, blk_study, r))
    rows.append(dict(object=TAG, covariate=nm, variant="strata study x design cell; donors within study", **b))
    c = test(nm, v, kind, design_codes, lambda r: perm_donor(v, kind, blk_batch, r))
    rows.append(dict(object=TAG, covariate=nm, variant="strata study x design cell; donors within study x batch", **c))
    print(nm, rows[-3]["r2"], rows[-3]["p"], rows[-1]["r2"], rows[-1]["p"], flush=True)

# per-study contributions to AD_vs_Control (B1 strata)
tot, bys = r2(COV["AD_vs_Control"][0], "cat", study_codes, per_study=True)
for s, b in bys.items():
    rows.append(dict(object=TAG, covariate="AD_vs_Control", variant=f"share of SSB from {s} (B1 strata)", r2=b))
tot, bys = r2(COV["AD_vs_Control"][0], "cat", design_codes, per_study=True)
for s, b in bys.items():
    rows.append(dict(object=TAG, covariate="AD_vs_Control", variant=f"share of SSB from {s} (design strata)", r2=b))

# library-level covariates (only where they vary inside donors)
LIBV = {"chemistry": chem, "region": region, "sort": sortf}
varies = {k: (pd.DataFrame({"d": lib_donor_idx, "v": v}).groupby("d").v.nunique() > 1).any() for k, v in LIBV.items()}
for nm, v in LIBV.items():
    if not varies[nm]:
        continue
    a = test(nm, v, "cat", donor_codes, lambda r: perm_lib(v, donor_codes, r))
    rows.append(dict(object=TAG, covariate=nm, variant="B1: strata donor; libraries within donor", **a))
    others = [o for o in LIBV if o != nm]
    blk_l = codes_of([f"{d}|{LIBV[others[0]][i]}|{LIBV[others[1]][i]}" for i, d in enumerate(lib_donor_idx)])
    b = test(nm, v, "cat", blk_l, lambda r: perm_lib(v, blk_l, r))
    rows.append(dict(object=TAG, covariate=nm, variant=f"strata and blocks donor x {others[0]} x {others[1]}", **b))
    print(nm, a["r2"], a["p"], b["r2"], b["p"], flush=True)
    # number of donors and libraries informative under the partial design
    inf = pd.Series(v).groupby(blk_l).nunique()
    rows[-1]["n_informative_blocks"] = int((inf > 1).sum())

# nuclear depth: common slope within class, within class x study, within class x library
q = np.log1p(pd.to_numeric(obs[NG], errors="coerce").to_numpy(dtype=float))
ok = np.isfinite(q)
res = {}
for lvl, key in [("class", np.zeros(n, dtype=int)), ("class x study", study_codes[lib_idx]), ("class x library", lib_idx)]:
    g = key * C + cls_idx
    G = int(g.max()) + 1
    g = np.where(ok, g, G)
    nn = np.bincount(g, minlength=G + 1)[:G].astype(float)
    sq = np.bincount(g, weights=np.where(ok, q, 0), minlength=G + 1)[:G]
    sqq = np.bincount(g, weights=np.where(ok, q * q, 0), minlength=G + 1)[:G]
    sx = np.zeros((G + 1, x.shape[1]))
    np.add.at(sx, g, x)
    sx = sx[:G]
    sqx = np.zeros((G + 1, x.shape[1]))
    np.add.at(sqx, g, x * np.where(ok, q, 0)[:, None])
    sqx = sqx[:G]
    sxx = np.bincount(g, weights=(x * x).sum(1), minlength=G + 1)[:G]
    cls_of_g = np.arange(G) % C
    num = 0.0
    den_class = 0.0
    den_lvl = 0.0
    for c in range(C):
        m = (cls_of_g == c) & (nn > 0)
        Sqq = (sqq[m] - sq[m] ** 2 / nn[m]).sum()
        Sqx = (sqx[m] - sq[m][:, None] * sx[m] / nn[m][:, None]).sum(0)
        if Sqq > 0:
            num += (Sqx ** 2).sum() / Sqq
        den_lvl += (sxx[m] - (sx[m] ** 2).sum(1) / nn[m]).sum()
        mc = ok & (cls_idx == c)
        xc = x[mc]
        den_class += ((xc - xc.mean(0)) ** 2).sum()
    rows.append(dict(object=TAG, covariate="qc_n_genes (log)", variant=f"slope within {lvl}",
                     r2=num / den_class, share_of_within_level_ss=num / den_lvl))
    print("depth", lvl, num / den_class, num / den_lvl, flush=True)

out = pd.DataFrame(rows)
out.to_csv(os.path.join(OUTD, f"rv_perm_{TAG}.tsv"), sep="\t", index=False)
print("DONE")
