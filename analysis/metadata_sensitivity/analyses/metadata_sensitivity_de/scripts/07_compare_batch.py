"""What restricting GSE327289 to its shared sequencing batch changed in the full-data fits.

Compares results/<restricted>/full/<class>.tsv.gz with results/<unrestricted>/full/<class>.tsv.gz: genes at FDR < 0.05,
their overlap (Jaccard), and the correlation of log fold changes over the union of the two significant sets.
Usage: 07_compare_batch.py --res <folder with exc2, exc3, all2_B, all3_A, all3_B> --out tables/batch_restriction_effect.tsv
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

PAIRS = {"exc": (["exc3"], ["exc2"]), "all": (["all3_A", "all3_B"], ["all2_A", "all2_B"])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--res", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    res = Path(a.res)
    rows = []
    for pool, (new, old) in PAIRS.items():
        newf = {f.name: f for d in new for f in (res / d / "full").glob("*.tsv.gz")}
        oldf = {f.name: f for d in old for f in (res / d / "full").glob("*.tsv.gz")}
        for name in sorted(set(newf) & set(oldf)):
            N = pd.read_csv(newf[name], sep="\t").set_index("gene")
            O = pd.read_csv(oldf[name], sep="\t").set_index("gene")
            sn = set(N.index[N["adj.P.Val"] < 0.05]); so = set(O.index[O["adj.P.Val"] < 0.05])
            u = sorted((sn | so) & set(N.index) & set(O.index))
            ok = [g for g in u if np.isfinite(N.at[g, "logFC"]) and np.isfinite(O.at[g, "logFC"])]
            rows.append({"pool": pool, "class": name.replace(".tsv.gz", "").replace("_", " "),
                         "n_sig_unrestricted": len(so), "n_sig_restricted": len(sn), "n_both": len(sn & so),
                         "jaccard": len(sn & so) / len(sn | so) if (sn | so) else np.nan,
                         "r_logFC_union": np.corrcoef(N.loc[ok, "logFC"], O.loc[ok, "logFC"])[0, 1] if len(ok) > 2 else np.nan})
    out = pd.DataFrame(rows)
    out.to_csv(a.out, sep="\t", index=False)
    print(out.to_string())


if __name__ == "__main__":
    main()
