"""B5 step 05, v2 (after the independent review): assemble primary and sensitivity tables.

Primary = the registry's pre-specified rule (claim alpha and logFC floor on the genome-wide BH p of the claim gene;
nominal P where the registry says so: Chia 2025, Rodriguez-Rodriguez C03), on the v2 mapping.
Sensitivity analyses, all chosen AFTER the results and the review were seen:
  S1 claim-level rule: the claim gene's one-sided p in the claimed direction, BH across all tested claims of the
     analysis, at the claim's alpha and logFC floor (the reviewer's rule);
  S2 Chia with sex in the model (the paper's covariate);
  S3 Rodriguez-Rodriguez with DESeq2 (the paper's method);
  S4 Estrella with one library per donor (AD-progression batch only);
  S5 a 2-nucleus floor wherever the 10-nucleus floor binds (Nguyen, Grubman endothelial).
Reads NEMO outputs copied to tables/nemo_v2/. Writes tables/*_v2.tsv and tables/report_fragments_v2.md.
"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.stats.multitest import multipletests

HERE = Path(__file__).resolve().parents[1]
T = HERE / "tables"
N = T / "nemo_v2"
V = {"reproduced": "reproduced", "direction_only": "direction only", "not_reproduced": "not reproduced",
     "contradicted": "contradicted", "untestable": "untestable"}


def cat(pattern):
    fs = [f for f in sorted(glob.glob(str(N / pattern))) if Path(f).stat().st_size > 40]
    return pd.concat([pd.read_csv(f, sep="\t") for f in fs], ignore_index=True) if fs else pd.DataFrame()


mp = pd.read_csv(T / "claim_mapping.tsv", sep="\t")
full = cat("full_results_v2primary_*.tsv")
half = cat("half_results_v2primary_*.tsv")
inter = cat("interaction_results_v2primary_*.tsv")
draws = cat("random_draws_v2primary_*.tsv.gz")
pm = pd.read_csv(N / "sensitivity_paper_methods_v2.tsv", sep="\t")
s4_full = cat("full_results_v2sens_estrella_one_batch_*.tsv")
s4_half = cat("half_results_v2sens_estrella_one_batch_*.tsv")
s4_int = cat("interaction_results_v2sens_estrella_one_batch_*.tsv")
s5_full = cat("full_results_v2sens_floor2_*.tsv")
s5_half = cat("half_results_v2sens_floor2_*.tsv")
s5_int = cat("interaction_results_v2sens_floor2_*.tsv")
s6 = pd.read_csv(N / "sensitivity_chia_striatal_v3.tsv", sep="\t")  # v3: S6, Chia striatal confound

# ---------- full data, primary
f = mp.merge(full, on="claim_id", how="left")
f["verdict_registry"] = f.verdict.fillna("untestable")
f["label_source"] = np.where(f.status == "adapted", "adapted", "authors' labels")
f["tier"] = np.where(f.verdict_registry != "reproduced", "",
                     np.where(f.p_type == "nominal", "nominal-P tier (registry)", "genome-wide BH"))


def claim_level(df, lfc="logFC", p="PValue"):
    """one-sided p in the claimed direction, BH across the tested claims in df; verdict at alpha and logFC floor."""
    d = df.copy()
    t = d[lfc].notna() & d[p].notna()
    sgn = np.where(d.direction == "up", 1, -1)
    same = np.sign(d[lfc]) == sgn
    p1 = np.where(same, d[p] / 2, 1 - d[p] / 2)
    q = np.full(len(d), np.nan)
    q[t.to_numpy()] = multipletests(p1[t.to_numpy()], method="fdr_bh")[1]
    popp = np.where(~same, d[p] / 2, 1 - d[p] / 2)
    qo = np.full(len(d), np.nan)
    qo[t.to_numpy()] = multipletests(popp[t.to_numpy()], method="fdr_bh")[1]
    floor = d[lfc].abs() > d.min_abs_logfc
    v = np.where(~t, "untestable", np.where(same & (q < d.alpha) & floor, "reproduced",
                 np.where(same, "direction_only", np.where((qo < d.alpha) & floor, "contradicted", "not_reproduced"))))
    d["p_one_sided"] = np.where(t, p1, np.nan)
    d["q_claimset"] = q
    d["verdict_claimlevel"] = v
    return d


f = claim_level(f)
QUAL = ("v3: DLB/PDD donors hold striatal (medium-spiny-like) nuclei that AD and control donors lack, all recorded as "
        "prefrontal cortex (B3); see S6")
f["qualification"] = np.where(f.claim_id.isin(["chia2025_C03", "chia2025_C04", "chia2025_C05", "chia2025_C06"]), QUAL, "")
cols = ["claim_id", "study", "paper", "gene", "claim_cell_type", "direction", "comparison", "label_source", "status",
        "unit", "n_case", "n_control", "logFC", "PValue", "FDR", "p_type", "p_used", "alpha", "min_abs_logfc",
        "verdict_registry", "tier", "p_one_sided", "q_claimset", "verdict_claimlevel", "qualification", "reason",
        "reason_untestable", "paper_effect"]
f[cols].to_csv(T / "claims_full_data_v2.tsv", sep="\t", index=False)


# ---------- sensitivity scenarios: replace the affected claims' estimates, rescore with both rules
def scenario(name, repl, p_col_for_registry="p_used"):
    """repl: DataFrame claim_id, logFC, PValue, FDR, p_used, verdict (registry), n_case, n_control."""
    d = f.copy()
    r = repl.set_index("claim_id")
    for c in ["logFC", "PValue", "FDR", "p_used", "n_case", "n_control"]:
        if c in r:
            d.loc[d.claim_id.isin(r.index), c] = d.loc[d.claim_id.isin(r.index), "claim_id"].map(r[c])
    d.loc[d.claim_id.isin(r.index), "verdict_registry"] = d.loc[d.claim_id.isin(r.index), "claim_id"].map(r["verdict"])
    d = claim_level(d.drop(columns=["p_one_sided", "q_claimset", "verdict_claimlevel"]))
    d["scenario"] = name
    return d


scen = {"Primary (v2)": f.assign(scenario="Primary (v2)")}
scen["S2 Chia with sex"] = scenario("S2 Chia with sex", pm[pm.claim_id.str.startswith("chia")])
scen["S3 Rodriguez-Rodriguez with DESeq2"] = scenario("S3 Rodriguez-Rodriguez with DESeq2", pm[pm.claim_id.str.startswith("rodriguez")])
scen["S4 Estrella one batch"] = scenario("S4 Estrella one batch", s4_full)
scen["S2+S3+S4 together"] = scenario("S2+S3+S4 together", pd.concat([pm, s4_full], ignore_index=True))
scen["S5 2-nucleus floor"] = scenario("S5 2-nucleus floor", s5_full)
scen["S6a Chia, striatal fraction as covariate"] = scenario("S6a Chia, striatal fraction as covariate",
                                                         s6[s6.analysis.str.startswith("S6a")])
scen["S6b Chia, DLB/PDD donors < 20% striatal"] = scenario("S6b Chia, DLB/PDD donors < 20% striatal",
                                                        s6[s6.analysis.str.startswith("S6b")])
rows = []
for k, d in scen.items():
    tested = d[d.verdict_registry != "untestable"]
    rows.append(dict(analysis=k, registered=len(d), untestable=int((d.verdict_registry == "untestable").sum()),
                     tested=len(tested), tested_on_authors_labels=int((tested.label_source == "authors' labels").sum()),
                     reproduced_registry_rule=int((d.verdict_registry == "reproduced").sum()),
                     of_which_nominal_tier=int(((d.verdict_registry == "reproduced") & (d.p_type == "nominal")).sum()),
                     reproduced_claim_level_rule=int((d.verdict_claimlevel == "reproduced").sum()),
                     direction_only_registry=int((d.verdict_registry == "direction_only").sum()),
                     against_claim_registry=int(d.verdict_registry.isin(["not_reproduced", "contradicted"]).sum())))
counts = pd.DataFrame(rows)
counts.to_csv(T / "counts_side_by_side_v2.tsv", sep="\t", index=False)
allsc = pd.concat(scen.values(), ignore_index=True)
allsc[["scenario", "claim_id", "paper", "gene", "logFC", "PValue", "FDR", "p_used", "verdict_registry", "p_one_sided",
       "q_claimset", "verdict_claimlevel"]].to_csv(T / "claims_by_scenario_v2.tsv", sep="\t", index=False)

# per paper counts under each scenario
pp = allsc.groupby(["scenario", "paper"]).apply(
    lambda g: pd.Series({"tested": int((g.verdict_registry != "untestable").sum()),
                         "registry": int((g.verdict_registry == "reproduced").sum()),
                         "claim_level": int((g.verdict_claimlevel == "reproduced").sum())}), include_groups=False).reset_index()
pp.to_csv(T / "counts_by_paper_scenario_v2.tsv", sep="\t", index=False)

# ---------- halves and interactions (primary v2; sensitivities S4, S5 kept separately)


def assemble_halves(half, inter, draws=None):
    h_ass = half[half.claim_id.notna()].copy()
    if draws is not None and len(draws):
        dsign = mp.set_index("claim_id").direction.map({"up": 1, "down": -1})
        dd = draws.copy()
        dd["stat"] = dd.claim_id.map(dsign) * np.sign(dd.logFC) * -np.log10(dd.PValue.clip(lower=1e-300))
        up = []
        for r in h_ass.itertuples():
            x = dd[(dd.claim_id == r.claim_id) & (dd.flag == r.flag) & (dd.half == r.half)].stat.dropna()
            up.append((1 + (x >= r.half_stat).sum()) / (1 + len(x)) if len(x) else np.nan)
        h_ass["random_p_upper"] = up
    keepc = ["unit", "flag", "half", "split", "n_case", "n_control", "n_missing", "assessable"]
    h_non = half[half.claim_id.isna()][keepc].merge(mp[["unit", "claim_id"]], on="unit", how="left")
    h = pd.concat([h_ass, h_non], ignore_index=True)
    h = h.merge(f[["claim_id", "verdict_registry", "verdict_claimlevel", "gene", "claim_cell_type", "comparison", "study",
                   "label_source"]], on="claim_id", how="left")
    if len(inter):
        ic = ["claim_id", "flag", "level_ref", "level_other", "cell_counts", "min_cell", "interaction_log2FC",
              "interaction_PValue", "residual_df", "interaction_assessable", "note"]
        h = h.merge(inter[[c for c in ic if c in inter]], on=["claim_id", "flag"], how="left")
    return h


h = assemble_halves(half, inter, draws)
ia = inter.copy()
ia["interaction_assessable"] = ia.interaction_assessable.astype(str).str.upper().eq("TRUE")
ok = ia.interaction_assessable & ia.interaction_PValue.notna()
ia.loc[ok, "interaction_BH_assessable"] = multipletests(ia.loc[ok, "interaction_PValue"], method="fdr_bh")[1]
from scipy.stats import norm  # noqa: E402
# approximate standard error from the estimate and its p (normal approximation to the QL F-test), and the
# smallest interaction detectable with 80% power at two-sided 5%: (z_0.975 + z_0.8) x SE
se = np.abs(ia.interaction_log2FC) / norm.isf(ia.interaction_PValue / 2)
ia["se_approx"] = se
ia["mde80_log2"] = (norm.isf(0.025) + norm.isf(0.2)) * se
ia.to_csv(T / "claims_interactions_v2.tsv", sep="\t", index=False)
h = h.drop(columns=[c for c in ["interaction_BH_assessable"] if c in h]).merge(
    ia[["claim_id", "flag", "interaction_BH_assessable", "mde80_log2"]], on=["claim_id", "flag"], how="left")
h.to_csv(T / "claims_by_half_v2.tsv", sep="\t", index=False)

# sensitivity halves
for tag, hh, ii in [("S4_estrella_one_batch", s4_half, s4_int), ("S5_floor2", s5_half, s5_int)]:
    if len(hh):
        x = assemble_halves(hh, ii)
        if len(ii):
            ii = ii.copy()
            ii["mde80_log2"] = (norm.isf(0.025) + norm.isf(0.2)) * np.abs(ii.interaction_log2FC) / norm.isf(ii.interaction_PValue / 2)
            ii.to_csv(T / f"claims_interactions_{tag}_v2.tsv", sep="\t", index=False)
        x.to_csv(T / f"claims_by_half_{tag}_v2.tsv", sep="\t", index=False)

# ---------- quick printout
print(counts.to_string())
print(pp.pivot(index="paper", columns="scenario", values=["registry", "claim_level"]).to_string())
a = h[(h.split == "split") & (h.assessable == True)]  # noqa: E712
print("assessable claim-halves:", len(a), a.verdict.value_counts().to_dict(), "min p_lower", a.random_p_lower.min())
print("reproduced (registry) with an assessable half:", a[a.verdict_registry == "reproduced"].claim_id.nunique())
print("reproduced (claim-level) with an assessable half:", a[a.verdict_claimlevel == "reproduced"].claim_id.nunique(),
      sorted(a[a.verdict_claimlevel == "reproduced"].claim_id.unique()))
print("interactions: total", len(ia), "estimable", ia.interaction_PValue.notna().sum(), "assessable", int(ok.sum()),
      "nominal<0.05 among assessable", int((ia.loc[ok, "interaction_PValue"] < 0.05).sum()),
      "BH<0.05", int((ia.interaction_BH_assessable < 0.05).sum()))
print("MDE80 among assessable: median %.2f range %.2f-%.2f" % (ia.loc[ok, "mde80_log2"].median(), ia.loc[ok, "mde80_log2"].min(), ia.loc[ok, "mde80_log2"].max()))

# ---------- categories (methods.md section 6) under the registry rule; rule-free evidence columns for every claim
rows = []
for (cid, fl), g in h[(h.split == "split") & h.claim_id.notna()].groupby(["claim_id", "flag"]):
    vf = g.verdict_registry.iloc[0]
    ga = g[g.assessable == True]  # noqa: E712
    r0 = g.iloc[0]
    if len(ga) == 0:
        catg = "no assessable half"
    elif vf != "reproduced":
        catg = f"not reproduced in full data ({vf})"
    else:
        lost = ga[ga.verdict != "reproduced"]
        if len(lost) == 0:
            catg = "holds in every assessable half"
        elif (lost.random_p_lower < 0.05).sum() == 0:
            catg = "lost in a half, explained by donor loss"
        elif str(r0.get("interaction_assessable")).upper() == "TRUE" and r0.interaction_PValue < 0.05:
            catg = "depends on the flag (evidence)"
        else:
            catg = "depends on the flag (suggestive)"
    rows.append(dict(claim_id=cid, flag=fl, study=r0.study, verdict_registry=vf, verdict_claimlevel=r0.verdict_claimlevel,
                     n_assessable_halves=len(ga),
                     halves=";".join(f"{x.half}:{x.verdict}" for x in ga.itertuples()),
                     random_share_reproduced=";".join(f"{x.half}:{x.random_share_reproduced:.2f}" for x in ga.itertuples()),
                     random_p_lower=";".join(f"{x.half}:{x.random_p_lower:.3f}" for x in ga.itertuples()),
                     min_random_p_lower=ga.random_p_lower.min() if len(ga) else np.nan,
                     interaction_log2FC=r0.get("interaction_log2FC"), interaction_PValue=r0.get("interaction_PValue"),
                     interaction_assessable=r0.get("interaction_assessable"), mde80_log2=r0.get("mde80_log2"),
                     category_registry_rule=catg))
cats = pd.DataFrame(rows)
cats.to_csv(T / "claim_flag_categories_v2.tsv", sep="\t", index=False)

# per study / per flag summaries
srows = []
for pp_, g in f.groupby("paper", sort=False):
    st = g.study.iloc[0]
    tested = g[g.verdict_registry != "untestable"]
    hh = h[(h.study == st) & (h.split == "split") & (h.assessable == True)]  # noqa: E712
    c = cats[cats.study == st]
    srows.append(dict(study=st, paper=pp_, registered=len(g), untestable=int((g.verdict_registry == "untestable").sum()),
                      tested=len(tested), adapted=int((tested.status == "adapted").sum()),
                      reproduced_registry=int((tested.verdict_registry == "reproduced").sum()),
                      nominal_tier=int(((tested.verdict_registry == "reproduced") & (tested.p_type == "nominal")).sum()),
                      reproduced_claimlevel=int((tested.verdict_claimlevel == "reproduced").sum()),
                      direction_only_registry=int((tested.verdict_registry == "direction_only").sum()),
                      against_claim_registry=int(tested.verdict_registry.isin(["not_reproduced", "contradicted"]).sum()),
                      tested_with_assessable_half=hh.claim_id.nunique(),
                      reproduced_registry_with_assessable_half=hh[hh.verdict_registry == "reproduced"].claim_id.nunique(),
                      reproduced_claimlevel_with_assessable_half=hh[hh.verdict_claimlevel == "reproduced"].claim_id.nunique(),
                      holds_every_half=int((c.category_registry_rule == "holds in every assessable half").sum()),
                      lost_donor_loss=int(c.category_registry_rule.str.startswith("lost").sum()),
                      depends_on_flag=int(c.category_registry_rule.str.startswith("depends").sum())))
pd.DataFrame(srows).to_csv(T / "summary_by_study_v2.tsv", sep="\t", index=False)
frows = []
for fl in ["sex", "apoe4", "age", "pmi", "chemistry", "region", "sort"]:
    g = h[(h.flag == fl) & h.claim_id.isin(f[f.verdict_registry != "untestable"].claim_id)]
    sp = g[g.split == "split"]
    a = sp[sp.assessable == True]  # noqa: E712
    ii = ia[ia.flag == fl]
    oki = ii.interaction_assessable & ii.interaction_PValue.notna()
    frows.append(dict(flag=fl, studies_split=";".join(f"{k}({v})" for k, v in sp.groupby("study").claim_id.nunique().items()),
                      tested_claims_with_assessable_half=a.claim_id.nunique(),
                      half_verdicts=";".join(f"{k}:{v}" for k, v in a.verdict.value_counts().items()),
                      reproduced_registry_assessable=a[a.verdict_registry == "reproduced"].claim_id.nunique(),
                      reproduced_claimlevel_assessable=a[a.verdict_claimlevel == "reproduced"].claim_id.nunique(),
                      min_random_p_lower=a.random_p_lower.min() if len(a) else np.nan,
                      interactions_estimated=int(ii.interaction_PValue.notna().sum()), interactions_assessable=int(oki.sum()),
                      interactions_nominal_p05=int((ii.loc[oki, "interaction_PValue"] < 0.05).sum()),
                      mde80_log2_range=(f"{ii.loc[oki, 'mde80_log2'].min():.1f}-{ii.loc[oki, 'mde80_log2'].max():.1f}" if oki.any() else "")))
pd.DataFrame(frows).to_csv(T / "summary_by_flag_v2.tsv", sep="\t", index=False)

# canonical (unversioned) names = the current version, so readers of tables/ always find a complete set
import shutil  # noqa: E402
for a_, b_ in [("claims_full_data_v2.tsv", "claims_full_data.tsv"), ("claims_by_half_v2.tsv", "claims_by_half.tsv"),
               ("claims_interactions_v2.tsv", "claims_interactions.tsv"),
               ("claim_flag_categories_v2.tsv", "claim_flag_categories.tsv"),
               ("summary_by_study_v2.tsv", "summary_by_study.tsv"), ("summary_by_flag_v2.tsv", "summary_by_flag.tsv")]:
    shutil.copyfile(T / a_, T / b_)
print(cats.category_registry_rule.value_counts().to_string())
print(pd.DataFrame(srows).to_string())
print(pd.DataFrame(frows).to_string())
