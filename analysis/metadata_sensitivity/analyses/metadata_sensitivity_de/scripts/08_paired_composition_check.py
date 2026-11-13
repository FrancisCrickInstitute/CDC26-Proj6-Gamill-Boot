"""Chemistry and depth balance of the paired GSE263468 units used by the ALL library-flag interaction tests.

For each class and flag (region, sort), for donors with >= 10 nuclei at both levels: the difference in the Drop-seq
share of nuclei between level A and level B, and the depth ratio A/B, averaged by condition. A difference between AD
and control in either means the within-donor contrast is confounded with chemistry or depth.
Usage: 08_paired_composition_check.py --pb pseudobulk/all/pb_groups_class13.tsv --lib ref/b1/library_flags.tsv --out tables/paired_composition_check_all.tsv
"""
import argparse

import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--pb", required=True); ap.add_argument("--lib", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()
g = pd.read_csv(a.pb, sep="\t")
l = pd.read_csv(a.lib, sep="\t")[["sample_id", "chemistry"]].rename(columns={"sample_id": "sample_id_harmonised"})
g = g.merge(l, on="sample_id_harmonised", how="left")
g = g[(g["study"] == "GSE263468") & g["condition"].isin(["AD", "Control"])]
rows = []
for cl, x in g.groupby("cell_type_label"):
    for fl, A, B in [("region_flag", "frontal", "other"), ("sort_flag", "sorted", "unsorted"), ("chemistry_flag", "10x_v3", "other")]:
        x2 = x.assign(ds=(x["chemistry"] == "dropseq") * x["n_cells"])
        u = x2.groupby(["donor_id", fl]).agg(ds=("ds", "sum"), n=("n_cells", "sum"), lib=("lib_size", "sum")).reset_index()
        u = u[u["n"] >= 10]
        w = u.pivot(index="donor_id", columns=fl, values=["ds", "n", "lib"]).dropna()
        if not len(w) or A not in w["n"] or B not in w["n"]:
            continue
        cond = x.groupby("donor_id")["condition"].first().reindex(w.index)
        d = pd.DataFrame({"condition": cond, "dropseq_share_diff": w["ds"][A] / w["n"][A] - w["ds"][B] / w["n"][B],
                          "depth_ratio": w["lib"][A] / w["lib"][B]})
        for c, dd in d.groupby("condition"):
            rows.append({"class": cl, "flag": fl.replace("_flag", ""), "condition": c, "paired_donors": len(dd),
                         "mean_dropseq_share_A_minus_B": round(dd["dropseq_share_diff"].mean(), 3),
                         "median_depth_ratio_A_over_B": round(dd["depth_ratio"].median(), 2),
                         "min_depth_ratio": round(dd["depth_ratio"].min(), 2), "max_depth_ratio": round(dd["depth_ratio"].max(), 2)})
pd.DataFrame(rows).to_csv(a.out, sep="\t", index=False)
print(pd.DataFrame(rows).to_string())
