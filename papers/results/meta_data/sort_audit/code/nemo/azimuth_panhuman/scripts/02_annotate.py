#!/usr/bin/env python
"""STEP 02 - Pan-human Azimuth (panhumanpy) labels for every nucleus of one prepared study object.

Blind to author annotations: the object is opened with h5py and only the obs index, the sample-level
obs columns in h5ad_blind.SAFE_OBS_COLS, var and the count matrix are read. The AnnData handed to
panhumanpy carries an obs with the cell IDs and no columns. The author_labels_sidecar files are
never opened.

No QC and no filtering: every row of the input is labelled and written, in input order.

The matrix is read and labelled in row chunks. panhumanpy normalises, predicts, calibrates and
refines each cell independently (and chunks internally itself), so chunking only bounds memory;
--verify-oneshot re-runs the whole object in a single call and compares.
"""
import argparse
import contextlib
import datetime
import gc
import hashlib
import io
import json
import os
import platform
import re
import resource
import sys
import time
import warnings
from collections import Counter

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5ad_blind as hb

ap = argparse.ArgumentParser()
ap.add_argument("--study", required=True)
ap.add_argument("--counts", required=True, help="'X' or 'layers/<name>': where the raw integer counts are")
ap.add_argument("--symbol-col", required=True, help="var column holding gene symbols")
ap.add_argument("--expected-cells", type=int, required=True)
ap.add_argument("--chunk-size", type=int, default=50000)
ap.add_argument("--verify-oneshot", action="store_true")
ap.add_argument("--marker-subsample", type=int, default=20000)
ap.add_argument("--seed", type=int, default=0)
args = ap.parse_args()

T_START = time.time()
N_THREADS = int(os.environ.get("OMP_NUM_THREADS", "4"))

import tensorflow as tf

tf.config.threading.set_intra_op_parallelism_threads(N_THREADS)
tf.config.threading.set_inter_op_parallelism_threads(2)

import anndata as ad
import keras
import panhumanpy as ph
import scipy
import sklearn
from panhumanpy import ANNotate, ANNotate_tools

OUT = os.environ["OUT"]
PREP = os.environ["PREP"]
STUDY = args.study
IN_PATH = os.path.join(PREP, STUDY, f"{STUDY}_prepared.h5ad")
OUT_DIR = os.path.join(OUT, STUDY)
CHK_DIR = os.path.join(OUT_DIR, "checks")
os.makedirs(CHK_DIR, exist_ok=True)

MODEL_VERSION = ANNotate.model_version_default
MAX_DEPTH = 8
REFINED = ["azimuth_broad", "azimuth_medium", "azimuth_fine"]
LEVELS = [f"level_{i}_labels" for i in range(1, MAX_DEPTH + 1)]
LABEL_COLS = REFINED + ["final_level_labels"] + LEVELS
# [PRIOR-KNOWLEDGE] canonical adult-cortex markers; used only to check predictions, never to make them
MARKERS_CLASS = ["SNAP25", "RBFOX3", "SLC17A7", "GAD1", "GAD2", "AQP4", "GFAP", "MBP", "PLP1", "MOG",
                 "PDGFRA", "VCAN", "CSF1R", "P2RY12", "CLDN5", "FLT1", "PDGFRB"]
# added after the pilot, which labelled ~13% of nuclei from frontal cortex as medium spiny neurons:
# striatal projection-neuron markers and cortical interneuron lineage / subclass markers
MARKERS_NEURON_SUBTYPE = ["PPP1R1B", "DRD1", "DRD2", "PENK", "TAC1", "LHX6", "ADARB2", "LAMP5", "SST", "PVALB", "VIP"]
MARKERS = MARKERS_CLASS + MARKERS_NEURON_SUBTYPE
PKG_KW = dict(feature_names_col="gene_symbol", model_version=MODEL_VERSION, eval_batch_size=8192,
              normalization_override=False, norm_check_batch_size=100, output_mode="detailed", refine=True)


def log(*a):
    print(f"[{time.time() - T_START:7.1f}s]", *a, flush=True)


def digest(path, algo="sha256"):
    h = hashlib.new(algo)
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 24), b""):
            h.update(block)
    return h.hexdigest()


def slurm_job_id():
    try:
        m = re.search(r"job_(\d+)", open("/proc/self/cgroup").read())
        if m:
            return m.group(1)
    except OSError:
        pass
    return os.environ.get("SLURM_JOB_ID")


