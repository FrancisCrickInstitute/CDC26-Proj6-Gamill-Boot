---
name: ad-sc-claim-reproducer
description: Reproduce the differential-expression claims of a single-cell or single-nucleus Alzheimer's disease paper. Reads the paper, extracts claims of the form "gene X is up/down in cell type Y in AD" (plus brain region when stated), finds the authors' code and reruns it, or writes code that mirrors the paper's stated DE method when no code exists, then scores each claim as reproduced, direction-only, contradicted, not reproduced or untestable. Runs on the Crick NEMO cluster against data already downloaded there. Use this skill whenever the user hands over an AD / neurodegeneration scRNA-seq or snRNA-seq paper (PDF, DOI, title) and wants to check, reproduce, validate, re-analyse or compare its findings, mentions the data challenge, reproducibility of AD single-cell studies, or asks whether a paper's up/down-regulated genes hold up, even if they don't say "reproduce".
---

# Reproducing DE claims from single-cell AD papers

The goal is a per-claim verdict on whether a paper's differential-expression findings hold up when the analysis is rerun on the deposited data. The basic unit is a **claim**: a gene, a cell type, a direction (up or down) and a comparison (usually AD vs control). Brain region is optional detail. Results from many papers will later be compared against each other, so keeping the output tables in the exact formats below matters more than polish.

All compute happens on NEMO. Use the **nemo** skill (nemo-guardrails plugin) for every cluster interaction: connecting, registering the analysis dir, submitting jobs. Read its SKILL.md before the first cluster command if it is not already loaded.

## Hard rules

- **Never read or write `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/META_DATA.xlsx` without first asking the user and getting a yes.** This is an organisation rule. It applies to listing its contents, opening it in pandas, copying it, everything. If you think you need it, say why and ask.
- Never invent a cluster path. Ask the user where the paper's data lives on NEMO, or find it with a bounded `ls`/`find -maxdepth`.
- No heavy compute on the login node. DE runs go through `sbatch`.
- Write only into an analysis dir agreed with the user and registered via the nemo skill.

## Workflow

### 1. Extract claims from the paper

Read the abstract and the results section (figure legends and supplementary DE tables help but are secondary). Keep only claims that are:
- from single-cell or single-nucleus data (not bulk, not proteomics, not IHC validation),
- about differential expression of a named gene in a named cell type or subtype,
- tied to AD (AD vs control, pathology-high vs low, Braak stage, APOE4 carriers vs non-carriers in an AD cohort, or a disease-associated subtype vs a reference subtype, e.g. ARM vs homeostatic microglia). For subtype comparisons put the subtype in `cell_type` and the reference in `comparison` (`vs homeostatic`, `vs rest`).

You decide what counts as a claim; the user does not supply them. Prefer specific claims ("APOE is down in astrocytes") over vague ones ("many genes changed in microglia"); skip the vague ones. If the paper names a gene set or pathway, only record individual genes that are explicitly named. Aim for every qualifying claim in the abstract and the key ones from the results, typically 5–30 per paper.

Write `claims.csv` using the columns in `assets/claims_template.csv`:

| column | meaning |
|---|---|
| claim_id | `C01`, `C02`, ... |
| gene | HGNC symbol as written in the paper (note aliases in `notes`) |
| cell_type | the paper's label, verbatim (e.g. "Ex4", "DAM microglia", "Oligodendrocytes") |
| direction | `up` or `down` in the disease/case group |
| comparison | e.g. `AD vs control`, `high vs no pathology`, `APOE4 vs APOE3 (AD)` |
| brain_region | e.g. `prefrontal cortex`, `entorhinal cortex`, or blank |
| sex_subset | blank unless the claim is sex-specific |
| paper_method | the DE test the paper says it used for this claim |
| paper_effect | logFC / p / padj if reported, else blank |
| source | `abstract`, `results p.5`, `Fig 3b`, ... |
| quote | a short excerpt (under ~20 words) supporting the claim |
| notes | anything ambiguous |

Show the user the claims table and a one-line note of what you excluded before moving on. This is a cheap checkpoint and catches misreadings early.

### 2. Find the authors' code

