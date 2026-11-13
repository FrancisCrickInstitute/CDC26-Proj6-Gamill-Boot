"""List every value where A13's definitive mapping differs from the fast track's provisional ones.

Reads F1's harvest/vocab_to_class.tsv and F2's mmc_gse263468/vocab_to_class.tsv (local copies under
fasttrack/), and A13's tables. Written after A13's tables were final; nothing here feeds back into them.
Blank in a provisional file is read as outside_vocabulary. Azimuth label paths are classed with the
C8 reading rule (common.class_of) on A13's table.

Writes differences_from_fasttrack.tsv: source, vocabulary, column, value, provisional_class,
a13_class, a13_cl_id, a13_cl_label, n_cells_in_provisional_file (copied, not used), why.
Usage: python3 compare_with_fasttrack.py [extra_table.tsv ...]  (extra tables: source/column/value/broad_class)
"""

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parents[1]
sys.path.insert(0, str(HERE))
from common import OUTSIDE, class_of, read_tsv  # noqa: E402

F1 = PKG / "fasttrack/harvest/vocab_to_class.tsv"
F2 = PKG / "fasttrack/mmc_gse263468/vocab_to_class.tsv"


def norm(x):
    return x if x else OUTSIDE


def main():
    az = read_tsv(HERE / "panhuman_azimuth/label_to_class.tsv")
    az_lookup = {(r["level"], r["label"]): r["broad_class"] for r in az}
    az_by_label = {r["label"]: r for r in az}
    se = read_tsv(HERE / "seaad_mtg/label_to_class.tsv")
    se_by_label = {r["label"]: r for r in se}
    se_level = {"mmc_class": "level_1", "mmc_subclass": "level_2", "mmc_supertype": "level_3"}
    sup_path = {r["label"]: [] for r in se if r["level"] == "level_3"}
    parent = {r["label"]: r["parent_label"] for r in se}
    for s in sup_path:
        sup_path[s] = [parent[parent[s]], parent[s], s]
    se_lookup = {(r["level"], r["label"]): r["broad_class"] for r in se}

    out = []

    def add(src, vocab, col, val, prov, mine, row, n, why):
        if norm(prov) != mine:
            out.append({"source": src, "vocabulary": vocab, "column": col, "value": val,
                        "provisional_class": norm(prov), "a13_class": mine,
                        "a13_cl_id": row.get("cl_id", "") if row else "", "a13_cl_label": row.get("cl_label", "") if row else "",
                        "n_cells_in_provisional_file": n, "why": why})

    for r in read_tsv(F1):
        src, col, val, prov = r["source"], r["column"], r["value"], r["broad_class"]
        if src == "azimuth" and col == "level path -> az_class":
            parts = val.split("|")
            mine = class_of(parts + [""] * (8 - len(parts)), az_lookup)
            deepest = az_by_label.get(parts[-1], {})
            chain = all(az_by_label[parts[i]]["parent_label"] == (parts[i - 1] if i else "") for i in range(len(parts)) if parts[i] in az_by_label)
            why = ("C8: the deepest label that maps to a class wins; an outside_vocabulary label on the way does not stop the climb"
                   if chain else
                   "path is not one chain of the model's tree, so the cell is unplaced (C4) and unresolved whatever its class")
            add("F1", "panhuman_azimuth", col, val, prov, mine, deepest, r["n_cells"], why)
            if out and out[-1]["value"] == val:
                out[-1]["path_is_one_chain"] = "true" if chain else "false"
        elif src == "azimuth" and col.startswith("level_") and col.endswith("_labels"):
            lvl = col.replace("_labels", "")
            if val in ("NA", "", "False"):
                continue
            row = az_by_label.get(val)
            mine = az_lookup.get((lvl, val), "MISSING")
            add("F1", "panhuman_azimuth", col, val, prov, mine, row, r["n_cells"], row["basis"] if row else "label not in package vocabulary")
        elif src == "custom" and col in se_level:
            if col == "mmc_supertype" and val in sup_path:
                mine = class_of(sup_path[val], se_lookup)
            else:
                mine = se_lookup.get((se_level[col], val), "MISSING")
            row = se_by_label.get(val)
            add("F1", "seaad_mtg", col, val, prov, mine, row, r["n_cells"], row["basis"] if row else "")

    au_path = HERE.parent / "author_labels" / "author_labels.tsv"
    if au_path.exists():
        au = {(r["accession"], r["column"], r["author_label"]): r for r in read_tsv(au_path)}
        colmap = {"seurat_clusters->cluster name": "cluster_name", "cluster name->major class": "major_class_name"}
        for r in read_tsv(F1):
            if r["source"] != "authors":
                continue
            acc, col = r["column"].split(":", 1)
            col = colmap.get(col, col)
            key = (acc, col, r["value"])
            if key not in au:
                continue  # e.g. GSE138852 subclustID: not mapped by A13
            mine = au[key]
            add("F1", "authors", r["column"], r["value"], r["broad_class"], mine["broad_class"], mine, r["n_cells"], mine["basis"])

    tl_path = HERE / "team_labels" / "label_to_class.tsv"
    if tl_path.exists():
        tl = {(r["classifier"], r["level"], r["label"]): r for r in read_tsv(tl_path)}
        cols = {("custom", "cell_class"): ("team_custom", "level_1"), ("custom", "cell_type"): ("team_custom", "level_2"),
                ("custom", "cell_state"): ("team_custom", "level_3"), ("fable", "cell_type_coarse"): ("team_fable5.1", "level_1"),
                ("fable", "cell_type"): ("team_fable5.1", "level_2"), ("fable", "cell_type_fine"): ("team_fable5.1", "level_3")}
        for r in read_tsv(F1):
            k = cols.get((r["source"], r["column"]))
            if not k:
                continue
            mine = tl[(k[0], k[1], r["value"])]
            add("F1", k[0], r["column"], r["value"], r["broad_class"], mine["broad_class"], mine, r["n_cells"], mine["basis"])

    for r in read_tsv(F2):
        val = r["value"]
        mine = class_of(sup_path[val], se_lookup)
        row = se_by_label[val]
        add("F2", "seaad_mtg", r["column"], val, r["broad_class"], mine, row, r["n_cells"], row["basis"])

    for extra in sys.argv[1:]:
        for r in read_tsv(Path(extra)):
            add(r["provisional_source"], r["vocabulary"], r["column"], r["value"], r["provisional_class"],
                r["a13_class"], r, r.get("n_cells", ""), r.get("why", ""))

    cols = ["source", "vocabulary", "column", "value", "provisional_class", "a13_class", "a13_cl_id", "a13_cl_label",
            "n_cells_in_provisional_file", "path_is_one_chain", "why"]
    with open(HERE / "differences_from_fasttrack.tsv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    print(f"{len(out)} differences")
    for o in out:
        if o["column"] != "level path -> az_class":
            print(o["source"], o["vocabulary"], o["column"], "|", o["value"], "|", o["provisional_class"], "->", o["a13_class"])
    paths = [o for o in out if o["column"] == "level path -> az_class"]
    from collections import Counter
    print("azimuth path differences, not one chain (unplaced anyway):", sum(o["path_is_one_chain"] == "false" for o in paths))
    for o in paths:
        if o["path_is_one_chain"] == "true":
            print("  one-chain path:", o["value"], "|", o["provisional_class"], "->", o["a13_class"])


if __name__ == "__main__":
    main()
