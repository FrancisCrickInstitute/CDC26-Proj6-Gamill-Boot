# Templates

Keep the headings and their order. Markers compare rubrics across papers by section and by row id, so a renamed or reordered section breaks that.

## background.md

```markdown
# Background: <paper short title>

Source: <first author> et al. (<year>), <journal>. DOI <doi>. Methods withheld.

## 1. Question and hypotheses
<The biological question in the authors' terms. Each hypothesis they set out with. The deliverables, phrased biologically (see boundary.md, "Scope statements").>

## 2. Biological system
<Organism, strain, tissue or cell type, condition or perturbation, ages, sexes. Relevant known biology of the system, with citations.>

## 3. Experimental design
<Groups, replicates per group, sample table (one row per sample: id, condition, age, sex, batch, collection date, pooling or multiplexing). Which comparisons the design was built for.>

## 4. Sample preparation and sequencing
<Dissociation, sorting gates, enrichment, library kit and chemistry, instrument, read lengths, target depth, cells loaded per lane. Anything that defines what population the reads come from.>

## 5. Data
<Accessions. What was deposited (raw reads, count matrices, processed objects) and in what format. File list with sizes if known. Metadata columns and their meaning. If the deposit states its own reference genome and annotation, say so here as a property of the deposit.>

## 6. Known structure and caveats in the data
<Batches, failed or low-quality samples as the authors describe them, expected ambient contamination, sex imbalance, anything the authors knew before analysis. State the fact, not the remedy.>

## 7. Prior knowledge
<Marker genes by cell type with citations. Reference atlases that exist for the tissue. Known effects of the condition from previous work. Known artefacts of the protocol.>

## 8. Reporting conventions
<Only what the field expects of any analysis of this kind and the authors' deliverables depend on: e.g. "proportions should be reported per sample, not pooled". Omit if nothing applies.>
```

## ground_truth.md

```markdown
# Ground truth: <paper short title>

Source: <citation>. Code: <repo URL> at <commit> (<pinned by paper | default branch HEAD on <date>>).

## A. Workflow (decision level)
0. Input — <what the first script loads, e.g. per-sample count matrices from a manifest / a processed .h5ad> — <state: raw | cell-called | ambient-removed | demultiplexed | doublet-filtered | QC'd>, produced by <authors | consortium pipeline (ref) | data provider> {trunk}
1. <What was done> — <tool> — <the choice that mattered> {trunk}
2. <What was done> — <tool> — <the choice that mattered> {branch: ED Fig. 4f}
...

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

## B. Full parameter record

### Step 0: Input
- Loaded by: <code/path:line>
- Object: <format, one per sample or combined>
- Already done to it: <list, each with who did it and where documented: paper §, consortium paper, deposit README, obs columns>
- Not yet done to it: <list>
- Evidence: <how the state was established; UNSPECIFIED if it could not be>

### Step 1: <name>
- Tool: <name> <version> (version source: <paper §Methods | code/path | UNSPECIFIED>)
- Figure: <panels this step's output appears in, or "none (feeds step N)">
- Path: <trunk | branch(<terminal figure>)>
- Input: <what>
- Output: <what>
- Parameters:
  - <name> = <value> (<source>)
  - <name> = UNSPECIFIED
- Model / reference: <e.g. mm10 2020-A, celltypist Immune_All_Low v2> (<source>)
- Seed: <value | UNSPECIFIED>
- Discrepancy: <paper says X, code does Y; figures follow Y> (omit if none)

### Step 2: ...

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | <finding> | <the figures the paper gives> | <step no.> |
| C1 | <conclusion the authors draw> | <supporting numbers> | <steps> |

## D. Provenance
- PDF pages for methods: <pages>
- Traceability: <how "(Methods)" pointers were resolved to supplement sections; one row per parameter moved off the trunk: step, parameter, value, source, branch it now belongs to, reason>
- Least certain trunk parameters: <the two or three whose only sources disagree or are reached by no pointer>
- Supplementary files read: <list>
- Code files read: <list with roles>
- Could not open or resolve: <list>
```

## rubric.toml

Fields are defined in `rubric.schema.json`, beside this file. Write the fields shown; `scripts/rubric_toml.py --fix` adds `branch`, `upstream`, `tags` and the `#:schema` line.

