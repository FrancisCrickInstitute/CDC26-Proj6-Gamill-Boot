"""B3 Addendum B, step 20 (run locally): nucleus-level agreement of the Lamp5 label between custom's clusters and
ClawBio (custom obs_name = ClawBio source_study + "_" + obs index). All nuclei of both ALL objects (ClawBio keep_final).
Output: tables/lamp5_label_crosstab.tsv (custom cell_type x ClawBio subtype group, inhibitory rows only)
"""
import sys

import pandas as pd

OUT = sys.argv[1] if len(sys.argv) > 1 else "."


def grp(s):
    s = s.upper()
    for k in ("LAMP5", "PVALB", "SST", "VIP", "ADARB2"):
        if k in s:
            return k
    return "unresolved" if "UNRESOLVED" in s else "non-inhibitory"


def main():
    u = pd.read_csv(f"{OUT}/work/obs/cus_all.tsv.gz", sep="\t", dtype=str, keep_default_na=False, usecols=["obs_name", "cell_type"])
    c = pd.read_csv(f"{OUT}/work/obs/cla_all.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                    usecols=["source_study", "Unnamed: 0", "major_celltype", "fine_celltype", "keep_final"])
    c = c[c.keep_final.str.lower() != "false"]
    c["obs_name"] = c.source_study + "_" + c["Unnamed: 0"]
    m = u.merge(c[["obs_name", "major_celltype", "fine_celltype"]], on="obs_name", how="inner")
    m["clawbio"] = [grp(f) if mc == "Inh" else "non-inhibitory" for f, mc in zip(m.fine_celltype, m.major_celltype)]
    t = m[m.cell_type.isin(["Lamp5", "Pvalb", "Sst", "Vip", "Chandelier"]) | (m.clawbio != "non-inhibitory")]
    x = pd.crosstab(t.cell_type, t.clawbio)
    x.to_csv(f"{OUT}/tables/lamp5_label_crosstab.tsv", sep="\t")
    print("joined", len(m), "| custom Lamp5 -> ClawBio LAMP5:", round(100 * x.loc["Lamp5", "LAMP5"] / x.loc["Lamp5"].sum(), 1),
          "% | ClawBio LAMP5 -> custom Lamp5:", round(100 * x.loc["Lamp5", "LAMP5"] / x["LAMP5"].sum(), 1), "%")


if __name__ == "__main__":
    main()
