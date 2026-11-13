"""Per-cell statuses of spec 6.4 from F7's marker evidence (agent F3). Rules: THRESHOLDS.md section 10.

Inputs : --cells harvest/cells.tsv.gz  --evidence evidence/evidence.tsv.gz  [--f2 ...] [--vocab ...]
Outputs: in --outdir
  reference.tsv            per reference, quantile set, class and level: reference cell count and thresholds
  status_composition.tsv   per labelling as primary: status counts, dataset-purity bounds, confirmed share with
                           Korn-Graubard interval, per class and overall
  status_floor.tsv         floor from confirmed calls among the authors' unsorted neurons
  status_detection.tsv     detection rules 1, 2, 3 (evidence part), 4, the call, k of D donors
  status_flags.tsv         flags beside the status (second classifier disagrees; on-target with off-target markers)
  status_doublet.tsv       doublet score by status (description only)
  status_summary.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f3_io as fio  # noqa: E402
import f3_stats as st  # noqa: E402

PER_CELL_LABS = ["cus", "cus_mmc", "fab", "cla", "cus+f2", "cus_mmc+f2", "fab+f2", "cla+f2", "az", "f2_mmc", "author"]
STATUSES = ["on_target", "confirmed", "hybrid", "unsupported", "unresolved", "unlabelled"]
QUANTILE_SETS = {"q05_95": (0.05, 0.95), "q01_99": (0.01, 0.99), "q10_90": (0.10, 0.90)}
MIN_REF = 50
UNSORTED_STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE138852", "GSE287652"]
NOT_PLACED = {"outside_vocabulary", "unplaced", "empty_label", fio.NEURON_UNSPEC}  # target cats override below


def resolve_panels(columns: list[str], override: dict | None = None) -> dict:
    """Map each broad class to its marker-fraction column in F7's table."""
    if override:
        return {k: v for k, v in override.items() if v in columns}
    out = {}
    for c in fio.BROAD:
        pats = [f"marker_frac__{c}", f"mf_{c}", f"marker_frac_{c}", f"marker_fraction_{c}", f"{c}_marker_fraction",
                f"{c}_marker_frac", f"frac_{c}", f"panel_{c}", f"{c}_frac", f"mf.{c}"]
        hit = [p for p in pats if p in columns]
        if not hit:
            hit = [col for col in columns if re.fullmatch(rf"(?:.*_)?{re.escape(c)}(?:_.*)?", col)
                   and ("frac" in col or "mf" in col or "panel" in col or "marker" in col)]
        if hit:
            out[c] = hit[0]
    return out


def other_blind(a: str, present: list[str]) -> str | None:
    src = fio.LABELLINGS[a]["source"]
    mmc = "f2_mmc" if "f2_mmc" in present else ("cus_mmc" if "cus_mmc" in present else None)
    if src == "az":
        return mmc
    if src in ("cus_mmc", "f2_mmc"):
        return "az" if "az" in present else None
    return "az" if "az" in present else mmc


