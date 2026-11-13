#!/usr/bin/env python3
"""Markdown summary of F4's tables (the numbers only; interpretation is written by hand in REPORT.md).

    python f4_report.py --tables RUN_DIR --out RUN_DIR/report_auto.md
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import pandas as pd

ORDER = ["authors", "azimuth", "f2_mmc", "custom_mmc", "custom_curated", "fable", "clawbio"]
BLIND = {"azimuth", "f2_mmc", "custom_mmc"}
LABEL = {"authors": "Authors", "azimuth": "Azimuth (ours, blind)", "f2_mmc": "MapMyCells F2 (ours, blind)",
         "custom_mmc": "custom MapMyCells (per cell, blind)", "custom_curated": "custom curated",
         "fable": "fable5.1 curated", "clawbio": "clawbio curated"}
CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
           "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal"]
SHORT = {"excitatory_neuron": "Exc", "inhibitory_neuron": "Inh", "astrocyte": "Ast", "oligodendrocyte": "Oli",
         "oligodendrocyte_precursor": "OPC", "microglia": "Mic", "other_myeloid": "Mye", "lymphoid": "Lym",
         "endothelial": "End", "mural": "Mur", "fibroblast": "Fib", "ependymal": "Epe",
         "outside_vocabulary": "outside", "no_label": "no label", "absent": "absent"}
V = {"concordant": "C", "discordant": "D", "inconclusive": "I", "not_comparable": "n/c"}


def f(x, d=3):
    return "–" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"


def ci(lo, hi, d=3):
    if any(v is None or (isinstance(v, float) and math.isnan(v)) for v in (lo, hi)):
        return "[–]"
    return f"[{lo:.{d}f}, {hi:.{d}f}]"


def n(x):
    return "–" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{int(x):,}"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def ordered(sources):
    return [s for s in ORDER if s in set(sources)]


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--tables", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args(argv)
    t = Path(args.tables)
    rd = lambda name: pd.read_csv(t / name, sep="\t")  # noqa: E731
    sm, pc, acc, tr, cr, cov = (rd(x) for x in ("summary_metrics.tsv", "per_class_jaccard.tsv",
                                                 "cell_accounting.tsv", "transitions.tsv",
                                                 "contrasts_vs_authors.tsv", "source_coverage.tsv"))
    info = json.loads((t / "run_info.json").read_text())
    L = [f"# F4 concordance: tables from run `{t.name}`", "",
         f"Generated from the tables in this folder. Input `{info['cells']}` (sha256 {info['cells_sha256'][:12]}…), "
         f"F2 labels: `{info.get('f2_labels')}`. {info['n_cells']:,} cells; sources {', '.join(info['sources'])}; "
         f"{info['n_comparisons']} comparisons. Threshold {info['threshold']} (secondary {info['threshold2']}); "
         f"per-class values suppressed below a union of {info['min_union']} cells.", "",
         "Intervals: `jk` delete-one-donor jackknife (t on Satterthwaite df); `W` Wilson on the effective sample "
         "size (for pooled Jaccard on both-labelled cells, the agreement interval transformed). Verdicts: C "
         "concordant, D discordant, I inconclusive, on the Wilson interval against the threshold.", ""]

    # coverage
    L += ["## 1. What each source labels, per study", ""]
    rows = []
    for _, r in cov.iterrows():
        cls = sum(r[c] for c in CLASSES if c in r)
        rows.append([r["study"], LABEL.get(r["source"], r["source"]), n(r["n_cells"]), n(cls),
                     n(r["outside_vocabulary"]), n(r["no_label"]), n(r["absent"]), r["n_donors"],
                     r["classes_used"].replace("_", " ") if isinstance(r["classes_used"], str) else ""])
    L += [table(["Study", "Source", "Cells", "In a class", "Outside vocabulary", "No label", "Absent", "Donors",
                 "Classes used"], rows), ""]

    # summary vs authors
    def summary_rows(pairs_filter, subsets):
        rows = []
        s = sm[sm["subset"].isin(subsets)]
        for (study, subset, a, b), g in s.groupby(["study", "subset", "source_a", "source_b"], sort=True):
            if not pairs_filter(a, b):
                continue
            g = g.set_index(["denominator", "metric"])
            get = lambda den, m: g.loc[(den, m)] if (den, m) in g.index else None  # noqa: E731
            pj, ka = get("both_labelled", "pooled_jaccard"), get("both_labelled", "kappa")
            pja, aga = get("all_cells", "pooled_jaccard"), get("all_cells", "agreement")
            other = b if a == "authors" else f"{a} vs {b}"
            rows.append([study, subset, LABEL.get(other, other),
                         f"{f(pj['estimate'])} jk{ci(pj['jk_lo'], pj['jk_hi'])} W{ci(pj['wilson_lo'], pj['wilson_hi'])}",
                         f"{f(ka['estimate'])} jk{ci(ka['jk_lo'], ka['jk_hi'])}",
                         f"{f(get('both_labelled', 'ami')['estimate'])}",
                         f"{f(pja['estimate'])} jk{ci(pja['jk_lo'], pja['jk_hi'])}",
                         f"{f(aga['estimate'])}", n(pj["n_cells"]), n(aga["n_cells"]), n(pj["n_donors"])])
        return rows

    head = ["Study", "Subset", "Labelling", "Pooled J, both labelled", "Kappa, both labelled", "AMI",
            "Pooled J, all cells", "Agreement, all cells", "Cells compared", "Cells deposited", "Donors"]
    L += ["## 2. Agreement with the authors, per study", "",
          "Pooled Jaccard and kappa on the cells both label in a shared class; then on all deposited cells, with "
          "a missing label counted as disagreement. Intervals of different labellings on one study share cells "
          "and donors, so compare labellings with section 3, not by overlapping intervals.", ""]
    subs_main = ["all", "fraction=neun_sorted", "fraction=unsorted"]
    L += [table(head, summary_rows(lambda a, b: a == "authors", subs_main)), ""]

    # contrasts
    L += ["## 3. Which labelling agrees best with the authors (paired, same cells)", "",
          "Difference in pooled Jaccard with the authors (X minus Y) on the cells the authors, X and Y all place in "
          "a class all three use; jackknife interval of the difference. `x_higher`: X agrees better.", ""]
    rows = []
    c = cr[(cr["metric"] == "pooled_jaccard")]
    for _, r in c.sort_values(["study", "subset", "denominator", "source_x", "source_y"]).iterrows():
        rows.append([r["study"], r["subset"], r["denominator"], LABEL.get(r["source_x"], r["source_x"]),
                     LABEL.get(r["source_y"], r["source_y"]), f(r["x_estimate"]), f(r["y_estimate"]),
                     f"{f(r['difference'], 4)} {ci(r.get('jk_lo'), r.get('jk_hi'), 4)}", r["reading"],
                     n(r["n_cells"])])
    L += [table(["Study", "Subset", "Denominator", "X", "Y", "J(X, authors)", "J(Y, authors)", "X − Y [jk]",
                 "Reading", "Cells"], rows), ""]

    # per-class matrix vs authors
    L += ["## 4. Per-class Jaccard against the authors (both labelled)", "",
          "Each cell: J, Wilson interval, verdict; `s` suppressed (union under the minimum); `n/c` a class one side "
          "never uses in that study.", ""]
    for (study, subset), g in pc[(pc["source_a"] == "authors") & (pc["denominator"] == "both_labelled")
                                 & pc["subset"].isin(subs_main)].groupby(["study", "subset"]):
        srcs = ordered(g["source_b"].unique())
        rows = []
        for k in CLASSES:
            row = [SHORT[k]]
            seen = False
            for s in srcs:
                r = g[(g["source_b"] == s) & (g["class"] == k)]
                if r.empty:
                    row.append("")
                    continue
                r = r.iloc[0]
                seen = True
                if r["verdict"] == "not_comparable":
                    row.append(f"n/c ({n(r['n_a'])}/{n(r['n_b'])})")
                elif r["suppressed"]:
                    row.append(f"s (∪={n(r['n_union'])})")
                else:
                    row.append(f"{f(r['jaccard'])} {ci(r['wilson_lo'], r['wilson_hi'], 2)} {V[r['verdict']]} "
                               f"(∪={n(r['n_union'])})")
            if seen:
                rows.append(row)
        L += [f"### {study}, {subset}", "", table(["Class"] + [LABEL.get(s, s) for s in srcs], rows), ""]

    # most discordant classes for blind labellings, with transitions
    L += ["## 5. Where blind labels and the authors' disagree most", "",
          "Classes with the lowest Jaccard (both labelled, not suppressed) for our blind labellings against the "
          "authors, with where the authors' cells of that class went and what our cells of that class were "
          "according to the authors (shares of all deposited cells of the class, including cells one side did "
          "not label).", ""]
    sel = pc[(pc["source_a"] == "authors") & pc["source_b"].isin(BLIND) & (pc["denominator"] == "both_labelled")
             & pc["in_shared_set"] & ~pc["suppressed"].astype(bool) & pc["subset"].isin(subs_main)]
    sel = sel.sort_values("jaccard").head(25)
    rows = []
    for _, r in sel.iterrows():
        tt = tr[(tr["study"] == r["study"]) & (tr["subset"] == r["subset"]) & (tr["source_a"] == "authors")
                & (tr["source_b"] == r["source_b"])]
        went = tt[(tt["state_a"] == r["class"]) & (tt["state_b"] != r["class"])].nlargest(3, "n_cells")
        came = tt[(tt["state_b"] == r["class"]) & (tt["state_a"] != r["class"])].nlargest(3, "n_cells")
        rows.append([r["study"], r["subset"], LABEL[r["source_b"]], SHORT[r["class"]],
                     f"{f(r['jaccard'])} {ci(r['wilson_lo'], r['wilson_hi'], 2)}", n(r["n_a"]), n(r["n_b"]),
                     "; ".join(f"{SHORT[x.state_b]} {x.share_of_a:.1%} ({x.n_cells:,})" for x in went.itertuples()),
                     "; ".join(f"{SHORT[x.state_a]} {x.share_of_b:.1%} ({x.n_cells:,})" for x in came.itertuples())])
    L += [table(["Study", "Subset", "Labelling", "Class", "J [W]", "Authors' cells", "Our cells",
                 "Authors' cells went to", "Our cells were, by the authors"], rows), ""]

    # accounting
    L += ["## 6. Cell accounting against the authors (whole study)", ""]
    rows = []
    for (study, b), g in acc[(acc["source_a"] == "authors") & (acc["subset"] == "all")].groupby(["study", "source_b"]):
        tot = g["n_subset_cells"].iloc[0]
        parts = "; ".join(f"{r.status} {r.n_cells:,} ({r.share:.1%})" for r in g.itertuples())
        rows.append([study, LABEL.get(b, b), n(tot), parts])
    L += [table(["Study", "Labelling", "Deposited cells", "Statuses (sum to the deposit)"], rows), ""]

    # GSE263468-style subsets
    other_subsets = sorted(set(sm["subset"]) - set(subs_main))
    if other_subsets:
        L += ["## 7. By fraction and chemistry", ""]
        L += [table(head, summary_rows(lambda a, b: a == "authors", other_subsets)), ""]

    L += ["## 8. Agreement between the other labellings (whole study)", ""]
    L += [table(head, summary_rows(lambda a, b: a != "authors", ["all"])), ""]
    Path(args.out).write_text("\n".join(L))
    print("wrote", args.out)


if __name__ == "__main__":
    main()
