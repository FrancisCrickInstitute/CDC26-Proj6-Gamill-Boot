"""B5 step 06 (local): fill scripts/report_template.md with the tables made by 05_report.py -> report.md."""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
T = HERE / "tables"
frag = (T / "report_fragments.md").read_text()


def section(name):
    a = frag.index(f"## {name}")
    b = frag.find("\n## ", a + 3)
    return frag[a:b if b > 0 else None].split("\n", 1)[1].strip()


V = {"reproduced": "**reproduced**", "direction_only": "direction only", "not_reproduced": "not reproduced",
     "contradicted": "contradicted", "untestable": "untestable"}
f = pd.read_csv(T / "claims_full_data.tsv", sep="\t")
h = pd.read_csv(T / "claims_by_half.tsv", sep="\t")
inter = pd.read_csv(T / "claims_interactions.tsv", sep="\t")
cats = pd.read_csv(T / "claim_flag_categories.tsv", sep="\t")

# full-data table
rows = ["| Claim | Gene | Cells (claim) | Comparison | Donors | log2FC | p | Verdict |", "|---|---|---|---|---|---|---|---|"]
for r in f.sort_values(["study", "claim_id"]).itertuples():
    if r.paper == "nguyen2020":
        d = f"{int(r.n_case)} with both states"
    elif pd.isna(r.n_case):
        d = ""
    else:
        d = f"{int(r.n_case)}/{int(r.n_control)}"
    p = "" if pd.isna(r.p_used) else f"{r.p_used:.2g}{' (nominal)' if r.p_type == 'nominal' else ''}"
    lab = r.claim_cell_type + (" (adapted)" if str(r.label_source).startswith("adapted") else "")
    rows.append(f"| {r.claim_id} | {r.gene} | {lab} | {r.comparison} | {d} | {'' if pd.isna(r.logFC) else f'{r.logFC:+.2f}'} | {p} | {V[r.verdict_full]} |")
FULL = "\n".join(rows)

# per study
order = ["nguyen2020", "chia2025", "farrell2025", "estrella2026", "grubman2019", "rodriguez2025"]
rows = ["| Study (paper) | Claims | Untestable | Tested | Reproduced (full data) | Direction only | Not reproduced / contradicted | Reproduced claims with an assessable half | Tested claims with an assessable half | Flags splitting the study (assessable halves) |",
        "|---|---|---|---|---|---|---|---|---|---|"]
for pp in order:
    g = f[f.paper == pp]
    st = g.study.iloc[0]
    tested = g[g.verdict_full != "untestable"]
    hh = h[(h.study == st) & (h.split == "split")]
    ass = hh[hh.assessable == True]  # noqa: E712
    fl = []
    for flg, gg in hh.groupby("flag"):
        a = gg[gg.assessable == True].half.unique()  # noqa: E712
        fl.append(f"{flg} ({', '.join(a) if len(a) else 'none'})")
    rep = tested[tested.verdict_full == "reproduced"].claim_id
    rows.append(f"| {st} ({pp}) | {len(g)} | {int((g.verdict_full == 'untestable').sum())} | {len(tested)} | {len(rep)} | "
                f"{int((tested.verdict_full == 'direction_only').sum())} | "
                f"{int(tested.verdict_full.isin(['not_reproduced', 'contradicted']).sum())} | "
                f"{ass[ass.claim_id.isin(rep)].claim_id.nunique()} | {ass.claim_id.nunique()} | {'; '.join(fl) if fl else 'none'} |")
tot = f
tt = tot[tot.verdict_full != "untestable"]
rows.append(f"| **All six** | {len(tot)} | {int((tot.verdict_full == 'untestable').sum())} | {len(tt)} | "
            f"{int((tt.verdict_full == 'reproduced').sum())} | {int((tt.verdict_full == 'direction_only').sum())} | "
            f"{int(tt.verdict_full.isin(['not_reproduced', 'contradicted']).sum())} | 0 | "
            f"{h[(h.split == 'split') & (h.assessable == True)].claim_id.nunique()} | |")  # noqa: E712
BY_STUDY = "\n".join(rows)

# per flag
rows = ["| Flag | Studies it splits (tested claims) | Tested claims with an assessable half | Verdicts in assessable halves | Reproduced in full data and assessable | Hold in every assessable half | Lost, explained by donor loss | Depend on the flag | Interactions estimable / nominal p < 0.05 / BH < 0.05 |",
        "|---|---|---|---|---|---|---|---|---|"]
