"""B5 step 06, v3: fill scripts/report_template_v3.md (v2 tables + S6) -> report.md."""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
T = HERE / "tables"
V = {"reproduced": "**reproduced**", "direction_only": "direction only", "not_reproduced": "not reproduced",
     "contradicted": "contradicted", "untestable": "untestable"}
Vp = {k: v.strip("*") for k, v in V.items()}
f = pd.read_csv(T / "claims_full_data_v2.tsv", sep="\t")
h = pd.read_csv(T / "claims_by_half_v2.tsv", sep="\t")
ia = pd.read_csv(T / "claims_interactions_v2.tsv", sep="\t")
counts = pd.read_csv(T / "counts_side_by_side_v2.tsv", sep="\t")
pp = pd.read_csv(T / "counts_by_paper_scenario_v2.tsv", sep="\t")
sc = pd.read_csv(T / "claims_by_scenario_v2.tsv", sep="\t")
ss = pd.read_csv(T / "summary_by_study_v2.tsv", sep="\t")
sf = pd.read_csv(T / "summary_by_flag_v2.tsv", sep="\t")
GROUP = pd.read_csv(T / "claim_mapping.tsv", sep="\t").set_index("claim_id").group.map(
    {"type:astro": "authors' astrocytes", "type:OPC": "authors' OPCs", "reg:Endothelial": "registry: Endothelial",
     "reg:Mural cell": "registry: Mural cell", "reg:Astrocyte": "registry: Astrocyte",
     "reg:Microglia/PVM": "registry: Microglia/PVM"})
QUALIFIED = {"chia2025_C03", "chia2025_C04", "chia2025_C05", "chia2025_C06"}
QMARK = " (qualified: striatal tissue in DLB/PDD donors, S6)"
HALF = {"female": "women", "male": "men", "e4_carrier": "APOE4 carriers", "no_e4": "no APOE4"}


def hl(fl, hv):
    if fl in ("age", "pmi"):
        return (">= " if hv == "ge_median" else "< ") + ("72 y" if fl == "age" else "26.5 h")
    return HALF.get(hv, hv)


def halfcell(r):
    n = f"{int(r.n_case)}/{'' if pd.isna(r.n_control) else int(r.n_control)}"
    if not r.assessable:
        return f"{hl(r.flag, r.half)} ({n}): not assessable"
    return (f"{hl(r.flag, r.half)} ({n}): {Vp[r.verdict]}; random {r.random_share_reproduced:.2f}, "
            f"p<sub>weaker</sub> {r.random_p_lower:.2f}")


def intercell(r):
    if pd.isna(r.interaction_log2FC):
        return "not estimable (a cell has no donor)" if isinstance(r.note, str) and r.note else ""
    if str(r.interaction_assessable).upper() != "TRUE":
        return "not assessable (" + ", ".join(x.replace("female", "F").replace("male", "M").replace("_median", "")
                                              for x in r.cell_counts.split(";")) + ")"
    return f"{r.interaction_log2FC:+.2f} (p {r.interaction_PValue:.2g}); detectable >= {r.mde80_log2:.1f}"


# lead table
sp = h[(h.split == "split") & h.claim_id.notna()].copy()
sp["_o"] = np.select([sp.verdict_registry == "reproduced", sp.verdict_claimlevel == "reproduced"], [0, 1], 2)
rows = ["| Claim | Gene, cells, comparison | Full data: registry / claim-level | Flag | Half A | Half B | Interaction, B minus A |",
        "|---|---|---|---|---|---|---|"]
for (cid, fl), g in sp.sort_values(["_o", "study", "claim_id", "flag", "half"]).groupby(["claim_id", "flag"], sort=False):
    g = g.sort_values("half")
    r0 = g.iloc[0]
    ad = f" (adapted: {GROUP.get(cid)})" if r0.label_source == "adapted" else ""
    b = halfcell(g.iloc[1]) if len(g) > 1 else ""
    q = QMARK if cid in QUALIFIED else ""
    rows.append(f"| {cid} | {r0.gene}, {r0.claim_cell_type}{ad}, {r0.comparison} | {V[r0.verdict_registry]} / "
                f"{Vp[r0.verdict_claimlevel]}{q} | {fl} | {halfcell(g.iloc[0])} | {b} | {intercell(r0)} |")
LEAD = "\n".join(rows)

# counts
c = counts.copy()
rows = ["| Analysis | Tested (of 59) | Untestable | Reproduced, registry rule | of which nominal-P tier | Reproduced, claim-level rule | Direction only (registry) | Against the claim (registry) |",
        "|---|---|---|---|---|---|---|---|"]
lab = {"Primary (v2)": "**Primary** (registry rule; S1 = the claim-level column; C03-C06 qualified, see S6)"}
for r in c.itertuples():
    rows.append(f"| {lab.get(r.analysis, r.analysis + ' (post hoc)')} | {r.tested} | {r.untestable} | {r.reproduced_registry_rule} | "
                f"{r.of_which_nominal_tier} | {r.reproduced_claim_level_rule} | {r.direction_only_registry} | {r.against_claim_registry} |")
