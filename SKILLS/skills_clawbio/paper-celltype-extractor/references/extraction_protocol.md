# Cell-type extraction protocol

Reference for `paper-celltype-extractor`. Read it when you start the extraction
(step 4 of the workflow) and when you write the per-study reports (step 8).

## Contents

1. Per-paper extraction brief (give one to each subagent)
2. Extraction table schema
3. `n_basis` vocabulary
4. Per-study report template
5. Companion-paper search
6. Discrepancy patterns seen in practice

## 1. Per-paper extraction brief

Run one subagent per paper, in parallel. Give each the brief below with the
bracketed parts filled in. Subagents start with no context, so the brief must be
complete.

```text
You are extracting published cell-type annotations from one paper. Do NOT cluster,
annotate or infer cell types yourself. Report ONLY what the authors state.

SOURCES (read-only): [folder]; dataset [accession]; paper [authors, year, journal, DOI].
Read the full paper text in chunks until the end, then the supplement and any
benchmark notes.

EXTRACT, exhaustively:
1. Every cell type, class, subtype, state or cluster the AUTHORS named, with the
   label string exactly as printed (capitalisation, numbering, typos). Record the
   hierarchy (which subtypes sit under which class) and every spelling variant
   between text, figures and supplementary tables.
2. Cell or nucleus number per type, if reported; per group (diagnosis, region,
   donor) if reported. Otherwise write exactly "not reported".
3. Changes per type: abundance or proportion change (direction, effect size,
   p/FDR, test, comparison), DE gene counts, key named genes, validation. State
   the comparison for every change. Say when a claim is qualitative or untested.
   Otherwise write exactly "no change reported".
4. Where each fact came from (figure, table, supplementary table, section).

ALSO: donors, groups, region, clustering/annotation method, reference atlases
used, and whether numbers are post-QC.

RULES: quote numbers exactly; never round or recompute; label any total you
derive as derived; report both values when sources disagree; exclude cell types
that come only from other people's datasets (note them separately); mark
anything unsure "UNCERTAIN:" with the reason.

RETURN: study summary; main table (label | level | parent | N | changes |
source); discrepancies and uncertainties; what is not reported.
```

## 2. Extraction table schema

One row per cell type per study. Tab-separated, UTF-8.

| Column | Content |
|---|---|
| `dataset` (or `gse`) | Accession of the data deposit |
| `study` | Short slug, e.g. `nguyen-2020`; a companion paper gets its own slug |
| `cell_type_label` | Authors' label, verbatim |
| `level` | `major`, `subtype`, `cluster`, `glial state`, `subtype (discarded)`, `not a cell type` |
| `parent_class` | Parent label, or `-` |
| `n_cells` | Integer, or exactly `not reported` |
| `n_basis` | Where the count came from (vocabulary below) |
| `changes_identified` | Changes with their comparison, or `no change reported` |
| `source` | Figure, table or section |

## 3. `n_basis` vocabulary

The validator enforces the prefixes.

| Prefix | Use when |
|---|---|
| `reported in <where>` | The number is printed in the paper or a named supplement. Add `; summed here` when you added published per-donor values. |
| `RECOVERED from <where>` | The number is not in the paper text but you found it in a supplementary table, deposit metadata or companion paper. Name the exact file and sheet. |
| `NOT PUBLISHED: checked <list>` | No source gives it. List every file you checked. Use only after the audit shows every source was read. |

## 4. Per-study report template

```markdown
# <accession> — <First author> et al. <year>

**<Title>.** *<Journal>* (<year>) <volume>:<pages>. doi:<doi>

## Study design
| | |
|---|---|
| Region / Donors / Groups / Platform / Nuclei post-QC / Annotation method / Reference atlases / Statistics | ... |

## <Level> (<n>)
| Cell type (authors' label) | N | Changes identified | Source |

## Discrepancies and caveats
- <each paper-vs-supplement, text-vs-figure or label conflict, with both values>

## Excluded — not this study's own cell types
<external datasets and signatures the authors only compared against>
```

## 5. Companion-paper search

Run it whenever the deposit holds an object, label column or cell population
that the linked paper never describes. A data deposit often serves more than one
paper, and the repository usually links only the first.

1. List every deposit object and its label columns (deposit readme, `obs` / `meta.data`).
2. Note what is distinctive about the undescribed object: its nucleus count, its
   method (e.g. a named clustering or denoising tool), its label values.
3. Search the literature with those distinctive terms plus the senior author,
   within about three years of the deposit date (Europe PMC, PubMed).
4. Confirm the match: same donors and nucleus total, same lab.
5. Record the companion paper with its own `study` slug and say in the report
   that the repository does not link it.

## 6. Discrepancy patterns seen in practice

| Pattern | Check |
|---|---|
| Two totals that look contradictory | They may count different things: per-sample totals include nuclei assigned to no cell type. Reproduce both from the table. |
| Supplement total below the paper's | The supplement excluded small donor-region combinations or failed samples. |
| Same cluster number, different label | Figure name list and supplement column headers can be swapped; key on the marker string. |
| A number only in the benchmark or notes | "Computed here" values are not author values; leave them out. |
| A correction notice | It may relabel samples in supplementary tables; use the corrected version. |
| A "fibrous"/"reactive"/state label | Record the authors' definition; an ontology term with the same name may mean something else. |
| A cluster dominated by one donor | Note it; the authors' "subtype" may be one person. |
