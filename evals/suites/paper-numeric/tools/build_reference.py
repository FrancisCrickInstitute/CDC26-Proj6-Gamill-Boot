"""Build machine-readable ground-truth tables from the published papers.

    python build_reference.py --out <case>/reference MAIN

MAIN is the main checkout that holds `papers/results/` and `evaluation/reference/`. For each dataset the script writes, into
`<out>/<GSE>/`, whichever of these files the published material
supports, plus a `SOURCES.md` that says where every number came from:

    samples.csv               sample,group
    cells_per_sample.csv      sample,n_cells
    cells_total.csv           n_cells,source
    clusters.csv              level,n_clusters,source
    composition_per_sample.csv sample,cell_type,n_cells
    composition_total.csv     cell_type,n_cells,fraction
    markers.csv               cell_type,gene,rank
    label_map.csv             side,label,major_class

Only published numbers are written. Values that exist only in the paper text are hard-coded below,
each with a comment naming the ground-truth row (`ground_truth.md` section C) or the paper passage.
Nothing is summed into a new published-looking figure: a pooled count is left empty when the paper
prints only per-sample or per-group counts. Cross-checks (per-sample sums against printed totals)
are reported, not forced.
"""

from __future__ import annotations

import argparse
import io
import re
import subprocess
import sys
from pathlib import Path

import openpyxl
import pandas as pd

# Every table this script writes; one it no longer builds for a dataset is removed on the next run.
GENERATED = (
    "samples.csv",
    "cells_per_sample.csv",
    "cells_total.csv",
    "clusters.csv",
    "composition_per_sample.csv",
    "composition_total.csv",
    "markers.csv",
    "subcluster_markers.csv",
    "label_map.csv",
)
TOP4_REF = "origin/cell-types-top4-datasets:papers/results/meta_data/cell_types/cell_types_top4.tsv"

MAJOR_CLASSES = {
    "Excitatory",
    "Inhibitory",
    "Astrocyte",
    "Oligodendrocyte",
    "OPC",
    "Microglia",
    "Endothelial",
    "Mural",
    "Fibroblast",
    "Ependymal",
    "T cell",
    "Other immune",
    "Neuron",
    "Unassigned",
}
MARKER_TOP_N = 50


# --------------------------------------------------------------------------------------------
# Output helper
# --------------------------------------------------------------------------------------------


class Dataset:
    """Collects the tables, sources and checks for one GSE and writes them."""

    def __init__(self, gse: str, title: str):
        self.gse = gse
        self.title = title
        self.tables: dict[str, pd.DataFrame] = {}
        self.sources: dict[str, list[str]] = {}
        self.label_map: dict[str, tuple[str, str]] = {}  # label -> (major_class, reason)
        self.judgement: list[str] = []
        self.not_built: dict[str, str] = {}
        self.checks: list[str] = []

    def add(self, name: str, df: pd.DataFrame, *source_lines: str) -> None:
        self.tables[name] = df.reset_index(drop=True)
        self.sources[name] = list(source_lines)

    def skip(self, name: str, reason: str) -> None:
        self.not_built[name] = reason

    def labels(self, mapping: dict[str, str], reason: str = "") -> None:
        for label, major in mapping.items():
            if major not in MAJOR_CLASSES:
                raise ValueError(f"{self.gse}: {label!r} -> {major!r} is not an allowed major class")
            self.label_map[label] = (major, reason)

    def check(self, what: str, got, expected) -> bool:
        ok = got == expected
        line = f"{'OK' if ok else 'MISMATCH'}: {what}: {got} vs {expected}"
        self.checks.append(line)
        return ok

    def note(self, line: str) -> None:
        self.checks.append(f"NOTE: {line}")

    def write(self, out_root: Path) -> None:
        out = out_root / self.gse
        used = set()
        for name in ("composition_per_sample.csv", "composition_total.csv", "markers.csv", "subcluster_markers.csv"):
            if name in self.tables:
                used |= set(self.tables[name]["cell_type"].astype(str))
        missing = sorted(used - set(self.label_map))
        if missing:
            raise ValueError(f"{self.gse}: labels without a major class: {missing}")
        if used:
            lm = pd.DataFrame(
                [("paper", lab, self.label_map[lab][0]) for lab in sorted(used, key=_natural_key)],
                columns=["side", "label", "major_class"],
            )
            reasons = sorted({r for lab, (_, r) in self.label_map.items() if lab in used and r})
            self.add(
                "label_map.csv",
                lm,
                "Every paper label used in composition_per_sample.csv, composition_total.csv "
                "and markers.csv, mapped to the harness major classes.",
                *reasons,
            )

        # Checked above before anything is touched; files written by hand (sample_map.csv, the agent rows of
        # label_map.csv) are kept.
        out.mkdir(parents=True, exist_ok=True)
        if "label_map.csv" in self.tables and (out / "label_map.csv").is_file():
            agent = pd.read_csv(out / "label_map.csv")
            self.tables["label_map.csv"] = pd.concat([self.tables["label_map.csv"], agent[agent["side"] == "agent"]])
        for name in GENERATED:
            if name not in self.tables and name != "label_map.csv":
                (out / name).unlink(missing_ok=True)
        for name, df in self.tables.items():
            df.to_csv(out / name, index=False)

        lines = [
            f"# {self.gse}: {self.title}",
            "",
            (
                "Written by `tools/build_reference.py`. Every number below is published by the "
                "authors; nothing was clustered, annotated or estimated here."
            ),
            "",
        ]
        lines += ["## Files", ""]
        order = [
            "samples.csv",
            "cells_per_sample.csv",
            "cells_total.csv",
            "clusters.csv",
            "composition_per_sample.csv",
            "composition_total.csv",
            "markers.csv",
            "label_map.csv",
        ]
        for name in order:
            if name not in self.tables:
                continue
            lines.append(f"### `{name}` ({len(self.tables[name])} rows)")
            lines.append("")
            lines += [f"- {s}" for s in self.sources[name]]
            lines.append("")
        if self.not_built:
            lines += ["## Not built", ""]
            lines += [f"- `{k}`: {v}" for k, v in self.not_built.items()]
            lines.append("")
        if self.judgement:
            lines += ["## Judgement calls", ""]
            lines += [f"- {j}" for j in self.judgement]
            lines.append("")
        if self.checks:
            lines += ["## Cross-checks", ""]
            lines += [f"- {c}" for c in self.checks]
            lines.append("")
        (out / "SOURCES.md").write_text("\n".join(lines))

    def summary(self) -> str:
        files = ", ".join(f"{k}={len(v)}" for k, v in self.tables.items())
        bad = [c for c in self.checks if c.startswith("MISMATCH")]
        return f"{self.gse}: {files}\n  " + ("\n  ".join(bad) if bad else "all checks OK")


