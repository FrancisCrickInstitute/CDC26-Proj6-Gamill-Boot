#!/usr/bin/env python3
"""Write the synthetic demo tables for celltype-concordance.

Nothing here is real data: six invented donors, invented barcodes, and label
strings chosen so that every answer is known in closed form. The planted truth
is written to synthetic_truth.json and asserted by the test suite.

    python skills/celltype-concordance/examples/make_synthetic_demo.py

Planted differences between the "author" labels and "our" labels:

* rename only        Astrocytes/Astro, Microglia/Micro, OPCs/OPC ... must agree after mapping
* resolution only    the authors' astrocytes map to a finer term than ours; our
                     L2/3 IT and L5 ET are finer than the authors' excitatory neurons
* a real swap        exactly 10% of the authors' oligodendrocytes are OPC to us
                     (2, 6, 8, 4, 10 and 2 cells in the six donors)
* removed by our QC  one microglial and two excitatory cells per donor are absent from our table
* a doublet cluster  two astrocytes in each of donors D1 and D3 are "Doublet" to us
* unlabelled         one cell in donor D2 has no author label
* not a cell type    two cells in donor D4 are "Unassigned" to the authors
* no CL term         three microglia in donor D6 are "Cluster_17" to us
* unreviewed mapping the authors' "In_PVALB : LHX6-PVALB" is left without a curation
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DONORS = {"D1": (1, ["S1"]), "D2": (1, ["S2"]), "D3": (2, ["S3a", "S3b"]), "D4": (1, ["S4"]),
          "D5": (2, ["S5a", "S5b"]), "D6": (1, ["S6"])}
OLIGO_SWAPS = {"D1": 2, "D2": 6, "D3": 8, "D4": 4, "D5": 10, "D6": 2}
SUPPLIED_CL = {"Astro": "CL:0000127", "Micro": "CL:0000129", "Oligo": "CL:0000128", "OPC": "CL:0002453",
               "Sst": "CL:4023017", "Pvalb": "CL:4023018", "L2/3 IT": "CL:4030059", "L5 ET": "CL:4023041",
               "Doublet": "unmapped", "Cluster_17": "unmapped"}
BASES = "ACGT"


def barcode(i: int) -> str:
    out = []
    for _ in range(12):
        out.append(BASES[i % 4])
        i //= 4
    return "".join(out)


def build() -> tuple[list[dict], list[dict], list[str]]:
    author, ours, extra_ours = [], [], []
    n = 0

    def add(donor, samples, major, subtype, our_class, our_subclass, *, in_ours=True):
        nonlocal n
        sample = samples[n % len(samples)]
        cell = f"SYN:{barcode(n)}-{sample}"
        n += 1
        author.append({"cell_id": cell, "sample": sample, "donor": donor, "author_major": major,
                       "author_subtype": subtype})
        if in_ours:
            ours.append({"cell_id": cell, "our_class": our_class, "our_subclass": our_subclass,
                         "our_subclass_CL_ID": SUPPLIED_CL[our_subclass]})

    for donor, (f, samples) in DONORS.items():
        doublets = 2 if donor in ("D1", "D3") else 0
        for i in range(20 * f):
            lab = "Doublet" if i < doublets else "Astro"
            add(donor, samples, "Astrocytes", "Astrocytes", lab, lab)
        unmapped = 3 if donor == "D6" else 0
        for i in range(10 * f):
            lab = "Cluster_17" if 1 <= i <= unmapped else "Micro"
            add(donor, samples, "Microglia", "Microglia", lab, lab, in_ours=i != 0)
        for i in range(40 * f):
            lab = "OPC" if i < OLIGO_SWAPS[donor] else "Oligo"
            add(donor, samples, "Oligodendrocytes", "Oligodendrocytes", lab, lab)
        for _ in range(10 * f):
            add(donor, samples, "OPCs", "OPCs", "OPC", "OPC")
        for i in range(10 * f):
            sst = i < 6 * f
            add(donor, samples, "Inhibitory neurons", "In_SST : LHX6-SST" if sst else "In_PVALB : LHX6-PVALB",
                "Inh", "Sst" if sst else "Pvalb")
        for i in range(30 * f):
            add(donor, samples, "Excitatory neurons", "Excitatory neurons", "Exc",
                "L2/3 IT" if i < 20 * f else "L5 ET", in_ours=i >= 2)
        if donor == "D2":
            add(donor, samples, "", "", "Astro", "Astro")
        if donor == "D4":
            for _ in range(2):
                add(donor, samples, "Unassigned", "Unassigned", "Oligo", "Oligo")
    for i in range(5):  # cells we kept that the authors did not publish
        cell = f"SYN:{barcode(5000 + i)}-S1"
        ours.append({"cell_id": cell, "our_class": "Oligo", "our_subclass": "Oligo",
                     "our_subclass_CL_ID": SUPPLIED_CL["Oligo"]})
        extra_ours.append(cell)
    return author, ours, extra_ours


def write(path: Path, rows: list[dict], header: str = "") -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        if header:
            fh.write(header)
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    author, ours, extra = build()
    note = "# SYNTHETIC demo data for celltype-concordance: invented donors, barcodes and labels\n"
    write(HERE / "synthetic_author_labels.tsv", author, note)
    write(HERE / "synthetic_our_labels.tsv", ours, note)
    ids = [r["cell_id"] for r in author] + extra
    (HERE / "synthetic_our_input_cells.txt").write_text("\n".join(ids) + "\n", encoding="utf-8")
    truth = {
        "author_cells": len(author), "our_cells": len(ours), "our_cells_not_in_author": len(extra),
        "status": {"compared": 935, "no_author_label": 1, "author_label_not_a_cell_type": 2,
                   "removed_by_our_qc": 18, "our_doublet_or_low_quality": 4, "no_cl_term_ours": 3},
        "swap": {"author": "Oligodendrocytes", "ours": "OPC", "cells": 32, "of": 320},
        "fine_both_labelled": {
            "CL:0000127": [156, 156], "CL:0000129": [71, 71], "CL:0000128": [288, 320],
            "CL:0002453": [80, 112], "CL:4023017": [48, 48], "CL:4023018": [32, 32], "CL:0000679": [228, 228]},
        "fine_all_author_labelled": {
            "CL:0000127": [156, 160], "CL:0000129": [71, 80], "CL:0000128": [288, 320],
            "CL:0002453": [80, 112], "CL:4023017": [48, 48], "CL:4023018": [32, 32], "CL:0000679": [228, 240]},
        "broad_both_labelled": {
            "CL:0000127": [156, 156], "CL:0000129": [71, 71], "CL:0000128": [288, 320],
            "CL:0002453": [80, 112], "CL:0011005": [80, 80], "CL:0000679": [228, 228]},
        "agreement_both_labelled": [903, 935], "agreement_all_author_labelled": [903, 960],
        "agreement_accepted_mappings_only": [871, 903],
        "oligodendrocyte_per_donor": {"agree": [38, 34, 72, 36, 70, 38], "union": [40, 40, 80, 40, 80, 40]},
    }
    (HERE / "synthetic_truth.json").write_text(json.dumps(truth, indent=2) + "\n", encoding="utf-8")
    print(f"{len(author)} author cells, {len(ours)} of ours")


if __name__ == "__main__":
    main()
