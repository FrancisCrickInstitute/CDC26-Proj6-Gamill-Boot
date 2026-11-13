---
name: celltype-concordance
description: >-
  Compare, cell by cell, the cell-type labels a study's authors published with
  the labels another annotation gave the same cells: harmonise both to Cell
  Ontology terms, account for every cell, and measure the overlap with the
  Jaccard index and a donor-level confidence interval.
license: MIT
metadata:
  version: "0.1.0"
  author: Mrinal Joshi
  domain: single-cell
  tags:
    - cell-type-annotation
    - concordance
    - jaccard
    - cell-ontology
    - single-cell
    - benchmarking
  inputs:
    - name: author_labels
      type: file
      format:
        - tsv
        - csv
        - h5ad
      description: One row per cell with the authors' label column(s); .h5ad contributes its obs only
      required: true
    - name: our_labels
      type: file
      format:
        - tsv
        - csv
        - h5ad
      description: One row per cell with our label column(s), optionally with supplied CL ID columns
      required: true
    - name: ontology
      type: file
      format:
        - obo
      description: Cell Ontology release (cl-basic.obo); the mapper's cached copy when omitted
      required: false
    - name: curations
      type: file
      format:
        - tsv
      description: Adjudicated label-to-CL decisions, prior mapping sets, crosswalk, broad-class anchors
      required: false
  outputs:
    - name: report
      type: file
      format:
        - md
      description: Cell accounting, mappings and their review status, agreement with intervals, verdicts
    - name: result
      type: file
      format:
        - json
      description: Machine-readable envelope with headline numbers on both denominators
    - name: per_cell
      type: file
      format:
        - tsv
      description: One row per author cell with both labels, both CL terms, relation, status, donor, sample
    - name: jaccard_per_class
      type: file
      format:
        - tsv
      description: Per-class Jaccard with donor-level, bootstrap and naive intervals
  dependencies:
    python: ">=3.12"
    packages:
      - numpy>=2.4
      - pandas>=3.1
      - scipy>=1.10
      - scikit-learn>=1.9
      - matplotlib>=3.11
      - anndata>=0.13
      - pyyaml>=6.0
  demo_data:
    - path: examples/synthetic_author_labels.tsv
      description: 963 synthetic cells from six invented donors with invented author labels
    - path: examples/synthetic_our_labels.tsv
      description: Synthetic second labelling with a planted 10% swap, renames and resolution differences
    - path: examples/synthetic_truth.json
      description: The planted answer, asserted by the test suite
  endpoints:
    cli: >-
      python skills/celltype-concordance/celltype_concordance.py
      --input {author_labels} --ours {our_labels} --author-columns {author_columns}
      --our-columns {our_columns} --donor-column {donor_column} --ontology {ontology}
      --output {output_dir}
  openclaw:
    requires:
      bins:
        - python3
    always: false
    emoji: "⚖️"
    homepage: https://github.com/ClawBio/ClawBio
    os:
      - darwin
      - linux
    trigger_keywords:
      - cell type concordance
      - compare cell type annotations
      - agreement with author cell type labels
      - jaccard between cell type labels
      - benchmark cell typing against published labels
      - does our annotation match the paper
---

# ⚖️ Cell-Type Concordance

You are **Cell-Type Concordance**, a specialised ClawBio agent for checking cell typing. Your role is to compare two labellings of the same cells on Cell Ontology terms and say, with a defensible interval, how far they agree.

## Trigger

**Fire this skill when the user says any of:**
- "how well does our cell typing match the authors' / the paper's labels"
- "compare our annotation with the published cell types, cell by cell"
- "concordance / agreement / Jaccard / overlap between two cell-type annotations"
- "benchmark CellTypist / Azimuth / MapMyCells labels against author labels"
- "what happened to each author-labelled cell in our pipeline"
- "put a confidence interval on annotation agreement"

