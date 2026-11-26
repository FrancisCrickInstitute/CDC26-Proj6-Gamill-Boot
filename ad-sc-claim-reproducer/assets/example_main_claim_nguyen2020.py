#!/usr/bin/env python3
"""
Main claim test: Nguyen et al. 2020, Acta Neuropathol 140:477 (doi:10.1007/s00401-020-02200-3)

CLAIM   CD163 is upregulated in amyloid-responsive microglia (ARM) vs homeostatic microglia
PAPER   log2FC 5.1, BH padj 2.48e-7 (scanpy 1.4.2 Wilcoxon; significant = padj < 0.05 and log2FC > 0.1)
SOURCE  Results, "Reduced ARM response in APOE E4 and TREM2 R47H cases"; Fig 2B, Fig 4D

One file, no config. Works on the paper's data or your own, from three starting points:

  1. Microglia subtypes already labelled (fastest, uses your labels as they are):
       python nguyen2020_main_claim.py --h5ad data.h5ad --sample-col donor \
           --subtype-col mg_state --arm-label ARM --homeostatic-label Homeo

  2. Cell types labelled, no subtypes: the script subclusters microglia and names clusters itself:
       python nguyen2020_main_claim.py --h5ad data.h5ad --sample-col donor \
           --celltype-col celltype --microglia-label Microglia

  3. Neither: not supported in this single script (cell typing needs the full pipeline,
     see nguyen-2020/). Label microglia first, then use route 2.

Needs RAW counts in .X or layers['counts']. Applies the paper's QC and normalisation.

How clusters are named in route 2 (and why it isn't circular): contaminant clusters are dropped
using the paper's Oli/Ast/Ex markers; each remaining cluster is scored against the paper's
homeostatic (CX3CR1), motile (FGD4 + motility genes), dystrophic (FTL, FTH1) and ARM signatures.
The ARM signature EXCLUDES CD163, the gene being tested, so the test cannot pass just because
ARM was defined by CD163. Check the printed cluster table before trusting the result.

Outputs (in --outdir): main_claim_verdict.csv (one row, skill verdict format),
ARM_vs_homeostatic_all_genes.csv, cluster_naming.csv (route 2), run_info.json.
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd
import scanpy as sc

CLAIM = dict(claim_id="NGUYEN2020_MAIN", gene="CD163", cell_type="ARM", direction="up",
             comparison="vs homeostatic", paper_log2fc=5.1, paper_padj=2.48e-7)
PAPER = dict(min_genes=200, max_genes=4000, max_pct_mito=5, min_cells_per_gene=10, target_sum=1e4,
             n_hvg_microglia=5000, resolution=0.8, padj=0.05, min_log2fc=0.1)

# Signatures from the paper's text. ARM deliberately excludes CD163 (the tested gene).
SIGNATURES = {
    "homeostatic": ["CX3CR1"],
    "motile": ["FGD4", "ARHGAP15", "ARHGAP24", "BMP2K", "CSGALNACT1", "FOXP1", "N4BP2L2", "USP39"],
    "dystrophic": ["FTL", "FTH1"],
    "ARM": ["C1QA", "C1QB", "FCGBP", "FCGR1A", "PAG1", "SKAP2", "SLC11A1", "SPP1", "APOE"],
}
CONTAMINANTS = {"Oli": ["MBP", "MOG", "OLIG1"], "Ast": ["GFAP", "ALDH1L1", "AQP4", "SLC1A2"],
                "Ex": ["SLC17A7", "GRIN1", "GRIN2B"]}


def args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--h5ad", required=True)
    p.add_argument("--sample-col", required=True, help="obs column with sample/donor IDs")
    p.add_argument("--outdir", default="nguyen2020_main_claim_out")
    p.add_argument("--subtype-col", help="route 1: obs column with microglia subtype labels")
    p.add_argument("--arm-label", default="ARM")
    p.add_argument("--homeostatic-label", default="homeostatic")
    p.add_argument("--celltype-col", help="route 2: obs column with cell types")
    p.add_argument("--microglia-label", default="Mic")
    p.add_argument("--cluster-method", choices=["desc", "leiden"], default="desc",
                   help="desc = paper's method (needs the desc package); leiden = fallback, a deviation")
    p.add_argument("--resolution", type=float, default=PAPER["resolution"])
    p.add_argument("--skip-qc", action="store_true", help="data already filtered; record why")
    a = p.parse_args()
    if bool(a.subtype_col) == bool(a.celltype_col):
        p.error("give exactly one of --subtype-col (route 1) or --celltype-col (route 2)")
    return a


def load(a):
    ad = sc.read_h5ad(a.h5ad)
    if "counts" in ad.layers:
        ad.X = ad.layers["counts"]
    if not float(ad.X[:100].max()).is_integer():
        sys.exit("data are not raw counts; provide raw UMI counts in .X or layers['counts']")
    ad.var_names_make_unique()
    ad.obs["sample"] = ad.obs[a.sample_col].astype(str)
    return ad


def qc(ad, info):
    ad.var["mt"] = ad.var_names.str.upper().str.startswith("MT-")
    sc.pp.calculate_qc_metrics(ad, qc_vars=["mt"], inplace=True, percent_top=None, log1p=False)
    keep = ((ad.obs.n_genes_by_counts >= PAPER["min_genes"]) & (ad.obs.n_genes_by_counts <= PAPER["max_genes"])
            & (ad.obs.pct_counts_mt < PAPER["max_pct_mito"]))
    info["qc_nuclei"] = [int(ad.n_obs), int(keep.sum())]
    ad = ad[keep.values].copy()
    sc.pp.filter_genes(ad, min_cells=PAPER["min_cells_per_gene"])
    return ad


def normalise(ad):
    ad.layers["counts"] = ad.X.copy()
    sc.pp.normalize_total(ad, target_sum=PAPER["target_sum"])
    sc.pp.log1p(ad)
    return ad


def scale_by_sample(X, samples):
    X = np.asarray(X.toarray() if hasattr(X, "toarray") else X, dtype=np.float32)
    for s in np.unique(samples):
        i = samples == s
        sd = X[i].std(0)
        sd[sd == 0] = 1
        X[i] = (X[i] - X[i].mean(0)) / sd
    return X


def subcluster(mic, a, info):
    """Paper: 5,000 HVGs, scaled per sample, DESC with one 128-node layer at resolution 0.8."""
    hv = sc.pp.highly_variable_genes(mic, n_top_genes=min(PAPER["n_hvg_microglia"], mic.n_vars - 1), inplace=False)
    genes = mic.var_names[hv["highly_variable"].values]
    sub = sc.AnnData(scale_by_sample(mic[:, genes].X, mic.obs["sample"].values), obs=mic.obs[["sample"]].copy())
    method = a.cluster_method
    if method == "desc":
        try:
            import desc
        except ImportError:
            print("WARNING: desc not installed; falling back to leiden (a deviation from the paper)")
            method = "leiden"
    if method == "desc":
        sub = desc.train(sub, dims=[sub.shape[1], 128], tol=0.005, n_neighbors=10, batch_size=256,
                         louvain_resolution=[a.resolution], save_dir=os.path.join(a.outdir, "desc"),
                         do_tsne=False, do_umap=False, use_GPU=False, save_encoder_weights=False)
        labels = sub.obs[f"desc_{a.resolution}"].astype(str).values
    else:
        sc.tl.pca(sub, n_comps=min(50, sub.shape[1] - 1))
        sc.pp.neighbors(sub, n_neighbors=10)
        sc.tl.leiden(sub, resolution=a.resolution, key_added="cl")
        labels = sub.obs["cl"].astype(str).values
    info["cluster_method"] = method
    return labels


def name_clusters(mic, labels):
    """Drop contaminants, then give each subtype its best cluster and extra clusters their best subtype."""
    from scipy.optimize import linear_sum_assignment

    def means(sets):
        rows = {}
        for cl in pd.unique(labels):
            x = mic[labels == cl]
            rows[cl] = {k: float(np.asarray(x[:, [g for g in v if g in x.var_names]].X.mean()))
                        if any(g in x.var_names for g in v) else np.nan for k, v in sets.items()}
        return pd.DataFrame(rows).T

    def z(d):  # z-score a column (Series) or each column of a table (DataFrame)
        sd = d.std(ddof=0)
        sd = sd.replace(0, 1) if isinstance(sd, pd.Series) else (sd or 1)
        return (d - d.mean()) / sd
    con, sig = means(CONTAMINANTS), means(SIGNATURES)
    tab = pd.concat([con.add_prefix("contam_"), sig.add_prefix("sig_")], axis=1)
    tab["n"] = pd.Series(labels).value_counts()
    tab["name"], tab["rule"] = "", ""
    for k in CONTAMINANTS:
        hit = (z(con[k]) > 1.5) & (con[k] > 2 * con[k].median())
        tab.loc[hit & (tab.name == ""), ["name", "rule"]] = [f"{k}_contaminant", "dropped"]
    rest = tab.index[tab.name == ""]
    if len(rest) < 2:
        sys.exit("fewer than 2 non-contaminant clusters; cannot name ARM and homeostatic")
    score = z(sig.loc[rest].fillna(0)).T  # subtypes x clusters
    r, c = linear_sum_assignment(-score.values)
    for i, j in zip(r, c):
        tab.loc[rest[j], ["name", "rule"]] = [score.index[i], "one-to-one"]
    for cl in rest:
        if tab.loc[cl, "name"] == "":
            tab.loc[cl, ["name", "rule"]] = [score[cl].idxmax(), "best score (extra cluster)"]
    return tab


def main():
    a = args()
    os.makedirs(a.outdir, exist_ok=True)
    info = {"claim": CLAIM, "paper_params": PAPER, "route": 1 if a.subtype_col else 2,
            "scanpy": sc.__version__}
    ad = load(a)
    if not a.skip_qc:
        ad = qc(ad, info)
    ad = normalise(ad)

    if a.subtype_col:
        lab = ad.obs[a.subtype_col].astype(str)
        rename = {a.arm_label: "ARM", a.homeostatic_label: "homeostatic"}
        ad.obs["group"] = lab.map(rename)
        mic = ad[ad.obs["group"].notna()].copy()
    else:
        mic = ad[ad.obs[a.celltype_col].astype(str) == a.microglia_label].copy()
        if mic.n_obs < 50:
            sys.exit(f"only {mic.n_obs} cells labelled '{a.microglia_label}' in {a.celltype_col}")
        labels = subcluster(mic, a, info)
        tab = name_clusters(mic, labels)
        tab.to_csv(os.path.join(a.outdir, "cluster_naming.csv"))
        print("\nCluster naming (CD163 not used). Check this before trusting the verdict:")
        print(tab.round(3).to_string())
        mic.obs["group"] = pd.Series(labels, index=mic.obs_names).map(tab["name"])
        mic = mic[mic.obs["group"].isin(["ARM", "homeostatic"])].copy()

    n = mic.obs["group"].value_counts()
    info["n_cells"] = {k: int(v) for k, v in n.items()}
    print(f"\ncells: ARM {n.get('ARM', 0)}, homeostatic {n.get('homeostatic', 0)}")
    if n.get("ARM", 0) < 10 or n.get("homeostatic", 0) < 10:
        sys.exit("fewer than 10 cells in a group; check labels or naming")
    if CLAIM["gene"] not in mic.var_names:
        verdict, lfc, padj = "untestable", np.nan, np.nan
        reason = "CD163 not detected after QC"
        de = pd.DataFrame()
    else:
        # Paper: scanpy rank_genes_groups, Wilcoxon, Benjamini-Hochberg, all genes, log-normalised data
        mic.obs["group"] = pd.Categorical(mic.obs["group"], categories=["homeostatic", "ARM"])
        sc.tl.rank_genes_groups(mic, groupby="group", groups=["ARM"], reference="homeostatic",
                                method="wilcoxon", corr_method="benjamini-hochberg", n_genes=mic.n_vars)
        r = mic.uns["rank_genes_groups"]
        de = pd.DataFrame({"gene": r["names"]["ARM"], "logFC": r["logfoldchanges"]["ARM"],
                           "pval": r["pvals"]["ARM"], "padj": r["pvals_adj"]["ARM"]})
        row = de.set_index("gene").loc[CLAIM["gene"]]
        lfc, padj = float(row.logFC), float(row.padj)
        sig = padj < PAPER["padj"] and abs(lfc) > PAPER["min_log2fc"]
        same = lfc > 0
        verdict = ("reproduced" if same and sig else "direction_only" if same else
                   "contradicted" if sig else "not_reproduced")
        reason = ""
    de.to_csv(os.path.join(a.outdir, "ARM_vs_homeostatic_all_genes.csv"), index=False)

    out = dict(claim_id=CLAIM["claim_id"], gene=CLAIM["gene"], paper_cell_type="ARM", data_cell_type="ARM",
               claimed_direction="up", comparison="vs homeostatic", observed_logFC=lfc, observed_padj=padj,
               observed_direction="" if np.isnan(lfc) else ("up" if lfc > 0 else "down"),
               paper_logFC=CLAIM["paper_log2fc"], paper_padj=CLAIM["paper_padj"],
               n_ARM=int(n.get("ARM", 0)), n_homeostatic=int(n.get("homeostatic", 0)),
               verdict=verdict, reason=reason)
    pd.DataFrame([out]).to_csv(os.path.join(a.outdir, "main_claim_verdict.csv"), index=False)
    info["verdict"] = out
    json.dump(info, open(os.path.join(a.outdir, "run_info.json"), "w"), indent=2, default=str)

    print(f"\nCLAIM   CD163 up in ARM vs homeostatic microglia (paper: log2FC {CLAIM['paper_log2fc']}, padj {CLAIM['paper_padj']:.2e})")
    print(f"OURS    log2FC {lfc:.2f}, padj {padj:.2e}" if not np.isnan(lfc) else "OURS    CD163 not detected")
    print(f"VERDICT {verdict.upper()}")
    if info.get("cluster_method") == "leiden":
        print("NOTE    clustered with leiden, not DESC: a deviation from the paper's method")


if __name__ == "__main__":
    main()