```toml
title = "<paper short title>"
preamble = [
  "Derived from ground_truth.md. Never shown to the agent under test.",
]
notes = [
  "Assumed starting layer for the agent under test: <raw reads | count matrices | processed object>. Rows for `[upstream]` steps are unscorable, not failed, if the agent started downstream of them.",
  "Items marked `[code-only]` (<ids>) were not recoverable from the paper text.",
  "Rows sourced from branch steps (<ids>) are scored only if the agent attempted that branch and never count against the trunk score.",
  "Rows an agent holding only the deposit and `background.md` could attempt: <ids>. Not attemptable: <ids>.",
  "Paper-versus-code rows: <ids>. Each states both sides.",
  "Weights reflect how much the conclusions depend on the item.",
]

[[rows]]
id = "T1"
kind = "Tool"
item = "<choice> `[upstream]`"
expected = "<authors' tool and version>"
tolerance = "<class match passes; exact scores full>"
weight = 1
source = "Step 1"

[[rows]]
id = "P1"
kind = "Param"
item = "<parameter> `[paper≠code]`"
expected = "<paper value; code value; which the figures follow>"
tolerance = "<range, or justified alternative; what scores half>"
weight = 3
source = "Step 5"

[[rows]]
id = "R1"
kind = "Result"
item = "<finding>"
expected = "<numbers>"
tolerance = "<±x % / named populations present>"
weight = 5
source = "C: R1"

[[rows]]
id = "C1"
kind = "Conclusion"
item = "<claim>"
expected = "<direction, population>"
tolerance = "<direction must match; magnitude secondary>"
weight = 5
source = "C: C1"

[[rows]]
id = "P9"
kind = "Param"
kind_note = "(branch)"
item = "<parameter of a branch analysis> `[supplement-only]`"
expected = "<value>"
tolerance = "<rule>"
weight = 2
source = "Step 53 (branch: ED Fig. 4f)"
```

| Field | Content |
|---|---|
| `id` | Letters then digits, unique: `T`, `P`, `R`, `C` by kind |
| `kind` | `Tool`, `Param`, `Result` or `Conclusion`; a qualifier such as `(branch)` goes in `kind_note` |
| `item` | The step, parameter, result or claim, with its markers |
| `expected` | What the authors used or found; both sides where paper and code disagree |
| `tolerance` | What else passes, what scores half, what fails, when the row is unscorable |
| `weight` | A number above 0; see the guide below |
| `source` | Ground-truth step numbers, or `C: R<n>` / `C: C<n>` for section C rows |
| `branch`, `upstream`, `tags` | Derived by `--fix` from the markers; do not type them |

Markers: `[upstream]`, `[code-only]`, `[paper-only]`, `[supplement-only]`, `[paper≠code]`, `[branch-only]`, `(branch: <figure>)`, and resource markers such as `[external reference]` or `[needs pathology labels]`. A marker is lower case in square brackets; backticks around it are optional.

Weight guide: 5 for an item the headline conclusion depends on (the comparison design, the main test, the main result); 3 for an item that changes intermediate results materially (integration, resolution, annotation); 1 for an item with little downstream effect (a plotting choice, a default left at default).

## Score sheet (for later marking)

One CSV row per rubric row:

```csv
id,verdict,evidence,rationale
T1,unscorable,,run started from the count matrices
P1,pass,scripts/02_qc.py:14,threshold inside the stated range
```

| Verdict | Meaning | Points |
|---|---|---|
| `full` | The expected tool, value or result | 1 |
| `pass` | Inside the row's tolerance, not the expected one | 0.75 unless the user sets another value |
| `half` | The row's tolerance says "scores half" | 0.5 |
| `fail` | Attempted and outside the tolerance | 0 |
| `not_attempted` | The run did not do this step | 0 on trunk rows; branch rows are left out |
| `unscorable` | The run could not have done it (`upstream` row, missing resource) | left out |

Weighted total: sum(points × weight) / sum(weight) over the rows that are not left out. Report it over all scorable rows and over attempted rows, and by kind.

## review_log.md

```markdown
# Review log: <slug>

## Background reviewer
<Each change: original sentence → replacement or "removed", with the reason.>

## Ground-truth reviewer
<Each addition with its source; each item it could not resolve.>

## Leak check
<Lines flagged by check_leaks.py and the decision on each.>

## UNSPECIFIED parameters
<List, by step.>

## Paper-versus-code discrepancies
<List, with which the figures appear to follow.>
```
