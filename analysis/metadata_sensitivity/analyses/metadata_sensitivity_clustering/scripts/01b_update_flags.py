"""Step 01b: refresh the per-cell condition and flags in work/<tag>/cells.parquet from the current copy of B1's tables.

B1 rewrote donor_flags.tsv at 13:19 UTC (GSE138852's six pooled libraries got a sex flag). The previous cells table
is kept as cells_v1.parquet. Counts and keys are untouched.
Usage: python scripts/01b_update_flags.py --tag EXC_custom
"""
import argparse
import json
import os
import shutil
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b4lib import OBJECTS, OUT, log  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tag", required=True)
a = ap.parse_args()
W = f"{OUT}/work/{a.tag}"
pool = OBJECTS[a.tag][0]
if not os.path.exists(f"{W}/cells_v1.parquet"):
    shutil.copy(f"{W}/cells.parquet", f"{W}/cells_v1.parquet")
cells = pd.read_parquet(f"{W}/cells_v1.parquet")
B1 = f"{OUT}/ref/b1_tables"
lib = pd.read_csv(f"{B1}/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
don = pd.read_csv(f"{B1}/donor_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
pk = "excGSE263468" if pool == "excGSE263468" else "ALL"
new = cells.copy()
new["condition"] = don.loc[new["donor"], "condition"].replace("", "Unknown").to_numpy()
for fl, src in [("sex", "sex_flag"), ("apoe4", "apoe4_flag"), ("age", f"age_flag_{pk}"), ("pmi", f"pmi_flag_{pk}")]:
    new[f"flag_{fl}"] = don.loc[new["donor"], src].to_numpy()
for fl in ("chemistry", "region", "sort"):
    new[f"flag_{fl}"] = lib.loc[new["lib"], f"{fl}_flag"].to_numpy()
changed = {c: int((new[c] != cells[c]).sum()) for c in new.columns if c.startswith("flag_") or c == "condition"}
log("cells changed per column:", json.dumps(changed))
new.to_parquet(f"{W}/cells.parquet")
s = json.load(open(f"{W}/prepare_summary.json"))
for fl in ("sex", "apoe4", "age", "pmi", "chemistry", "region", "sort"):
    s[f"cells_per_{fl}"] = new[f"flag_{fl}"].replace("", "(not recorded)").value_counts().to_dict()
s["flags_refreshed_from_b1"] = "donor_flags.tsv md5 91aa229e (B1 13:19 UTC); changed cells: " + json.dumps(changed)
json.dump(s, open(f"{W}/prepare_summary.json", "w"), indent=1, default=str)
log("cells_per_sex", s["cells_per_sex"])
