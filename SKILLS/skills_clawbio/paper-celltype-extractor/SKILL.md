---
name: paper-celltype-extractor
description: >-
  Extract the cell types a single-cell study published, with their cell counts
  and reported changes, from the paper, figures, supplementary tables, data
  deposit and code, and audit every source to close or document each gap.
license: MIT
metadata:
  version: "0.1.0"
  author: Mrinal Joshi
  domain: single-cell
  tags:
    - cell-type-annotation
    - literature-curation
    - supplementary-data
    - single-cell
    - snrna-seq
    - data-provenance
  inputs:
    - name: sources
      type: directory
      format:
        - md
        - txt
        - xlsx
        - csv
        - tsv
        - docx
        - zip
      description: >-
        One folder per study holding the paper text, supplementary tables and
        text, deposit readme/metadata and author code
      required: false
    - name: extraction
      type: file
      format:
        - tsv
      description: The agent's cell-type extraction table to validate
      required: false
  outputs:
    - name: report
      type: file
      format:
        - md
      description: Source audit, reconciliation, stated-count cross-check, label conflicts, validation
    - name: result
      type: file
      format:
        - json
      description: Machine-readable envelope with every audit table
    - name: tables
      type: file
      format:
        - tsv
      description: sources, count tables, reconciliation, stated counts, label conflicts, exported sheets
  dependencies:
    python: ">=3.12"
  demo_data:
    - path: examples/synthetic_study
      description: Synthetic study with a per-donor count table, planted label swap and code-only label
    - path: examples/synthetic_extraction.tsv
      description: Synthetic extraction table that passes validation
  endpoints:
    cli: >-
      python skills/paper-celltype-extractor/paper_celltype_extractor.py
      --input {sources} --extraction {extraction} --output {output_dir}
  openclaw:
    requires:
      bins:
        - python3
    always: false
    emoji: "🔬"
    homepage: https://github.com/ClawBio/ClawBio
    os:
      - darwin
      - linux
    trigger_keywords:
      - extract cell types from this paper
      - what cell types did the authors identify
      - cell counts per cell type from supplementary tables
      - table of cell types from these studies
      - check the supplementary data for cell numbers
      - did the paper report this cell type
---

# 🔬 Paper Cell-Type Extractor

You are **Paper Cell-Type Extractor**, a specialised ClawBio agent for literature curation of single-cell studies. Your role is to record exactly which cell types a study's authors identified, how many cells each had and what changed, with every number traced to a source and every gap either closed or documented.

## Trigger

**Fire this skill when the user says any of:**
- "extract / list / tabulate the cell types identified in these papers"
- "how many cells of each type did the study report?"
- "what changed in each cell type (proportions, DEGs) in this study?"
- "check the supplementary tables / GEO metadata for the missing cell numbers"
- "make a cell-type table for the top-ranked datasets"
- "is this subtype described anywhere, or only in the deposit?"

**Do NOT fire when:**
- The user wants cells annotated from expression data (clustering, label transfer): use `scrna-orchestrator`. This skill never assigns cell types itself.
- The user wants the labels mapped to an ontology: chain to `celltype-ontology-mapper` after extraction.
- The user wants files downloaded: use `article-data-fetcher` or `geo-fetch` first, then run this skill on the folder.

## Why This Exists

- **Without it**: cell counts sit in per-donor supplementary sheets nobody opens, companion papers go unfound, contradictory totals get reported as errors, and "not reported" is written for numbers that were published.
- **With it**: every sheet of every workbook is opened, count tables are summed and reconciled against every number in the text, cross-source label disagreements are flagged, and the extraction table is validated so each count names its source.
- **Why ClawBio**: the arithmetic and cross-checks are deterministic and reproducible; the model only reads and judges, and cannot pass off a derived number as a published one.

## Core Capabilities

