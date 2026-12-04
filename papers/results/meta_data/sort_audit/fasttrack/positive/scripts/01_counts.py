"""F5 step 1: per-library count tables from the harvested per-cell table (fast-track plan, section 3).

Inputs : --cells   harvest/cells.tsv.gz (F1)
         --source  cus  -> the custom team's per-cell MapMyCells labels (cus_mmc_*), cells in its final object
                   f2   -> F2's per-cell MapMyCells labels for GSE263468 (--f2-labels mmc_gse263468/labels.tsv.gz)
                   fab  -> fable5.1's curated labels: target set from fab_class, subclass = fab_fine (check only)
                   cla  -> clawbio's curated labels: target set from cla_class, subclass = the first two words of
                           cla_fine ("InN LAMP5 LHX6" kept whole, the SEA-AD Lamp5 Lhx6 analogue), supertype =
                           cla_fine (check only). For fab and cla, labels that say the subtype is unresolved or
                           unassigned are left out of the subtype compositions; they stay in the target-set total.
Output : --out     long table, one row per (qc, library, level, label):
                   qc, study, library, donor, region, region_group, chemistry, chemistry_family, fraction,
                   pathology_group, level, label, n, sum_prob, n_lowprob
         --qc-out  cells kept at each step, per study x fraction x chemistry family

Levels : broad (every labelled cell, the label's broad class: for the positive control),
         class (target-set cells: excitatory_neuron / inhibitory_neuron), subclass, supertype.
QC     : g300 = n_genes >= 300 and mitochondrial share <= 5%; g500 = n_genes >= 500 and the same;
         g300_p50 = g300 and subclass bootstrap probability >= 0.5 (sensitivity). Fixed in RULES.md.
"""
import argparse
import sys

import numpy as np
import pandas as pd