def _natural_key(s: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(s))]


def ranked_markers(
    df: pd.DataFrame, label_col: str, gene_col: str, lfc_col: str, padj_col: str, label_fmt=lambda x: str(x)
) -> pd.DataFrame:
    """Significant (adj p < 0.05) up-regulated genes per label, ranked by descending logFC."""
    sig = df[(df[padj_col] < 0.05) & (df[lfc_col] > 0)].copy()
    sig["cell_type"] = sig[label_col].map(label_fmt)
    sig = sig.sort_values(["cell_type", lfc_col], ascending=[True, False], kind="mergesort")
    sig["rank"] = sig.groupby("cell_type").cumcount() + 1
    sig = sig[sig["rank"] <= MARKER_TOP_N]
    out = sig.rename(columns={gene_col: "gene"})[["cell_type", "gene", "rank"]].reset_index(drop=True)
    order = sorted(range(len(out)), key=lambda i: (_natural_key(out.at[i, "cell_type"]), out.at[i, "rank"]))
    return out.iloc[order]


def md_table_after(path: Path, heading: str) -> pd.DataFrame:
    """Parse the first Markdown table after the line containing `heading`.

    The header is the first row whose second cell is "1" (sample columns 1..15); bold and <br>
    markup is stripped. Returns a frame indexed by the first column.
    """
    lines = path.read_text().splitlines()
    start = next(i for i, l in enumerate(lines) if heading in l)
    rows, seen = [], False
    for l in lines[start + 1 :]:
        if l.startswith("|"):
            seen = True
            if re.fullmatch(r"\|(\s*-+\s*\|)+", l.strip()):
                continue
            cells = [re.sub(r"<br>|\*|<u>|</u>", "", c).strip() for c in l.strip().strip("|").split("|")]
            rows.append(cells)
        elif seen and l.strip():
            break
    h = next(i for i, r in enumerate(rows) if len(r) > 1 and r[1] == "1")
    header = rows[h]
    body = [r for r in rows[h + 1 :] if len(r) == len(header)]
    df = pd.DataFrame(body, columns=header).set_index(header[0])
    return df


