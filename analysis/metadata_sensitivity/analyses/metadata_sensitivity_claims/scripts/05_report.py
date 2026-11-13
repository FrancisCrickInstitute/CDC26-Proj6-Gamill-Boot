"""B5 step 05 (local): assemble the result tables and the markdown tables for report.md.

Reads the NEMO outputs copied to tables/nemo/ (full_results_*, half_results_*, interaction_results_*, units_*),
applies the pre-registered categories of methods.md section 6, and writes
  tables/claims_full_data.tsv        one row per claim: mapping status, full-data estimate and verdict
  tables/claims_by_half.tsv          one row per claim x flag half (assessable or not)
  tables/claims_interactions.tsv     one row per claim x flag with an interaction estimate (BH over all of them)
  tables/claim_flag_categories.tsv   one row per claim x flag: the section-6 category
  tables/report_fragments.md         markdown tables pasted into report.md
"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
T = HERE / "tables"
N = T / "nemo"


def cat(pattern):
    fs = sorted(glob.glob(str(N / pattern)))
    fs = [f for f in fs if "_test_" not in f]
    return pd.concat([pd.read_csv(f, sep="\t") for f in fs], ignore_index=True) if fs else pd.DataFrame()


mp = pd.read_csv(T / "claim_mapping.tsv", sep="\t")
full = cat("full_results_primary_*.tsv")
half = cat("half_results_primary_*.tsv")
inter = cat("interaction_results_primary_*.tsv")
units = cat("units_primary_*.tsv")
full_x = cat("full_results_explore_min3_*.tsv")
half_x = cat("half_results_explore_min3_*.tsv")
inter_x = cat("interaction_results_explore_min3_*.tsv")

# --- full data, every claim
f = mp.merge(full, on="claim_id", how="left")
f["verdict_full"] = np.where(f.status == "untestable", "untestable", f.verdict)
f["reason_full"] = np.where(f.status == "untestable", f.reason_untestable, f.reason.fillna(""))
f["label_source"] = np.where(f.status == "adapted", "adapted (non-author labels, broad class)", "authors' labels")
cols = ["claim_id", "study", "paper", "gene", "claim_cell_type", "direction", "comparison", "label_source", "unit",
        "n_case", "n_control", "logFC", "PValue", "FDR", "p_type", "p_used", "alpha", "min_abs_logfc", "verdict_full",
        "reason_full", "paper_effect"]
f[cols].to_csv(T / "claims_full_data.tsv", sep="\t", index=False)

# --- interactions, BH over all estimable claim x flag tests (primary only)
if len(inter):
    inter = inter[inter.interaction_PValue.notna() | inter.note.str.startswith("not estimable", na=False)].copy()
    ok = inter.interaction_PValue.notna()
    from statsmodels.stats.multitest import multipletests
    inter.loc[ok, "interaction_BH"] = multipletests(inter.loc[ok, "interaction_PValue"], method="fdr_bh")[1]
    inter.to_csv(T / "claims_interactions.tsv", sep="\t", index=False)

# --- halves: claim-level rows for assessable halves; for non-assessable splits, one row per claim of the unit
h_ass = half[half.claim_id.notna()].copy()
# upper tail from the stored draws: share of matched random subsets with evidence as strong as the half's or stronger
draws = pd.concat([pd.read_csv(x, sep="\t") for x in sorted(glob.glob(str(N / "random_draws_primary_*.tsv.gz")))
                   if "_test_" not in x and Path(x).stat().st_size > 40], ignore_index=True)
dsign = mp.set_index("claim_id").direction.map({"up": 1, "down": -1})
draws["stat"] = draws.claim_id.map(dsign) * np.sign(draws.logFC) * -np.log10(draws.PValue.clip(lower=1e-300))
up = []
for r in h_ass.itertuples():
    d = draws[(draws.claim_id == r.claim_id) & (draws.flag == r.flag) & (draws.half == r.half)].stat.dropna()
    up.append((1 + (d >= r.half_stat).sum()) / (1 + len(d)) if len(d) else np.nan)
h_ass["random_p_upper"] = up
h_non = half[half.claim_id.isna()].drop(columns=[c for c in half.columns if c not in
                                               ["unit", "flag", "half", "split", "n_case", "n_control", "n_missing", "assessable"]])
h_non = h_non.merge(mp[["unit", "claim_id"]], on="unit", how="left")
h = pd.concat([h_ass, h_non], ignore_index=True)
h = h.merge(f[["claim_id", "verdict_full", "gene", "claim_cell_type", "comparison", "study", "label_source"]],
            on="claim_id", how="left")
if len(inter):
    h = h.merge(inter[["claim_id", "flag", "level_ref", "level_other", "interaction_log2FC", "interaction_PValue",
                       "interaction_BH", "note"]], on=["claim_id", "flag"], how="left")
h.to_csv(T / "claims_by_half.tsv", sep="\t", index=False)

# --- section-6 categories per claim x flag
rows = []
for (cid, fl), g in h[h.split == "split"].groupby(["claim_id", "flag"]):
    vf = g.verdict_full.iloc[0]
    ga = g[g.assessable == True]  # noqa: E712
    ir = g.iloc[0]
    ip = ir.get("interaction_PValue", np.nan)
    if len(ga) == 0:
        catg = "no assessable half"
    elif vf != "reproduced":
        catg = f"not reproduced in full data ({vf})"
    else:
        lost = ga[ga.verdict != "reproduced"]
        if len(lost) == 0:
            catg = "holds in every assessable half"
        else:
            beyond = lost[lost.random_p_lower < 0.05]
            if len(beyond) == 0:
                catg = "lost in a half, explained by donor loss"
            elif pd.notna(ip) and ip < 0.05:
                catg = "depends on the flag (evidence)"
            else:
                catg = "depends on the flag (suggestive)"
    rows.append(dict(claim_id=cid, flag=fl, study=ir.study, verdict_full=vf, n_assessable_halves=len(ga),
                     halves=";".join(f"{r.half}:{r.verdict}" for r in ga.itertuples()),
                     random_share=";".join(f"{r.half}:{r.random_share_reproduced:.2f}" for r in ga.itertuples()),
                     random_p_lower=";".join(f"{r.half}:{r.random_p_lower:.3f}" for r in ga.itertuples()),
                     interaction_log2FC=ir.get("interaction_log2FC", np.nan), interaction_PValue=ip,
                     interaction_note=ir.get("note", ""), category=catg))
cats = pd.DataFrame(rows)
cats.to_csv(T / "claim_flag_categories.tsv", sep="\t", index=False)

# --- markdown fragments
HALF = {"female": "women", "male": "men", "e4_carrier": "APOE4 carriers", "no_e4": "no APOE4",
        "ge_median": "at/above median", "lt_median": "below median"}
V = {"reproduced": "reproduced", "direction_only": "direction only", "not_reproduced": "not reproduced",
     "contradicted": "contradicted", "untestable": "untestable"}


def fmt(x, d=2):
    return "" if pd.isna(x) else f"{x:.{d}f}"


def flaglabel(fl, hv):
    if fl in ("age", "pmi"):
        return f"{fl} {'>= ' if hv == 'ge_median' else '< '}{'72 y' if fl == 'age' else '26.5 h'}"
    return f"{fl}: {HALF.get(hv, hv)}"


out = []
lead = h[(h.split == "split") & (h.assessable == True)].copy()  # noqa: E712
lead = lead.sort_values(["study", "claim_id", "flag", "half"])
out.append("| Claim | Gene, cells, comparison | Full data | Flag half | Donors (case/control) | Verdict in half | Share of matched random subsets reproducing | random p (half as weak or weaker) | Interaction log2FC (p) |")
out.append("|---|---|---|---|---|---|---|---|---|")
for r in lead.itertuples():
    ia = "" if pd.isna(r.interaction_log2FC) else f"{r.interaction_log2FC:+.2f} ({r.interaction_PValue:.2g}){' weak' if isinstance(r.note, str) and r.note.startswith('weak') else ''}"
    if pd.isna(r.interaction_log2FC) and isinstance(r.note, str) and r.note:
        ia = "not estimable"
    adapted = " (adapted)" if r.label_source.startswith("adapted") else ""
    out.append(f"| {r.claim_id} | {r.gene}, {r.claim_cell_type}{adapted}, {r.comparison} | {V.get(r.verdict_full, r.verdict_full)} | "
               f"{flaglabel(r.flag, r.half)} | {int(r.n_case)}/{'' if pd.isna(r.n_control) else int(r.n_control)} | "
               f"{V.get(r.verdict, r.verdict)} | {fmt(r.random_share_reproduced)} | {fmt(r.random_p_lower, 3)} | {ia} |")
frag = ["## LEAD TABLE (long)", *out, ""]

# compact lead table: one row per claim x splitting flag, both halves side by side
SHORT = {"reproduced": "**reproduced**", "direction_only": "direction only", "not_reproduced": "not reproduced",
         "contradicted": "contradicted", "untestable": "untestable"}
sp = h[(h.split == "split") & h.claim_id.notna()].copy()
lead2 = ["| Claim | Gene, cells, comparison | Full data | Flag | Half A | Half B | Interaction log2FC, B minus A (p; BH) |",
         "|---|---|---|---|---|---|---|"]


def halfcell(r):
    lab = flaglabel(r.flag, r.half).split(": ")[-1] if r.flag not in ("age", "pmi") else flaglabel(r.flag, r.half).split(" ", 1)[1]
    n = f"{int(r.n_case)}/{'' if pd.isna(r.n_control) else int(r.n_control)}"
    if not r.assessable:
        return f"{lab} ({n}): not assessable"
    return (f"{lab} ({n}): {SHORT.get(r.verdict, r.verdict)}; random {r.random_share_reproduced:.2f} reproduce, "
            f"p<sub>weaker</sub> {r.random_p_lower:.2f}")


sp["_o1"] = (sp.verdict_full != "reproduced").astype(int)
sp["_o2"] = sp.label_source.str.startswith("adapted").astype(int)
for (cid, fl), g in sp.sort_values(["_o1", "_o2", "study", "claim_id", "flag", "half"]).groupby(["claim_id", "flag"], sort=False):
    g = g.sort_values("half")
    r0 = g.iloc[0]
    a = halfcell(g.iloc[0]); b = halfcell(g.iloc[1]) if len(g) > 1 else ""
    if pd.notna(r0.get("interaction_log2FC", np.nan)):
        ia = f"{r0.interaction_log2FC:+.2f} (p {r0.interaction_PValue:.2g}; BH {r0.interaction_BH:.2f})"
        if isinstance(r0.note, str) and r0.note.startswith("weak"):
            ia += ", weak"
    elif isinstance(r0.get("note", np.nan), str) and r0.note.startswith("not estimable"):
        ia = "not estimable (no donor in a cell)"
    else:
        ia = ""
    adapted = " (adapted)" if r0.label_source.startswith("adapted") else ""
    lead2.append(f"| {cid} | {r0.gene}, {r0.claim_cell_type}{adapted}, {r0.comparison} | {V.get(r0.verdict_full, r0.verdict_full)} | "
                 f"{fl} | {a} | {b} | {ia} |")
frag += ["## LEAD TABLE (compact)", *lead2, ""]

# full data table
frag.append("## FULL DATA TABLE")
frag.append("| Claim | Gene | Cells | Comparison | Labels | Donors (case/control) | log2FC | p used | Verdict | Reason if untestable |")
frag.append("|---|---|---|---|---|---|---|---|---|---|")
for r in f.sort_values(["study", "claim_id"]).itertuples():
    frag.append(f"| {r.claim_id} | {r.gene} | {r.claim_cell_type} | {r.comparison} | {r.label_source} | "
                f"{'' if pd.isna(r.n_case) else int(r.n_case)}/{'' if pd.isna(r.n_control) else int(r.n_control)} | "
                f"{fmt(r.logFC)} | {'' if pd.isna(r.p_used) else f'{r.p_used:.2g}'} ({r.p_type}) | {V.get(r.verdict_full, r.verdict_full)} | "
                f"{r.reason_full if isinstance(r.reason_full, str) else ''} |")
frag.append("")

# per study and per flag summaries
frag.append("## SUMMARY BY STUDY")
ss = []
for st, g in f.groupby("study"):
    c = cats[cats.study == st]
    rep = g[g.verdict_full == "reproduced"].claim_id
    cc = c[c.claim_id.isin(rep)]
    perclaim = cc.groupby("claim_id").category.apply(list)
    allhold = sum(1 for v in perclaim if all(x in ("holds in every assessable half", "no assessable half") for x in v)
                  and any(x == "holds in every assessable half" for x in v))
    noass = sum(1 for v in perclaim if all(x == "no assessable half" for x in v))
    dep = sum(1 for v in perclaim if any(x.startswith("depends") for x in v))
    loss = sum(1 for v in perclaim if any(x.startswith("lost") for x in v) and not any(x.startswith("depends") for x in v))
    ss.append(dict(study=st, paper=g.paper.iloc[0], claims=len(g),
                   untestable=int((g.verdict_full == "untestable").sum()),
                   reproduced_full=int(len(rep)), direction_only_full=int((g.verdict_full == "direction_only").sum()),
                   not_reproduced_full=int((g.verdict_full == "not_reproduced").sum()),
                   contradicted_full=int((g.verdict_full == "contradicted").sum()),
                   reproduced_with_no_assessable_half=noass + int(len(set(rep) - set(perclaim.index))),
                   hold_in_every_assessable_half=allhold, lost_by_donor_loss_only=loss, depend_on_a_flag=dep))
ss = pd.DataFrame(ss)
ss.to_csv(T / "summary_by_study.tsv", sep="\t", index=False)
frag.append(ss.to_markdown(index=False))
frag.append("")
frag.append("## SUMMARY BY FLAG")
sf = cats.groupby(["flag", "category"]).size().unstack(fill_value=0)
sf.to_csv(T / "summary_by_flag.tsv", sep="\t")
frag.append(sf.to_markdown())
frag.append("")

# exploratory
if len(full_x):
    frag.append("## EXPLORATORY NGUYEN (3-nucleus floor, post hoc)")
    fx = mp[mp.paper == "nguyen2020"][["claim_id", "gene", "claim_cell_type", "direction"]].merge(full_x, on="claim_id")
    frag.append(fx[["claim_id", "gene", "claim_cell_type", "n_case", "logFC", "FDR", "verdict"]].to_markdown(index=False))
    if len(half_x):
        hx = half_x[half_x.claim_id.notna()]
        if len(hx):
            frag.append("")
            frag.append(hx[["claim_id", "flag", "half", "n_case", "logFC", "FDR", "verdict", "random_share_reproduced",
                            "random_p_lower"]].to_markdown(index=False))
        hn = half_x[half_x.claim_id.isna()][["unit", "flag", "half", "split", "n_case", "assessable"]]
        frag.append("")
        frag.append(hn.to_markdown(index=False))
    if len(inter_x):
        frag.append("")
        frag.append(inter_x[["claim_id", "flag", "cell_counts", "interaction_log2FC", "interaction_PValue", "note"]].to_markdown(index=False))
(T / "report_fragments.md").write_text("\n".join(frag))
print("\n".join(frag[:5]))
print(ss.to_string())
print(cats.category.value_counts())
