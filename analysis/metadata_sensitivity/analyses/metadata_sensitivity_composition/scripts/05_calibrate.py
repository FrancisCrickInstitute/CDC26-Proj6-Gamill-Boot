"""B3 step 5: effect sizes with donor-bootstrap intervals, and the calibration of every subset against random
subsets of the same size.

Effect: the study-adjusted change in centred log-ratio (CLR of counts + 0.5) per class, AD minus control, from
ordinary least squares with design ~ study + condition (the same point estimate as limma's lmFit in step 4).

Intervals: 95% percentile intervals from B = 1000 bootstrap resamples of units, drawn with replacement within
each study x condition stratum (the donor is the resampled unit; cells are never resampled).

Calibration of a half (the units at one level of a flag): R = 1000 random subsets of the full data's units with
the same number of donors per study x condition as the half ("strat" matching; for the study flag, whose halves
remove or keep a whole study, the same number per condition only, "cond" matching; both are computed for every
half and reported). Statistic per class: |effect(subset) - effect(full)|. Calibration p = (1 + #{random subsets
at least as far from the full-data effect}) / (R + 1). A small p means the half disagrees with the full data more
than a random subset of the same size does. Overall: root-mean-square distance over classes, same p.

Also per flag: assessability (each half >= 3 AD and >= 3 control units) and separability from study (within the
studies where both levels occur, each level holds >= 3 AD and >= 3 control units).

Inputs: work/units.tsv.gz. Outputs: tables/effects.tsv, tables/calibration.tsv, tables/flag_design.tsv
"""
import sys

import numpy as np
import pandas as pd

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
ARGS = sys.argv[1:]
SET = ARGS[ARGS.index("--set") + 1] if "--set" in ARGS else "broad"
POS = [a for i, a in enumerate(ARGS) if not a.startswith("--") and (i == 0 or ARGS[i - 1] != "--set")]
if POS:
    OUT = POS[0]
R = 1000
B = 1000
if "--quick" in ARGS:  # code test only
    R = B = 30
SEED = 20261113
MIN_PER_CONDITION = 3
if SET == "broad":
    CLASS_IDS = ["glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend"]
    PFX = ""
elif SET == "core":  # review correction: six-class log-ratio basis
    CLASS_IDS = ["glut", "gaba", "astro", "oligo", "opc", "micro"]
    PFX = "core_"
else:  # astrocyte states: the CLR effect of "gfap" is half the log-ratio GFAP-high : other astrocytes
    CLASS_IDS = ["gfap", "oastro"]
    PFX = "astro_"


def clr(counts):
    lg = np.log(counts + 0.5)
    return lg - lg.mean(axis=1, keepdims=True)


def design(study, ad):
    levels = sorted(set(study))
    cols = [np.ones(len(study))]
    for s in levels[1:]:
        cols.append((study == s).astype(float))
    cols.append(ad.astype(float))
    return np.column_stack(cols)


def ols_effect(Y, study, ad):
    """Condition coefficient per class; NaN when it is not estimable (aliased with study or one condition)."""
    if ad.sum() < 2 or (~ad).sum() < 2:
        return np.full(Y.shape[1], np.nan)
    X = design(study, ad)
    rank = np.linalg.matrix_rank(X)
    if rank < X.shape[1]:
        # drop study columns that are aliased; if the condition column is aliased the effect is not estimable
        keep = [0]
        for j in range(1, X.shape[1] - 1):
            if np.linalg.matrix_rank(X[:, keep + [j]]) == len(keep) + 1:
                keep.append(j)
        Xk = X[:, keep + [X.shape[1] - 1]]
        if np.linalg.matrix_rank(Xk) < Xk.shape[1]:
            return np.full(Y.shape[1], np.nan)
        X = Xk
    beta = np.linalg.lstsq(X, Y, rcond=None)[0]
    return beta[-1]


def strata_index(study, ad):
    keys = pd.Series(list(zip(study, ad)))
    return {k: np.flatnonzero((keys == k).to_numpy()) for k in set(keys)}


