"""F6 step 00b: per-cell labels for the pseudobulk pass, from F1's harvested table.

group = cus_mmc_subclass for neurons (cus_mmc_broad excitatory_neuron / inhibitory_neuron), and
cus_mmc_broad for every other cell (F1's rule: SEA-AD subclass, with the supertype deciding inside
VLMC and Microglia-PVM). excl = cus_cell_class 'Exclude (QC)'. Cells without a cus_mmc label (not
in the custom team's object) get no group.

Checks, written to --report: each study's labels against the first pass, which read the custom
object directly (work/pb_custom/<GSE>/cells.tsv.gz), cell by cell; and F1's n_genes against ours.

Outputs: --outdir/<GSE>.tsv.gz (cell_id, group, mmc_class, excl), --classmap, --report
"""
import argparse
import json
import os

import numpy as np
import pandas as pd

NEURONAL = ("excitatory_neuron", "inhibitory_neuron")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--harvest", required=True)
    ap.add_argument("--studies", nargs="+", required=True)
    ap.add_argument("--first-pass", default=None, help="folder of 01 outputs made with --labels custom")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--classmap", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    cols = ["cell_key", "study", "library", "n_genes", "cus_in_final", "cus_cell_class", "cus_mmc_class",
            "cus_mmc_subclass", "cus_mmc_broad"]
    H = pd.read_csv(args.harvest, sep="\t", dtype=str, keep_default_na=False, usecols=cols)
    H = H[H.study.isin(args.studies)]
    H["cell_id"] = H.cell_key.str.replace(":", "_", n=1, regex=False)
    neur = H.cus_mmc_broad.isin(NEURONAL)
    H["group"] = np.where(neur, H.cus_mmc_subclass, H.cus_mmc_broad)
    H["excl"] = np.where(H.cus_cell_class == "Exclude (QC)", "true", "false")
    rep = {}
    for s in args.studies:
        h = H[H.study == s]
        h[["cell_id", "group", "cus_mmc_class", "excl"]].rename(columns={"cus_mmc_class": "mmc_class"}).to_csv(
            f"{args.outdir}/{s}.tsv.gz", sep="\t", index=False, compression="gzip")
        r = {"cells": int(len(h)), "labelled": int((h.group != "").sum()), "excl": int((h.excl == "true").sum()),
             "in_final_without_mmc": int(((h.cus_in_final == "true") & (h.cus_mmc_subclass == "")).sum())}
        if args.first_pass and os.path.exists(f"{args.first_pass}/{s}/cells.tsv.gz"):
            f = pd.read_csv(f"{args.first_pass}/{s}/cells.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                            usecols=["cell_id", "sample_id", "n_genes", "group", "excl"]).set_index("cell_id")
            j = h.set_index("cell_id").join(f, rsuffix="_first", how="outer")
            r["ids_only_in_harvest"] = int(j.group_first.isna().sum())
            r["ids_only_in_first_pass"] = int(j.cell_key.isna().sum())
            sub_first = j.group_first.replace("__no_label__", "")
            r["subclass_differs"] = int((j.cus_mmc_subclass != sub_first).sum())
            r["excl_differs"] = int((j.excl != j.excl_first.str.lower()).sum())
            r["library_differs"] = int((j.library != j.sample_id).sum())
            r["n_genes_differs"] = int((j.n_genes != j.n_genes_first).sum())
            nn = j[~j.cus_mmc_broad.isin(NEURONAL) & (j.group.fillna("") != "")]
            r["nonneuronal_subclass_to_group"] = (
                nn.groupby(["group_first", "group"]).size().rename("n").reset_index().to_dict("records"))
        rep[s] = r
        print(s, json.dumps(r, default=str), flush=True)
    cm = H[H.group != ""].groupby(["group", "cus_mmc_broad"]).size().rename("n_cells").reset_index()
    cm = cm.rename(columns={"cus_mmc_broad": "broad_class"})
    assert cm.group.is_unique
    cm["mmc_class"] = ""
    cm["basis"] = "F1 harvest: cus_mmc_subclass for neurons, cus_mmc_broad otherwise"
    cm[["group", "mmc_class", "broad_class", "n_cells", "basis"]].to_csv(args.classmap, sep="\t", index=False)
    json.dump(rep, open(args.report, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
