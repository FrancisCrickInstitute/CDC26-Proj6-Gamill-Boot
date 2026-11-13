"""Section 7, published claims (B5): do the 59 registered claims hold in each half of each flag?

Reads B5's tables (analyses/metadata_sensitivity_claims/tables/): claims_full_data.tsv, claims_by_half.tsv,
claims_interactions.tsv, claim_mapping.tsv, summary_by_study.tsv, claim_mapping_exploratory.tsv and
nemo/full_results_explore_min3_nguyen.tsv (post hoc, outside every count).
Writes figures 7.1-7.2, tables 7.1-7.4, values s7.*, and build/verdicts/B5.tsv for the summary.
"""
from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch

import rstyle as S
from rcommon import (MIN_DONORS, Values, analysis_dir, build_root, tables_of, f_num, f_p, f_range, fig_block, figures_dir,
                     file_stem, frag, included, pending_block, read_tsv, table_block, words_list)

KEY = "B5"
D = analysis_dir("metadata_sensitivity_claims")
T = tables_of("B5")
P = {n: T / f"{n}.tsv" for n in ["claims_full_data", "claims_by_half", "claims_interactions", "claim_mapping",
                                 "summary_by_study", "claim_mapping_exploratory", "counts_side_by_side_v2"]}
REPORT_MD = D / "report.md"
P_EXPL = T / "nemo" / "full_results_explore_min3_nguyen.tsv"

STUDY_PAPER = {}
FLAG_COLS = [("sex", "female"), ("sex", "male"), ("apoe4", "e4_carrier"), ("apoe4", "no_e4"),
             ("age", "ge_median"), ("age", "lt_median"), ("pmi", "ge_median"), ("pmi", "lt_median"),
             ("chemistry", None), ("region", None), ("sort", None)]
V_NORM = {"reproduced": "reproduced", "direction_only": "direction only", "not_reproduced": "not reproduced",
          "contradicted": "contradicted", "untestable": "untestable"}
PAPER_LABEL = {"nguyen2020": "Nguyen 2020", "chia2025": "Chia 2025", "farrell2025": "Farrell 2025",
               "estrella2026": "Estrella 2026", "grubman2019": "Grubman 2019", "rodriguez2025": "Rodriguez-Rodriguez 2025"}


PLOT: list[dict] = []


def write_plotdata():
    out = build_root() / "plotdata"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(PLOT).to_csv(out / "s7.tsv", sep="\t", index=False)


def load():
    f = read_tsv(P["claims_full_data"])
    if "verdict_full" not in f.columns:  # version 2: registry rule in verdict_registry, tier, claim-level rule
        f["verdict_full"] = f["verdict_registry"]
        ru = f["reason_untestable"].astype(object)
        f["reason_full"] = ru.where(ru.notna(), f["reason"].astype(object)) if "reason" in f.columns else ru
    f["v"] = f["verdict_full"].map(V_NORM)
    f["adapted"] = f["label_source"].fillna("").str.startswith("adapted") | \
        (f["status"].fillna("") == "adapted" if "status" in f.columns else False)
    # reproduced only at the registry's uncorrected threshold: the claim's p is nominal and its BH FDR misses alpha
    if "tier" in f.columns:
        f["nominal_only"] = (f["v"] == "reproduced") & f["tier"].fillna("").str.startswith("nominal")
        f["genome_wide"] = (f["v"] == "reproduced") & f["tier"].fillna("").str.startswith("genome-wide")
    else:
        f["nominal_only"] = (f["v"] == "reproduced") & (f["p_type"] == "nominal") & ~(f["FDR"] < f["alpha"])
        f["genome_wide"] = (f["v"] == "reproduced") & ~f["nominal_only"]
    h = read_tsv(P["claims_by_half"])
    i = read_tsv(P["claims_interactions"])
    if "interaction_BH" not in i.columns and "interaction_BH_assessable" in i.columns:
        i["interaction_BH"] = i["interaction_BH_assessable"]
    if "interaction_assessable" not in i.columns:
        i["interaction_assessable"] = True
    i["interaction_assessable"] = i["interaction_assessable"].astype(str).str.lower() == "true"
    m = read_tsv(P["claim_mapping"])
    return f, h, i, m


def claim_order(f):
    order = ["GSE303823", "GSE287652", "GSE327289", "GSE284141", "GSE138852", "GSE243292"]
    f = f.copy()
    f["_s"] = f["study"].map({s: k for k, s in enumerate(order)})
    f["_v"] = f["v"].map({"reproduced": 0, "direction only": 1, "not reproduced": 2, "contradicted": 2,
                          "untestable": 3})
    return f.sort_values(["_s", "_v", "claim_id"])


def short_claim(r):
    cid = r["claim_id"].split("_")[-1]
    ct = str(r["claim_cell_type"])
    comp = str(r["comparison"]).replace(" vs ", " v ").replace("preclinical AD", "precl. AD")
    s = f"{cid} {r['gene']} · {ct} · {comp}"
    return s if len(s) <= 52 else s[:51] + "…"


