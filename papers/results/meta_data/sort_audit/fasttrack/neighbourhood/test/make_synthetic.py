"""Synthetic inputs in the format of the real ones, with planted capture, to test F8's scripts.

Planted (sorted fraction, relative to everything else): Chandelier 0.33; a sub-state of L5 IT ("hidden", a
third of that subclass, its own small expression programme, not a separate label) 0.30; every other neuron 1.0.
Glial classes appear almost only in unsorted libraries, and unsorted neurons carry glial stray RNA.
Usage: python make_synthetic.py <outdir> [--null]   (--null: no planted capture)
"""
import os
import sys

import anndata as ad
import numpy as np
import pandas as pd
import scipy.sparse as sp

rng = np.random.default_rng(1)
out = sys.argv[1]
null = "--null" in sys.argv
os.makedirs(out, exist_ok=True)

neur = {"L2/3 IT": 0.30, "L4 IT": 0.14, "L5 IT": 0.12, "L6 IT": 0.06, "L6 CT": 0.04, "L5/6 NP": 0.03, "L6b": 0.03,
        "Pvalb": 0.08, "Sst": 0.06, "Vip": 0.07, "Lamp5": 0.035, "Sncg": 0.015, "Chandelier": 0.03}
glia = {"Oligodendrocyte": 0.5, "Astrocyte": 0.2, "OPC": 0.08, "Microglia-PVM": 0.07}
broad = {**{k: ("inhibitory_neuron" if k in ("Pvalb", "Sst", "Vip", "Lamp5", "Sncg", "Chandelier")
                else "excitatory_neuron") for k in neur},
         "Oligodendrocyte": "oligodendrocyte", "Astrocyte": "astrocyte", "OPC": "oligodendrocyte_precursor",
         "Microglia-PVM": "microglia"}
capture = {k: 1.0 for k in neur}
if not null:
    capture["Chandelier"] = 0.33
hidden_capture = 0.30 if not null else 1.0

G = 1500
symbols = [f"G{i}" for i in range(G)]
symbols[:13] = [f"MT-X{i}" for i in range(13)]
symbols[13:30] = [f"RPL{i}" for i in range(17)]
symbols[30] = "RBFOX3"
symbols[31] = "XIST"
glial_genes = np.arange(40, 140)  # high in glia
types = list(neur) + list(glia)
base = rng.gamma(0.6, 1.0, size=G)
prof = {}
for i, t in enumerate(types):
    p = base.copy()
    marks = rng.choice(np.arange(140, G), 40, replace=False)
    p[marks] *= rng.uniform(4, 10, size=40)
    if t in glia:
        p[glial_genes] *= 30
    else:
        p[30] *= 5
    prof[t] = p / p.sum()
# shared programmes: excitatory vs inhibitory
for t in neur:
    idx = np.arange(200, 260) if broad[t] == "excitatory_neuron" else np.arange(260, 320)
    q = prof[t].copy(); q[idx] *= 4; prof[t] = q / q.sum()
hidden_prog = rng.choice(np.arange(400, G), 25, replace=False)
glial_ambient = sum(glia[g] * prof[g] for g in glia); glial_ambient /= glial_ambient.sum()

donors = [f"GSE263468_D{i}" for i in range(1, 9)]
units = []
for i, d in enumerate(donors):
    units.append((d, "Prefrontal cortex (BA9)", "10x_3p_v3" if i % 3 else "10x_3p_v2"))
    if i < 2:
        units.append((d, "Precuneus (BA7)", "10x_3p_v3"))

rows, mats = [], []
lib_i = 0
for (d, reg, chem) in units:
    dnoise = {t: np.exp(rng.normal(0, 0.15)) for t in neur}
    for frac in ("neun_sorted", "unsorted"):
        n = int(rng.integers(1200, 2200)) if frac == "neun_sorted" else int(rng.integers(1400, 2400))
        if frac == "neun_sorted":
            w = {t: neur[t] * capture[t] * dnoise[t] for t in neur}
            w.update({g: 0.004 * glia[g] for g in glia})
        else:
            w = {t: 0.5 * neur[t] for t in neur}
            w.update({g: 0.5 * glia[g] for g in glia})
        tt = list(w); pp = np.array([w[t] for t in tt]); pp /= pp.sum()
        ct = rng.choice(tt, size=n, p=pp)
        # hidden sub-state of L5 IT: a third of L5 IT cells, thinned on the sorted side
        hidden = (ct == "L5 IT") & (rng.random(n) < 1 / 3)
        if frac == "neun_sorted":
            drop = hidden & (rng.random(n) > hidden_capture)
            ct, hidden = ct[~drop], hidden[~drop]
            n = len(ct)
        lib = f"GSE263468_L{lib_i}"; lib_i += 1
        depth = rng.lognormal(np.log(4000 if chem.endswith("v3") else 2500), 0.4, size=n)
        X = np.zeros((n, G), dtype=np.float32)
        for j in range(n):
            p = prof[ct[j]].copy()
            if hidden[j]:
                p[hidden_prog] *= 6; p /= p.sum()
            if frac == "unsorted" and ct[j] in neur:
                p = 0.95 * p + 0.05 * glial_ambient
            X[j] = rng.poisson(p * depth[j])
        mats.append(sp.csr_matrix(X))
        for j in range(n):
            bc = f"{lib[-3:]}{j:05d}-1"
            rows.append(dict(cell_key=f"GSE263468:{bc}", study="GSE263468", library=lib, donor=d, region=reg,
                             chemistry=chem, chemistry_family="10x", fraction=frac, true_type=ct[j],
                             hidden=bool(hidden[j])))