Check, in order: the "Code availability" and "Data availability" statements, Methods, supplementary info, GitHub/GitLab/Zenodo/Figshare links in the paper, and a web search for the paper title + "github". Record what you found (URL, commit/tag, language) in `provenance.md`.

- **Code found:** clone it into the registered analysis dir. Identify the script that produces the DE results behind the claims. Adapt only what is needed to run (paths to the NEMO data, container, output location); don't "improve" the method. Note every change in `provenance.md`. If it won't run after reasonable effort (missing intermediate files, unpinned dependencies that changed behaviour), say what broke and fall through to step 3, keeping the authors' parameters where you can read them.
- **No code:** go to step 3.

### 3. Write code that mirrors the paper's method

Mirror what the paper says it did, not what you think is best practice. The question being asked is "does the published result reproduce as published". Read `references/de-methods.md` for how to implement the common methods (Wilcoxon, MAST, MAST with random effects, Poisson mixed models, pseudobulk DESeq2/edgeR/limma, nebula) and the parameters to pull out of Methods.

From the Methods, extract and record in `provenance.md`: QC thresholds, normalisation, which cells/donors were included, the cell-type labels used, covariates, the test, the multiple-testing correction, and the significance and fold-change cutoffs. Where the paper is silent, use the tool's default and log it as an assumption.

Cell types: use the authors' annotations from the deposited metadata whenever they exist, because re-annotating introduces a second source of disagreement. Only re-annotate if no labels were deposited, and say so.

When re-annotating subtypes, watch for circularity. Naming clusters by the marker genes you will then test makes those DE claims true by construction. Naming them by pathology group makes composition claims true by construction. Flag affected claims in `claims.csv` notes, and run a sensitivity check that names subtypes the other way. Write proposed labels to an editable file and have a person review them before DE.

Run only the cell types and comparisons that the claims need.

**Write it as a reusable pipeline, not a one-off script.** The user will run it on the paper's data and on their own datasets. So:
- Put every paper parameter (QC thresholds, HVG counts, clustering settings, DE test and cutoffs) in one `config.yaml`, with the Methods as the default values.
- Accept raw counts as `.h5ad` or per-sample 10x outputs, with a configurable sample column.
- Provide entry points for data that is already processed: a config key per annotation level (cell type column, subtype column) that skips the matching clustering step, plus a rename map from the user's labels to the paper's. Never require the user's labels to match the paper's spelling.
- Make study-specific metadata (pathology scores, genotypes) optional. The DE claims should still be scored without it, and only the analyses that need it should skip, with a message.
- Split the work into numbered steps with sbatch scripts, and stop for human review wherever the paper made a judgement call (such as naming clusters).
- Ship a synthetic-data smoke test with planted signals, and run it before handing the code over. Also test the "already annotated" route with differently-named labels.
- Write a README with a "run on your own dataset" section showing each starting point. Submit with `sbatch` via the nemo skill. Write `scripts/` into the analysis dir so the run is rerunnable.

Produce `de_results.csv` with at least: `gene, cell_type, comparison, logFC, pval, padj, method`. `logFC` is positive when higher in the case group. Include every gene tested in the relevant cell types (not only significant ones) so non-significant claims can be scored.

### 3b. Write the main-claim script

Alongside the full pipeline, write one self-contained script, `<firstauthor><year>_main_claim.py`, that tests the paper's single headline claim. It's the quick check a user can run on any dataset without the full pipeline. `assets/example_main_claim_nguyen2020.py` is a worked example; follow its shape.