for flg in ["sex", "apoe4", "age", "pmi", "chemistry", "region", "sort", "study"]:
    if flg == "study":
        rows.append("| study | not applicable: every claim is tested inside its own study | | | | | | | |")
        continue
    g = h[(h.flag == flg) & h.claim_id.isin(tt.claim_id)]
    sp = g[g.split == "split"]
    ass = sp[sp.assessable == True]  # noqa: E712
    stud = sp.groupby("study").claim_id.nunique()
    studs = ", ".join(f"{k} ({v})" for k, v in stud.items()) if len(stud) else "none (constant within every study)"
    vc = ass.verdict.value_counts()
    vtxt = ", ".join(f"{V[k].strip('*')} {v}" for k, v in vc.items()) if len(vc) else ""
    c = cats[cats.flag == flg]
    ii = inter[inter.flag == flg]
    est = int(ii.interaction_PValue.notna().sum())
    rows.append(f"| {flg} | {studs} | {ass.claim_id.nunique()} | {vtxt} | "
                f"{ass[ass.verdict_full == 'reproduced'].claim_id.nunique()} | "
                f"{int((c.category == 'holds in every assessable half').sum())} | "
                f"{int(c.category.str.startswith('lost').sum())} | {int(c.category.str.startswith('depends').sum())} | "
                f"{est} / {int((ii.interaction_PValue < 0.05).sum())} / {int((ii.interaction_BH < 0.05).sum())} |")
BY_FLAG = "\n".join(rows)

# interactions with nominal p < 0.05
rows = []
for r in inter[inter.interaction_PValue < 0.05].sort_values("interaction_PValue").itertuples():
    cc = dict(x.rsplit(":", 1) for x in r.cell_counts.split(";"))
    d = f"{cc.get('female:case')}/{cc.get('female:control')}, {cc.get('male:case')}/{cc.get('male:control')}"
    fr = f[f.claim_id == r.claim_id].iloc[0]
    rows.append(f"| {r.claim_id} ({fr.gene}, {fr.claim_cell_type}, {fr.comparison}) | {r.flag} | {d} | {r.interaction_log2FC:+.2f} | {r.interaction_PValue:.2g} | {r.interaction_BH:.2f} |")
INTER = "\n".join(rows)

# exploratory Nguyen
fx = pd.read_csv(sorted((T / "nemo").glob("full_results_explore_min3_*.tsv"))[0], sep="\t")
hx = pd.read_csv(sorted((T / "nemo").glob("half_results_explore_min3_*.tsv"))[0], sep="\t")
ix = pd.read_csv(sorted((T / "nemo").glob("interaction_results_explore_min3_*.tsv"))[0], sep="\t")
mp = pd.read_csv(T / "claim_mapping.tsv", sep="\t").set_index("claim_id")
rows = ["| Claim | Gene | State vs Homeostatic | Donors | log2FC | FDR | Verdict | APOE4 carriers (3 donors) | No APOE4 (3 donors) | Interaction (p) |",
        "|---|---|---|---|---|---|---|---|---|---|"]
for r in fx.itertuples():
    hc = hx[(hx.claim_id == r.claim_id) & (hx.half == "e4_carrier")]
    hn = hx[(hx.claim_id == r.claim_id) & (hx.half == "no_e4")]

    def cell(x):
        if not len(x):
            return "not assessable"
        x = x.iloc[0]
        return f"{V[x.verdict]}; random {x.random_share_reproduced:.2f}, p<sub>weaker</sub> {x.random_p_lower:.2f}"
    ir = ix[ix.claim_id == r.claim_id]
    it = "" if not len(ir) or pd.isna(ir.iloc[0].interaction_log2FC) else f"{ir.iloc[0].interaction_log2FC:+.2f} ({ir.iloc[0].interaction_PValue:.2g}){' weak' if isinstance(ir.iloc[0].note, str) else ''}"
    rows.append(f"| {r.claim_id} | {mp.loc[r.claim_id, 'gene']} | {mp.loc[r.claim_id, 'case']} | {int(r.n_case)} | {r.logFC:+.2f} | {r.FDR:.2g} | {V[r.verdict]} | {cell(hc)} | {cell(hn)} | {it} |")
EXPLORE = "\n".join(rows)

tpl = (HERE / "scripts/report_template.md").read_text()
out = (tpl.replace("{{LEAD}}", section("LEAD TABLE (compact)")).replace("{{BY_STUDY}}", BY_STUDY)
       .replace("{{BY_FLAG}}", BY_FLAG).replace("{{FULL}}", FULL).replace("{{INTER}}", INTER)
       .replace("{{EXPLORE}}", EXPLORE))
(HERE / "report.md").write_text(out)
print(BY_STUDY); print(); print(BY_FLAG); print(); print(INTER)