def top4_tsv(main: Path) -> pd.DataFrame | None:
    try:
        txt = subprocess.run(
            ["git", "-C", str(main), "show", TOP4_REF], check=True, capture_output=True, text=True
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    df = pd.read_csv(io.StringIO(txt), sep="\t", dtype=str)
    df["short"] = df["cell_type_label"].str.split(" / ").str[-1].str.strip()
    return df


# --------------------------------------------------------------------------------------------
# GSE138852 Grubman et al. 2019
# --------------------------------------------------------------------------------------------


def grubman(main: Path) -> Dataset:
    ds = Dataset("GSE138852", "Grubman et al. 2019, Nat Neurosci 22:2087 (entorhinal cortex)")
    xlsx = main / "papers/results/papers_and_sup/GSE138852/41593_2019_539_MOESM3_ESM.xlsx"

    # samples: Supplementary Table 1 lists two donors per 10x library. Two libraries were discarded
    # for neuronal enrichment (paper Methods "Nuclei isolation"); ED Fig. 2a shows them to be
    # AD7_AD8 and Ct7_Ct8 (ground_truth.md step 3), leaving 6 AD + 6 control individuals.
    st1 = pd.read_excel(xlsx, sheet_name="Supplementary Table 1", header=1)
    st1 = st1[st1["Case#"].notna() & st1["Case#"].astype(str).str.contains("donor")]
    excluded = ("AD7_AD8", "Ct7_Ct8")
    kept = st1[~st1["Case#"].str.startswith(excluded)]
    samples = pd.DataFrame({"sample": kept["Case#"].str.strip(), "group": kept["Diagnosis"].str.strip()})
    ds.check(
        "individuals after library exclusion (paper: n = 6 per group)",
        samples["group"].value_counts().to_dict(),
        {"AD": 6, "Control": 6},
    )
    ds.add(
        "samples.csv",
        samples,
        "`41593_2019_539_MOESM3_ESM.xlsx`, sheet `Supplementary Table 1`, columns `Case#` and "
        "`Diagnosis`; rows for libraries AD7_AD8 and Ct7_Ct8 dropped.",
        "IDs are the authors' `<library> donor <1|2>` strings. vireo separates the two donors of a "
        "library but cannot say which clinical donor is which (paper Methods), so per-cell donor "
        "identity is not published.",
    )
    ds.judgement.append(
        "Which two libraries were discarded is not named in the text (\"one Alzheimer's disease run and "
        'one control run"); AD7_AD8 and Ct7_Ct8 are the neuron-rich libraries in ED Fig. 2a, as read in '
        "ground_truth.md step 3."
    )

    # cells_total: paper abstract and Results ("we obtained 13,214 cells"); GT R1.
    ds.add(
        "cells_total.csv",
        pd.DataFrame(
            [{"n_cells": 13214, "source": "paper abstract and Results: 13,214 high-quality nuclei after QC (GT R1)"}]
        ),
        "Paper abstract and Results, first section (GT R1). 14,876 before QC.",
    )

    # clusters: six a priori cell types (Results, first section). There was no global clustering;
    # the 43 subclusters (31 in the six cell types) come from per-cell-type subclustering (GT R17).
    ds.add(
        "clusters.csv",
        pd.DataFrame(
            [
                {
                    "level": "major",
                    "n_clusters": 6,
                    "source": "Results: six a priori cell types (microglia, astrocytes, neurons, OPCs, oligodendrocytes, "
                    "endothelial cells), plus hybrid and unidentified classes",
                }
            ]
        ),
        'Paper Results, first section; Methods "Cell type identification".',
    )
    ds.judgement.append(
        "`cluster` level omitted: labels are per cell (BRETIGEA module scores), no global clustering is "
        "described. Per-cell-type subclustering gave 5+8+6+6+4+2 = 31 subclusters in the six types "
        "(Results) and 43 including unidentified u1-u7 and hybrid h1-h5 (GT R17); this is not a global "
        "cluster count."
    )

    # composition_total: paper Methods "Cell type identification" (paper.md line 357), GT R3:
    # "Overall, we obtained 449 microglia, 2,171 astrocytes, 656 neurons, 7,432 oligodendrocytes,
    # 1,078 OPCs, 98 endothelial cells, 925 unidentified cells, and 405 hybrid cells."
    # Labels are the authors' codes from Supplementary Tables 2 and 9 (mg, astro, neuron, oligo,
    # OPC, endo, unID, hybrid).
    comp = {"mg": 449, "astro": 2171, "neuron": 656, "oligo": 7432, "OPC": 1078, "endo": 98, "unID": 925, "hybrid": 405}
    ds.add(
        "composition_total.csv",
        pd.DataFrame([{"cell_type": k, "n_cells": v, "fraction": None} for k, v in comp.items()]),
        'Counts: paper Methods "Cell type identification" (GT R3). Fraction left empty: the '
        "percentages in GT R3 are computed by the GT author, not printed in the paper.",
        "Labels are the authors' codes (Supplementary Table 2 legend: \"microglia (labelled mg, "
        'n = 449)" etc.; `unID` and `hybrid` from Supplementary Table 9).',
    )
    ds.check("composition_total sum vs cells_total", sum(comp.values()), 13214)
    raw = pd.read_excel(xlsx, sheet_name="Supplementary Table 2", header=None)
    legend = str(raw.iloc[0, 0])
    legend_n = {
        m.group(1): int(m.group(2).replace(",", "")) for m in re.finditer(r"labelled (\w+), n = ([\d,]+)", legend)
    }
    ds.check("ST2 legend counts vs paper text", legend_n, {k: comp[k] for k in legend_n})

    ds.skip(
        "composition_per_sample.csv",
        "no per-individual or per-library counts are published. Supplementary Table 5f gives "
        "counts per condition x cell type x sex (e.g. AD_astro_Female 235), not per sample.",
    )
    ds.skip("cells_per_sample.csv", "not published per individual or per library.")

    # markers: Supplementary Table 2, novel cell-type markers (logFC > 2, FDR < 0.01, not in BRETIGEA).
    st2 = pd.read_excel(xlsx, sheet_name="Supplementary Table 2", header=5)
    st2 = st2[st2["group"].notna()]
    mk = ranked_markers(st2, "group", "geneID", "logFC", "FDR")
    ds.add(
        "markers.csv",
        mk,
        "`41593_2019_539_MOESM3_ESM.xlsx`, sheet `Supplementary Table 2` (header row 6), columns "
        "`group`, `geneID`, `logFC`, `FDR`; all 91 rows (FDR < 0.01, logFC > 2 by construction); "
        "rank = descending logFC within group (the table is not strictly ordered by logFC).",
        "These are the authors' *novel* markers: genes already in the BRETIGEA marker sets were "
        "excluded by design, so canonical markers (e.g. AQP4, MBP) are absent.",
    )
    ds.skip(
        "markers.csv (subclusters)",
        "Supplementary Table 9 (subcluster-specific DEGs) is restricted to GWAS genes, so it is "
        "not a marker table and is not used.",
    )

    ds.labels(
        {"mg": "Microglia", "astro": "Astrocyte", "oligo": "Oligodendrocyte", "OPC": "OPC", "endo": "Endothelial"}
    )
    ds.labels(
        {"neuron": "Neuron"},
        "`neuron` -> Neuron: the paper does not split excitatory and "
        "inhibitory neurons at the cell-type level (BRETIGEA neuron set).",
    )
    ds.labels(
        {"unID": "Unassigned", "hybrid": "Unassigned"},
        "`unID` and `hybrid` -> Unassigned: low-scoring and two-type (possible doublet) cells.",
    )
    return ds


# --------------------------------------------------------------------------------------------
# GSE243292 Nguyen et al. 2020 (corrected supplement 2023)
# --------------------------------------------------------------------------------------------


def nguyen(main: Path, tsv: pd.DataFrame | None) -> Dataset:
    ds = Dataset("GSE243292", "Nguyen et al. 2020, Acta Neuropathol 140:477 (+ 2023 correction)")
    sup = main / "papers/results/GSE243292/nguyen-2020-amyloid-responsive-microglia/supplement.md"
    ref = main / "evaluation/reference/GSE243292"
    samples_ids = [str(i) for i in range(1, 16)]

    # samples: corrected Table S1 (first 15 rows are the snRNA-seq cases, AT score column).
    lines = sup.read_text().splitlines()
    s1_start = next(i for i, l in enumerate(lines) if "Table S1. snRNA-seq sample demographics" in l)
    groups = {}
    for l in lines[s1_start:]:
        m = re.match(r"\|(\d+)\|", l)
        if m:
            cells = l.strip().strip("|").split("|")
            groups[cells[0]] = cells[8]
        if len(groups) == 15:
            break
    samples = pd.DataFrame({"sample": samples_ids, "group": [groups[s] for s in samples_ids]})
    donors = pd.read_csv(ref / "donors.csv", dtype=str)
    ds.check(
        "Table S1 AT score vs evaluation/reference donors.csv", samples["group"].tolist(), donors["atscore"].tolist()
    )
    ds.add(
        "samples.csv",
        samples,
        "`supplement.md`, corrected Table S1 (columns `Sample Number`, `AT score`); the 15 rows with "
        "an snRNA-seq mark. Groups are the paper's AT scores (A-T-, A+T-, A+T+).",
    )

    # cells_per_sample: corrected Table S2, row AFTER QC.
    s2 = md_table_after(sup, "Table S2. Number of nuclei before and after quality control")
    after = s2.loc[next(i for i in s2.index if i.startswith("AFTER"))]
    cps = pd.DataFrame({"sample": samples_ids, "n_cells": [int(after[s]) for s in samples_ids]})
    ds.add(
        "cells_per_sample.csv",
        cps,
        "`supplement.md`, corrected Table S2, row `AFTER QC` (post-QC, before consensus annotation).",
    )
    ds.check("Table S2 AFTER QC per-sample sum vs printed SUM", int(cps["n_cells"].sum()), int(after["SUM"]))

    # cells_total: 131,239 after QC (Table S2; GT R2); 122,606 after consensus annotation (Table S3; GT R5).
    ds.add(
        "cells_total.csv",
        pd.DataFrame(
            [
                {
                    "n_cells": 131239,
                    "source": "corrected Table S2 AFTER QC SUM (GT R2); 122,606 remain after consensus annotation "
                    "(Table S3 SUM, GT R5) and 8,633 are NONE",
                }
            ]
        ),
        "Corrected Table S2 (GT R2). The alternative published total, 122,606 annotated nuclei, is "
        "in the `source` cell.",
    )
    ds.check("cells_total vs cells_per_sample sum", 131239, int(cps["n_cells"].sum()))

    # clusters: "seven cell type clusters emerged at the optimum DESC resolution" (Results; GT R5).
    ds.add(
        "clusters.csv",
        pd.DataFrame([{"level": "major", "n_clusters": 7, "source": "Results: seven cell types (GT R5, Table S3)"}]),
        'Paper Results; Methods "Cell type annotation" (GT R5).',
    )
    ds.judgement.append(
        "`cluster` level omitted: the DESC scan gave 8 to 16 clusters over 15 resolutions (GT R3) and "
        "labels come from a consensus across all of them; no single cluster count is published. The "
        "microglia re-clustering gave 7 subclusters at resolution 0.8 (GT R8); that is a subset "
        "clustering, kept out of `clusters.csv`."
    )

    # composition: corrected Table S3 (major types incl. NONE) and Table S4 (microglial subclusters).
    s3 = md_table_after(sup, "Table S3. Number of nuclei by cell types across samples")
    s4 = md_table_after(sup, "Table S4. Number of nuclei in microglia subpopulations across samples")
    s3_types = [t for t in s3.index if t != "SUM"]
    s4_types = [t for t in s4.index if t != "SUM"]
    rows = []
    for s in samples_ids:
        for t in s3_types:
            if t == "MICROGLIA":
                continue  # replaced by its Table S4 subclusters (finest published label)
            rows.append((s, t, int(s3.at[t, s])))
        for t in s4_types:
            rows.append((s, t, int(s4.at[t, s])))
    cps_comp = pd.DataFrame(rows, columns=["sample", "cell_type", "n_cells"])
    ds.add(
        "composition_per_sample.csv",
        cps_comp,
        "`supplement.md`, corrected Table S3 (rows ASTROCYTE ... NONE, columns 1-15) and corrected "
        "Table S4 (rows HOMEOSTATIC ... EX_MICROGLIA, columns 1-15). The MICROGLIA row of Table S3 "
        "is replaced by its seven Table S4 subclusters, which sum to it in every sample.",
        "NONE (nuclei failing the consensus annotation, removed by the authors) is kept so each "
        "sample sums to its Table S2 AFTER QC count.",
    )

    tot_rows = [{"cell_type": t, "n_cells": int(s3.at[t, "SUM"]), "fraction": None} for t in s3_types]
    ds.add(
        "composition_total.csv",
        pd.DataFrame(tot_rows),
        "`supplement.md`, corrected Table S3, column `SUM`, rows ASTROCYTE ... NONE (major level; "
        "the microglial subcluster totals are in Table S4 `SUM` and roll up to MICROGLIA = 3,982).",
        "Fraction left empty: the percentages in GT R5 are computed by the GT author, not printed.",
    )

    # checks
    for s in samples_ids:
        by_s = cps_comp[cps_comp["sample"] == s]["n_cells"].sum()
        ds.check(f"sample {s}: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC", int(by_s), int(after[s]))
        ds.check(
            f"sample {s}: Table S4 sum vs Table S3 MICROGLIA",
            int(sum(int(s4.at[t, s]) for t in s4_types)),
            int(s3.at["MICROGLIA", s]),
        )
    annotated = sum(int(s3.at[t, "SUM"]) for t in s3_types if t != "NONE")
    ds.check("Table S3 annotated total vs printed SUM row total", annotated, int(s3.at["SUM", "SUM"]))
    ref_counts = pd.read_csv(ref / "cell_type_counts.csv", dtype={"sampleID": str}).set_index("sampleID")
    colmap = {
        "Astrocyte": "ASTROCYTE",
        "Endothelial": "ENDOTHELIAL",
        "Inhibitory": "INHIBITORY NEURON",
        "Excitatory": "EXCITATORY NEURON",
        "Microglia": "MICROGLIA",
        "Oligodendrocyte": "OLIGODENDROCYTE",
        "OPC": "OLI PROGENITOR",
    }
    diff = [(s, c) for s in samples_ids for c, t in colmap.items() if int(ref_counts.at[s, c]) != int(s3.at[t, s])]
    ds.check("Table S3 vs evaluation/reference/GSE243292/cell_type_counts.csv (cells differing)", diff, [])
    if tsv is not None:
        sub = tsv[tsv["gse"] == "GSE243292"].set_index("short")
        diff = []
        for t in [*s3_types, *s4_types]:
            if t in sub.index:
                total = int(s3.at[t, "SUM"]) if t in s3_types else int(s4.at[t, "SUM"])
                if total != int(sub.at[t, "n_cells"]):
                    diff.append(t)
        ds.check("Table S3/S4 SUM columns vs cell_types_top4.tsv (labels differing)", diff, [])

    ds.skip(
        "markers.csv",
        "no marker table is in the sources: the supplement prints canonical markers only as figure "
        "axes (Fig. S3a), and the DEG lists (Data S2) are not in `papers_and_sup/GSE243292`.",
    )

    ds.labels(
        {
            "ASTROCYTE": "Astrocyte",
            "ENDOTHELIAL": "Endothelial",
            "INHIBITORY NEURON": "Inhibitory",
            "EXCITATORY NEURON": "Excitatory",
            "MICROGLIA": "Microglia",
            "OLIGODENDROCYTE": "Oligodendrocyte",
            "OLI PROGENITOR": "OPC",
            "HOMEOSTATIC": "Microglia",
            "MOTILE": "Microglia",
            "ARM": "Microglia",
            "DYSTROPHIC": "Microglia",
        }
    )
    ds.labels({"NONE": "Unassigned"}, "`NONE` -> Unassigned: nuclei failing the 15-resolution consensus.")
    ds.labels(
        {"OLI_MICROGLIA": "Microglia", "AST_MICROGLIA": "Microglia", "EX_MICROGLIA": "Microglia"},
        "`OLI_MICROGLIA`, `AST_MICROGLIA`, `EX_MICROGLIA` -> Microglia: they are subclusters of the "
        "3,982 MICROGLIA nuclei that the authors removed as probable doublets with another lineage "
        "(GT R9); mapping them to Microglia keeps the roll-up equal to Table S3 MICROGLIA.",
    )
    ds.judgement.append(
        "Astrocyte subpopulations (protoplasmic 7,153, fibrous 4,184, two doublet clusters) are from a "
        "companion paper (Dai et al. 2023) that re-filters astrocytes to 15,529 and gives no per-sample "
        "counts; they are not used."
    )
    return ds


# --------------------------------------------------------------------------------------------
# GSE284141 Farrell et al. 2025
# --------------------------------------------------------------------------------------------


def farrell(main: Path, tsv: pd.DataFrame | None) -> Dataset:
    ds = Dataset("GSE284141", "Farrell et al. 2025, Acta Neuropathol 149:49 (frontal cortex BA10)")
    xlsx = main / "papers/results/papers_and_sup/GSE284141/401_2025_2889_MOESM3_ESM.xlsx"
    sheet = "Cell cluster ID + nuclei number"
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)  # 105 MB: read one sheet lazily
    rows = [r for r in wb[sheet].iter_rows(values_only=True)]
    wb.close()
    header = [str(v).replace("\xa0", " ").strip() if v is not None else None for v in rows[0]]
    donor_cols = [i for i, h in enumerate(header) if h and re.fullmatch(r"(HA|EOAD|DSAD)\d+", h)]
    donors = [header[i] for i in donor_cols]
    clusters, totals = [], None
    for r in rows[1:]:
        if isinstance(r[0], (int, float)) and r[1]:
            clusters.append((int(r[0]), str(r[1]).strip(), [int(r[i]) for i in donor_cols]))
        elif r[0] and "Total" in str(r[0]):
            totals = [int(r[i]) for i in donor_cols]

    samples = pd.DataFrame({"sample": donors, "group": [re.match(r"[A-Z]+", d).group() for d in donors]})
    ds.add(
        "samples.csv",
        samples,
        f"`401_2025_2889_MOESM3_ESM.xlsx` (Supplementary Information 2), sheet `{sheet}`, header row "
        "(donor columns HA1-HA4, EOAD1-EOAD4, DSAD1-DSAD8; non-breaking spaces stripped). Group = "
        "the ID prefix: HA healthy ageing, EOAD early-onset AD, DSAD Down syndrome-AD.",
    )
    ds.check(
        "donors per group (paper: 4 HA, 4 EOAD, 8 DSAD)",
        samples["group"].value_counts().to_dict(),
        {"DSAD": 8, "HA": 4, "EOAD": 4},
    )

    cps = pd.DataFrame({"sample": donors, "n_cells": totals})
    ds.add("cells_per_sample.csv", cps, "Same sheet, row `Total nulciei collected` (sic).")

    ds.add(
        "cells_total.csv",
        pd.DataFrame(
            [
                {
                    "n_cells": 89649,
                    "source": 'Results: "we recovered a total of 89,649 nuclei across all samples" (GT R1)',
                }
            ]
        ),
        "Paper Results (GT R1).",
    )
    ds.check("cells_total vs per-donor totals sum", 89649, int(cps["n_cells"].sum()))

    ds.add(
        "clusters.csv",
        pd.DataFrame(
            [
                {
                    "level": "cluster",
                    "n_clusters": 38,
                    "source": 'Results: "38 molecularly unique clusters" (GT R2); SI2 lists clusters 0-37',
                }
            ]
        ),
        "Paper Results (GT R2); Supplementary Information 2 cluster IDs 0-37.",
    )
    ds.check("clusters in SI2 vs 38", len(clusters), 38)
    ds.judgement.append(
        "`major` level omitted: the paper never states a number of major classes. The text enumerates "
        "10 classes covering 37 clusters (8 Exc, 4 Inh, 13 Olig, 2 Micro, 4 Astro, 2 OPC, endothelial, "
        "T cell, fibroblast, pericyte); SI2 adds an 11th, `Smooth.musc` (830 nuclei), never named in the "
        "text."
    )

    comp = pd.DataFrame(
        [(d, name, counts[j]) for _, name, counts in clusters for j, d in enumerate(donors)],
        columns=["sample", "cell_type", "n_cells"],
    )
    ds.add(
        "composition_per_sample.csv",
        comp,
        "Same sheet, rows clusters 0-37 (column `ID` = cluster name), donor columns; long format.",
    )
    for d, t in zip(donors, totals):
        ds.check(f"{d}: cluster sum vs printed total", int(comp.loc[comp["sample"] == d, "n_cells"].sum()), t)
    ds.skip(
        "composition_total.csv",
        "the authors print nuclei per cluster per donor only; no pooled per-cluster or per-class "
        "count or fraction is published (pooled values in GT R4 and the top-4 tables are sums made "
        "by their authors).",
    )
    if tsv is not None:
        sub = tsv[(tsv["gse"] == "GSE284141") & (tsv["level"] == "cluster")].set_index("short")
        pooled = comp.groupby("cell_type")["n_cells"].sum()
        diff = [c for c in pooled.index if c in sub.index and int(sub.at[c, "n_cells"]) != int(pooled[c])]
        ds.check("per-cluster donor sums vs cell_types_top4.tsv (clusters differing)", diff, [])
    grp = comp.merge(samples, on="sample").groupby("group")["n_cells"].sum().to_dict()
    # GT R1 per-group sums: HA 24,667; EOAD 16,658; DSAD 48,324.
    ds.check("SI2 per-group donor totals vs GT R1", grp, {"DSAD": 48324, "EOAD": 16658, "HA": 24667})
    ds.note(
        "the top-4 cell-type file (`GSE284141_farrell-2025.md`, Total row) prints HA 23,667 and "
        "DSAD 49,324, which disagree with SI2 by 1,000 each; SI2 and GT R1 agree."
    )

    ds.skip(
        "markers.csv",
        "no marker table: the SI2 DEG sheets are disease contrasts within clusters, not cluster "
        "markers; markers appear only as figure axes (Fig. 2c-k).",
    )

    m = {}
    for _, name, _c in clusters:
        if name.startswith("Excit_"):
            m[name] = "Excitatory"
        elif name.endswith("_Inhib"):
            m[name] = "Inhibitory"
        elif name.startswith("Olig_"):
            m[name] = "Oligodendrocyte"
        elif name.startswith("Micro_"):
            m[name] = "Microglia"
        elif name.startswith("Astro_"):
            m[name] = "Astrocyte"
        elif name.startswith("OPC_"):
            m[name] = "OPC"
    m.update({"Endothelial": "Endothelial", "Fibroblasts": "Fibroblast", "T.cells": "T cell"})
    ds.labels(m)
    ds.labels(
        {"Pericytes": "Mural", "Smooth.musc": "Mural"},
        "`Pericytes` and `Smooth.musc` -> Mural (PDGFRB and MYH11 markers, Fig. 2c-k).",
    )
    return ds


