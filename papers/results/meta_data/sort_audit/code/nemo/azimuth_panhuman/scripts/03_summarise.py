#!/usr/bin/env python
"""STEP 03 - cross-study summary of the Pan-human Azimuth labels.

Reads the four per-cell tables written by 02_annotate.py and produces, in $OUT/combined/:
  label_catalogue_by_level.csv       every distinct label at every level, its CL term, nuclei per study
  labels_unmapped_by_crosswalk.csv   the labels (and placeholders) the built-in crosswalk left unmapped
  label_mix_by_study.csv             label mix per study at each summary level
  row_checks.csv                     rows out vs cells in, ID uniqueness, IDs re-read from the inputs
  confidence_summary_all_studies.csv, marker_by_predicted_label_all_studies.csv,
  levels_without_label_all_studies.csv   (the per-study check tables stacked)
  jobs.csv                           sacct accounting of every job of this analysis
It also writes the sacct accounting of each annotation job into that study's manifest.
Nothing here reads an author annotation or changes a label.
"""
import importlib.util
import json
import os
import sys

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5ad_blind as hb

OUT = os.environ["OUT"]
PREP = os.environ["PREP"]
STUDIES = ["GSE263468", "GSE284141", "GSE243292", "GSE303823"]
EXPECTED = {"GSE263468": 424528, "GSE284141": 178406, "GSE243292": 122606, "GSE303823": 87470}
LEVELS = ["azimuth_broad", "azimuth_medium", "azimuth_fine", "final_level_labels"] + [f"level_{i}_labels" for i in range(1, 9)]
PLACEHOLDERS = {"False": "refinement found no curated path for this cell (package returns the string 'False')",
                "None": "package returned no label (None)", "nan": "package returned no label (None)",
                "NA": "the cell's predicted hierarchy does not reach this depth",
                "Unassigned": "model's own class for low-quality / ambient profiles"}
COMB = os.path.join(OUT, "combined")
os.makedirs(COMB, exist_ok=True)
pd.set_option("display.width", 250, "display.max_columns", 40, "display.max_rows", 300)

pkg_dir = importlib.util.find_spec("panhumanpy").submodule_search_locations[0]
xwalk = pd.read_csv(os.path.join(pkg_dir, "_tools", "v1", "cell_ontology_map", "cell_ontology_map.csv"))
match_type = dict(zip(xwalk["Annotation_Label"], xwalk["CL_Match"]))
print(f"crosswalk: {len(xwalk)} rows, {xwalk['Annotation_Label'].nunique()} labels; match types "
      f"{xwalk['CL_Match'].value_counts().to_dict()}")

tables, row_checks = {}, []
for s in STUDIES:
    pq = os.path.join(OUT, s, f"{s}_panhuman_azimuth_labels.parquet")
    csv = os.path.join(OUT, s, f"{s}_panhuman_azimuth_labels.csv.gz")
    df = pd.read_parquet(pq)
    tables[s] = df
    with h5py.File(os.path.join(PREP, s, f"{s}_prepared.h5ad"), "r") as f:
        ids = hb.read_index(f["obs"]).astype(object)
    csv_ids = pd.read_csv(csv, usecols=["cell_id"], dtype=str)["cell_id"].to_numpy().astype(object)
    row_checks.append({
        "study": s, "expected_cells": EXPECTED[s], "cells_in_input_now": int(len(ids)),
        "rows_parquet": int(len(df)), "rows_csv": int(len(csv_ids)),
        "rows_equal_expected": bool(len(df) == EXPECTED[s] == len(csv_ids) == len(ids)),
        "ids_unique": bool(df["cell_id"].is_unique),
        "ids_identical_to_input_in_order_parquet": bool(np.array_equal(df["cell_id"].to_numpy().astype(object), ids)),
        "ids_identical_to_input_in_order_csv": bool(np.array_equal(csv_ids, ids)),
        "all_ids_have_study_prefix": bool(df["cell_id"].str.startswith(s + ":").all()),
        "rows_with_a_final_level_label": int(df["final_level_labels"].notna().sum()),
        "n_columns": int(df.shape[1]),
    })
rc = pd.DataFrame(row_checks)
rc.to_csv(os.path.join(COMB, "row_checks.csv"), index=False)
print("\nROW CHECKS\n" + rc.T.to_string())

