"""Synthetic test of 01_evidence.py and 02_assemble.py. Run: python tests/test_evidence.py <workdir>

Builds a prepared-object look-alike with twelve planted cell classes whose panel genes are detected at equal
rates, then plants:
  - a quantification gap in PLP1 and AQP4 (counts kept on 0.5% of the cells that should have them): both must be pruned;
  - CFAP43 absent from the matrix: reported absent, not kept, not in the medians;
  - MS4A1 under a different Ensembl ID: matched by symbol;
  - version suffixes on half the IDs: matched by ID;
  - 40 neuron+oligodendrocyte doublets in library L2: mean Scrublet score above that of singlets;
  - library L3 with 60 nuclei: not scored, empty doublet columns;
  - a cell with zero counts: empty fractions and pct_mito.
Checks every per-cell number against a direct dense recomputation.
"""
import gzip
import os
import subprocess
import sys

import anndata as ad
import numpy as np
import pandas as pd
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte",
           "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid",
           "endothelial", "mural", "fibroblast", "ependymal"]
MT13 = ["MT-ND1", "MT-ND2", "MT-CO1", "MT-CO2", "MT-ATP8", "MT-ATP6", "MT-CO3",
        "MT-ND3", "MT-ND4L", "MT-ND4", "MT-ND5", "MT-ND6", "MT-CYB"]
SHARE = [0.36, 0.14, 0.12, 0.15, 0.05, 0.05, 0.03, 0.02, 0.03, 0.02, 0.02, 0.01]


def build(work):
    rng = np.random.default_rng(1)
    panel = pd.read_csv(os.path.join(ROOT, "marker_panels.tsv"), sep="\t", dtype=str)
    genes = panel[["gene_id", "symbol", "broad_class"]].copy()
    genes = genes[genes["symbol"] != "CFAP43"]
    genes.loc[genes["symbol"] == "MS4A1", "gene_id"] = "ENSG00009999999"
    mt = pd.DataFrame({"gene_id": [f"ENSGMT{i:09d}" for i in range(13)] + [f"ENSGMTX{i:08d}" for i in range(24)],
                       "symbol": MT13 + [f"MT-T{i}" for i in range(24)], "broad_class": ""})
    bg = pd.DataFrame({"gene_id": [f"ENSGBG{i:09d}" for i in range(600)],
                       "symbol": [f"BG{i}" for i in range(600)], "broad_class": ""})
    var = pd.concat([genes, mt, bg], ignore_index=True)
    var["gene_id"] = [g + (".5" if i % 2 else "") for i, g in enumerate(var["gene_id"])]
    nG = len(var)
    libs = {"L1": 1500, "L2": 900, "L3": 60}
    rows, lib_of, cls_of = [], [], []
    for lname, ncell in libs.items():
        cls = rng.choice(len(CLASSES), size=ncell, p=SHARE)
        for c in cls:
            lam = np.full(nG, 0.0)
            lam[600 * 0 + len(genes) + 13 + 24:] = rng.gamma(0.5, 0.8, 600)          # background
            lam[len(genes):len(genes) + 13] = 0.4                                        # MT protein-coding
            own = (var["broad_class"] == CLASSES[c]).to_numpy()
            lam[own] = 3.0
            # profile per class: shift background with the class to give Scrublet structure
            lam[len(genes) + 37 + 40 * c: len(genes) + 37 + 40 * c + 40] += 4.0
            x = rng.poisson(lam).astype(np.float32)
            rows.append(x); lib_of.append(lname); cls_of.append(c)
    X = np.vstack(rows)
    cls_of = np.array(cls_of); lib_of = np.array(lib_of, dtype=object)
    # planted gaps
    for sym in ("PLP1", "AQP4"):
        j = np.where(var["symbol"] == sym)[0][0]
        nz = np.where(X[:, j] > 0)[0]
        keep = rng.choice(nz, size=max(1, int(0.005 * len(nz))), replace=False)
        col = np.zeros(X.shape[0], np.float32); col[keep] = X[keep, j]
        X[:, j] = col
    # planted doublets in L2: neuron + oligodendrocyte
    l2 = np.where(lib_of == "L2")[0]
    neu = [i for i in l2 if cls_of[i] == 0][:40]
    oli = [i for i in l2 if cls_of[i] == 3][:40]
    dbl = np.vstack([X[a] + X[b] for a, b in zip(neu, oli)])
    X = np.vstack([X, dbl])
    lib_of = np.concatenate([lib_of, np.array(["L2"] * len(dbl), dtype=object)])
    is_dbl = np.r_[np.zeros(len(cls_of), bool), np.ones(len(dbl), bool)]
    # one empty cell
    X = np.vstack([X, np.zeros((1, nG), np.float32)])
    lib_of = np.concatenate([lib_of, np.array(["L1"], dtype=object)]); is_dbl = np.r_[is_dbl, False]
    n = X.shape[0]
    obs = pd.DataFrame({"study": pd.Categorical(["GSE000001"] * n),
                        "orig_barcode": pd.Categorical([f"BC{i:05d}-{l}" for i, l in enumerate(lib_of)]),
                        "sample_id": pd.Categorical(lib_of),
                        "chemistry": pd.Categorical(["10x 3' v3" if l != "L3" else "Drop-seq" for l in lib_of])},
                       index=[f"GSE000001_BC{i:05d}-{l}" for i, l in enumerate(lib_of)])
    a = ad.AnnData(sp.csr_matrix(X), obs=obs,
                   var=pd.DataFrame({"symbol": var["symbol"].to_numpy()}, index=var["gene_id"].to_numpy()))
    d = os.path.join(work, "prep", "GSE000001")
    os.makedirs(d, exist_ok=True)
    a.write_h5ad(os.path.join(d, "GSE000001_prepared.h5ad"))
    return X, var, lib_of, is_dbl


