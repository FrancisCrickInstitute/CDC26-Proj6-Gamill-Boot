"""Synthetic inputs with planted answers for the F6 correlation mapper.

Writes, in --outdir: <GSE>_prepared.h5ad for four studies named like the real ones, a custom-team
object (obs only) with mmc_subclass / mmc_class / cell_class, a small HGNC-like table, and
planted.json describing what the analysis must find:
  * GSE263468 has both fractions in paired units (donor x region); in its NeuN-sorted fraction the
    labels of "L5 IT" and "L6 IT" are swapped (the reciprocal best match must expose it)
  * in the sorted fraction "Sst" carries a 4x shift in 20 of its genes (matches with a shift)
  * GSE263468 under-counts 30 genes 30-fold in both fractions (the D2 floor must drop them)
  * unsorted nuclei carry glial ambient RNA, sorted nuclei neuronal ambient RNA
  * GSE303823 has a strong study-wide gene bias (centring should help)
  * GSE243292 is sequenced at half depth (thinning)
"""
import argparse
import json
import os

import anndata as ad
import numpy as np
import pandas as pd
import scipy.sparse as sp

EXC = ["L2/3 IT", "L4 IT", "L5 IT", "L6 IT"]
INH = ["Pvalb", "Sst", "Vip", "Lamp5"]
GLIA = ["Astrocyte", "Oligodendrocyte", "Microglia-PVM", "OPC"]
NG = 1500


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--perturb-sorted", action="store_true", help="scramble sorted-fraction counts (gene-set leakage test)")
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    rng = np.random.default_rng(args.seed)
    gene_rng = np.random.default_rng(42)  # biology fixed across runs
    perturb_rng = np.random.default_rng(7)

    sym = [f"G{i}" for i in range(NG)]
    special = {0: "RBFOX3", 1: "MT-CO1", 2: "MT-ND1", 3: "RPL13", 4: "RPS6", 5: "XIST", 6: "FOS", 7: "SNAP25"}
    for i, s in special.items():
        sym[i] = s
    ens = [f"ENSG{i:011d}" for i in range(NG)]
    base = gene_rng.gamma(0.6, 1.0, NG) + 0.02
    base[[1, 2]] *= 40  # mito high
    base[[3, 4]] *= 20
    groups = EXC + INH + GLIA
    prof = {}
    free = list(range(20, NG))
    gene_rng.shuffle(free)
    markers = {}
    for gi, g in enumerate(groups):
        markers[g] = free[gi * 25:(gi + 1) * 25]
    glial_genes = free[len(groups) * 25: len(groups) * 25 + 60]
    pan_neur = free[len(groups) * 25 + 60: len(groups) * 25 + 120]
    for g in groups:
        p = base.copy()
        p[markers[g]] *= 10
        if g in GLIA:
            p[glial_genes] *= 8
            p[pan_neur] *= 0.1
            p[0] *= 0.02
        else:
            p[glial_genes] *= 0.05
            p[pan_neur] *= 4
            p[0] *= 3.0 if g in EXC + ["Lamp5"] else 1.0
        prof[g] = p / p.sum()
    gap_genes = free[-30:]
    shift_genes = [m for m in markers["Sst"][:5]] + free[-60:-45]  # 20 genes
    bias303 = np.exp(gene_rng.normal(0, 0.8, NG))
    xlinked = [5] + free[-80:-70]

    custom_rows = []
    planted = {"label_swap_sorted": ["L5 IT", "L6 IT"], "shift_sorted": "Sst",
               "shift_genes": [sym[i] for i in shift_genes], "gap_genes_GSE263468": [sym[i] for i in gap_genes],
               "glial_genes": [sym[i] for i in glial_genes], "xlinked": [sym[i] for i in xlinked]}

    def make_cells(study, donor, lib, frac, region, chem, n, depth, neuron_share, bias=None, gap=False):
        nn = rng.binomial(n, neuron_share)
        neur = rng.choice(EXC + INH, size=nn, p=np.array([.3, .15, .12, .1, .1, .08, .1, .05]) / 1.0)
        gl = rng.choice(GLIA, size=n - nn, p=[.3, .45, .15, .1])
        lab = np.concatenate([neur, gl])
        L = np.maximum(200, rng.lognormal(np.log(depth), 0.5, n)).astype(int)
        amb_pool = (np.mean([prof[g] for g in GLIA], axis=0) if frac != "NeuN+ (FANS)"
                    else np.mean([prof[g] for g in EXC + INH], axis=0))
        rows = []
        for c in range(n):
            p = prof[lab[c]].copy()
            if frac == "NeuN+ (FANS)" and lab[c] == "Sst":
                p = p.copy()
                p[shift_genes] *= 4
                p /= p.sum()
            p = 0.93 * p + 0.07 * amb_pool
            if bias is not None:
                p = p * bias
            if gap:
                p = p.copy()
                p[gap_genes] /= 30
            p /= p.sum()
            x = rng.poisson(L[c] * p)
            if args.perturb_sorted and frac == "NeuN+ (FANS)":
                x = perturb_rng.permutation(x)  # own stream: unsorted cells stay identical
            rows.append(x)
        X = sp.csr_matrix(np.array(rows), dtype=np.float32)
        obs_lab = lab.copy()
        if frac == "NeuN+ (FANS)":
            obs_lab = np.where(lab == "L5 IT", "L6 IT", np.where(lab == "L6 IT", "L5 IT", lab))
        ids = [f"{study}_BC{c:05d}-{lib}" for c in range(n)]
        obs = pd.DataFrame({"study": study, "sample_id": f"{study}_{lib}", "donor_id": f"{study}_{donor}",
                            "sort_fraction": frac, "chemistry": chem, "technology": chem, "region": region}, index=ids)
        for i, cid in enumerate(ids):
            g = obs_lab[i]
            mc = ("Neuronal: Glutamatergic" if g in EXC else "Neuronal: GABAergic" if g in INH else "Non-neuronal and Non-neural")
            cc = "Exclude (QC)" if rng.random() < 0.01 else "ok"
            if rng.random() < 0.02:
                continue  # not in the custom object (its QC)
            custom_rows.append((cid, g, mc, cc))
        return X, obs

    studies = {
        "GSE263468": dict(donors=10, paired=True, depth=3000),
        "GSE243292": dict(donors=8, depth=1500),
        "GSE303823": dict(donors=8, depth=3000, bias=bias303),
        "GSE284141": dict(donors=8, depth=3000),
    }
    for study, cfg in studies.items():
        Xs, obss = [], []
        li = 0
        for d in range(cfg["donors"]):
            if cfg.get("paired"):
                for region in ["Prefrontal cortex (BA9)", "Precuneus (BA7)"]:
                    if region.startswith("Precuneus") and d % 2:
                        continue
                    for frac, share in (("NeuN+ (FANS)", 0.99), ("All nuclei", 0.4)):
                        X, obs = make_cells(study, f"D{d}", f"L{li}", frac, region, "10x_3p_v3", 350, cfg["depth"], share, gap=True)
                        Xs.append(X), obss.append(obs)
                        li += 1
                # an unpaired sorted library (frontal) for donor 0 only
                if d == 0:
                    X, obs = make_cells(study, f"D{d}", f"L{li}", "NeuN+ (FANS)", "Primary visual cortex (BA17)", "10x_3p_v3", 200, cfg["depth"], 0.99, gap=True)
                    Xs.append(X), obss.append(obs)
                    li += 1
            else:
                X, obs = make_cells(study, f"D{d}", f"L{li}", "Unsorted", "Prefrontal cortex", "10x_3p_v3", 600, cfg["depth"], 0.4,
                                    bias=cfg.get("bias"))
                Xs.append(X), obss.append(obs)
                li += 1
        X = sp.vstack(Xs).tocsr()
        obs = pd.concat(obss)
        var = pd.DataFrame({"symbol": sym, "ensembl_id": ens}, index=ens)
        a = ad.AnnData(X=X, obs=obs, var=var)
        a.write_h5ad(f"{args.outdir}/{study}_prepared.h5ad")
    cu = pd.DataFrame(custom_rows, columns=["cell_id", "mmc_subclass", "mmc_class", "cell_class"]).set_index("cell_id")
    a = ad.AnnData(X=sp.csr_matrix((len(cu), 1), dtype=np.float32), obs=cu)
    a.write_h5ad(f"{args.outdir}/custom.h5ad")
    loc = ["Xp22.1" if i in xlinked else ("mitochondria" if sym[i].startswith("MT-") else "1p36") for i in range(NG)]
    grp = ["L ribosomal proteins" if sym[i] == "RPL13" else ("S ribosomal proteins" if sym[i] == "RPS6" else "") for i in range(NG)]
    pd.DataFrame({"hgnc_id": range(NG), "symbol": sym, "location": loc, "gene_group": grp,
                  "ensembl_gene_id": ens}).to_csv(f"{args.outdir}/hgnc.tsv", sep="\t", index=False)
    json.dump(planted, open(f"{args.outdir}/planted.json", "w"), indent=1)


if __name__ == "__main__":
    main()