# --------------------------------------------------------------------------------------------
# GSE287652 Rodriguez-Rodriguez et al. 2025
# --------------------------------------------------------------------------------------------


def rodriguez(main: Path) -> Dataset:
    ds = Dataset("GSE287652", "Rodriguez-Rodriguez et al. 2025, bioRxiv 2024.12.31.630881 v3 (entorhinal cortex)")
    xlsx = main / "papers/results/papers_and_sup/GSE287652/media-1.xlsx"

    # samples: Results "we performed single-nuclei RNA-seq ... from C1-C5 and ADN1-ADN5".
    samples = pd.DataFrame(
        {
            "sample": [f"C{i}" for i in range(1, 6)] + [f"ADN{i}" for i in range(1, 6)],
            "group": ["Control"] * 5 + ["ADN"] * 5,
        }
    )
    ds.add(
        "samples.csv",
        samples,
        "Paper Results, first section: snRNA-seq on C1-C5 (no tau pathology) and ADN1-ADN5 (Braak II, "
        '"Alzheimer\'s disease neuropathology"). Hard-coded from the text.',
    )
    ds.judgement.append(
        "All 10 sequenced donors are listed. C5 (extensive amyloid) and ADN1 (no amyloid) were "
        '"excluded from our comparative analysis" (Results); every comparison and abundance panel uses '
        "C1-C4 vs ADN2-ADN5. Whether their nuclei are in the 27,706 is not stated (GT step 0/4)."
    )

    ds.add(
        "cells_total.csv",
        pd.DataFrame(
            [{"n_cells": 27706, "source": 'Results: "a total of 27,706 nuclei" after filtering (Fig. 1b; GT R1)'}]
        ),
        "Paper Results (GT R1).",
    )

    ds.add(
        "clusters.csv",
        pd.DataFrame(
            [
                {"level": "major", "n_clusters": 8, "source": 'Results: "8 major brain cell types" (GT R3)'},
                {"level": "cluster", "n_clusters": 34, "source": "Fig. 1b, 1d: clusters numbered 0-33 (GT R2)"},
            ]
        ),
        "Paper Results (major) and Fig. 1b/1d cluster labels 0-33 (GT R2).",
    )
    ds.judgement.append(
        "`cluster` = 34 is read from the cluster ids 0-33 printed on Fig. 1b/1d (GT R2); the text gives no number."
    )

    # composition_total: Results, first section (paper.md line 64; GT R3): 39% excitatory neurons,
    # 28% mature oligodendrocytes, 10% inhibitory neurons, 9.4% astrocytes, 5.3% microglia,
    # 4.6% OPCs, 1.8% pericytes, 1.2% endothelial cells.
    frac = {
        "excitatory neurons": 39,
        "mature oligodendrocytes": 28,
        "inhibitory neurons": 10,
        "astrocytes": 9.4,
        "microglia": 5.3,
        "OPCs": 4.6,
        "pericytes": 1.8,
        "endothelial cells": 1.2,
    }
    ds.add(
        "composition_total.csv",
        pd.DataFrame([{"cell_type": k, "n_cells": None, "fraction": round(v / 100, 4)} for k, v in frac.items()]),
        "Paper Results, first section (GT R3); fraction = printed percentage / 100. Counts are not "
        "published (Fig. 1e/1f plot proportions only).",
    )
    ds.note(f"published percentages sum to {round(sum(frac.values()), 1)} % (rounding).")
    ds.skip("composition_per_sample.csv", "not published; Fig. 1e/1f are proportion plots without values.")
    ds.skip("cells_per_sample.csv", "not published.")

    # markers: Supplementary Data 1 (media-1.xlsx) `*_markers` sheets, subcluster markers per cell
    # type (Seurat FindAllMarkers output: gene, p_val, avg_log2FC, pct.1, pct.2, p_val_adj, cluster).
    sheets = {
        "Astro_markers": "Astro",
        "Micro_markers": "Micro",
        "Oligo_markers": "Oligo",
        "OPC_markers": "OPC",
        "InhN_markers": "Inh",
        "ExcN_markers": "Exc",
    }
    parts = []
    for sh, prefix in sheets.items():
        d = pd.read_excel(xlsx, sheet_name=sh)
        parts.append(
            ranked_markers(
                d, "cluster", "gene", "avg_log2FC", "p_val_adj", label_fmt=lambda c, p=prefix: f"{p}_s{int(c)}"
            )
        )
    mk = pd.concat(parts, ignore_index=True)
    # Not `markers.csv`: these rank each subcluster against the other subclusters of its own type, so they are
    # not comparable with cell-type markers (cluster against all cells) and the marker-overlap grader skips them.
    ds.add(
        "subcluster_markers.csv",
        mk,
        "`media-1.xlsx` (Supplementary Data 1), sheets "
        + ", ".join(f"`{s}`" for s in sheets)
        + "; columns `gene`, `avg_log2FC`, `p_val_adj`, `cluster`. Kept p_val_adj < 0.05 and "
        "avg_log2FC > 0; rank = descending avg_log2FC within subcluster; top 50.",
        "Labels are `<Type>_s<cluster>` as the paper names them (Micro_s1, Astro_s3, Inh_s0, "
        "Exc_s4 ...). The `ExcN_markers` subclusters come from excitatory neurons integrated with "
        "Leng et al. 2021 (12,924 nuclei, 15 subclusters, GT R22), not from this dataset alone.",
        "Subclusters with no significant up-regulated marker do not appear (e.g. OPC_s2).",
    )
    ds.check(
        "subclusters with markers per type",
        pd.Series(mk["cell_type"].unique()).str.split("_s").str[0].value_counts().to_dict(),
        {"Exc": 15, "Inh": 9, "Oligo": 8, "Micro": 7, "Astro": 5, "OPC": 3},
    )

    m = {
        "excitatory neurons": "Excitatory",
        "mature oligodendrocytes": "Oligodendrocyte",
        "inhibitory neurons": "Inhibitory",
        "astrocytes": "Astrocyte",
        "microglia": "Microglia",
        "OPCs": "OPC",
        "endothelial cells": "Endothelial",
    }
    pref = {
        "Astro": "Astrocyte",
        "Micro": "Microglia",
        "Oligo": "Oligodendrocyte",
        "OPC": "OPC",
        "Inh": "Inhibitory",
        "Exc": "Excitatory",
    }
    for lab in mk["cell_type"].unique():
        m[lab] = pref[lab.split("_s")[0]]
    ds.labels(m)
    ds.labels({"pericytes": "Mural"}, "`pericytes` -> Mural (STEAP4, JAG1 markers, Results).")
    return ds


