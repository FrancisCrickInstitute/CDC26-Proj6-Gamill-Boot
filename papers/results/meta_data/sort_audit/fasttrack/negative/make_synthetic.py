"""Synthetic tables in the fast-track formats, with known truth, for testing F3's code.

Writes cells.tsv.gz (brief section 3 format), vocab_to_class.tsv, f2_labels.tsv.gz (F2's format) and
evidence.tsv.gz (assumed F7 format: cell_key, n_counts, n_genes, pct_mito, doublet_score,
mf_<class> for each broad class). truth.json records the generating parameters.
"""

from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

BROAD = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte",
         "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid", "endothelial",
         "mural", "fibroblast", "ependymal"]
SORTED_MIX = {"excitatory_neuron": 0.78, "inhibitory_neuron": 0.21, "astrocyte": 0.004,
              "oligodendrocyte": 0.0035, "microglia": 0.001, "oligodendrocyte_precursor": 0.0006,
              "endothelial": 0.0001}
UNSORTED_MIX = {"excitatory_neuron": 0.48, "inhibitory_neuron": 0.15, "astrocyte": 0.083,
                "oligodendrocyte": 0.216, "microglia": 0.03, "oligodendrocyte_precursor": 0.034,
                "endothelial": 0.004, "mural": 0.001, "fibroblast": 0.001, "lymphoid": 0.0002}
VASC_MIX = {"endothelial": 0.29, "other_myeloid": 0.19, "lymphoid": 0.19, "mural": 0.16,
            "fibroblast": 0.10, "astrocyte": 0.02, "microglia": 0.02, "excitatory_neuron": 0.002}


def mix(rng, p: dict, n: int) -> np.ndarray:
    k = list(p)
    w = np.array([p[x] for x in k], dtype=float)
    return rng.choice(k, size=n, p=w / w.sum())


def relabel(rng, true: np.ndarray, err: float, pool=("astrocyte", "oligodendrocyte", "microglia")) -> np.ndarray:
    """Each cell keeps its class with probability 1-err, else becomes a random class from pool."""
    out = true.copy()
    flip = rng.random(true.size) < err
    out[flip] = rng.choice(list(pool), size=int(flip.sum()))
    return out


SUP: dict = {}


