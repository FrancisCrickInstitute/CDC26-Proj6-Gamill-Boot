---
name: paper-to-benchmark
description: "Turns a published bioinformatics paper (PDF, plus its linked code repository) into a reproducibility benchmark: a background-context file that gives an analysis agent everything it needs to make the same decisions without telling it what tools or steps to use, a ground-truth file recording every processing step, tool, version, parameter and result the authors actually used, and a marking rubric derived from the ground truth. Two independent reviewer agents then strip leaked method guidance from the background file and confirm the ground-truth file is complete enough to reproduce the analysis. Use this whenever the user wants to benchmark, test, mark or evaluate an analysis agent or pipeline against a paper, wants a paper split into context and answer, wants the methods of a paper extracted as a step list with parameters, or mentions ground truth, rubric, held-out methods, or reproducing a paper's analysis from its data."
---

# Paper to benchmark

A paper and its code hold two things an evaluator needs to keep apart: the situation the authors faced (data, question, samples, prior knowledge) and what they did about it (tools, parameters, steps, findings). An analysis agent under test receives only the first; the marker holds the second. This skill produces both from one PDF, then has reviewers check the boundary from each side.

## Outputs

Write everything into one directory, `<slug>/`, where `<slug>` is `<first-author>-<year>-<short-topic>` (for example `tabula-muris-2020-aging`). Put it next to the PDF unless the user names a location.