# --------------------------------------------------------------------------------------------
# GSE303823 Chia et al. 2025
# --------------------------------------------------------------------------------------------


def chia(main: Path, tsv: pd.DataFrame | None) -> Dataset:
    ds = Dataset("GSE303823", "Chia et al. 2025, Genome Med 17:92 (prefrontal cortex, DLB/PDD/AD/NCI)")
    xlsx = main / "papers/results/papers_and_sup/GSE303823/13073_2025_1519_MOESM1_ESM.xlsx"
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    rows = [r for r in wb["Table S1"].iter_rows(values_only=True)]
    wb.close()
    hi = next(i for i, r in enumerate(rows) if "Samples" in [str(v).strip() if v else "" for v in r])
    header = [str(v).strip() if v is not None else None for v in rows[hi]]
    c_sample, c_all = header.index("Samples"), header.index("All cell types")
    types = header[c_all + 1 :]
    types = [t for t in types if t]
    tcols = [header.index(t) for t in types]

    per_sample, subtotals = [], {}
    group = None
    for r in rows[hi + 1 :]:
        name = str(r[c_sample]).strip() if r[c_sample] is not None else ""
        if re.fullmatch(r"(NCI|AD|DLB|PDD)_\d+", name):
            group = name.split("_")[0]
            per_sample.append((name, group, int(r[c_all]), [int(r[c]) for c in tcols]))
        elif name.startswith("Total") and group:
            subtotals[group] = (int(r[c_all]), [int(r[c]) for c in tcols])

    samples = pd.DataFrame([(s, g) for s, g, _, _ in per_sample], columns=["sample", "group"])
    ds.add(
        "samples.csv",
        samples,
        "`13073_2025_1519_MOESM1_ESM.xlsx` (Additional file 1), sheet `Table S1`, column `Samples`; "
        "group = ID prefix (NCI, AD, DLB, PDD). There is no DLB_6 row (DLB_1-5 and DLB_7), as printed.",
    )
    ds.check(
        "donors per group (paper: 4 NCI, 4 AD, 6 DLB, 6 PDD)",
        samples["group"].value_counts().to_dict(),
        {"DLB": 6, "PDD": 6, "NCI": 4, "AD": 4},
    )

    cps = pd.DataFrame([(s, n) for s, _, n, _ in per_sample], columns=["sample", "n_cells"])
    ds.add("cells_per_sample.csv", cps, 'Same sheet, column `All cell types` ("Number of cells").')

    ds.add(
        "cells_total.csv",
        pd.DataFrame(
            [
                {
                    "n_cells": 87470,
                    "source": 'Results: "87,470 high-quality nuclei were retained and integrated" (GT R1); Fig. 1b legend '
                    "and Table S1 per-sample totals give 90,733",
                }
            ]
        ),
        "Paper Results (GT R1). Alternative published total 90,733 in the `source` cell.",
    )
    ok = ds.check("cells_total (Results) vs Table S1 per-sample `All cell types` sum", 87470, int(cps["n_cells"].sum()))
    if not ok:
        ds.note(
            f"the {int(cps['n_cells'].sum()) - 87470:,} nuclei difference are counted in Table S1 "
            "`All cell types` but in none of its eight cell-type columns; the eight columns sum to "
            "the Results' 87,470 (checked below). The authors do not explain the gap."
        )

    ds.add(
        "clusters.csv",
        pd.DataFrame([{"level": "major", "n_clusters": 8, "source": 'Results: "revealed 8 major cell types" (GT R2)'}]),
        "Paper Results (GT R2).",
    )
    ds.judgement.append(
        "`cluster` level omitted: the paper gives no cluster count (the code implies "
        "at least 47 clusters, ids 0-46; not published). The 10 neuronal subclusters "
        "have no published counts."
    )

    comp = pd.DataFrame(
        [(s, t, counts[j]) for s, _, _, counts in per_sample for j, t in enumerate(types)],
        columns=["sample", "cell_type", "n_cells"],
    )
    ds.add(
        "composition_per_sample.csv",
        comp,
        "Same sheet, the eight cell-type columns (Excitatory neuron ... Ependymal cell), long format.",
        "Nuclei not assigned to any of the eight types (All cell types minus the eight columns) are "
        "not a published label and are not added.",
    )
    for g, (tot, cnts) in subtotals.items():
        sub = comp[comp["sample"].str.startswith(g + "_")]
        ds.check(
            f"{g}: per-sample cell types summed vs printed group subtotals",
            sub.groupby("cell_type")["n_cells"].sum().reindex(types).astype(int).tolist(),
            cnts,
        )
        ds.check(
            f"{g}: per-sample `All cell types` vs printed subtotal",
            int(cps[cps["sample"].str.startswith(g + "_")]["n_cells"].sum()),
            tot,
        )
    ds.check("per-sample composition sum vs cells_total (Results)", int(comp["n_cells"].sum()), 87470)

    # composition_total: Results, first section (GT R2): 20% excitatory, 22% inhibitory,
    # 37% oligodendrocytes, 4% OPC, 10% astrocytes, 4% microglia, 1% endothelial, 1% ependymal.
    frac = {
        "Excitatory neuron": 20,
        "Inhibitory neuron": 22,
        "Oligodendrocyte": 37,
        "OPC": 4,
        "Astrocyte": 10,
        "Microglia": 4,
        "Endothelial cell": 1,
        "Ependymal cell": 1,
    }
    ds.add(
        "composition_total.csv",
        pd.DataFrame([{"cell_type": k, "n_cells": None, "fraction": v / 100} for k, v in frac.items()]),
        "Fractions: paper Results, first section (GT R2), printed percentage / 100. Labels follow "
        "Table S1. Pooled counts left empty: Table S1 prints per-sample counts and per-group "
        "subtotals only.",
    )
    ds.note(f"published percentages sum to {sum(frac.values())} % (rounding).")
    if tsv is not None:
        sub = tsv[(tsv["gse"] == "GSE303823") & (tsv["level"] == "major")].set_index("short")
        pooled = comp.groupby("cell_type")["n_cells"].sum()
        diff = [t for t in types if t in sub.index and int(sub.at[t, "n_cells"]) != int(pooled[t])]
        ds.check("per-sample sums vs cell_types_top4.tsv (types differing)", diff, [])

    ds.skip(
        "markers.csv",
        "no marker table: Tables S5-S10 are disease DEG lists; markers are given "
        "only in the text and Fig. 1c (SYT1, CBLN2, GRIP1, ST18, PCDH15, SLC1A2, DOCK8, FLT1, CFAP54).",
    )

    ds.labels(
        {
            "Excitatory neuron": "Excitatory",
            "Inhibitory neuron": "Inhibitory",
            "Astrocyte": "Astrocyte",
            "Microglia": "Microglia",
            "Oligodendrocyte": "Oligodendrocyte",
            "OPC": "OPC",
            "Endothelial cell": "Endothelial",
            "Ependymal cell": "Ependymal",
        }
    )
    return ds


