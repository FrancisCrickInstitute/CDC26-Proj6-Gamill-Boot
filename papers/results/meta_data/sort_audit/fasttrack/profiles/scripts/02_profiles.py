"""F6 step 02: the correlation mapper (spec 7.9, R3 section 6) on pseudobulks from step 01.

Inputs
  --pbdir      work/pb (one folder per study from 01_pseudobulk.py)
  --libraries  per library: sample_id, study, donor, fraction, chemistry, chem_family, region_group
  --classmap   per label value (cus_mmc_subclass): group, broad_class
  --genecat    per gene: ensembl, symbol, chrom_xy, mito, ribo, ieg (from 00d_gene_categories.py)
  --config     config/f6_config.json (thresholds fixed in advance)
  --analysis   name of one analysis in the config
Outputs in --outdir (one folder per analysis): tables listed in the README of this folder.
"""
import argparse
import itertools
import json
import os
import time

import numpy as np
import pandas as pd
import scipy.sparse as sp

import f6_core as fc

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


# --------------------------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------------------------
def load_study(pbdir, study):
    d = f"{pbdir}/{study}"
    genes = pd.read_csv(f"{d}/genes.tsv", sep="\t", keep_default_na=False)
    keys = pd.read_csv(f"{d}/keys.tsv", sep="\t", keep_default_na=False,
                       dtype={"sample_id": str, "group": str})
    keys["excl"] = keys["excl"].astype(str).str.lower() == "true"
    s = sp.load_npz(f"{d}/sum.npz").tocsr()
    n = sp.load_npz(f"{d}/nnz.npz").tocsr()
    return {"genes": genes, "keys": keys, "sum": s, "nnz": n}


def paired_libraries(lib, study, chem_family):
    """Libraries of units (donor x region_group x exact chemistry) that have both fractions."""
    L = lib[(lib.study == study) & (lib.chem_family == chem_family)]
    u = L.groupby(["donor", "region_group", "chemistry"])["fraction"].agg(lambda x: set(x))
    paired = u[u.apply(lambda s: {"neun_sorted", "unsorted"} <= s)].index
    key = pd.MultiIndex.from_frame(L[["donor", "region_group", "chemistry"]])
    return L[key.isin(paired)], len(paired)


def build_source(name, spec, lib, data, classmap, measured_cols, min_bin, exclude_qc):
    st = data[spec["study"]]
    L = lib[(lib.study == spec["study"]) & (lib.fraction == spec["fraction"]) & (lib.chem_family == spec["chem"])]
    n_units = None
    if spec.get("paired"):
        P, n_units = paired_libraries(lib, spec["study"], spec["chem"])
        L = L[L.sample_id.isin(P.sample_id)]
    if spec.get("regions"):
        L = L[L.region_group.isin(spec["regions"])]
    keys = st["keys"]
    sel = keys.sample_id.isin(L.sample_id) & (keys.gbin >= min_bin)
    if exclude_qc:
        sel &= ~keys.excl
    agroup = keys.group.map(classmap)
    sel &= agroup.notna()
    K = keys[sel].copy()
    K["agroup"] = agroup[sel]
    K["donor"] = K.sample_id.map(dict(zip(L.sample_id, L.donor)))
    donors = sorted(K.donor.unique())
    groups = sorted(K.agroup.unique())
    di = {d: i for i, d in enumerate(donors)}
    gi = {g: i for i, g in enumerate(groups)}
    row = K.donor.map(di).values * len(groups) + K.agroup.map(gi).values
    M = sp.csr_matrix((np.ones(len(K)), (row, np.arange(len(K)))), shape=(len(donors) * len(groups), len(K)))
    sub = st["sum"][K.index.values][:, measured_cols]
    counts = np.asarray((M @ sub).todense()).reshape(len(donors), len(groups), len(measured_cols))
    ncells = np.bincount(row, weights=K.n_cells.values, minlength=len(donors) * len(groups)).reshape(len(donors), len(groups))
    rb = int(np.flatnonzero(st["genes"].symbol.values == "RBFOX3")[0])
    nnz_rb = np.asarray((M @ st["nnz"][K.index.values][:, [rb]]).todense()).reshape(len(donors), len(groups))
    src = fc.Source(name, spec["study"], spec["role"], donors, groups, counts, ncells, BROAD)
    src.nnz_rbfox3 = nnz_rb
    src.libraries = sorted(L.sample_id.unique())
    src.n_units = n_units
    src.spec = spec
    return src


