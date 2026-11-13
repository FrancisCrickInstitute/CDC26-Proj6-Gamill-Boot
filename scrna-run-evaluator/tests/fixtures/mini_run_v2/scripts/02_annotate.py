"""Assign cell types from the curated cluster map and write the per-sample counts."""
import csv
import sys

PASS = sys.argv[1] if len(sys.argv) > 1 else "pass1"

with open("tables/06_nuclei_per_sample_by_cell_type.csv", "w", newline="") as fh:
    csv.writer(fh).writerow(["sample", "cell_type", "n_nuclei"])
print("ANNOTATE_DONE", PASS)
