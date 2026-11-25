"""Pseudobulk differential expression with decoupler 2.x + PyDESeq2.

One cell type at a time, sample as the unit of replication, raw counts summed per
sample x cell type. See references/07-differential-expression.md for the reasoning.

Command line
------------
    python pseudobulk_pydeseq2.py adata.h5ad --cell-type "T cell" \
        --sample-col sample --group-col cell_type --condition-col condition \
        --contrast disease control --covariates sex batch --out results/

Or import `run_pseudobulk_de(...)` from a notebook.

Requirements: scanpy, anndata, decoupler>=2.0, pydeseq2>=0.5 (formula-string design).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def make_pseudobulk(adata, sample_col: str, group_col: str, layer: str = "counts",
                    min_cells: int = 10, min_counts: int = 1000):
    """Sum raw counts per sample x group and drop small pseudobulks."""
    import decoupler as dc
    if layer not in adata.layers:
        raise KeyError(f"layer {layer!r} not found; raw integer counts are required")
    pdata = dc.pp.pseudobulk(adata, sample_col=sample_col, groups_col=group_col,
                             layer=layer, mode="sum")
    dc.pp.filter_samples(pdata, min_cells=min_cells, min_counts=min_counts)
    return pdata


def run_pseudobulk_de(pdata, cell_type: str, group_col: str, condition_col: str,
                      contrast: tuple[str, str], covariates: list[str] | None = None,
                      min_count: int = 10, min_total_count: int = 15,
                      min_prop_expr: float = 0.1, min_smpls: int = 2,
                      n_cpus: int = 4, shrink: bool = True):
    """DESeq2 (PyDESeq2) on one cell type's pseudobulks. Returns a results DataFrame."""
    import decoupler as dc
    from pydeseq2.dds import DeseqDataSet, DefaultInference
    from pydeseq2.ds import DeseqStats

    import numpy as np
    import pandas as pd

    sub = pdata[(pdata.obs[group_col] == cell_type)
                & pdata.obs[condition_col].isin(contrast)].copy()
    n_per_group = sub.obs[condition_col].astype(str).value_counts()
    print(f"[{cell_type}] pseudobulks per condition:\n{n_per_group.to_string()}")
    for lvl in contrast:
        if n_per_group.get(lvl, 0) < 2:
            raise ValueError(f"{cell_type}: fewer than 2 pseudobulks for {lvl!r}; "
                             "inference is not possible. Report descriptively only.")
    if (n_per_group[list(contrast)] < 3).any():
        print(f"[{cell_type}] WARNING: fewer than 3 replicates in a group; only large "
              "effects are detectable. State this in the report.")
    # Reference level first: pydeseq2 takes the first category as the reference, so the
    # coefficient is always named "<condition>[T.<test>]".
    sub.obs[condition_col] = pd.Categorical(sub.obs[condition_col].astype(str),
                                            categories=[contrast[1], contrast[0]])
    n_cells_col = "psbulk_n_cells" if "psbulk_n_cells" in sub.obs else None

    dc.pp.filter_by_expr(sub, group=condition_col, min_count=min_count,
                         min_total_count=min_total_count, large_n=10, min_prop=0.7)
    dc.pp.filter_by_prop(sub, min_prop=min_prop_expr, min_smpls=min_smpls)
    print(f"[{cell_type}] genes retained after filtering: {sub.n_vars}")

    covariates = covariates or []
    for cv in list(covariates):
        if sub.obs[cv].nunique() < 2:
            print(f"[{cell_type}] covariate {cv!r} is constant; dropped")
            covariates.remove(cv)
    design = "~ " + " + ".join(covariates + [condition_col])
    inference = DefaultInference(n_cpus=n_cpus)
    dds = DeseqDataSet(adata=sub, design=design, refit_cooks=True, inference=inference)
    X = np.asarray(dds.obsm["design_matrix"], dtype=float)
    if np.linalg.matrix_rank(X) < X.shape[1]:
        raise ValueError(f"{cell_type}: design {design!r} is not of full rank: a covariate is "
                         "confounded with the condition and cannot be separated.")
    dds.deseq2()
    st = DeseqStats(dds, contrast=[condition_col, contrast[0], contrast[1]], alpha=0.05,
                    cooks_filter=True, independent_filter=True, inference=inference)
    st.summary()
    res = st.results_df.copy()
    if shrink:
        coef = f"{condition_col}[T.{contrast[0]}]"
        cols = list(dds.obsm["design_matrix"].columns)
        if coef not in cols:
            raise RuntimeError(f"coefficient {coef!r} not in design matrix columns {cols}")
        st.lfc_shrink(coeff=coef)
        res["log2FoldChange_shrunk"] = st.results_df["log2FoldChange"]
    res.insert(0, "cell_type", cell_type)
    res["design"] = design
    for lvl in contrast:
        res["n_samples_" + lvl] = int(n_per_group.get(lvl, 0))
        if n_cells_col:
            v = sub.obs.loc[sub.obs[condition_col] == lvl, n_cells_col]
            res["n_cells_min_median_" + lvl] = f"{int(v.min())}/{int(v.median())}"
    return res.sort_values("padj")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("h5ad")
    p.add_argument("--cell-type", required=True, nargs="+",
                   help="one or more labels in --group-col ('all' for every label)")
    p.add_argument("--sample-col", default="sample")
    p.add_argument("--group-col", default="cell_type")
    p.add_argument("--condition-col", default="condition")
    p.add_argument("--contrast", nargs=2, required=True, metavar=("TEST", "REFERENCE"))
    p.add_argument("--covariates", nargs="*", default=[])
    p.add_argument("--layer", default="counts")
    p.add_argument("--min-cells", type=int, default=10)
    p.add_argument("--min-counts", type=int, default=1000)
    p.add_argument("--n-cpus", type=int, default=4)
    p.add_argument("--out", default="de_results")
    a = p.parse_args(argv)

    import anndata as ad
    adata = ad.read_h5ad(a.h5ad)
    pdata = make_pseudobulk(adata, a.sample_col, a.group_col, a.layer, a.min_cells, a.min_counts)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    pdata.write_h5ad(out / "pseudobulk.h5ad")
    labels = (pdata.obs[a.group_col].unique().tolist() if a.cell_type == ["all"] else a.cell_type)
    for ct in labels:
        try:
            res = run_pseudobulk_de(pdata, ct, a.group_col, a.condition_col,
                                    tuple(a.contrast), a.covariates, n_cpus=a.n_cpus)
        except ValueError as e:
            print(e, file=sys.stderr); continue
        safe = "".join(c if c.isalnum() else "_" for c in ct)
        res.to_csv(out / f"de_{safe}_{a.contrast[0]}_vs_{a.contrast[1]}.csv")
        print(f"[{ct}] DE genes at padj<0.05: {(res['padj'] < 0.05).sum()}")


if __name__ == "__main__":
    main()
