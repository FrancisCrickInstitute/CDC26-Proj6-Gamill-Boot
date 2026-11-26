#!/usr/bin/env python3
"""Score DE claims against rerun DE results.

Usage:
  score_claims.py claims.csv de_results.csv --celltype-map map.csv \
      [--alpha 0.05] [--min-abs-logfc 0] [--out verdicts.csv]

claims.csv needs: claim_id, gene, cell_type, direction (up/down), comparison
de_results.csv needs: gene, cell_type, logFC, padj (optionally comparison, pval, method)
celltype_map.csv: paper_label,data_label (unmapped labels are matched verbatim)
"""
import argparse
import sys

import pandas as pd


def norm(s):
    return str(s).strip().lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("claims")
    ap.add_argument("de_results")
    ap.add_argument("--celltype-map")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--min-abs-logfc", type=float, default=0.0)
    ap.add_argument("--out", default="verdicts.csv")
    a = ap.parse_args()

    claims = pd.read_csv(a.claims, dtype=str).fillna("")
    de = pd.read_csv(a.de_results)
    for col in ["gene", "cell_type", "logFC", "padj"]:
        if col not in de.columns:
            sys.exit(f"de_results is missing column '{col}'")

    ct_map = {}
    if a.celltype_map:
        m = pd.read_csv(a.celltype_map, dtype=str).fillna("")
        ct_map = {norm(r.paper_label): r.data_label for r in m.itertuples()}

    de["_gene"] = de["gene"].map(norm)
    de["_ct"] = de["cell_type"].map(norm)
    has_comp = "comparison" in de.columns
    if has_comp:
        de["_comp"] = de["comparison"].map(norm)

    rows = []
    for c in claims.itertuples():
        data_ct = ct_map.get(norm(c.cell_type), c.cell_type)
        out = dict(claim_id=c.claim_id, gene=c.gene, paper_cell_type=c.cell_type,
                   data_cell_type=data_ct, claimed_direction=c.direction,
                   comparison=c.comparison, observed_logFC="", observed_padj="",
                   observed_direction="", verdict="", reason="")
        direction = norm(c.direction)
        if direction not in ("up", "down"):
            out.update(verdict="untestable", reason=f"direction '{c.direction}' is not up/down")
            rows.append(out); continue

        sub = de[de["_ct"] == norm(data_ct)]
        if sub.empty:
            out.update(verdict="untestable", reason="cell type not in DE results")
            rows.append(out); continue
        if has_comp and c.comparison:
            s2 = sub[sub["_comp"] == norm(c.comparison)]
            if s2.empty:
                out.update(verdict="untestable", reason="comparison not in DE results for this cell type")
                rows.append(out); continue
            sub = s2
        hit = sub[sub["_gene"] == norm(c.gene)]
        if hit.empty:
            out.update(verdict="untestable", reason="gene not tested in this cell type")
            rows.append(out); continue
        if len(hit) > 1:
            out["reason"] = f"{len(hit)} matching rows; used first"
        h = hit.iloc[0]
        lfc, padj = float(h["logFC"]), float(h["padj"])
        obs = "up" if lfc > 0 else "down" if lfc < 0 else "none"
        sig = (padj < a.alpha) and (abs(lfc) >= a.min_abs_logfc)
        same = obs == direction
        if same and sig:
            v = "reproduced"
        elif same:
            v = "direction_only"
        elif sig:
            v = "contradicted"
        else:
            v = "not_reproduced"
        out.update(observed_logFC=lfc, observed_padj=padj, observed_direction=obs, verdict=v)
        rows.append(out)

    res = pd.DataFrame(rows)
    res.to_csv(a.out, index=False)
    counts = res["verdict"].value_counts()
    print(f"Scored {len(res)} claims (alpha={a.alpha}, min|logFC|={a.min_abs_logfc}) -> {a.out}")
    for k in ["reproduced", "direction_only", "not_reproduced", "contradicted", "untestable"]:
        print(f"  {k:15s} {counts.get(k, 0)}")


if __name__ == "__main__":
    main()
