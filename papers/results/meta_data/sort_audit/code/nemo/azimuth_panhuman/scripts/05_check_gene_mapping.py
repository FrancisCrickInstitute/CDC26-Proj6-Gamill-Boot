#!/usr/bin/env python
"""STEP 05 - is the gene-symbol column of each prepared object attached to the right matrix columns?

Prompted by the marker check: in GSE263468, SNAP25, PLP1, AQP4 and CLDN5 are almost undetected in the
classes that must express them, while other markers look normal.

Reads only var (index = Ensembl ID, 'symbol') and the count matrix (per-gene number of cells detected and
total counts). No obs column is read. Reference for Ensembl ID <-> symbol: the var of GSE284141, which is a
Cell Ranger features table (10x GRCh38 reference).
"""
import importlib.util
import json
import os
import sys

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5ad_blind as hb

OUT = os.environ["OUT"]
PREP = os.environ["PREP"]
STUDIES = ["GSE284141", "GSE303823", "GSE243292", "GSE263468"]
REF = "GSE284141"
MARKERS = ["SNAP25", "RBFOX3", "SLC17A7", "GAD1", "GAD2", "AQP4", "GFAP", "MBP", "PLP1", "MOG", "PDGFRA", "VCAN",
           "CSF1R", "P2RY12", "CLDN5", "FLT1", "PDGFRB", "MALAT1"]
D = os.path.join(OUT, "inspect", "gene_mapping_check")
os.makedirs(D, exist_ok=True)
pd.set_option("display.width", 250, "display.max_columns", 40, "display.max_rows", 400)

pkg_dir = importlib.util.find_spec("panhumanpy").submodule_search_locations[0]
with open(os.path.join(pkg_dir, "_tools", "v1", "inference_feature_panel", "inference_feature_panel.txt")) as fh:
    PANEL = [g for g in fh.read().splitlines() if g]

stats = {}
for s in STUDIES:
    with h5py.File(os.path.join(PREP, s, f"{s}_prepared.h5ad"), "r") as f:
        ens = np.array([str(v) for v in hb.read_index(f["var"])], dtype=object)
        sym = np.array(["" if v is None else str(v) for v in hb.read_column(f["var"], "symbol")], dtype=object)
        X = f["X"]
        n_cells, n_genes = (int(v) for v in X.attrs["shape"])
        nnz = X["indices"].shape[0]
        det = np.zeros(n_genes, dtype=np.int64)
        tot = np.zeros(n_genes, dtype=np.float64)
        step = 40_000_000
        for a in range(0, nnz, step):
            idx = X["indices"][a:a + step]
            dat = X["data"][a:a + step]
            det += np.bincount(idx, minlength=n_genes)
            tot += np.bincount(idx, weights=dat, minlength=n_genes)
    df = pd.DataFrame({"ensembl": ens, "symbol": sym, "n_cells_detected": det, "frac_cells_detected": det / n_cells,
                       "total_counts": tot})
    df["ensembl_base"] = df["ensembl"].str.replace(r"\.\d+$", "", regex=True)
    df.to_csv(os.path.join(D, f"{s}_gene_stats.csv.gz"), index=False, float_format="%.6g")
    stats[s] = df
    print(f"{s}: {n_cells:,} cells x {n_genes:,} genes | genes never detected {int((det == 0).sum()):,} "
          f"| unique Ensembl {df['ensembl_base'].nunique():,} | symbols 'nan'/empty {int(df['symbol'].isin(['nan', '']).sum()):,}")
    print("   10 most widely detected genes:\n" + df.sort_values("n_cells_detected", ascending=False).head(10)[
        ["ensembl", "symbol", "frac_cells_detected"]].round(3).to_string(index=False))

ref = stats[REF]
ref_sym_by_ens = dict(zip(ref["ensembl_base"], ref["symbol"]))
ref_ens_by_sym = {k: v for k, v in zip(ref["symbol"], ref["ensembl_base"]) if ref["symbol"].value_counts()[k] == 1} \
    if False else ref.drop_duplicates("symbol", keep=False).set_index("symbol")["ensembl_base"].to_dict()