# --------------------------------------------------------------------------------------------
# GSE327289 Estrella et al. 2026
# --------------------------------------------------------------------------------------------


def estrella(main: Path) -> Dataset:
    ds = Dataset("GSE327289", "Estrella et al. 2026, Research Square rs-10197270 v1 (ITG vascular nuclei)")

    ds.skip(
        "samples.csv",
        "donor IDs are not published: Table 1 gives only group sizes (CTRL 7, AD 16, "
        "CBD 7, PiD 8, PSP 33) and the supplementary workbook has no donor column.",
    )
    ds.skip("cells_per_sample.csv", "not published (Fig. 2B-D plot donor proportions without counts).")
    ds.skip("composition_per_sample.csv", "not published.")
    ds.skip(
        "markers.csv",
        "no marker table: the supplementary workbook holds disease-vs-control DEGs "
        "and pathways only; canonical markers appear only in Fig. 1F.",
    )

    ds.add(
        "cells_total.csv",
        pd.DataFrame(
            [
                {
                    "n_cells": 37265,
                    "source": 'Results: "we were able to identify 37,265 vascular-associated cell nuclei" (GT R1); the '
                    "data set is NeuN-/OLIG2- sorted nuclei restricted to vascular and immune cells",
                }
            ]
        ),
        "Paper Results (GT R1).",
    )

    # composition_total: Fig. 1E per-type nucleus counts (GT R1): endothelial 10,653; PVM 7,240;
    # immune 6,999; pericytes 5,161; fibroblasts 3,751; unknown 2,515; SMC 946.
    comp = {
        "Endothelial": 10653,
        "PVM": 7240,
        "Immune": 6999,
        "Pericytes": 5161,
        "Fibroblasts": 3751,
        "Unknown": 2515,
        "SMC": 946,
    }
    ds.add(
        "composition_total.csv",
        pd.DataFrame([{"cell_type": k, "n_cells": v, "fraction": None} for k, v in comp.items()]),
        "Fig. 1E, the per-cluster nucleus counts printed on the UMAP (GT R1). Labels as in Fig. 1E "
        "(the deposit's `MajorCellType`). Fractions not published as numbers.",
    )
    ds.check("Fig. 1E counts sum vs cells_total", sum(comp.values()), 37265)

    ds.add(
        "clusters.csv",
        pd.DataFrame(
            [
                {
                    "level": "major",
                    "n_clusters": 7,
                    "source": "Fig. 1E: seven labelled groups (Endothelial, Pericytes, SMC, PVM, Fibroblasts, Immune, Unknown)",
                }
            ]
        ),
        "Fig. 1E (GT R1, step 12).",
    )
    ds.judgement.append(
        "`major` = 7 counts the seven labelled groups of Fig. 1E, including `Unknown`; the Results "
        "sentence names six types. The 12 fine categories of Fig. 2A (3 EC zones, 4 immune subtypes) "
        "have no published counts; `cluster` level omitted (resolution-0.1 cluster count not stated)."
    )

    ds.labels({"Endothelial": "Endothelial", "Fibroblasts": "Fibroblast"})
    ds.labels({"Pericytes": "Mural", "SMC": "Mural"}, "`Pericytes` and `SMC` -> Mural.")
    ds.labels({"PVM": "Other immune"}, "`PVM` (perivascular macrophages, CD163/F13A1) -> Other immune, not Microglia.")
    ds.labels(
        {"Immune": "Other immune"},
        "`Immune` -> Other immune: peripheral immune cells sub-typed as CD4 T, CD8 T, other T and "
        "NK (Fig. 2A), so not purely T cells.",
    )
    ds.labels({"Unknown": "Unassigned"}, "`Unknown` -> Unassigned.")
    return ds


# --------------------------------------------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("main", type=Path, help="main checkout with papers/results")
    ap.add_argument("--out", type=Path, required=True, help="the case's reference/ directory to write into")
    args = ap.parse_args()
    main_dir = args.main.resolve()
    tsv = top4_tsv(main_dir)
    if tsv is None:
        print(f"warning: could not read {TOP4_REF}; skipping those cross-checks", file=sys.stderr)

    builders = [
        lambda: grubman(main_dir),
        lambda: nguyen(main_dir, tsv),
        lambda: farrell(main_dir, tsv),
        lambda: rodriguez(main_dir),
        lambda: chia(main_dir, tsv),
        lambda: estrella(main_dir),
    ]
    for build in builders:
        ds = build()
        ds.write(args.out)
        print(ds.summary())
    return 0


if __name__ == "__main__":
    sys.exit(main())