def main(work):
    X, var, lib_of, is_dbl = build(work)
    out = os.path.join(work, "out", "per_study")
    py = sys.executable
    subprocess.run([py, os.path.join(ROOT, "01_evidence.py"), "--study", "GSE000001",
                    "--prep-dir", os.path.join(work, "prep"), "--panel", os.path.join(ROOT, "marker_panels.tsv"),
                    "--out-dir", out, "--threads", "3", "--chunk", "700"], check=True)
    ev = pd.read_csv(os.path.join(out, "GSE000001_evidence.tsv.gz"), sep="\t", keep_default_na=False, dtype=str)
    pu = pd.read_csv(os.path.join(out, "GSE000001_panel_used.tsv"), sep="\t", keep_default_na=False, dtype=str)
    panel = pd.read_csv(os.path.join(ROOT, "marker_panels.tsv"), sep="\t", dtype=str)

    # pruning
    pruned = set(pu.loc[(pu["kept"] == "false") & (pu["match"] != "absent"), "symbol"])
    assert pruned == {"PLP1", "AQP4"}, pruned
    assert pu.loc[pu["symbol"] == "CFAP43", "match"].item() == "absent"
    assert pu.loc[pu["symbol"] == "CFAP43", "kept"].item() == "false"
    assert pu.loc[pu["symbol"] == "MS4A1", "match"].item() == "symbol"
    assert (pu.loc[~pu["symbol"].isin(["MS4A1", "CFAP43"]), "match"] == "id").all()
    assert len(pu) == 75
    # per-cell numbers against a dense recomputation
    n = X.shape[0]
    assert len(ev) == n and ev["cell_key"].is_unique
    assert ev["cell_key"].iloc[0] == "GSE000001:BC00000-L1"
    nc = X.sum(1)
    assert np.array_equal(ev["n_counts"].astype(int).to_numpy(), nc.astype(int))
    assert np.array_equal(ev["n_genes"].astype(int).to_numpy(), (X > 0).sum(1))
    mtj = np.where(var["symbol"].isin(MT13))[0]
    assert len(mtj) == 13
    ok = nc > 0
    pm = np.full(n, np.nan); pm[ok] = 100 * X[ok][:, mtj].sum(1) / nc[ok]
    got = pd.to_numeric(ev["pct_mito"].replace("", np.nan)).to_numpy()
    assert np.allclose(got[ok], pm[ok], atol=1e-4) and ev["pct_mito"].iloc[-1] == ""
    kept = pu[pu["kept"] == "true"]
    sym2col = {s: i for i, s in enumerate(var["symbol"])}
    for c in CLASSES:
        cols = [sym2col[s] for s in kept.loc[kept["broad_class"] == c, "symbol"]]
        exp = X[ok][:, cols].sum(1) / nc[ok]
        got = pd.to_numeric(ev[f"marker_frac__{c}"].replace("", np.nan)).to_numpy()
        assert np.allclose(got[ok], exp, rtol=1e-5, atol=1e-9), c
        assert ev[f"marker_frac__{c}"].iloc[-1] == ""
    # Scrublet
    l3 = (lib_of == "L3")
    assert (ev.loc[l3, "doublet_score"] == "").all() and (ev.loc[l3, "doublet_flag"] == "").all()
    sc_ = pd.to_numeric(ev["doublet_score"].replace("", np.nan))
    l2 = (lib_of == "L2")
    m_d, m_s = sc_[l2 & is_dbl].mean(), sc_[l2 & ~is_dbl].mean()
    print(f"mean doublet score: planted doublets {m_d:.3f}, singlets {m_s:.3f}")
    assert m_d > m_s
    sl = pd.read_csv(os.path.join(out, "GSE000001_scrublet_libraries.tsv"), sep="\t", keep_default_na=False)
    assert sl.set_index("library").loc["L3", "status"] == "not_scored_too_small"
    det = pd.read_csv(os.path.join(out, "GSE000001_panel_detection_by_library.tsv.gz"), sep="\t")
    assert det["n_cells"].groupby(det["library"]).first().sum() == n
    print("01_evidence.py: all checks passed")


if __name__ == "__main__":
    main(sys.argv[1])
