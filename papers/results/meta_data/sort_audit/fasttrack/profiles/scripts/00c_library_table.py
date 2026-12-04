"""F6 step 00c: one row per library (sample_id) and one row per label value, for step 02.

From the per-cell tables written by 01_pseudobulk.py (whose metadata are the prepared objects'
obs), with these fixed rules:
  fraction       'NeuN+ (FANS)' -> neun_sorted; 'NeuN-/OLIG2-...' -> depletion_sorted; every other
                 value (All nuclei, Unsorted, Unsorted (nuclei, DNA-dye sorted ...)) -> unsorted
  chem_family    dropseq -> dropseq; any 10x chemistry -> 10x
  region_group   BA9 / prefrontal / frontal / DLPFC -> frontal; BA7 / precuneus -> parietal;
                 BA17 / visual -> occipital; entorhinal -> entorhinal; BA20 / temporal -> temporal
If --harvest is given (F1's cells.tsv.gz), every library's study, donor, fraction,
chemistry_family and region_group are checked against it and disagreements are written out; the
harvested values are then used.
Group map: mmc_class 'Neuronal: Glutamatergic' -> excitatory_neuron, 'Neuronal: GABAergic' ->
inhibitory_neuron; non-neuronal subclasses by name (provisional; replaced by F1's
vocab_to_class.tsv for source custom / mmc_subclass when --vocab is given).
"""
import argparse
import glob
import json
import os

import pandas as pd

NONNEURONAL = {"Astrocyte": "astrocyte", "Oligodendrocyte": "oligodendrocyte", "OPC": "oligodendrocyte_precursor",
               "Microglia-PVM": "microglia", "Endothelial": "endothelial", "VLMC": "fibroblast"}


def region_group(r):
    x = str(r).lower()
    if any(k in x for k in ("ba9", "prefrontal", "frontal", "dlpfc")):
        return "frontal"
    if any(k in x for k in ("ba7", "precuneus", "parietal")):
        return "parietal"
    if any(k in x for k in ("ba17", "visual", "occipital")):
        return "occipital"
    if "entorhinal" in x:
        return "entorhinal"
    if any(k in x for k in ("ba20", "temporal")):
        return "temporal"
    return ""


