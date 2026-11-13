#!/usr/bin/env python
"""F2 step 0: check the environment and the reference before mapping.

Records the cell_type_mapper version, checks that the SEA-AD MTG reference named in the brief is the
same file the custom team mapped with, writes the taxonomy (class > subclass > supertype) and counts
how many of the prepared object's genes the reference knows. Reads var and the reference only:
no cell metadata.

Usage: python 00_precheck.py --prepared P --ref-stats R --ref-stats-team R2 --team-query Q --outdir D
"""
import argparse
import hashlib
import importlib.metadata as im
import json
import platform
import sys
from pathlib import Path

import anndata as ad
import h5py
import numpy as np
import pandas as pd


def md5(path, block=1 << 24):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        while chunk := fh.read(block):
            h.update(chunk)
    return h.hexdigest()


def read_var_index(path):
    with h5py.File(path, "r") as h:
        var = ad.io.read_elem(h["var"])
    return var


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prepared", required=True)
    ap.add_argument("--ref-stats", required=True)
    ap.add_argument("--ref-stats-team", required=True)
    ap.add_argument("--team-query", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)

    info = {"python": sys.version, "platform": platform.platform(), "executable": sys.executable}
    for pkg in ("cell_type_mapper", "anndata", "h5py", "numpy", "scipy", "pandas"):
        try:
            info[pkg] = im.version(pkg)
        except im.PackageNotFoundError:
            info[pkg] = None
    try:
        direct = im.distribution("cell_type_mapper").read_text("direct_url.json")
        info["cell_type_mapper_source"] = json.loads(direct) if direct else None
    except Exception as exc:  # noqa: BLE001
        info["cell_type_mapper_source"] = f"unavailable: {exc}"

    info["ref_stats"] = a.ref_stats
    info["ref_stats_md5"] = md5(a.ref_stats)
    info["ref_stats_team_run"] = a.ref_stats_team
    info["ref_stats_team_run_md5"] = md5(a.ref_stats_team) if Path(a.ref_stats_team).exists() else None
    info["ref_stats_identical_to_team_run"] = info["ref_stats_md5"] == info["ref_stats_team_run_md5"]

    with h5py.File(a.ref_stats, "r") as h:
        keys = list(h.keys())
        tree = json.loads(h["taxonomy_tree"][()].decode("utf-8"))
        ref_genes = json.loads(h["col_names"][()].decode("utf-8"))
    info["ref_stats_keys"] = keys
    info["n_reference_genes"] = len(ref_genes)
    hier = tree["hierarchy"]
    info["hierarchy"] = hier
    names = tree.get("name_mapper", {})

    def nm(level, label, key="name"):
        return names.get(level, {}).get(label, {}).get(key, label)

    # taxonomy table, one row per leaf
    parent_of = {}
    for i in range(len(hier) - 1):
        for parent, children in tree[hier[i]].items():
            for c in children:
                parent_of[(hier[i + 1], c)] = parent
    leaf = hier[-1]
    rows = []
    for parent, children in tree[hier[-2]].items():
        for c in children:
            row = {}
            node, level = c, leaf
            chain = {}
            while True:
                chain[level] = node
                if (level, node) not in parent_of:
                    break
                node = parent_of[(level, node)]
                level = hier[hier.index(level) - 1]
            for lv in hier:
                row[f"{lv}_label"] = chain.get(lv)
                row[f"{lv}_name"] = nm(lv, chain.get(lv))
            row[f"{leaf}_alias"] = nm(leaf, c, "alias")
            rows.append(row)
    tax = pd.DataFrame(rows).sort_values([f"{lv}_label" for lv in hier])
    tax.to_csv(out / "taxonomy_sea_ad_mtg.tsv", sep="\t", index=False)
    info["n_nodes_per_level"] = {lv: int(tax[f"{lv}_label"].nunique()) for lv in hier}

    # genes
    var = read_var_index(a.prepared)
    ens = var["ensembl_id"].astype(str).str.replace(r"\.\d+$", "", regex=True)
    ok = ens.str.startswith("ENSG") & ~ens.duplicated(keep="first")
    q = pd.Index(ens[ok].to_numpy())
    rg = pd.Index(ref_genes)
    info["prepared_n_genes"] = int(len(var))
    info["prepared_var_columns"] = list(var.columns)
    info["prepared_n_ensembl_unique"] = int(ok.sum())
    info["prepared_index_equals_ensembl_id"] = bool((pd.Index(var.index.astype(str)) == pd.Index(ens.to_numpy())).all())
    info["query_genes_in_reference"] = int(q.isin(rg).sum())
    info["reference_genes_absent_from_query"] = int((~rg.isin(q)).sum())

    if Path(a.team_query).exists():
        tv = read_var_index(a.team_query)
        tq = pd.Index(tv.index.astype(str))
        info["team_query_n_genes"] = int(len(tq))
        info["team_query_genes_in_reference"] = int(tq.isin(rg).sum())
        info["team_query_subset_of_ours"] = bool(tq.isin(q).all())
        info["reference_genes_ours_not_team"] = int((q.isin(rg) & ~q.isin(tq)).sum())
        pd.Series(sorted(set(q[q.isin(rg)]) - set(tq)), name="ensembl_id").to_csv(
            out / "reference_genes_in_our_query_not_in_team_query.tsv", sep="\t", index=False)

    (out / "precheck.json").write_text(json.dumps(info, indent=2, default=str))
    print(json.dumps({k: v for k, v in info.items() if k != "ref_stats_keys"}, indent=2, default=str))
    print(tax.to_string(index=False))


if __name__ == "__main__":
    main()
