"""Sample-level pseudobulk from a pooled .h5ad, reading raw counts in row chunks (never the whole object).

For every grouping (sample x broad class; sample x each authors' label column) the raw counts of all
nuclei in the group are summed. Output per grouping: genes x groups count table (tsv.gz, genes with at
least one count), a groups table (group id, sample, label, nuclei), plus a per-sample metadata table
and checks. Donor-level pseudobulk is made downstream by summing a donor's samples.

Usage: 01_pseudobulk.py --pool exc|all --out pseudobulk/<pool>
"""
import argparse
import json
import re
import time
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
import scipy.sparse as sp

RES = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results"
OBJ = {
    "exc": f"{RES}/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad",
    "all": f"{RES}/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad",
}

# custom team's cell_type -> one of the thirteen common names of cell_type_names.json (evals-technical).
# Labels in the spelling table are mapped through it; the rest by the explicit overrides below
# (recorded in methods.md). None = left out (QC labels, doublets, unresolved neurons).
SEAAD_EXC = {"L2/3 IT", "L4 IT", "L5 IT", "L6 IT", "L6 IT Car3", "L5 ET", "L5/6 NP", "L6 CT", "L6b"}
SEAAD_INH = {"Pvalb", "Sst", "Sst Chodl", "Vip", "Lamp5", "Lamp5 Lhx6", "Sncg", "Pax6", "Chandelier"}
OVERRIDES = {
    "Microglia/PVM": "microglial cell", "Microglia-PVM": "microglial cell",
    "Pericyte/SMC": "pericyte", "SMC": "smooth muscle cell",
    "VLMC/Fibroblast": "fibroblast", "VLMC": "fibroblast",
    "T/NK lymphocyte": "T cell", "Lymphocyte (T/NK)": "T cell",
    "Ependymal-like": "ependymal cell",
    "Doublet/ambient": None, "Low quality/stress": None, "Low-quality / mixed": None,
    "Doublet (neuron-glia)": None, "Doublet (astro-oligo)": None,
    "Neuron, unresolved (study-specific)": None,
}


def class13(label, names):
    if label in OVERRIDES:
        return OVERRIDES[label]
    if label in SEAAD_EXC:
        return "glutamatergic neuron"
    if label in SEAAD_INH:
        return "GABAergic interneuron"
    low = label.strip().lower()
    if low in names["exclude"]:
        return None
    return names["lookup"].get(low, "UNMAPPED")


def load_names(path):
    data = json.loads(Path(path).read_text())
    lookup = {}
    for common, spellings in data["names"].items():
        for s in [common] + spellings:
            lookup[s.strip().lower()] = common
    return {"lookup": lookup, "exclude": {s.strip().lower() for s in data.get("exclude", [])}}


# ---------------------------------------------------------------- h5ad obs reading (h5py only)
def _strs(ds):
    if h5py.check_string_dtype(ds.dtype) is not None:
        return np.asarray(ds.asstr()[...], dtype=object)
    a = ds[...]
    if a.dtype.kind in ("S", "O"):
        return np.array([x.decode() if isinstance(x, bytes) else x for x in a], dtype=object)
    return a


def _fmt(v):
    if v is None:
        return ""
    if isinstance(v, (bool, np.bool_)):
        return "true" if v else "false"
    if isinstance(v, (float, np.floating)):
        return "" if np.isnan(v) else repr(float(v))
    return str(v)