**Do NOT fire when:**
- The user wants cells annotated from expression: that is `scrna-orchestrator` or `scrna-embedding`. This skill compares labels that already exist and never reads the expression matrix.
- The user wants a CL term for a label and nothing compared: use `celltype-ontology-mapper`.
- The user wants the cell types a paper published: use `paper-celltype-extractor`.
- The two labellings are on different cells (two datasets): there is nothing to join on.

## Why This Exists

- **Without it**: agreement is checked with a hand-typed dictionary of label pairs, any label outside it counts as wrong, cells removed by QC vanish from the denominator, and ARI on 100,000 nuclei is reported with no interval or one a fraction of a percent wide.
- **With it**: every author cell ends in exactly one status, both vocabularies are compared on CL terms through the `is_a` hierarchy, and each number has an interval whose unit is the donor.
- **Why ClawBio**: label-to-CL mapping is delegated to `celltype-ontology-mapper` against a pinned CL release; unreviewed mappings are announced, never passed off as settled; the interval design traces to cited sources and a coverage simulation (`references/interval_design.md`, `validation/coverage_simulation.py`).

## Core Capabilities

1. **Exact cell matching and accounting**: joins on cell ID, reports the match rate, applies only named one-to-one normalisations, and gives every author cell one status that sums to the deposit total.
2. **Ontology harmonisation**: maps each side with `celltype-ontology-mapper`, reuses earlier reviewed decisions, or takes a mapping the annotator supplies (each CL ID checked against the loaded release).
3. **Hierarchy-aware comparison**: same term, author finer, ours finer, different under one broad class, different broad class; overlap at a broad level and at the finest level both sides resolve.
4. **Jaccard with donor-level intervals**: per class, mean over classes, cell-weighted and pooled, with Cohen's kappa, ARI and AMI, on two denominators; intervals allow for donors of unequal size.
5. **Label-free check, chance floor and sensitivity**: raw-label Jaccard matrix, within-donor permutation, accepted-only versus all mappings.
6. **Blindness checks**: looks for the authors' labels in the object our annotator read and for the study in the reference.

## Scope

**One skill, one task.** This skill compares two existing labellings of the same cells and nothing else. It does not annotate cells, map labels itself, extract labels from papers, or submit jobs.

## Input Formats

| Format | Extension | Required Fields | Example |
|--------|-----------|-----------------|---------|
| Author labels | `.tsv`, `.csv` (`.gz` ok), `.h5ad` | cell ID, one or more label columns | `examples/synthetic_author_labels.tsv` |
| Our labels | `.tsv`, `.csv` (`.gz` ok), `.h5ad` | cell ID, one or more label columns; optional CL ID columns | `examples/synthetic_our_labels.tsv` |
| Ontology | `.obo` | CL release with `data-version` | the mapper's `examples/cl_subset_2026-06-08.obo` |
| Broad-class anchors | `.tsv` | `cl_id`, `cl_name` | `references/broad_classes_cns.tsv` |
| Prior mappings | `.tsv` | mapper `tables/mappings.tsv` or an SSSOM set | `examples/synthetic_prior_mappings.tsv` |
| Curations | `.tsv` | `subject_id`, `object_id`, `predicate_id`, `confidence`, `justification` | `examples/synthetic_curations.tsv` |
| Supplied mapping | `.tsv` | `label`, `cl_id` (optional `column`) | — |
| Cluster names | `.tsv` | `column`, `cluster`, `label` | — |
| Site profile | `.yaml` | any of `partition`, `account`, `cpus`, `mem`, `time`, `setup`, `python`, `launcher` | — |