# ------------------------------------------------------------------------------------------------ figures
def fig_grid(f, h):
    f = claim_order(f)
    rows = []
    for st, g in f.groupby("study", sort=False):
        paper = g["paper"].iloc[0]
        rows.append(("header", f"{PAPER_LABEL.get(paper, paper)} ({st}): {len(g)} claims", None))
        for _, r in g.iterrows():
            q = r.get("qualification", None)
            rows.append(("claim", short_claim(r) + (" (adapted)" if r["adapted"] else "")
                         + (" †S6" if isinstance(q, str) and "S6" in q else ""), r))
    n = len(rows)
    ncol = 1 + len(FLAG_COLS)
    fig = plt.figure(figsize=(S.TEXT_WIDTH_IN, 0.1 * n + 1.3))
    ax = fig.add_axes([0.42, 0.09, 0.56, 0.84])
    cell_h = 1.0
    for yi, (kind, label, r) in enumerate(rows):
        if kind == "header":
            ax.text(-0.55, yi, label, ha="right", va="center", fontsize=6.2, fontweight="bold",
                    transform=ax.transData, clip_on=False)
            continue
        ax.text(-0.55, yi, label, ha="right", va="center", fontsize=5.4, clip_on=False)
        # full data
        v = r["v"]
        assert (f["claim_id"] == r["claim_id"]).sum() == 1
        PLOT.append({"figure": "claims-grid", "claim_id": r["claim_id"], "flag": "full", "half": "", "y": yi,
                     "row_label": label, "plotted_verdict": v, "plotted_share": float("nan")})
        fc = S.CLAIM_COLOURS.get(v, "#FFFFFF")
        hatch = "////" if r["nominal_only"] else ""
        ax.add_patch(plt.Rectangle((-0.5, yi - 0.5), 1, cell_h, facecolor=fc, edgecolor="white", linewidth=0.5,
                                   hatch=hatch))
        if r["nominal_only"]:
            ax.text(0, yi, "nom.", ha="center", va="center", fontsize=4.6, color="white", fontweight="bold")
        hc = h[h["claim_id"] == r["claim_id"]]
        for j, (flag, half) in enumerate(FLAG_COLS, start=1):
            x = j
            if v == "untestable":
                ax.add_patch(plt.Rectangle((x - 0.5, yi - 0.5), 1, cell_h, facecolor=S.CLAIM_COLOURS["untestable"],
                                           edgecolor="white", linewidth=0.5, alpha=0.55))
                continue
            hf = hc[hc["flag"] == flag]
            split = hf["split"].iloc[0] if len(hf) else "not recorded"
            if split == "not recorded":
                ax.add_patch(plt.Rectangle((x - 0.5, yi - 0.5), 1, cell_h, facecolor="white", edgecolor="#E0E0E0",
                                           linewidth=0.3, hatch="...."))
                continue
            if split.startswith("no split"):
                ax.add_patch(plt.Rectangle((x - 0.5, yi - 0.5), 1, cell_h, facecolor="white", edgecolor="#C8C8C8",
                                           linewidth=0.3, hatch="\\\\\\\\"))
                continue
            hh = hf[hf["half"] == half]
            assert len(hh) <= 1, f"{r['claim_id']} {flag} {half}: more than one row"
            if not len(hh):
                ax.add_patch(plt.Rectangle((x - 0.5, yi - 0.5), 1, cell_h, facecolor="white", edgecolor="#E0E0E0",
                                           linewidth=0.3))
                continue
            q = hh.iloc[0]
            if not bool(q["assessable"]):
                ax.add_patch(plt.Rectangle((x - 0.5, yi - 0.5), 1, cell_h, facecolor=S.CLAIM_COLOURS["not assessable"],
                                           edgecolor="white", linewidth=0.5))
                ax.text(x, yi, f"{int(q['n_case'])}/{int(q['n_control'])}" if np.isfinite(q["n_control"]) else
                        f"{int(q['n_case'])}", ha="center", va="center", fontsize=4.4, color="#777777")
                continue
            hv = V_NORM.get(q["verdict"], q["verdict"])
            PLOT.append({"figure": "claims-grid", "claim_id": r["claim_id"], "flag": flag, "half": half, "y": yi,
                         "row_label": label, "plotted_verdict": hv,
                         "plotted_share": q["random_share_reproduced"]})
            ax.add_patch(plt.Rectangle((x - 0.5, yi - 0.5), 1, cell_h, facecolor=S.CLAIM_COLOURS[hv],
                                       edgecolor="white", linewidth=0.5))
            ax.text(x, yi, f"{q['random_share_reproduced']:.2f}".lstrip("0"), ha="center", va="center", fontsize=4.6,
                    color=S.CLAIM_TEXT_COLOUR[hv])
    ax.set_xlim(-0.5, ncol - 0.5)
    ax.set_ylim(n - 0.5, -0.5)
    ax.set_yticks([])
    short = {"female": "F", "male": "M", "e4_carrier": "ε4+", "no_e4": "ε4−", "ge_median": "≥ med.",
             "lt_median": "< med."}
    heads = ["Full\ndata"] + [f"{S.FLAG_LABELS[fl]}\n{short[hf]}" if hf else
                              {"chemistry": "Chem-\nistry", "region": "Region", "sort": "Sort"}[fl]
                              for fl, hf in FLAG_COLS]
    ax.set_xticks(range(ncol), heads, fontsize=5.4)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    for k in (0.5, 2.5, 4.5, 6.5, 8.5):
        ax.axvline(k, color="black", linewidth=0.6)
    handles = [S.claim_patch(v) for v in ["reproduced", "direction only", "not reproduced", "contradicted"]]
    handles += [Patch(facecolor=S.CLAIM_COLOURS["reproduced"], hatch="////", edgecolor="white",
                      label="reproduced at the uncorrected threshold only (nom.)"),
                Patch(facecolor=S.CLAIM_COLOURS["untestable"], alpha=0.55, label="untestable claim"),
                Patch(facecolor=S.CLAIM_COLOURS["not assessable"], label=f"half not assessable (< {MIN_DONORS} donors "
                                                                          f"of a group; donors shown)"),
                Patch(facecolor="white", edgecolor="#AAAAAA", hatch="\\\\\\\\", label="flag constant within the study"),
                Patch(facecolor="white", edgecolor="#AAAAAA", hatch="....", label="flag not recorded in the study")]
    fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=5.8, bbox_to_anchor=(0.5, 0.0),
               handlelength=1.4, columnspacing=1.0)
    stem = S.save(fig, figures_dir() / file_stem("fig", "claims-grid"))
    fig_block("claims-grid", stem,
              "The 59 published claims, in the full data and in each half of each flag. First column: the claim's "
              "verdict in the full data, within its own study (donor pseudobulk, edgeR quasi-likelihood; paired "
              "within donors for state-against-reference claims); hatched 'nom.': reproduced only at the registry's "
              "uncorrected threshold, not after Benjamini-Hochberg correction. Other columns: the verdict in each "
              "assessable half, with the share of 200 random subsets of the same numbers of case and control donors "
              "(drawn from the claim's donors regardless of the flag) in which the claim is reproduced. Pale grey: "
              f"the half has fewer than {MIN_DONORS} donors of a group (case/control donors shown); hatched: the flag "
              "is constant within the study, so it cannot split the claim; dotted: not recorded there. Units: donors "
              "(GSE138852: pooled libraries). †S6: Chia claims whose DLB/PDD donors hold striatal-like tissue that "
              "the AD and control donors lack (B5 sensitivity S6). Source: B5 `claims_full_data.tsv`, "
              "`claims_by_half.tsv` (per-study "
              "prepared objects of the custom team, authors' own labels; 'adapted': authors' clusters named by our "
              "Azimuth labels).", [P["claims_full_data"], P["claims_by_half"]])


