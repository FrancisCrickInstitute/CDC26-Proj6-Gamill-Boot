"""F5 step 5: where do the custom team's MapMyCells interneuron subclasses go in the other labellings?

The other teams' labels have no Chandelier, Sncg or Pax6 class, so the Chandelier result cannot be checked by name.
This counts, among GSE263468 cells passing g300 that a pair of labellings both places in the target set, how the
custom team's subclass maps onto fable5.1's fab_fine, clawbio's cla_fine (first two words) and F2's subclass.

Input : --cells harvest/cells.tsv.gz, --f2-labels mmc_gse263468/labels.tsv.gz
Output: --out   long table: other_source, cus_subclass, other_label, fraction, chemistry_family, n
"""
import argparse

import pandas as pd

FOCUS = ["Chandelier", "Pvalb", "Sncg", "Pax6", "Vip", "Sst", "Lamp5", "Sst Chodl"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--f2-labels", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cols = ["cell_key", "study", "fraction", "chemistry_family", "n_genes", "pct_mito", "cus_mmc_subclass",
            "cus_mmc_broad", "fab_fine", "fab_class", "cla_fine", "cla_class"]
    df = pd.read_csv(a.cells, sep="\t", usecols=cols, dtype=str, keep_default_na=False)
    df = df[df["study"] == "GSE263468"]
    ng = pd.to_numeric(df["n_genes"], errors="coerce")
    mito = pd.to_numeric(df["pct_mito"], errors="coerce").fillna(0)
    df = df[(ng >= 300) & (mito <= 5) & df["cus_mmc_subclass"].isin(FOCUS)]
    f2 = pd.read_csv(a.f2_labels, sep="\t", dtype=str, keep_default_na=False, usecols=["cell_key", "mmc_subclass"])
    df = df.merge(f2, on="cell_key", how="left")
    df["cla_group"] = df["cla_fine"].str.split().str[:2].str.join(" ")
    out = []
    for name, col in [("fab_fine", "fab_fine"), ("cla_group", "cla_group"), ("cla_fine", "cla_fine"),
                      ("f2_subclass", "mmc_subclass")]:
        g = df.assign(other=df[col].replace("", "(not in object)")).groupby(
            ["cus_mmc_subclass", "other", "fraction", "chemistry_family"]).size().rename("n").reset_index()
        g.insert(0, "other_source", name)
        out.append(g)
    pd.concat(out).to_csv(a.out, sep="\t", index=False)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