def bootstrap(Y, study, ad, rng):
    st = strata_index(study, ad)
    out = np.empty((B, Y.shape[1]))
    for b in range(B):
        idx = np.concatenate([rng.choice(v, size=len(v), replace=True) for v in st.values()])
        out[b] = ols_effect(Y[idx], study[idx], ad[idx])
    return np.nanpercentile(out, 2.5, axis=0), np.nanpercentile(out, 97.5, axis=0)


def matched_random(Yf, studyf, adf, need, rng, by_study):
    """R random subsets of the full units, matching `need` (counts per stratum)."""
    if by_study:
        pools = strata_index(studyf, adf)
    else:
        pools = {(None, a): np.flatnonzero(adf == a) for a in (True, False)}
    eff = np.empty((R, Yf.shape[1]))
    for r in range(R):
        idx = []
        for k, n in need.items():
            avail = pools.get(k, np.array([], int))
            n = min(n, len(avail))
            if n:
                idx.append(rng.choice(avail, size=n, replace=False))
        idx = np.concatenate(idx)
        eff[r] = ols_effect(Yf[idx], studyf[idx], adf[idx])
    return eff


def arrays(d):
    Y = clr(d[CLASS_IDS].to_numpy(float))
    return Y, d["study"].to_numpy(), (d["condition"] == "AD").to_numpy()


def separability(inter):
    """Within studies holding both levels and both conditions (only these identify the condition x level
    interaction once study is a covariate): units per level x condition."""
    nl = inter.groupby("study")["level"].nunique()
    nc = inter.groupby("study")["condition"].nunique()
    both = nl[(nl > 1) & (nc > 1)]
    w = inter[inter["study"].isin(both.index)]
    levels = sorted(inter["level"].unique())
    counts = {(lv, c): int(((w["level"] == lv) & (w["condition"] == c)).sum()) for lv in levels for c in ("AD", "Control")}
    ok = len(levels) == 2 and all(v >= MIN_PER_CONDITION for v in counts.values())
    return ok, counts, ",".join(sorted(both.index))