COUNTS = "\n".join(rows)
order = ["Primary (v2)", "S2 Chia with sex", "S3 Rodriguez-Rodriguez with DESeq2", "S4 Estrella one batch",
         "S2+S3+S4 together", "S5 2-nucleus floor", "S6a Chia, striatal fraction as covariate",
         "S6b Chia, DLB/PDD donors < 20% striatal"]
papers = ["nguyen2020", "chia2025", "farrell2025", "estrella2026", "grubman2019", "rodriguez2025"]
rows = ["| Paper | tested (primary) | " + " | ".join(o.replace("Rodriguez-Rodriguez", "Rodr.") for o in order) + " |",
        "|---|---|" + "---|" * len(order)]
rows[0] = rows[0].replace("Primary (v2)", "Primary").replace("S6a Chia, striatal fraction as covariate", "S6a striatal covariate").replace(
    "S6b Chia, DLB/PDD donors < 20% striatal", "S6b < 20% striatal")
for p_ in papers:
    cells = []
    for o in order:
        x = pp[(pp.scenario == o) & (pp.paper == p_)].iloc[0]
        cells.append(f"{int(x.registry)} / {int(x.claim_level)}")
    t0 = int(pp[(pp.scenario == "Primary (v2)") & (pp.paper == p_)].iloc[0].tested)
    rows.append(f"| {p_} | {t0} | " + " | ".join(cells) + " |")
BYPAPER = "\n".join(rows)

# full table
rows = ["| Claim | Gene | Cells (claim) | Comparison | Donors | log2FC | p (registry) | Registry rule | q (claim-level) | Claim-level rule |",
        "|---|---|---|---|---|---|---|---|---|---|"]
for r in f.sort_values(["study", "claim_id"]).itertuples():
    d = f"{int(r.n_case)} with both states" if r.paper == "nguyen2020" else (
        "" if pd.isna(r.n_case) else f"{int(r.n_case)}/{int(r.n_control)}")
    p = "" if pd.isna(r.p_used) else f"{r.p_used:.2g}{' (nominal)' if r.p_type == 'nominal' else ''}"
    ad = f" (adapted: {GROUP.get(r.claim_id)})" if r.status == "adapted" else ""
    rows.append(f"| {r.claim_id} | {r.gene} | {r.claim_cell_type}{ad} | {r.comparison} | {d} | "
                f"{'' if pd.isna(r.logFC) else f'{r.logFC:+.2f}'} | {p} | {V[r.verdict_registry]}{QMARK if r.claim_id in QUALIFIED else ''} | "
                f"{'' if pd.isna(r.q_claimset) else f'{r.q_claimset:.2g}'} | {Vp[r.verdict_claimlevel]} |")
FULL = "\n".join(rows)


def sens_table(name, papers_):
    a = sc[(sc.scenario == name) & sc.paper.isin(papers_)].set_index("claim_id")
    b = sc[(sc.scenario == "Primary (v2)") & sc.paper.isin(papers_)].set_index("claim_id")
    rows = ["| Claim | Gene | Primary log2FC, p | Sensitivity log2FC, p | Registry rule: primary → sensitivity | Claim-level rule: primary → sensitivity |",
            "|---|---|---|---|---|---|"]
    for cid in a.index:
        x, y = b.loc[cid], a.loc[cid]
        if pd.isna(y.logFC):
            continue
        rows.append(f"| {cid} | {y.gene} | {x.logFC:+.2f}, {x.p_used:.2g} | {y.logFC:+.2f}, {y.p_used:.2g} | "
                    f"{Vp[x.verdict_registry]} → {Vp[y.verdict_registry]} | {Vp[x.verdict_claimlevel]} → {Vp[y.verdict_claimlevel]} |")
    return "\n".join(rows)


S2 = sens_table("S2 Chia with sex", ["chia2025"]) + "\n\np is nominal (the registry's criterion for Chia). Donors: AD 3 women, 1 man; DLB and PDD 3 and 3; controls 2 and 2."
S6 = sens_table("S6a Chia, striatal fraction as covariate", ["chia2025"]).replace(
    "Sensitivity log2FC, p", "S6a log2FC, p") + "\n\n" + sens_table("S6b Chia, DLB/PDD donors < 20% striatal", ["chia2025"]).replace(
    "Sensitivity log2FC, p", "S6b log2FC, p") + (
    "\n\np is nominal (the registry's criterion for Chia). C01 and C02 (AD against control) are unchanged: every AD and control donor has a striatal fraction of 0. S6b leaves "
    "DLB_4 and DLB_6 as the only DLB donors under 20%, so C03 and C04 are untestable there (2 < 3 donors); PDD keeps "
    "PDD_1, PDD_2, PDD_4 and PDD_9 against the 4 controls.")