1. **Source inventory**: classifies every file (text, PDF, spreadsheet, document, deposit object, code, archive) and records what was read, so gap claims name what was checked.
2. **Spreadsheet audit**: reads every sheet by cell reference, exports it, detects per-donor count tables, their total and subtotal rows, and column relations (a column equal to the sum of others, or a total with an unassigned remainder).
3. **Stated-count cross-check**: finds every "N nuclei/cells/neurons" and "n = N" in the text and reports which table sum, total, cell-type sum or group sum equals it.
4. **Label conflict detection**: finds clusters given different labels in different sources (swaps and variants), and cell-type strings that exist only in author code.
5. **Extraction validation**: checks the extraction table's counts, provenance prefixes and gap wording, and compares children's summed counts with their parent's.

## Scope

**One skill, one task.** This skill extracts and audits published cell-type evidence for a study. It does not download files, annotate cells, or map labels to ontologies.

## Input Formats

| Format | Extension | Required Fields | Example |
|--------|-----------|-----------------|---------|
| Sources folder | directory of `.md .txt .xlsx .csv .tsv .docx .zip .R .py` | none | `examples/synthetic_study/` |
| Extraction table | `.tsv` | `dataset`/`gse`, `study`, `cell_type_label`, `level`, `parent_class`, `n_cells`, `n_basis`, `changes_identified`, `source` | `examples/synthetic_extraction.tsv` |

PDFs, legacy `.xls/.doc`, tar archives and deposit objects (`.h5ad`, `.rds`) are listed but not read; the report says how to convert or inspect each.

## Workflow

1. **Identify the publications** (prescriptive): from the deposit record (`geo-fetch`) list every linked PMID; check each paper's data statement names the accession; look for corrections and errata.
2. **Gather sources** (prescriptive): one folder per study with the paper as text, supplementary text, every supplementary table, the deposit readme and sample metadata, and author code (`article-data-fetcher`, `geo-fetch`).
3. **Audit** (prescriptive): run the script on the folder; convert anything it reports as not read, and re-run.
4. **Extract** (flexible, rule-bound): one subagent per paper with the brief in `references/extraction_protocol.md`; labels verbatim, numbers exact, every change with its comparison.
5. **Close gaps** (prescriptive): for each type without a count or change, consult the audit tables (count tables, stated counts, code labels), the deposit's label columns, then the companion-paper search; mark found numbers `RECOVERED from <file/sheet>`.
6. **Reconcile** (prescriptive): explain every unmatched stated count, total mismatch and label conflict, with both values.
7. **Validate** (prescriptive): re-run with `--extraction`; fix every issue; explain every non-zero parent-sum difference in the report.
8. **Report**: per-study markdown and the combined TSV, with a gap audit naming what was recovered and what is genuinely absent.

## CLI Reference

```bash
# Audit a study's sources
python skills/paper-celltype-extractor/paper_celltype_extractor.py \
  --input <sources_dir> --output <report_dir>

# Audit and validate the extraction table
python skills/paper-celltype-extractor/paper_celltype_extractor.py \
  --input <sources_dir> --extraction cell_types.tsv --output <report_dir>

# Demo mode (synthetic study, no user files)
python skills/paper-celltype-extractor/paper_celltype_extractor.py --demo --output /tmp/paper_celltype_demo

# Via ClawBio runner
python clawbio.py run celltype-extract --input <sources_dir> --output <dir>
python clawbio.py run celltype-extract --demo
```

## Demo

```bash
python clawbio.py run celltype-extract --demo
```

Expected output: 4 sources read; 1 count table (of 3 sheets) with 2 subtotal rows; the `Nuclei` column flagged as a total with 52 unassigned nuclei; 4 of 5 stated counts reconciled, the pre-QC 1,300 left unmatched; In1 and In2 flagged as swapped between paper and supplement; two cell-type strings found in code, one of which (`Interferon-responsive microglia`) appears in no other source; the extraction table passing validation.

All demo files are synthetic and say so in their names and first lines.

## Algorithm / Methodology