ref_det_by_ens = dict(zip(ref["ensembl_base"], ref["frac_cells_detected"]))
ref_det_by_sym = ref.drop_duplicates("symbol", keep=False).set_index("symbol")["frac_cells_detected"].to_dict()

report = {}
for s in STUDIES:
    if s == REF:
        continue
    df = stats[s]
    named = df[~df["symbol"].isin(["nan", ""])]
    shared_ens = named[named["ensembl_base"].isin(ref_sym_by_ens)]
    same = shared_ens["symbol"].to_numpy() == shared_ens["ensembl_base"].map(ref_sym_by_ens).to_numpy()
    u = df.drop_duplicates("symbol", keep=False)
    shared_sym = u[u["symbol"].isin(ref_ens_by_sym)]
    same_e = shared_sym["ensembl_base"].to_numpy() == shared_sym["symbol"].map(ref_ens_by_sym).to_numpy()
    # which key lines the expression up with the reference study?
    a = df[df["ensembl_base"].isin(ref_det_by_ens)]
    rho_ens = pd.Series(a["frac_cells_detected"].to_numpy()).corr(pd.Series(a["ensembl_base"].map(ref_det_by_ens).to_numpy()), method="spearman")
    b = u[u["symbol"].isin(ref_det_by_sym)]
    rho_sym = pd.Series(b["frac_cells_detected"].to_numpy()).corr(pd.Series(b["symbol"].map(ref_det_by_sym).to_numpy()), method="spearman")
    report[s] = {"genes_named": int(len(named)), "named_genes_with_ensembl_in_reference": int(len(shared_ens)),
                 "of_those_symbol_equal_to_reference": int(same.sum()), "symbol_differs": int((~same).sum()),
                 "unique_symbols_also_in_reference": int(len(shared_sym)), "of_those_ensembl_equal_to_reference": int(same_e.sum()),
                 "ensembl_differs": int((~same_e).sum()),
                 "spearman_detection_vs_reference_matched_by_ensembl": float(rho_ens), "n_matched_by_ensembl": int(len(a)),
                 "spearman_detection_vs_reference_matched_by_symbol": float(rho_sym), "n_matched_by_symbol": int(len(b))}
    print(f"\n=== {s} against {REF}\n" + json.dumps(report[s], indent=1))
    dis = shared_sym[~same_e].copy()
    dis["ref_ensembl_for_symbol"] = dis["symbol"].map(ref_ens_by_sym)
    dis["ref_detection_for_symbol"] = dis["symbol"].map(ref_det_by_sym)
    by_ens = df.drop_duplicates("ensembl_base").set_index("ensembl_base")
    dis["row_with_ref_ensembl_present"] = dis["ref_ensembl_for_symbol"].isin(by_ens.index)
    dis["symbol_on_row_with_ref_ensembl"] = dis["ref_ensembl_for_symbol"].map(by_ens["symbol"])
    dis["detection_on_row_with_ref_ensembl"] = dis["ref_ensembl_for_symbol"].map(by_ens["frac_cells_detected"])
    dis["is_panel_gene"] = dis["symbol"].isin(PANEL)
    dis.to_csv(os.path.join(D, f"{s}_symbols_whose_ensembl_differs_from_reference.csv"), index=False, float_format="%.6g")
    print(f"   symbols whose Ensembl ID differs from the reference: {len(dis)}; of them model panel genes: {int(dis['is_panel_gene'].sum())}; "
          f"reference Ensembl row present in this study for {int(dis['row_with_ref_ensembl_present'].sum())}")
    show = dis.sort_values("ref_detection_for_symbol", ascending=False).head(25)
    print(show[["symbol", "ensembl", "frac_cells_detected", "ref_ensembl_for_symbol", "ref_detection_for_symbol",
                "symbol_on_row_with_ref_ensembl", "detection_on_row_with_ref_ensembl", "is_panel_gene"]].round(3).to_string(index=False))