# ---- reproducibility: the first complete pilot run (job 63967281) against the final GSE303823 table ----
run1 = os.path.join(OUT, "logs", "pilot_run1_63967281_labels.csv.gz")
if os.path.exists(run1):
    a = pd.read_csv(run1, dtype=str, keep_default_na=False)
    b = pd.read_csv(os.path.join(OUT, "GSE303823", "GSE303823_panhuman_azimuth_labels.csv.gz"), dtype=str, keep_default_na=False)
    shared = [c for c in a.columns if c in b.columns and c != "label_status"]
    ndiff = {c: int((a[c].to_numpy() != b[c].to_numpy()).sum()) for c in shared}
    print(f"\nREPRODUCIBILITY, GSE303823: job 63967281 vs the final run, {len(shared)} shared columns "
          f"(label_status excluded: its categories were redefined between the runs): "
          f"{sum(ndiff.values())} differing values in {len(a)} rows; columns only in the final table: "
          f"{[c for c in b.columns if c not in a.columns]}")
    with open(os.path.join(COMB, "pilot_rerun_reproducibility.json"), "w") as fh:
        json.dump({"rows": int(len(a)), "columns_compared": shared, "differing_values_by_column": ndiff,
                   "total_differing_values": int(sum(ndiff.values()))}, fh, indent=2)

# ---- catalogue of labels ----------------------------------------------------------------------
parts = []
for s, df in tables.items():
    for c in LEVELS:
        g = df.groupby([c, f"{c}_CL", f"{c}_CL_ID"], dropna=False).size().reset_index(name="n")
        g.columns = ["label", "CL_label", "CL_ID", "n"]
        g["label"] = g["label"].astype(object).where(g["label"].notna(), "None").astype(str)
        g.insert(0, "level", c)
        g.insert(0, "study", s)
        parts.append(g)
long = pd.concat(parts, ignore_index=True)
cat = long.pivot_table(index=["level", "label", "CL_label", "CL_ID"], columns="study", values="n", aggfunc="sum", fill_value=0)
cat = cat.reindex(columns=STUDIES, fill_value=0)
cat.columns = [f"n_{s}" for s in STUDIES]
cat["n_total"] = cat.sum(axis=1)
cat = cat.reset_index()
cat["kind"] = np.where(cat["label"].isin(PLACEHOLDERS), "placeholder", "label")
cat["placeholder_meaning"] = cat["label"].map(PLACEHOLDERS).fillna("")
cat["crosswalk_match_type"] = cat["label"].map(match_type).fillna("")
cat["level"] = pd.Categorical(cat["level"], categories=LEVELS, ordered=True)
cat = cat.sort_values(["level", "n_total"], ascending=[True, False])
cat.to_csv(os.path.join(COMB, "label_catalogue_by_level.csv"), index=False)
unm = cat[cat["CL_label"] == "unmapped"]
unm.to_csv(os.path.join(COMB, "labels_unmapped_by_crosswalk.csv"), index=False)
print("\nDISTINCT LABELS PER LEVEL (placeholders excluded) and nuclei without a CL term")
total = sum(EXPECTED.values())
for c in LEVELS:
    k = cat[cat["level"] == c]
    real = k[k["kind"] == "label"]
    print(f"  {c:20s} distinct labels {len(real):4d} | unmapped real labels {int((real['CL_label'] == 'unmapped').sum()):3d} "
          f"| nuclei with CL 'unmapped' {int(k.loc[k['CL_label'] == 'unmapped', 'n_total'].sum()):7d} of {total}")
print("\nUNMAPPED BY THE CROSSWALK (all levels)\n" + unm.drop(columns=["placeholder_meaning", "crosswalk_match_type"]).to_string(index=False))
generic = cat[(cat["level"] == "final_level_labels") & (cat["kind"] == "label") & (cat["crosswalk_match_type"] != "skos:exactMatch")
              & (cat["CL_label"] != "unmapped")]
print(f"\nfinal_level_labels mapped by a non-exact (narrow/broad) match: {len(generic)} labels, "
      f"{int(generic['n_total'].sum())} nuclei. Largest:\n" + generic.head(40).drop(columns=["kind", "placeholder_meaning"]).to_string(index=False))
clid = cat[(cat["level"] == "final_level_labels")].groupby(["CL_ID", "CL_label"], dropna=False)["n_total"].sum().reset_index()
by_id = cat[cat["level"] == "final_level_labels"].groupby("CL_ID")["n_total"].sum().sort_values(ascending=False)
print("\nfinal_level_labels: nuclei per CL_ID (top 25)\n" + by_id.head(25).to_string())

