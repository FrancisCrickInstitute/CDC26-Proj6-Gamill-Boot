"""F6 step 05: per-nucleus RBFOX3 count and totals, with classes, for all seven studies.

Streams each prepared object's counts once (row chunks) and records per nucleus:
  rbfox3_count          raw RBFOX3 (ENSG00000167281) count
  total_counts_U0       counts summed over the genes used as the CPM denominator everywhere in F6:
                        the main analysis' U0 (genes measured in GSE263468, GSE243292, GSE303823 and
                        GSE284141 that pass the detection floors D1 and D2; RBFOX3 is one of them)
  total_counts_all      counts over every gene of the study's matrix
  n_genes
Classes per nucleus, through A13's label-to-class tables (decisions/label_to_class/, copied to
config/a13/), with A13's reader: the deepest label that maps to one of the twelve classes wins; an
outside_vocabulary label passes to its parent.
  class_custom          custom team: cell_state -> cell_type -> cell_class (custom object obs)
  class_seaad           SEA-AD MapMyCells: supertype -> subclass -> class (F1's cus_mmc_* columns)
Outputs: work/rbfox3_cells/<GSE>.tsv.gz (with labels and metadata) and, with --per-cell-out, the
deliverable for F3 (cell_key, study, rbfox3_count, total_counts_U0, total_counts_all, n_genes).
"""
import argparse
import json
import os
import time

import h5py
import numpy as np
import pandas as pd

from f6_h5 import CSRReader, read_column, read_index

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
PREP = f"{PROJ}/results/skills_custom/TIER1n2/data_prep"
CUSTOM = f"{PROJ}/results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad"
TWELVE = {"excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
          "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal"}