NEURON = ("excitatory_neuron", "inhibitory_neuron")
META = ["study", "library", "donor", "region", "region_group", "chemistry", "chemistry_family", "fraction",
        "pathology_group"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--source", choices=["cus", "f2", "fab", "cla"], required=True)
    ap.add_argument("--f2-labels")
    ap.add_argument("--out", required=True)
    ap.add_argument("--qc-out", required=True)
    ap.add_argument("--a13-table", help="A13's SEA-AD label_to_class.tsv: read the broad class through the "
                                        "supertype (cus and f2 only)")
    a = ap.parse_args()

    if a.source == "cus":
        lab = {"broad": "cus_mmc_broad", "subclass": "cus_mmc_subclass", "supertype": "cus_mmc_supertype",
               "sub_prob": "cus_mmc_subclass_prob", "sup_prob": "cus_mmc_supertype_prob"}
        cols = ["cell_key"] + META + ["n_genes", "pct_mito", "cus_in_final", "cus_mmc_class"] + [v for v in lab.values()]
        df = pd.read_csv(a.cells, sep="\t", usecols=cols, keep_default_na=False, dtype=str)
        print(f"read {len(df):,} cells", flush=True)
        df["has_label"] = (df["cus_in_final"] == "true") & (df[lab["subclass"]] != "")
    elif a.source in ("fab", "cla"):
        pre = a.source
        sub = "fab_fine" if pre == "fab" else "cla_fine"
        cols = ["cell_key"] + META + ["n_genes", "pct_mito", f"{pre}_in_final", f"{pre}_class", sub]
        df = pd.read_csv(a.cells, sep="\t", usecols=cols, keep_default_na=False, dtype=str)
        print(f"read {len(df):,} cells", flush=True)
        df["has_label"] = (df[f"{pre}_in_final"] == "true") & (df[f"{pre}_class"] != "")
        unres = df[sub].str.contains("unresolved|unassigned", case=False)
        fine = df[sub].where(~unres, "")
        if pre == "fab":
            df["t_sub"], df["t_sup"] = fine, ""
        else:
            words = fine.str.split()
            grp = words.str[:2].str.join(" ")
            grp = grp.where(~fine.str.startswith("InN LAMP5 LHX6"), "InN LAMP5 LHX6")
            df["t_sub"], df["t_sup"] = grp.fillna(""), fine
        df["t_p1"], df["t_p2"] = "", ""
        lab = {"broad": f"{pre}_class", "subclass": "t_sub", "supertype": "t_sup", "sub_prob": "t_p1",
               "sup_prob": "t_p2"}
    else:
        lab = {"broad": "mmc_broad", "subclass": "mmc_subclass", "supertype": "mmc_supertype",
               "sub_prob": "mmc_subclass_prob", "sup_prob": "mmc_supertype_prob"}
        cols = ["cell_key"] + META + ["n_genes", "pct_mito"]
        df = pd.read_csv(a.cells, sep="\t", usecols=cols, keep_default_na=False, dtype=str)
        df = df[df["study"] == "GSE263468"].copy()
        f2 = pd.read_csv(a.f2_labels, sep="\t", keep_default_na=False, dtype=str,
                         usecols=["cell_key", "mmc_class"] + list(lab.values()))
        print(f"read {len(df):,} GSE263468 cells and {len(f2):,} F2 labels", flush=True)
        dup = f2["cell_key"].duplicated().sum()
        if dup:
            sys.exit(f"F2 label file has {dup} duplicated cell keys")
        n0 = len(df)
        df = df.merge(f2, on="cell_key", how="left")
        assert len(df) == n0
        for v in list(lab.values()) + ["mmc_class"]:
            df[v] = df[v].fillna("")
        missing = (df[lab["subclass"]] == "").sum()
        print(f"GSE263468 cells without an F2 label: {missing:,}", flush=True)
        df["has_label"] = df[lab["subclass"]] != ""

    if a.a13_table:
        # A13 reader (decisions/label_to_class/STATUS.md): the deepest SEA-AD label that maps to one of the twelve
        # classes wins, i.e. the supertype, then the subclass, then the class.
        t = pd.read_csv(a.a13_table, sep="\t", keep_default_na=False, dtype=str)
        ok = t[~t["broad_class"].isin(["", "outside_vocabulary"])]
        maps = {lv: dict(zip(g["label"], g["broad_class"])) for lv, g in ok.groupby("level")}
        cls = "cus_mmc_class" if a.source == "cus" else "mmc_class"
        new = df[lab["supertype"]].map(maps["level_3"])
        new = new.fillna(df[lab["subclass"]].map(maps["level_2"]))
        new = new.fillna(df[cls].map(maps["level_1"]))
        new = new.where(df["has_label"], "")
        new = new.fillna("outside_vocabulary")
        old = df[lab["broad"]]
        tr = pd.DataFrame({"study": df["study"], "fraction": df["fraction"], "chemistry_family": df["chemistry_family"],
                           "old": old, "new": new})[df["has_label"]]
        tr = tr.groupby(["study", "fraction", "chemistry_family", "old", "new"]).size().rename("n").reset_index()
        tr.to_csv(a.qc_out.replace(".tsv", "_a13_transitions.tsv"), sep="\t", index=False)
        neur = ("excitatory_neuron", "inhibitory_neuron")
        moved = tr[tr["old"].isin(neur) != tr["new"].isin(neur)]["n"].sum()
        same_class = tr[(tr["old"] != tr["new"])]["n"].sum()
        print(f"A13 reading: {same_class:,} labelled cells change broad class; {moved:,} cross the neuron boundary")
        df[lab["broad"]] = new

    ng = pd.to_numeric(df["n_genes"], errors="coerce")
    mito = pd.to_numeric(df["pct_mito"], errors="coerce")
    mito_max = float(np.nanmax(mito.values)) if mito.notna().any() else np.nan
    # pct_mito is a percentage per the plan; if every value is <= 1 it was written as a fraction.
    mito_cap = 0.05 if mito_max <= 1.0 else 5.0
    print(f"pct_mito max {mito_max:.4g}: cap applied {mito_cap} (read as {'fraction' if mito_cap < 1 else 'percent'})")
    print(f"cells with no n_genes: {ng.isna().sum():,}; no pct_mito: {mito.isna().sum():,}")
    mito_ok = mito.fillna(0) <= mito_cap  # a cell with no mitochondrial value is not removed for it
    sub_prob = pd.to_numeric(df[lab["sub_prob"]], errors="coerce")
    sup_prob = pd.to_numeric(df[lab["sup_prob"]], errors="coerce")
    df["sub_prob"] = sub_prob
    df["sup_prob"] = sup_prob
    qcs = {"g300": (ng >= 300) & mito_ok,
           "g500": (ng >= 500) & mito_ok}
    if sub_prob.notna().any():
        qcs["g300_p50"] = (ng >= 300) & mito_ok & (sub_prob >= 0.5)

    # accounting
    acc = []
    grp = META[:1] + ["fraction", "chemistry_family"]
    base = df.groupby(grp).size().rename("deposited")
    acc.append(base)
    acc.append(df[df["has_label"]].groupby(grp).size().rename("labelled"))
    for q, m in qcs.items():
        acc.append(df[df["has_label"] & m].groupby(grp).size().rename(f"labelled_{q}"))
        acc.append(df[df["has_label"] & m & df[lab["broad"]].isin(NEURON)].groupby(grp).size().rename(f"neurons_{q}"))
    pd.concat(acc, axis=1).fillna(0).astype(int).reset_index().to_csv(a.qc_out, sep="\t", index=False)

    out = []
    for q, m in qcs.items():
        d = df[df["has_label"] & m]
        broad = d[lab["broad"]].replace("", "unlabelled")
        levels = {"broad": (d, broad, d["sub_prob"])}
        t = d[broad.isin(NEURON)]
        levels["class"] = (t, t[lab["broad"]], t["sub_prob"])
        levels["subclass"] = (t, t[lab["subclass"]].replace("", "unlabelled"), t["sub_prob"])
        levels["supertype"] = (t, t[lab["supertype"]].replace("", "unlabelled"), t["sup_prob"])
        for lev, (dd, labels, prob) in levels.items():
            x = dd[META].copy()
            x["label"] = labels.values
            x["prob"] = prob.values
            x["low"] = (prob.values < 0.5).astype(int)
            g = x.groupby(META + ["label"], dropna=False).agg(n=("label", "size"), sum_prob=("prob", "sum"),
                                                               n_lowprob=("low", "sum")).reset_index()
            g.insert(0, "level", lev)
            g.insert(0, "qc", q)
            out.append(g)
        print(f"{q}: {len(d):,} labelled cells pass", flush=True)
    res = pd.concat(out, ignore_index=True)
    res = res[["qc", "study", "library", "donor", "region", "region_group", "chemistry", "chemistry_family",
               "fraction", "pathology_group", "level", "label", "n", "sum_prob", "n_lowprob"]]
    res.to_csv(a.out, sep="\t", index=False)
    print(f"wrote {len(res):,} rows to {a.out}")


if __name__ == "__main__":
    main()
