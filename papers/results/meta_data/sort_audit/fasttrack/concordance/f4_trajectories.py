#!/usr/bin/env python3
"""Trajectories of each paper-defined population, from `cell_mapping.tsv.gz` and nothing else.

For each authors' label: what every other source called those cells (finest label, coarser label, broad
class and relation to the authors' label), as counts and shares, the full list. And the reverse: for each
source label, what the authors called those cells.

    python f4_trajectories.py --mapping cell_mapping.tsv.gz --out DIR
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SOURCES = ["custom_curated", "custom_mmc", "fable", "clawbio", "azimuth", "f2_mmc", "mapped"]
LABEL = {"custom_curated": "custom curated (team)", "custom_mmc": "custom MapMyCells per cell (team)",
         "fable": "fable5.1 curated (team)", "clawbio": "clawbio curated (team)",
         "azimuth": "Azimuth (ours, no metadata)", "f2_mmc": "F2 MapMyCells (ours, no metadata)",
         "mapped": "best available (teams first, ours for the rest)"}


def missing_value(reason: pd.Series) -> pd.Series:
    return "[missing: " + reason + "]"


def source_values(m: pd.DataFrame, s: str) -> dict[str, pd.Series]:
    """Per cell, the value of each level of source s; a cell without a class shows its reason."""
    rel, reason = m[f"{s}_relation"], m[f"{s}_reason"]
    miss = rel == "missing"
    lab = m[f"{s}_label"]
    if s == "mapped":
        lab = m["mapped_source"] + ":" + lab
    out = {"fine": lab.where(~miss, missing_value(reason)),
           "class": m[f"{s}_class"].where(~miss, missing_value(reason)),
           "relation": rel.where(~(rel == "not_comparable"), "not_comparable (" + reason + ")")}
    if f"{s}_label_coarse" in m.columns and (m[f"{s}_label_coarse"] != "").any():
        out["coarse"] = m[f"{s}_label_coarse"].where(~miss, missing_value(reason))
    return out


def author_values(m: pd.DataFrame) -> dict[str, pd.Series]:
    r = m["authors_reason"]
    nolab = m["authors_label"] == ""
    fine = m["authors_label"].where(~nolab, "[authors: " + r + "]")
    cls = m["authors_class"].where(m["authors_class"] != "", "[authors: " + r + "]")
    return {"fine": fine, "class": cls}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--mapping", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    m = pd.read_csv(args.mapping, sep="\t", dtype=str, keep_default_na=False, na_filter=False)
    av = author_values(m)
    fwd, rev = [], []
    for s in SOURCES:
        if f"{s}_relation" not in m.columns:
            continue
        sv = source_values(m, s)
        # forward: authors' fine label -> each level of the source
        for lvl, vals in sv.items():
            g = pd.DataFrame({"study": m["study"], "author_label": av["fine"], "author_class": av["class"],
                              "value": vals}).groupby(["study", "author_label", "author_class", "value"]).size()
            g = g.rename("n_cells").reset_index()
            g["n_author_cells"] = g.groupby(["study", "author_label"])["n_cells"].transform("sum")
            g["share"] = g["n_cells"] / g["n_author_cells"]
            g.insert(3, "source", s)
            g.insert(4, "source_level", lvl)
            fwd.append(g)
        # reverse: the source's fine label (and class) -> authors' fine label and class
        for slvl in ("fine", "class"):
            for alvl in ("fine", "class"):
                g = pd.DataFrame({"study": m["study"], "source_value": sv[slvl], "author_value": av[alvl]}) \
                    .groupby(["study", "source_value", "author_value"]).size().rename("n_cells").reset_index()
                g["n_source_cells"] = g.groupby(["study", "source_value"])["n_cells"].transform("sum")
                g["share"] = g["n_cells"] / g["n_source_cells"]
                g.insert(1, "source", s)
                g.insert(2, "source_level", slvl)
                g.insert(4, "author_level", alvl)
                rev.append(g)
    fwd = pd.concat(fwd, ignore_index=True).sort_values(
        ["study", "author_class", "author_label", "source", "source_level", "n_cells"],
        ascending=[True, True, True, True, True, False])
    rev = pd.concat(rev, ignore_index=True).sort_values(
        ["study", "source", "source_level", "source_value", "author_level", "n_cells"],
        ascending=[True, True, True, True, True, False])
    kw = dict(sep="\t", index=False, float_format="%.6f")
    fwd.to_csv(out / "trajectories_authors_to_source.tsv.gz", compression="gzip", **kw)
    rev.to_csv(out / "trajectories_source_to_authors.tsv.gz", compression="gzip", **kw)
    for study, g in fwd.groupby("study"):
        g.to_csv(out / f"trajectories_authors_to_source_{study}.tsv", **kw)

    # Readable version: per study, each authors' label, every source's class distribution in full and
    # the source's fine labels in full.
    for study, g in fwd.groupby("study"):
        lines = [f"# {study}: where each authors' population went", "",
                 "From `cell_mapping.tsv.gz`. For each label the authors gave, what each source called the same "
                 "cells: broad class, then the source's own finest labels, every value with its share and count. "
                 "`[missing: reason]` is a cell the source did not label; `[authors: reason]` a cell the authors "
                 "did not. Teams first; ours (made without metadata) after.", ""]
        for (acls, alab), h in g.groupby(["author_class", "author_label"], sort=True):
            n = int(h["n_author_cells"].iloc[0])
            lines += [f"## {alab} (authors' class: {acls}; {n:,} cells)", ""]
            for s in SOURCES:
                for lvl in ("class", "fine"):
                    k = h[(h["source"] == s) & (h["source_level"] == lvl)].sort_values("n_cells", ascending=False)
                    if k.empty:
                        continue
                    txt = "; ".join(f"{v} {sh:.1%} ({c:,})" for v, sh, c in zip(k["value"], k["share"], k["n_cells"]))
                    lines.append(f"- **{LABEL[s]}**, {'class' if lvl == 'class' else 'labels'}: {txt}")
            lines.append("")
        (out / f"trajectories_{study}.md").write_text("\n".join(lines))
    print(f"forward rows {len(fwd):,}; reverse rows {len(rev):,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