- **Pick the claim.** Choose the abstract's central finding, stated as one gene, one cell type and one direction (e.g. "CD163 up in ARM vs homeostatic microglia"). If the headline isn't a DE claim (e.g. a proportion change), use the DE claim that underpins it and say so in the docstring.
- **Docstring header.** State the claim, the paper's effect size and threshold, the source section, the usage for each route, and the outputs.
- **One file, no config.** Hard-code the paper's parameters as named constants at the top, and take the user's column and label names as command-line arguments.
- **Routes.** At minimum: (1) groups already labelled, with label arguments mapping the user's names onto the paper's; (2) parent cell type labelled, where the script subclusters and names groups itself. Exit with a clear message for anything it can't do.
- **No circularity.** If the script names groups itself, it must not use the tested gene to do so. Name them from the paper's other markers and print the naming table for review.
- **Verdict.** Write one row in the same format as `verdicts.csv`, with the paper's effect beside ours, plus the full DE table and a `run_info.json`. Print a three-line CLAIM / OURS / VERDICT summary.
- **Test it** on synthetic data, covering both routes and a negative control (a wrong group label must not reproduce).
- **Language follows the paper.** If the paper's statistics are R-based (MAST, lme4, DESeq2), write the script in R; otherwise Python. `assets/example_main_claim_dharshini2026.R` is the R example: a mixed model with a donor random effect, pseudobulk, bootstrap, and its own `.h5ad` reader.
- **Same script, all claims.** Give it `--target / --comparison / --regions / --genes all` arguments so the full claim set is the same file run as a job array, not a second codebase.

### 4. Score the claims

Make `celltype_map.csv` (`paper_label,data_label`) mapping each claim's cell type to the label in `de_results.csv`. Subtypes can map to themselves; a claim about a broad class can map to the broad class if the data has it. Leave it unmapped rather than guess.

Then run:

```bash
python scripts/score_claims.py claims.csv de_results.csv --celltype-map celltype_map.csv \
    --alpha 0.05 --out verdicts.csv
```

Use the paper's own significance threshold for `--alpha` (and `--min-abs-logfc` if it used one).

If the paper only calls a gene DE when several methods agree (e.g. "high-confidence" = mixed model AND pseudobulk/bootstrap), score twice: once on the primary method alone, and once on a copy of `de_results.csv` where `padj` is set to 1 for genes that fail the consensus. Report both. In testing, a mixed model alone gave many false positives that the consensus removed. Verdicts:

| verdict | meaning |
|---|---|
| reproduced | same direction, significant at the paper's threshold |
| direction_only | same direction, not significant |
| not_reproduced | opposite direction, not significant |
| contradicted | opposite direction and significant |
| untestable | gene or cell type absent, or comparison not possible with the data |

Read the script's output and add a human `reason` for every `untestable` and `contradicted` row.

### Practical notes from earlier papers
- **Check the counts type.** Some papers analyse unspliced or intronic counts only. Check which matrix the deposited data holds before comparing.
- **The published page may truncate.** If it cuts off before the Methods, use the preprint's Methods, and take any version or tool changes from the published text. Record which source gave what.
- **Code can hide in a Zenodo DOI** in the reference list or code statement. Always try to open it before writing from scratch.
- **R environments: install every package in one solve.** Adding Seurat later upgraded `Matrix` and made `lme4` segfault.
- **MAST with a single gene fails** (a dimension is dropped). Fit a passenger gene alongside and remove it from the results.
- **Testing only the claim genes is not genome-wide FDR.** Say so in the output, and offer `--genes all` (run via sbatch, since glmer on every gene is slow).

### 5. Report

Write `summary.md`:
1. Paper (title, first author, year, DOI) and dataset path on NEMO.
2. Code route: authors' code / authors' code adapted / written from scratch, and why.
3. Verdict counts, then the verdict table.
4. Deviations from the paper and assumptions made.
5. Likely explanations for failures (different cell-type definitions, donor vs cell-level testing, missing covariates, data subset deposited differs from analysed).

End with the list of files written on NEMO and any jobs submitted, as the nemo skill requires.

## Output folder

```
<analysis_dir>/<first-author-year>/
├── claims.csv
├── provenance.md
├── celltype_map.csv
├── de_results.csv
├── verdicts.csv
├── summary.md
├── <author><year>_main_claim.py  # single-script test of the headline claim
├── config.yaml       # all paper parameters + own-data entry points
├── README.md         # how to run on the paper's data and on your own
├── scripts/          # authors' adapted code or the numbered pipeline steps
├── slurm/            # sbatch scripts
└── tests/            # synthetic smoke test
```

Use the same folder name pattern for every paper (e.g. `mathys-2019`) so results across papers can be gathered later.
