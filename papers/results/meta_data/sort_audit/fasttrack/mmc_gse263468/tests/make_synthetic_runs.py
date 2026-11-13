#!/usr/bin/env python
"""Write fake cell_type_mapper outputs (verbose CSV + extended JSON) for the synthetic query files, so that
03_assemble.py and 04_independence.py can be tested on the Mac.

Usage: python make_synthetic_runs.py <test_dir>
  expects <test_dir>/q_sorted.cells.txt.gz, q_unsorted.cells.txt.gz, q_sub.cells.txt.gz
"""
import gzip
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

T = Path(sys.argv[1])
tax = pd.DataFrame({
    "CCN20230505_CLAS_label": ["C1", "C1", "C2", "C2"],
    "CCN20230505_CLAS_name": ["Neuronal: Glutamatergic", "Neuronal: Glutamatergic", "Non-neuronal and Non-neural",
                              "Non-neuronal and Non-neural"],
    "CCN20230505_SUBC_label": ["S1", "S1", "S2", "S3"],
    "CCN20230505_SUBC_name": ["L2/3 IT", "L2/3 IT", "Astrocyte", "VLMC"],
    "CCN20230505_SUPT_label": ["P1", "P2", "P3", "P4"],
    "CCN20230505_SUPT_name": ["L2/3 IT_1", "L2/3 IT_2", "Astro_1", "VLMC_1"],
    "CCN20230505_SUPT_alias": ["L2/3 IT_1", "L2/3 IT_2", "Astro_1", "VLMC_1"]})
(T / "precheck").mkdir(exist_ok=True)
tax.to_csv(T / "precheck/taxonomy_sea_ad_mtg.tsv", sep="\t", index=False)
pd.DataFrame({"class": tax["CCN20230505_CLAS_name"], "subclass": tax["CCN20230505_SUBC_name"],
              "supertype": tax["CCN20230505_SUPT_name"],
              "broad_class": ["excitatory_neuron", "excitatory_neuron", "astrocyte", "fibroblast"],
              "broad_class_from_subclass_only": ["excitatory_neuron", "excitatory_neuron", "astrocyte", "fibroblast"],
              "basis": ["test"] * 4}).to_csv(T / "supertype_to_broad.tsv", sep="\t", index=False)

HEADER = ('# metadata = mapping.json\n# taxonomy hierarchy = ["CCN20230505_CLAS", "CCN20230505_SUBC", '
          '"CCN20230505_SUPT"]\n# readable taxonomy hierarchy = ["class", "subclass", "supertype"]\n'
          "# algorithm: 'hierarchical'; codebase: http://github.com/AllenInstitute/cell_type_mapper; version: 1.7.5\n")


def write_run(run, cells, seed, flip=0.0):
    rng = np.random.default_rng(seed)
    base = np.random.default_rng(99)
    idx = {c: base.integers(0, 4) for c in cells}
    rows = []
    for c in cells:
        i = idx[c]
        if rng.random() < flip:
            i = (i + 1) % 4
        t = tax.iloc[i]
        r = {"cell_id": c}
        for lv, code in (("class", "CLAS"), ("subclass", "SUBC"), ("supertype", "SUPT")):
            r[f"{lv}_label"] = t[f"CCN20230505_{code}_label"]
            r[f"{lv}_name"] = t[f"CCN20230505_{code}_name"]
            if lv == "supertype":
                r["supertype_alias"] = t["CCN20230505_SUPT_alias"]
            p = rng.uniform(0.6, 1.0)
            r[f"{lv}_bootstrapping_probability"] = p
            r[f"{lv}_aggregate_probability"] = p * 0.9
            r[f"{lv}_correlation_coefficient"] = rng.uniform(0.2, 0.9)  # as cell_type_mapper 1.7.5 names it
        rows.append(r)
    d = Path(run)
    d.mkdir(parents=True, exist_ok=True)
    with open(d / "mapping.csv", "w") as fh:
        fh.write(HEADER)
    pd.DataFrame(rows).to_csv(d / "mapping.csv", mode="a", index=False, float_format="%.4f")
    json.dump({"results": [], "marker_genes": {"None": ["ENSG1", "ENSG2"], "CCN20230505_CLAS/C1": ["ENSG3"]}},
              open(d / "mapping.json", "w"))


def cells(name):
    with gzip.open(T / f"{name}.cells.txt.gz", "rt") as fh:
        return [x for x in fh.read().split("\n") if x]


write_run(T / "runs/neun_sorted", cells("q_sorted"), 0)
write_run(T / "runs/unsorted", cells("q_unsorted"), 1)
write_run(T / "runs/sub0", cells("q_sub"), 2, flip=0.05)
write_run(T / "runs/sub1", cells("q_sub"), 3, flip=0.1)
write_run(T / "runs/sub0r", cells("q_sub"), 2, flip=0.05)
print("ok")