def jsonable(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    return str(o)


NO_LABEL_SENTINEL = "__no_label_returned_by_panhumanpy__"
CL_FALLBACK = Counter()  # label column -> cells whose label was None when the crosswalk fallback was used


def add_cell_ontology(az, col):
    """The package's built-in crosswalk for one label column.

    panhumanpy 1.0.0 can return None as a refined label, and its crosswalk then raises TypeError while
    sorting the unmapped names for a warning (ANNotate_tools._map_labels), although it has already
    mapped None to 'unmapped'. When that happens the same built-in crosswalk is applied to the list of
    labels with None replaced, for the lookup only, by a sentinel that is in no crosswalk; the result
    is what the method would have returned ('unmapped'). The label column itself is not touched.
    """
    try:
        az.map_to_cell_ontology(col, include_cl_id=True)
        return
    except TypeError:
        pass
    df = az.cells_meta
    labels = df[col].tolist()
    none = [(v is None) or (isinstance(v, float) and v != v) for v in labels]
    safe = [NO_LABEL_SENTINEL if n else v for v, n in zip(labels, none)]
    cl, clid = ANNotate_tools.map_to_cell_ontology(safe, model_version=MODEL_VERSION, include_cl_id=True)
    df[f"{col}_CL"] = cl
    df[f"{col}_CL_ID"] = clid
    CL_FALLBACK[col] += int(sum(none))


def run_panhumanpy(X, cell_ids, var_df):
    """One call of the package's high-level interface on (a chunk of) the raw counts."""
    adata = ad.AnnData(X=X, obs=pd.DataFrame(index=pd.Index(cell_ids, dtype=object)), var=var_df)
    buf = io.StringIO()
    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        with contextlib.redirect_stdout(buf):
            az = ph.AzimuthNN(adata, **PKG_KW)
            for col in LABEL_COLS:
                add_cell_ontology(az, col)
    meta = az.cells_meta.copy()
    txt = buf.getvalue()
    msgs = sorted({f"{w.category.__name__}: {str(w.message)[:400]}" for w in wlist})
    del az, adata
    gc.collect()
    tf.keras.backend.clear_session()
    return meta, txt, msgs


def parse_pkg(txt):
    m_int = re.search(r"Integer counts detected by panhumanpy.ANNotate : (\w+)", txt)
    m_norm = re.search(r"Log-normalization performed by panhumanpy.ANNotate: (\w+)", txt)
    m_ov = re.search(r"Overlap w. feature reference: (\d+)", txt)
    return (m_int.group(1) if m_int else None, m_norm.group(1) if m_norm else None,
            int(m_ov.group(1)) if m_ov else None)


# ---------------------------------------------------------------------------------------------
log(f"study {STUDY} | input {IN_PATH}")
st = os.stat(IN_PATH)
in_sha = digest(IN_PATH)
log(f"input bytes {st.st_size:,} sha256 {in_sha}")

f = h5py.File(IN_PATH, "r")
ids = hb.read_index(f["obs"]).astype(object)
n_cells = len(ids)
if n_cells != args.expected_cells:
    raise SystemExit(f"cells in object ({n_cells}) != expected ({args.expected_cells})")
if not pd.Index(ids).is_unique:
    raise SystemExit("cell IDs are not unique")
obs_cols = hb.column_names(f["obs"])
groups = {c: np.array(["NA" if v is None else str(v) for v in hb.read_column(f["obs"], c)], dtype=object)
          for c in hb.SAFE_OBS_COLS if c in obs_cols}
var_index = np.array([str(v) for v in hb.read_index(f["var"])], dtype=object)
symbols = np.array(["" if s is None else str(s) for s in hb.read_column(f["var"], args.symbol_col)], dtype=object)
var_df = pd.DataFrame({"gene_symbol": symbols}, index=pd.Index(var_index))

node = hb.matrix_node(f, args.counts)
minfo = hb.matrix_info(node)
log(f"counts at {args.counts}: {minfo}")
reader = hb.CSRReader(node)
if reader.shape != (n_cells, len(symbols)):
    raise SystemExit(f"matrix shape {reader.shape} does not match obs/var ({n_cells}, {len(symbols)})")

tools = ANNotate_tools.InferenceTools("supervised", MODEL_VERSION)
panel = tools.load_inference_feature_panel()
sym_count = Counter(symbols.tolist())
panel_found = [g for g in panel if g in sym_count]
panel_missing = [g for g in panel if g not in sym_count]
panel_dup = [g for g in panel_found if sym_count[g] > 1]
with open(os.path.join(CHK_DIR, "panel_genes_missing_from_query.txt"), "w") as fh:
    fh.write("\n".join(panel_missing) + ("\n" if panel_missing else ""))
log(f"model feature panel: {len(panel)} genes | found in query {len(panel_found)} | missing {len(panel_missing)} "
    f"| found but symbol duplicated in query {len(panel_dup)}")

marker_cols = {m: np.flatnonzero(symbols == m) for m in MARKERS}
marker_found = {m: int(len(ix)) for m, ix in marker_cols.items()}
flat_cols = np.concatenate([ix for ix in marker_cols.values() if len(ix)]) if any(marker_found.values()) else np.array([], dtype=int)
flat_owner = np.concatenate([np.full(len(ix), j) for j, ix in enumerate(marker_cols.values()) if len(ix)]) if len(flat_cols) else np.array([], dtype=int)
log("marker genes found (rows in var):", marker_found)

# ---------------------------------------------------------------------------------------------
frames, chunk_log, pkg_warnings = [], [], set()
n_counts = np.zeros(n_cells, dtype=np.int64)
n_genes = np.zeros(n_cells, dtype=np.int64)
marker_counts = np.zeros((n_cells, len(MARKERS)), dtype=np.float32)
first_txt = None
for ci, s in enumerate(range(0, n_cells, args.chunk_size)):
    e = min(s + args.chunk_size, n_cells)
    t0 = time.time()
    X = reader.rows(s, e)
    d = X.data
    n_nonint = int(np.count_nonzero(np.mod(d, 1) != 0))
    n_neg = int(np.count_nonzero(d < 0))
    if n_nonint or n_neg:
        raise SystemExit(f"chunk {ci} rows {s}-{e}: {n_nonint} non-integer and {n_neg} negative values in "
                         f"{args.counts}; this is not a raw count matrix. Stopping without labelling.")
    n_counts[s:e] = np.rint(np.asarray(X.sum(axis=1)).ravel()).astype(np.int64)
    n_genes[s:e] = np.asarray((X > 0).sum(axis=1)).ravel()
    if len(flat_cols):
        sub = X[:, flat_cols].toarray()
        for k, j in enumerate(flat_owner):
            marker_counts[s:e, j] += sub[:, k]
    meta, txt, msgs = run_panhumanpy(X, ids[s:e], var_df)
    del X
    if first_txt is None:
        # drop the keras progress bars, keep the package's own messages
        first_txt = "\n".join(ln for ln in txt.splitlines() if "\x1b[" not in ln and "\u2501" not in ln and ln.strip())
        log("panhumanpy output for the first chunk:\n" + first_txt)
    p_int, p_norm, p_ov = parse_pkg(txt)
    if p_int != "True" or p_norm != "True":
        raise SystemExit(f"chunk {ci}: panhumanpy reported integer counts={p_int}, normalised={p_norm}; "
                         "expected True/True for raw counts. Stopping.")
    if not np.array_equal(meta.index.to_numpy().astype(object), ids[s:e]):
        raise SystemExit(f"chunk {ci}: panhumanpy returned rows in a different order or with different IDs")
    frames.append(meta)
    pkg_warnings.update(msgs)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 ** 2
    chunk_log.append({"chunk": ci, "start": s, "end": e, "nnz": int(len(d)), "seconds": round(time.time() - t0, 1),
                      "pkg_integer_counts_detected": p_int, "pkg_log_normalisation_performed": p_norm,
                      "pkg_feature_overlap": p_ov, "peak_rss_gb_so_far": round(rss, 2)})
    log(f"chunk {ci}: rows {s:,}-{e:,} nnz {len(d):,} | pkg integer={p_int} lognorm={p_norm} overlap={p_ov} "
        f"| {time.time() - t0:.1f}s | peak RSS {rss:.1f} GB")
for m in sorted(pkg_warnings):
    log("package warning:", m)
t_infer = time.time() - T_START
cl_fallback_main = dict(CL_FALLBACK)
log("crosswalk fallback used (label column -> cells with a None label):", cl_fallback_main)

# ---------------------------------------------------------------------------------------------
res = pd.concat(frames, axis=0)
del frames
res.insert(0, "cell_id", res.index.to_numpy())
res = res.reset_index(drop=True)
cols = ["cell_id"]
for c in REFINED + ["final_level_labels"]:
    cols += [c, f"{c}_CL", f"{c}_CL_ID"]
cols += ["full_hierarchical_labels", "final_level_confidence", "full_consistent_hierarchy"]
for c in LEVELS:
    cols += [c, f"{c}_CL", f"{c}_CL_ID"]
absent = [c for c in cols if c not in res.columns]
if absent:
    raise SystemExit(f"panhumanpy did not return expected columns: {absent}")
other = [c for c in res.columns if c not in cols]
res = res[cols + other]
res["final_level_confidence"] = res["final_level_confidence"].astype(np.float64)
res["full_consistent_hierarchy"] = res["full_consistent_hierarchy"].astype(bool)

# say in the row when the tool did not label a cell; label values themselves are left as returned.
# label_status is about the cell's own (final-level) label; levels_without_label names every refined
# level at which the package returned None or the string "False" for that cell.
NO_LABEL = {"False", "None", "nan", "NaN", "<NA>", ""}
gaps = pd.Series("", index=res.index)
gap_mask = {}
for c in REFINED + ["final_level_labels"]:
    gap_mask[c] = (res[c].isna() | res[c].astype(str).isin(NO_LABEL)).to_numpy()
    gaps = gaps.where(~gap_mask[c], gaps + c + ";")
unassigned = (res["final_level_labels"].astype(str).eq("Unassigned") | res["azimuth_broad"].astype(str).eq("Unassigned")).to_numpy()
inconsistent = ~res["full_consistent_hierarchy"].to_numpy()
status = np.where(gap_mask["final_level_labels"], "no_final_label",
                  np.where(unassigned, "model_unassigned",
                           np.where(inconsistent, "labelled_inconsistent_hierarchy", "labelled")))
res["label_status"] = status
log("refined label returned as 'False'/None versus hierarchy consistency (rows: consistent hierarchy):\n"
    + pd.crosstab(res["full_consistent_hierarchy"],
                  [pd.Series(gap_mask["azimuth_broad"], name="broad_missing"),
                   pd.Series(gap_mask["azimuth_medium"], name="medium_missing"),
                   pd.Series(gap_mask["azimuth_fine"], name="fine_missing")]).to_string())
res["levels_without_label"] = gaps.str.rstrip(";")
grow = []
for c in REFINED + ["final_level_labels"]:
    if gap_mask[c].any():
        sub = res.loc[gap_mask[c], [c, "final_level_labels", "full_hierarchical_labels", "full_consistent_hierarchy"]].copy()
        sub[c] = sub[c].astype(str)
        g = sub.groupby([c, "final_level_labels", "full_hierarchical_labels", "full_consistent_hierarchy"], dropna=False).size().reset_index(name="n")
        g.insert(0, "level_without_label", c)
        g = g.rename(columns={c: "value_returned"})
        grow.append(g)
gap_table = (pd.concat(grow, ignore_index=True).sort_values(["level_without_label", "n"], ascending=[True, False])
             if grow else pd.DataFrame(columns=["level_without_label", "value_returned", "final_level_labels",
                                                "full_hierarchical_labels", "full_consistent_hierarchy", "n"]))
gap_table.insert(0, "study", STUDY)
gap_table.to_csv(os.path.join(CHK_DIR, "levels_without_label.csv"), index=False)
gap_counts = {c: int(gap_mask[c].sum()) for c in gap_mask}
log("cells for which the package returned no label, by level:", gap_counts)
if len(gap_table):
    log("levels without a label, by the cell's final-level label (top 25):\n" + gap_table.head(25).to_string(index=False))
res["n_counts"] = n_counts
res["n_genes_detected"] = n_genes

if len(res) != n_cells or not np.array_equal(res["cell_id"].to_numpy().astype(object), ids):
    raise SystemExit("row count or cell-ID order differs from the input")

csv_path = os.path.join(OUT_DIR, f"{STUDY}_panhuman_azimuth_labels.csv.gz")
pq_path = os.path.join(OUT_DIR, f"{STUDY}_panhuman_azimuth_labels.parquet")
res.to_csv(csv_path, index=False, float_format="%.6g", compression={"method": "gzip", "compresslevel": 6, "mtime": 0})
res.to_parquet(pq_path, index=False)
back_csv = pd.read_csv(csv_path, usecols=["cell_id"], dtype=str)["cell_id"].to_numpy().astype(object)
back_pq = pd.read_parquet(pq_path, columns=["cell_id"])["cell_id"].to_numpy().astype(object)
roundtrip = {
    "csv_rows": int(len(back_csv)), "csv_ids_identical_to_input_in_order": bool(np.array_equal(back_csv, ids)),
    "parquet_rows": int(len(back_pq)), "parquet_ids_identical_to_input_in_order": bool(np.array_equal(back_pq, ids)),
    "ids_unique": bool(pd.Index(back_csv).is_unique),
}
log("round trip of the written tables:", roundtrip)
if not (roundtrip["csv_ids_identical_to_input_in_order"] and roundtrip["parquet_ids_identical_to_input_in_order"]):
    raise SystemExit("written table does not reproduce the input cell IDs")

# ---------------------------------------------------------------------------------------------
# checks (descriptive only; nothing here feeds back into the labels)
CHECK_LEVELS = ["azimuth_broad", "azimuth_medium", "azimuth_fine", "level_1_labels", "level_2_labels",
                "level_3_labels", "final_level_labels"]
w = res[CHECK_LEVELS + ["final_level_confidence", "full_consistent_hierarchy", "label_status", "n_counts",
                        "n_genes_detected"]].copy()
for c, v in groups.items():
    w[c] = v
for c in CHECK_LEVELS:
    w[c] = w[c].astype(str)

rows = []
for c in LABEL_COLS:
    vc = res.groupby([c, f"{c}_CL", f"{c}_CL_ID"], dropna=False).size().reset_index(name="n")
    for lab, cl, clid, n in vc.itertuples(index=False):
        rows.append((STUDY, c, lab, cl, clid, int(n), n / n_cells))
label_counts = pd.DataFrame(rows, columns=["study", "level", "label", "CL_label", "CL_ID", "n", "fraction"])
label_counts = label_counts.sort_values(["level", "n"], ascending=[True, False])
label_counts.to_csv(os.path.join(CHK_DIR, "label_counts_by_level.csv"), index=False)
hier = res.groupby("full_hierarchical_labels", dropna=False).size().reset_index(name="n").sort_values("n", ascending=False)
hier.insert(0, "study", STUDY)
hier.to_csv(os.path.join(CHK_DIR, "full_hierarchical_label_counts.csv"), index=False)


def conf_stats(frame, by, scope):
    g = frame.groupby(by, dropna=False, observed=True)
    q = lambda p: (lambda s: s.quantile(p))
    out = g.agg(
        n=("final_level_confidence", "size"), conf_mean=("final_level_confidence", "mean"),
        conf_q05=("final_level_confidence", q(0.05)), conf_q25=("final_level_confidence", q(0.25)),
        conf_median=("final_level_confidence", "median"), conf_q75=("final_level_confidence", q(0.75)),
        conf_q95=("final_level_confidence", q(0.95)),
        frac_conf_below_0_5=("final_level_confidence", lambda s: (s < 0.5).mean()),
        frac_conf_below_0_75=("final_level_confidence", lambda s: (s < 0.75).mean()),
        frac_model_unassigned=("label_status", lambda s: (s == "model_unassigned").mean()),
        frac_inconsistent_hierarchy=("full_consistent_hierarchy", lambda s: (~s).mean()),
        median_n_counts=("n_counts", "median"), median_n_genes=("n_genes_detected", "median"),
    ).reset_index()
    by_l = [by] if isinstance(by, str) else list(by)
    out.insert(0, "group", out[by_l].astype(str).agg(" | ".join, axis=1))
    out = out.drop(columns=by_l)
    out.insert(0, "grouping", "+".join(by_l))
    out.insert(0, "scope", scope)
    out.insert(0, "study", STUDY)
    return out


w["all"] = "all"
parts = []
for scope, frame in (("all_cells", w), ("excluding_model_unassigned", w[w["label_status"] != "model_unassigned"])):
    if not len(frame):
        continue
    parts.append(conf_stats(frame, "all", scope))
    for c in [g for g in groups if g != "sample_id"]:
        parts.append(conf_stats(frame, c, scope))
    for c in ["azimuth_broad", "azimuth_medium", "level_1_labels", "level_3_labels", "final_level_labels", "label_status"]:
        parts.append(conf_stats(frame, c, scope))
    if "technology" in groups and len(set(groups["technology"])) > 1:
        parts.append(conf_stats(frame, ["technology", "level_3_labels"], scope))
        parts.append(conf_stats(frame, ["technology", "label_status"], scope))
        if "sort_fraction" in groups:
            parts.append(conf_stats(frame, ["technology", "sort_fraction"], scope))
conf = pd.concat(parts, ignore_index=True)
conf.to_csv(os.path.join(CHK_DIR, "confidence_summary.csv"), index=False, float_format="%.5g")
if "sample_id" in groups:
    conf_stats(w, "sample_id", "all_cells").to_csv(os.path.join(CHK_DIR, "confidence_by_sample.csv"), index=False, float_format="%.5g")

edges = np.linspace(0, 1, 21)
hrows = []
for gname in ["all"] + [g for g in ("technology",) if g in groups]:
    for val, sub in w.groupby(gname):
        h, _ = np.histogram(sub["final_level_confidence"].to_numpy(), bins=edges)
        for lo, hi, k in zip(edges[:-1], edges[1:], h):
            hrows.append((STUDY, gname, val, round(lo, 2), round(hi, 2), int(k), k / len(sub)))
pd.DataFrame(hrows, columns=["study", "grouping", "group", "bin_lo", "bin_hi", "n", "fraction"]).to_csv(
    os.path.join(CHK_DIR, "confidence_histogram.csv"), index=False, float_format="%.5g")

xrows = []
for c in [g for g in groups if g != "sample_id"]:
    for lvl in ("level_1_labels", "level_3_labels", "final_level_labels", "label_status"):
        ct = w.groupby([c, lvl]).size().reset_index(name="n")
        tot = w.groupby(c).size()
        for gv, lab, n in ct.itertuples(index=False):
            xrows.append((STUDY, c, gv, lvl, lab, int(n), n / tot[gv]))
pd.DataFrame(xrows, columns=["study", "grouping", "group", "level", "label", "n", "fraction_of_group"]).to_csv(
    os.path.join(CHK_DIR, "label_mix_by_design_group.csv"), index=False, float_format="%.5g")

# marker check: same scale the model sees (CP10k over all genes, log1p)
cp10k = marker_counts / np.maximum(n_counts, 1)[:, None] * 1e4
lognorm = np.log1p(cp10k)
rng = np.random.default_rng(args.seed)
sub_idx = np.sort(rng.choice(n_cells, size=min(n_cells, args.marker_subsample), replace=False))
mrows = []
for scope, idx in (("random_subsample", sub_idx), ("all_cells", np.arange(n_cells))):
    for lvl in ("azimuth_broad", "azimuth_medium", "level_1_labels", "level_3_labels", "final_level_labels"):
        labs = w[lvl].to_numpy()[idx]
        for lab in pd.unique(labs):
            sel = idx[labs == lab]
            for j, mk in enumerate(MARKERS):
                mrows.append((STUDY, scope, lvl, lab, int(len(sel)), mk, marker_found[mk],
                              float((marker_counts[sel, j] > 0).mean()), float(lognorm[sel, j].mean())))
mk_df = pd.DataFrame(mrows, columns=["study", "scope", "level", "label", "n_cells", "marker", "marker_rows_in_var",
                                     "frac_cells_expressing", "mean_log1p_cp10k"])
mk_df.to_csv(os.path.join(CHK_DIR, "marker_by_predicted_label.csv"), index=False, float_format="%.5g")
pd.set_option("display.width", 250, "display.max_columns", 40, "display.max_rows", 200)
for lvl, panel_name, panel_genes in (("level_3_labels", "class markers", MARKERS_CLASS),
                                     ("final_level_labels", "class markers", MARKERS_CLASS),
                                     ("final_level_labels", "neuron subtype markers", MARKERS_NEURON_SUBTYPE)):
    v = mk_df[(mk_df["scope"] == "random_subsample") & (mk_df["level"] == lvl) & (mk_df["n_cells"] >= 20)]
    wide = v.pivot(index=["label", "n_cells"], columns="marker", values="frac_cells_expressing")[panel_genes]
    log(f"marker check ({panel_name}), random subsample n={len(sub_idx)} seed={args.seed}, fraction of cells "
        f"expressing, by {lvl}:\n" + wide.sort_index(level="n_cells", ascending=False).round(2).to_string())

for lvl in ("azimuth_broad", "level_1_labels", "azimuth_medium", "level_3_labels"):
    log(f"label mix, {lvl}:\n" + w[lvl].value_counts().to_string())
vc_final = w["final_level_labels"].value_counts()
log(f"label mix, final_level_labels ({len(vc_final)} distinct; showing those with >= 20 nuclei, "
    f"the rest sum to {int(vc_final[vc_final < 20].sum())}):\n" + vc_final[vc_final >= 20].to_string())
for c in [g for g in groups if g not in ("sample_id",) and len(set(groups[g])) > 1]:
    log(f"level_3_labels by {c} (fraction of each group; labels >= 1% in any group):\n"
        + pd.crosstab(w["level_3_labels"], w[c], normalize="columns").pipe(lambda t: t[(t >= 0.01).any(axis=1)]).round(3).to_string())
log("label_status:\n" + res["label_status"].value_counts().to_string())
log("confidence (all cells):\n" + conf[(conf["scope"] == "all_cells") & conf["grouping"].isin(["all", "technology"])]
    .drop(columns=["study", "scope"]).round(3).to_string(index=False))

# ---------------------------------------------------------------------------------------------
oneshot = None
if args.verify_oneshot:
    log("verify-oneshot: one panhumanpy call on the whole object")
    Xall = reader.rows(0, n_cells)
    one, txt1, _ = run_panhumanpy(Xall, ids, var_df)
    del Xall
    cmp_cols = [c for c in cols if c not in ("cell_id", "final_level_confidence")]
    diff = {c: int((one[c].astype(str).to_numpy() != res[c].astype(str).to_numpy()).sum()) for c in cmp_cols}
    dconf = np.abs(one["final_level_confidence"].to_numpy(dtype=np.float64) - res["final_level_confidence"].to_numpy())
    oneshot = {"n_cells": int(n_cells), "chunk_size": args.chunk_size,
               "ids_identical": bool(np.array_equal(one.index.to_numpy().astype(object), ids)),
               "n_cells_differing_by_column": diff, "total_label_differences": int(sum(diff.values())),
               "confidence_max_abs_diff": float(dconf.max()), "confidence_n_diff_gt_1e-4": int((dconf > 1e-4).sum()),
               "pkg_messages": parse_pkg(txt1)}
    with open(os.path.join(CHK_DIR, "chunked_vs_oneshot.json"), "w") as fh:
        json.dump(oneshot, fh, indent=2, default=jsonable)
    log("chunked vs one-shot:", json.dumps(oneshot, default=jsonable))
f.close()

# ---------------------------------------------------------------------------------------------
weights = ANNotate_tools.CACHE_DIR / MODEL_VERSION / "inference_model" / "inference_model.keras"
ov = sorted({c["pkg_feature_overlap"] for c in chunk_log})
manifest = {
    "study": STUDY,
    "written_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "input": {"path": IN_PATH, "bytes": st.st_size,
              "mtime_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(st.st_mtime)), "sha256": in_sha,
              "counts_location": args.counts, "matrix": minfo, "symbol_column": f"var['{args.symbol_col}']",
              "n_genes": int(len(symbols)), "n_gene_symbols_unique": int(len(sym_count)),
              "obs_columns_read": ["<index>"] + list(groups), "obs_columns_not_read": [c for c in obs_cols if c not in groups]},
    "cells_in": int(n_cells), "rows_out": int(len(res)), "expected_cells": args.expected_cells,
    "cell_ids": {"unique": True, "unchanged_and_in_input_order": True, "roundtrip_of_written_files": roundtrip},
    "filtering": "none: no QC, no cells dropped",
    "label_status_counts": res["label_status"].value_counts().to_dict(),
    "cells_without_a_label_by_level": gap_counts,
    "crosswalk": {
        "source": "panhumanpy built-in: AzimuthNN.map_to_cell_ontology(col, include_cl_id=True)",
        "fallback_cells_with_None_label_by_column": cl_fallback_main,
        "fallback_note": "panhumanpy 1.0.0 raises TypeError in ANNotate_tools._map_labels when a label column "
                         "contains None; for those columns the same built-in crosswalk was applied to the label "
                         "list with None swapped for a sentinel during the lookup. Labels unchanged; CL = 'unmapped'."},
    "counts_check": {"all_values_integer_and_non_negative": True, "values_checked": int(sum(c["nnz"] for c in chunk_log)),
                     "cells_with_zero_total_counts": int((n_counts == 0).sum()),
                     "median_n_counts": float(np.median(n_counts)), "median_n_genes_detected": float(np.median(n_genes))},
    "normalisation": {
        "applied_by": "panhumanpy.ANNotate_tools.normalize (inside AzimuthNN)",
        "what": "each cell scaled to 10,000 total counts over all genes in the query, then natural log1p",
        "input_given": "raw integer counts", "normalization_override": False, "norm_check_batch_size": 100,
        "package_reported_integer_counts_in_all_chunks": all(c["pkg_integer_counts_detected"] == "True" for c in chunk_log),
        "package_reported_log_normalisation_performed_in_all_chunks": all(c["pkg_log_normalisation_performed"] == "True" for c in chunk_log)},
    "feature_panel": {"model_genes": len(panel), "found_in_query": len(panel_found), "missing_from_query": len(panel_missing),
                      "fraction_found": len(panel_found) / len(panel), "overlap_reported_by_package": ov,
                      "matching": "exact gene symbol; missing panel genes are zero-filled by the package",
                      "panel_genes_with_duplicated_symbol_in_query": panel_dup,
                      "missing_list": "checks/panel_genes_missing_from_query.txt"},
    "package": {"panhumanpy": ph.__version__, "panhumanpy_name": ph.__version_name__, "model_version": MODEL_VERSION,
                "model_meta": tools.load_model_meta(), "call": "panhumanpy.AzimuthNN(adata, **kwargs); .map_to_cell_ontology(col, include_cl_id=True)",
                "kwargs": PKG_KW, "weights_path": str(weights), "weights_bytes": os.path.getsize(weights),
                "weights_sha256": digest(weights), "weights_md5": digest(weights, "md5"),
                "weights_source": ANNotate_tools.MODEL_URLS[MODEL_VERSION],
                "crosswalk": "panhumanpy/_tools/v1/cell_ontology_map/cell_ontology_map.csv (HuBMAP crosswalk v1.1, doi:10.48539/HBM727.TLKL.237)",
                "tensorflow": tf.__version__, "keras": keras.__version__, "numpy": np.__version__, "pandas": pd.__version__,
                "scipy": scipy.__version__, "scikit_learn": sklearn.__version__, "anndata": ad.__version__,
                "h5py": h5py.__version__, "python": platform.python_version()},
    "run": {"slurm_job_id": slurm_job_id(), "host": platform.node(), "threads": N_THREADS,
            "cpus_visible": len(os.sched_getaffinity(0)), "chunk_size": args.chunk_size, "n_chunks": len(chunk_log),
            "seconds_labelling": round(t_infer, 1), "seconds_total": round(time.time() - T_START, 1),
            "python_peak_rss_gb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 ** 2, 2),
            "slurm_accounting": "added by 03_summarise.py from sacct once the job has ended", "chunks": chunk_log},
    "package_warnings": sorted(pkg_warnings),
    "marker_genes_rows_in_var": marker_found,
    "chunked_vs_oneshot": oneshot,
    "outputs": {"per_cell_csv": {"path": csv_path, "bytes": os.path.getsize(csv_path), "sha256": digest(csv_path)},
                "per_cell_parquet": {"path": pq_path, "bytes": os.path.getsize(pq_path), "sha256": digest(pq_path)},
                "columns": list(res.columns), "checks_dir": CHK_DIR},
}
with open(os.path.join(OUT_DIR, f"{STUDY}_manifest.json"), "w") as fh:
    json.dump(manifest, fh, indent=2, default=jsonable)
with open(os.path.join(CHK_DIR, "panhumanpy_stdout_first_chunk.txt"), "w") as fh:
    fh.write(first_txt or "")
log(f"wrote {csv_path} ({os.path.getsize(csv_path):,} bytes), {pq_path}, manifest. rows={len(res):,}")
log("ANNOTATION_DONE")