# ---- label mix per study ----------------------------------------------------------------------
mix = long[long["level"].isin(["azimuth_broad", "level_1_labels", "azimuth_medium", "level_3_labels", "final_level_labels"])]
mix = mix.groupby(["level", "label", "study"], as_index=False)["n"].sum()
mix["fraction"] = mix["n"] / mix["study"].map(EXPECTED)
mix.to_csv(os.path.join(COMB, "label_mix_by_study.csv"), index=False, float_format="%.5g")
for lvl in ("azimuth_broad", "level_1_labels", "level_3_labels"):
    wide = mix[mix["level"] == lvl].pivot(index="label", columns="study", values="fraction").reindex(columns=STUDIES).fillna(0)
    wide = wide.loc[wide.max(axis=1).sort_values(ascending=False).index]
    print(f"\nLABEL MIX, {lvl}, percent of each study's nuclei (labels reaching 0.1% somewhere)\n"
          + (wide[wide.max(axis=1) >= 0.001] * 100).round(2).to_string())
st = pd.concat([df["label_status"].value_counts().rename(s) for s, df in tables.items()], axis=1).fillna(0).astype(int)
print("\nLABEL STATUS (nuclei)\n" + st.to_string())

# ---- label mix per sample (sample-level design columns only, re-read from the prepared obs) ------
MSN = ["D1 medium spiny neuron", "D2 medium spiny neuron", "Eccentric medium spiny neuron", "Medium spiny neurons"]
NEURON_L3 = ["Excitatory neuron", "Inhibitory neuron", "Miscellaneous neuron"]
samp_parts = []
for s, df in tables.items():
    with h5py.File(os.path.join(PREP, s, f"{s}_prepared.h5ad"), "r") as f:
        obs = f["obs"]
        have = hb.column_names(obs)
        design = {c: np.array(["NA" if v is None else str(v) for v in hb.read_column(obs, c)], dtype=object)
                  for c in hb.SAFE_OBS_COLS if c in have}
    d = pd.DataFrame({"l3": df["level_3_labels"].astype(str).to_numpy(), "final": df["final_level_labels"].astype(str).to_numpy(),
                      "status": df["label_status"].to_numpy(), "conf": df["final_level_confidence"].to_numpy()})
    for c, v in design.items():
        d[c] = v
    keys = [c for c in ("sample_id", "technology", "sort_fraction", "region", "region_detail") if c in d.columns]
    g = d.groupby(keys).agg(
        n=("l3", "size"),
        frac_neuron_l3=("l3", lambda x: x.isin(NEURON_L3).mean()),
        frac_excitatory=("l3", lambda x: (x == "Excitatory neuron").mean()),
        frac_inhibitory=("l3", lambda x: (x == "Inhibitory neuron").mean()),
        frac_oligodendrocyte_incl_opc=("l3", lambda x: (x == "Oligodendrocyte").mean()),
        frac_opc_final=("final", lambda x: (x == "Oligodendrocyte progenitor cell").mean()),
        frac_astrocyte=("l3", lambda x: (x == "Astrocyte").mean()),
        frac_macrophage_incl_microglia=("l3", lambda x: (x == "Macrophage").mean()),
        frac_medium_spiny_final=("final", lambda x: x.isin(MSN).mean()),
        frac_inconsistent_hierarchy=("status", lambda x: (x == "labelled_inconsistent_hierarchy").mean()),
        frac_model_unassigned=("status", lambda x: (x == "model_unassigned").mean()),
        conf_median=("conf", "median"),
    ).reset_index()
    g.insert(0, "study", s)
    samp_parts.append(g)
    print(f"\nPER-SAMPLE LABEL MIX, {s}: {len(g)} samples. Across samples (min / median / max):")
    for col in [c for c in g.columns if c.startswith("frac_")] + ["conf_median"]:
        print(f"  {col:34s} {g[col].min():.3f} / {g[col].median():.3f} / {g[col].max():.3f}")
    for c in [k for k in keys if k != "sample_id"]:
        if g[c].nunique() > 1:
            by = d.groupby(c).agg(n=("l3", "size"), frac_neuron_l3=("l3", lambda x: x.isin(NEURON_L3).mean()),
                                  frac_medium_spiny_final=("final", lambda x: x.isin(MSN).mean()),
                                  frac_model_unassigned=("status", lambda x: (x == "model_unassigned").mean()))
            print(f"  by {c}:\n" + by.round(3).to_string())
        else:
            print(f"  {c}: single value {g[c].iloc[0]!r}")
    top = g.sort_values("frac_medium_spiny_final", ascending=False).head(8)
    print("  samples with the largest medium-spiny fraction:\n" + top[["sample_id", "n", "frac_medium_spiny_final", "frac_neuron_l3"]].round(3).to_string(index=False))
