"""Stage 1: load the deposited post-QC count matrix, standardise metadata, hold out author labels,
compute per-nucleus QC metrics. Skill ref: references/01-loading.md, 02-qc-filtering.md (sec 4)."""
import gzip, shutil
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad, scipy.sparse as sp
import matplotlib.pyplot as plt, seaborn as sns

SEED = 0
np.random.seed(SEED)
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
RAW = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/GSE243292/GSE243292_ADsnRNAseq_GEO.h5ad.gz")
OBJ, TAB, FIG = OUT / "objects", OUT / "tables", OUT / "figures" / "01_load"
for d in (OBJ, TAB, FIG): d.mkdir(parents=True, exist_ok=True)
sc.settings.figdir = FIG

# --- decompress a working copy (source file untouched)
dec = OBJ / "00_input_decompressed.h5ad"
if not dec.exists():
    with gzip.open(RAW, "rb") as i, open(dec, "wb") as o:
        shutil.copyfileobj(i, o, length=64 * 1024 * 1024)
a = ad.read_h5ad(dec)
print(a)
print(a.obs.head(10).to_string())
print(a.obs.dtypes)
print(a.var.head().to_string())

# --- counts sanity
X = a.X.tocsr() if sp.issparse(a.X) else sp.csr_matrix(a.X)
vals = X.data[np.random.default_rng(SEED).choice(X.data.size, min(1_000_000, X.data.size), replace=False)]
print("non-integer fraction among 1e6 sampled non-zeros:", np.mean(vals != np.round(vals)), " min/max", vals.min(), vals.max())
a.X = X.astype(np.float32)

# --- metadata standardisation
obs = a.obs.copy()
obs["sample"] = ("S" + obs["sampleID"].astype(str).astype(int).astype(str).str.zfill(2)).astype("category")
cell = pd.Series(obs.index.astype(str), index=obs.index)  # library suffix lives on the obs index (e.g. -1-I2), not on cellname
lib = cell.str.extract(r"-1-([A-Za-z0-9]+)$")[0].fillna("nosuffix")
obs["library"] = (obs["sample"].astype(str) + "_" + lib.values).astype("category")
obs["condition"] = pd.Categorical(obs["atscore"].astype(str), categories=["A-T-", "A+T-", "A+T+"])
if obs["condition"].isna().any():
    print("WARNING: unexpected atscore values:", obs["atscore"].unique())
    obs["condition"] = obs["atscore"].astype(str).astype("category")
obs["apoe"] = obs["apoe"].astype(str).astype("category"); obs["trem2"] = obs["trem2"].astype(str).astype("category")
# hold out the authors cell-type labels: not used for any analysis decision
held = obs[["cellname"]].copy() if "cellname" in obs else pd.DataFrame(index=obs.index)
held["final_celltype_authors"] = obs["final_celltype"].astype(str)
held.to_csv(TAB / "heldout_author_labels_DO_NOT_USE_for_analysis.csv")
obs = obs.drop(columns=["final_celltype"])
a.obs = obs
a.obs_names = a.obs_names.astype(str)

# --- genes: symbols as var_names, Ensembl kept
a.var["gene_symbol"] = a.var_names.astype(str)
if "Ensembl" in a.var: a.var["gene_ids"] = a.var["Ensembl"].astype(str)
n_dup = a.var_names.duplicated().sum(); print("duplicated symbols:", n_dup)
a.var_names_make_unique()
a.layers["counts"] = a.X.copy()

# --- per-nucleus QC metrics (computed per nucleus, thresholds later per sample)
a.var["mt"] = a.var_names.str.startswith("MT-")
a.var["ribo"] = a.var_names.str.match(r"^RP[SL]\d")
a.var["hb"] = a.var_names.str.match(r"^HB[^P]")
print("n MT genes:", int(a.var.mt.sum()), " ribo:", int(a.var.ribo.sum()), " hb:", int(a.var.hb.sum()))
sc.pp.calculate_qc_metrics(a, qc_vars=["mt", "ribo", "hb"], percent_top=[20], log1p=True, inplace=True)
a.obs["MALAT1_pct"] = 100 * np.asarray(a[:, "MALAT1"].layers["counts"].sum(1)).ravel() / a.obs["total_counts"] if "MALAT1" in a.var_names else np.nan

# --- sample sheet + design tables
ss = (a.obs.groupby("sample", observed=True)
      .agg(condition=("condition", "first"), apoe=("apoe", "first"), trem2=("trem2", "first"),
           n_nuclei=("sample", "size"), n_libraries=("library", "nunique"),
           libraries=("library", lambda x: ";".join(sorted(set(map(str, x))))),
           median_counts=("total_counts", "median"), median_genes=("n_genes_by_counts", "median"),
           median_pct_mt=("pct_counts_mt", "median")))
ss.to_csv(TAB / "sample_sheet.csv"); print(ss.to_string())
pd.crosstab(ss["condition"], [ss["apoe"], ss["trem2"]]).to_csv(TAB / "design_condition_by_apoe_trem2.csv")
print(pd.crosstab(ss["condition"], [ss["apoe"], ss["trem2"]]))
pd.crosstab(a.obs["sample"], a.obs["library"]).to_csv(TAB / "sample_by_library_counts.csv")
print(a.obs[["total_counts", "n_genes_by_counts", "pct_counts_mt", "pct_counts_ribo", "pct_counts_in_top_20_genes"]].describe().to_string())

# --- figures
qcm = ["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt", "pct_counts_in_top_20_genes", "pct_counts_ribo"]
fig, axs = plt.subplots(len(qcm), 1, figsize=(12, 3 * len(qcm)))
order = sorted(a.obs["sample"].cat.categories)
for ax, m in zip(axs, qcm):
    sns.violinplot(data=a.obs, x="sample", y=m, hue="condition", order=order, ax=ax, inner=None, cut=0, linewidth=0.5, dodge=False)
    ax.set_xlabel(""); ax.legend([], [], frameon=False) if m != qcm[0] else ax.legend(loc="upper right", fontsize=7)
fig.tight_layout(); fig.savefig(FIG / "qc_violins_per_sample_loaded.png", dpi=120); plt.close(fig)
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
s = a.obs.sample(min(40000, a.n_obs), random_state=SEED)
sc_ = ax[0].scatter(s.total_counts, s.n_genes_by_counts, c=s.pct_counts_mt, s=1, cmap="viridis", vmax=5)
ax[0].set_xscale("log"); ax[0].set_yscale("log"); ax[0].set_xlabel("total counts"); ax[0].set_ylabel("genes"); plt.colorbar(sc_, ax=ax[0], label="% mito")
ax[1].hist(a.obs.n_genes_by_counts, bins=200); ax[1].set_xlabel("genes detected per nucleus (all samples)"); ax[1].set_yscale("log")
fig.tight_layout(); fig.savefig(FIG / "qc_scatter_counts_genes_mito.png", dpi=120); plt.close(fig)

a.uns["params_stage1"] = {"seed": SEED, "source": str(RAW), "held_out": "final_celltype"}
a.write_h5ad(OBJ / "01_loaded.h5ad", compression="gzip")
print("WROTE", OBJ / "01_loaded.h5ad", a.shape)
