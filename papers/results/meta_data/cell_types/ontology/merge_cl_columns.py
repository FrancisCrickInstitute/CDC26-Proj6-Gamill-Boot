"""Add Cell Ontology columns to cell_types_top4.tsv.

Usage: python merge_cl_columns.py <cl-basic.obo> <mappings.tsv> <cell_types_top4.tsv> <out.tsv>

`harmonised_class` is the first of HARMONISED_CLASSES that is the mapped term or
one of its is_a ancestors, so labels from different studies can be compared at
one level. Rows mapped to sssom:NoTermFound get no class.
"""

from __future__ import annotations

import csv
import re
import sys

HARMONISED_CLASSES = [
    ("CL:0000679", "glutamatergic neuron"),
    ("CL:0011005", "GABAergic interneuron"),
    ("CL:0000127", "astrocyte"),
    ("CL:0000129", "microglial cell"),
    ("CL:0000128", "oligodendrocyte"),
    ("CL:0002453", "oligodendrocyte precursor cell"),
    ("CL:0000115", "endothelial cell"),
    ("CL:0000669", "pericyte"),
    ("CL:0000192", "smooth muscle cell"),
    ("CL:0000057", "fibroblast"),
    ("CL:0000084", "T cell"),
    ("CL:0000065", "ependymal cell"),
    ("CL:4023072", "brain vascular cell"),
]

obo, mappings, extraction, out = sys.argv[1:5]

is_a: dict[str, list[str]] = {}
for stanza in open(obo, encoding="utf-8").read().split("\n[Term]\n")[1:]:
    stanza = stanza.split("\n[")[0]
    tid = re.search(r"^id: (\S+)", stanza, re.M)
    if tid:
        is_a[tid.group(1)] = re.findall(r"^is_a: (\S+)", stanza, re.M)


def lineage(tid: str) -> set[str]:
    seen, stack = {tid}, list(is_a.get(tid, []))
    while stack:
        cur = stack.pop()
        if cur not in seen:
            seen.add(cur)
            stack.extend(is_a.get(cur, []))
    return seen


maps = list(csv.DictReader(open(mappings, encoding="utf-8"), delimiter="\t"))
rows = list(csv.DictReader(open(extraction, encoding="utf-8"), delimiter="\t"))
if len(maps) != len(rows):
    raise SystemExit(f"row count differs: {len(maps)} mappings vs {len(rows)} extraction rows")

cols = list(rows[0]) + ["cl_id", "cl_label", "mapping_predicate", "mapping_confidence", "mapping_status",
                        "harmonised_class_id", "harmonised_class"]
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(cols)
    for row, m in zip(rows, maps):
        if row["cell_type_label"] != m["subject_label"]:
            raise SystemExit(f"row order differs at {row['cell_type_label']!r} / {m['subject_label']!r}")
        hid, hlabel = "", ""
        if m["object_id"].startswith("CL:"):
            anc = lineage(m["object_id"])
            hid, hlabel = next(((i, n) for i, n in HARMONISED_CLASSES if i in anc), ("", "unclassified"))
        w.writerow([row[c] for c in rows[0]] + [m["object_id"], m["object_label"], m["predicate_id"],
                                                 m["confidence"], m["status"], hid, hlabel])
print(f"wrote {len(rows)} rows to {out}")