def fig_summary(f, h):
    f = claim_order(f)
    studies = list(dict.fromkeys(f["study"]))
    cats = [("reproduced (corrected)", S.CLAIM_COLOURS["reproduced"], ""),
            ("reproduced (uncorrected only)", S.CLAIM_COLOURS["reproduced"], "////"),
            ("direction only", S.CLAIM_COLOURS["direction only"], ""),
            ("not reproduced", S.CLAIM_COLOURS["not reproduced"], ""),
            ("contradicted", S.CLAIM_COLOURS["contradicted"], ""),
            ("untestable", S.CLAIM_COLOURS["untestable"], "")]

    def cat(r):
        if r["v"] == "reproduced":
            return "reproduced (uncorrected only)" if r["nominal_only"] else "reproduced (corrected)"
        return r["v"]
    f = f.assign(cat=f.apply(cat, axis=1))
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 2.6), gridspec_kw={"wspace": 0.9,
                                                                                 "width_ratios": [1.1, 1]})
    ax = axes[0]
    ys = np.arange(len(studies))
    left = np.zeros(len(studies))
    for name, col, hatch in cats:
        vals = np.array([int(((f["study"] == s) & (f["cat"] == name)).sum()) for s in studies])
        ax.barh(ys, vals, left=left, color=col, hatch=hatch, edgecolor="white", linewidth=0.4, label=name,
                height=0.7)
        for y, v0, l0 in zip(ys, vals, left):
            if v0:
                ax.text(l0 + v0 / 2, y, str(v0), ha="center", va="center", fontsize=5.8,
                        color="white" if name.startswith("reproduced") else "black")
        left += vals
    ax.set_yticks(ys, [f"{PAPER_LABEL.get(f[f.study == s]['paper'].iloc[0], s)}\n{s}" for s in studies],
                  fontsize=6.2)
    ax.set_ylim(len(studies) - 0.5, -0.5)
    ax.set_xlabel("Claims")
    ax.set_title("Full data, per study", fontsize=7.5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.25), ncol=2, fontsize=5.8)
    S.panel_label(ax, "a", x=-0.42)
    # per flag: tested claims with 0, 1 or 2 assessable halves; or flag cannot split
    ax = axes[1]
    tested = f[f["v"] != "untestable"]["claim_id"]
    flags = ["sex", "apoe4", "age", "pmi", "chemistry", "region", "sort"]
    groups = [("2 assessable halves", "#004488"), ("1 assessable half", "#6699CC"),
              ("split, no assessable half", S.CLAIM_COLOURS["not assessable"]),
              ("flag constant within study", "#FFFFFF"), ("flag not recorded", "#F7F7F7")]
    counts = {g: [] for g, _ in groups}
    for fl in flags:
        x = h[(h["flag"] == fl) & (h["claim_id"].isin(tested))]
        per = x.groupby("claim_id").agg(split=("split", "first"), n_ass=("assessable", lambda s: int(s.sum())))
        counts["2 assessable halves"].append(int((per["n_ass"] == 2).sum()))
        counts["1 assessable half"].append(int((per["n_ass"] == 1).sum()))
        counts["split, no assessable half"].append(int(((per["split"] == "split") & (per["n_ass"] == 0)).sum()))
        counts["flag constant within study"].append(int(per["split"].str.startswith("no split").sum()))
        counts["flag not recorded"].append(int((per["split"] == "not recorded").sum()))
    yl = np.arange(len(flags))
    left = np.zeros(len(flags))
    for g, col in groups:
        vals = np.array(counts[g])
        ax.barh(yl, vals, left=left, color=col, edgecolor="#999999" if col in ("#FFFFFF", "#F7F7F7") else "white",
                linewidth=0.4, label=g, height=0.7, hatch="\\\\\\\\" if g == "flag constant within study" else
                ("...." if g == "flag not recorded" else ""))
        for y, v0, l0 in zip(yl, vals, left):
            if v0:
                ax.text(l0 + v0 / 2, y, str(v0), ha="center", va="center", fontsize=5.8,
                        color="white" if col == "#004488" else "black")
        left += vals
    ax.set_yticks(yl, [S.FLAG_LABELS[x] for x in flags], fontsize=6.5)
    ax.set_ylim(len(flags) - 0.5, -0.5)
    ax.set_xlabel(f"Tested claims ({len(tested)})")
    ax.set_title("Which flags can split a tested claim", fontsize=7.5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.25), ncol=2, fontsize=5.8)
    S.panel_label(ax, "b", x=-0.25)
    stem = S.save(fig, figures_dir() / file_stem("fig", "claims-summary"))
    fig_block("claims-summary", stem,
              "How much of the claims test could be done. (a) The 59 claims by study and full-data verdict; "
              "'uncorrected only': reproduced at the registry's nominal threshold (P < 0.05) but not after "
              "Benjamini-Hochberg correction. (b) For each flag, the tested claims by how many of their two halves "
              f"hold at least {MIN_DONORS} donors of each group: chemistry, region and sort are constant within every "
              "study, so they never split a claim. Counts, no intervals. Source: B5 `claims_full_data.tsv`, "
              "`claims_by_half.tsv`.", [P["claims_full_data"], P["claims_by_half"]])
    return counts, flags


