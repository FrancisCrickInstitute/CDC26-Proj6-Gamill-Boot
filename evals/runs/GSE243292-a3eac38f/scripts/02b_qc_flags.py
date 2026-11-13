"""Stage 2b: per-capture Scrublet (second opinion), merge scDblFinder, per-sample MAD QC flags, figures.
Nothing is removed here; flags are stored and inspected before filtering (skill ref 02: be permissive, look first)."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad
import matplotlib.pyplot as plt, seaborn as sns
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
sys.path.insert(0, str(OUT / "scripts"))
from qc_utils import flag_outliers_mad, expected_doublet_rate
SEED = 0; CAPTURE_KEY = sys.argv[1] if len(sys.argv) > 1 else "sample"
MAD_N = 5.0; MT_NMADS = 3.0; MT_MIN_PCT = 1.0   # nuclei: tight mito floor (skill ref 02 sec 4; template IS_NUCLEI)
DBR = 0.008
OBJ, TAB, FIG = OUT / "objects", OUT / "tables", OUT / "figures" / "02_qc"; FIG.mkdir(parents=True, exist_ok=True)
a = ad.read_h5ad(OBJ / "01_loaded.h5ad")

# scDblFinder results (R, stage 2a)
d = pd.read_csv(TAB / "02a_scDblFinder_per_nucleus.csv").set_index("barcode").reindex(a.obs_names)
assert d["scDblFinder_score"].notna().all()
a.obs["doublet_score"] = d["scDblFinder_score"].values
a.obs["doublet_class"] = pd.Categorical(d["scDblFinder_class"].values)
isdbl = (a.obs["doublet_class"] == "doublet").values

# Scrublet per capture, each with its own platform-derived rate (second opinion only)
a.obs["scrublet_score"] = np.nan; a.obs["scrublet_doublet"] = False; srows = []
for cap in a.obs[CAPTURE_KEY].cat.categories:
    m = (a.obs[CAPTURE_KEY] == cap).values
    sub = ad.AnnData(a.layers["counts"][m].copy(), obs=a.obs.loc[m, []], var=a.var[[]])
    rate = expected_doublet_rate(sub.n_obs, DBR)
    sc.pp.scrublet(sub, expected_doublet_rate=rate, random_state=SEED)
    a.obs.loc[m, "scrublet_score"] = sub.obs["doublet_score"].values
    a.obs.loc[m, "scrublet_doublet"] = sub.obs["predicted_doublet"].astype(bool).values
    srows.append({"capture": cap, "n": sub.n_obs, "expected_rate": rate,
                  "threshold": sub.uns["scrublet"].get("threshold", np.nan),
                  "n_scrublet_doublet": int(sub.obs["predicted_doublet"].sum())})
a.obs["scrublet_doublet"] = a.obs["scrublet_doublet"].astype(bool)
pd.DataFrame(srows).to_csv(TAB / "02b_scrublet_summary_per_capture.csv", index=False)
print(pd.DataFrame(srows).to_string())

# MAD flags per sample
flag, detail, thr = flag_outliers_mad(
    a, sample_key="sample",
    metrics={"log1p_total_counts": MAD_N, "log1p_n_genes_by_counts": MAD_N, "pct_counts_in_top_20_genes": MAD_N},
    mt_key="pct_counts_mt", mt_nmads=MT_NMADS, mt_min_pct=MT_MIN_PCT, return_detail=True)
a.obs["qc_outlier"] = flag.values
for c in detail.columns:
    a.obs["qcflag_" + c] = detail[c].values
thr.to_csv(TAB / "02b_qc_mad_thresholds_per_sample.csv", index=False)
print(thr.round(3).to_string())

o = a.obs.assign(scdbl=isdbl, qc_or_dbl=(a.obs["qc_outlier"].values | isdbl),
                 both_dbl=(isdbl & a.obs["scrublet_doublet"].values))
summ = o.groupby("sample", observed=True).agg(
    loaded=("sample", "size"), qc_outlier=("qc_outlier", "sum"), scDblFinder_doublet=("scdbl", "sum"),
    scrublet_doublet=("scrublet_doublet", "sum"), both_doublet=("both_dbl", "sum"),
    removed_if_qc_or_scDbl=("qc_or_dbl", "sum"))
summ["kept"] = summ["loaded"] - summ["removed_if_qc_or_scDbl"]
summ["pct_removed"] = (100 * summ["removed_if_qc_or_scDbl"] / summ["loaded"]).round(1)
summ.to_csv(TAB / "02b_cells_per_sample_qc_doublets.csv")
print(summ.to_string()); print(summ.sum(numeric_only=True))
print("scDblFinder vs Scrublet:"); print(pd.crosstab(a.obs["doublet_class"], a.obs["scrublet_doublet"]))
print("scDblFinder vs qc_outlier:"); print(pd.crosstab(a.obs["doublet_class"], a.obs["qc_outlier"]))
print("which metric flagged:"); print(detail.sum())

# figures
order = sorted(a.obs["sample"].cat.categories)
t = thr.set_index("sample")
fig, axs = plt.subplots(4, 1, figsize=(12, 13))
for ax, mcol in zip(axs, ["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_in_top_20_genes", "pct_counts_mt"]):
    sns.violinplot(data=a.obs, x="sample", y=mcol, order=order, ax=ax, inner=None, cut=0, color="lightgrey", linewidth=0.5)
    for i, s in enumerate(order):
        if (mcol + "_lo") in t.columns:
            ax.hlines(t.loc[s, mcol + "_lo"], i - .4, i + .4, color="red", lw=1)
        if (mcol + "_hi") in t.columns:
            ax.hlines(t.loc[s, mcol + "_hi"], i - .4, i + .4, color="red", lw=1)
    ax.set_xlabel("")
axs[0].set_title("Per-sample QC distributions; red = per-sample MAD thresholds (5 MAD; mito 3 MAD and >1%)")
fig.tight_layout(); fig.savefig(FIG / "qc_violins_with_mad_thresholds.png", dpi=120); plt.close(fig)

fig, axs = plt.subplots(1, 3, figsize=(17, 4.5))
sns.histplot(data=a.obs, x="doublet_score", hue="doublet_class", bins=100, ax=axs[0], element="step")
axs[0].set_yscale("log"); axs[0].set_title("scDblFinder score")
sns.histplot(data=a.obs, x="scrublet_score", hue="scrublet_doublet", bins=100, ax=axs[1], element="step")
axs[1].set_yscale("log"); axs[1].set_title("Scrublet score")
sns.boxplot(data=a.obs, x="doublet_class", y="log1p_total_counts", ax=axs[2]); axs[2].set_title("Library size by scDblFinder class")
fig.tight_layout(); fig.savefig(FIG / "doublet_score_distributions.png", dpi=120); plt.close(fig)

fig, ax = plt.subplots(figsize=(12, 4))
(summ[["qc_outlier", "scDblFinder_doublet", "scrublet_doublet"]].div(summ["loaded"], axis=0) * 100).plot.bar(ax=ax)
ax.set_ylabel("% of nuclei"); ax.set_title("Flagged per sample")
fig.tight_layout(); fig.savefig(FIG / "flagged_pct_per_sample.png", dpi=120); plt.close(fig)

a.uns["params_stage2"] = {"capture_key": CAPTURE_KEY, "mad_n": MAD_N, "mt_nmads": MT_NMADS,
                          "mt_min_pct": MT_MIN_PCT, "dbr_per1k": DBR, "seed": SEED}
a.write_h5ad(OBJ / "02_qc_flagged.h5ad", compression="gzip")
print("WROTE 02_qc_flagged.h5ad", a.shape)