def main():
    rng = np.random.default_rng(SEED)
    u = pd.read_csv(f"{OUT}/work/{PFX}units.tsv.gz", sep="\t", keep_default_na=False)
    eff_rows, cal_rows, flag_rows = [], [], []
    for (source, pool, variant), g in u.groupby(["source", "pool", "variant"]):
        full = g[g["analysis"] == "full"].reset_index(drop=True)
        Yf, sf, af = arrays(full)
        bf = ols_effect(Yf, sf, af)
        lo, hi = bootstrap(Yf, sf, af, rng)
        for k, c in enumerate(CLASS_IDS):
            eff_rows.append(dict(source=source, pool=pool, variant=variant, flag="none", level="all", cls=c,
                                 n_ad=int(af.sum()), n_ctrl=int((~af).sum()), effect=bf[k], ci_lo=lo[k], ci_hi=hi[k]))
        halves = g[g["analysis"] == "half"]
        for (flag, level), h in halves.groupby(["flag", "level"]):
            h = h.reset_index(drop=True)
            Yh, sh, ah = arrays(h)
            bh = ols_effect(Yh, sh, ah)
            if np.isnan(bh).all():
                lo = hi = np.full(len(CLASS_IDS), np.nan)
            else:
                lo, hi = bootstrap(Yh, sh, ah, rng)
            for k, c in enumerate(CLASS_IDS):
                eff_rows.append(dict(source=source, pool=pool, variant=variant, flag=flag, level=level, cls=c,
                                     n_ad=int(ah.sum()), n_ctrl=int((~ah).sum()), effect=bh[k], ci_lo=lo[k], ci_hi=hi[k]))
            if np.isnan(bh).all():
                continue
            # the full data a half is compared with: for the sort flag, the data with sorted libraries included
            dist_obs = np.abs(bh - bf)
            for mode in ("strat", "cond"):
                if mode == "strat":
                    need = pd.Series(list(zip(sh, ah))).value_counts().to_dict()
                else:
                    need = {(None, True): int(ah.sum()), (None, False): int((~ah).sum())}
                rand = matched_random(Yf, sf, af, need, rng, by_study=(mode == "strat"))
                dist_r = np.abs(rand - bf)
                ok = ~np.isnan(dist_r).any(axis=1)
                dist_r = dist_r[ok]
                p_cls = (1 + (dist_r >= dist_obs).sum(axis=0)) / (len(dist_r) + 1)
                rms_obs = np.sqrt(np.mean((bh - bf) ** 2))
                rms_r = np.sqrt(np.mean((rand[ok] - bf) ** 2, axis=1))
                p_all = (1 + (rms_r >= rms_obs).sum()) / (len(rms_r) + 1)
                sign_obs = int((np.sign(bh) == np.sign(bf)).sum())
                sign_r = (np.sign(rand[ok]) == np.sign(bf)).sum(axis=1)
                for k, c in enumerate(CLASS_IDS):
                    cal_rows.append(dict(source=source, pool=pool, variant=variant, flag=flag, level=level, cls=c,
                                         matching=mode, n_random=int(ok.sum()), effect_half=bh[k], effect_full=bf[k],
                                         abs_diff=dist_obs[k], random_abs_diff_median=np.median(dist_r[:, k]),
                                         random_abs_diff_q95=np.quantile(dist_r[:, k], 0.95), p_cal=p_cls[k],
                                         same_sign=bool(np.sign(bh[k]) == np.sign(bf[k])),
                                         random_same_sign_share=float((np.sign(rand[ok][:, k]) == np.sign(bf[k])).mean())))
                cal_rows.append(dict(source=source, pool=pool, variant=variant, flag=flag, level=level, cls="ALL_CLASSES",
                                     matching=mode, n_random=int(ok.sum()), effect_half=np.nan, effect_full=np.nan,
                                     abs_diff=rms_obs, random_abs_diff_median=np.median(rms_r),
                                     random_abs_diff_q95=np.quantile(rms_r, 0.95), p_cal=p_all,
                                     same_sign=sign_obs, random_same_sign_share=float(np.mean(sign_r)) / len(CLASS_IDS)))
        # flag design: assessable and separable
        for flag, i in g[g["analysis"] == "inter"].groupby("flag"):
            hv = halves[halves["flag"] == flag].groupby(["level", "condition"]).size().unstack(fill_value=0)
            for c in ("AD", "Control"):
                if c not in hv.columns:
                    hv[c] = 0
            assess = len(hv) == 2 and bool((hv[["AD", "Control"]] >= MIN_PER_CONDITION).all().all())
            if flag.startswith("study:"):
                st = flag.split(":")[1]
                only = halves[(halves["flag"] == flag) & (halves["level"] == "only")]
                assess = bool((only["condition"] == "AD").sum() >= MIN_PER_CONDITION and
                              (only["condition"] == "Control").sum() >= MIN_PER_CONDITION)
                sep, cnts, studies = True, {}, "n/a (the flag is the study)"
            else:
                sep, cnts, studies = separability(i)
            flag_rows.append(dict(source=source, pool=pool, variant=variant, flag=flag,
                                  halves=";".join(f"{lv}: {int(r.get('AD', 0))} AD / {int(r.get('Control', 0))} control"
                                                  for lv, r in hv.iterrows()),
                                  assessable=assess, separable=sep, studies_with_both_levels=studies,
                                  within_study_units=";".join(f"{lv} {c}: {n}" for (lv, c), n in cnts.items())))
        print(source, pool, variant, "done", flush=True)
    pd.DataFrame(eff_rows).to_csv(f"{OUT}/tables/{PFX}effects.tsv", sep="\t", index=False)
    pd.DataFrame(cal_rows).to_csv(f"{OUT}/tables/{PFX}calibration.tsv", sep="\t", index=False)
    pd.DataFrame(flag_rows).to_csv(f"{OUT}/tables/{PFX}flag_design.tsv", sep="\t", index=False)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