print("\n=== markers: the row carrying the symbol, and the row carrying the reference Ensembl ID for that symbol")
rows = []
for s in STUDIES:
    df = stats[s]
    by_ens = df.drop_duplicates("ensembl_base").set_index("ensembl_base")
    for m in MARKERS:
        r = df[df["symbol"] == m]
        e_ref = ref_ens_by_sym.get(m)
        rows.append({"study": s, "marker": m, "rows_with_symbol": len(r),
                     "ensembl_on_symbol_row": ";".join(r["ensembl"].tolist()),
                     "detection_on_symbol_row": float(r["frac_cells_detected"].sum()) if len(r) else np.nan,
                     "reference_ensembl": e_ref,
                     "symbol_on_reference_ensembl_row": by_ens["symbol"].get(e_ref, "ABSENT"),
                     "detection_on_reference_ensembl_row": float(by_ens["frac_cells_detected"].get(e_ref, np.nan))})
mk = pd.DataFrame(rows)
mk.to_csv(os.path.join(D, "markers_symbol_row_vs_ensembl_row.csv"), index=False, float_format="%.6g")
print(mk.round(3).to_string(index=False))

print("\n=== model panel genes (5,055): matched by the object's symbol column vs through the reference Ensembl ID")
prow = []
for s in STUDIES:
    df = stats[s]
    sym_rows = df.drop_duplicates("symbol", keep=False).set_index("symbol")
    by_ens = df.drop_duplicates("ensembl_base").set_index("ensembl_base")
    by_symbol = [g for g in PANEL if g in set(df["symbol"])]
    via_ens = [g for g in PANEL if g in ref_ens_by_sym and ref_ens_by_sym[g] in by_ens.index]
    both = [g for g in by_symbol if g in via_ens and g in sym_rows.index]
    differ = [g for g in both if sym_rows.loc[g, "ensembl_base"] != ref_ens_by_sym[g]]
    only_ens = [g for g in via_ens if g not in by_symbol]
    prow.append({"study": s, "panel_found_by_symbol": len(by_symbol), "panel_reachable_via_reference_ensembl": len(via_ens),
                 "found_both_ways": len(both), "both_ways_but_different_row": len(differ),
                 "reachable_via_ensembl_only": len(only_ens), "panel_genes_in_reference": int(sum(g in ref_ens_by_sym for g in PANEL))})
    pd.DataFrame({"gene": differ}).assign(kind="different_row").to_csv(os.path.join(D, f"{s}_panel_genes_on_a_different_row.csv"), index=False)
    pd.DataFrame({"gene": only_ens}).to_csv(os.path.join(D, f"{s}_panel_genes_reachable_via_ensembl_only.csv"), index=False)
    if differ:
        t = pd.DataFrame({"gene": differ})
        t["detection_symbol_row"] = t["gene"].map(sym_rows["frac_cells_detected"])
        t["detection_ref_ensembl_row"] = t["gene"].map(lambda g: by_ens["frac_cells_detected"][ref_ens_by_sym[g]])
        t["detection_in_reference_study"] = t["gene"].map(ref_det_by_sym)
        print(f"{s}: panel genes whose symbol sits on a different row than the reference Ensembl ID: {len(differ)}; "
              f"median detection on the symbol row {t['detection_symbol_row'].median():.4f}, on the reference-Ensembl row "
              f"{t['detection_ref_ensembl_row'].median():.4f}\n" + t.sort_values("detection_ref_ensembl_row", ascending=False).head(30).round(3).to_string(index=False))
pp = pd.DataFrame(prow)
pp.to_csv(os.path.join(D, "panel_matching_by_symbol_vs_ensembl.csv"), index=False)
print(pp.to_string(index=False))
with open(os.path.join(D, "summary.json"), "w") as fh:
    json.dump(report, fh, indent=2)
print("GENE_MAPPING_CHECK_DONE")
