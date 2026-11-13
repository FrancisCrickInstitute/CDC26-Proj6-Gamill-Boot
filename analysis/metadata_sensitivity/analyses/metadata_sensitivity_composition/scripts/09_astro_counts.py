"""B3 follow-up, step 9: per-sample counts of GFAP-high and other astrocytes, from the custom and fable5.1
six-study objects (the two teams that split astrocytes; B1's signal). Same join as step 2.

Classes (fixed in actions_reasons_log.txt at 13:40Z before computing):
  custom  : cell_state "Astrocyte GFAP-high" -> gfap; any other state of cell_type "Astrocyte" -> other astrocyte
  fable5.1: cell_type "Astrocyte (GFAP-high)" -> gfap; any other cell_type of cell_type_coarse "Astrocyte" -> other
  fable5.1, secondary ("fab_exc_ieg"): "Astrocyte (GFAP-high; stress/IEG-high)" also counted as gfap
Non-astrocytes are not counted. Also writes a label x cluster table, to show the labels are B1's clusters.

Inputs: work/obs/prep_<GSE>.tsv.gz, cus_exc.tsv.gz, fab_exc.tsv.gz (step 1)
Outputs: work/astro_counts_sample.tsv.gz (source, pool, study, sample_id, donor_id, class, n),
         tables/astro_label_by_cluster.tsv
"""
import re
import sys

import pandas as pd

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
OBS = f"{OUT}/work/obs"
STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]
SPLIT = re.compile(r"^(GSE\d+)[:_|](.*)$")
GFAP, OTHER = "astrocyte GFAP-high", "astrocyte other"


def keyify(ids):
    m = pd.Series(ids, dtype=str).str.extract(SPLIT)
    return m[0], m[0] + ":" + m[1]


def main():
    ref = []
    for g in STUDIES:
        d = pd.read_csv(f"{OBS}/prep_{g}.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                        usecols=["obs_name", "sample_id", "donor_id"])
        _, d["key"] = keyify(d["obs_name"])
        ref.append(d)
    ref = pd.concat(ref).set_index("key")[["sample_id", "donor_id"]]

    specs = {
        "cus_exc": ("cus_exc", "cell_type", "Astrocyte", "cell_state", {"Astrocyte GFAP-high"}, "cluster"),
        "fab_exc": ("fab_exc", "cell_type_coarse", "Astrocyte", "cell_type", {"Astrocyte (GFAP-high)"}, "leiden_int_r1.0"),
        "fab_exc_ieg": ("fab_exc", "cell_type_coarse", "Astrocyte", "cell_type",
                        {"Astrocyte (GFAP-high)", "Astrocyte (GFAP-high; stress/IEG-high)"}, "leiden_int_r1.0"),
    }
    parts, xt = [], []
    for src, (fname, broad_col, broad_val, state_col, gfap_vals, cl_col) in specs.items():
        d = pd.read_csv(f"{OBS}/{fname}.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                        usecols=["obs_name", broad_col, state_col, cl_col])
        d = d[d[broad_col] == broad_val].copy()
        st, d["key"] = keyify(d["obs_name"])
        d["study"] = st
        d["class"] = d[state_col].isin(gfap_vals).map({True: GFAP, False: OTHER})
        j = d.join(ref, on="key", how="left")
        assert j["donor_id"].notna().all(), f"{src}: unmatched astrocytes"
        t = j.groupby([state_col, cl_col]).size().rename("n").reset_index()
        t.columns = ["label", "cluster", "n"]
        t.insert(0, "source", src)
        t["b3_class"] = t["label"].isin(gfap_vals).map({True: GFAP, False: OTHER})
        xt.append(t)
        c = j.groupby(["study", "sample_id", "donor_id", "class"]).size().rename("n").reset_index()
        c.insert(0, "pool", "exc")
        c.insert(0, "source", src)
        parts.append(c)
        print(src, j["class"].value_counts().to_dict(), flush=True)
    pd.concat(parts).to_csv(f"{OUT}/work/astro_counts_sample.tsv.gz", sep="\t", index=False, compression="gzip")
    pd.concat(xt).to_csv(f"{OUT}/tables/astro_label_by_cluster.tsv", sep="\t", index=False)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