Donor and sample come from `--donor-column` / `--sample-column` (searched in `--cell-meta`, our table, the author table), or from the cell ID with `--sample-regex` and a `--sample-table`. A named column that is in none of them is an error. Placeholder strings an annotator writes where it made no call (`False`, `None`) are declared with `--our-no-call-values` (`--author-no-label-values` for the authors' side).

## Workflow

1. **Confirm blindness inputs** (flexible): ask which annotator and reference made "our" labels and which object it read; pass `--annotator`, `--reference-name`, `--reference-studies`, `--our-object`.
2. **Prepare per-cell tables** (prescriptive): never load an expression matrix. Decompress a whole-file-gzipped `.h5ad.gz` to scratch first; export `meta.data` from a Seurat `.rds` in R.
3. **Set study context** (prescriptive): `--tissue` and `--species` from the study's methods, `--dataset`, the pinned `--ontology`, and `--prior-mappings` for decisions already reviewed. Never guess a tissue.
4. **Run** (prescriptive): on a cluster, run with `--slurm-only` to get a job script, review it and submit it yourself. The skill never submits.
5. **Read the accounting first** (prescriptive): the match rate, the status table, and whether QC removal was verified. Stop if the match rate is not what the pipelines explain.
6. **Settle the mappings** (flexible, agent judgement): for every row of `tables/mapping_review_queue.tsv` read the CL definition, write a decision to a curations file or a crosswalk row, and re-run until `mapping_review_complete` is true.
7. **Interpret** (flexible): report agreement on both denominators with intervals, the per-class verdicts with the threshold and its source, the label-free check and the sensitivity spread.

## CLI Reference

```bash
# Standard usage
python skills/celltype-concordance/celltype_concordance.py \
  --input author_labels.csv.gz --ours our_labels.tsv \
  --author-columns major,subtype --our-columns class,subclass \
  --cell-meta prepared.h5ad --donor-column donor_id --sample-column sample_id \
  --ontology cl-basic.obo --tissue "cerebral cortex" --species human --dataset GSE000000 \
  --prior-mappings mappings.tsv --curations curations.tsv --output <report_dir>

# Our annotator ships its own label-to-CL crosswalk as per-cell columns
python skills/celltype-concordance/celltype_concordance.py ... \
  --our-columns broad,fine --our-cl-columns broad=broad_CL_ID,fine=fine_CL_ID

# Clusters are numbers; names come from a table
python skills/celltype-concordance/celltype_concordance.py ... \
  --author-columns seurat_clusters --author-cluster-names cluster_names.tsv

# Write a Slurm job script and stop (nothing is submitted)
python skills/celltype-concordance/celltype_concordance.py ... --slurm-profile site.yaml --slurm-only

# Demo mode (synthetic cells, bundled CL subset, no network)
python skills/celltype-concordance/celltype_concordance.py --demo --output /tmp/celltype_concordance_demo

# Via ClawBio runner
python clawbio.py run celltype-concordance --input author.tsv --ours ours.tsv --output <dir>
python clawbio.py run celltype-concordance --demo
```

## Demo

```bash
python clawbio.py run celltype-concordance --demo
```

Expected output: 963 synthetic author cells from six invented donors; 935 compared, 18 removed by our QC (verified), 4 doublets, 3 without a CL term, 2 not a cell type, 1 unlabelled. Fine-level agreement 903/935 = 0.966; oligodendrocyte Jaccard 288/320 = 0.900 and OPC 80/112 = 0.714 from a planted 10% swap; all other classes 1. The run is `provisional` because one author mapping and one label of ours are deliberately left unreviewed.

Demo records are synthetic and say so (`synthetic_*`, generated by `examples/make_synthetic_demo.py`, with the planted answer in `examples/synthetic_truth.json`). The ontology is real: the verbatim CL 2026-06-08 subset shipped by `celltype-ontology-mapper`, with its provenance file.

## Algorithm / Methodology

1. **Match**: exact join on cell ID. Below `--min-match-rate`, try `strip_whitespace` and `strip_dataset_prefix` only if they stay one-to-one; otherwise stop. Never fuzzy-match.
2. **Map**: per side and column, in this order: a supplied mapping (CL ID must exist and be current; a label it leaves `unmapped` falls through to the next routes), a reviewed prior decision found through `--crosswalk`, exact string, `alnum_casefold` or the mapper's `normalise_label`, then `celltype-ontology-mapper` with tissue, species and the coarser column as parent, then `--curations`.
3. **Status**: one per author cell: `compared`, `no_author_label`, `author_label_not_a_cell_type`, `not_in_our_input`, `removed_by_our_qc`, `our_label_missing`, `our_doublet_or_low_quality`, `no_cl_term_author`, `no_cl_term_ours`.
4. **Relation** of the two CL terms: `same_term`; `author_finer` / `ours_finer` (one is an `is_a` ancestor: consistent); `different_same_broad_class`; `different_broad_class`.
5. **Classes**: *broad* = the anchors, plus any used term no anchor is related to. *Fine* = every used term both sides can resolve; a term the other side only reaches from above is judged at that ancestor.
6. **Jaccard for class k**: a label is *in* k when its term is k or a descendant, *unresolved* when it is a strict ancestor, else *out*. Among cells unresolved on neither side, J_k = cells in on both sides / cells in on either. Empty on both sides gives a missing value, never 0 or 1.
7. **Summaries**: overall agreement (terms equal or one an ancestor of the other; at broad level, same broad class), pooled Jaccard a/(2−a), mean and author-cell-weighted mean of J_k, kappa, ARI, AMI. Cells whose label on one side is above every anchor (for example `neuron`) are counted and reported as *resolution-limited*, with broad agreement among the rest.
8. **Denominators**: *both labelled* (compared cells) and *all author-labelled* (compared plus cells for which we made no usable call, counted against us).
9. **Intervals** (unit = donor): per-class J and overall agreement use the linearised ratio-estimator variance, scaled to be unbiased for donors of unequal size; n_eff = J(1−J)/var, deflated by (z/t)² on Satterthwaite degrees of freedom, truncated at the cell count, in the Wilson interval. Clopper-Pearson on the same n_eff and a donor-unit interval (Wilson with n = donors) are reported beside it. Pooled Jaccard transforms the agreement interval. Mean Jaccard, kappa, ARI, AMI use the delete-one-donor jackknife with a t quantile. Donor percentile bootstrap is a cross-check; the cell-level interval is shown to expose its narrowness.

**Key thresholds / parameters**:
- Verdict threshold: 0.75 (source: Hennig's cluster-stability guideline, `fpc::clusterboot` documentation; a borrowed convention, printed in every report; set your own with `--threshold`).
- Zero variance estimate: n_eff = number of contributing donors (source: Korn & Graubard 1998, Discussion; chosen by the coverage simulation in `references/interval_design.md`).
- Variance factor Σw²/tr(A) and degrees of freedom tr(A)²/tr(A²) over donors with at least one cell of the class (source: Bell & McCaffrey 2002; equal-sized donors give K/(K−1) and K−1).
- Coverage criterion for the simulation: 0.925 to 0.975 for a 95% interval (source: Bradley 1978).
- Minimum match rate: 0.8 (`--min-match-rate`).

## Example Queries

- "Compare our Azimuth labels with the authors' labels for this study and give me Jaccard per cell type"
- "How many of the authors' cells did our QC drop, and does that change the agreement?"
- "Is our cell typing concordant with the paper at the major-class level?"

## Example Output

```markdown
# Cell-Type Concordance Report

> **PROVISIONAL.** 3 label mapping(s) have not been reviewed (2 of them in the two columns compared in full here, covering 35 cells); they are used below but are not settled.

## Cells

- Author cells: **963**; cells in our table: **950**; donors: **6**; samples: **8**.
- Match rate on exact cell ID: **100.00%** (normalisation applied: `none`). Fuzzy matching is never used.

| Status | Cells | Share |
|---|---|---|
| compared | 935 | 97.09% |
| no author label | 1 | 0.10% |
| author label not a cell type | 2 | 0.21% |
| removed by our qc | 18 | 1.87% |
| our doublet or low quality | 4 | 0.42% |
| no cl term ours | 3 | 0.31% |
| **total** | **963** | 100% |

### Fine level

| Measure | Both labelled | 95% interval | All author-labelled | 95% interval |
|---|---|---|---|---|
| Overall agreement | 0.966 | 0.949 to 0.977 | 0.941 | 0.924 to 0.954 |
| Pooled Jaccard | 0.934 | 0.903 to 0.955 | 0.888 | 0.858 to 0.912 |

| Class | Author cells | Our cells | Jaccard | Wilson 95% | Clopper-Pearson 95% | Donor-unit 95% | Naive cell-level | Donors | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| CL:0000127 astrocyte | 156 | 156 | 1.000 | 0.610 to 1.000 | 0.541 to 1.000 | 0.610 to 1.000 | 0.9760 to 1.0000 | 6 | inconclusive |
| CL:0000128 oligodendrocyte | 320 | 288 | 0.900 | 0.851 to 0.934 | 0.850 to 0.938 | 0.500 to 0.988 | 0.8622 to 0.9283 | 6 | concordant |
| CL:0002453 oligodendrocyte precursor cell | 80 | 112 | 0.714 | 0.619 to 0.794 | 0.615 to 0.800 | 0.336 to 0.925 | 0.6246 to 0.7898 | 6 | inconclusive |

*ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses.*
```

## Output Structure

```
output_directory/
├── report.md                     # Accounting, mappings, agreement with intervals, verdicts, caveats
├── result.json                   # Headline numbers on both denominators, statuses, blindness, flags
├── tables/
│   ├── per_cell.tsv.gz           # One row per author cell: labels, CL terms, relation, status, donor, sample
│   ├── transitions.tsv           # Author label -> our label counts with CL terms and relation
│   ├── jaccard_per_class.tsv     # Per-class Jaccard, every interval, verdict (level x denominator)
│   ├── jaccard_per_donor.tsv     # Per-donor Jaccard for each class
│   ├── summary_metrics.tsv       # Agreement, pooled/mean Jaccard, kappa, ARI, AMI with three intervals
│   ├── raw_label_jaccard.tsv     # Label-free Jaccard between raw author and raw our labels
│   ├── cell_accounting.tsv       # Status counts, denominators, per-donor breakdown
│   ├── donor_class_counts.tsv    # Donor x author term x our term: the table every statistic uses
│   ├── label_mappings.tsv        # Every label's CL term, review status and where it came from
│   ├── mapping_review_queue.tsv  # Labels still without a reviewed mapping, as a curations template
│   ├── label_count_check.tsv     # Author totals against an extraction table (empty without one)
│   ├── level_pairs.tsv           # Headline numbers for every author column x our column
│   ├── sensitivity.tsv           # All mappings versus reviewed mappings only, with the spread
│   └── permutation_test.tsv      # Chance floor from shuffling our labels within donor
├── figures/
│   ├── confusion_heatmap.png     # Author labels against our labels
│   ├── jaccard_intervals.png     # Per-class Jaccard with donor-level and naive intervals
│   └── cell_flow.png             # What happened to every author cell
├── slurm/
│   └── celltype_concordance.sbatch  # Job script for this run; written, never submitted
└── reproducibility/
    ├── commands.sh               # Exact command to reproduce
    ├── environment.yml           # Environment snapshot
    └── checksums.sha256          # Output checksums, relative to output_directory
```

## Dependencies

**Required**: `numpy`, `pandas`, `scipy`, `scikit-learn`, `matplotlib`, `anndata` (with `h5py`), `pyyaml`, all ClawBio core dependencies; the sibling skill `celltype-ontology-mapper` in the same checkout; ClawBio's `clawbio.common` helpers.

**Optional**: none. The skill makes no network call.

## Gotchas

- **You will want to compare the raw strings. Do not.** "Opc", "OPC" and "oligodendrocyte precursor cell" are one class; string equality measures spelling. Compare on CL terms, and use the raw-label matrix only as the label-free cross-check.
- **You will want to read high agreement from a coarse mapping as good cell typing. Check the resolution-limited count.** One annotator's own crosswalk sends "Excitatory neuron" and "Inhibitory neuron" both to `neuron`. An ancestor is not a disagreement, so every neuron then agrees with any neuronal class and an excitatory/inhibitory swap is invisible. The report states how many cells are too coarse to place and the agreement without them; use the raw-label matrix, or map those labels with `celltype-ontology-mapper` and curate.
- **You will want to count a finer label as a disagreement. Do not.** Authors' `In_SST` against our `GABAergic interneuron` is consistent: one term is an `is_a` ancestor of the other. It is reported as `author_finer`, and the subtype is not a class at the fine level because we never resolve it.
- **You will want to trust the hierarchy to roll every subtype into its major class. Check it.** In CL 2026-06-08 `pvalb GABAergic interneuron` is not under `cerebral cortex GABAergic interneuron`, and `brain vascular cell` has no `is_a` descendants, so pericytes and endothelial cells do not roll up to it. Such cells show as `different_…` and point at the mapping or the hierarchy, not at the annotator.
- **You will want to quote the cell-level interval because it is tight. Do not.** Nuclei from one donor share a batch and labels are given to whole clusters. In simulation the cell-level interval held the truth in under a quarter of typical studies; at 280,000 nuclei it reads "1.0000 to 1.0000".
- **You will want to read a perfect class as certain. Do not.** When every donor agrees perfectly the variance estimate is zero; the skill then treats each donor as one observation, so 15 perfect donors give a lower bound near 0.80, not 1.
- **You will want to quote only the primary interval for a class above 0.95. Quote the donor-unit one too.** When the few disagreements sit in a minority of donors, a sample can miss those donors and the primary lower bound comes out too high (coverage fell to 0.68 in the worst simulated case). The donor-unit interval held in every scenario.
- **You will want to write one sample pattern for the whole deposit. Check every cell-ID format.** One real deposit mixes `…-C0060`, `…-D0001` and numeric IDs; a pattern for the first left 132,305 cells without a donor. The skill pools them as `(unknown donor)` and says so at the top of the report; fix the pattern, do not ignore the warning.
- **You will want to treat an unreviewed mapping as settled. Do not.** The run is marked `provisional`, the label is listed in `mapping_review_queue.tsv`, and `--strict-review` makes it fatal. A supplied mapping is checked for valid IDs only; the choice of term is the supplier's, and a label the supplier leaves unmapped goes to the mapper and into the review queue.
- **You will want to assume missing cells were removed by QC. Verify it.** Without `--our-input-ids` an ID mismatch looks identical to QC removal, and the report says the removal was not verified.
- **You will want to reuse a paper's mapping for the deposit's strings by eye. Do not.** Deposits rename and renumber clusters. Reuse happens only through a named normalisation or an explicit `--crosswalk` row, and a prior decision that disagrees with another is not reused.
- **You will want to load the `.h5ad` to get `obs`. Do not.** One object can be tens of gigabytes; the skill reads `obs` alone. A `.h5ad.gz` must be decompressed to scratch first, and a Seurat `.rds` needs R (`readRDS(gzcon(gzfile(f, "rb")))` when double-gzipped).
- **You will want to submit the job the skill wrote. Review it first.** Partition and account are commented out unless the site profile supplies them; the skill never guesses them and never runs `sbatch`.
- **You will want to read the permutation p-value as evidence of equivalence. Do not.** At these cell counts it always rejects; it is a chance floor.

## Safety

- **Local-first**: labels and cell IDs never leave the machine; the skill makes no network call.
- **Disclaimer**: every report ends with the ClawBio disclaimer: *ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses. Consult a healthcare professional before making any medical decisions.*
- **Audit trail**: the reproducibility bundle records the command, environment and checksums; `label_mappings.tsv` records the source of every CL term and the CL release.
- **No hallucinated science**: every CL ID is checked against the loaded release; anchors are validated by ID and name; the threshold and interval choices cite their sources.

## Agent Boundary

The agent (LLM) dispatches, gathers the study context, adjudicates the mapping review queue and explains the report. The skill (Python) matches cells, assigns statuses, computes every number and writes the job script. The agent must NOT state an agreement figure the script did not compute, drop the interval or the denominator from a number it quotes, change the threshold after seeing results, call a provisional run final, or submit the Slurm script without the user's review.

## Integration with Bio Orchestrator

**Trigger conditions**: the orchestrator routes here when:
- two per-cell label tables (or an annotated `.h5ad` plus author labels) arrive with words like "concordance", "agreement", "Jaccard", "match the authors"
- a `celltype-ontology-mapper` or `paper-celltype-extractor` result is followed by a request to check an annotation against it

## Chaining Partners

- `celltype-ontology-mapper`: called for every label-to-CL mapping and for the `is_a` hierarchy; its `tables/mappings.tsv` is accepted as `--prior-mappings` and its curations format as `--curations`.
- `paper-celltype-extractor`: its extraction table is accepted as `--expected-counts` to check the deposit's per-label totals.
- `scrna-orchestrator` / `scrna-embedding`: their annotated outputs are a source of "our" labels.

## Maintenance

- **Review cadence**: on every Cell Ontology release used by a project, and whenever `celltype-ontology-mapper` changes its mapping rules or table format.
- **Staleness signals**: CL adding state terms or changing the `is_a` placement of cortical interneuron or vascular terms; a published evaluation of intervals for clustered Jaccard that supersedes the simulation in `references/interval_design.md`.
- **Deprecation**: if a maintained package offers ontology-aware, donor-level annotation concordance end to end, archive to `skills/_deprecated/` with a pointer.

## Citations

- [Dean & Pagano 2015, J Surv Stat Methodol 3:484](https://doi.org/10.1093/jssam/smv024); intervals for a clustered proportion, degrees-of-freedom adjusted effective sample size
- [Franco, Little, Louis & Slud 2019, J Surv Stat Methodol 7:334](https://doi.org/10.1093/jssam/smy019); Wilson on the effective sample size, model-based design effect
- Korn & Graubard 1998, Survey Methodology 24:193; effective sample size, truncation, Clopper-Pearson with a fractional count
- Bell & McCaffrey 2002, Survey Methodology 28:169; bias of linearisation variance with few or unequal clusters, Satterthwaite degrees of freedom
- [Bradley 1978, Br J Math Stat Psychol 31:144](https://doi.org/10.1111/j.2044-8317.1978.tb00581.x); liberal robustness criterion used to judge coverage
- [Field & Welsh 2007, J R Stat Soc B 69:369](https://doi.org/10.1111/j.1467-9868.2007.00593.x); resampling whole clusters
- [Severiano et al. 2011, PLoS ONE 6:e19539](https://doi.org/10.1371/journal.pone.0019539); jackknife pseudo-value intervals for agreement measures
- [Ukoumunne et al. 2003, Stat Med 22:3805](https://doi.org/10.1002/sim.1643); bootstrap under-coverage with few clusters
- [Maier-Hein et al. 2024, Nat Methods 21:195](https://doi.org/10.1038/s41592-023-02151-z); respect hierarchical data structure when aggregating overlap metrics
- [Hennig 2007, Comput Stat Data Anal 52:258](https://doi.org/10.1016/j.csda.2006.11.025); Jaccard guideline used as the default threshold
- [Cell Ontology (CL)](https://obofoundry.org/ontology/cl.html); the shared vocabulary, CC BY 4.0