def fraction(f):
    f = str(f)
    if f.startswith("NeuN+"):
        return "neun_sorted"
    if f.startswith("NeuN-"):
        return "depletion_sorted"
    return "unsorted"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pbdir", required=True)
    ap.add_argument("--out-libraries", required=True)
    ap.add_argument("--out-classmap", required=True)
    ap.add_argument("--harvest", default=None)
    ap.add_argument("--vocab", default=None)
    ap.add_argument("--classmap-in", default=None, help="use this group -> broad_class table as is (00b output)")
    args = ap.parse_args()
    libs, groups = [], []
    for f in sorted(glob.glob(f"{args.pbdir}/*/cells.tsv.gz")):
        study = os.path.basename(os.path.dirname(f))
        c = pd.read_csv(f, sep="\t", keep_default_na=False, dtype=str,
                        usecols=["cell_id", "sample_id", "donor_id", "sort_fraction", "chemistry", "region", "group", "mmc_class"])
        g = c.groupby("sample_id").agg(donor=("donor_id", "first"), n_donor=("donor_id", "nunique"),
                                       sort_fraction=("sort_fraction", "first"), n_frac=("sort_fraction", "nunique"),
                                       chemistry=("chemistry", "first"), region=("region", "first"),
                                       n_cells=("cell_id", "size")).reset_index()
        assert (g.n_donor == 1).all() and (g.n_frac == 1).all(), f"library not one donor/fraction in {study}"
        g["study"] = study
        libs.append(g)
        groups.append(c[c.group != "__no_label__"].groupby(["group", "mmc_class"]).size().rename("n_cells").reset_index())
    L = pd.concat(libs)
    L["fraction"] = L.sort_fraction.map(fraction)
    L["chem_family"] = L.chemistry.map(lambda x: "dropseq" if "drop" in str(x).lower() else "10x")
    L["region_group"] = L.region.map(region_group)
    L["source_of_metadata"] = "prepared_obs"
    report = {}
    if args.harvest:
        H = pd.read_csv(args.harvest, sep="\t", keep_default_na=False, dtype=str,
                        usecols=["cell_key", "study", "library", "donor", "fraction", "chemistry_family", "region_group"])
        hl = H.groupby(["study", "library"]).agg(donor=("donor", "first"), n_donor=("donor", "nunique"),
                                                 fraction=("fraction", "first"), chemistry_family=("chemistry_family", "first"),
                                                 region_group=("region_group", "first"), n_cells=("cell_key", "size")).reset_index()
        report["harvest_libraries"] = int(len(hl))
        report["harvest_libraries_multi_donor"] = int((hl.n_donor > 1).sum())
        # library names in the harvest may or may not carry the study prefix: match both ways
        L["lib_bare"] = L.sample_id.str.replace(r"^GSE\d+_", "", regex=True)
        hl["lib_bare"] = hl.library.str.replace(r"^GSE\d+_", "", regex=True)
        M = L.merge(hl, on=["study", "lib_bare"], how="left", suffixes=("", "_h"))
        report["libraries_unmatched_in_harvest"] = M[M.library.isna()].sample_id.tolist()
        dis = []
        for col, hcol in (("fraction", "fraction_h"), ("chem_family", "chemistry_family"), ("region_group", "region_group_h"),
                          ("n_cells", "n_cells_h")):
            bad = M[M.library.notna() & (M[col].astype(str) != M[hcol].astype(str))]
            for _, r in bad.iterrows():
                dis.append({"sample_id": r.sample_id, "column": col, "prepared_rule": r[col], "harvest": r[hcol]})
        bad = M[M.library.notna() & (M.donor.str.replace(r"^GSE\d+_", "", regex=True) != M.donor_h.str.replace(r"^GSE\d+_", "", regex=True))]
        for _, r in bad.iterrows():
            dis.append({"sample_id": r.sample_id, "column": "donor", "prepared_rule": r.donor, "harvest": r.donor_h})
        pd.DataFrame(dis).to_csv(args.out_libraries.replace(".tsv", "_vs_harvest.tsv"), sep="\t", index=False)
        report["disagreements"] = len(dis)
        ok = M.library.notna()
        for col, hcol in (("fraction", "fraction_h"), ("chem_family", "chemistry_family"), ("region_group", "region_group_h")):
            L.loc[ok.values, col] = M.loc[ok, hcol].values
        L.loc[ok.values, "source_of_metadata"] = "harvest"
        L = L.drop(columns=["lib_bare"])
    L[["sample_id", "study", "donor", "fraction", "chemistry", "chem_family", "region", "region_group", "n_cells",
       "source_of_metadata"]].to_csv(args.out_libraries, sep="\t", index=False)
    if args.classmap_in:
        G = pd.read_csv(args.classmap_in, sep="\t", keep_default_na=False, dtype=str)
        G.to_csv(args.out_classmap, sep="\t", index=False)
        report["classmap"] = f"copied from {args.classmap_in}"
        finish(L, report, args)
        return
    G = pd.concat(groups).groupby(["group", "mmc_class"]).n_cells.sum().reset_index()
    G["broad_class"] = ""
    G.loc[G.mmc_class == "Neuronal: Glutamatergic", "broad_class"] = "excitatory_neuron"
    G.loc[G.mmc_class == "Neuronal: GABAergic", "broad_class"] = "inhibitory_neuron"
    nn = G.mmc_class.str.startswith("Non-neuronal")
    G.loc[nn, "broad_class"] = G.loc[nn, "group"].map(NONNEURONAL).fillna("outside_vocabulary")
    G["basis"] = "F6 provisional rule (mmc_class for neurons; subclass name for non-neurons)"
    if args.vocab:
        V = pd.read_csv(args.vocab, sep="\t", keep_default_na=False, dtype=str)
        V = V[(V.column.isin(["cus_mmc_subclass", "mmc_subclass"]))]
        vm = dict(zip(V.value, V.broad_class))
        has = G.group.isin(vm)
        changed = G[has & (G.group.map(vm) != G.broad_class)]
        report["vocab_changes"] = changed[["group", "broad_class"]].assign(f1=changed.group.map(vm)).to_dict("records")
        G.loc[has, "broad_class"] = G.loc[has, "group"].map(vm)
        G.loc[has, "basis"] = "F1 harvest/vocab_to_class.tsv"
    # one class per group: a subclass seen under two mmc_class values is an error
    assert G.group.is_unique, G[G.group.duplicated(keep=False)]
    G[["group", "mmc_class", "broad_class", "n_cells", "basis"]].to_csv(args.out_classmap, sep="\t", index=False)
    finish(L, report, args)


def finish(L, report, args):
    report["n_libraries"] = int(len(L))
    report["libraries_by_study_fraction_chem_region"] = (
        L.groupby(["study", "fraction", "chem_family", "region_group"]).size().rename("n").reset_index().to_dict("records"))
    print(json.dumps(report, indent=1, default=str))
    json.dump(report, open(args.out_libraries.replace(".tsv", "_report.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