# ------------------------------------------------------------------------------------------------ tables
def table_headline(f, h, i):
    hs = h[h["split"] == "split"].copy()
    fi = f.set_index("claim_id")
    rows = []
    for (cid, flag), g in hs.groupby(["claim_id", "flag"], sort=False):
        r = fi.loc[cid]
        cells = []
        for _, q in g.sort_values("half").iterrows():
            lab = S.HALF_LABELS.get(q["half"], q["half"])
            n = f"{int(q['n_case'])}/{int(q['n_control'])}" if np.isfinite(q["n_control"]) else f"{int(q['n_case'])}"
            if not bool(q["assessable"]):
                cells.append(f"{lab} ({n}): not assessable")
            else:
                cells.append(f"{lab} ({n}): {V_NORM[q['verdict']]}; random {q['random_share_reproduced']:.2f} "
                             f"reproduce, p(weaker) {f_num(q['random_p_lower'], 2)}")
        it = i[(i["claim_id"] == cid) & (i["flag"] == flag)]
        if len(it) and np.isfinite(it["interaction_log2FC"].iloc[0]):
            x = it.iloc[0]
            mde = f"; detectable ≥ {f_num(x['mde80_log2'], 1)}" if "mde80_log2" in x and np.isfinite(x["mde80_log2"]) else ""
            if x["interaction_assessable"]:
                itxt = f"{f_num(x['interaction_log2FC'], 2, True)} (p {f_p(x['interaction_PValue'])}; BH " \
                       f"{f_p(x['interaction_BH'])}{mde})"
            else:
                itxt = f"not assessable (a cell < 3 donors): {f_num(x['interaction_log2FC'], 2, True)}{mde}"
        else:
            itxt = "not estimable (no donor in a cell)"
        full = V_NORM[r["verdict_full"]] + (" (uncorrected threshold only)" if r["nominal_only"] else "")
        if isinstance(r.get("qualification", None), str) and "S6" in r["qualification"]:
            full += "; †S6 striatal tissue in DLB/PDD donors"
        rows.append({"Claim": cid + (" (adapted)" if r["adapted"] else ""),
                     "Gene, cells, comparison": f"{r['gene']}, {r['claim_cell_type']}, {r['comparison']}",
                     "Full data": full, "Flag": S.FLAG_LABELS[flag],
                     "Half 1": cells[0] if cells else "", "Half 2": cells[1] if len(cells) > 1 else "",
                     "Interaction log2FC, half 2 − half 1": itxt,
                     "_o": (0 if r["v"] == "reproduced" else 1, r["study"], cid, flag)})
    t = pd.DataFrame(rows).sort_values("_o").drop(columns="_o")
    table_block("claims-headline", t, "Claims: every tested claim in each flag that splits its study.",
                [P["claims_by_half"], P["claims_interactions"], P["claims_full_data"]], landscape=True, small=True,
                notes="Half: case/control donors (state claims: donors), verdict in the half, share of 200 matched "
                      "random subsets (same case and control numbers, drawn from all the claim's donors) that "
                      "reproduce the claim, and p(weaker): the share of those subsets whose evidence for the claim "
                      "is as weak as the half's or weaker (small: the half did worse than losing donors explains). "
                      "Half order is alphabetical by level (female, male; ε4 carrier, no ε4; ≥ median, < median). "
                      "Interaction: difference in log2 fold change between the halves in a model of all the claim's "
                      "donors (edgeR QL); p nominal, BH over the estimable interaction tests; 'weak': a flag-by-group "
                      "cell has fewer than 3 donors. Claims reproduced in the full data first. Grubman 2019's tested "
                      "claims do not appear: no flag split its six pooled libraries in B5's flag table.",
                widths=[16, 30, 18, 7, 40, 40, 26])