def ref_thresholds(ev: dict, ref_mask_by_class: dict, chem: np.ndarray, fam: np.ndarray, target: list[str],
                   qlo: float, qhi: float, label: str, rows: list) -> dict:
    """Thresholds per (class, chemistry value); falls back to family, then all, below MIN_REF cells."""
    thr = {}
    tmax = np.nanmax(np.stack([ev[t] for t in target if t in ev], axis=1), axis=1) if any(
        t in ev for t in target) else None
    chems = sorted(set(chem) - {""})
    on_mask = np.zeros(chem.size, dtype=bool)
    for t in target:
        if t in ref_mask_by_class:
            on_mask |= ref_mask_by_class[t]
    for k in list(ref_mask_by_class) + ["__on__"]:
        base = on_mask if k == "__on__" else ref_mask_by_class[k]
        for cv in chems:
            fv = fam[chem == cv][0] if (chem == cv).any() else ""
            level, m = None, None
            for lev, mm in (("chemistry", base & (chem == cv)), ("family", base & (fam == fv)), ("all", base)):
                if mm.sum() >= MIN_REF:
                    level, m = lev, mm
                    break
            if m is None:
                level, m = "too_few", base
            rec = {"reference": label, "class": k if k != "__on__" else "on_target", "chemistry": cv,
                   "level": level, "n_ref": int(m.sum()), "qlo": qlo, "qhi": qhi}
            if k == "__on__":
                rec["on_lo"] = float(np.nanquantile(tmax[m], qlo)) if tmax is not None and m.any() else np.nan
            else:
                rec["own_lo"] = float(np.nanquantile(ev[k][m], qlo)) if k in ev and m.any() else np.nan
                rec["on_hi"] = float(np.nanquantile(tmax[m], qhi)) if tmax is not None and m.any() else np.nan
            if level == "too_few":
                rec["own_lo"] = rec.get("own_lo", np.nan) if m.sum() >= 10 else np.nan
                rec["on_hi"] = rec.get("on_hi", np.nan) if m.sum() >= 10 else np.nan
                rec["on_lo"] = rec.get("on_lo", np.nan) if m.sum() >= 10 else np.nan
            thr[(rec["class"], cv)] = rec
            rows.append(rec)
    return thr