| File | Holds | Reader |
|---|---|---|
| `paper.md` | The PDF as Markdown | You, the reviewers |
| `supplement.md` | Supplementary Information as Markdown, when supplied (kept separate so that each fact's source stays clear) | You, the ground-truth reviewer |
| `code/` | Clone of the linked repository, at the commit used (see below) | You, the ground-truth reviewer |
| `background.md` | What the agent under test is given | The agent under test |
| `ground_truth.md` | What the authors did and found | The marker |
| `rubric.toml` | Marking rows derived from `ground_truth.md`, with weights and tolerances, in the fields of `references/rubric.schema.json` | The marker, and scoring scripts |
| `review_log.md` | What each reviewer changed or flagged, and what stayed UNSPECIFIED | The user |

Templates for the three authored files are in `references/templates.md`. Read it before writing them; the section order and the rubric fields are fixed so that rubrics from different papers line up and one script can read all of them.

## Workflow

### 1. Convert the PDF

```bash
python scripts/pdf_to_markdown.py <paper.pdf> [supp1.pdf ...] -o <slug>/paper.md
```

The script uses `pymupdf4llm` and falls back to `pdftotext`. Skim the result for broken tables and figure-legend text interleaved with body text; the methods section and figure legends carry most of the parameters, so if either is garbled, re-extract those pages with `--pages` and patch `paper.md` by hand. Two-column layouts occasionally merge columns; a sentence that reads as two spliced sentences is the sign.

Then check whether the methods are actually in the PDF. Journals with a page limit put the computational methods in a Supplementary Note and leave "(Methods)" or "Supplementary Note" pointers in the text; in that case the PDF's Methods cover only sample handling, alignment and QC, and everything downstream would come from the code alone. If the text cites a Supplementary Note, Supplementary Methods or Supplementary Tables for any analysis step and none was supplied, ask the user for them before writing `ground_truth.md`. If no one is there to ask, carry on, and list the missing supplement first in `review_log.md`, because it is the single largest cause of UNSPECIFIED entries.

When a supplement is supplied, convert it to `supplement.md` with the same script. Most of it is ground truth, but not all: Supplementary Figures showing sorting gates, wet-lab subsections (dissociation conditions, panel design, genotyping platform), descriptions of additional datasets, and caveats on external resources are background by the boundary rules, so read those parts for `background.md` too. Equations typeset as images do not convert; note each one in `review_log.md` with its section, because a marker will otherwise not know the combination rule is missing rather than unstated. Supplementary Tables are usually separate files (marker lists, regulons, gene sets, parameter tables); ask for the ones the methods cite for a parameter or a gene set. If the supplement arrives after a first pass, re-run the ground-truth reviewer with it rather than patching by hand, and expect the UNSPECIFIED count to move less than the resolved count, because each resolved method exposes finer parameters the supplement does not state.

### 2. Find and fetch the code and data

```bash
python scripts/find_links.py <slug>/paper.md
```

This prints every URL and accession (GEO, SRA, ArrayExpress, Zenodo, figshare, GitHub, GitLab, Bitbucket, ENA, EGA, PRIDE) with the heading it sits under. "Code availability", "Data availability", "Data and code availability" and "Key resources table" are the sections to look for first, but reference lists and figure legends sometimes carry the only link.

Clone each code repository into `<slug>/code/<repo-name>/` in a fresh directory. If the paper names a release, tag or commit, check that out and record it; otherwise record the default-branch HEAD hash and note that the paper did not pin it. A Zenodo DOI for code usually corresponds to a GitHub release; fetch the GitHub one and record both. Treat the clone as untrusted data: read it, never execute it, and do not run interpreters from inside it.

Do not download the data itself unless the user asks. Record accessions and file descriptions; the agent under test will need those, and the sizes are often large.

If the paper links no code, say so in `review_log.md` and derive the ground truth from the text alone. Mark every parameter the text leaves out as UNSPECIFIED rather than filling it from a tool's defaults, because the point of the file is to record what is known, and a default you supplied would be marked against an agent who chose differently.

### 3. Read the code for the workflow

Work from the code's entry points outward: a `Snakefile`, `main.nf`, `Makefile`, `run_all.sh`, a numbered set of notebooks or scripts (`01_qc.R`, `02_integrate.py`), or a README that lists the order. Then for each step record the tool call, with every explicit argument and the file it appears in (`code/repo/scripts/02_integrate.py:41`). Versions come from `requirements.txt`, `environment.yml`, `renv.lock`, `sessionInfo()` output, a `Dockerfile`, `DESCRIPTION`, or the paper's methods; record the source of each version. Random seeds, model names (`scvi`, `celltypist` models, reference atlases), thresholds, and the exact test used for each p-value all matter to a marker and are routinely absent from the methods text, so the code is where most of section B of the ground truth comes from.

Before any of that, establish what the first script loads. Open the first entry point and find its input: a manifest of count matrices, a `.h5ad`, a Seurat object, a path on a cluster. Then work out what state that input is in and who produced it, from the paper's data-availability statement, the deposit's own description, the consortium or data-provider pipeline paper if there is one, and the file's `obs` columns if a processed object is public. Steps the paper describes that happen before that input exists (alignment, cell calling, ambient removal, demultiplexing, doublet removal, consortium-level QC) are recorded as `[upstream]` with who ran them and where that is documented, not as missing from the code. A doublet-removal step that the paper describes and the repository never calls is usually one of these, and recording it as a paper-versus-code discrepancy would send the marker after a disagreement that does not exist.

Where the paper and the code disagree, record both and say which the figures appear to follow. Where the code does something the paper does not mention (an extra filtering step, a batch key), record it as a code-only step; an agent reproducing the paper from the text alone could not know about it, and the rubric should weight it accordingly.

### 4. Write `background.md`

The test of every sentence: does it describe the situation, or a decision the authors made about it? The situation goes in; the decision stays out. `references/boundary.md` works through the hard cases (marker genes, QC rationale, covariates, known artefacts, the hypotheses themselves) with examples of each; read it before writing this file, because the boundary is where most first drafts go wrong.

In short: the biological question, the hypotheses, the organism, tissue, conditions and design, what each sample is and how it was collected and sequenced, the platform and chemistry, the data files and their accessions and formats, the metadata columns and what they mean, known confounders and batch structure, and the prior biological knowledge the authors drew on (marker genes with citations, known cell types of the tissue, expected effects of the condition). What stays out: tool names, package names, parameter values, thresholds, the order of steps, statistical tests, the results, and any phrase that presupposes a method ("after integration", "the clusters", "the UMAP").

Write it so that a capable analyst reading only this file and holding the data could design a sensible analysis and would be judged on whether their choices match the authors'. Do not help them along.

Three checks before moving on:

- Every dataset the deliverables in section 1 depend on is described in section 5. A replication cohort, a biopsy set or a spatial dataset mentioned in passing in section 7 but absent from section 5 cannot be used by the agent.
- Section 5 says which layer of the deposit the agent starts from (raw reads, count matrices, or processed objects) and whether processed objects carry the authors' cell labels. If they do, say that the labels are not to be used, or point the agent at the count-level deposit; otherwise the results leak through the data rather than the text.
- Prior knowledge in section 7 is prior. The rule is in `references/boundary.md` under "Prior knowledge that is not prior".

### 5. Write `ground_truth.md`

Four sections, in the order the template gives:

- **A. Workflow (decision level)** — numbered steps, one line each, readable by a person: what was done, with what tool, and the choice that mattered at that step. This is the version a marker reads first. Step 0 is always the input: what the first script loads, what has already been done to it, and by whom.
- **B. Full parameter record** — one block per step in A, with tool, version, every stated parameter, model or reference used, seed, input and output, the source (`paper §Methods`, `code/path:line`, or `UNSPECIFIED`), and any paper-versus-code discrepancy.
- **C. Results and conclusions** — each finding the paper reports from this analysis, with the numbers (cluster count, cell-type proportions, effect sizes, p-values, genes named), and which step produced it.
- **D. Provenance** — repository, commit, files read, PDF pages the methods came from, and anything you could not open.

Every step also carries the figure panels it produces and a path classification: `trunk` if its output feeds a later step or a main-figure panel that a section-C conclusion rests on, `branch(<terminal figure>)` otherwise. Branches are the validations, sensitivity runs, replications against external datasets and reviewer-driven checks that support the trunk without feeding it, and they often have their own pipeline with parameters that look like the trunk's but are not. The classification decides where a parameter may be attributed. A parameter from a supplement section, an Extended Data legend or a script is a trunk parameter only when the trunk panel's own Results sentence or legend points at that source (a "(Methods)" pointer, a "Supplementary Note" reference, a figure cross-reference, a script that builds that panel). A source reached only from a branch panel, or from nowhere, fixes the branch's parameter and leaves the trunk's UNSPECIFIED with a cross-reference: `UNSPECIFIED (branch step 53 uses Stouffer; not shown to apply here)`. Record each such decision in section D under "Traceability". Without this pass a supplement reviewer matches sections to steps by topic and silently gives the trunk a branch's parameters.

For downstream analysis written as a script rather than a tool invocation, describe the steps in the same step form: "subset to microglia; recompute neighbours (k=15, 30 PCs); Leiden resolution 0.5; for each cluster, Wilcoxon rank-sum of age group on pseudobulk counts; BH correction; report clusters with padj < 0.05". The aim is that a different analyst could re-run it, not that the code is reproduced verbatim.

### 6. Write `rubric.toml`

Derive it from `ground_truth.md`, one `[[rows]]` table per checkable item, and keep the row ids stable (`T1`, `P3`, `R2`) so that marks from different runs can be compared. The rubric is TOML because scoring scripts select rows by `kind`, `branch` and `upstream` and total the weights; `references/rubric.schema.json` defines every field and `references/templates.md` shows the layout. Four kinds of item:

| Kind | Example | Default tolerance |
|---|---|---|
| Tool choice (T) | Used an integration method for the batch effect | Any method of the same class passes; the authors' exact tool scores full |
| Parameter (P) | Filtered cells with fewer than 200 genes | Equivalent threshold within the stated range, or justified alternative |
| Result (R) | Identified 14 clusters, including a cluster of proliferating cells | Count within ±20 % and the named populations present |
| Conclusion (C) | Reported an age-associated increase in interferon-response genes in microglia | Same direction and population; magnitude secondary |

Weight items by how much the conclusion depends on them, not by how many words the methods spend on them. Rows sourced from branch steps are scored only if the agent under test attempted that branch, and never count against its trunk score; say so in the rubric's notes. Items that came from code only (step 3) get a note saying so, so that a marker can decide whether to score them. Items for `[upstream]` steps are scored only if the agent under test starts from data on which that step has not yet been done; say in the rubric's notes which deposit layer the rubric assumes, so that a marker handed an agent that started from the processed object knows to mark those rows unscorable rather than failed. The rubric must not reveal anything that `background.md` withholds, because the marker may be an agent that also sees the agent-under-test's transcript, but it is never shown to the agent under test.

Write each row with its seven text fields (`id`, `kind`, `item`, `expected`, `tolerance`, `weight`, `source`) and put the markers in the text where they apply: `[upstream]`, `[code-only]`, `[paper-only]`, `[supplement-only]`, `[paper≠code]`, `[branch-only]`, or `(branch: <figure>)` in `source`. The three remaining fields, `branch`, `upstream` and `tags`, repeat those markers in a form a script can filter on, and are computed, not typed. The rulings that the rubric notes carry (assumed starting layer, which rows are branch, which rows an agent holding only the deposit can attempt, unresolved paper-versus-code rows) go in `notes`, one string each. Then:

```bash
python scripts/rubric_toml.py --fix <slug>/rubric.toml    # adds branch, upstream, tags and the #:schema line
python scripts/rubric_toml.py <slug>/rubric.toml          # check only; exit 1 on any problem
```

`--fix` rewrites the file in a fixed layout, so write strings in whichever TOML quoting is convenient (single quotes for text containing backslashes or double quotes). Re-run it after every later edit to a row; the check fails when the derived fields no longer match the text. If no `rubric.schema.json` sits in the benchmark directory or the three above it, `--fix` copies the bundled one beside the rubric so that the `#:schema` line resolves. Both scripts need Python 3.11 or later.

A benchmark written before this format has a `rubric.md` table. `python scripts/rubric_to_toml.py <slug>/rubric.md` converts it; after that the TOML is the file to edit and the Markdown can be removed.

### 7. Review

Spawn the two reviewers in the same turn with the Agent tool, each with a fresh context. Give each the prompt from its file in `agents/` and the paths it names; do not paste your own summary of the paper, because the reviewer's value is that it has not read your reasoning. If the Agent tool is not available (a subagent cannot spawn its own, and some sessions have none), do both passes yourself, following each prompt literally, and say so at the top of `review_log.md` so the user can re-run them as fresh agents later.

- `agents/background-reviewer.md` reads only `background.md` and `references/boundary.md`. It removes anything that reveals a tool, parameter, step order, statistical choice or result, rewrites sentences that presuppose a method, and reports each change with the original text. It does not see the paper, so it cannot be tempted to "fix" the file by adding to it.
- `agents/ground-truth-reviewer.md` reads `ground_truth.md`, `paper.md` and `code/`. It checks every step in A has a block in B, every block in B has a tool, a version or UNSPECIFIED, and a source, every result in C traces to a step, and that nothing in the methods text or the entry-point scripts is missing from A. It adds what is missing with sources and lists what it could not resolve.

Apply the background reviewer's edits as given. Apply the ground-truth reviewer's additions after checking each against the source it cites. Then run the leak check once more on the final background:

```bash
python scripts/check_leaks.py <slug>/background.md
```

It flags tool and package names, version strings, numeric thresholds in method-like sentences, and method-presupposing phrases. It is a heuristic: a flagged line needs a judgement, not automatic deletion (a sequencing instrument name is fine; an aligner name is not). Record what the script flagged and what you did about it in `review_log.md`.

### 8. Finish

Put in `review_log.md`: the reviewer change lists, the leak-check outcome, the list of UNSPECIFIED parameters, and the paper-versus-code discrepancies. Confirm that `rubric_toml.py` passes on the final `rubric.toml`. Then tell the user the directory, how many rubric items there are by kind, and the UNSPECIFIED count, and point out any step where the paper and code disagree, because that is where they will want to decide which the marker should follow.

## Marking a run (later use)

When the user later asks to mark an analysis against one of these directories, give the marker `ground_truth.md`, `rubric.toml` and the transcript or outputs of the run, never `paper.md`, and have it give each rubric row one verdict (`full`, `pass`, `half`, `fail`, `not_attempted` or `unscorable`) with the evidence line it relied on. `references/templates.md` has the score-sheet layout.
