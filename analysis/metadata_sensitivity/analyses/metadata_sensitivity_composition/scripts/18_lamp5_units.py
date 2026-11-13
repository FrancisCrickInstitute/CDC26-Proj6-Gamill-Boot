"""B3 Addendum B, step 18 (run locally): units for the Lamp5 test (rules fixed in the log at 14:30Z).
Inputs (local copies): work/obs/{cus,fab,cla}_all.tsv.gz, tables/donor_crosswalk.tsv, tables/label_to_class.tsv,
  work/b1/donor_flags.tsv, work/b1/library_flags.tsv, work/qc/custom_TIER1n2_thresholds_per_sample.csv
Analyses: full (donor), inter (donor x chemistry or region flag), g63lib (GSE263468 donor x region x chemistry),
  full_withsorted (custom clusters only, GSE263468's sorted libraries kept: B1's basis, added 15:05Z).
Output: work/lamp5_units.tsv.gz (one row per unit: source, analysis, flag, level, unit_id, donor_id, study, condition,
  region, chemistry, lamp5, pvalb, sst, vip, other, gaba, glut, covariates), tables/lamp5_label_map.tsv
"""
import sys

import numpy as np
import pandas as pd

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SUB = ["lamp5", "pvalb", "sst", "vip", "other"]
MIN_GABA = 50


def subtype_custom(ct):
    return {"Lamp5": "lamp5", "Pvalb": "pvalb", "Sst": "sst", "Vip": "vip", "Chandelier": "other"}.get(ct)


def subtype_mmc(sc):
    return {"Lamp5": "lamp5", "Lamp5 Lhx6": "lamp5", "Pvalb": "pvalb", "Sst": "sst", "Sst Chodl": "sst", "Vip": "vip",
            "Chandelier": "other", "Sncg": "other", "Pax6": "other"}.get(sc)


def subtype_name(s):
    u = s.upper()
    for k in ("LAMP5", "PVALB", "SST", "VIP"):
        if k in u:
            return k.lower()
    return "other"