# --------------------------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------------------------
def main():
    global BROAD
    ap = argparse.ArgumentParser()
    ap.add_argument("--pbdir", required=True)
    ap.add_argument("--libraries", required=True)
    ap.add_argument("--classmap", required=True)
    ap.add_argument("--genecat", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--analysis", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--cells-dir", default=None, help="default: --pbdir (cells.tsv.gz per study)")
    args = ap.parse_args()
    cfg = json.load(open(args.config))
    an = dict(cfg["analyses"][args.analysis])
    for k in ("sources", "references", "comparisons"):
        if isinstance(an[k], str):
            an[k] = cfg["analyses"][an[k]][k]
    os.makedirs(args.outdir, exist_ok=True)
    rng = np.random.default_rng(cfg["seed"])
    rng_null = np.random.default_rng(cfg["seed"] + 1)  # own stream: leaves the main results' draws unchanged
    T = cfg["T"]
    out = args.outdir

    lib = pd.read_csv(args.libraries, sep="\t", keep_default_na=False, dtype=str)
    cm = pd.read_csv(args.classmap, sep="\t", keep_default_na=False, dtype=str)
    BROAD = {}
    classmap = {}
    for _, r in cm.iterrows():
        if r.broad_class in fc.NEURONAL:
            classmap[r.group] = r.group
            BROAD[r.group] = r.broad_class
        elif r.broad_class and r.broad_class != "outside_vocabulary":
            classmap[r.group] = r.broad_class
            BROAD[r.broad_class] = r.broad_class
    gcat = pd.read_csv(args.genecat, sep="\t", keep_default_na=False)

    studies = sorted({s["study"] for s in an["sources"].values()})
    data = {s: load_study(args.pbdir, s) for s in studies}
    log(f"loaded {studies}")

    # ---------------- genes measured in every study involved ----------------
    sets = [set(data[s]["genes"].ensembl) for s in studies]
    measured = sorted(set.intersection(*sets))
    measured = [g for g in measured if str(g).startswith("ENSG")]
    sym = dict(zip(data[studies[0]]["genes"].ensembl, data[studies[0]]["genes"].symbol))
    gene_tab = pd.DataFrame({"ensembl": measured, "symbol": [sym[g] for g in measured]})
    for s in studies:
        gi = pd.Index(data[s]["genes"].ensembl)
        data[s]["cols"] = gi.get_indexer(measured)
        assert (data[s]["cols"] >= 0).all()
    log(f"{len(measured)} genes measured in all of {studies}")

    sources = {}
    for name, spec in an["sources"].items():
        sources[name] = build_source(name, spec, lib, data, classmap, data[spec["study"]]["cols"],
                                     an.get("min_gene_bin", cfg["min_gene_bin"]), cfg["exclude_qc_label"])
        s = sources[name]
        log(f"source {name}: {len(s.donors)} donors, {len(s.libraries)} libraries, units={s.n_units}, "
            f"{int(s.ncells.sum())} cells, groups={len(s.groups)}")
    refs = [sources[r] for r in an["references"]]

    # ---------------- detection floors and exclusions (unsorted references only) -------------
    neur_cpm, class_cpm, class_names = [], [], []
    for r in refs:
        c, n, nd = r.profile()
        neu = [i for i, g in enumerate(r.groups) if BROAD.get(g) in fc.NEURONAL]
        neur_cpm.append(fc.cpm(c[neu].sum(axis=0)))
        nn = [i for i, g in enumerate(r.groups) if BROAD.get(g) not in fc.NEURONAL and n[i] >= cfg["nonneuronal_min_cells"]]
        class_cpm.append(fc.cpm(c[nn]) if nn else np.zeros((0, len(measured))))
        class_names.append([r.groups[i] for i in nn])
    neur_cpm = np.array(neur_cpm)
    # one row per study (a study with two reference sources would be counted once)
    ref_studies = [r.study for r in refs]
    assert len(set(ref_studies)) == len(ref_studies), "one reference source per study"
    d1, d2 = fc.detection_floor(neur_cpm, cfg["d1_cpm"], cfg["d2_fold"], cfg["d2_ref_min_cpm"])
    nnm, which = fc.nonneuronal_markers(class_cpm, neur_cpm, cfg["nonneuronal_fold"], cfg["nonneuronal_min_cpm"])
    need = int(np.ceil(cfg["nonneuronal_min_frac_studies"] * len(refs)))
    nonneu = nnm.sum(axis=0) >= max(1, need)
    gc = gcat.set_index("ensembl").reindex(measured)
    is_mito = gc["mito"].fillna(False).astype(bool).values | gene_tab.symbol.str.startswith("MT-").values
    is_ribo = gc["ribo"].fillna(False).astype(bool).values
    is_sex = gc["chrom_xy"].fillna(False).astype(bool).values
    is_ieg = gc["ieg"].fillna(False).astype(bool).values
    is_gate = (gene_tab.symbol == "RBFOX3").values
    floor_ok = d1.all(axis=0) & d2.all(axis=0)
    excluded_cat = is_mito | is_ribo | is_sex | is_gate | nonneu
    U = np.flatnonzero(floor_ok & ~excluded_cat)
    U0 = np.flatnonzero(floor_ok)
    log(f"universe U = {len(U)} genes; U0 (floors only) = {len(U0)}")

    gtab = gene_tab.copy()
    for i, r in enumerate(refs):
        gtab[f"neuron_cpm_{r.study}"] = neur_cpm[i]
        gtab[f"d1_pass_{r.study}"] = d1[i]
        gtab[f"d2_pass_{r.study}"] = d2[i]
        gtab[f"nonneuronal_marker_{r.study}"] = nnm[i]
        gtab[f"nonneuronal_class_{r.study}"] = [class_names[i][w] if nnm[i][j] and w >= 0 else ""
                                                for j, w in enumerate(which[i])]
    gtab["mito"], gtab["ribo"], gtab["sex_linked"], gtab["gate_marker"] = is_mito, is_ribo, is_sex, is_gate
    gtab["ieg_stress"], gtab["nonneuronal_marker"] = is_ieg, nonneu
    gtab["in_U"] = np.isin(np.arange(len(measured)), U)
    gtab["in_U0"] = np.isin(np.arange(len(measured)), U0)
    reasons = []
    for j in range(len(measured)):
        rr = [f"D1:{refs[i].study}" for i in range(len(refs)) if not d1[i, j]]
        rr += [f"D2:{refs[i].study}" for i in range(len(refs)) if not d2[i, j]]
        for flag, lab in ((is_mito, "mito"), (is_ribo, "ribosomal"), (is_sex, "sex_linked"),
                          (is_gate, "gate_marker"), (nonneu, "nonneuronal_marker")):
            if flag[j]:
                rr.append(lab)
        reasons.append(";".join(rr))
    gtab["drop_reasons"] = reasons
    gtab.to_csv(f"{out}/genes_universe.tsv.gz", sep="\t", index=False, compression="gzip")
    dropped = gtab[~gtab.in_U][["ensembl", "symbol", "drop_reasons"] +
                               [c for c in gtab.columns if c.startswith("neuron_cpm_")]]
    dropped.to_csv(f"{out}/genes_dropped.tsv", sep="\t", index=False)
    floor_summary = []
    for i, r in enumerate(refs):
        floor_summary.append({"study": r.study, "source": r.name, "fail_D1": int((~d1[i]).sum()),
                              "fail_D2": int((~d2[i]).sum()), "fail_D2_only_here": int(((~d2[i]) & d2[np.arange(len(refs)) != i].all(axis=0)).sum()),
                              "nonneuronal_marker_here": int(nnm[i].sum())})
    floor_summary.append({"study": "ALL", "source": "", "fail_D1": int((~d1.all(axis=0)).sum()),
                          "fail_D2": int((~d2.all(axis=0)).sum()), "fail_D2_only_here": 0,
                          "nonneuronal_marker_here": int(nonneu.sum())})
    pd.DataFrame(floor_summary).to_csv(f"{out}/gene_floor_summary.tsv", sep="\t", index=False)

    # Restrict every source to U (profiles for similarity) and U0 (genes that differ).
    for s in sources.values():
        s.cU = s.counts[:, :, U]
        s.cU0 = s.counts[:, :, U0]

    # ---------------- per-source profile inventory -----------------
    inv = []
    for s in sources.values():
        c, n, nd = s.profile()
        tot = c[:, U].sum(axis=1)
        ok = fc.assessable(c[:, U], n, nd, T, cfg["min_cells_profile"], cfg["min_donors_profile"])
        s.ok = {g: bool(ok[i]) for i, g in enumerate(s.groups)}
        for i, g in enumerate(s.groups):
            why = []
            if n[i] < cfg["min_cells_profile"]:
                why.append(f"cells<{cfg['min_cells_profile']}")
            if nd[i] < cfg["min_donors_profile"]:
                why.append(f"donors<{cfg['min_donors_profile']}")
            if tot[i] < T:
                why.append(f"counts<{T}")
            nd10 = int((s.ncells[:, i] >= cfg["min_cells_donor"]).sum())
            inv.append({"source": s.name, "study": s.study, "role": s.role, "group": g, "broad": BROAD.get(g),
                        "n_cells": int(n[i]), "n_donors_any": int(nd[i]), "n_donors_ge10": nd10,
                        "counts_in_U": int(tot[i]), "assessable": bool(ok[i]), "why_not": ";".join(why)})
    pd.DataFrame(inv).to_csv(f"{out}/profile_inventory.tsv", sep="\t", index=False)
    srcinfo = [{"source": s.name, "study": s.study, "role": s.role, "n_donors": len(s.donors),
                "n_libraries": len(s.libraries), "n_paired_units": s.n_units, "n_cells": int(s.ncells.sum()),
                "spec": json.dumps(s.spec)} for s in sources.values()]
    pd.DataFrame(srcinfo).to_csv(f"{out}/sources.tsv", sep="\t", index=False)

    def assessable_profiles(s, donor_mask=None, cols="U"):
        cc = s.cU if cols == "U" else s.cU0
        if donor_mask is None:
            donor_mask = np.ones(len(s.donors), dtype=bool)
        c = cc[donor_mask].sum(axis=0)
        n = s.ncells[donor_mask].sum(axis=0)
        nd = (s.ncells[donor_mask] > 0).sum(axis=0)
        ok = fc.assessable(c if cols == "U" else cc[donor_mask].sum(axis=0), n, nd, T,
                           cfg["min_cells_profile"], cfg["min_donors_profile"]) if cols == "U" else None
        return c, n, nd, ok

    # ---------------- discriminating genes: unsorted references only, studies involved left out
    gene_sets = {}
    marker_tables = []

    def gene_set_excluding(excl_studies):
        key = tuple(sorted(set(excl_studies)))
        if key in gene_sets:
            return gene_sets[key]
        selection = []
        for r in refs:
            if r.study in key:
                continue
            c, n, nd, ok = assessable_profiles(r)
            gs = [g for i, g in enumerate(r.groups) if ok[i]]
            idx = [r.groups.index(g) for g in gs]
            neur = [g for g in gs if BROAD.get(g) in fc.NEURONAL]
            selection.append((c[idx], gs, neur))
        cols, tab = fc.select_markers(selection, T, cfg["markers_per_group"], cfg["marker_min_lfc"])
        tab["excluded_studies"] = ",".join(key)
        tab["selection_studies"] = ",".join(r.study for r in refs if r.study not in key)
        tab["symbol"] = gene_tab.symbol.values[U][tab.gene_col.values] if len(tab) else []
        marker_tables.append(tab)
        gene_sets[key] = cols
        log(f"gene set excluding {key}: {len(cols)} genes from {len(selection)} studies")
        return cols

    # ---------------- one similarity computation -----------------
    def compare(A, B, cols, maskA=None, maskB=None, reps=None, deterministic=False, centred=True,
                method="spearman", centre_on=None):
        cA, nA, ndA, okA = assessable_profiles(A, maskA)
        cB, nB, ndB, okB = assessable_profiles(B, maskB)
        gA = [g for i, g in enumerate(A.groups) if okA[i]]
        gB = [g for i, g in enumerate(B.groups) if okB[i]]
        if centre_on is None:
            centre_on = [g for g in gA if g in gB and BROAD.get(g) in fc.NEURONAL]
        if not centre_on or not gA or not gB:
            return None
        iA = [A.groups.index(g) for g in gA]
        iB = [B.groups.index(g) for g in gB]
        R, Rsd = fc.similarity(cA[iA], gA, cB[iB], gB, cols, T, centre_on, rng,
                               reps or cfg["reps"], method=method, centred=centred, deterministic=deterministic)
        return {"R": R, "Rsd": Rsd, "gA": gA, "gB": gB, "centre_on": centre_on}

    long_rows = []

    def record(tag, A, B, res, variant):
        if res is None:
            return
        for i, ga in enumerate(res["gA"]):
            for j, gb in enumerate(res["gB"]):
                long_rows.append({"analysis": args.analysis, "tag": tag, "variant": variant, "A": A.name, "B": B.name,
                                  "group_A": ga, "group_B": gb, "same": ga == gb, "rho": res["R"][i, j],
                                  "rho_sd_thinning": res["Rsd"][i, j],
                                  "neuronal_A": BROAD.get(ga) in fc.NEURONAL, "neuronal_B": BROAD.get(gb) in fc.NEURONAL})

    # ---------------- baselines among unsorted references -----------------
    log("baselines: pairs of unsorted references")
    pair_res = {}
    for A, B in itertools.combinations(refs, 2):
        cols = gene_set_excluding([A.study, B.study])
        for variant, kw in (("centred", {}), ("uncentred", {"centred": False}),
                            ("centred_pearson", {"method": "pearson"})):
            res = compare(A, B, cols, **kw)
            pair_res[(A.name, B.name, variant)] = res
            record("baseline_pair", A, B, res, variant)
        res = compare(A, B, np.arange(len(U)), reps=max(3, cfg["reps"] // 4))
        pair_res[(A.name, B.name, "centred_allgenes")] = res
        record("baseline_pair", A, B, res, "centred_allgenes")

    # Centring check: margin of the same subtype over its nearest different neuronal subtype
    def margins(variant):
        rows = []
        for (a, b, v), res in pair_res.items():
            if v != variant or res is None:
                continue
            R, gA, gB = res["R"], res["gA"], res["gB"]
            for Rm, g1, g2, n1, n2 in ((R, gA, gB, a, b), (R.T, gB, gA, b, a)):
                for i, g in enumerate(g1):
                    if BROAD.get(g) not in fc.NEURONAL or g not in g2:
                        continue
                    others = [j for j, h in enumerate(g2) if h != g and BROAD.get(h) in fc.NEURONAL]
                    if not others:
                        continue
                    same = Rm[i, g2.index(g)]
                    nearest = Rm[i, others].max()
                    rows.append({"variant": variant, "from": n1, "to": n2, "group": g, "rho_same": same,
                                 "rho_nearest_other": nearest, "margin": same - nearest,
                                 "best_is_same": same > nearest,
                                 "median_other": float(np.median(Rm[i, others]))})
        return pd.DataFrame(rows)

    mc = margins("centred")
    mu = margins("uncentred")
    mp = margins("centred_pearson")
    ma = margins("centred_allgenes")
    mall = pd.concat([mc, mu, mp, ma])
    mall.to_csv(f"{out}/baseline_margins.tsv", sep="\t", index=False)
    check = {}
    for v, m in (("centred", mc), ("uncentred", mu), ("centred_pearson", mp), ("centred_allgenes", ma)):
        if len(m):
            check[v] = {"n": int(len(m)), "median_margin": float(m.margin.median()),
                        "mean_margin": float(m.margin.mean()), "frac_best_is_same": float(m.best_is_same.mean()),
                        "median_rho_same": float(m.rho_same.median()), "median_rho_nearest_other": float(m.rho_nearest_other.median()),
                        "median_rho_other": float(m.median_other.median())}
    keep_centring = check.get("centred", {}).get("median_margin", -9) > check.get("uncentred", {}).get("median_margin", -9)
    check["decision"] = {"rule": "keep centring if the median margin (same subtype minus nearest different neuronal subtype, between unsorted studies) is larger with centring",
                         "keep_centring": bool(keep_centring)}
    if args.analysis != "main" and os.path.exists(f"{os.path.dirname(out)}/main/centring_check.json"):
        prim = json.load(open(f"{os.path.dirname(out)}/main/centring_check.json"))
        check["decision"]["taken_from_main"] = prim["decision"]["keep_centring"]
        keep_centring = prim["decision"]["keep_centring"]
    json.dump(check, open(f"{out}/centring_check.json", "w"), indent=1)
    log(f"centring check: {json.dumps(check)}")
    PV = "centred" if keep_centring else "uncentred"
    pkw = {} if keep_centring else {"centred": False}

    # Normal range and floor per subtype from the primary variant
    m_prim = mc if keep_centring else mu
    normal = m_prim.groupby("group").agg(normal_n=("rho_same", "size"), normal_min=("rho_same", "min"),
                                         normal_median=("rho_same", "median"), normal_max=("rho_same", "max"),
                                         floor_nearest=("rho_nearest_other", "median"),
                                         floor_median_other=("median_other", "median"))
    # each unordered pair appears twice (both directions) with the same rho_same: count pairs once
    normal["normal_n"] = normal["normal_n"] // 2
    normal_vals = {g: sorted(set(np.round(v, 10))) for g, v in m_prim.groupby("group").rho_same}

    # Ceilings: two random halves of each source's donors
    log("ceilings")
    ceil_rows = []
    for s in sources.values():
        D = len(s.donors)
        if D < 2 * cfg["min_donors_profile"]:
            continue
        cols = gene_set_excluding([s.study])
        for sp_i in range(cfg["ceiling_splits"]):
            perm = rng.permutation(D)
            m1 = np.zeros(D, dtype=bool)
            m1[perm[: D // 2]] = True
            res = compare(s, s, cols, maskA=m1, maskB=~m1, reps=cfg["ceiling_reps"], **pkw)
            if res is None:
                continue
            for i, g in enumerate(res["gA"]):
                if g in res["gB"]:
                    ceil_rows.append({"source": s.name, "study": s.study, "role": s.role, "split": sp_i, "group": g,
                                      "rho": res["R"][i, res["gB"].index(g)]})
    ceil = pd.DataFrame(ceil_rows)
    ceil.to_csv(f"{out}/ceiling_splits.tsv", sep="\t", index=False)
    ceil_s = ceil.groupby(["source", "group"]).agg(ceiling=("rho", "mean"), ceiling_sd=("rho", "std"),
                                                   n_splits=("rho", "size")).reset_index()
    ceil_s.to_csv(f"{out}/ceilings.tsv", sep="\t", index=False)
    cdict = {(r.source, r.group): r.ceiling for r in ceil_s.itertuples()}

    # ---------------- the comparisons -----------------
    match_rows, donor_rows, differ_rows, jk_rows, flagnull_rows, catshift_rows = [], [], [], [], [], []
    for comp in an["comparisons"]:
        A, B = sources[comp["A"]], sources[comp["B"]]
        excl = [A.study, B.study]
        cols = gene_set_excluding(excl)
        log(f"comparison {comp['name']}: {A.name} vs {B.name}, {len(cols)} genes")
        variants = {PV: compare(A, B, cols, **pkw)}
        other = "uncentred" if keep_centring else "centred"
        variants[other] = compare(A, B, cols, centred=not keep_centring)
        variants["centred_pearson"] = compare(A, B, cols, method="pearson")
        variants["centred_allgenes"] = compare(A, B, np.arange(len(U)), reps=max(3, cfg["reps"] // 4))
        for v, res in variants.items():
            record(comp["name"], A, B, res, v)
        res = variants[PV]
        if res is None:
            log("  nothing comparable")
            continue
        bm = fc.best_matches(res["R"], res["gA"], res["gB"])
        bm_rev = fc.best_matches(res["R"].T, res["gB"], res["gA"]).set_index("group")
        bm_pear = fc.best_matches(variants["centred_pearson"]["R"], variants["centred_pearson"]["gA"],
                                  variants["centred_pearson"]["gB"]).set_index("group")
        bm_oth = fc.best_matches(variants[other]["R"], variants[other]["gA"], variants[other]["gB"]).set_index("group")

        # jackknife over donors (deterministic profiles; see REPORT for why)
        groups_same = [g for g in res["gA"] if g in res["gB"]]
        centre_on = res["centre_on"]
        full = compare(A, B, cols, deterministic=True, centre_on=centre_on, **pkw)

        def theta_of(r):
            return {g: r["R"][r["gA"].index(g), r["gB"].index(g)] if (r is not None and g in r["gA"] and g in r["gB"]) else np.nan
                    for g in groups_same}

        def dels(src, other_src, paired, side):
            vals = []
            for d in src.donors:
                mA = np.array([x != d for x in A.donors]) if (side == "A" or paired) else None
                mB = np.array([x != d for x in B.donors]) if (side == "B" or paired) else None
                cA, nA, ndA, _ = assessable_profiles(A, mA)
                cB, nB, ndB, _ = assessable_profiles(B, mB)
                iA = [A.groups.index(g) for g in full["gA"]]
                iB = [B.groups.index(g) for g in full["gB"]]
                R, _ = fc.similarity(cA[iA], full["gA"], cB[iB], full["gB"], cols, T, centre_on, rng, 1,
                                     centred=keep_centring, deterministic=True)
                vals.append(theta_of({"R": R, "gA": full["gA"], "gB": full["gB"]}))
            return pd.DataFrame(vals)

        th_full = theta_of(full)
        if comp["paired"]:
            assert set(A.donors) == set(B.donors), "paired sources must share donors"
            dA = dels(A, B, True, "A")
            dB = None
        else:
            dA = dels(A, B, False, "A")
            dB = dels(B, A, False, "B")

        # baselines for interpretation
        for _, r in bm.iterrows():
            g = r.group
            row = {"analysis": args.analysis, "comparison": comp["name"], "tier": comp["tier"], "A": A.name, "B": B.name,
                   "group": g, "broad": BROAD.get(g), "variant": PV, "n_genes": len(cols),
                   "best_match": r.best_match, "rho_best": r.rho_best, "second_match": r.second_match,
                   "gap_to_second": r.gap_to_second, "mutual": bool(r.mutual),
                   "reverse_best_of_same": bm_rev.loc[g, "best_match"] if g in bm_rev.index else "",
                   "rho_same": r.rho_same,
                   "best_match_pearson": bm_pear.loc[g, "best_match"] if g in bm_pear.index else "",
                   f"best_match_{other}": bm_oth.loc[g, "best_match"] if g in bm_oth.index else "",
                   "rho_same_pearson": variants["centred_pearson"]["R"][variants["centred_pearson"]["gA"].index(g), variants["centred_pearson"]["gB"].index(g)] if (g in variants["centred_pearson"]["gA"] and g in variants["centred_pearson"]["gB"]) else np.nan,
                   "rho_same_allgenes": variants["centred_allgenes"]["R"][variants["centred_allgenes"]["gA"].index(g), variants["centred_allgenes"]["gB"].index(g)] if (variants["centred_allgenes"] is not None and g in variants["centred_allgenes"]["gA"] and g in variants["centred_allgenes"]["gB"]) else np.nan}
            if g in groups_same:
                tf = th_full[g]
                jA = fc.jackknife_one(tf, dA[g].values)
                if dB is None:
                    var, df = jA["var"], jA["D"] - 1
                    lo_loo, hi_loo, pm = jA["loo_min"], jA["loo_max"], jA["pseudo_mean"]
                else:
                    jB = fc.jackknife_one(tf, dB[g].values)
                    var, df = jA["var"] + jB["var"], min(jA["D"], jB["D"]) - 1
                    lo_loo, hi_loo = min(jA["loo_min"], jB["loo_min"]), max(jA["loo_max"], jB["loo_max"])
                    pm = tf + (jA["pseudo_mean"] - tf) + (jB["pseudo_mean"] - tf)
                se, lo, hi = fc.jk_interval(r.rho_same, var, df)
                row.update({"rho_same_deterministic": tf, "jk_se": se, "ci_low": lo, "ci_high": hi, "jk_df": df,
                            "jk_pseudo_mean_deterministic": pm,
                            "loo_min_deterministic": lo_loo, "loo_max_deterministic": hi_loo,
                            # leave-one-donor-out range moved onto the thinned scale of rho_same
                            "loo_min": r.rho_same + (lo_loo - tf), "loo_max": r.rho_same + (hi_loo - tf),
                            "n_donors_A": len(A.donors), "n_donors_B": len(B.donors)})
            if g in normal.index:
                nr = normal.loc[g]
                row.update({"normal_n_pairs": int(nr.normal_n), "normal_min": nr.normal_min,
                            "normal_median": nr.normal_median, "normal_max": nr.normal_max,
                            "floor_nearest_other": nr.floor_nearest, "floor_median_other": nr.floor_median_other})
                vals = normal_vals.get(g, [])
                row["percentile_in_normal"] = float(np.mean([v <= r.rho_same for v in vals])) if vals else np.nan
            ca, cb = cdict.get((A.name, g)), cdict.get((B.name, g))
            row["ceiling_A"], row["ceiling_B"] = ca, cb
            cs = [x for x in (ca, cb) if x is not None and np.isfinite(x)]
            row["ceiling"] = float(np.mean(cs)) if cs else np.nan
            # ceiling of the unsorted references (study halves), median over references
            refc = [cdict.get((rr.name, g)) for rr in refs if cdict.get((rr.name, g)) is not None]
            row["ceiling_refs_median"] = float(np.median(refc)) if refc else np.nan
            fl, ce = row.get("floor_nearest_other", np.nan), row["ceiling"]
            row["position_floor_to_ceiling"] = (r.rho_same - fl) / (ce - fl) if (np.isfinite(fl) and np.isfinite(ce) and ce > fl) else np.nan
            # verdict
            if BROAD.get(g) not in fc.NEURONAL:
                verdict = "not a neuronal subtype (context only)"
            elif g not in res["gB"]:
                verdict = "not assessable on side B"
            elif r.best_match != g or not r.mutual:
                verdict = "does not match"
            elif not np.isfinite(row.get("normal_min", np.nan)):
                verdict = "matches (no unsorted range to compare)"
            else:
                hi = row.get("ci_high", np.nan)
                below = bool(np.isfinite(hi) and hi < row["normal_min"])
                verdict = "matches with a shift" if below else "matches"
            row["verdict"] = verdict
            nm = row.get("normal_min", np.nan)
            row["point_below_normal_range"] = bool(np.isfinite(nm) and r.rho_same < nm)
            hi = row.get("ci_high", np.nan)
            row["interval_below_normal_range"] = bool(np.isfinite(hi) and np.isfinite(nm) and hi < nm)
            match_rows.append(row)
        # groups of B with no counterpart in A
        for g in res["gB"]:
            if g not in res["gA"] and BROAD.get(g) in fc.NEURONAL:
                match_rows.append({"analysis": args.analysis, "comparison": comp["name"], "tier": comp["tier"], "A": A.name,
                                   "B": B.name, "group": g, "broad": BROAD.get(g), "variant": PV,
                                   "verdict": "not assessable on side A", "best_match": "",
                                   "reverse_best_of_same": bm_rev.loc[g, "best_match"]})

        # donor-level values (step 7)
        TD = cfg["T_donor"]
        for side, S, O in (("A", A, B), ("B", B, A)):
            cS, _, _, okS = assessable_profiles(S)
            cO, _, _, okO = assessable_profiles(O)
            gS = [g for i, g in enumerate(S.groups) if okS[i]]
            gO = [g for i, g in enumerate(O.groups) if okO[i]]
            cen = [g for g in centre_on if g in gS and g in gO]
            iS = [S.groups.index(g) for g in gS]
            iO = [O.groups.index(g) for g in gO]
            if not cen:
                continue
            # per replicate: the other side's profiles and this side's centring vector, at depth TD
            rep_o, rep_cv = [], []
            for _ in range(cfg["donor_reps"]):
                xs = fc.logx(fc.thin(cS[iS], TD, rng, cols))
                xo = fc.logx(fc.thin(cO[iO], TD, rng, cols))
                cv = xs[[gS.index(h) for h in cen]].mean(axis=0)
                if keep_centring:
                    xo = fc.centre(xo, gO, cen)
                rep_o.append(xo)
                rep_cv.append(cv)
            for di, d in enumerate(S.donors):
                for g in groups_same:
                    if g not in gO:
                        continue
                    k = S.groups.index(g)
                    if S.ncells[di, k] < cfg["min_cells_donor"]:
                        continue
                    dc = S.cU[di, k][None, :]
                    if dc.sum() < TD:
                        continue
                    vals = []
                    for rI in range(cfg["donor_reps"]):
                        xd = fc.logx(fc.thin(dc, TD, rng, cols))[0]
                        if keep_centring:
                            xd = xd - rep_cv[rI]
                        vals.append(fc.corr_matrix(xd[None, :], rep_o[rI][[gO.index(g)]])[0, 0])
                    donor_rows.append({"comparison": comp["name"], "side": side, "source": S.name, "donor": d,
                                       "group": g, "n_cells": int(S.ncells[di, k]), "rho_vs_other_side": float(np.mean(vals))})

        # genes that differ (step 8), over U0 with deterministic scaling to T
        cA0 = A.cU0.sum(axis=0)
        cB0 = B.cU0.sum(axis=0)
        for g in groups_same:
            if BROAD.get(g) not in fc.NEURONAL:
                continue
            a = fc.logx(fc.scale(cA0[[A.groups.index(g)]], T))[0]
            b = fc.logx(fc.scale(cB0[[B.groups.index(g)]], T))[0]
            lfc = a - b
            rng_vals = []
            for P, Q in itertools.combinations(refs, 2):
                if P.ok.get(g) and Q.ok.get(g):
                    p = fc.logx(fc.scale(P.cU0.sum(axis=0)[[P.groups.index(g)]], T))[0]
                    q = fc.logx(fc.scale(Q.cU0.sum(axis=0)[[Q.groups.index(g)]], T))[0]
                    rng_vals.append(np.abs(p - q))
            if not rng_vals:
                continue
            rmax = np.max(np.array(rng_vals), axis=0)
            flag = (np.abs(lfc) >= cfg["differ_min_abs_lfc"]) & (np.abs(lfc) > rmax)
            # [added after the first real run] the same flag rule between two random halves of one side's
            # donors: how many genes the rule flags when no sort and no study separates the two profiles
            nf = {"comparison": comp["name"], "group": g, "n_flagged_A_vs_B": int(flag.sum())}
            for side, S in (("A", A), ("B", B)):
                k = S.groups.index(g)
                D = len(S.donors)
                vals = []
                for _ in range(5):
                    perm = rng_null.permutation(D)
                    h1 = np.zeros(D, dtype=bool)
                    h1[perm[: D // 2]] = True
                    x1 = fc.logx(fc.scale(S.cU0[h1].sum(axis=0)[[k]], T))[0]
                    x2 = fc.logx(fc.scale(S.cU0[~h1].sum(axis=0)[[k]], T))[0]
                    lh = x1 - x2
                    vals.append(int(((np.abs(lh) >= cfg["differ_min_abs_lfc"]) & (np.abs(lh) > rmax)).sum()))
                nf[f"n_flagged_halves_{side}_median"] = float(np.median(vals))
                nf[f"n_cells_{side}"] = int(S.ncells[:, k].sum())
            flagnull_rows.append(nf)
            # [added after the first real run] for a sorted side compared with another study: the same
            # difference between the sorted study's own unsorted fraction and that study
            sib = next((r for r in refs if r.study == A.study and r.name != B.name), None) \
                if (A.role == "sorted" and B.study != A.study) else None
            lfc_sib = None
            if sib is not None and sib.ok.get(g):
                s0 = fc.logx(fc.scale(sib.cU0.sum(axis=0)[[sib.groups.index(g)]], T))[0]
                lfc_sib = s0 - b
            # neuronal ambient: genes far higher in pooled neurons than in this subtype (unsorted refs)
            amb = []
            for P in refs:
                if not P.ok.get(g):
                    continue
                cP = P.cU0.sum(axis=0)
                neu = [i for i, h in enumerate(P.groups) if BROAD.get(h) in fc.NEURONAL]
                pooled = fc.cpm(cP[neu].sum(axis=0))
                sub = fc.cpm(cP[P.groups.index(g)])
                amb.append(pooled >= cfg["neuronal_ambient_fold"] * np.maximum(sub, 1))
            amb = np.median(np.array(amb), axis=0) >= 0.5 if amb else np.zeros(len(U0), dtype=bool)
            # [added after the first real run] shift of whole gene categories, every gene of U0 counted
            # (expressed at >= 10 CPM on either side), flagged or not
            expressed = np.maximum(a, b) >= np.log2(10 * T / 1e6 + 1)
            catmask = {"glial_marker(non_neuronal)": nonneu[U0], "neuronal_ambient(other-neuron marker)": amb,
                       "mito_or_ribo": (is_mito | is_ribo)[U0], "sex_linked": is_sex[U0],
                       "stress_or_immediate_early": is_ieg[U0], "gate_marker(RBFOX3)": is_gate[U0],
                       "all_other_genes": ~(nonneu | is_mito | is_ribo | is_sex | is_ieg | is_gate)[U0] & ~amb}
            for cname, cm_ in catmask.items():
                sel = cm_ & expressed
                if sel.sum() == 0:
                    continue
                catshift_rows.append({"comparison": comp["name"], "group": g, "category": cname, "n_genes": int(sel.sum()),
                                      "median_log2fc_A_vs_B": float(np.median(lfc[sel])),
                                      "mean_log2fc_A_vs_B": float(np.mean(lfc[sel])),
                                      "median_log2fc_unsorted_sibling_vs_B": float(np.median(lfc_sib[sel])) if lfc_sib is not None else np.nan})
            # donor sign consistency for paired comparisons
            cons = None
            if comp["paired"]:
                ka, kb = A.groups.index(g), B.groups.index(g)
                signs = []
                for d in A.donors:
                    ia, ib = A.donors.index(d), B.donors.index(d)
                    if A.ncells[ia, ka] >= cfg["min_cells_donor"] and B.ncells[ib, kb] >= cfg["min_cells_donor"]:
                        da = fc.logx(fc.scale(A.cU0[ia, [ka]], cfg["T_donor"]))[0]
                        db = fc.logx(fc.scale(B.cU0[ib, [kb]], cfg["T_donor"]))[0]
                        signs.append(np.sign(da - db) == np.sign(lfc))
                cons = (np.mean(signs, axis=0), len(signs)) if signs else None
            for j in np.flatnonzero(flag):
                gj = U0[j]
                cats = []
                if is_gate[gj]:
                    cats.append("gate_marker")
                shared = bool(lfc_sib is not None and np.sign(lfc_sib[j]) == np.sign(lfc[j])
                              and abs(lfc_sib[j]) >= cfg["differ_min_abs_lfc"])
                if shared:
                    cats.append(f"study_difference(also {sib.name} vs B)")
                if is_sex[gj]:
                    cats.append("sex_linked")
                if is_mito[gj] or is_ribo[gj]:
                    cats.append("non_nuclear_ambient(mito/ribo)")
                if nonneu[gj]:
                    cats.append("non_neuronal_ambient(glial marker)")
                if amb[j]:
                    cats.append("neuronal_ambient(other-neuron marker)")
                if is_ieg[gj]:
                    cats.append("stress_or_immediate_early")
                if not cats:
                    cats.append("other")
                differ_rows.append({"comparison": comp["name"], "A": A.name, "B": B.name, "group": g,
                                    "ensembl": measured[gj], "symbol": gene_tab.symbol.values[gj],
                                    "log2fc_A_vs_B": float(lfc[j]), "max_abs_log2fc_between_unsorted": float(rmax[j]),
                                    "n_unsorted_pairs": len(rng_vals), "expr_A_log2": float(a[j]), "expr_B_log2": float(b[j]),
                                    "direction": "higher_in_A" if lfc[j] > 0 else "lower_in_A",
                                    "categories": ";".join(cats), "primary_category": cats[0],
                                    "in_similarity_universe": bool(gj in set(U)),
                                    "donor_sign_agreement": float(cons[0][j]) if cons else np.nan,
                                    "n_paired_donors": cons[1] if cons else np.nan,
                                    "log2fc_unsorted_sibling_vs_B": float(lfc_sib[j]) if lfc_sib is not None else np.nan,
                                    "raw_counts_A": int(A.cU0[:, A.groups.index(g), j].sum()),
                                    "raw_counts_B": int(B.cU0[:, B.groups.index(g), j].sum())})

    pd.DataFrame(long_rows).to_csv(f"{out}/similarity_long.tsv.gz", sep="\t", index=False, compression="gzip")
    pd.DataFrame(match_rows).to_csv(f"{out}/matches.tsv", sep="\t", index=False)
    pd.DataFrame(donor_rows).to_csv(f"{out}/donor_level.tsv", sep="\t", index=False)
    dif = pd.DataFrame(differ_rows)
    dif.to_csv(f"{out}/genes_differ.tsv", sep="\t", index=False)
    pd.DataFrame(flagnull_rows).to_csv(f"{out}/genes_differ_flag_null.tsv", sep="\t", index=False)
    pd.DataFrame(catshift_rows).to_csv(f"{out}/gene_category_shift.tsv", sep="\t", index=False)
    if len(dif):
        summ = dif.groupby(["comparison", "group", "primary_category", "direction"]).size().rename("n_genes").reset_index()
        summ.to_csv(f"{out}/genes_differ_by_cause.tsv", sep="\t", index=False)
    if marker_tables:
        pd.concat(marker_tables).to_csv(f"{out}/gene_sets.tsv", sep="\t", index=False)
    normal.reset_index().to_csv(f"{out}/normal_range.tsv", sep="\t", index=False)

    # ---------------- RBFOX3 by subtype, unsorted material only (for F5) -----------------
    rb_sources = [sources[n] for n in an.get("rbfox3_sources", []) if n in sources]
    if rb_sources:
        rbj = int(np.flatnonzero(gene_tab.symbol.values == "RBFOX3")[0])
        rb_in_U0 = rbj in set(U0)
        cells_dir = args.cells_dir or args.pbdir
        rows = []
        for s in rb_sources:
            assert s.role == "unsorted"
            cells = pd.read_csv(f"{cells_dir}/{s.study}/cells.tsv.gz", sep="\t", keep_default_na=False,
                                usecols=["cell_id", "sample_id", "n_counts", "n_genes", "rbfox3", "group", "excl"],
                                dtype={"sample_id": str, "group": str})
            cells = cells[cells.sample_id.isin(s.libraries)]
            mg = an.get("min_gene_bin", cfg["min_gene_bin"])
            cells = cells[cells.n_genes >= (0, 300, 500)[mg]]
            if cfg["exclude_qc_label"]:
                cells = cells[cells.excl.astype(str).str.lower() != "true"]
            cells["agroup"] = cells.group.map(classmap)
            dd = cfg["rbfox3_detect_depth"]
            deep = cells[cells.n_counts >= dd]
            pdet = 1 - (1 - dd / deep.n_counts.values) ** deep.rbfox3.values
            det_adj = pd.Series(pdet, index=deep.index).groupby(deep.agroup).mean()
            n_deep = deep.groupby("agroup").size()
            c0 = s.counts.sum(axis=0)  # all measured genes
            totU0 = s.cU0.sum(axis=0).sum(axis=1)
            for k, g in enumerate(s.groups):
                if BROAD.get(g) not in fc.NEURONAL:
                    continue
                n = s.ncells[:, k].sum()
                donor_cpm = [s.counts[d, k, rbj] / max(s.cU0[d, k].sum(), 1) * 1e6
                             for d in range(len(s.donors)) if s.ncells[d, k] >= cfg["min_cells_donor"]]
                rows.append({"source": s.name, "study": s.study, "subtype": g, "broad": BROAD.get(g),
                             "n_cells": int(n), "n_donors_ge10": len(donor_cpm),
                             "rbfox3_counts": int(c0[k, rbj]), "cpm_pooled": c0[k, rbj] / max(totU0[k], 1) * 1e6,
                             "cpm_donor_mean": float(np.mean(donor_cpm)) if donor_cpm else np.nan,
                             "cpm_donor_sd": float(np.std(donor_cpm, ddof=1)) if len(donor_cpm) > 1 else np.nan,
                             "detect_raw": s.nnz_rbfox3[:, k].sum() / max(n, 1),
                             f"detect_at_{dd}_counts": float(det_adj.get(g, np.nan)),
                             f"n_cells_ge_{dd}_counts": int(n_deep.get(g, 0)),
                             "assessable": bool(n >= cfg["min_cells_profile"])})
        rbl = pd.DataFrame(rows)
        rbl["log2cpm"] = np.log2(rbl.cpm_pooled + 1)
        rbl["log2cpm_centred"] = rbl.log2cpm - rbl[rbl.assessable].groupby("source").log2cpm.transform("mean").reindex(rbl.index)
        rbl.loc[~rbl.assessable, "log2cpm_centred"] = np.nan
        rbl["rank_within_source"] = rbl.groupby("source").log2cpm_centred.rank(ascending=False)
        rbl["rbfox3_in_floor_universe"] = rb_in_U0
        rbl.to_csv(f"{out}/rbfox3_by_subtype_long.tsv", sep="\t", index=False)
        log("RBFOX3 table written")

    json.dump({"analysis": args.analysis, "config": cfg, "n_measured": len(measured), "n_U": int(len(U)),
               "n_U0": int(len(U0)), "keep_centring": bool(keep_centring), "seconds": round(time.time() - T0, 1)},
              open(f"{out}/run_info.json", "w"), indent=1, default=str)
    log("done")


if __name__ == "__main__":
    main()