def reader(tab, classifier, levels):
    """Return f(values per level, deepest first) -> class, following A13's rule."""
    t = tab[tab.classifier == classifier]
    maps = {lv: dict(zip(t[t.level == lv].label, t[t.level == lv].broad_class)) for lv in levels}

    def f(vals):
        seen_unmapped = []
        for lv, v in zip(levels, vals):
            if v in ("", None) or (isinstance(v, float) and np.isnan(v)):
                continue
            c = maps[lv].get(v)
            if c is None:
                seen_unmapped.append(f"{lv}:{v}")
                continue
            if c in TWELVE:
                return c, ""
        return "outside_vocabulary", ";".join(seen_unmapped)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--studies", nargs="+", required=True)
    ap.add_argument("--universe", default="tables/main/genes_universe.tsv.gz")
    ap.add_argument("--harvest", default=f"{PROJ}/results/sort_audit/fasttrack/harvest/cells.tsv.gz")
    ap.add_argument("--a13-team", default="config/a13/team_labels_label_to_class.tsv")
    ap.add_argument("--a13-seaad", default="config/a13/seaad_mtg_label_to_class.tsv")
    ap.add_argument("--outdir", default="work/rbfox3_cells")
    ap.add_argument("--per-cell-out", default=None)
    ap.add_argument("--custom", default=CUSTOM)
    ap.add_argument("--prep", default=PREP)
    args = ap.parse_args()
    t0 = time.time()
    os.makedirs(args.outdir, exist_ok=True)
    uni = pd.read_csv(args.universe, sep="\t", usecols=["ensembl", "symbol", "in_U0"])
    U0 = set(uni.loc[uni.in_U0.astype(str) == "True", "ensembl"])
    assert "ENSG00000167281" in U0, "RBFOX3 should be in U0"
    team = pd.read_csv(args.a13_team, sep="\t", keep_default_na=False, dtype=str)
    sea = pd.read_csv(args.a13_seaad, sep="\t", keep_default_na=False, dtype=str)
    f_cus = reader(team, "team_custom", ["level_3", "level_2", "level_1"])
    f_sea = reader(sea, "mapmycells_seaad_mtg", ["level_3", "level_2", "level_1"])

    with h5py.File(args.custom, "r") as h:
        obs = h["obs"]
        cus = pd.DataFrame({c: read_column(obs, c) for c in ["cell_state", "cell_type", "cell_class"]},
                           index=read_index(obs))
    cols = ["cell_key", "study", "library", "donor", "fraction", "chemistry", "chemistry_family", "region_group",
            "cus_in_final", "cus_cell_class", "cus_cell_type", "cus_mmc_class", "cus_mmc_subclass",
            "cus_mmc_supertype", "cus_mmc_broad"]
    H = pd.read_csv(args.harvest, sep="\t", dtype=str, keep_default_na=False, usecols=cols)
    H["cell_id"] = H.cell_key.str.replace(":", "_", n=1, regex=False)
    H = H.set_index("cell_id")
    summary = {}
    per_cell = []
    for s in args.studies:
        path = f"{args.prep}/{s}/{s}_prepared.h5ad"
        with h5py.File(path, "r") as h:
            ids = read_index(h["obs"])
            ens = read_index(h["var"])
            sym = read_column(h["var"], "symbol").astype(str)
            rb = np.flatnonzero(ens == "ENSG00000167281")
            assert len(rb) == 1 and sym[rb[0]] == "RBFOX3"
            rb = int(rb[0])
            inU0 = np.array([e in U0 for e in ens])
            r = CSRReader(h["X"])
            n = r.shape[0]
            rbc = np.zeros(n, np.int64)
            tot_all = np.zeros(n, np.int64)
            tot_u0 = np.zeros(n, np.int64)
            ng = np.zeros(n, np.int64)
            w = inU0.astype(np.float64)
            for a, b in r.chunks(40_000_000):
                X = r.rows(a, b)
                X.data = X.data.astype(np.float64)
                tot_all[a:b] = np.rint(np.asarray(X.sum(axis=1)).ravel())
                tot_u0[a:b] = np.rint(X @ w)
                rbc[a:b] = np.rint(np.asarray(X[:, rb].todense()).ravel())
                ng[a:b] = np.diff(X.indptr)
        d = pd.DataFrame({"rbfox3_count": rbc, "total_counts_U0": tot_u0, "total_counts_all": tot_all, "n_genes": ng},
                         index=pd.Index(ids, name="cell_id"))
        d = d.join(H, how="left")
        assert d.cell_key.notna().all(), f"{s}: cells missing from the harvest"
        c = cus.reindex(d.index)
        d["cus_cell_state"] = c.cell_state.fillna("").astype(str).values
        assert (c.cell_type.fillna("").astype(str).values == d.cus_cell_type.values).all(), "cell_type differs from F1"
        cc = [f_cus(v) for v in zip(d.cus_cell_state, d.cus_cell_type, d.cus_cell_class)]
        d["class_custom"] = [x[0] for x in cc]
        cs = [f_sea(v) for v in zip(d.cus_mmc_supertype, d.cus_mmc_subclass, d.cus_mmc_class)]
        d["class_seaad"] = [x[0] for x in cs]
        unm = pd.Series([x[1] for x in cc + cs if x[1]]).value_counts()
        d.loc[d.cus_in_final != "true", ["class_custom", "class_seaad"]] = ""
        d.reset_index().to_csv(f"{args.outdir}/{s}.tsv.gz", sep="\t", index=False, compression="gzip")
        summary[s] = {"cells": int(n), "U0_genes_in_study": int(inU0.sum()), "U0_genes_total": len(U0),
                      "rbfox3_total": int(rbc.sum()), "cells_rbfox3_ge1": int((rbc > 0).sum()),
                      "unmapped_labels": unm.head(20).to_dict(),
                      "class_custom": d.class_custom.value_counts().to_dict(),
                      "class_seaad": d.class_seaad.value_counts().to_dict()}
        print(s, json.dumps(summary[s], default=str)[:600], f"{time.time() - t0:.0f}s", flush=True)
        per_cell.append(d[["cell_key", "study", "rbfox3_count", "total_counts_U0", "total_counts_all", "n_genes"]])
    json.dump(summary, open(f"{args.outdir}/summary.json", "w"), indent=1, default=str)
    if args.per_cell_out:
        pd.concat(per_cell).to_csv(args.per_cell_out, sep="\t", index=False, compression="gzip")
        print("per-cell file written", flush=True)


if __name__ == "__main__":
    main()