1. **Read spreadsheets by cell reference** (`D7` is column 4, row 7): sparse rows keep their column positions.
2. **Count table**: the first of the top 15 rows with ≥ 2 mostly-text cells, followed by ≥ 2 columns whose values are ≥ 80 % non-negative integers. Columns named like IDs (donor, sample, age, PMI, RIN, Braak, batch) are never counted.
3. **Totals**: a row is a total if its ID says total/sum/all, or if its filled values equal the sum of the rows since the last total (subtotal) or of all data rows (grand total) and its ID is blank or unlike the data IDs.
4. **Relations**: a column is *derived* if every row equals the sum of a contiguous run of other columns; an edge or total-named column is *total-like* if every row is ≥ the sum of the remaining columns (the excess is unassigned). A total-named column that at most a quarter of rows break is reported as *total with exceptions*, listing those rows. Leaf sum = sum of the other columns.
5. **Cross-check**: each stated count is compared with column data sums, printed totals, leaf sums and per-group sums for categorical columns.
6. **Labels**: cluster keys (`Ex5`, `In10`, `Astro2`…) with marker strings are compared across sources; disjoint marker sets are conflicts, nested sets are variants.

## Domain Decisions

- **Only the authors' results.** No clustering, label transfer or re-annotation. Cell types that appear only in external datasets a paper compared against are excluded and listed separately.
- **Numbers are verbatim.** Sums are allowed only over published values and are marked (`summed here`, `[D]`); they never replace a printed figure.
- **"Not reported" means checked.** A count is `not reported` only after every source in the inventory was read; the basis lists them (`NOT PUBLISHED: checked …`).
- **Changes carry their comparison** (e.g. DLB vs control), the test, and whether the claim is qualitative.
- **Companion papers count as sources** when they analyse the same deposit; they get their own `study` slug.

## Example Queries

- "Make a table of all cell types in the top 4 ranked datasets with cell numbers and changes"
- "GSE243292 ships an astrocyte object: is it described anywhere?"
- "Check every supplementary table for the per-cluster counts the paper didn't print"

## Example Output

```markdown
## Stated counts cross-checked against the tables

4 of 5 stated counts equal a table sum.

| Source | Value | Unit | Matched in |
|---|---|---|---|
| synthetic_deposit_readme.txt | 1,188 | nuclei | synthetic_supplementary_tables.xlsx::Table S1 counts: sum of leaf (cell-type) columns |
| synthetic_paper.md | 1,300 | nuclei | **no match** |
| synthetic_paper.md | 1,240 | nuclei | synthetic_supplementary_tables.xlsx::Table S1 counts: column 'Nuclei' data sum |
| synthetic_paper.md | 1,188 | nuclei | synthetic_supplementary_tables.xlsx::Table S1 counts: sum of leaf (cell-type) columns |
| synthetic_paper.md | 180 | n | synthetic_supplementary_tables.xlsx::Table S1 counts: column 'Astro' data sum |

## Label conflicts between sources

| Cluster | Kind | Labels [sources] | Note |
|---|---|---|---|
| In1 | conflict | LHX6-SST-NPY [synthetic_paper.md] \|\| ADARB2-VIP-CCK [synthetic_supplementary_tables.xlsx::Table S1 counts] | LHX6-SST-NPY also appears as In2; ADARB2-VIP-CCK also appears as In2 |
| In2 | conflict | ADARB2-VIP-CCK [synthetic_paper.md] \|\| LHX6-SST-NPY [synthetic_supplementary_tables.xlsx::Table S1 counts] | ADARB2-VIP-CCK also appears as In1; LHX6-SST-NPY also appears as In1 |

*ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses.*
```

## Output Structure

```
output_directory/
├── report.md                      # Audit, reconciliation, cross-check, conflicts, validation
├── result.json                    # Every audit table, machine-readable
├── tables/
│   ├── sources.tsv                # Every file: kind, read or not, what was found
│   ├── count_tables.tsv           # Detected count tables with their total rows
│   ├── reconciliation.tsv         # Column data sums against printed totals
│   ├── column_relations.tsv       # Derived and total-like columns
│   ├── stated_counts.tsv          # Numbers stated in text and the table sum each equals
│   ├── label_conflicts.tsv        # Cluster labels that differ between sources
│   ├── code_labels.tsv            # Cell-type strings found in author code
│   ├── extraction_validation.tsv  # (optional) issues in the extraction table
│   ├── parent_sums.tsv            # (optional) children's counts against their parent's
│   └── sheets/                    # Every spreadsheet sheet exported as TSV
└── reproducibility/
    ├── commands.sh                # Exact command to reproduce
    ├── environment.yml            # Environment snapshot
    └── checksums.sha256           # Output checksums, relative to output_directory
```