def main():
    lf = pd.read_csv(f"{OUT}/work/b1/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
    don = pd.read_csv(f"{OUT}/work/b1/donor_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
    cw = pd.read_csv(f"{OUT}/tables/donor_crosswalk.tsv", sep="\t", dtype=str, keep_default_na=False)
    cw = cw.sort_values("n", key=lambda s: s.astype(int), ascending=False).drop_duplicates(["source", "study", "own_donor"])
    l2c = pd.read_csv(f"{OUT}/tables/label_to_class.tsv", sep="\t", dtype=str, keep_default_na=False)
    qc = pd.read_csv(f"{OUT}/work/qc/custom_TIER1n2_thresholds_per_sample.csv")
    cells = []
    # custom (clusters) and custom (MapMyCells per cell)
    u = pd.read_csv(f"{OUT}/work/obs/cus_all.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                    usecols=["study", "sample_id", "donor_id", "cell_type", "mmc_class", "mmc_subclass"])
    cmap = l2c[l2c.source == "cus_all"].set_index("value")["b3_class"]
    u["cls"] = u.cell_type.map(cmap)
    a = u.assign(source="cus_all", sub=np.where(u.cls == "GABAergic interneuron", u.cell_type.map(subtype_custom), None))
    cells.append(a[["source", "study", "sample_id", "donor_id", "cls", "sub"]])
    b = u.copy()
    b["cls"] = np.where(b.mmc_class == "Neuronal: GABAergic", "GABAergic interneuron",
                        np.where(b.mmc_class == "Neuronal: Glutamatergic", "glutamatergic neuron", "non-neuronal"))
    b["sub"] = np.where(b.cls == "GABAergic interneuron", b.mmc_subclass.map(subtype_mmc), None)
    b["source"] = "cus_all_mmc"
    cells.append(b[["source", "study", "sample_id", "donor_id", "cls", "sub"]])
    # fable5.1
    f = pd.read_csv(f"{OUT}/work/obs/fab_all.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                    usecols=["study", "sample_id", "donor_id", "cell_type_coarse", "cell_type_fine"])
    fmap = l2c[l2c.source == "fab_all"].set_index("value")["b3_class"]
    f["cls"] = f.cell_type_coarse.map(fmap)
    f["sub"] = np.where(f.cls == "GABAergic interneuron",
                        f.cell_type_fine.map({"Lamp5": "lamp5", "Pvalb": "pvalb", "Sst": "sst", "Vip": "vip"}).fillna("other"), None)
    c2 = cw[cw.source == "fab_all"].set_index(["study", "own_donor"])["ref_donor"]
    f["donor_id"] = [c2.get((s, d), "") for s, d in zip(f.study, f.donor_id)]
    f["source"] = "fab_all"
    cells.append(f[["source", "study", "sample_id", "donor_id", "cls", "sub"]])
    # ClawBio
    c = pd.read_csv(f"{OUT}/work/obs/cla_all.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                    usecols=["source_study", "sample", "donor", "major_celltype", "fine_celltype", "keep_final"])
    c = c[c.keep_final.str.lower() != "false"]
    kmap = l2c[l2c.source == "cla_all"].set_index("value")["b3_class"]
    c["cls"] = c.major_celltype.map(kmap)
    c["sub"] = np.where(c.cls == "GABAergic interneuron", c.fine_celltype.map(subtype_name), None)
    c["study"] = c.source_study
    c["sample_id"] = c.source_study + "_" + c["sample"]
    c3 = cw[cw.source == "cla_all"].set_index(["study", "own_donor"])["ref_donor"]
    c["donor_id"] = [c3.get((s, d), "") for s, d in zip(c.study, c.donor)]
    c["source"] = "cla_all"
    cells.append(c[["source", "study", "sample_id", "donor_id", "cls", "sub"]])
    x = pd.concat(cells, ignore_index=True)
    assert (x.donor_id != "").all(), "unmapped donors"
    # label map record
    lm = x[x.cls == "GABAergic interneuron"].groupby(["source", "sub"]).size().rename("n_nuclei").reset_index()
    lm.to_csv(f"{OUT}/tables/lamp5_label_map.tsv", sep="\t", index=False)
    # primary data: AD/control donors, unsorted libraries (library flags where the sample is known, else the donor's)
    x["condition"] = x.donor_id.map(don["condition"])
    x = x[x.condition.isin(["AD", "Control"])]
    known = x.sample_id.isin(lf.index)
    x["sort_flag"] = np.where(known, x.sample_id.map(lf["sort_flag"]), x.donor_id.map(don["sort_flag"]))
    x["region"] = np.where(known, x.sample_id.map(lf["region"]), "")
    x["region_flag"] = np.where(known, x.sample_id.map(lf["region_flag"]), x.donor_id.map(don["region_flag"]))
    x["chemistry"] = np.where(known, x.sample_id.map(lf["chemistry"]), "")
    x["chemistry_flag"] = np.where(known, x.sample_id.map(lf["chemistry_flag"]), x.donor_id.map(don["chemistry_flag"]))
    # B1's basis, for reconciliation (custom clusters only): GSE263468's sorted libraries kept (15:05Z log entry)
    xs = x[(x.source == "cus_all") & (x.study != "GSE327289")].copy()
    x = x[(x.sort_flag == "unsorted") & (x.study != "GSE327289")]
    assert not x.region_flag.str.startswith("mixed").any()
    x["sub"] = x["sub"].fillna("")
    x["k"] = np.where(x.cls == "GABAergic interneuron", x["sub"], np.where(x.cls == "glutamatergic neuron", "glut", "nonneuronal"))

    def agg(g, keys):
        t = g.groupby(keys + ["k"]).size().unstack("k", fill_value=0)
        for k in SUB + ["glut", "nonneuronal"]:
            if k not in t.columns:
                t[k] = 0
        t["gaba"] = t[SUB].sum(axis=1)
        t["n_classed"] = t[SUB + ["glut", "nonneuronal"]].sum(axis=1)
        return t.reset_index()

    # donor covariates
    q = qc.rename(columns={"sample": "sample_id"})
    rows = []
    for src, g in x.groupby("source"):
        full = agg(g, ["study", "donor_id", "condition"])
        full["analysis"], full["flag"], full["level"] = "full", "none", "all"
        rows.append(full)
        for fl, col in [("chemistry", "chemistry_flag"), ("region", "region_flag")]:
            t = agg(g, ["study", "donor_id", "condition", col]).rename(columns={col: "level"})
            t["analysis"], t["flag"] = "inter", fl
            rows.append(t)
        gl = agg(g[g.study == "GSE263468"], ["study", "donor_id", "condition", "region", "chemistry"])
        gl["analysis"], gl["flag"], gl["level"] = "g63lib", "none", "all"
        rows.append(gl)
        for r in rows[-4:]:
            r.insert(0, "source", src)
    xs["sub"] = xs["sub"].fillna("")
    xs["k"] = np.where(xs.cls == "GABAergic interneuron", xs["sub"], np.where(xs.cls == "glutamatergic neuron", "glut", "nonneuronal"))
    ws = agg(xs, ["study", "donor_id", "condition"])
    ws["analysis"], ws["flag"], ws["level"] = "full_withsorted", "none", "all"
    ws.insert(0, "source", "cus_all")
    rows.append(ws)
    U = pd.concat(rows, ignore_index=True)
    U = U[U.gaba >= MIN_GABA].copy()
    U["unit_id"] = U.donor_id + np.where(U.analysis == "full", "", "|" + U.level.astype(str) + U.get("region", "").fillna("") + U.get("chemistry", "").fillna(""))
    for k in ["sex_flag", "apoe4_flag", "age", "pmi_h"]:
        U[k] = U.donor_id.map(don[k])
    # donor library quality: nuclei-weighted mean of the per-library pre-QC median genes and counts (unsorted libraries)
    lib = x.groupby(["donor_id", "sample_id"]).size().rename("n").reset_index().merge(q[["sample_id", "median_genes", "median_counts", "median_pct_mt"]], on="sample_id", how="left")
    lib = lib.dropna(subset=["median_genes"])
    w = lib.groupby("donor_id").apply(lambda d: pd.Series({k: np.average(d[k], weights=d.n) for k in ["median_genes", "median_counts", "median_pct_mt"]}))
    for k in ["median_genes", "median_counts", "median_pct_mt"]:
        U[k] = U.donor_id.map(w[k])
    U.to_csv(f"{OUT}/work/lamp5_units.tsv.gz", sep="\t", index=False, compression="gzip")
    print(U.groupby(["source", "analysis"]).size().to_string())
    print(U[U.analysis == "full"].groupby(["source", "study", "condition"]).size().unstack(fill_value=0).to_string())
    print(lm.to_string())


if __name__ == "__main__":
    main()