def table_summary(f, h, i, V):
    rows = []
    tested = f[f["v"] != "untestable"]
    for st, g in claim_order(f).groupby("study", sort=False):
        gt = g[g["v"] != "untestable"]
        hh = h[(h["study"] == st) & (h["claim_id"].isin(gt["claim_id"]))]
        splitting = sorted(hh[hh["split"] == "split"]["flag"].unique())
        ass = hh[hh["assessable"] == True]  # noqa: E712
        rows.append({"Study (paper)": f"{st} ({PAPER_LABEL.get(g['paper'].iloc[0], '')})", "Claims": len(g),
                     "Untestable": int((g["v"] == "untestable").sum()), "Tested": len(gt),
                     "Reproduced, corrected": int(((g["v"] == "reproduced") & ~g["nominal_only"]).sum()),
                     "Reproduced, uncorrected only": int(g["nominal_only"].sum()),
                     "Direction only": int((g["v"] == "direction only").sum()),
                     "Not reproduced": int((g["v"] == "not reproduced").sum()),
                     "Contradicted": int((g["v"] == "contradicted").sum()),
                     "Tested claims with an assessable half": ass["claim_id"].nunique(),
                     "Reproduced claims with an assessable half":
                         ass[ass["claim_id"].isin(g[g["v"] == "reproduced"]["claim_id"])]["claim_id"].nunique(),
                     "Flags splitting the study": ", ".join(S.FLAG_LABELS[x] for x in splitting) or "none"})
    t = pd.DataFrame(rows)
    tot = {c: (int(t[c].sum()) if t[c].dtype.kind in "iu" else "") for c in t.columns}
    tot["Study (paper)"] = "All six studies"
    t = pd.concat([t, pd.DataFrame([tot])], ignore_index=True)
    table_block("claims-summary", t, "Claims: summary per study.",
                [P["claims_full_data"], P["claims_by_half"], P["summary_by_study"]], landscape=True,
                notes="Reproduced: claimed direction, p below the claim's threshold and |log2FC| above its minimum "
                      "(team skill `ad-sc-claim-reproducer`). 'Corrected': the claim's p is BH-adjusted, or its BH "
                      "FDR also passes; 'uncorrected only': the registry's criterion for that claim is a nominal p "
                      "and the BH FDR does not pass. Direction only: claimed direction, threshold not met. A half is "
                      f"assessable with at least {MIN_DONORS} donors of each compared group. Counts include the three "
                      "Farrell 2025 claims tested in adapted form (authors' clusters named by our Azimuth labels).",
                widths=[26, 6, 8, 6, 9, 9, 8, 8, 8, 10, 10, 22])
    # values
    V["n_claims"] = str(len(f))
    V["n_tested"] = str(len(tested))
    V["n_untestable"] = str(int((f["v"] == "untestable").sum()))
    V["n_tested_authors"] = str(int((~tested["adapted"]).sum()))
    V["n_adapted"] = str(int(tested["adapted"].sum()))
    rep = f[f["v"] == "reproduced"]
    V["n_reproduced"] = str(len(rep))
    V["reproduced_studies"] = words_list(sorted({f"{PAPER_LABEL[p]} ({s})" for p, s in zip(rep["paper"], rep["study"])}))
    V["n_reproduced_studies"] = str(rep["study"].nunique())
    V["n_reproduced_adapted"] = str(int(rep["adapted"].sum()))
    no = rep[rep["nominal_only"]]
    V["n_nominal_only"] = str(len(no))

    def nm(cid):
        q = f.set_index("claim_id").loc[cid, "qualification"] if "qualification" in f.columns else None
        base = cid.replace("2025_", " ").replace("chia", "Chia").replace("rodriguez", "Rodriguez-Rodriguez") \
            .replace("farrell", "Farrell")
        return base + (" (striatal tissue in DLB/PDD donors, S6)" if isinstance(q, str) and "S6" in q else "")
    V["nominal_only_list"] = words_list([nm(c) for c in no["claim_id"]])
    qual = f[f["qualification"].fillna("").str.contains("S6")] if "qualification" in f.columns else f.iloc[0:0]
    V["s6_qualified"] = words_list([c.split("_")[-1] for c in qual["claim_id"]]) or "none"
    V["nominal_only_fdr_range"] = f_range(no["FDR"], 2)
    by = no.groupby("paper").size()
    V["nominal_only_by_paper"] = words_list([f"{n} {PAPER_LABEL[p]}" for p, n in by.items()])
    V["n_reproduced_corrected"] = str(len(rep) - len(no))
    V["n_genome_wide"] = str(int(rep["genome_wide"].sum()))
    V["genome_wide_list"] = words_list([c.replace("2025_", " ").replace("rodriguez", "Rodriguez-Rodriguez")
                                        .replace("farrell", "Farrell") for c in rep[rep["genome_wide"]]["claim_id"]])
    if "verdict_claimlevel" in f.columns:
        V["n_claimlevel"] = str(int((f["verdict_claimlevel"] == "reproduced").sum()))
    V["reproduced_corrected_list"] = words_list([c.split("_")[-1] for c in rep[~rep["nominal_only"]]["claim_id"]])
    V["n_direction_only"] = str(int((f["v"] == "direction only").sum()))
    V["n_not_reproduced"] = str(int((f["v"] == "not reproduced").sum()))
    V["n_contradicted"] = str(int((f["v"] == "contradicted").sum()))
    ass = h[h["assessable"] == True]  # noqa: E712
    V["n_rep_with_assessable_half"] = str(ass[ass["claim_id"].isin(rep["claim_id"])]["claim_id"].nunique())
    V["n_assessable_halves"] = str(len(ass))
    V["n_assessable_claims"] = str(ass["claim_id"].nunique())
    held = ass["verdict"].isin(["reproduced", "direction_only"])
    V["n_assessable_direction_held"] = str(int(held.sum()))
    V["assessable_studies"] = words_list(sorted(ass["study"].unique()))
    V["min_p_weaker"] = f_num(ass["random_p_lower"].min(), 2)
    V["random_share_range"] = f"{ass['random_share_reproduced'].min() * 100:.0f}% to " \
                              f"{ass['random_share_reproduced'].max() * 100:.0f}%"
    V["n_assessable_reproduced"] = str(int((ass["verdict"] == "reproduced").sum()))
    # the studies with reproduced claims: what the sex split leaves
    for st in sorted(rep["study"].unique()):
        x = h[(h["study"] == st) & (h["flag"] == "sex") & (h["claim_id"].isin(rep["claim_id"]))]
        V[f"sex_split_{st}"] = words_list(sorted({f"{S.HALF_LABELS[r.half]} {int(r.n_case)}/{int(r.n_control)}"
                                                   for r in x.itertuples()}))
        others = h[(h["study"] == st) & (h["flag"] != "sex") & (h["claim_id"].isin(rep["claim_id"]))]
        V[f"other_flags_{st}"] = words_list(sorted({f"{S.FLAG_LABELS[r.flag]} ({r.split})"
                                                     for r in others.itertuples()}))
    V["n_other_splits_rep"] = str(int((h[(h["claim_id"].isin(rep["claim_id"])) & (h["flag"] != "sex")]["split"]
                                       == "split").sum()))
    # chemistry, region, sort
    crs = h[h["flag"].isin(["chemistry", "region", "sort"]) & h["claim_id"].isin(tested["claim_id"])]
    V["n_crs_split"] = str(int((crs["split"] == "split").sum()))
    # interactions
    est = i[i["interaction_PValue"].notna()]
    ia = est[est["interaction_assessable"]]
    V["n_int_rows"] = str(len(i))
    V["n_int_estimable"] = str(len(est))
    V["n_int_assessable"] = str(len(ia))
    V["int_assessable_desc"] = words_list(sorted({f"{r.claim_id.split('_')[0]} by {S.FLAG_LABELS[r.flag].lower()}"
                                                  for r in ia.itertuples()}))
    V["n_int_nominal"] = str(int((ia["interaction_PValue"] < 0.05).sum()))
    V["n_int_bh"] = str(int((ia["interaction_BH"] < 0.05).sum()))
    if "mde80_log2" in ia.columns and len(ia):
        V["int_mde_range"] = f_range(ia["mde80_log2"], 1)
    else:
        V["int_mde_range"] = "not available"
    # the reproduced claims: which can be split, and what their halves show
    rep_ids = f[f["v"] == "reproduced"]["claim_id"]
    hr = h[h["claim_id"].isin(rep_ids) & (h["assessable"] == True)]  # noqa: E712
    V["rep_split_list"] = words_list(sorted(set(hr["claim_id"])))
    V["rep_split_halves_reproduced"] = str(int((hr["verdict"] == "reproduced").sum()))
    V["rep_split_n_halves"] = str(len(hr))
    V["rep_split_random_share"] = f_range(hr["random_share_reproduced"] * 100, 0) + "%" if len(hr) else "–"
    V["rep_split_p_weaker"] = f_range(hr["random_p_lower"], 2) if len(hr) else "–"
    V["n_rep_unsplittable"] = str(len(rep_ids) - hr["claim_id"].nunique())
    return t


