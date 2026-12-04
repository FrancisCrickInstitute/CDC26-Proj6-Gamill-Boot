"""Synthetic cells table in the format of the fast-track plan, section 3, for testing F5's code.

The library, donor, region, chemistry and fraction structure is copied from the custom team's harmonised
sample table (metadata only). Labels are drawn from a known composition with a planted capture per subtype
in the NeuN-sorted fraction, so the estimator's answer is known.

Usage: python make_synthetic.py <sample_metadata_harmonised.csv> <out cells.tsv.gz> <scenario: planted|null> [scale]
"""
import sys

import numpy as np
import pandas as pd

EXC = {"L2/3 IT": 30, "L4 IT": 10, "L5 IT": 8, "L6 IT": 5, "L6 IT Car3": 1.5, "L5 ET": 0.5, "L5/6 NP": 2,
       "L6 CT": 4, "L6b": 2}
INH = {"Lamp5": 3, "Lamp5 Lhx6": 1, "Sncg": 1.5, "Vip": 6, "Pax6": 0.5, "Chandelier": 0.8, "Pvalb": 7,
       "Sst": 5, "Sst Chodl": 0.2}
GLIA = {"Oligodendrocyte": 21, "Astrocyte": 7, "OPC": 3, "Microglia-PVM": 3, "Endothelial": 1, "VLMC": 1}
BROAD = {**{k: "excitatory_neuron" for k in EXC}, **{k: "inhibitory_neuron" for k in INH},
         "Oligodendrocyte": "oligodendrocyte", "Astrocyte": "astrocyte", "OPC": "oligodendrocyte_precursor",
         "Microglia-PVM": "microglia", "Endothelial": "endothelial", "VLMC": "fibroblast"}
CLASS = {"excitatory_neuron": "Neuronal: Glutamatergic", "inhibitory_neuron": "Neuronal: GABAergic"}
PLANTED = {"Vip": 0.3, "Pvalb": 0.45, "L4 IT": 0.7, "Sst Chodl": 0.25}
REGION = {"Frontal cortex": "frontal", "Parietal cortex": "parietal", "Occipital cortex": "occipital",
          "Medial temporal lobe": "entorhinal", "Temporal cortex": "temporal"}


def main():
    meta, out, scenario = sys.argv[1], sys.argv[2], sys.argv[3]
    scale = float(sys.argv[4]) if len(sys.argv) > 4 else 0.25
    rng = np.random.default_rng(1)
    m = pd.read_csv(meta, keep_default_na=False)
    labels = list(EXC) + list(INH) + list(GLIA)
    neur = np.array([l in EXC or l in INH for l in labels])
    base = np.array([EXC.get(l, INH.get(l, 0)) for l in labels], float)
    base[neur] = base[neur] / base[neur].sum() * 64
    base[~neur] = np.array([GLIA[l] for l in labels if l in GLIA], float)
    base = base / base.sum()
    capture = np.ones(len(labels))
    capture[~neur] = 0.01
    if scenario == "planted":
        for k, v in PLANTED.items():
            capture[labels.index(k)] = v
    donor_eff = {d: np.exp(rng.normal(0, 0.2, len(labels))) for d in m["donor_id"].unique()}
    study_eff = {s: np.exp(rng.normal(0, 0.3, len(labels))) for s in m["study"].unique()}
    study_eff["GSE263468"] = np.ones(len(labels))
    rows = []
    for _, r in m.iterrows():
        n = int(round(r["n_cells_loaded"] * scale))
        if n == 0:
            continue
        p = base * donor_eff[r["donor_id"]] * study_eff[r["study"]] * np.exp(rng.normal(0, 0.1, len(labels)))
        frac = r["sort_fraction"]
        if frac.startswith("NeuN+"):
            fr = "neun_sorted"
            p = p * capture
        elif frac.startswith("NeuN-"):
            fr = "depletion_sorted"
            p = p * np.where(neur, 0.01, 1)
        else:
            fr = "unsorted"
        p = p / p.sum()
        lab = rng.choice(len(labels), size=n, p=p)
        dropseq = r["chemistry"] == "dropseq"
        ng = np.exp(rng.normal(np.log(330 if dropseq else 2000), 0.35, n)).astype(int)
        mito = np.abs(rng.normal(1, 2, n))
        prob = np.clip(rng.beta(4 if dropseq else 12, 1.2, n), 0, 1)
        fam = "dropseq" if dropseq else "10x"
        df = pd.DataFrame({
            "cell_key": [f"{r['study']}:{r['sample_id']}_{i}" for i in range(n)],
            "study": r["study"], "library": r["sample_id"], "donor": r["donor_id"], "region": r["region"],
            "region_group": REGION.get(r["region_broad"], ""), "chemistry": r["chemistry"], "chemistry_family": fam,
            "fraction": fr, "pathology_group": r["ad_path_stage"].lower(),
            "n_counts": ng * 2, "n_genes": ng, "pct_mito": mito.round(3),
            "cus_in_final": np.where(rng.random(n) < 0.93, "true", "false"),
        })
        sub = np.array(labels)[lab]
        df["cus_mmc_subclass"] = sub
        df["cus_mmc_broad"] = [BROAD[s] for s in sub]
        df["cus_mmc_class"] = [CLASS.get(BROAD[s], "Non-neuronal and Non-neural") for s in sub]
        df["cus_mmc_supertype"] = [f"{s}_{1 + int(u > 0.6)}" for s, u in zip(sub, rng.random(n))]
        df["cus_mmc_subclass_prob"] = prob.round(3).astype(str)
        df["cus_mmc_supertype_prob"] = (prob * 0.9).round(3).astype(str)
        df.loc[df["cus_in_final"] == "false", ["cus_mmc_subclass", "cus_mmc_broad", "cus_mmc_class",
                                               "cus_mmc_supertype", "cus_mmc_subclass_prob",
                                               "cus_mmc_supertype_prob"]] = ""
        rows.append(df)
    cells = pd.concat(rows, ignore_index=True)
    cells.to_csv(out, sep="\t", index=False)
    # a fake F2 label file for GSE263468 (every cell labelled, same truth)
    g = cells[cells["study"] == "GSE263468"].copy()
    keep = g["cus_mmc_subclass"] != ""
    f2 = pd.DataFrame({"cell_key": g["cell_key"], "mmc_class": g["cus_mmc_class"], "mmc_subclass": g["cus_mmc_subclass"],
                       "mmc_supertype": g["cus_mmc_supertype"], "mmc_class_prob": "",
                       "mmc_subclass_prob": g["cus_mmc_subclass_prob"], "mmc_supertype_prob": g["cus_mmc_supertype_prob"],
                       "mmc_broad": g["cus_mmc_broad"]})[keep.values]
    f2.to_csv(out.replace("cells", "f2labels"), sep="\t", index=False)
    print(f"{len(cells):,} cells; truth log2 relative capture (vs weighted median 0):",
          {k: round(float(np.log2(v)), 2) for k, v in (PLANTED.items() if scenario == 'planted' else [])})


if __name__ == "__main__":
    main()
