#!/usr/bin/env python3
"""Synthetic harvested table in F1's format (fast-track plan, section 3), for testing F4's code.

Three studies:
- SYN263468: NeuN-sorted and unsorted fractions, 10x and Drop-seq, every source, F2 labels too.
- SYN243292: authors use only seven major classes (vascular, myeloid and lymphoid cells folded into
  endothelial and microglia; ependymal into astrocyte), some author labels empty.
- SYN138852: six libraries, each its own unit (pooled donors), no Azimuth, no clawbio.
Each source copies the true class, swaps a donor-dependent share of cells to a confusion partner,
drops a share at "QC" and puts a share outside the vocabulary.

    python make_synthetic.py --out DIR [--seed 1] [--scale 1.0]
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
           "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal"]
PREV_UNSORTED = [0.40, 0.14, 0.10, 0.20, 0.06, 0.05, 0.006, 0.003, 0.02, 0.01, 0.008, 0.0006]
PREV_NEUN = [0.72, 0.25, 0.008, 0.008, 0.004, 0.004, 0.0, 0.0, 0.003, 0.002, 0.001, 0.0]
PARTNER = {"excitatory_neuron": "inhibitory_neuron", "inhibitory_neuron": "excitatory_neuron",
           "astrocyte": "oligodendrocyte", "oligodendrocyte": "oligodendrocyte_precursor",
           "oligodendrocyte_precursor": "oligodendrocyte", "microglia": "other_myeloid",
           "other_myeloid": "microglia", "lymphoid": "microglia", "endothelial": "mural", "mural": "fibroblast",
           "fibroblast": "mural", "ependymal": "astrocyte"}
AUTHOR_COARSE = {"other_myeloid": "microglia", "lymphoid": "microglia", "mural": "endothelial",
                 "fibroblast": "endothelial", "ependymal": "astrocyte"}
SHORT = {"excitatory_neuron": "Ex", "inhibitory_neuron": "In", "astrocyte": "Ast", "oligodendrocyte": "Oli",
         "oligodendrocyte_precursor": "Opc", "microglia": "Mic", "other_myeloid": "PVM", "lymphoid": "T",
         "endothelial": "Endo", "mural": "Peri", "fibroblast": "VLMC", "ependymal": "Epen"}


def noisy(truth: np.ndarray, donor: np.ndarray, rng, err: float, drop: float, outside: float):
    """(class or '', present) for one source: donor-varying swap rate around err."""
    n = truth.size
    donors = np.unique(donor)
    rate = dict(zip(donors, rng.beta(err * 40 + 1e-9, (1 - err) * 40, size=donors.size))) if err > 0 else {}
    r = np.array([rate.get(d, 0.0) for d in donor])
    swap = rng.random(n) < r
    out = truth.astype(object).copy()
    out[swap] = [PARTNER[t] for t in truth[swap]]
    out[rng.random(n) < outside] = "outside_vocabulary"
    present = rng.random(n) >= drop
    out[~present] = ""
    return out, present


def study_frame(name: str, n_donors: int, cells_per_donor: int, rng, *, fractions, families, pooled=False):
    rows = []
    for d in range(n_donors):
        size = max(50, int(rng.lognormal(np.log(cells_per_donor), 0.5)))
        for frac in fractions:
            for fam in families:
                lib = f"{name[-3:]}L{d:02d}{frac[0]}{fam[0]}"
                k = size // (len(fractions) * len(families))
                prev = np.array(PREV_NEUN if frac == "neun_sorted" else PREV_UNSORTED)
                truth = rng.choice(CLASSES, size=k, p=prev / prev.sum())
                donor = lib if pooled else f"{name}_D{d:02d}"
                rows.append(pd.DataFrame({
                    "cell_key": [f"{name}:{lib}-{i:06d}" for i in range(k)], "study": name, "library": lib,
                    "donor": donor, "region": "BA9", "region_group": "frontal",
                    "chemistry": "10x v3" if fam == "10x" else "Drop-seq", "chemistry_family": fam,
                    "fraction": frac, "pathology_group": rng.choice(["low", "intermediate", "high"]),
                    "_truth": truth}))
    return pd.concat(rows, ignore_index=True)


def make(seed: int = 1, scale: float = 1.0):
    rng = np.random.default_rng(seed)
    a = study_frame("SYN263468", 12, int(1200 * scale), rng, fractions=["neun_sorted", "unsorted"],
                    families=["10x", "dropseq"])
    b = study_frame("SYN243292", 8, int(1500 * scale), rng, fractions=["unsorted"], families=["10x"])
    c = study_frame("SYN138852", 6, int(900 * scale), rng, fractions=["unsorted"], families=["10x"], pooled=True)
    df = pd.concat([a, b, c], ignore_index=True)
    truth = df["_truth"].to_numpy()
    donor = df["donor"].to_numpy()
    n = len(df)
    df["n_counts"] = rng.integers(500, 20000, n).astype(str)
    df["n_genes"] = rng.integers(300, 6000, n).astype(str)
    df["pct_mito"] = np.round(rng.random(n) * 5, 3).astype(str)

    # Authors: SYN243292 uses seven major classes; a few empty labels; QC label outside the vocabulary.
    auth, _ = noisy(truth, donor, rng, 0.0, 0.0, 0.004)
    coarse = (df["study"] == "SYN243292").to_numpy()
    auth[coarse] = [AUTHOR_COARSE.get(x, x) for x in auth[coarse]]
    empty = coarse & (rng.random(n) < 0.01)
    auth[empty] = ""
    # SYN243292 also holds cells the authors' own object does not (deposit before the authors' QC).
    not_in_object = coarse & (rng.random(n) < 0.05)
    auth[not_in_object] = ""
    df["author_in_object"] = np.where(not_in_object, "false", "true")
    df["author_cluster"] = ""
    df["author_class"] = auth
    df["author_label"] = [SHORT.get(x, "LowQ" if x == "outside_vocabulary" else "") for x in auth]
    df["author_label_major"] = df["author_label"]

    def team(prefix, err, drop, outside, studies):
        cls, present = noisy(truth, donor, rng, err, drop, outside)
        inside = df["study"].isin(studies).to_numpy()
        present &= inside
        cls[~present] = ""
        return cls, present

    cus, cus_in = team("cus", 0.03, 0.07, 0.03, ["SYN263468", "SYN243292", "SYN138852"])
    df["cus_in_final"] = np.where(cus_in, "true", "false")
    df["cus_class"] = cus
    df["cus_cell_class"] = df["cus_cell_type"] = [x if x else "" for x in cus]
    mmc, _ = noisy(truth, donor, rng, 0.06, 0.0, 0.01)
    mmc[~cus_in] = ""
    df["cus_mmc_broad"] = mmc
    df["cus_mmc_class"] = df["cus_mmc_subclass"] = df["cus_mmc_supertype"] = mmc
    df["cus_mmc_subclass_prob"] = df["cus_mmc_supertype_prob"] = np.where(cus_in, "0.9", "")

    fab, fab_in = team("fab", 0.02, 0.10, 0.0, ["SYN263468", "SYN243292", "SYN138852"])
    df["fab_in_final"] = np.where(fab_in, "true", "false")
    df["fab_class"] = fab
    df["fab_coarse"] = df["fab_type"] = df["fab_fine"] = fab
    df["fab_cl_id"] = ""

    cla, cla_in = team("cla", 0.025, 0.08, 0.0, ["SYN263468", "SYN243292"])
    df["cla_in_final"] = np.where(cla_in, "true", "false")
    df["cla_class"] = cla
    df["cla_major"] = df["cla_fine"] = cla

    az, _ = noisy(truth, donor, rng, 0.05, 0.0, 0.0)
    tier1 = df["study"].isin(["SYN263468", "SYN243292"]).to_numpy()
    unplaced = tier1 & (rng.random(n) < 0.02)
    az[~tier1] = ""
    df["az_final"] = np.where(tier1, [f"AZ_{x}" for x in az], "")
    df["az_path"] = df["az_final"]
    df["az_confidence"] = np.where(tier1, "0.9", "")
    df["az_unplaced"] = np.where(tier1, np.where(unplaced, "true", "false"), "")
    az = az.astype(object)
    az[unplaced] = "outside_vocabulary"
    df["az_class"] = az

    f2 = df.loc[df["study"] == "SYN263468", ["cell_key"]].copy()
    m2, _ = noisy(truth[f2.index.to_numpy()], donor[f2.index.to_numpy()], rng, 0.04, 0.0, 0.0)
    f2["mmc_class"] = f2["mmc_subclass"] = f2["mmc_supertype"] = m2
    f2["mmc_class_prob"] = f2["mmc_subclass_prob"] = f2["mmc_supertype_prob"] = "0.9"
    f2["mmc_broad"] = m2
    return df.drop(columns="_truth"), f2, df["_truth"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--scale", type=float, default=1.0)
    args = p.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    df, f2, _ = make(args.seed, args.scale)
    df.to_csv(out / "cells.tsv.gz", sep="\t", index=False)
    f2.to_csv(out / "f2_labels.tsv.gz", sep="\t", index=False)
    print(len(df), "cells;", len(f2), "F2 cells ->", out)


if __name__ == "__main__":
    main()