def read_col(obs, name):
    node = obs[name]
    if isinstance(node, h5py.Group):
        enc = node.attrs.get("encoding-type", "")
        enc = enc.decode() if isinstance(enc, bytes) else enc
        if enc == "categorical":
            cats = np.array([_fmt(c) for c in _strs(node["categories"])], dtype=object)
            codes = node["codes"][...]
            out = np.full(codes.shape[0], "", dtype=object)
            ok = codes >= 0
            out[ok] = cats[codes[ok]]
            return out
        if enc.startswith("nullable"):
            vals = _strs(node["values"])
            mask = node["mask"][...] if "mask" in node else np.zeros(vals.shape[0], bool)
            out = np.array([_fmt(v) for v in vals], dtype=object)
            out[mask] = ""
            return out
        raise ValueError(f"unknown encoding {enc!r} for obs/{name}")
    if "categories" in node.attrs:
        cats = _strs(obs.file[node.attrs["categories"]])
        codes = node[...]
        out = np.full(codes.shape[0], "", dtype=object)
        ok = codes >= 0
        out[ok] = np.array([_fmt(c) for c in cats], dtype=object)[codes[ok]]
        return out
    return np.array([_fmt(v) for v in _strs(node)], dtype=object)


def obs_index(f):
    key = f["obs"].attrs.get("_index", "_index")
    key = key.decode() if isinstance(key, bytes) else key
    return _strs(f["obs"][key])


