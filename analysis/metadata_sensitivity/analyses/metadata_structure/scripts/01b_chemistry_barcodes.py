"""Step 01b: infer 10x chemistry per library from the cell barcodes (GSE243292 states no version).

A 10x v2 library's barcodes all come from the 737K-august-2016 whitelist; a v3 library's from 3M-february-2018.
The two lists overlap (about 10% of v2 barcodes are also in the v3 list; 1.5% of v3 barcodes in the v2 list),
so the call is the list that holds (nearly) all barcodes. Whitelists: copies published by the Teichlab
scg_lib_structs pages (https://teichlab.github.io/scg_lib_structs/data/10X-Genomics/), identical in length to
Cell Ranger's (737,280 and 6,794,880 barcodes).
Usage: python 01b_chemistry_barcodes.py <ALL_custom obs.parquet> <v2.txt.gz> <v3.txt.gz> <out.tsv>
"""
import gzip
import sys

import pandas as pd

obs_p, v2_p, v3_p, out = sys.argv[1:5]
v2 = set(gzip.open(v2_p, "rt").read().split())
v3 = set(gzip.open(v3_p, "rt").read().split())
o = pd.read_parquet(obs_p, columns=["study", "chemistry", "sample_id", "orig_barcode"])
o["bc"] = o["orig_barcode"].astype(str).str.extract(r"([ACGT]{16})")[0]
o["has_10x_barcode"] = o["bc"].notna()
o["in_v2"] = o["bc"].isin(v2)
o["in_v3"] = o["bc"].isin(v3)
g = o.groupby(["study", "chemistry", "sample_id"]).agg(n_cells=("bc", "size"), frac_16nt_barcode=("has_10x_barcode", "mean"),
                                                       frac_in_v2_whitelist=("in_v2", "mean"), frac_in_v3_whitelist=("in_v3", "mean")).reset_index()


def call(r):
    if r.frac_16nt_barcode < 0.5:
        return "not 10x (no 16-nt barcode)"
    if r.frac_in_v2_whitelist > 0.99 and r.frac_in_v3_whitelist < 0.5:
        return "10x_3p_v2"
    if r.frac_in_v3_whitelist > 0.9 and r.frac_in_v2_whitelist < 0.5:
        return "10x_3p_v3"
    return "undetermined"


g["chemistry_from_barcodes"] = g.apply(call, axis=1)
g.to_csv(out, sep="\t", index=False)
print(g.groupby(["study", "chemistry", "chemistry_from_barcodes"]).agg(libraries=("sample_id", "size"), cells=("n_cells", "sum")))
