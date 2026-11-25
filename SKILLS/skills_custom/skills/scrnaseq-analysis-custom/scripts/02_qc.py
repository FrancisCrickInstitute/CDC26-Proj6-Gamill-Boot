#!/usr/bin/env python
"""Step 2: QC metrics, per-sample thresholds (absolute floors, upper quantiles, MAD outliers,
mitochondrial cap), optional lineage/sex checks, Scrublet doublet scores per sample, filtering.

All rules are flagged in obs['qc_fail_<rule>']; only cfg qc.apply_rules are enforced (qc_pass).
Doublets are flagged and removed only if qc.doublets.remove is true (thesis: inspect first).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import scanpy as sc

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scrna_lib as L  # noqa: E402


def thresholds_per_sample(obs: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    q, sk = cfg["qc"], cfg["sample_key"]
    overrides = q.get("per_sample_overrides") or {}
    rows = []
    for s, d in obs.groupby(sk, observed=True):
        ov = overrides.get(str(s), {}) or {}
        qh = float(ov.get("quantile_high", q["quantile_high"]))
        lc, hc = L.mad_bounds(d["log1p_total_counts"], q["nmads"])
        lg, hg = L.mad_bounds(d["log1p_n_genes_by_counts"], q["nmads"])
        _, ht = L.mad_bounds(d["pct_counts_in_top_20_genes"], q["nmads"])
        _, hm = L.mad_bounds(d["pct_counts_mt"], q["nmads_mt"])
        rows.append({
            "sample": str(s), "n_cells": int(len(d)),
            "min_genes": float(ov.get("min_genes", q["min_genes"])),
            "min_counts": float(ov.get("min_counts", q["min_counts"])),
            "max_pct_mt": float(ov.get("max_pct_mt", q["max_pct_mt"])),
            "quantile_high": qh,
            "q_counts_high": float(d["total_counts"].quantile(qh)),
            "q_genes_high": float(d["n_genes_by_counts"].quantile(qh)),
            "mad_counts_low": float(np.expm1(lc)), "mad_counts_high": float(np.expm1(hc)),
            "mad_genes_low": float(np.expm1(lg)), "mad_genes_high": float(np.expm1(hg)),
            "mad_top20_high": float(ht), "mt_mad_upper": float(hm),
            "median_counts": float(d["total_counts"].median()),
            "median_genes": float(d["n_genes_by_counts"].median()),
            "median_pct_mt": float(d["pct_counts_mt"].median()),
        })
    return pd.DataFrame(rows).set_index("sample")


def flag_cells(adata, thr: pd.DataFrame, cfg: dict) -> None:
    obs, sk = adata.obs, cfg["sample_key"]
    s = obs[sk].astype(str)

    def t(col):
        return s.map(thr[col]).astype(float).to_numpy()

    counts = obs["total_counts"].to_numpy(float)
    genes = obs["n_genes_by_counts"].to_numpy(float)
    mt = obs["pct_counts_mt"].to_numpy(float)
    top20 = obs["pct_counts_in_top_20_genes"].to_numpy(float)
    obs["qc_fail_floor"] = (genes < t("min_genes")) | (counts < t("min_counts"))
    obs["qc_fail_mt"] = mt > t("max_pct_mt")
    obs["qc_fail_quantile_high"] = (counts > t("q_counts_high")) | (genes > t("q_genes_high"))
    obs["qc_fail_mad"] = ((counts < t("mad_counts_low")) | (counts > t("mad_counts_high")) |
                          (genes < t("mad_genes_low")) | (genes > t("mad_genes_high")) |
                          (top20 > t("mad_top20_high")))
    req = cfg["qc"].get("require_any_markers") or []
    if req:
        genes_present = L.present(L.convert_symbols(req, cfg["species"]), adata.var_names)
        if genes_present:
            detected = np.asarray((adata[:, genes_present].X > 0).sum(1)).ravel()
            obs["qc_fail_markers"] = detected == 0
        else:
            L.log.warning("require_any_markers: none of %s found in var_names", req)
    fail = np.zeros(adata.n_obs, dtype=bool)
    for rule in cfg["qc"]["apply_rules"]:
        col = f"qc_fail_{rule}"
        if col in obs.columns:
            fail |= obs[col].to_numpy(bool)
        else:
            L.log.warning("apply_rules contains %r but no such flag exists", rule)
    obs["qc_pass"] = ~fail


def qc_violins(obs: pd.DataFrame, cfg: dict, path: Path, title: str) -> None:
    import matplotlib.pyplot as plt
    import seaborn as sns

    sk, q = cfg["sample_key"], cfg["qc"]
    metrics = [("n_genes_by_counts", q["min_genes"], None, True),
               ("total_counts", q["min_counts"], None, True),
               ("pct_counts_mt", None, q["max_pct_mt"], False),
               ("pct_counts_in_top_20_genes", None, None, False)]
    n_s = obs[sk].nunique()
    fig, axes = plt.subplots(len(metrics), 1, figsize=(max(6, 0.45 * n_s + 3), 2.8 * len(metrics)))
    for ax, (m, lo, hi, logy) in zip(axes, metrics):
        sns.violinplot(data=obs, x=sk, y=m, ax=ax, cut=0, inner="quartile", color="lightgrey")
        if logy:
            ax.set_yscale("log")
        if lo is not None:
            ax.axhline(lo, color="tab:blue", ls="--", lw=1, label=f"floor {lo:g}")
        if hi is not None:
            ax.axhline(hi, color="tab:red", ls="--", lw=1, label=f"cap {hi:g}")
        ax.tick_params(axis="x", rotation=90)
        ax.set_xlabel("")
    fig.suptitle(title)
    L.savefig(fig, path)


def qc_scatter(obs: pd.DataFrame, path: Path, seed: int, n_max: int = 60000) -> None:
    import matplotlib.pyplot as plt

    d = obs.sample(n=min(n_max, len(obs)), random_state=seed)
    fig, ax = plt.subplots(figsize=(6, 5))
    scat = ax.scatter(d["total_counts"], d["n_genes_by_counts"], c=d["pct_counts_mt"], s=2, cmap="viridis",
                      alpha=0.6, rasterized=True)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("total counts")
    ax.set_ylabel("genes detected")
    fig.colorbar(scat, ax=ax, label="% mt")
    L.savefig(fig, path)


def sex_check(adata, cfg: dict, tabs: Path) -> pd.DataFrame | None:
    sk, spc = cfg["sample_key"], cfg["species"]
    f = L.present(L.convert_symbols(L.SEX_GENES["female"], spc), adata.var_names)
    m = L.present(L.convert_symbols(L.SEX_GENES["male"], spc), adata.var_names)
    if not f or not m:
        L.log.warning("sex check skipped: sex genes not found")
        return None
    tot = adata.obs["total_counts"].to_numpy(float) + 1e-9
    fx = np.asarray(adata[:, f].X.sum(1)).ravel() / tot * 1e4
    mx = np.asarray(adata[:, m].X.sum(1)).ravel() / tot * 1e4
    df = pd.DataFrame({sk: adata.obs[sk].astype(str).values, "xist_cp10k": fx, "chrY_cp10k": mx})
    out = df.groupby(sk, observed=True).mean()
    out["inferred_sex"] = np.where(out["xist_cp10k"] > out["chrY_cp10k"], "F", "M")
    if "sex" in adata.obs.columns:
        meta = adata.obs.groupby(sk, observed=True)["sex"].first().astype(str).str.upper().str[:1]
        out["metadata_sex"] = meta.reindex(out.index)
        out["mismatch"] = out["metadata_sex"].isin(["F", "M"]) & (out["metadata_sex"] != out["inferred_sex"])
        if out["mismatch"].any():
            L.log.warning("sex mismatch for samples: %s", list(out.index[out["mismatch"]]))
    out.to_csv(tabs / "sex_check.csv")
    return out


def run_scrublet(adata, cfg: dict) -> pd.DataFrame:
    sk, dq, seed = cfg["sample_key"], cfg["qc"]["doublets"], cfg["seed"]
    score = pd.Series(np.nan, index=adata.obs_names, dtype=float)
    call = pd.Series(False, index=adata.obs_names, dtype=bool)
    rows = []
    passing = adata[adata.obs["qc_pass"].to_numpy(bool)]
    for s in passing.obs[sk].astype(str).unique():
        a = passing[passing.obs[sk].astype(str) == s].copy()
        if a.n_obs < dq["min_cells"]:
            L.log.warning("scrublet skipped for %s (%d cells)", s, a.n_obs)
            continue
        rate = L.expected_doublet_rate(a.n_obs, dq["expected_rate_per_1000"], dq["max_expected_rate"])
        try:
            sc.pp.scrublet(a, expected_doublet_rate=rate, threshold=dq.get("threshold"), random_state=seed,
                           verbose=False)
        except Exception as exc:  # noqa: BLE001  (e.g. scikit-image missing for the automatic threshold)
            L.log.error("scrublet failed for %s (%s); doublet scores left as NaN for this sample", s, exc)
            continue
        score[a.obs_names] = a.obs["doublet_score"].to_numpy(float)
        call[a.obs_names] = a.obs["predicted_doublet"].astype(bool).to_numpy()
        rows.append({"sample": s, "n_cells": a.n_obs, "expected_rate": rate,
                     "n_predicted_doublets": int(call[a.obs_names].sum()),
                     "threshold": float(a.uns.get("scrublet", {}).get("threshold", np.nan))})
    adata.obs["doublet_score"] = score.to_numpy()
    adata.obs["predicted_doublet"] = call.to_numpy()
    return pd.DataFrame(rows).set_index("sample") if rows else pd.DataFrame()


def doublet_hist(adata, cfg: dict, path: Path) -> None:
    import matplotlib.pyplot as plt

    d = adata.obs.dropna(subset=["doublet_score"])
    if d.empty:
        return
    fig, ax = plt.subplots(figsize=(6, 4))
    for s, g in d.groupby(cfg["sample_key"], observed=True):
        ax.hist(g["doublet_score"], bins=50, histtype="step", label=str(s))
    ax.set_xlabel("Scrublet doublet score")
    ax.set_ylabel("cells")
    if d[cfg["sample_key"]].nunique() <= 12:
        ax.legend(fontsize=7)
    L.savefig(fig, path)


def main() -> None:
    args = L.base_parser("02_qc", __doc__).parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    figs, tabs = L.outdirs(cfg, "02_qc")
    adata = L.read_h5ad(args.input or L.checkpoint_path(cfg, "01_loaded.h5ad"))
    sk = cfg["sample_key"]
    L.flag_gene_families(adata, cfg["species"])
    sc.pp.calculate_qc_metrics(adata, qc_vars=["mt", "ribo", "hb"], percent_top=[20], log1p=True, inplace=True)

    thr = thresholds_per_sample(adata.obs, cfg)
    flag_cells(adata, thr, cfg)
    for rule in ["floor", "mt", "quantile_high", "mad", "markers"]:
        col = f"qc_fail_{rule}"
        if col in adata.obs.columns:
            thr[f"n_fail_{rule}"] = adata.obs.groupby(sk, observed=True)[col].sum().reindex(thr.index).to_numpy()
    before = adata.obs.groupby(sk, observed=True).size().rename("cells_before")
    qc_violins(adata.obs, cfg, figs / "qc_violin_before.png", "before filtering")
    qc_scatter(adata.obs, figs / "qc_scatter_counts_genes.png", cfg["seed"])
    if cfg["qc"]["sex_check"]:
        sex_check(adata, cfg, tabs)

    dbl = pd.DataFrame()
    if cfg["qc"]["doublets"]["run"]:
        dbl = run_scrublet(adata, cfg)
        doublet_hist(adata, cfg, figs / "doublet_scores.png")
        if not dbl.empty:
            dbl.to_csv(tabs / "doublets_per_sample.csv")

    keep = adata.obs["qc_pass"].to_numpy(bool)
    if cfg["qc"]["doublets"]["run"] and cfg["qc"]["doublets"]["remove"]:
        keep &= ~adata.obs["predicted_doublet"].to_numpy(bool)
    adata = adata[keep].copy()
    sc.pp.filter_genes(adata, min_cells=cfg["qc"]["min_cells_per_gene"])
    after = adata.obs.groupby(sk, observed=True).size().rename("cells_after")
    qc_violins(adata.obs, cfg, figs / "qc_violin_after.png", "after filtering")

    cells = pd.concat([before, after], axis=1).fillna(0).astype(int)
    cells["fraction_kept"] = cells["cells_after"] / cells["cells_before"].replace(0, np.nan)
    cells.to_csv(tabs / "cells_per_sample.csv")
    thr.to_csv(tabs / "thresholds_per_sample.csv")
    summary = {"n_cells_before": int(before.sum()), "n_cells_after": adata.n_obs, "n_genes_after": adata.n_vars,
               "apply_rules": cfg["qc"]["apply_rules"], "doublets_removed": bool(cfg["qc"]["doublets"]["remove"]),
               "n_predicted_doublets": int(dbl["n_predicted_doublets"].sum()) if not dbl.empty else None,
               "thresholds": thr.to_dict("index")}
    L.record_step(adata, "02_qc", cfg["qc"], {"summary": {k: v for k, v in summary.items() if k != "thresholds"}})
    L.write_summary(tabs, summary)
    L.write_h5ad(adata, args.output or L.checkpoint_path(cfg, "02_qc.h5ad"))


if __name__ == "__main__":
    main()
