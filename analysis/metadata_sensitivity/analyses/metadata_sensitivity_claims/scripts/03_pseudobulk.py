"""B5 step 03: sample x cell-group pseudobulk of raw counts for the cell groups the 59 claims need.

One file pair per study under work/pb/: <GSE>_counts.tsv.gz (gene symbols x columns "<sample_id>|<group>") and
<GSE>_coldata.tsv (column, sample_id, donor_id, group, n_cells). Counts are summed over the authors' cells only:
every group is defined by the authors' own per-cell labels (sidecar, deposited object), except GSE284141 (no
author cell-type labels exist; see below). Nothing is inferred from the claimed genes.

Groups per study (claim cell type -> data):
  GSE243292  microglial states from the deposited GSE243292_Microglia_GEO.h5ad (microglia_subpopulations)
  GSE303823  sidecar cell.type in {Microglia, Oligodendrocyte}
  GSE284141  ADAPTATION: the authors' own clusters (sidecar seurat_clusters, cells in the authors' object) named by
             the majority broad class of our Pan-human Azimuth labels in that cluster (>= 70% of the cluster's cells,
             fixed before looking). Azimuth never saw APOE as a label rule; the claimed gene plays no part.
  GSE327289  sidecar CellTypeFinalAll == Capillary EC
  GSE138852  sidecar oupSample.cellType in {endo, mg}; subclusters a2 and O1-O4 kept for the mapping record
  GSE287652  the authors' deposited subset objects (step 02): major Oligo / Inh / Exc, subclusters Astro_s2, Inh_s0, Inh_s1
Usage: 03_pseudobulk.py [--out work/pb_v2] <GSE> [<GSE> ...]
v2 (after review): GSE284141 also gets the registry's label groups `reg:<cell_type_coarse>` (step 03b) when that file
exists; v2 output goes to work/pb_v2/ so the v1 matrices on NEMO are left untouched (no overwrite on the share).
"""
import json
import os
import sys

import anndata as ad
import h5py
import numpy as np
import pandas as pd
from scipy import sparse

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
PREP = f"{PROJ}/results/skills_custom/TIER1n2/data_prep"
OUT = f"{PROJ}/results/sort_audit/analyses/metadata_sensitivity_claims"
PB = f"{OUT}/work/pb"
os.makedirs(PB, exist_ok=True)
CLAIM_GENES = ["CD163", "ARHGAP15", "ARHGAP24", "BMP2K", "CSGALNACT1", "FGD4", "FOXP1", "N4BP2L2", "USP39", "FTL",
               "FTH1", "MSR1", "HSPA1A", "APOE", "HSPA1B", "HSPH1", "HSP90AA1", "RPS11", "RPS13", "RPS27", "RPS27A",
               "RPL3", "RPL9", "RPL23A", "RPL41", "HLA-B", "CLDN5", "HLA-E", "MEF2C", "NFKBIA", "CX3CR1", "P2RY12",
               "P2RY13", "CD86", "CD83", "LPAR6", "GPR183", "C3", "BIN1", "FBN2", "RELN", "SPRY4-AS1", "LOC101926941",
               "FGF1", "SNX31", "AQP4", "ENC1"]
MAJORITY = 0.70


def dec(a):
    return np.array([x.decode() if isinstance(x, bytes) else x for x in a], dtype=object)


def read_obs_col(g, name):
    o = g[name]
    if isinstance(o, h5py.Group) and o.attrs.get("encoding-type", "") == "categorical":
        cats = o["categories"]
        cats = dec(cats["values"][:]) if isinstance(cats, h5py.Group) else dec(cats[:])
        codes = o["codes"][:]
        out = np.where(codes >= 0, cats[np.clip(codes, 0, None)], None)
        return out
    if isinstance(o, h5py.Group):
        return dec(o["values"][:])
    return dec(o[:]) if o.dtype.kind in "SO" else o[:]


def read_prepared(gse):
    path = f"{PREP}/{gse}/{gse}_prepared.h5ad"
    with h5py.File(path, "r") as h:
        idx = h["obs"].attrs["_index"]
        obs = pd.DataFrame({"sample_id": read_obs_col(h["obs"], "sample_id"),
                            "donor_id": read_obs_col(h["obs"], "donor_id"),
                            "orig_barcode": read_obs_col(h["obs"], "orig_barcode")},
                           index=dec(h["obs"][idx][:]))
        vidx = h["var"].attrs["_index"]
        ens = dec(h["var"][vidx][:])
        sym = read_obs_col(h["var"], "symbol")
    sym = np.array([s if isinstance(s, str) and s not in ("", "nan") else e for s, e in zip(sym, ens)], dtype=object)
    return path, obs, sym


def sidecar(gse):
    s = pd.read_csv(f"{PREP}/{gse}/author_labels_sidecar_NOT_USED.csv.gz", index_col=0, dtype=str,
                    keep_default_na=False)
    return s