pd.concat(samp_parts, ignore_index=True).to_csv(os.path.join(COMB, "label_mix_by_sample.csv"), index=False, float_format="%.5g")

# ---- stack the per-study check tables ---------------------------------------------------------
for name in ("confidence_summary", "marker_by_predicted_label", "levels_without_label", "confidence_by_sample",
             "confidence_histogram", "label_mix_by_design_group"):
    frames = [pd.read_csv(os.path.join(OUT, s, "checks", f"{name}.csv")) for s in STUDIES
              if os.path.exists(os.path.join(OUT, s, "checks", f"{name}.csv"))]
    if frames:
        pd.concat(frames, ignore_index=True).to_csv(os.path.join(COMB, f"{name}_all_studies.csv"), index=False)
conf = pd.read_csv(os.path.join(COMB, "confidence_summary_all_studies.csv"))
sel = conf[(conf["scope"] == "all_cells") & conf["grouping"].isin(["all", "technology", "label_status"])]
print("\nCONFIDENCE, all nuclei\n" + sel.drop(columns=["scope", "conf_q25", "conf_q75", "conf_q95"]).round(3).to_string(index=False))

# ---- slurm accounting -------------------------------------------------------------------------
sacct_path = os.path.join(OUT, "logs", "sacct_jobs.psv")
jobs = None
if os.path.exists(sacct_path):
    sa = pd.read_csv(sacct_path, sep="|", dtype=str).fillna("")
    main = sa[~sa["JobID"].str.contains(r"\.")].set_index("JobID")
    batch = sa[sa["JobID"].str.endswith(".batch")].assign(JobID=lambda d: d["JobID"].str.replace(".batch", "", regex=False)).set_index("JobID")
    main["MaxRSS_batch"] = batch["MaxRSS"].reindex(main.index)
    main["MaxRSS_GB"] = (main["MaxRSS_batch"].str.rstrip("K").replace("", np.nan).astype(float) / 1024 ** 2).round(2)
    jobs = main.drop(columns=["MaxRSS"]).reset_index()
    jobs.to_csv(os.path.join(COMB, "jobs.csv"), index=False)
    print("\nJOBS (sacct)\n" + jobs.to_string(index=False))

summary = {"row_checks": row_checks, "label_status": st.to_dict(), "studies": {}}
for s in STUDIES:
    mpath = os.path.join(OUT, s, f"{s}_manifest.json")
    m = json.load(open(mpath))
    jid = str(m["run"].get("slurm_job_id"))
    if jobs is not None and jid in set(jobs["JobID"]):
        m["run"]["slurm_accounting"] = jobs[jobs["JobID"] == jid].iloc[0].to_dict()
        with open(mpath, "w") as fh:
            json.dump(m, fh, indent=2, default=str)
    summary["studies"][s] = {
        "cells_in": m["cells_in"], "rows_out": m["rows_out"], "label_status_counts": m["label_status_counts"],
        "cells_without_a_label_by_level": m["cells_without_a_label_by_level"],
        "feature_panel_found": m["feature_panel"]["found_in_query"], "feature_panel_size": m["feature_panel"]["model_genes"],
        "counts_check": m["counts_check"], "normalisation": m["normalisation"], "input": {k: m["input"][k] for k in ("path", "bytes", "mtime_utc", "sha256")},
        "job": m["run"].get("slurm_accounting"), "python_peak_rss_gb": m["run"]["python_peak_rss_gb"],
        "seconds_total": m["run"]["seconds_total"], "weights_sha256": m["package"]["weights_sha256"],
        "panhumanpy": m["package"]["panhumanpy"], "model_version": m["package"]["model_version"],
        "chunked_vs_oneshot": m.get("chunked_vs_oneshot"),
    }
with open(os.path.join(COMB, "summary.json"), "w") as fh:
    json.dump(summary, fh, indent=2, default=str)
print("\nwrote", COMB)
print("SUMMARY_DONE")