def assign_status(cat: np.ndarray, chem: np.ndarray, ev: dict, target: list[str], thr: dict) -> tuple:
    """Spec 6.4 rules in order. Returns status array and, for on-target cells, the off-target class whose markers
    are in range (flag), else ''."""
    n = cat.size
    status = np.full(n, "unresolved", dtype=object)
    status[cat == "not_in_object"] = "unlabelled"
    status[np.isin(cat, list(NOT_PLACED))] = "unresolved"
    on = np.isin(cat, target)
    status[on] = "on_target"
    tmax = np.nanmax(np.stack([ev[t] for t in target if t in ev], axis=1), axis=1)
    off_classes = [c for c in fio.BROAD if c not in target]
    for k in off_classes:
        for cv in set(chem):
            idx = (cat == k) & (chem == cv)
            if not idx.any():
                continue
            rec = thr.get((k, cv))
            on_rec = thr.get(("on_target", cv))
            if rec is None or k not in ev or not np.isfinite(rec.get("own_lo", np.nan)):
                continue  # no reference or no panel: rule 6, unresolved
            own_in = ev[k][idx] >= rec["own_lo"]
            on_above = tmax[idx] > rec["on_hi"] if np.isfinite(rec.get("on_hi", np.nan)) else np.zeros(idx.sum(), bool)
            on_present = (tmax[idx] >= on_rec["on_lo"]) if on_rec is not None and np.isfinite(
                on_rec.get("on_lo", np.nan)) else np.zeros(idx.sum(), bool)
            s = np.full(idx.sum(), "unresolved", dtype=object)
            s[own_in & ~on_above] = "confirmed"
            s[own_in & on_above] = "hybrid"
            s[~own_in & on_present] = "unsupported"
            status[idx] = s
    # flag: on-target cell carrying some off-target class's markers in range (largest margin)
    flag = np.full(n, "", dtype=object)
    best = np.full(n, -np.inf)
    for k in off_classes:
        if k not in ev:
            continue
        lo = np.array([thr.get((k, cv), {}).get("own_lo", np.nan) for cv in chem])
        margin = ev[k] - lo
        hit = on & np.isfinite(margin) & (margin >= 0) & (margin > best)
        flag[hit] = k
        best[hit] = margin[hit]
    return status, flag


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cells", required=True)
    ap.add_argument("--evidence", required=True)
    ap.add_argument("--f2", default=None)
    ap.add_argument("--vocab", default=None)
    ap.add_argument("--panel-map", default=None, help="JSON {broad_class: evidence column}; default: resolve")
    ap.add_argument("--doublet-col", default="doublet_score")
    ap.add_argument("--a13", default=None, help="decisions/label_to_class directory (THRESHOLDS.md section 14)")
    ap.add_argument("--per-cell-out", default=None,
                    help="write per-cell category and status for GSE263468, primary configuration (internal reference, "
                         "quantiles 5/95), for the main labellings")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--primary-only", action="store_true",
                    help="only the primary configuration: quantiles 5/95; GSE263468 internal reference; GSE327289 pool")
    a = ap.parse_args()
    t0 = time.time()
    os.makedirs(a.outdir, exist_ok=True)
    warnings: list[str] = []

    if a.a13:
        fio.load_a13(a.a13)
    df, absent = fio.load_cells(a.cells)
    df, f2info = fio.attach_f2(df, a.f2)
    ev_cols = fio.read_header(a.evidence)
    override = json.load(open(a.panel_map)) if a.panel_map else None
    panels = resolve_panels(ev_cols, override)
    missing = [c for c in fio.BROAD if c not in panels]
    if missing:
        warnings.append(f"no marker-fraction column found for: {missing}; off-target calls of these classes "
                        f"become unresolved (rule 6)")
    use = ["cell_key"] + sorted(set(panels.values())) + ([a.doublet_col] if a.doublet_col in ev_cols else [])
    ev_df = pd.read_csv(a.evidence, sep="\t", usecols=use, keep_default_na=False, dtype={"cell_key": str})
    for c in use[1:]:
        ev_df[c] = pd.to_numeric(ev_df[c].replace("", np.nan), errors="coerce")
    ev_df = ev_df.drop_duplicates("cell_key").set_index("cell_key")
    pos = ev_df.index.get_indexer(df["cell_key"])
    matched = pos >= 0
    print(f"evidence rows {len(ev_df):,}; matched {matched.sum():,} of {len(df):,} cells", flush=True)
    ev = {}
    for k, col in panels.items():
        v = np.full(len(df), np.nan)
        v[matched] = ev_df[col].to_numpy(dtype=float)[pos[matched]]
        ev[k] = v
    dbl = np.full(len(df), np.nan)
    if a.doublet_col in ev_df.columns:
        dbl[matched] = ev_df[a.doublet_col].to_numpy(dtype=float)[pos[matched]]
    cats = {name: fio.categorise(df, name, warnings) for name in fio.LABELLINGS}
    vocab = fio.vocab_classes(a.vocab, df, cats, warnings)
    cats = fio.add_composites(cats)  # THRESHOLDS 11
    study = df["study"].astype(str).to_numpy()
    frac = df["fraction"].astype(str).to_numpy()
    chem = df["chemistry"].astype(str).to_numpy()
    fam = df["chemistry_family"].astype(str).to_numpy()
    donor = df["donor"].astype(str).to_numpy()

    ref_rows, comp_rows, floor_rows, det_rows, flag_rows, dbl_rows = [], [], [], [], [], []
    per_cell: dict = {}
    present263 = fio.present_labellings(df, cats, "GSE263468") if (study == "GSE263468").any() else []
    mmc_ref = "f2_mmc" if "f2_mmc" in present263 else "cus_mmc"
    az = cats["az"].astype(str).to_numpy()
    mmc_ref_cat = cats[mmc_ref].astype(str).to_numpy()
    cus_mmc_cat = cats["cus_mmc"].astype(str).to_numpy()

    # reference cell sets: both blind classifiers agree on class, unsorted, with evidence
    refs = {}
    m_primary = (study == "GSE263468") & (frac == "unsorted") & matched
    refs["internal_GSE263468"] = {k: m_primary & (az == k) & (mmc_ref_cat == k) for k in fio.BROAD}
    m_pool = np.isin(study, UNSORTED_STUDIES) & (frac == "unsorted") & matched
    refs["pool_unsorted_studies"] = {k: m_pool & (az == k) & (cus_mmc_cat == k) for k in fio.BROAD}
    if not m_pool.any():
        warnings.append("no evidence rows for the unsorted studies yet: second reference not available")

    jobs = []  # (study, target, reference, labellings)
    if present263:
        jobs.append(("GSE263468", fio.TARGET["GSE263468"], "internal_GSE263468", present263))
        if not a.primary_only:
            jobs.append(("GSE263468", fio.TARGET["GSE263468"], "pool_unsorted_studies", present263))
    present327 = [x for x in fio.present_labellings(df, cats, "GSE327289") if not fio.is_composite(x)] \
        if (study == "GSE327289").any() else []
    if present327:
        jobs.append(("GSE327289", fio.TARGET["GSE327289"], "pool_unsorted_studies", present327))
        jobs.append(("GSE327289", fio.TARGET_SECONDARY["GSE327289"], "pool_unsorted_studies", present327))

    for stdy, target, refname, present in jobs:
        tname = "primary" if target == fio.TARGET[stdy] else "secondary"
        in_study = (study == stdy) & matched
        if not in_study.any():
            warnings.append(f"{stdy}: no evidence rows matched; statuses not computed")
            continue
        if not any(r.any() for r in refs[refname].values()):
            warnings.append(f"{stdy} with {refname}: no reference cells; skipped")
            continue
        off_classes = [c for c in fio.BROAD if c not in target]
        sub = np.where(in_study)[0]
        dsub = pd.Categorical(donor[sub])
        dcode, nd = dsub.codes.astype(np.int64), len(dsub.categories)
        for qname, (qlo, qhi) in QUANTILE_SETS.items():
            if a.primary_only and qname != "q05_95":
                continue
            thr = ref_thresholds(ev, refs[refname], chem, fam, target, qlo, qhi,
                                 f"{refname}|{stdy}|{tname}", ref_rows)
            evs = {k: v[sub] for k, v in ev.items()}
            for A in present:
                if fio.LABELLINGS[A]["source"] == "az" and A not in ("az", "az_raw"):
                    continue
                if fio.is_composite(A) and not A.endswith("+f2"):
                    continue
                if qname != "q05_95" and A not in ("cus", "cus_mmc", "fab", "cla", "az", "f2_mmc"):
                    continue
                cat = cats[A].astype(str).to_numpy()[sub]
                status, flag = assign_status(cat, chem[sub], evs, target, thr)
                if (a.per_cell_out and stdy == "GSE263468" and refname == "internal_GSE263468" and qname == "q05_95"
                        and A in PER_CELL_LABS):
                    per_cell.setdefault("_sub", sub)
                    per_cell[f"class_{A}"] = cat
                    per_cell[f"status_{A}"] = status
                B = other_blind(A, present)
                catB = cats[B].astype(str).to_numpy()[sub] if B else None
                fr_sub = frac[sub]
                fracs = sorted(set(fr_sub))
                strata = fio.strata_masks(df.iloc[sub], stdy)
                dens = fio.denominator_masks(df.iloc[sub].reset_index(drop=True), A, stdy)
                floors = {}
                # status floor from the authors' unsorted neurons (GSE263468 only)
                if stdy == "GSE263468":
                    auth = cats["author"].astype(str).to_numpy()[sub]
                    for den, dm in dens.items():
                        for sname, sm in strata.items():
                            base_m = (fr_sub == "unsorted") & np.isin(auth, target) & dm & sm
                            mf = np.bincount(dcode[base_m], minlength=nd)
                            keep = mf >= 1
                            for k in off_classes + ["off_target"]:
                                hit = base_m & (status == "confirmed") & (
                                    np.isin(cat, off_classes) if k == "off_target" else cat == k)
                                y = np.bincount(dcode[hit], minlength=nd)
                                fl = st.floor_quantile(y[keep] / mf[keep])
                                floors[(den, sname, k)] = fl
                                floor_rows.append({"study": stdy, "target_set": tname, "reference": refname,
                                                   "quantiles": qname, "labelling": A, "denominator": den,
                                                   "stratum": sname, "class": k, "n_donors": int(keep.sum()),
                                                   "n_author_neurons": int(mf.sum()), "n_confirmed": int(y.sum()),
                                                   "floor": fl})
                for fr in fracs:
                    for den, dm in dens.items():
                        for sname, sm in strata.items():
                            msk = (fr_sub == fr) & dm & sm
                            if not msk.any():
                                continue
                            m_d = np.bincount(dcode[msk], minlength=nd)
                            base = {"study": stdy, "target_set": tname, "reference": refname, "quantiles": qname,
                                    "labelling": A, "fraction": fr, "denominator": den, "stratum": sname}
                            # overall
                            for sname_ in STATUSES:
                                y = np.bincount(dcode[msk & (status == sname_)], minlength=nd)
                                comp_rows.append({**base, "class": "all_classes", "status": sname_,
                                                  **st.clustered_proportion(y, m_d)})
                            offc = np.isin(cat, off_classes)
                            for nm, cond in (("lower_bound_confirmed", status == "confirmed"),
                                             ("upper_bound_conf_hyb_unres", np.isin(status, ["confirmed", "hybrid", "unresolved"])),
                                             ("unresolved_offtarget_calls", offc & (status == "unresolved"))):
                                y = np.bincount(dcode[msk & cond], minlength=nd)
                                comp_rows.append({**base, "class": "all_classes", "status": nm,
                                                  **st.clustered_proportion(y, m_d)})
                            for k in off_classes:
                                for s_ in ("confirmed", "hybrid", "unsupported", "unresolved"):
                                    y = np.bincount(dcode[msk & (cat == k) & (status == s_)], minlength=nd)
                                    comp_rows.append({**base, "class": k, "status": s_,
                                                      **st.clustered_proportion(y, m_d)})
                            if not (fr in ("neun_sorted", "depletion_sorted")):
                                continue
                            # flags
                            if B is not None:
                                for k in off_classes:
                                    cm = msk & (cat == k) & (status == "confirmed")
                                    lab = cm & (catB != "not_in_object")
                                    flag_rows.append({**base, "flag": "second_classifier_disagrees",
                                                      "class": k, "other": B, "n_confirmed": int(cm.sum()),
                                                      "n_labelled_by_other": int(lab.sum()),
                                                      "n_disagree": int((lab & (catB != k)).sum())})
                            onm = msk & (status == "on_target")
                            for k in off_classes:
                                flag_rows.append({**base, "flag": "on_target_with_offtarget_markers", "class": k,
                                                  "n_on_target": int(onm.sum()), "n_flagged": int((onm & (flag == k)).sum())})
                            if np.isfinite(dbl[sub]).any():
                                for s_ in STATUSES:
                                    v = dbl[sub][msk & (status == s_)]
                                    v = v[np.isfinite(v)]
                                    if v.size:
                                        q = np.quantile(v, [0.25, 0.5, 0.75, 0.9])
                                        dbl_rows.append({**base, "status": s_, "n": int(v.size), "q25": q[0],
                                                         "median": q[1], "q75": q[2], "q90": q[3]})
                            # detection, status version
                            on_cells = msk & (status == "on_target")
                            for k in off_classes:
                                calls = msk & (cat == k)
                                conf = calls & (status == "confirmed")
                                y = np.bincount(dcode[conf], minlength=nd)
                                pr = st.clustered_proportion(y, m_d)
                                n_c = int(conf.sum())
                                fl = floors.get((den, sname, k), np.nan)
                                rule1 = bool(pr["estimate"] > fl) if np.isfinite(fl) else None
                                share_ch = float(np.isin(status[calls], ["confirmed", "hybrid"]).mean()) if calls.any() else np.nan
                                auc = st.auroc(evs[k][calls], evs[k][on_cells]) if k in evs and calls.any() else np.nan
                                rule3e = bool(share_ch >= 0.5 and auc >= 0.90) if np.isfinite(auc) and np.isfinite(share_ch) else False
                                r4n = r4s = np.nan
                                rule4 = None
                                if B is not None and k in vocab.get(B, []):
                                    lab = conf & (catB != "not_in_object")
                                    r4n = int(lab.sum())
                                    r4s = float((catB[lab] == k).mean()) if r4n else np.nan
                                    rule4 = bool(r4s > 0.5) if r4n else False
                                ok = [rule1 if rule1 is not None else False, n_c >= 30, rule3e,
                                      rule4 if rule4 is not None else True]
                                if all(ok):
                                    call = "detected, quantified" if n_c >= 50 else "detected, not quantified"
                                else:
                                    names = ["1", "2", "3e", "4"]
                                    call = "not detected (fails rule " + ", ".join(
                                        n_ for n_, o in zip(names, ok) if not o) + ")"
                                if rule1 is None:
                                    call += "; no floor (no internal control)"
                                if rule4 is None:
                                    call += "; rule 4 skipped (class not in the other classifier's vocabulary or no other)"
                                det_rows.append({**base, "class": k, "n_calls": int(calls.sum()), "n_confirmed": n_c,
                                                 "confirmed_share": pr["estimate"], "kg_lo": pr["kg_lo"],
                                                 "kg_hi": pr["kg_hi"], "wilson_lo": pr["wilson_lo"],
                                                 "wilson_hi": pr["wilson_hi"], "zero_donor_bound": pr["zero_donor_bound"],
                                                 "top_donor_share": pr["top_donor_share"], "suppressed": pr["suppressed"],
                                                 "floor": fl, "rule1": rule1, "rule2_ge30": n_c >= 30,
                                                 "rule2_ge50": n_c >= 50, "rule3e_share_conf_or_hybrid": share_ch,
                                                 "rule3e_auroc": auc, "rule3e": rule3e, "rule4_other": B,
                                                 "rule4_n": r4n, "rule4_share": r4s, "rule4": rule4,
                                                 "k_donors": int((y > 0).sum()), "D_donors": int((m_d > 0).sum()),
                                                 "protocol_level_claim": bool(all(ok) and np.isfinite(fl) and
                                                                              pr["kg_lo"] == pr["kg_lo"] and
                                                                              pr["kg_lo"] > fl and not pr["suppressed"]),
                                                 "call": call})
            print(f"{stdy} {refname} {tname} {qname} done at {time.time() - t0:.0f}s", flush=True)

    for fname, rows in (("reference", ref_rows), ("status_composition", comp_rows), ("status_floor", floor_rows),
                        ("status_detection", det_rows), ("status_flags", flag_rows), ("status_doublet", dbl_rows)):
        pd.DataFrame(rows).to_csv(os.path.join(a.outdir, f"{fname}.tsv"), sep="\t", index=False, float_format="%.6g")
    if a.per_cell_out and "_sub" in per_cell:
        sub = per_cell.pop("_sub")
        pc = pd.DataFrame({"cell_key": df["cell_key"].to_numpy()[sub], "fraction": frac[sub], "donor": donor[sub],
                           "chemistry": chem[sub], "chemistry_family": fam[sub], **per_cell})
        pc.to_csv(a.per_cell_out, sep="\t", index=False)
    summary = {"script": os.path.abspath(__file__), "elapsed_s": round(time.time() - t0, 1),
               "inputs": {"cells": a.cells, "evidence": a.evidence, "f2": f2info, "vocab": a.vocab},
               "panels": panels, "evidence_matched": int(matched.sum()), "n_rows": int(len(df)),
               "class_tables": ("A13 " + a.a13) if a.a13 else "F1 provisional vocab_to_class.tsv",
               "mmc_for_reference": mmc_ref, "min_reference_cells": MIN_REF, "quantile_sets": QUANTILE_SETS,
               "warnings": warnings}
    with open(os.path.join(a.outdir, "status_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    print(f"done in {time.time() - t0:.0f}s", flush=True)
    for w in warnings:
        print("WARNING:", w, flush=True)


if __name__ == "__main__":
    main()