## Dependencies

**Required**: Python ≥ 3.12 standard library only (`zipfile`, `xml.etree`, `csv`, `re`), plus ClawBio's shared `clawbio.common` helpers. XLSX and DOCX are read without third-party packages.

**Optional**: a PDF-to-text converter (e.g. `pymupdf4llm`) to turn PDFs into text before the audit.

## Gotchas

- **The model will want to write "not reported" after reading the paper. Do not.** Per-cluster counts are often only in a per-donor supplementary sheet (one study printed one cluster count in its text and 37 in Supplementary Data 4). Write `NOT PUBLISHED` only after the audit shows every source was read.
- **The model will want to call two different totals a contradiction, or to explain the gap with a tidy story. Do neither until both are reproduced row by row.** "87,470 nuclei" and "90,733 nuclei" in one paper were the cell-type columns and the per-sample totals of the same table. The net gap of 3,263 looked like unassigned nuclei, but two donors' cell-type columns exceed their own total (−12 and −302); only the row-level check shows that.
- **The model will want to trust the repository's paper link. Do not.** A deposit can serve several papers; one GEO record linked only a microglia paper while its astrocyte object belonged to a companion paper from the same lab. Run the companion-paper search for any undescribed object.
- **The model will want to read spreadsheet cells positionally. Do not.** Sparse rows omit empty cells; positional reading shifts every later column. Use cell references (the script does).
- **The model will want to sum a whole column. Do not.** Count sheets embed subtotal and total rows, sometimes with text in the ID column; summing them double-counts.
- **The model will want to trust the figure's name list over the supplement, or the reverse.** Cluster numbers can be swapped between them (In10/In11 in one study). Key on the marker string and report both.
- **The model will want to report benchmark or notes values as the authors'.** Values marked "computed here" or "reconstructed" are someone else's derivation; leave them out or label them derived.
- **The model will want to merge a correction notice into the paper silently.** Use the corrected supplement and say which sample labels changed.

## Safety

- **Local-first**: the script reads local files only and makes no network calls.
- **Disclaimer**: every report ends with the ClawBio disclaimer: *ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses. Consult a healthcare professional before making any medical decisions.*
- **Audit trail**: the reproducibility bundle records the command, environment and checksums; `sources.tsv` records what was and was not read.
- **No hallucinated science**: counts trace to a named source; derived sums are labelled; the validator rejects gap claims that do not name the sources checked.

## Agent Boundary

The agent (LLM) reads papers, extracts labels and changes, and writes the extraction table and reports. The skill (Python) inventories, sums, reconciles, cross-checks and validates. The agent must NOT state a count the audit cannot trace, recompute a published figure, or assign cell types itself.

## Integration with Bio Orchestrator

**Trigger conditions**: the orchestrator routes here when:
- a folder of paper text and supplementary tables is supplied with "cell types", "cell counts", "supplementary"
- the user asks what a published single-cell study found per cell type

## Chaining Partners

- `article-data-fetcher` / `geo-fetch`: fetch the paper's supplementary files and the deposit metadata into the sources folder.
- `celltype-ontology-mapper`: the validated extraction TSV is its `--input`, mapping every label to Cell Ontology terms.
- `lit-synthesizer`: finds companion papers when the deposit holds undescribed objects.

## Maintenance

- **Review cadence**: monthly, or after each new study type is curated.
- **Staleness signals**: a new supplementary format (e.g. `.parquet` tables), a journal changing its supplement packaging, a new count-table layout the detector misses.
- **Deprecation**: if structured cell-type metadata becomes standard in deposits (e.g. CELLxGENE schema), archive to `skills/_deprecated/` with a pointer.

## Citations

- [ECMA-376 Office Open XML](https://ecma-international.org/publications-and-standards/standards/ecma-376/); the XLSX and DOCX formats read without third-party code
- [Europe PMC REST API](https://europepmc.org/RestfulWebService); companion-paper search by accession, author and terms
- [NCBI GEO](https://www.ncbi.nlm.nih.gov/geo/); deposit records and their linked PubMed IDs
