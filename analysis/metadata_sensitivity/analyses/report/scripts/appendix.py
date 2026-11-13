"""Appendix table: every input table behind every figure and table of the report, with its local, GitHub and
NEMO paths, its checksum and modification time. Run after every section script."""
from __future__ import annotations

import json

import pandas as pd

from rcommon import (GITHUB_BRANCH, GITHUB_REPO, NEMO_ANALYSES, NUMBERING, NUMBERS, build_root, num, table_block)


def main():
    rows = []
    order = {(k, i): n for n, (k, i, _, _) in enumerate(NUMBERING)}
    for f in sorted((build_root() / "sources").glob("*.json")):
        kind, ident = f.stem.split("__", 1)
        if (kind, ident) not in NUMBERS or ident == "sources":
            continue
        for rec in json.loads(f.read_text()):
            if rec["local"].startswith("analyses/report/tables/"):
                continue  # the report's own table files are named under each table
            rows.append({"_o": order[(kind, ident)], "Used in": num(kind, ident), "Input table": rec["local"],
                         "SHA-256 (12)": rec["sha256"], "Modified (UTC)": rec["modified_utc"],
                         "GitHub (branch:path)": rec.get("github", ""), "NEMO": rec.get("nemo", "")})
    t = pd.DataFrame(rows).sort_values(["_o", "Input table"]).drop(columns="_o")
    # one row per input table, listing every figure and table that uses it
    g = (t.groupby(["Input table", "SHA-256 (12)", "Modified (UTC)", "GitHub (branch:path)", "NEMO"], sort=False)
         ["Used in"].apply(lambda s: ", ".join(dict.fromkeys(s))).reset_index())
    g = g[["Used in", "Input table", "SHA-256 (12)", "Modified (UTC)", "GitHub (branch:path)", "NEMO"]]
    show = g.copy()
    show["Input table"] = show["Input table"].map(lambda s: f"`{s}`")
    show["GitHub (branch:path)"] = show["GitHub (branch:path)"].map(lambda s: f"`{s}`" if s else "")
    show["NEMO"] = show["NEMO"].map(lambda s: f"`{s.replace(NEMO_ANALYSES + '/', '…/analyses/')}`" if s else "")
    notes = (f"Local paths are relative to the package root (`cdc26-sort-audit/`). GitHub: repository "
             f"`{GITHUB_REPO}`, branch `{GITHUB_BRANCH}`, where the Track B package is pushed by "
             f"`tools/push_track_b.sh` (only files under 5 MB). NEMO: `…/analyses/` stands for `{NEMO_ANALYSES}/`; "
             f"the analyses keep the same `tables/` there, and larger tables only there. The checksum identifies the "
             f"version read for this build. Each report table's own file is named under that table.")
    table_block("sources", show, "Every table behind every figure and table of this report.", [], notes=notes,
                landscape=True, small=True, tsv=g, widths=[14, 50, 9, 11, 50, 40])


if __name__ == "__main__":
    main()