def table_untestable(f, m, V):
    u = f[f["v"] == "untestable"].copy()

    def reason_group(r):
        s = str(r["reason_full"])
        if "fewer than 3 donors" in s:
            return "too few donors with enough nuclei in a group or reference state"
        if "deposited no cell-type labels" in s:
            return "no deposited labels, and no author cluster could be named"
        if "AD-specific" in s or "cannot be formed" in s:
            return "subcluster present in essentially one condition"
        if "UNMAPPED" in s or "unmapped" in s:
            return "subpopulation not mapped in the registry"
        return "other"
    u["group"] = u.apply(reason_group, axis=1)
    rows = []
    for g, x in u.groupby("group", sort=False):
        rows.append({"Reason": g, "Claims": len(x),
                     "Which": ", ".join(c.replace("_", " ") for c in x["claim_id"]),
                     "Detail (B5)": x["reason_full"].iloc[0] if x["reason_full"].nunique() == 1 else
                     " / ".join(dict.fromkeys(x["reason_full"]))})
    t = pd.DataFrame(rows)
    table_block("claims-untestable", t, "Claims: the untestable claims and why.", [P["claims_full_data"],
                                                                                    P["claim_mapping"]],
                notes="Reasons as B5 recorded them for each claim (`claims_full_data.tsv`, `claim_mapping.tsv`). A "
                      "donor enters a comparison with at least 10 nuclei in the group; a comparison needs at least "
                      "3 donors per group. Subtypes were never inferred from the claimed marker genes.",
                widths=[26, 6, 40, 70])
    for g, x in u.groupby("group"):
        key = {"too few donors with enough nuclei in a group or reference state": "few_donors",
               "no deposited labels, and no author cluster could be named": "no_labels",
               "subcluster present in essentially one condition": "one_condition",
               "subpopulation not mapped in the registry": "unmapped"}.get(g, "other")
        V[f"untestable_{key}"] = str(len(x))
        V[f"untestable_{key}_which"] = words_list([c.replace("_", " ") for c in x["claim_id"]])


