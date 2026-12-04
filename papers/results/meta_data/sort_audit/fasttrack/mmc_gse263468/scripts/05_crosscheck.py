#!/usr/bin/env python
"""F2 step 5: two cross-checks that read no labels from other sources.

1. Join keys: is the set of cell_key in labels.tsv.gz the same as the cell_id set of our Azimuth table
   for GSE263468 (only its cell_id column is read)?
2. Markers: how do the marker genes of our runs compare with those of the custom team's GSE263468 run
   (same tool, settings and reference; their query had 43,692 genes after their gene QC)?

Usage: python 05_crosscheck.py --labels labels.tsv.gz --azimuth A.csv.gz --ours runs/neun_sorted \
         --team-run <team mapping dir> --out crosscheck.json
"""
import argparse
import json
from pathlib import Path

import pandas as pd


def markers(run_dir):
    with open(Path(run_dir) / "mapping.json") as fh:
        blob = json.load(fh)
    mk = blob.get("marker_genes") or blob.get("metadata", {}).get("marker_genes") or {}
    return {k: set(v) for k, v in mk.items() if isinstance(v, list)}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--labels", required=True)
    ap.add_argument("--azimuth", required=True)
    ap.add_argument("--ours", required=True)
    ap.add_argument("--team-run", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    res = {}

    keys = set(pd.read_csv(a.labels, sep="\t", usecols=["cell_key"], dtype=str, keep_default_na=False)["cell_key"])
    az = set(pd.read_csv(a.azimuth, usecols=["cell_id"], dtype=str, keep_default_na=False)["cell_id"])
    res["labels_n_keys"] = len(keys)
    res["azimuth_n_ids"] = len(az)
    res["keys_equal_azimuth_ids"] = keys == az
    res["n_in_labels_not_azimuth"] = len(keys - az)
    res["n_in_azimuth_not_labels"] = len(az - keys)

    ours, team = markers(a.ours), markers(a.team_run)
    ou, tu = set().union(*ours.values()), set().union(*team.values())
    res["parent_nodes_ours"] = len(ours)
    res["parent_nodes_team"] = len(team)
    res["distinct_markers_ours"] = len(ou)
    res["distinct_markers_team"] = len(tu)
    res["distinct_markers_shared"] = len(ou & tu)
    res["jaccard_distinct_markers"] = len(ou & tu) / len(ou | tu) if (ou | tu) else None
    per_node = []
    for node in sorted(set(ours) | set(team)):
        o, t = ours.get(node, set()), team.get(node, set())
        per_node.append({"node": node, "n_ours": len(o), "n_team": len(t), "n_shared": len(o & t),
                         "jaccard": len(o & t) / len(o | t) if (o | t) else None})
    pn = pd.DataFrame(per_node)
    pn.to_csv(Path(a.out).with_suffix(".markers_per_node.tsv"), sep="\t", index=False, float_format="%.4f")
    res["per_node_jaccard_median"] = float(pn["jaccard"].dropna().median())
    res["per_node_jaccard_min"] = float(pn["jaccard"].dropna().min())
    Path(a.out).write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