S3 = sens_table("S3 Rodriguez-Rodriguez with DESeq2", ["rodriguez2025"]) + "\n\np is DESeq2's BH padj (nominal for C03)."
s4h = pd.read_csv(T / "claims_by_half_S4_estrella_one_batch_v2.tsv", sep="\t")
a4 = s4h[(s4h.split == "split") & (s4h.assessable == True)]  # noqa: E712
s4i = pd.read_csv(T / "claims_interactions_S4_estrella_one_batch_v2.tsv", sep="\t")
s4i = s4i[s4i.interaction_assessable.astype(str).str.upper() == "TRUE"]
S4 = sens_table("S4 Estrella one batch", ["estrella2026"]) + (
    f"\n\nHalves in the one-batch fit: {len(a4)} assessable claim-halves, verdicts "
    f"{a4.verdict.value_counts().to_dict()}; matched random subsets reproduce the claims in "
    f"{a4.random_share_reproduced.min():.0%} to {a4.random_share_reproduced.max():.0%} of draws; smallest "
    f"p<sub>weaker</sub> {a4.random_p_lower.min():.2f}. Sex interactions: {len(s4i)} assessable, smallest p "
    f"{s4i.interaction_PValue.min():.2f}; detectable difference {s4i.mde80_log2.min():.1f} to {s4i.mde80_log2.max():.1f} log2.")

# per study
rows = ["| Study (paper) | Registered | Untestable | Tested (adapted) | Reproduced, registry (nominal tier) | Reproduced, claim-level | Direction only / against (registry) | Tested claims with an assessable half | Registry-reproduced with an assessable half | Holds in every half / lost by donor loss / depends on a flag |",
        "|---|---|---|---|---|---|---|---|---|---|"]
for r in ss.itertuples():
    rows.append(f"| {r.study} ({r.paper}) | {r.registered} | {r.untestable} | {r.tested} ({r.adapted}) | "
                f"{r.reproduced_registry} ({r.nominal_tier}) | {r.reproduced_claimlevel} | {r.direction_only_registry} / "
                f"{r.against_claim_registry} | {r.tested_with_assessable_half} | {r.reproduced_registry_with_assessable_half} | "
                f"{r.holds_every_half} / {r.lost_donor_loss} / {r.depends_on_flag} |")
tot = ss.sum(numeric_only=True)
rows.append(f"| **All six** | {int(tot.registered)} | {int(tot.untestable)} | {int(tot.tested)} ({int(tot.adapted)}) | "
            f"{int(tot.reproduced_registry)} ({int(tot.nominal_tier)}) | {int(tot.reproduced_claimlevel)} | "
            f"{int(tot.direction_only_registry)} / {int(tot.against_claim_registry)} | {int(tot.tested_with_assessable_half)} | "
            f"{int(tot.reproduced_registry_with_assessable_half)} | {int(tot.holds_every_half)} / {int(tot.lost_donor_loss)} / "
            f"{int(tot.depends_on_flag)} |")
BY_STUDY = "\n".join(rows) + ("\n\nThe one \"lost by donor loss\" claim is Farrell C01 (adapted), counted once per flag "
                              "(sex, PMI) in `claim_flag_categories.tsv`.")
rows = ["| Flag | Studies it splits (tested claims) | Tested claims with an assessable half | Half verdicts (registry rule) | Registry-reproduced / claim-level-reproduced with an assessable half | Smallest p<sub>weaker</sub> | Interactions estimated / assessable / p < 0.05 | Detectable difference (log2, assessable) |",
        "|---|---|---|---|---|---|---|---|"]
for r in sf.itertuples():
    st = r.studies_split if isinstance(r.studies_split, str) and r.studies_split else "none (constant within every study)"
    hv = r.half_verdicts if isinstance(r.half_verdicts, str) else ""
    rows.append(f"| {r.flag} | {st.replace(';', ', ')} | {r.tested_claims_with_assessable_half} | {hv.replace(';', ', ')} | "
                f"{r.reproduced_registry_assessable} / {r.reproduced_claimlevel_assessable} | "
                f"{'' if pd.isna(r.min_random_p_lower) else f'{r.min_random_p_lower:.2f}'} | {r.interactions_estimated} / "
                f"{r.interactions_assessable} / {r.interactions_nominal_p05} | "
                f"{r.mde80_log2_range if isinstance(r.mde80_log2_range, str) else ''} |")
rows.append("| study | not applicable: every claim is tested inside its own study | | | | | | |")
BY_FLAG = "\n".join(rows)

tpl = (HERE / "scripts/report_template_v3.md").read_text()
for k, v in {"LEAD": LEAD, "COUNTS": COUNTS, "BYPAPER": BYPAPER, "FULL": FULL, "S2": S2, "S3": S3, "S6": S6, "S4": S4,
             "BY_STUDY": BY_STUDY, "BY_FLAG": BY_FLAG}.items():
    tpl = tpl.replace("{{" + k + "}}", v)
assert "{{" not in tpl
(HERE / "report.md").write_text(tpl)
print(COUNTS); print(BYPAPER); print(S6)