def table_scenarios(V):
    """The reproduced counts under both rules, primary and post hoc sensitivity analyses (B5 version 2)."""
    import re
    p = P["counts_side_by_side_v2"]
    if not p.exists():
        return
    c = read_tsv(p)
    show = pd.DataFrame({
        "Analysis": c["analysis"], "Tested of registered": [f"{t} of {r}" for t, r in zip(c["tested"], c["registered"])],
        "Reproduced, registry rule": c["reproduced_registry_rule"],
        "… of which uncorrected tier only": c["of_which_nominal_tier"],
        "Reproduced, claim-level rule (review)": c["reproduced_claim_level_rule"],
        "Direction only (registry)": c["direction_only_registry"],
        "Against the claim (registry)": c["against_claim_registry"]})
    holm = re.search(r"Holm instead of BH,\s*(\d+) of\s*(\d+)", REPORT_MD.read_text()) if REPORT_MD.exists() else None
    note_holm = (f" With Holm instead of BH in the claim-level rule, B5's report gives {holm.group(1)} of "
                 f"{holm.group(2)} for the primary analysis (stated in its report, not in its tables).") if holm else ""
    table_block("claims-scenarios", show, "Claims: how many reproduce depends on the rule and the analysis "
                "(B5 version 2).", [p, REPORT_MD], notes=(
                    "Registry rule (primary): claimed direction, the claim's own p below its threshold (BH-adjusted, "
                    "or nominal where the registry says so) and |log2FC| above its minimum. Claim-level rule (the "
                    "reviewer's): the claim gene's one-sided p, BH-corrected across the tested claims. Every "
                    "sensitivity analysis (S2 to S5) was chosen after the primary results were seen: S2 adds sex as "
                    "a covariate for Chia; S3 uses DESeq2 for Rodriguez-Rodriguez, as the paper did; S4 keeps one "
                    "library per Estrella donor (removing the controls' second, other-batch library); S5 lowers the "
                    "nucleus floor to 2, which makes every claim testable; S6a adds each donor's striatal fraction as a covariate "
                    "for the Chia DLB/PDD claims, S6b keeps only DLB/PDD donors with less than 20% striatal tissue." + note_holm),
                widths=[26, 10, 10, 10, 12, 10, 10])
    prim = c[c["analysis"].str.startswith("Primary")].iloc[0]
    V["sc_tested"] = str(int(prim["tested"]))
    V["sc_claimlevel"] = str(int(prim["reproduced_claim_level_rule"]))
    V["sc_against"] = str(int(prim["against_claim_registry"]))
    V["sc_registry_range"] = f_range(c["reproduced_registry_rule"], 0)
    V["sc_claimlevel_range"] = f_range(c["reproduced_claim_level_rule"], 0)
    V["holm"] = f"{holm.group(1)} of {holm.group(2)}" if holm else "not stated"


