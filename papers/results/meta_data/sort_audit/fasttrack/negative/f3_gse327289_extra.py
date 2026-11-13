"""GSE327289, descriptive extras (agent F3): what the teams call each of the authors' labels, and how far the teams
agree on the nuclei outside the secondary target set (microglia counted as on-target, THRESHOLDS.md section 1).

Inputs : --cells harvest/cells.tsv.gz
Outputs: in --outdir
  gse327289_author_by_team.tsv   authors' CellTypeFinalAll x each team labelling's broad class (cell counts)
  gse327289_team_agreement.tsv   for ordered pairs of team labellings (A, B) and each class k outside the secondary
                                 target set: A's class-k nuclei, how many B labels, how many B calls k, with the
                                 Korn-Graubard interval over donors
"""

from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f3_io as fio  # noqa: E402
import f3_stats as st  # noqa: E402

TEAM_LABS = ["cus", "cus_mmc", "fab", "cla", "cus_ct_pfc", "fab_ct_pfc", "cla_ct_pfc", "cus_ct_mtg", "fab_ct_mtg",
             "cla_ct_mtg"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--a13", default=None)
    a = ap.parse_args()
    if a.a13:
        fio.load_a13(a.a13)
    os.makedirs(a.outdir, exist_ok=True)
    warnings: list[str] = []
    df, _ = fio.load_cells(a.cells, studies=["GSE327289"], mito_scale="percent")
    df = df.reset_index(drop=True)
    cats = {n: fio.categorise(df, n, warnings) for n in TEAM_LABS + ["author"]}
    rows = []
    for n in TEAM_LABS:
        tab = pd.crosstab(df["author_label"].astype(str), cats[n].astype(str))
        for lab, r in tab.iterrows():
            for c, v in r.items():
                if v:
                    rows.append({"author_label": lab, "labelling": n, "class": c, "n_cells": int(v)})
    pd.DataFrame(rows).to_csv(os.path.join(a.outdir, "gse327289_author_by_team.tsv"), sep="\t", index=False)
    donors = df["donor"].astype(str).astype("category")
    dcode, nd = donors.cat.codes.to_numpy().astype(np.int64), len(donors.cat.categories)
    off = [c for c in fio.BROAD if c not in fio.TARGET_SECONDARY["GSE327289"]] + ["any_off_target"]
    out = []
    for A in TEAM_LABS[:4] + TEAM_LABS[4:7]:
        ca = cats[A].astype(str).to_numpy()
        for B in TEAM_LABS[:4] + TEAM_LABS[4:7]:
            if A == B or fio.same_source(A, B):
                continue
            cb = cats[B].astype(str).to_numpy()
            blab = cb != "not_in_object"
            for k in off:
                ks = [c for c in off if c != "any_off_target"] if k == "any_off_target" else [k]
                ak = np.isin(ca, ks)
                denom = ak & blab
                same = denom & (np.isin(cb, ks) if k == "any_off_target" else (cb == k))
                r = st.clustered_proportion(np.bincount(dcode[same], minlength=nd), np.bincount(dcode[denom], minlength=nd))
                out.append({"A": A, "B": B, "class": k, "n_A": int(ak.sum()), "n_labelled_by_B": int(denom.sum()),
                            "n_B_same": int(same.sum()), "share": r["estimate"], "kg_lo": r["kg_lo"], "kg_hi": r["kg_hi"],
                            "n_donors": r["n_donors"]})
    pd.DataFrame(out).to_csv(os.path.join(a.outdir, "gse327289_team_agreement.tsv"), sep="\t", index=False,
                             float_format="%.6g")
    for w in warnings:
        print("WARNING:", w)
    print("done")


if __name__ == "__main__":
    main()