def var_table(f, cols):
    key = f["var"].attrs.get("_index", "_index")
    key = key.decode() if isinstance(key, bytes) else key
    out = {"var_index": _strs(f["var"][key])}
    for c in cols:
        if c in f["var"]:
            out[c] = read_col(f["var"], c)
    return pd.DataFrame(out)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pool", choices=list(OBJ), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--names", required=True, help="cell_type_names.json")
    ap.add_argument("--chunk", type=int, default=20000)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    names = load_names(a.names)
    t0 = time.time()
    log = {"object": OBJ[a.pool], "pool": a.pool}

    f = h5py.File(OBJ[a.pool], "r")
    obs = f["obs"]
    cols_all = list(obs.keys())
    cid = obs_index(f)
    n = cid.shape[0]
    meta_cols = {
        "exc": ["study", "technology", "chemistry", "nuclei_enrichment", "brain_region", "brain_region_broad",
                "sample_id", "library_id", "donor_id", "donor_pooled", "batch", "sex", "sex_harmonised",
                "sex_inferred", "age", "pmi_h", "apoe_genotype", "diagnosis_original", "diagnosis", "ad_stage",
                "braak_stage"],
        "all": ["study", "technology", "chemistry", "batch", "sample_id", "donor_id", "donor_pooled", "region",
                "region_broad", "sort_fraction", "sex", "age", "pmi_h", "apoe", "diagnosis_orig", "diagnosis",
                "ad_status", "disease_category", "ad_path_stage", "braak_stage"],
    }[a.pool]
    qc_cols = [c for c in ["qc_recommended_keep", "qc_pass", "predicted_doublet", "cluster_doublet_flag",
                           "cluster_outlier", "cell_class", "cell_type", "in_author_object"] if c in cols_all]
    author_cols = [c for c in ["author_cell_type", "orig_final_celltype", "orig_cell.type", "orig_MajorCellType",
                               "orig_CellTypeFinalAll", "orig_oupSample.cellType", "orig_oupSample.subclustID",
                               "orig_seurat_clusters"] if c in cols_all] if a.pool == "exc" else []
    O = {c: read_col(obs, c) for c in meta_cols + qc_cols + author_cols if c in cols_all}
    log["missing_meta_cols"] = [c for c in meta_cols if c not in cols_all]
    print(f"obs read: {n} cells, {len(O)} columns, {time.time()-t0:.0f}s", flush=True)

    # QC cross-tabs, written for the record
    qc = pd.DataFrame({c: O[c] for c in qc_cols if c != "cell_type" and c != "cell_class"})
    qc["study"] = O["study"]
    for c in qc.columns:
        if c != "study":
            pd.crosstab(qc["study"], qc[c]).to_csv(out / f"check_qc_{c}_by_study.tsv", sep="\t")
    if "qc_recommended_keep" in qc and "predicted_doublet" in qc:
        pd.crosstab([qc["qc_recommended_keep"]], [qc["predicted_doublet"]]).to_csv(
            out / "check_qckeep_x_doublet.tsv", sep="\t")

    # class assignment
    ct = O["cell_type"]
    uniq = sorted(set(ct))
    cmap = {u: class13(u, names) for u in uniq}
    pd.DataFrame({"cell_type": uniq, "class13": [cmap[u] if cmap[u] else "EXCLUDED" for u in uniq],
                  "n_cells": [int((ct == u).sum()) for u in uniq]}).to_csv(out / "class_map.tsv", sep="\t", index=False)
    if any(v == "UNMAPPED" for v in cmap.values()):
        raise SystemExit(f"unmapped labels: {[k for k, v in cmap.items() if v == 'UNMAPPED']}")
    cls = np.array([cmap[u] or "" for u in ct], dtype=object)
    if a.pool == "exc":
        keep = (O["qc_recommended_keep"] == "true")
        rule = "qc_recommended_keep == true and class mapped"
    else:
        keep = (O["predicted_doublet"] != "true")
        rule = "predicted_doublet != true and class mapped (no qc_recommended_keep column in this object)"
    keep &= (cls != "")
    log["keep_rule"] = rule
    log["n_cells"] = int(n)
    log["n_kept_class13"] = int(keep.sum())
    samp = O["sample_id"]

    groupings = {"class13": np.where(keep, samp + "||" + cls, "")}
    # authors' labels: every nucleus carrying one, whatever the team's QC flag (the authors' own QC made the set)
    for c in author_cols:
        v = O[c]
        groupings[f"author__{c}"] = np.where(v != "", samp + "||" + v, "")
        vc = pd.crosstab(O["study"][v != ""], v[v != ""])
        vc.T.to_csv(out / f"values_{c}.tsv", sep="\t")

    # per-sample metadata (check each column is constant within sample)
    sm = pd.DataFrame({c: O[c] for c in meta_cols if c in O})
    nonconst = {c: int(sm.groupby("sample_id")[c].nunique().gt(1).sum()) for c in sm.columns if c != "sample_id"}
    log["sample_nonconstant_columns"] = {k: v for k, v in nonconst.items() if v}
    first = sm.groupby("sample_id", sort=True).first()
    first["n_cells_object"] = sm.groupby("sample_id").size()
    first["n_cells_kept_class13"] = pd.Series(keep).groupby(samp).sum()
    first.to_csv(out / "sample_metadata.tsv", sep="\t")

    # barcode overlap between samples of the same donor (duplicate uploads)
    bc = np.array([(re.search(r"[ACGT]{14,}", x) or [""])[0] for x in cid], dtype=object)
    dd = pd.DataFrame({"donor": O["donor_id"], "sample": samp, "bc": bc})
    multi = dd.groupby("donor")["sample"].nunique()
    rows = []
    for d in multi[multi > 1].index:
        sub = dd[dd.donor == d]
        ss = sorted(sub["sample"].unique())
        sets = {s: set(sub.loc[sub["sample"] == s, "bc"]) - {""} for s in ss}
        for i in range(len(ss)):
            for j in range(i + 1, len(ss)):
                A, B = sets[ss[i]], sets[ss[j]]
                rows.append({"donor": d, "sample_a": ss[i], "sample_b": ss[j], "n_a": len(A), "n_b": len(B),
                             "shared_barcodes": len(A & B), "jaccard": len(A & B) / max(1, len(A | B))})
    pd.DataFrame(rows).to_csv(out / "check_multi_sample_donors_barcodes.tsv", sep="\t", index=False)
    print(f"metadata done {time.time()-t0:.0f}s; groupings: {list(groupings)}", flush=True)

    # group codes
    codes, labels = {}, {}
    for g, keys in groupings.items():
        lab, inv = np.unique(keys, return_inverse=True)
        if lab[0] == "":
            inv = inv - 1
            lab = lab[1:]
        codes[g] = inv.astype(np.int64)
        labels[g] = lab
    # counts
    L = f["layers"]["counts"]
    enc = L.attrs.get("encoding-type", "")
    enc = enc.decode() if isinstance(enc, bytes) else enc
    if enc != "csr_matrix":
        raise SystemExit(f"layers/counts is {enc!r}, not csr_matrix; refusing to read it row-wise")
    shape = tuple(L.attrs["shape"])
    indptr = L["indptr"][...].astype(np.int64)
    ng = shape[1]
    acc = {g: np.zeros((len(labels[g]), ng), dtype=np.float64) for g in groupings}
    nonint = 0
    checked = 0
    total = 0.0
    for s in range(0, n, a.chunk):
        e = min(n, s + a.chunk)
        lo, hi = indptr[s], indptr[e]
        data = L["data"][lo:hi]
        idx = L["indices"][lo:hi]
        X = sp.csr_matrix((data.astype(np.float64), idx, indptr[s:e + 1] - lo), shape=(e - s, ng))
        if checked < 5_000_000:
            k = min(len(data), 1_000_000)
            nonint += int(np.sum(np.abs(data[:k] - np.round(data[:k])) > 1e-6))
            checked += k
        total += float(data.sum())
        for g in groupings:
            c = codes[g][s:e]
            m = c >= 0
            if not m.any():
                continue
            ug, gi = np.unique(c[m], return_inverse=True)
            G = sp.csr_matrix((np.ones(m.sum()), (gi, np.nonzero(m)[0])), shape=(len(ug), e - s))
            acc[g][ug] += (G @ X).toarray()
        if (s // a.chunk) % 5 == 0:
            print(f"  rows {e}/{n}  {time.time()-t0:.0f}s", flush=True)
    log["nonint_values_in_first_checked"] = nonint
    log["checked_values"] = checked
    log["total_counts_layer"] = total
    if nonint:
        print(f"WARNING: {nonint} non-integer values among {checked} checked", flush=True)

    var = var_table(f, ["symbol", "ensembl_id", "gene_key"])
    var.to_csv(out / "genes.tsv", sep="\t", index=False)
    if "symbol" in var:
        gene_id = np.where(var["symbol"].astype(str) != "", var["symbol"].astype(str), var["var_index"].astype(str))
    else:
        gene_id = var["var_index"].astype(str).to_numpy()

    for g in groupings:
        M = np.rint(acc[g]).astype(np.int64)
        lab = labels[g]
        smp = np.array([x.split("||", 1)[0] for x in lab], dtype=object)
        cl = np.array([x.split("||", 1)[1] for x in lab], dtype=object)
        ncell = np.bincount(codes[g][codes[g] >= 0], minlength=len(lab))
        gid = [f"G{i:05d}" for i in range(len(lab))]
        pd.DataFrame({"group_id": gid, "sample_id": smp, "label": cl, "n_cells": ncell,
                      "lib_size": M.sum(1)}).to_csv(out / f"groups_{g}.tsv", sep="\t", index=False)
        sp.save_npz(out / f"counts_{g}.npz", sp.csr_matrix(M))
        if g == "class13":
            for c in sorted(set(cl)):
                sel = np.nonzero(cl == c)[0]
                sub = M[sel].T  # genes x groups
                gk = sub.sum(1) > 0
                df = pd.DataFrame(sub[gk], index=gene_id[gk], columns=[gid[i] for i in sel])
                df.index.name = "gene"
                safe = re.sub(r"[^A-Za-z0-9]+", "_", c).strip("_")
                df.to_csv(out / f"pb_class13__{safe}.tsv.gz", sep="\t", compression="gzip")
        print(f"wrote {g}: {len(lab)} groups {time.time()-t0:.0f}s", flush=True)
    log["seconds"] = time.time() - t0
    (out / "pseudobulk_log.json").write_text(json.dumps(log, indent=1))
    print("DONE", json.dumps(log)[:2000])


if __name__ == "__main__":
    main()
