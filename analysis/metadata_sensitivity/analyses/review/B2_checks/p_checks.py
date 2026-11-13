"""Reviewer's checks of B2 that need only B2's tables, null files and sample tables (run from the review_b2 scratch folder).
1 permutation-null shape (relabelling and pseudo-study); 2 chemistry pairs in GSE263468; 3 GSE327289 batch layout;
4 leave-one-study-out shortfall against the left-out study's share of counts."""
import glob, os
import numpy as np, pandas as pd
from scipy.stats import spearmanr
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300); pd.set_option("display.max_columns", 40)
T = "/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_de/tables/"
ex = open("ref/exclude_gse327289_tauopathy_batch_controls.txt").read().split()
lf = pd.read_csv("ref/b1/library_flags.tsv", sep="\t")

print("== 1a relabelling nulls: count of FDR<0.05 interaction genes per permutation")
rows = []
for f in sorted(glob.glob("res/*/null/perm_*.tsv")):
    x = pd.read_csv(f, sep="\t")["n_sig_int"].dropna().values
    rows.append(dict(run=f.split("/")[1], set=os.path.basename(f)[5:-4], zero=(x == 0).mean(), q95=np.quantile(x, .95), mx=x.max(), ge1=(x >= 1).mean(), mean=x.mean()))
R = pd.DataFrame(rows); print(R.round(3).to_string())
print("sets", len(R), "P(>=1) median", R.ge1.median(), "share of sets with P(>=1) > 0.05:", round((R.ge1 > 0.05).mean(), 2))
print("== 1b pseudo-study nulls")
v = []
for r in ["exc3", "all3"]:
    sn = pd.read_csv(f"res/{r}_studynull/study_interaction_null.tsv", sep="\t", dtype={"draws": str})
    for _, s in sn.dropna(subset=["draws"]).iterrows():
        x = np.array([float(t) for t in s.draws.split(",") if t not in ("NA", "")])
        v.append(dict(run=r, cls=s["class"], study=s.study, ge1=(x >= 1).mean(), q95=np.quantile(x, .95), mx=x.max(), mean=x.mean()))
V = pd.DataFrame(v); print(V.round(3).to_string()); print("P(>=1) median", V.ge1.median(), "range", V.ge1.min(), V.ge1.max())
for c in ["GABAergic_interneuron", "glutamatergic_neuron"]:
    p = pd.read_csv(f"res/all3_A/null/perm_{c}_chemistry.tsv", sep="\t").n_sig_int
    print(c, "chemistry null: distinct values", sorted(p.unique()), "mean", round(p.mean(), 1))

print("== 2 chemistry pairs (GSE263468, ALL): donors with >=10 nuclei at both levels, and what each level holds")
g = pd.read_csv("pb/all/pb_groups_class13.tsv", sep="\t").merge(
    lf[["sample_id", "chemistry", "region", "sort_fraction"]].rename(columns={"sample_id": "sample_id_harmonised"}), on="sample_id_harmonised")
for cl in ["GABAergic interneuron", "glutamatergic neuron"]:
    x = g[(g.study == "GSE263468") & (g.cell_type_label == cl) & g.condition.isin(["AD", "Control"])]
    t = x.groupby(["donor_id", "condition", "chemistry_flag"]).n_cells.sum().unstack(fill_value=0)
    both = t[(t["10x_v3"] >= 10) & (t["other"] >= 10)]
    print(cl, both.reset_index().condition.value_counts().to_dict())
    y = x[x.donor_id.isin(both.index.get_level_values(0))]
    print(y.groupby(["condition", "donor_id", "chemistry_flag", "chemistry", "region", "sort_fraction"]).agg(n=("n_cells", "sum"), umis=("lib_size", "sum")).to_string())

print("== 3 GSE327289 libraries by batch and condition")
print(lf[lf.study == "GSE327289"].groupby(["batch", "condition"]).size().unstack(fill_value=0))

print("== 4 leave-one-study-out: shortfall of r against random subsets vs the left-out study's share of the class's UMIs")
out = []
for p in ["exc", "all"]:
    gg = pd.read_csv(f"pb/{p}/pb_groups_class13.tsv", sep="\t"); gg = gg[~gg.sample_id_harmonised.isin(ex) & gg.condition.isin(["AD", "Control"])]
    d = gg.groupby(["cell_type_label", "study", "donor_id"]).agg(n=("n_cells", "sum"), lib=("lib_size", "sum")).reset_index(); d = d[d.n >= 10]
    W = pd.read_csv(T + f"verdicts_{p}.tsv", sep="\t"); W = W[(W.flag == "study") & W.p_A.notna()]
    for _, r in W.iterrows():
        s = r.contrast.replace("leave out ", ""); x = d[d.cell_type_label == r["class"]]
        out.append(dict(pool=p, cls=r["class"], study=s, share=x[x.study == s].lib.sum() / x.lib.sum(), r=r.r_A, null_med=r.null_med_A, p=r.p_A))
o = pd.DataFrame(out); o["shortfall"] = o.null_med - o.r
print(o.sort_values("share", ascending=False).round(3).to_string())
for p in ["exc", "all"]:
    q = o[o.pool == p]
    print(p, "Spearman(share, shortfall) =", round(spearmanr(q.share, q.shortfall)[0], 2), "n =", len(q),
          "| share where P<0.05:", q[q.p < 0.05].share.round(2).tolist(), "| median share elsewhere:", round(q[q.p >= 0.05].share.median(), 2))
