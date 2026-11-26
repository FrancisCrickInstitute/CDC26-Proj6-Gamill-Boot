"""Write obs-only copies of every stage `.h5ad` in an agent run.

    python extract_obs.py <run dir> <out dir>

For each `<run dir>/objects/**/<name>.h5ad` this writes `<out dir>/objects/**/<name>.obs.h5ad`,
an AnnData with the source's `obs` and no X, layers, obsm or obsp, so the evaluation harness can
fetch a few hundred MB instead of tens of GB. `uns["rank_genes_groups"]` is kept when present.
The source is opened backed (read-only) and never modified. Existing outputs are skipped.
"""

import sys
from pathlib import Path

import anndata as ad


def main(run: Path, out: Path) -> None:
    for src in sorted(run.glob("objects/**/*.h5ad")):
        dst = out / src.relative_to(run).with_suffix(".obs.h5ad")
        if dst.exists():
            print(f"skip {dst}", flush=True)
            continue
        adata = ad.read_h5ad(src, backed="r")
        uns = {"rank_genes_groups": adata.uns["rank_genes_groups"]} if "rank_genes_groups" in adata.uns else {}
        dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_name(dst.name.replace(".obs.h5ad", ".obs.partial.h5ad"))
        ad.AnnData(obs=adata.obs.copy(), uns=uns).write_h5ad(tmp)
        tmp.rename(dst)
        adata.file.close()
        print(f"{src} -> {dst} n_obs={adata.n_obs} obs={list(adata.obs.columns)} uns_rgg={bool(uns)}", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
