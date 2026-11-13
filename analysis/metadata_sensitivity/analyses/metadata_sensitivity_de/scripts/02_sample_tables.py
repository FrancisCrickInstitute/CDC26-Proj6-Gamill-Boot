"""Tidy group tables for the pseudobulk matrices, keyed to B1's harmonised donors, conditions and flags.

For each pool and grouping, writes pseudobulk/<pool>/pb_groups_<grouping>.tsv: one row per pseudobulk column
(group_id, the object's sample_id, B1's harmonised sample_id and donor_id, study, cell-type label, nuclei, library
size, condition and the metadata flags). For the authors'-label groupings (exc pool) it also writes the counts as
genes x groups tsv.gz, like the class13 per-class files, so that readers without scipy can use them.

Inputs: pseudobulk/<pool>/{groups_*.tsv, sample_metadata.tsv, counts_*.npz, genes.tsv};
B1's tables (analyses/metadata_structure/tables/{donor_flags,library_flags}.tsv, copied to ref/b1/).
Usage: 02_sample_tables.py --pool exc|all [--author-tsv]
"""
import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp


def harmonised_sample_id(pool, study, sample):
    """Object sample_id -> B1's harmonised sample_id (same rule as B1's common.harmonised_sample_id)."""
    if pool == "all":
        return sample
    s = sample.split(":", 1)[1]
    if study == "GSE243292":
        s = "S" + s.replace("sample", "")
    elif study == "GSE284141":
        s = "S%02d" % int(s.lstrip("S"))
    return f"{study}_{s}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pool", choices=["exc", "all"], required=True)
    ap.add_argument("--b1", default="ref/b1")
    ap.add_argument("--author-tsv", action="store_true")
    a = ap.parse_args()
    pb = Path("pseudobulk") / a.pool
    lib = pd.read_csv(Path(a.b1) / "library_flags.tsv", sep="\t", dtype=str).fillna("")
    don = pd.read_csv(Path(a.b1) / "donor_flags.tsv", sep="\t", dtype=str).fillna("")
    sm = pd.read_csv(pb / "sample_metadata.tsv", sep="\t", dtype=str).fillna("")
    sm["sample_id_harmonised"] = [harmonised_sample_id(a.pool, st, s) for st, s in zip(sm["study"], sm["sample_id"])]
    sm = sm.merge(lib[["sample_id", "donor_id", "chemistry_flag", "region_flag", "sort_flag"]].rename(
        columns={"sample_id": "sample_id_harmonised", "donor_id": "donor_id_harmonised"}),
        on="sample_id_harmonised", how="left")
    if sm["donor_id_harmonised"].isna().any():
        raise SystemExit(f"samples without a B1 library row: {sm.loc[sm.donor_id_harmonised.isna(), 'sample_id'].tolist()}")
    agecol = "age_flag_ALL" if a.pool == "all" else "age_flag_excGSE263468"
    pmicol = "pmi_flag_ALL" if a.pool == "all" else "pmi_flag_excGSE263468"
    dcols = ["donor_id", "condition", "control_strict", "diagnosis", "sex_flag", "apoe4_flag", "age", agecol, "pmi_h",
             pmicol, "donor_pooled"]
    sm = sm.merge(don[dcols].rename(columns={"donor_id": "donor_id_harmonised", agecol: "age_flag", pmicol: "pmi_flag",
                                             "diagnosis": "diagnosis_b1"}),
                  on="donor_id_harmonised", how="left", suffixes=("", "_b1"))
    keep = ["sample_id", "sample_id_harmonised", "donor_id_harmonised", "study", "condition", "control_strict",
            "diagnosis_b1", "sex_flag", "apoe4_flag", "age", "age_flag", "pmi_h", "pmi_flag", "chemistry_flag",
            "region_flag", "sort_flag", "donor_pooled"]
    keep = [c for c in keep if c in sm.columns]
    smk = sm[keep].copy()
    if "diagnosis" in sm.columns:
        smk["diagnosis_object"] = sm["diagnosis"]
    genes = pd.read_csv(pb / "genes.tsv", sep="\t", dtype=str).fillna("")
    gid = np.where(genes["symbol"] != "", genes["symbol"], genes["var_index"]) if "symbol" in genes else genes["var_index"]
    for gfile in sorted(pb.glob("groups_*.tsv")):
        g = gfile.stem[len("groups_"):]
        grp = pd.read_csv(gfile, sep="\t", dtype={"sample_id": str, "label": str})
        out = grp.merge(smk, on="sample_id", how="left")
        out = out.rename(columns={"label": "cell_type_label", "donor_id_harmonised": "donor_id"})
        out.to_csv(pb / f"pb_groups_{g}.tsv", sep="\t", index=False)
        print(g, out.shape, out["condition"].value_counts().to_dict())
        if a.author_tsv and g.startswith("author__"):
            M = sp.load_npz(pb / f"counts_{g}.npz").tocsc()  # groups x genes
            keepg = np.asarray(M.sum(0)).ravel() > 0
            df = pd.DataFrame(M[:, keepg].T.toarray(), index=np.asarray(gid)[keepg], columns=grp["group_id"])
            df.index.name = "gene"
            safe = re.sub(r"[^A-Za-z0-9]+", "_", g).strip("_")
            df.to_csv(pb / f"pb_{safe}.tsv.gz", sep="\t", compression="gzip")
            print("  wrote", f"pb_{safe}.tsv.gz", df.shape)


if __name__ == "__main__":
    main()
