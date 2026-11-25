#!/usr/bin/env python
"""Step 8: differential expression. (a) Wilcoxon markers per cell type on lognorm (descriptive);
(b) condition DE per cell type on pseudobulk (sum of counts per sample x cell type, decoupler)
with PyDESeq2 and a metadata-aware design (Wald test, LFC shrinkage, BH FDR).

python 08_de.py --config config.yaml [--mode markers|condition|both]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import scanpy as sc
import scipy.sparse as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scrna_lib as L  # noqa: E402


def markers(adata, key: str, tabs: Path) -> None:
    sc.tl.rank_genes_groups(adata, groupby=key, method="wilcoxon", layer="lognorm", use_raw=False, pts=True,
                            key_added=f"markers_{key}")
    df = sc.get.rank_genes_groups_df(adata, group=None, key=f"markers_{key}")
    df.to_csv(tabs / f"markers_{key}_wilcoxon.csv", index=False)
    L.log.info("markers (Wilcoxon, descriptive) written for %s", key)


def design_variables(design: str) -> list[str]:
    toks = re.findall(r"[A-Za-z_][A-Za-z0-9_]*", design)
    return [t for t in dict.fromkeys(toks) if t not in {"C", "I", "log", "scale"}]


def pseudobulk_pca(sub, cond: str, extra: list[str], path: Path) -> None:
    import matplotlib.pyplot as plt

    pp = sub.copy()
    pp.X = np.asarray(pp.X, dtype=np.float32)
    sc.pp.normalize_total(pp, target_sum=1e6)
    sc.pp.log1p(pp)
    sc.pp.scale(pp, max_value=10)
    sc.pp.pca(pp, n_comps=min(5, pp.n_obs - 1, pp.n_vars - 1))
    cols = [cond] + [c for c in extra if c in pp.obs.columns and c != cond][:2]
    fig, axes = plt.subplots(1, len(cols), figsize=(4.5 * len(cols), 4), squeeze=False)
    X = pp.obsm["X_pca"]
    vr = pp.uns["pca"]["variance_ratio"]
    for ax, c in zip(axes[0], cols):
        cats = pd.Categorical(pp.obs[c].astype(str))
        s = ax.scatter(X[:, 0], X[:, 1], c=cats.codes, cmap="tab10", s=40)
        ax.legend(s.legend_elements()[0], list(cats.categories), title=c, fontsize=7)
        ax.set_xlabel(f"PC1 ({vr[0]*100:.0f}%)")
        ax.set_ylabel(f"PC2 ({vr[1]*100:.0f}%)")
    L.savefig(fig, path)


def condition_de(adata, cfg: dict, figs: Path, tabs: Path) -> pd.DataFrame:
    import decoupler as dc
    from pydeseq2.dds import DefaultInference, DeseqDataSet
    from pydeseq2.ds import DeseqStats

    d = cfg["de"]
    ctk, cond, sample_col = d["celltype_key"], d["condition_key"], d["sample_col"]
    if sample_col not in adata.obs.columns:
        L.log.warning("de.sample_col %r missing; using sample_key %r", sample_col, cfg["sample_key"])
        sample_col = cfg["sample_key"]
    test, ref = [str(x) for x in d["contrast"]]
    variables = design_variables(d["design"])
    numeric = list(d.get("numeric_covariates") or [])
    needed = [v for v in variables if not v.endswith("_z")] + numeric
    missing = [v for v in needed if v not in adata.obs.columns and v != cond]
    if missing:
        raise KeyError(f"design variables missing from obs: {missing}")
    meta_cols = [c for c in dict.fromkeys(needed + [cond]) if c in adata.obs.columns]
    L.sample_level_table(adata.obs, sample_col, meta_cols)  # raises if a covariate varies within a sample

    pdata = dc.pp.pseudobulk(adata, sample_col=sample_col, groups_col=ctk, layer="counts", mode="sum")
    r = dc.pp.filter_samples(pdata, min_cells=d["pseudobulk"]["min_cells"], min_counts=d["pseudobulk"]["min_counts"])
    pdata = r if r is not None else pdata
    for c in meta_cols:
        if c not in pdata.obs.columns:
            lut = L.sample_level_table(adata.obs, sample_col, [c])[c]
            pdata.obs[c] = pdata.obs[sample_col].astype(str).map(lut.astype(str) if c not in numeric else lut)
    inference = DefaultInference(n_cpus=int(cfg["n_jobs"]))
    results, summary_rows = [], []
    for ct in sorted(pdata.obs[ctk].astype(str).unique()):
        sub = pdata[pdata.obs[ctk].astype(str) == ct].copy()
        sub.obs[cond] = sub.obs[cond].astype(str)
        counts = sub.obs[cond].value_counts()
        n_test, n_ref = int(counts.get(test, 0)), int(counts.get(ref, 0))
        if min(n_test, n_ref) < int(d["min_samples_per_group"]):
            L.log.warning("%s: too few samples (%s=%d, %s=%d); skipped", ct, test, n_test, ref, n_ref)
            summary_rows.append({"cell_type": ct, "n_test": n_test, "n_ref": n_ref, "status": "skipped"})
            continue
        sub = sub[sub.obs[cond].isin([test, ref])].copy()
        r = dc.pp.filter_by_expr(sub, group=cond, **d["filter_by_expr"])
        sub = r if r is not None else sub
        r = dc.pp.filter_by_prop(sub, **d["filter_by_prop"])
        sub = r if r is not None else sub
        X = sub.X.toarray() if sp.issparse(sub.X) else np.asarray(sub.X)
        sub.X = np.rint(X).astype(np.int64)
        for v in numeric:
            x = pd.to_numeric(sub.obs[v], errors="coerce")
            sub.obs[f"{v}_z"] = ((x - x.mean()) / (x.std() + 1e-9)).fillna(0.0)
        for v in variables:
            if v in sub.obs.columns and not v.endswith("_z") and v != cond:
                sub.obs[v] = sub.obs[v].astype(str).astype("category")
        sub.obs[cond] = pd.Categorical(sub.obs[cond], categories=[ref, test])
        try:
            pseudobulk_pca(sub, cond, [v for v in variables if v != cond], figs / f"pseudobulk_pca_{ct.replace('/', '_')}.png")
        except Exception as exc:  # noqa: BLE001
            L.log.warning("%s: pseudobulk PCA skipped (%s)", ct, exc)
        try:
            dds = DeseqDataSet(adata=sub, design=d["design"], refit_cooks=True, inference=inference, quiet=True)
            dds.deseq2()
            st = DeseqStats(dds, contrast=[cond, test, ref], alpha=float(d["padj"]), inference=inference, quiet=True)
            st.summary()
            try:
                st.lfc_shrink(coeff=f"{cond}[T.{test}]")
            except Exception as exc:  # noqa: BLE001
                L.log.warning("%s: LFC shrinkage skipped (%s)", ct, exc)
            res = st.results_df.copy()
        except Exception as exc:  # noqa: BLE001
            L.log.error("%s: PyDESeq2 failed (%s)", ct, exc)
            summary_rows.append({"cell_type": ct, "n_test": n_test, "n_ref": n_ref, "status": f"failed: {exc}"})
            continue
        res.insert(0, "gene", res.index)
        res.insert(0, "cell_type", ct)
        res = res.sort_values("padj")
        res.to_csv(tabs / f"de_{ct.replace('/', '_')}_{test}_vs_{ref}.csv", index=False)
        sig = res[(res["padj"] < d["padj"]) & (res["log2FoldChange"].abs() > d["lfc"])]
        summary_rows.append({"cell_type": ct, "n_test": n_test, "n_ref": n_ref, "genes_tested": int(len(res)),
                             "n_deg": int(len(sig)), "n_up": int((sig["log2FoldChange"] > 0).sum()),
                             "n_down": int((sig["log2FoldChange"] < 0).sum()), "status": "ok",
                             "top_genes": ",".join(sig["gene"].head(10))})
        results.append(res)
    summary = pd.DataFrame(summary_rows)
    summary.to_csv(tabs / f"de_summary_{test}_vs_{ref}.csv", index=False)
    if results:
        pd.concat(results).to_csv(tabs / f"de_all_celltypes_{test}_vs_{ref}.csv", index=False)
    return summary


def main() -> None:
    ap = L.base_parser("08_de", __doc__)
    ap.add_argument("--mode", choices=["markers", "condition", "both"], default="both")
    args = ap.parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    figs, tabs = L.outdirs(cfg, "08_de")
    adata = L.read_h5ad(args.input or L.checkpoint_path(cfg, "07_annotated.h5ad"))
    d = cfg["de"]
    key = d["celltype_key"] if d["celltype_key"] in adata.obs.columns else "cluster"
    if adata.obs[key].nunique() < 2 and "cluster" in adata.obs.columns:
        L.log.warning("%r has a single level; markers will use 'cluster' instead", key)
        key = "cluster"
    out = {"celltype_key": key, "design": d["design"], "contrast": d["contrast"]}
    if args.mode in ("markers", "both") and d.get("markers"):
        markers(adata, key, tabs)
    if args.mode in ("condition", "both"):
        d["celltype_key"] = key
        summ = condition_de(adata, cfg, figs, tabs)
        out["condition_de"] = summ.to_dict("records")
    L.write_summary(tabs, out)
    if args.output:
        L.record_step(adata, "08_de", d, {"summary": {k: v for k, v in out.items() if k != "condition_de"}})
        L.write_h5ad(adata, args.output)


if __name__ == "__main__":
    main()