def groups_for(gse, obs):
    """Return dict group -> boolean mask over obs rows, plus a record of how they were made."""
    rec = {}
    g = {}
    if gse == "GSE243292":
        mg = ad.read_h5ad(f"{OUT}/work/GSE243292_Microglia_GEO.h5ad", backed="r")
        st = pd.Series(mg.obs["microglia_subpopulations"].astype(str).to_numpy(),
                       index="GSE243292_" + mg.obs_names.astype(str))
        samp = pd.Series(mg.obs["sampleID"].astype(str).to_numpy(), index=st.index)
        joined = st.reindex(obs.index)
        rec["deposited_microglia_cells"] = int(len(st))
        rec["joined_to_prepared"] = int(joined.notna().sum())
        rec["states"] = st.value_counts().to_dict()
        # check the deposited sampleID against the prepared donor for joined cells
        chk = pd.crosstab(samp.reindex(obs.index[joined.notna()]).to_numpy(),
                          obs.loc[joined.notna(), "donor_id"].to_numpy())
        rec["sampleID_vs_donor_one_to_one"] = bool(((chk > 0).sum(axis=1) == 1).all() and ((chk > 0).sum(axis=0) == 1).all())
        print(chk.to_string())
        for v in sorted(st.unique()):
            g[f"state:{v}"] = (joined == v).to_numpy()
    elif gse == "GSE303823":
        s = sidecar(gse)["cell.type"].reindex(obs.index)
        for v in ["Microglia", "Oligodendrocyte"]:
            g[v] = (s == v).to_numpy()
    elif gse == "GSE327289":
        s = sidecar(gse)["CellTypeFinalAll"].reindex(obs.index)
        g["Capillary EC"] = (s == "Capillary EC").to_numpy()
    elif gse == "GSE138852":
        s = sidecar(gse).reindex(obs.index)
        for v in ["endo", "mg", "astro", "OPC"]:
            g[f"type:{v}"] = (s["oupSample.cellType"] == v).to_numpy()
        for v in ["a2", "O1", "O2", "O3", "O4"]:
            g[f"sub:{v}"] = (s["oupSample.subclustID"] == v).to_numpy()
        rec["subcluster_by_library"] = pd.crosstab(s["oupSample.subclustID"], obs["donor_id"]).loc[
            ["a1", "a2", "O1", "O2", "O3", "O4", "m1", "m2", "e1", "e2"]].to_dict()
    elif gse == "GSE287652":
        lab = pd.read_csv(f"{OUT}/work/labels/GSE287652_author_subsets.csv.gz", dtype=str)
        lab["cell_id"] = "GSE287652_" + lab["cell"]
        rec["label_rows"] = int(len(lab))
        rec["joined_to_prepared"] = int(lab["cell_id"].isin(obs.index).sum())
        for k in ["Oligo", "Inh", "Exc", "Astro"]:
            ids = set(lab.loc[lab["major"] == k, "cell_id"])
            g[f"major:{k}"] = obs.index.isin(ids)
        for k in ["Astro_s2", "Inh_s0", "Inh_s1"]:
            ids = set(lab.loc[lab["subcluster"] == k, "cell_id"])
            g[f"sub:{k}"] = obs.index.isin(ids)
        # sample check: the subset objects' sample column against the prepared donor
        m = lab.set_index("cell_id").reindex(obs.index)
        ok = m["sample"].notna()
        rec["sample_matches_donor"] = bool((("GSE287652_" + m.loc[ok, "sample"]) == obs.loc[ok, "donor_id"]).all())
    elif gse == "GSE284141":
        s = sidecar(gse).reindex(obs.index)
        inobj = s["in_author_object"].astype(str).str.lower().eq("true")
        clus = s["seurat_clusters"].where(inobj)
        az = pd.read_csv(f"{PROJ}/results/azimuth_panhuman/GSE284141/GSE284141_panhuman_azimuth_labels.csv.gz",
                         keep_default_na=False, usecols=["cell_id", "final_level_labels", "full_hierarchical_labels"])
        az.index = az["cell_id"].str.replace("GSE284141:", "GSE284141_", regex=False)
        path = az["full_hierarchical_labels"].reindex(obs.index).fillna("")

        def cls(p):
            p = p.lower()
            for key, name in [("astrocyte", "astrocyte"), ("microglia", "microglial cell"),
                              ("endothelial", "endothelial cell"), ("pericyte", "pericyte"),
                              ("smooth muscle", "smooth muscle cell"), ("fibroblast", "fibroblast"),
                              ("oligodendrocyte progenitor", "oligodendrocyte precursor cell"),
                              ("oligodendrocyte precursor", "oligodendrocyte precursor cell"),
                              ("oligodendrocyte", "oligodendrocyte"), ("macrophage", "macrophage"),
                              ("t cell", "T cell"), ("neuron", "neuron")]:
                if key in p:
                    return name
            return "other/unlabelled"

        c = path.map(cls)
        tab = pd.crosstab(clus, c)
        share = tab.div(tab.sum(axis=1), axis=0)
        top = share.idxmax(axis=1)
        topshare = share.max(axis=1)
        named = top.where(topshare >= MAJORITY, "unassigned")
        print("GSE284141 author cluster -> Azimuth majority class")
        print(pd.DataFrame({"n": tab.sum(axis=1), "majority": top, "share": topshare.round(3), "named": named})
              .sort_values("named").to_string())
        rec["cluster_naming"] = {str(k): {"named": named[k], "majority": top[k], "share": float(topshare[k]),
                                          "n": int(tab.sum(axis=1)[k])} for k in tab.index}
        cl_class = clus.map(named)
        for v in ["astrocyte", "endothelial cell", "pericyte", "microglial cell"]:
            g[f"cls:{v}"] = (cl_class == v).to_numpy()
        regf = f"{OUT}/work/labels/GSE284141_registry_cell_type_coarse.csv.gz"
        if os.path.exists(regf):
            reg = pd.read_csv(regf).set_index("cell_id")["cell_type_coarse"].reindex(obs.index)
            rec["registry_labels_joined"] = int(reg.notna().sum())
            for v in ["Endothelial", "Mural cell", "Astrocyte", "Microglia/PVM"]:
                g[f"reg:{v}"] = (reg == v).to_numpy()
    for k, v in g.items():
        rec.setdefault("cells_per_group", {})[k] = int(v.sum())
    return g, rec


