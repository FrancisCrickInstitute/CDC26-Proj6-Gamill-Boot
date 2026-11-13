"""F6 step 00d: gene categories used for exclusion (step 3) and for grouping genes that differ (step 8).

Per Ensembl ID found in any study's genes.tsv (from 01_pseudobulk.py):
  chrom_xy  HGNC location on X or Y (pseudoautosomal included)
  mito      HGNC location "mitochondria", or symbol starting "MT-"
  ribo      HGNC gene group L or S ribosomal proteins, or mitochondrial ribosomal proteins
  ieg       symbol in ref/ieg_stress_genes.tsv (immediate-early, stress, heat-shock)
HGNC is matched on Ensembl ID, then on approved symbol. Unmatched genes get False everywhere
and are counted in the summary.
"""
import argparse
import glob
import json

import pandas as pd

RIBO_GROUPS = {"l ribosomal proteins", "s ribosomal proteins", "mitochondrial ribosomal proteins",
               "large subunit mitochondrial ribosomal proteins", "small subunit mitochondrial ribosomal proteins"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pbdir", required=True)
    ap.add_argument("--hgnc", required=True)
    ap.add_argument("--ieg", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    genes = pd.concat([pd.read_csv(f, sep="\t", keep_default_na=False)[["ensembl", "symbol"]]
                       for f in glob.glob(f"{args.pbdir}/*/genes.tsv")]).drop_duplicates("ensembl")
    h = pd.read_csv(args.hgnc, sep="\t", keep_default_na=False, dtype=str, low_memory=False)
    h["chrom_xy"] = h.location.str.match(r"^(X|Y)")
    h["mito"] = h.location.str.lower().eq("mitochondria")
    h["ribo"] = h.gene_group.apply(lambda s: any(x.strip().strip('"').lower() in RIBO_GROUPS for x in s.split("|")))
    by_ens = h[h.ensembl_gene_id != ""].drop_duplicates("ensembl_gene_id").set_index("ensembl_gene_id")
    by_sym = h.drop_duplicates("symbol").set_index("symbol")
    ieg = set(pd.read_csv(args.ieg, sep="\t").symbol)
    rows = []
    n_ens = n_sym = 0
    for e, s in zip(genes.ensembl, genes.symbol):
        if e in by_ens.index:
            r = by_ens.loc[e]
            n_ens += 1
        elif s in by_sym.index:
            r = by_sym.loc[s]
            n_sym += 1
        else:
            r = None
        rows.append({"ensembl": e, "symbol": s, "hgnc_match": "ensembl" if r is not None and e in by_ens.index else ("symbol" if r is not None else ""),
                     "location": r.location if r is not None else "",
                     "chrom_xy": bool(r.chrom_xy) if r is not None else False,
                     "mito": (bool(r.mito) if r is not None else False) or s.startswith("MT-"),
                     "ribo": bool(r.ribo) if r is not None else False,
                     "ieg": s in ieg})
    out = pd.DataFrame(rows)
    out.to_csv(args.out, sep="\t", index=False)
    print(json.dumps({"n_genes": len(out), "matched_ensembl": n_ens, "matched_symbol": n_sym,
                      "unmatched": int((out.hgnc_match == "").sum()), "chrom_xy": int(out.chrom_xy.sum()),
                      "mito": int(out.mito.sum()), "ribo": int(out.ribo.sum()), "ieg": int(out.ieg.sum())}))


if __name__ == "__main__":
    main()