def table_s6(V):
    p = T / "sensitivity_chia_striatal_v3.tsv"
    if not p.exists():
        return
    x = read_tsv(p)
    f = read_tsv(P["claims_full_data"]).set_index("claim_id")
    rows = []
    for cid, g in x.groupby("claim_id", sort=False):
        r = f.loc[cid]
        row = {"Claim": cid, "Gene, cells, comparison": f"{r['gene']}, {r['claim_cell_type']}, {r['comparison']}",
               "Primary: log2FC, p, verdict": f"{f_num(r['logFC'], 2, True)}, p {f_p(r['p_used'])}, "
                                               f"{V_NORM.get(r['verdict_registry'], r['verdict_registry'])}"}
        for k, (_, q) in enumerate(g.iterrows()):
            lab = "S6a (striatal covariate)" if str(q["analysis"]).startswith("S6a") else "S6b (< 20% striatal)"
            row[lab] = (f"{f_num(q['logFC'], 2, True)}, p {f_p(q['p_used'])}, {V_NORM.get(q['verdict'], q['verdict'])}"
                        if np.isfinite(q["logFC"]) else f"untestable ({q['note']})")
        rows.append(row)
    t = pd.DataFrame(rows)
    table_block("claims-s6", t, "Claims: the Chia 2025 DLB/PDD claims with the striatal tissue taken into account "
                "(B5 sensitivity S6, post hoc).", [p, P["claims_full_data"]],
                notes="GSE303823's DLB and PDD donors hold striatal (medium-spiny-like) nuclei that its AD and control "
                      "donors lack, although all are recorded as prefrontal cortex (B3's check). S6a adds each "
                      "donor's striatal fraction as a covariate; S6b keeps only DLB/PDD donors with less than 20% "
                      "striatal tissue. Verdicts under the registry rule; p as the registry's criterion (nominal for "
                      "Chia).", widths=[16, 30, 22, 24, 24])
    c = read_tsv(P["counts_side_by_side_v2"])
    for tag in ("S6a", "S6b"):
        y = c[c["analysis"].str.startswith(tag)]
        if len(y):
            y = y.iloc[0]
            V[f"{tag}_counts"] = f"{int(y['reproduced_registry_rule'])} of {int(y['tested'])} (registry rule), " \
                                 f"{int(y['reproduced_claim_level_rule'])} (claim-level rule)"


def exploratory_values(V):
    if P_EXPL.exists():
        e = read_tsv(P_EXPL)
        V["expl_n"] = str(len(e))
        V["expl_reproduced"] = str(int((e["verdict"] == "reproduced").sum()))
        V["expl_reproduced_list"] = words_list([c.replace("_", " ") for c in e[e["verdict"] == "reproduced"]["claim_id"]])
    else:
        V["expl_n"] = V["expl_reproduced"] = "not available"
        V["expl_reproduced_list"] = "not available"
    mx = read_tsv(P["claim_mapping_exploratory"]) if P["claim_mapping_exploratory"].exists() else None
    V["expl_floor_note"] = "3 nuclei" if mx is not None and mx["note"].str.contains("3-cell floor").any() else ""


def sex_source_values(V):
    p = T / "donors.tsv" if (T / "donors.tsv").exists() else D / "tables" / "donors.tsv"
    d = read_tsv(p, dtype=str)
    inf = d[d["sex_source"].fillna("").str.contains("inferred", case=False)]
    V["sex_inferred_studies"] = words_list(sorted(inf["study"].unique()))
    V["n_sex_inferred_studies"] = str(inf["study"].nunique())


def write_verdicts(f, h, i):
    rep = f[f["v"] == "reproduced"]["claim_id"]
    tested = f[f["v"] != "untestable"]["claim_id"]
    rows = []
    for flag in ["sex", "apoe4", "age", "pmi", "chemistry", "region", "sort"]:
        x = h[(h["flag"] == flag) & h["claim_id"].isin(tested)]
        ass = x[x["assessable"] == True]  # noqa: E712
        nrep = ass[ass["claim_id"].isin(rep)]["claim_id"].nunique()
        if (x["split"] == "split").sum() == 0:
            cat, det = "not separable", "constant within every study"
        else:
            # B5's conclusion: the flag question cannot be answered with these claims. A reproduced claim with an
            # assessable half that fails there as often as matched random subsets do carries no evidence either way.
            cat = "not assessable"
            det = f"cannot be answered: {nrep} of {len(rep)} reproduced claims splittable" + (
                f" (reproduced in {int((ass[ass['claim_id'].isin(rep)]['verdict'] == 'reproduced').sum())} of "
                f"{len(ass[ass['claim_id'].isin(rep)])} halves; random subsets of that size reproduce it in "
                f"{ass[ass['claim_id'].isin(rep)]['random_share_reproduced'].max() * 100:.0f}% or fewer)" if nrep else "")
        rows.append({"analysis": KEY, "pool": "excGSE263468", "flag": flag, "flag_detail": flag, "category": cat,
                     "detail": det, "partial": 0})
    rows.append({"analysis": KEY, "pool": "excGSE263468", "flag": "study", "flag_detail": "study",
                 "category": "not assessable", "detail": "n/a: each claim is tested in its own study", "partial": 0})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)


def main():
    V = Values("s7")
    if not included(KEY):
        frag("s7_body", pending_block(KEY))
        V.write()
        return
    f, h, i, m = load()
    fig_grid(f, h)
    fig_summary(f, h)
    table_headline(f, h, i)
    table_summary(f, h, i, V)
    table_untestable(f, m, V)
    table_scenarios(V)
    table_s6(V)
    sex_source_values(V)
    write_verdicts(f, h, i)
    write_plotdata()
    frag("s7_body", "")
    V.write()


if __name__ == "__main__":
    main()