def main() -> None:
    global SUP
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--scale", type=float, default=0.1, help="fraction of the real cell numbers")
    ap.add_argument("--a13", default=None, help="add raw labels from A13 tables")
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    os.makedirs(a.outdir, exist_ok=True)
    rows = []
    chems = [("10x_v3", "10x"), ("10x_v2", "10x"), ("dropseq", "dropseq")]
    regions = [("BA9", "frontal"), ("BA7", "parietal"), ("BA17", "occipital")]
    bad_donor = "D07"  # a failed sort: 8% oligodendrocytes in its sorted libraries
    for i in range(46):
        donor = f"D{i:02d}"
        chem, fam = chems[i % 3]
        has_unsorted = i < 41
        for j in range(1 + i % 3):
            region, rg = regions[j % 3]
            for frac in (["neun_sorted", "unsorted"] if has_unsorted else ["neun_sorted"]):
                n = int(rng.integers(300, 6000) * a.scale) + 20
                lib = f"{'D' if fam == 'dropseq' else 'C'}{i:02d}{j}{frac[0]}"
                p = dict(SORTED_MIX if frac == "neun_sorted" else UNSORTED_MIX)
                if frac == "neun_sorted" and donor == bad_donor:
                    p["oligodendrocyte"] = 0.08
                true = mix(rng, p, n)
                depth = 300 if fam == "dropseq" else 2500
                glia = ~np.isin(true, BROAD[:2])
                n_counts = rng.lognormal(np.log(depth * np.where(glia, 0.6, 1.0)), 0.5).round() + 50
                n_genes = np.minimum(n_counts, (n_counts ** 0.85)).round()
                rows.append(pd.DataFrame({
                    "cell_key": [f"GSE263468:{lib}_{c:05d}" for c in range(n)],
                    "study": "GSE263468", "library": lib, "donor": donor, "region": region,
                    "region_group": rg, "chemistry": chem, "chemistry_family": fam, "fraction": frac,
                    "pathology_group": "low", "n_counts": n_counts, "n_genes": n_genes,
                    "pct_mito": rng.uniform(0, 3, n).round(3), "true": true}))
    # second reference study (unsorted) and GSE327289
    for i in range(15):
        n = int(4000 * a.scale)
        true = mix(rng, UNSORTED_MIX, n)
        rows.append(pd.DataFrame({"cell_key": [f"GSE243292:L{i}_{c}" for c in range(n)], "study": "GSE243292",
                                  "library": f"L{i}", "donor": f"P{i}", "region": "BA9", "region_group": "frontal",
                                  "chemistry": "10x_v3", "chemistry_family": "10x", "fraction": "unsorted",
                                  "pathology_group": "", "n_counts": rng.lognormal(8, 0.5, n).round(),
                                  "n_genes": rng.lognormal(7, 0.4, n).round(), "pct_mito": rng.uniform(0, 3, n),
                                  "true": true}))
    for i in range(71):
        n = int(rng.integers(150, 900) * a.scale * 3) + 10
        true = mix(rng, VASC_MIX, n)
        rows.append(pd.DataFrame({"cell_key": [f"GSE327289:V{i}_{c}" for c in range(n)], "study": "GSE327289",
                                  "library": f"V{i}", "donor": f"V{i}", "region": "BA20", "region_group": "temporal",
                                  "chemistry": "10x_v3", "chemistry_family": "10x", "fraction": "depletion_sorted",
                                  "pathology_group": "", "n_counts": rng.lognormal(8, 0.5, n).round(),
                                  "n_genes": rng.lognormal(7.2, 0.3, n).round(), "pct_mito": np.nan,
                                  "true": true}))
    df = pd.concat(rows, ignore_index=True)
    n = len(df)
    true = df["true"].to_numpy()
    tier1 = df["study"].isin(["GSE263468", "GSE243292"]).to_numpy()
    # labellings
    df["author_label"] = true
    df["author_class"] = np.where(df["study"] == "GSE327289", relabel(rng, true, 0.0), relabel(rng, true, 0.001))
    df.loc[df["study"] == "GSE327289", "author_class"] = np.where(
        rng.random((df["study"] == "GSE327289").sum()) < 0.06, "outside_vocabulary",
        df.loc[df["study"] == "GSE327289", "author_class"])
    cus_in = rng.random(n) < 0.91
    df["cus_in_final"] = np.where(cus_in, "true", "false")
    mmc = relabel(rng, true, 0.004)
    mmc = np.where(np.isin(mmc, ["other_myeloid"]), "microglia", mmc)  # SEA-AD lumps PVM with microglia
    mmc = np.where(np.isin(mmc, ["lymphoid", "mural"]), "outside_vocabulary", mmc)
    df["cus_mmc_broad"] = np.where(cus_in, mmc, "")
    df["cus_mmc_subclass"] = df["cus_mmc_broad"]
    df["cus_mmc_subclass_prob"] = np.where(cus_in, rng.uniform(0.5, 1, n).round(3), "")
    df["cus_class"] = np.where(cus_in, relabel(rng, true, 0.001), "")
    fab_in = rng.random(n) < 0.93
    df["fab_in_final"] = np.where(fab_in, "true", "false")
    df["fab_class"] = np.where(fab_in, relabel(rng, true, 0.002), "")
    cla_in = rng.random(n) < 0.92
    df["cla_in_final"] = np.where(cla_in, "true", "false")
    df["cla_class"] = np.where(cla_in, relabel(rng, true, 0.002), "")
    for t, inn in (("cus", cus_in), ("fab", fab_in), ("cla", cla_in)):
        mtg = relabel(rng, true, 0.003)
        mtg = np.where(mtg == "mural", "fibroblast", np.where(mtg == "lymphoid", "microglia", mtg))
        df[f"{t}_ct_mtg_class"] = np.where(inn, mtg, "")
        df[f"{t}_ct_pfc_class"] = np.where(inn, relabel(rng, true, 0.003), "")
    az = relabel(rng, true, 0.006)
    conf = np.clip(rng.beta(np.where(df["chemistry_family"] == "dropseq", 2.5, 12), 1.0), 0, 1).round(4)
    unpl = rng.random(n) < 0.01
    df["az_final"] = np.where(tier1, az, "")
    df["az_class"] = np.where(tier1, np.where(rng.random(n) < 0.02, "outside_vocabulary", az), "")
    df["az_confidence"] = np.where(tier1, conf.astype(str), "")
    df["az_unplaced"] = np.where(tier1, np.where(unpl, "true", "false"), "")
    for c in ["author_label_major", "cus_cell_class", "cus_cell_type", "cus_mmc_class", "cus_mmc_supertype",
              "cus_mmc_supertype_prob", "fab_coarse", "fab_type", "fab_fine", "fab_cl_id", "cla_major",
              "cla_fine", "az_path"]:
        df[c] = ""
    if a.a13:
        # raw labels from A13's tables, one example per class, so the C8 readers can be tested
        rd = lambda s: pd.read_csv(os.path.join(a.a13, s, "label_to_class.tsv"), sep="\t", dtype=str,  # noqa: E731
                                   keep_default_na=False)
        az_t, se_t, tm_t = rd("panhuman_azimuth"), rd("seaad_mtg"), rd("team_labels")
        azp = {c: az_t[az_t.broad_class == c].path.iloc[0] for c in BROAD if (az_t.broad_class == c).any()}
        azp["outside_vocabulary"] = "Epithelial cell"
        sup = {c: se_t[(se_t.level == "level_3") & (se_t.broad_class == c)].label.iloc[0] for c in BROAD
               if ((se_t.level == "level_3") & (se_t.broad_class == c)).any()}
        cty = {c: tm_t[(tm_t.classifier == "team_custom") & (tm_t.column == "cell_type") & (tm_t.broad_class == c)].label.iloc[0]
               for c in BROAD if ((tm_t.classifier == "team_custom") & (tm_t.column == "cell_type") & (tm_t.broad_class == c)).any()}
        fty = {c: tm_t[(tm_t.classifier == "team_fable5.1") & (tm_t.column == "cell_type") & (tm_t.broad_class == c)].label.iloc[0]
               for c in BROAD if ((tm_t.classifier == "team_fable5.1") & (tm_t.column == "cell_type") & (tm_t.broad_class == c)).any()}
        gen = rng.random(n) < 0.01  # unspecified neurons
        df["az_path"] = np.where(df["az_final"] != "", [azp.get(c, "Epithelial cell") for c in df["az_class"]], "")
        df.loc[gen & (df["az_final"] != "").to_numpy() & np.isin(true, BROAD[:2]), "az_path"] = \
            "Neuron|Neuron of brain|Miscellaneous neuron"
        df["cus_mmc_supertype"] = [sup.get(c, "") for c in df["cus_mmc_broad"]]
        df["cus_cell_type"] = [cty.get(c, "") for c in df["cus_class"]]
        df.loc[gen & cus_in & np.isin(true, BROAD[:2]), "cus_cell_type"] = "Neuron, unresolved (study-specific)"
        df["cus_cell_state"] = ""
        df["fab_type"] = [fty.get(c, "") for c in df["fab_class"]]
        for t in ("cus", "fab", "cla"):
            df[f"{t}_ct_mtg"] = [sup.get(c, "") for c in df[f"{t}_ct_mtg_class"]]
    SUP = sup if a.a13 else {}
    out = df.drop(columns=["true"])
    out.to_csv(os.path.join(a.outdir, "cells.tsv.gz"), sep="\t", index=False)
    # vocabulary
    vrows = [{"source": "custom", "column": "mmc_subclass", "value": c, "n_cells": 1, "broad_class": c,
              "basis": "synthetic"} for c in BROAD if c not in ("other_myeloid", "lymphoid", "mural", "ependymal")]
    vrows += [{"source": "azimuth", "column": "level path -> az_class", "value": c, "n_cells": 1, "broad_class": c,
               "basis": "synthetic"} for c in BROAD]
    vrows += [{"source": "fable", "column": "cell_type", "value": c, "n_cells": 1, "broad_class": c,
               "basis": "synthetic"} for c in BROAD]
    vrows += [{"source": "custom", "column": "cell_type", "value": c, "n_cells": 1, "broad_class": c,
               "basis": "synthetic"} for c in BROAD]
    vrows += [{"source": "authors", "column": "GSE263468:Major_celltypes", "value": c, "n_cells": 1,
               "broad_class": c, "basis": "synthetic"} for c in BROAD]
    vrows += [{"source": "clawbio", "column": "major_celltype", "value": "x", "n_cells": 1,
               "broad_class": "astrocyte", "basis": "synthetic"}]
    pd.DataFrame(vrows).to_csv(os.path.join(a.outdir, "vocab_to_class.tsv"), sep="\t", index=False)
    # F2 labels
    s = df["study"] == "GSE263468"
    f2 = relabel(rng, true[s.to_numpy()], 0.004)
    f2 = np.where(np.isin(f2, ["lymphoid", "mural", "other_myeloid"]), "outside_vocabulary", f2)
    pd.DataFrame({"cell_key": df.loc[s, "cell_key"], "mmc_class": "", "mmc_subclass": f2,
                  "mmc_supertype": [SUP.get(c, "") for c in f2],
                  "mmc_subclass_prob": 0.9, "mmc_broad": f2}).to_csv(
        os.path.join(a.outdir, "f2_labels.tsv.gz"), sep="\t", index=False)
    # evidence (assumed F7 format)
    ev = pd.DataFrame({"cell_key": df["cell_key"], "n_counts": df["n_counts"], "n_genes": df["n_genes"],
                       "pct_mito": df["pct_mito"], "doublet_score": rng.beta(1, 12, n).round(4)})
    for c in BROAD:
        own = true == c
        base = rng.beta(1, 60, n)
        if c in ("excitatory_neuron", "inhibitory_neuron"):
            base = base + 0.01  # ambient neuronal RNA in every nucleus
        ev[f"mf_{c}"] = np.where(own, rng.beta(6, 40, n), base).round(5)
    ev.to_csv(os.path.join(a.outdir, "evidence.tsv.gz"), sep="\t", index=False)
    truth = {"sorted_mix": SORTED_MIX, "unsorted_mix": UNSORTED_MIX, "bad_donor": bad_donor,
             "bad_donor_oligo": 0.08, "n_rows": int(n),
             "true_sorted_offtarget_share": float(np.mean(~np.isin(true[(df["fraction"] == "neun_sorted").to_numpy()],
                                                                    BROAD[:2])))}
    with open(os.path.join(a.outdir, "truth.json"), "w") as fh:
        json.dump(truth, fh, indent=1)
    print(json.dumps(truth, indent=1))


if __name__ == "__main__":
    main()
