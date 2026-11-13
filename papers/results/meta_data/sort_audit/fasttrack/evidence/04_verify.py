"""Read evidence.tsv.gz back as a reader would and check it: rows, unique keys, study order, value ranges,
empty fields per study and column. No labels are read.

Input : <out-dir>/evidence.tsv.gz, evidence_manifest.tsv
Output: <out-dir>/verify_evidence.tsv (study x column: n_rows, n_empty, min, median, max) and a printed verdict
Usage : python 04_verify.py --out-dir ...
"""
import argparse
import os

import numpy as np
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    ev = pd.read_csv(os.path.join(a.out_dir, "evidence.tsv.gz"), sep="\t", keep_default_na=False, dtype=str)
    man = pd.read_csv(os.path.join(a.out_dir, "evidence_manifest.tsv"), sep="\t", dtype=str)
    study = ev["cell_key"].str.split(":", n=1).str[0]
    assert ev["cell_key"].is_unique, "duplicate cell_key"
    order = list(dict.fromkeys(study))
    assert order == list(man["study"]), (order, list(man["study"]))
    assert (study.value_counts()[man["study"]].to_numpy() == man["n_rows"].astype(int).to_numpy()).all()
    assert (ev["library"] != "").all()
    assert set(ev["doublet_flag"]) <= {"true", "false", ""}
    rows = []
    for s in order:
        sub = ev[study == s]
        for c in ev.columns[2:]:
            if c == "doublet_flag":
                v = sub[c]
                rows.append({"study": s, "column": c, "n_rows": len(sub), "n_empty": int((v == "").sum()),
                             "min": "", "median": "", "max": "", "n_true": int((v == "true").sum())})
                continue
            x = pd.to_numeric(sub[c].replace("", np.nan))
            if c.startswith("marker_frac__") or c == "doublet_score":
                assert ((x >= 0) & (x <= 1)).all() or x.isna().all() or x.dropna().between(0, 1).all(), (s, c)
            if c == "pct_mito":
                assert x.dropna().between(0, 100).all(), (s, c)
            rows.append({"study": s, "column": c, "n_rows": len(sub), "n_empty": int(x.isna().sum()),
                         "min": f"{x.min():.6g}" if x.notna().any() else "",
                         "median": f"{x.median():.6g}" if x.notna().any() else "",
                         "max": f"{x.max():.6g}" if x.notna().any() else "", "n_true": ""})
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(a.out_dir, "verify_evidence.tsv"), sep="\t", index=False)
    print(f"OK: {len(ev)} rows, {len(order)} studies in order {order}, cell_key unique")
    print(out[out["n_empty"] > 0].to_string(index=False))


if __name__ == "__main__":
    main()
