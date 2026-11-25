"""Shared helpers for the scrnaseq-analysis-custom skill (scverse / scanpy >= 1.10).

Every step script imports this module. Optional heavy dependencies (phate, pyclustree,
harmonypy, scvi-tools, celltypist, decoupler, pydeseq2, scib-metrics) are imported inside
functions so that ``--help`` and the scanpy-only steps work in a minimal environment.

Conventions (see SKILL.md, section 3):
  layers["counts"]        raw integer counts (never modified)
  X == layers["lognorm"]  normalize_total(target_sum) + log1p
  obsm["X_hvg_scaled"]    regressed + scaled HVG matrix (PCA input), genes in uns["hvg_scaled_genes"]
  obsm["X_pca"] ...       representations; obsp["connectivities"] the single kNN graph
  uns["pipeline"]         provenance: parameters, versions, timestamps per step
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.metadata as im
import json
import logging
import re
from pathlib import Path

import numpy as np
import pandas as pd

try:  # pandas >= 3 infers an Arrow-backed `str` dtype that older anndata releases cannot write to h5ad
    pd.options.future.infer_string = False
except (AttributeError, KeyError):  # pragma: no cover - pandas < 2.1
    pass

import anndata as ad  # noqa: E402
import scanpy as sc  # noqa: E402
import scipy.sparse as sp  # noqa: E402
import yaml  # noqa: E402

log = logging.getLogger("scrna")

# --------------------------------------------------------------------------- configuration
DEFAULTS: dict = {
    "project": "project",
    "outdir": "results/project",
    "sample_sheet": "sample_sheet.csv",
    "species": "human",
    "assay": "sn",
    "sample_key": "sample_id",
    "batch_key": None,
    "condition_key": "condition",
    "seed": 0,
    "n_jobs": 4,
    "load": {"join": "inner", "min_cells_per_sample": 50, "allow_non_integer": False},
    "qc": {
        "min_genes": None, "min_counts": None, "max_pct_mt": None,
        "quantile_high": 0.995, "nmads": 5, "nmads_mt": 3, "min_cells_per_gene": 4,
        "apply_rules": ["floor", "mt", "quantile_high"],
        "per_sample_overrides": {}, "require_any_markers": [], "sex_check": True,
        "doublets": {"run": True, "expected_rate_per_1000": 0.008, "max_expected_rate": 0.3,
                     "min_cells": 100, "threshold": None, "remove": False},
    },
    "norm": {
        "target_sum": 10000, "n_top_genes": 3000, "hvg_flavor": "auto",
        "exclude_from_hvg": ["mt", "ribo", "hb"],
        "cell_cycle": {"gene_set": "assets/cell_cycle_cardoso_thesis_mouse.tsv"},
        "regress_keys": ["pct_counts_mt", "cc_diff"], "scale_max_value": 10,
    },
    "pca": {"n_comps": 100},
    "graph": {"use_rep": "X_pca", "n_pcs": 50, "n_neighbors": 20, "metric": "euclidean"},
    "phate": {"mode": "graph", "t": "auto", "knn": 5, "decay": 40, "n_landmark": 2000},
    "umap": True,
    "cluster": {
        "resolutions": [0.1, 0.2, 0.4, 0.6, 0.8, 1.0, 1.5], "working_resolution": 1.0,
        "outlier_fraction": 0.01,
        "markers": {"n_genes": 100, "min_in_group_fraction": 0.25,
                    "max_out_group_fraction": 0.5, "min_fold_change": 1.0},
        "merge": {},
    },
    "integration": {
        "methods": ["harmony"], "batch_key": None, "label_key": None, "benchmark": True,
        "scvi": {"n_latent": 30, "n_layers": 2, "max_epochs": None,
                 "continuous_covariates": ["pct_counts_mt"]},
    },
    "annotation": {
        "marker_table": "assets/markers_human_brain.csv",
        "celltypist": {"models": ["Adult_Human_MTG.pkl"], "over_clustering": "leiden_r1.5"},
        "reference": {"enabled": False, "model_dir": None, "h5ad": None, "labels_key": "Subclass",
                      "batch_key": None, "counts_layer": None, "max_epochs_query": 100},
        "cluster_key": "cluster", "cluster_labels": {},
    },
    "de": {
        "celltype_key": "cell_type", "sample_col": "donor", "condition_key": None,
        "contrast": ["AD", "control"], "design": "~ condition", "numeric_covariates": [],
        "min_samples_per_group": 3,
        "pseudobulk": {"min_cells": 10, "min_counts": 1000},
        "filter_by_expr": {"min_count": 10, "min_total_count": 15, "large_n": 10, "min_prop": 0.7},
        "filter_by_prop": {"min_prop": 0.1, "min_smpls": 2},
        "markers": True, "padj": 0.05, "lfc": 0.25,
    },
}

ASSAY_DEFAULTS = {
    "sc": {"min_genes": 600, "min_counts": 1200, "max_pct_mt": 10.0},
    "sn": {"min_genes": 500, "min_counts": 1000, "max_pct_mt": 5.0},
}

GENE_FAMILY_PATTERNS = {
    "human": {"mt": r"^MT-", "ribo": r"^RP[SL]\d", "hb": r"^HB[^P]"},
    "mouse": {"mt": r"^mt-", "ribo": r"^Rp[sl]\d", "hb": r"^Hb[^p]"},
}
SEX_GENES = {"female": ["XIST"], "male": ["UTY", "DDX3Y", "RPS4Y1", "KDM5D", "USP9Y"]}
STRESS_GENES = ["FOS", "FOSB", "JUN", "JUNB", "JUND", "EGR1", "IER2", "IER3", "ATF3", "DUSP1",
                "HSPA1A", "HSPA1B", "HSPB1", "HSPH1", "DNAJB1", "HSP90AA1"]


def deep_merge(base: dict, over: dict | None) -> dict:
    out = dict(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def skill_dir() -> Path:
    return Path(__file__).resolve().parent.parent


def load_config(path: str | Path) -> dict:
    with open(path) as fh:
        user = yaml.safe_load(fh) or {}
    cfg = deep_merge(DEFAULTS, user)
    cfg["_config_path"] = str(Path(path).resolve())
    if cfg["assay"] not in ASSAY_DEFAULTS:
        raise ValueError(f"assay must be one of {list(ASSAY_DEFAULTS)}, got {cfg['assay']!r}")
    if cfg["species"] not in GENE_FAMILY_PATTERNS:
        raise ValueError(f"species must be one of {list(GENE_FAMILY_PATTERNS)}")
    for k, v in ASSAY_DEFAULTS[cfg["assay"]].items():
        if cfg["qc"].get(k) is None:
            cfg["qc"][k] = v
    if cfg["integration"].get("batch_key") is None:
        cfg["integration"]["batch_key"] = cfg.get("batch_key") or cfg["sample_key"]
    if cfg["de"].get("condition_key") is None:
        cfg["de"]["condition_key"] = cfg["condition_key"]
    return cfg


def resolve_path(cfg: dict, p: str | Path) -> Path:
    """Resolve relative paths against cwd, the config directory, then the skill directory."""
    p = Path(p)
    if p.is_absolute() or p.exists():
        return p
    for base in (Path(cfg["_config_path"]).parent, skill_dir()):
        if (base / p).exists():
            return base / p
    return p


def base_parser(step: str, description: str) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog=step, description=description)
    ap.add_argument("--config", required=True, help="YAML config (see config_template.yaml)")
    ap.add_argument("--input", default=None, help="input .h5ad (default: previous checkpoint)")
    ap.add_argument("--output", default=None, help="output .h5ad (default: this step's checkpoint)")
    ap.add_argument("--log-level", default="INFO")
    return ap


def setup_logging(level: str = "INFO") -> None:
    logging.basicConfig(level=getattr(logging, level.upper(), logging.INFO),
                        format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S")
    sc.settings.verbosity = 1


def outdirs(cfg: dict, step: str) -> tuple[Path, Path]:
    figs = Path(cfg["outdir"]) / "figures" / step
    tabs = Path(cfg["outdir"]) / "tables" / step
    figs.mkdir(parents=True, exist_ok=True)
    tabs.mkdir(parents=True, exist_ok=True)
    return figs, tabs


def checkpoint_path(cfg: dict, name: str) -> Path:
    p = Path(cfg["outdir"]) / "checkpoints" / name
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def versions() -> dict:
    out = {}
    for pkg in ["scanpy", "anndata", "numpy", "pandas", "scipy", "igraph", "phate", "harmonypy",
                "scvi-tools", "celltypist", "pydeseq2", "decoupler", "pyclustree", "scib-metrics",
                "umap-learn", "scikit-learn"]:
        try:
            out[pkg] = im.version(pkg)
        except im.PackageNotFoundError:
            pass
    return out


def jsonable(obj):
    return json.loads(json.dumps(obj, default=str))


def record_step(adata: ad.AnnData, step: str, params: dict, extra: dict | None = None) -> None:
    """Provenance per step, stored as a JSON string (always h5ad-serialisable).
    Read back with json.loads(adata.uns["pipeline"][step])."""
    pipe = dict(adata.uns.get("pipeline", {}))
    pipe[step] = json.dumps(jsonable({"time": dt.datetime.now().isoformat(timespec="seconds"),
                                      "params": params, "versions": versions(), **(extra or {})}))
    adata.uns["pipeline"] = pipe


def write_summary(tabs: Path, payload: dict) -> None:
    with open(tabs / "summary.json", "w") as fh:
        json.dump(jsonable(payload), fh, indent=2)
    log.info("summary written to %s", tabs / "summary.json")


def read_h5ad(path: str | Path) -> ad.AnnData:
    log.info("reading %s", path)
    return ad.read_h5ad(path)


def _sanitise_frame(df: pd.DataFrame, to_category: bool) -> None:
    """Make a DataFrame h5ad-safe: object-dtype index and no Arrow-backed string columns
    (pandas >= 3 defaults to a `str` dtype that older anndata versions cannot write)."""
    if not isinstance(df.index, pd.MultiIndex) and df.index.dtype != object:
        df.index = pd.Index(np.asarray(df.index.astype(str), dtype=object), name=df.index.name)
    for c in list(df.columns):
        dt = df[c].dtype
        if isinstance(dt, pd.CategoricalDtype):
            if dt.categories.dtype != object:
                cats = pd.Index(np.asarray(dt.categories.astype(str), dtype=object), dtype=object)
                df[c] = pd.Categorical.from_codes(df[c].cat.codes.to_numpy(), categories=cats)
        elif isinstance(dt, pd.StringDtype) or str(dt) in {"str", "string", "string[pyarrow]", "string[python]"}:
            vals = np.asarray(df[c].astype(str), dtype=object)
            df[c] = pd.Categorical(vals) if to_category else pd.Series(vals, index=df.index, dtype=object)


def write_h5ad(adata: ad.AnnData, path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    _sanitise_frame(adata.obs, to_category=True)
    _sanitise_frame(adata.var, to_category=False)
    log.info("writing %s (%d cells x %d genes)", path, adata.n_obs, adata.n_vars)
    adata.write_h5ad(path, compression="gzip")


# --------------------------------------------------------------------------- matrices / genes
def is_count_matrix(X, n_check: int = 200_000, rng_seed: int = 0) -> bool:
    """True if a sample of entries is non-negative and integer-valued."""
    if sp.issparse(X):
        data = X.data
    else:
        data = np.asarray(X).ravel()
    if data.size == 0:
        return False
    if data.size > n_check:
        rng = np.random.default_rng(rng_seed)
        data = data[rng.choice(data.size, n_check, replace=False)]
    data = data.astype(np.float64)
    return bool(np.all(data >= 0) and np.allclose(data, np.round(data), atol=1e-6) and data.max() > 1)


def to_csr(X) -> sp.csr_matrix:
    X = sp.csr_matrix(X) if not sp.isspmatrix_csr(X) else X
    return X.astype(np.float32)


def flag_gene_families(adata: ad.AnnData, species: str) -> ad.AnnData:
    for fam, patt in GENE_FAMILY_PATTERNS[species].items():
        adata.var[fam] = adata.var_names.str.match(patt).astype(bool)
    sex = SEX_GENES["female"] + SEX_GENES["male"]
    adata.var["sex"] = adata.var_names.isin(convert_symbols(sex, species))
    return adata


def convert_symbols(genes, species: str) -> list[str]:
    """Human symbols are upper-case; mouse symbols are title-case unless they start with a digit."""
    out = []
    for g in genes:
        g = str(g).strip()
        if not g or g.lower() == "nan":
            continue
        if species == "human":
            out.append(g.upper())
        else:
            out.append(g if g[0].isdigit() else g[0].upper() + g[1:].lower())
    return out


def present(genes, var_names) -> list[str]:
    s = set(var_names)
    return [g for g in genes if g in s]


def load_cell_cycle_sets(path: Path, species: str, var_names):
    """Return (s_like, g2m, table). Thesis TSV: columns s, g2m, g1 -> S-like = (s U g1) \\ g2m.
    Tirosh CSV: columns gene, phase."""
    path = Path(path)
    if path.suffix.lower() in (".tsv", ".txt"):
        df = pd.read_csv(path, sep="\t", comment="#")
        s = convert_symbols(df["s"].dropna(), species)
        g1 = convert_symbols(df["g1"].dropna(), species) if "g1" in df else []
        g2m = convert_symbols(df["g2m"].dropna(), species)
        s_like = [g for g in dict.fromkeys(s + g1) if g not in set(g2m)]
    else:
        df = pd.read_csv(path, comment="#")
        s_like = convert_symbols(df.loc[df["phase"].str.upper() == "S", "gene"], species)
        g2m = convert_symbols(df.loc[df["phase"].str.upper() == "G2M", "gene"], species)
    s_used, g2m_used = present(s_like, var_names), present(g2m, var_names)
    table = pd.DataFrame({"gene": s_like + g2m, "set": ["S_like"] * len(s_like) + ["G2M"] * len(g2m)})
    table["in_data"] = table["gene"].isin(set(var_names))
    log.info("cell cycle genes used: S-like %d/%d, G2M %d/%d", len(s_used), len(s_like), len(g2m_used), len(g2m))
    return s_used, g2m_used, table


def load_marker_table(path: Path, species: str) -> pd.DataFrame:
    df = pd.read_csv(path, comment="#")
    df["gene"] = convert_symbols(df["gene"], species)
    return df


# --------------------------------------------------------------------------- QC helpers
def mad_bounds(x, nmads: float) -> tuple[float, float]:
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    med = np.median(x)
    mad = np.median(np.abs(x - med))
    return float(med - nmads * mad), float(med + nmads * mad)


def expected_doublet_rate(n_cells: int, per_1000: float = 0.008, cap: float = 0.3) -> float:
    return float(min(cap, max(0.005, per_1000 * n_cells / 1000.0)))


def sample_level_table(obs: pd.DataFrame, sample_col: str, cols: list[str]) -> pd.DataFrame:
    """One row per sample; raises if a requested column varies within a sample."""
    cols = [c for c in cols if c in obs.columns and c != sample_col]
    g = obs.groupby(sample_col, observed=True)
    bad = [c for c in cols if (g[c].nunique(dropna=False) > 1).any()]
    if bad:
        raise ValueError(f"columns vary within samples and cannot be sample-level: {bad}")
    return g[cols].first()


# --------------------------------------------------------------------------- PCA diagnostics
def elbow_index(variance_ratio) -> int:
    """Index of max distance to the chord between first and last point (1-based PC number)."""
    y = np.asarray(variance_ratio, float)
    x = np.arange(len(y), dtype=float)
    p1, p2 = np.array([x[0], y[0]]), np.array([x[-1], y[-1]])
    d = p2 - p1
    d /= np.linalg.norm(d)
    vec = np.c_[x, y] - p1
    dist = np.abs(vec[:, 0] * d[1] - vec[:, 1] * d[0])
    return int(np.argmax(dist)) + 1


def spearman_matrix(X: np.ndarray, cov: pd.DataFrame) -> pd.DataFrame:
    """Spearman correlation between columns of X (PCs) and numeric covariates."""
    rx = pd.DataFrame(X).rank().to_numpy(dtype=float)
    rc = cov.rank().to_numpy(dtype=float)
    rx = (rx - rx.mean(0)) / (rx.std(0) + 1e-12)
    rc = (rc - rc.mean(0)) / (rc.std(0) + 1e-12)
    r = rx.T @ rc / rx.shape[0]
    return pd.DataFrame(r, index=[f"PC{i+1}" for i in range(X.shape[1])], columns=cov.columns)


def anova_r2(X: np.ndarray, groups: pd.Series) -> pd.Series:
    """Fraction of variance of each column explained by a categorical grouping."""
    df = pd.DataFrame(X)
    g = groups.astype(str).to_numpy()
    grand = df.mean(0)
    sst = ((df - grand) ** 2).sum(0)
    means = df.groupby(g, observed=True).transform("mean")
    ssb = ((means - grand) ** 2).sum(0)
    r2 = (ssb / sst.replace(0, np.nan)).fillna(0.0)
    r2.index = [f"PC{i+1}" for i in range(X.shape[1])]
    return r2


def gene_family_flag(gene: str, var: pd.DataFrame) -> str:
    flags = []
    for fam in ("mt", "ribo", "hb", "sex"):
        if fam in var.columns and bool(var.loc[gene, fam]):
            flags.append(fam)
    if gene.upper().startswith(("HSP", "DNAJ")) or gene.upper() in STRESS_GENES:
        flags.append("stress")
    if gene.upper() == "MALAT1":
        flags.append("malat1")
    return "|".join(flags)


# --------------------------------------------------------------------------- graph, PHATE, clustering
def phate_embed(adata: ad.AnnData, cfg: dict) -> tuple[np.ndarray, str]:
    """PHATE from the scanpy kNN graph (default) or from the PCA representation (fallback)."""
    import phate  # optional dependency

    pc = cfg["phate"]
    seed, n_jobs = cfg["seed"], cfg["n_jobs"]
    t = pc.get("t", "auto")
    n_landmark = pc.get("n_landmark", 2000)
    if pc.get("mode", "graph") == "graph":
        try:
            conn = sp.csr_matrix(adata.obsp["connectivities"], dtype=np.float64)
            op = phate.PHATE(n_components=2, knn_dist="precomputed_affinity", t=t,
                             n_landmark=n_landmark, n_jobs=n_jobs, random_state=seed, verbose=0)
            emb = op.fit_transform(conn)
            log.info("PHATE computed from the kNN graph (precomputed affinity), t=%s", getattr(op, "optimal_t", t))
            return np.asarray(emb), "graph"
        except Exception as exc:  # pragma: no cover - depends on optional packages
            log.warning("PHATE on the precomputed graph failed (%s); falling back to PCA input", exc)
    rep = cfg["graph"]["use_rep"]
    X = np.asarray(adata.obsm[rep])
    if rep == "X_pca" and cfg["graph"].get("n_pcs"):
        X = X[:, : cfg["graph"]["n_pcs"]]
    op = phate.PHATE(n_components=2, knn=pc.get("knn", 5), decay=pc.get("decay", 40), t=t,
                     n_pca=None, n_landmark=n_landmark, n_jobs=n_jobs, random_state=seed, verbose=0)
    emb = op.fit_transform(X)
    log.info("PHATE computed from %s (knn=%s, decay=%s)", rep, pc.get("knn", 5), pc.get("decay", 40))
    return np.asarray(emb), "pca"


def res_key(r: float) -> str:
    return f"leiden_r{float(r):g}"


def leiden_ladder(adata: ad.AnnData, resolutions, seed: int) -> list[str]:
    keys = []
    for r in resolutions:
        key = res_key(r)
        sc.tl.leiden(adata, resolution=float(r), flavor="igraph", n_iterations=2, directed=False,
                     random_state=seed, key_added=key)
        keys.append(key)
        log.info("%s: %d clusters", key, adata.obs[key].nunique())
    return keys


def transition_table(obs: pd.DataFrame, key_a: str, key_b: str) -> pd.DataFrame:
    ct = pd.crosstab(obs[key_a], obs[key_b])
    return ct.div(ct.sum(1), axis=0)


def cluster_stability(obs: pd.DataFrame, keys: list[str]) -> pd.DataFrame:
    """Mean (over the other resolutions) of the best Jaccard overlap of each cluster."""
    rows = []
    sets = {k: {c: set(obs.index[obs[k] == c]) for c in obs[k].unique()} for k in keys}
    for k in keys:
        for c, members in sets[k].items():
            best = []
            for k2 in keys:
                if k2 == k:
                    continue
                j = max((len(members & m2) / len(members | m2)) for m2 in sets[k2].values())
                best.append(j)
            rows.append({"resolution_key": k, "cluster": c, "n_cells": len(members),
                         "stability": float(np.mean(best)) if best else np.nan})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- plotting
def savefig(fig, path: Path) -> None:
    import matplotlib.pyplot as plt

    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    log.info("figure written to %s", path)


def embedding_figure(adata: ad.AnnData, basis: str, colors: list[str], path: Path, ncols: int = 3) -> None:
    colors = [c for c in colors if c in adata.obs.columns or c in adata.var_names]
    if not colors or f"X_{basis}" not in adata.obsm:
        return
    fig = sc.pl.embedding(adata, basis=basis, color=colors, ncols=ncols, show=False, return_fig=True,
                          legend_loc="on data" if len(colors) == 1 else "right margin")
    savefig(fig, path)


def available(*names) -> list[str]:
    out = []
    for n in names:
        try:
            __import__(n)
            out.append(n)
        except Exception:
            pass
    return out