def main():
    global PB
    args = sys.argv[1:]
    if args and args[0] == "--out":
        PB = f"{OUT}/{args[1]}"
        os.makedirs(PB, exist_ok=True)
        args = args[2:]
    for gse in args:
        path, obs, sym = read_prepared(gse)
        print(f"== {gse}: {len(obs)} cells, {len(sym)} genes")
        groups, rec = groups_for(gse, obs)
        if gse == "GSE327289":
            # duplicate uploads: for donors with two samples, share of shared 16-mer barcodes
            bc = obs["orig_barcode"].astype(str).str.extract(r"([ACGT]{16})")[0]
            dd = {}
            for d, sub in obs.groupby("donor_id"):
                ss = sub["sample_id"].unique()
                if len(ss) > 1:
                    sets = [set(bc[sub.index[sub["sample_id"] == s_]]) for s_ in ss]
                    inter = len(sets[0] & sets[1])
                    dd[d] = {"samples": list(map(str, ss)), "n": [len(x) for x in sets], "shared_barcodes": inter,
                             "share_of_smaller": inter / max(1, min(len(x) for x in sets))}
            rec["donors_with_two_samples"] = dd
            print(json.dumps(dd, indent=1))
        names = list(groups)
        samples = obs["sample_id"].astype(str).to_numpy()
        usamp = sorted(set(samples))
        cols, rows_i, cols_j = [], [], []
        for gi, gname in enumerate(names):
            mask = groups[gname]
            for s in usamp:
                sel = np.where(mask & (samples == s))[0]
                if len(sel) == 0:
                    continue
                j = len(cols)
                cols.append((f"{s}|{gname}", s, obs["donor_id"].iloc[sel[0]], gname, len(sel)))
                rows_i.extend(sel.tolist())
                cols_j.extend([j] * len(sel))
        M = sparse.csr_matrix((np.ones(len(rows_i), dtype=np.float64), (rows_i, cols_j)), shape=(len(obs), len(cols)))
        acc = np.zeros((len(cols), len(sym)), dtype=np.float64)
        with h5py.File(path, "r") as h:
            X = h["X"]
            indptr = X["indptr"][:]
            n = len(obs)
            step = 20000
            for st in range(0, n, step):
                en = min(st + step, n)
                if M[st:en].nnz == 0:
                    continue
                lo, hi = int(indptr[st]), int(indptr[en])
                data = X["data"][lo:hi]
                x = sparse.csr_matrix((data, X["indices"][lo:hi], indptr[st:en + 1] - lo), shape=(en - st, len(sym)))
                acc += (M[st:en].T @ x).toarray()
        assert np.allclose(acc, np.round(acc)), "pseudobulk not integer"
        df = pd.DataFrame(acc.T.astype(np.int64), index=sym, columns=[c[0] for c in cols])
        df = df.groupby(level=0, sort=False).sum()  # duplicated symbols summed
        cd = pd.DataFrame(cols, columns=["column", "sample_id", "donor_id", "group", "n_cells"])
        df.to_csv(f"{PB}/{gse}_counts.tsv.gz", sep="\t", compression="gzip")
        cd.to_csv(f"{PB}/{gse}_coldata.tsv", sep="\t", index=False)
        rec["genes_after_symbol_merge"] = int(df.shape[0])
        rec["claim_genes_present"] = {gname: (gname in df.index) for gname in CLAIM_GENES}
        rec["columns"] = int(df.shape[1])
        with open(f"{PB}/{gse}_record.json", "w") as f:
            json.dump(rec, f, indent=1, default=str)
        print(cd.groupby("group")["n_cells"].describe().to_string())
        print("claim genes missing:", [k for k, v in rec["claim_genes_present"].items() if not v])


if __name__ == "__main__":
    main()
