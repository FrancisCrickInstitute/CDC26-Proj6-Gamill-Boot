"""Step 05: figures. Reads tables/ (step 03) and results/<tag>/layout_subsample.parquet (step 02 H).
Usage: python 05_figures.py <results_dir> <tables_dir> <figures_dir>
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

RES, TAB, FIG = sys.argv[1:4]
os.makedirs(FIG, exist_ok=True)
TAGS = ["EXC_custom", "EXC_fable", "EXC_clawbio", "ALL_custom", "ALL_fable"]
NICE = {"EXC_custom": "excGSE263468\ncustom", "EXC_fable": "excGSE263468\nfable5.1", "EXC_clawbio": "excGSE263468\nClawBio",
        "ALL_custom": "ALL\ncustom", "ALL_fable": "ALL\nfable5.1"}
plt.rcParams.update({"font.size": 8, "figure.dpi": 150})

rk = pd.read_csv(os.path.join(TAB, "covariate_ranking.tsv"), sep="\t")
order = (rk[~rk["covariate"].str.startswith("cell_class")].groupby("covariate")["r2_within_class"].mean()
         .sort_values(ascending=False).index.tolist())

# ---------------------------------------------------------------- 1. ranking heatmap
fig, axes = plt.subplots(1, 3, figsize=(15, 7), gridspec_kw={"width_ratios": [5, 5, 5]})
for ax, val, title in [(axes[0], "r2_within_class", "Variance of the embedding explained, within cell class\n(cell-type-adjusted PCR; descriptive)"),
                       (axes[1], "r2_within_unit", "Variance explained inside the unit the covariate varies in\n(study for donor-level, donor for library-level); * p<=0.05 vs restricted permutation"),
                       (axes[2], "mixing", "Neighbour mixing on the team's kNN graph, within class\n(1 = mixed as chance; 0 = never mixed)")]:
    M = rk.pivot_table(index="covariate", columns="object", values=val).reindex(index=order, columns=[t for t in TAGS if t in rk["object"].unique()])
    P = rk.pivot_table(index="covariate", columns="object", values="p_r2").reindex(index=order, columns=M.columns)
    cmap = "viridis_r" if val == "mixing" else "magma_r"
    vmax = 1 if val == "mixing" else np.nanquantile(M.to_numpy(dtype=float), 0.95)
    im = ax.imshow(M.to_numpy(dtype=float), aspect="auto", cmap=cmap, vmin=0, vmax=vmax)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M.iat[i, j]
            if pd.notna(v):
                star = "*" if (val == "r2_within_unit" and pd.notna(P.iat[i, j]) and P.iat[i, j] <= 0.05) else ""
                ax.text(j, i, f"{v:.3f}{star}" if val != "mixing" else f"{v:.2f}", ha="center", va="center", fontsize=6,
                        color="white" if (v > 0.6 * vmax if val != "mixing" else v < 0.4) else "black")
    ax.set_xticks(range(M.shape[1]))
    ax.set_xticklabels([NICE[c] for c in M.columns], fontsize=7)
    ax.set_yticks(range(M.shape[0]))
    ax.set_yticklabels(M.index if ax is axes[0] else [""] * M.shape[0])
    ax.set_title(title, fontsize=8)
    plt.colorbar(im, ax=ax, fraction=0.04)
fig.suptitle("Which metadata structure each team's embedding (the one its neighbour graph and clusters were built on). "
             "Blank = not computable (study-level covariate has no within-study variation, or no values).", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1_covariate_ranking.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2. integration effect
ie = pd.read_csv(os.path.join(TAB, "integration_effect.tsv"), sep="\t")
covs = ["study", "donor", "chemistry", "region_detail", "sort", "condition", "sex", "age"]
fig, axes = plt.subplots(1, len(TAGS), figsize=(16, 3.6), sharey=True)
for ax, t in zip(axes, TAGS):
    d = ie[(ie["object"] == t) & ie["covariate"].isin(covs)]
    if d.empty:
        continue
    embs = list(d.sort_values("is_graph_embedding")["embedding"].unique())
    wdt = 0.8 / len(embs)
    for k, e in enumerate(embs):
        dd = d[d["embedding"] == e].set_index("covariate").reindex(covs)
        ax.bar(np.arange(len(covs)) + k * wdt, dd["r2_within_class"], width=wdt, label=e + (" (graph)" if dd["is_graph_embedding"].any() else ""))
    ax.set_xticks(np.arange(len(covs)) + 0.4 - wdt / 2)
    ax.set_xticklabels(covs, rotation=60, ha="right")
    ax.set_title(NICE[t].replace("\n", " "))
    ax.legend(fontsize=6)
axes[0].set_ylabel("variance explained within cell class")
fig.suptitle("How much study and donor structure integration removed: unintegrated PCA vs the integrated embedding(s)", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig2_integration_effect.png"))
plt.close(fig)

# ---------------------------------------------------------------- 3. layouts coloured by covariates
PANELS = ["class", "cluster", "study", "chemistry", "region", "sort", "condition", "sex", "age_flag", "pct_mt"]
for t in TAGS:
    fp = os.path.join(RES, t, "layout_subsample.parquet")
    if not os.path.exists(fp):
        continue
    d = pd.read_parquet(fp)
    d = d.sample(frac=1, random_state=0)
    fig, axes = plt.subplots(2, 5, figsize=(20, 8.4))
    for ax, p in zip(axes.ravel(), PANELS):
        if p not in d.columns:
            ax.axis("off")
            continue
        if p == "pct_mt":
            sc = ax.scatter(d["x"], d["y"], c=np.clip(d[p], 0, np.nanquantile(d[p], 0.99)), s=0.3, cmap="viridis", rasterized=True)
            plt.colorbar(sc, ax=ax, fraction=0.04)
        else:
            vals = d[p].astype(str).replace("", "(missing)")
            cats = vals.value_counts().index.tolist()
            cmap = plt.get_cmap("tab20" if len(cats) > 10 else "tab10")
            for i, c in enumerate(cats):
                m = vals == c
                col = "lightgrey" if c == "(missing)" else cmap(i % cmap.N)
                ax.scatter(d.loc[m, "x"], d.loc[m, "y"], s=0.3, color=col, label=c if len(cats) <= 20 else None, rasterized=True)
            if len(cats) <= 20 and p != "cluster":
                ax.legend(markerscale=12, fontsize=6, loc="best", frameon=False)
            if p == "cluster":
                cen = d.groupby("cluster")[["x", "y"]].median()
                for c, r in cen.iterrows():
                    ax.text(r["x"], r["y"], c, fontsize=6, ha="center", va="center")
        ax.set_title(p)
        ax.set_xticks([])
        ax.set_yticks([])
    lay = d["layout"].iloc[0]
    fig.suptitle(f"{NICE[t].replace(chr(10), ' ')}: {lay} of 60,000 random nuclei. A picture only: distances in it are not measurements "
                 "(the numbers are in fig1 and the tables).", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, f"fig3_layout_{t}.png"))
    plt.close(fig)

# ---------------------------------------------------------------- 4. cluster composition
comp = pd.read_csv(os.path.join(TAB, "cluster_composition_all.tsv"), sep="\t")
longs = []
for t in TAGS:
    fp = os.path.join(RES, t, "cluster_covariate_shares_long.tsv.gz")
    if os.path.exists(fp):
        longs.append(pd.read_csv(fp, sep="\t", dtype={"cluster": str}))
lg = pd.concat(longs)
for t in TAGS:
    c = comp[comp["object"] == t].copy()
    if c.empty:
        continue
    c["cluster"] = c["cluster"].astype(str)
    c = c.sort_values(["majority_class", "n_cells"], ascending=[True, False])
    order_k = c["cluster"].tolist()
    fig, axes = plt.subplots(5, 1, figsize=(max(10, 0.28 * len(order_k)), 13), sharex=True)
    for ax, cov in zip(axes, ["study", "condition", "sex", "chemistry", "region"]):
        l = lg[(lg["object"] == t) & (lg["covariate"] == cov)]
        P = l.pivot_table(index="cluster", columns="value", values="share", aggfunc="sum").reindex(order_k).fillna(0)
        bottom = np.zeros(len(P))
        cmap = plt.get_cmap("tab10")
        for i, col in enumerate(P.columns):
            ax.bar(range(len(P)), P[col], bottom=bottom, color=cmap(i % 10), label=col, width=0.9)
            bottom += P[col].to_numpy()
        ax.axhline(0.9, color="k", lw=0.6, ls="--")
        ax.set_ylabel(cov)
        ax.legend(fontsize=6, bbox_to_anchor=(1.0, 1), loc="upper left", frameon=False)
    axes[-1].set_xticks(range(len(order_k)))
    axes[-1].set_xticklabels([f"{k} {cl}" for k, cl in zip(order_k, c["majority_class"])], rotation=90, fontsize=6)
    don = c.set_index("cluster").loc[order_k, "donor_n_for_90pct"]
    for i, v in enumerate(don):
        axes[0].text(i, 1.02, str(v), ha="center", fontsize=5)
    axes[0].set_title(f"{NICE[t].replace(chr(10), ' ')}: composition of each cluster (dashed line 90%). Numbers above: donors making up 90% of the cluster.", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, f"fig4_cluster_composition_{t}.png"))
    plt.close(fig)
print("figures written")