obs = pd.DataFrame(rows)
X = sp.vstack(mats).tocsr()
obs["n_counts"] = np.asarray(X.sum(1)).ravel()
obs["n_genes"] = np.asarray((X > 0).sum(1)).ravel()
obs["pct_mito"] = 100 * np.asarray(X[:, :13].sum(1)).ravel() / obs["n_counts"]
obs["cus_in_final"] = np.where(rng.random(len(obs)) < 0.97, "true", "false")
obs["cus_mmc_broad"] = obs["true_type"].map(broad)
# labels: 3% swapped among neurons
lab = obs["true_type"].values.copy()
sw = rng.random(len(lab)) < 0.03
lab[sw & obs["cus_mmc_broad"].str.contains("neuron").values] = "Pvalb"
obs["cus_mmc_subclass"] = lab
obs["cus_mmc_supertype"] = [f"{l}_{'2' if h else '1'}" for l, h in zip(lab, obs["hidden"])]
obs.loc[obs["cus_in_final"] == "false", ["cus_mmc_broad", "cus_mmc_subclass", "cus_mmc_supertype"]] = ""
print(obs.groupby(["fraction", "true_type"]).size().unstack(0))

# prepared h5ad
A = ad.AnnData(X=X, obs=pd.DataFrame({"orig_barcode": obs["cell_key"].str.split(":").str[1].values},
                                     index=("GSE263468_" + obs["cell_key"].str.split(":").str[1]).values),
               var=pd.DataFrame({"symbol": symbols, "ensembl_id": [f"ENSG{i:011d}" for i in range(G)]},
                                index=[f"ENSG{i:011d}" for i in range(G)]))
A.write_h5ad(f"{out}/prepared.h5ad")
# final object: obs index and a 50-dim embedding of all cells in the custom object plus other studies
fin = obs[obs["cus_in_final"] == "true"]
Z = rng.normal(size=(len(fin), 50)).astype(np.float32) * 0.3
tcode = pd.Categorical(fin["true_type"]).codes
centres = rng.normal(size=(tcode.max() + 1, 50)) * 3
Z += centres[tcode]
Z[fin["hidden"].values, :3] += 2.0
names = list(("GSE263468_" + fin["cell_key"].str.split(":").str[1]).values) + [f"GSE999_x{i}" for i in range(100)]
Z = np.vstack([Z, rng.normal(size=(100, 50)).astype(np.float32)])
F = ad.AnnData(obs=pd.DataFrame(index=names), obsm={"X_pca_harmony": Z})
F.write_h5ad(f"{out}/final.h5ad")
obs.drop(columns=["true_type", "hidden"]).to_csv(f"{out}/cells.tsv.gz", sep="\t", index=False)
obs[["cell_key", "true_type", "hidden"]].to_csv(f"{out}/truth.tsv.gz", sep="\t", index=False)
f2 = pd.DataFrame({"cell_key": obs["cell_key"], "mmc_class": "", "mmc_subclass": obs["true_type"],
                   "mmc_supertype": obs["true_type"] + "_1", "mmc_class_prob": 1, "mmc_subclass_prob": 1,
                   "mmc_supertype_prob": 1, "mmc_broad": obs["true_type"].map(broad)})
f2.to_csv(f"{out}/f2_labels.tsv.gz", sep="\t", index=False)
# F5-style unit table and headline
nn = obs[(obs["cus_in_final"] == "true") & obs["cus_mmc_broad"].str.contains("neuron")]
mito_ok = obs["pct_mito"] <= 5
nn = nn[(nn["n_genes"] >= 300) & mito_ok.loc[nn.index]]
u = nn.groupby(["donor", "region", "chemistry", "fraction"]).size().unstack("fraction").reset_index()
u["paired_and_kept"] = (u["neun_sorted"] >= 200) & (u["unsorted"] >= 200)
u["pathology_group"] = "low"
u[["donor", "region", "chemistry", "neun_sorted", "unsorted", "paired_and_kept", "pathology_group"]].astype(
    {"neun_sorted": float, "unsorted": float}).to_csv(f"{out}/units.tsv", sep="\t", index=False)
hl = []
for src in ("cus", "f2"):
    for t in neur:
        rc = capture[t]
        hl.append(dict(source=src, qc="g300", stratum="10x", label=t, rc=rc, t_lo=rc * 0.8, t_hi=rc * 1.2,
                       verdict="depleted" if rc < 0.5 else "captured"))
pd.DataFrame(hl).to_csv(f"{out}/headline.tsv", sep="\t", index=False)
print("written", out, len(obs), "cells")
