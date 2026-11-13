# Metadata and artefact sensitivity of the registered claims

This folder extends the claims-to-code validation in `../claims_validation_nobig` (PR #29). It
asks how each registered claim behaves when one thing is changed: the cells a pipeline run kept,
one donor, a covariate, the replicate unit, the diagnosis coding, or the pool of datasets.

Findings are in [REPORT.md](REPORT.md). This file describes what was run and how to rerun it.

## Scope

- **Pools:** Tier 1 + Tier 2 (seven studies) and the same pool without GSE263468 (six studies).
- **Arms:** the three skill sets (`fable5.1_skill`, `skills_custom`, `clawbio_skill`), so six
  arm x pool runs. ClawBio's full pool exists only as per-study objects; its combined atlas had
  not finished, so the per-study objects are used.
- **Claims:** the 59 registered in `../claims_validation_nobig/claims.csv`.
- **Run directory (NEMO):**
  `results/biology_reproducibility/sensitivity_20261113T122244Z/` under the project root.

Nothing outside that directory was written, and no existing result was modified.

## Steps

| Step | Script | What it does |
|---|---|---|
| A | `01_inventory.py` | Reads obs and var of every arm x pool object (never counts); records structure and saves obs |
| B | `factors.py`, `02_design_audit.py` | Factor registry; study x factor classification; between-study aliasing; cross-arm metadata disagreements; cell overlap and label agreement between pools and arms |
| B | `curated/study_methods_curated.csv` | 330 rows of tissue-handling, design and method details taken from the paper texts, each with a verbatim quote and line number |
| C | `papers/<paper>_sens.py` | One panel per paper. Imports the frozen paper script, reproduces its verified baseline, then changes one thing at a time |
| C-E | `03_pseudobulk.py`, `05_pseudobulk_panels.py` | Raw-count pseudobulk per study x donor x library x label for all six runs on shared donor units; donor-level limma-voom fits across runs, covariates, diagnosis codings and, in GSE263468, technical factors |
| - | `06_summarise.py`, `07_figures.py` | Deliverable tables and figures; no model is fitted |

The conditions of every panel are written in the docstring of its script. Each panel records the
SHA-256 of its script, of the frozen paper script and of the input lock in `COMPLETE.json`.

## How the baselines were checked

Each paper panel must return the team's verified estimates before any other row counts:

| Paper | Deposited data | Cells kept by the canonical run |
|---|---|---|
| Nguyen 2020 | 11 of 11 claims identical | 11 of 11 identical |
| Grubman 2019 | 12 of 12 identical | 10 of 10 testable identical |
| Chia 2025 | 6 of 6 identical | 6 of 6 identical (largest difference 3.5e-6) |

A panel whose deposited-data baseline differs writes `BASELINE_MISMATCH.txt` and no receipt.
The second column also shows that restricting the deposited counts to the cell IDs a run kept
reproduces that run's result, which is how the other five runs are evaluated without reopening
their objects.

## Rules

- Donors are the replicate unit (pooled libraries for Grubman, libraries with donor fixed
  effects for the technical model). Cell-level tests appear only as the paper's own method.
- Raw counts only. No corrected expression, embeddings or UMAP coordinates.
- Diagnosis categories are never merged. AD, EOAD, DSAD, preclinical pathology, pathological
  ageing and PART stay separate.
- Support rule for donor-level fits: at least 20 cells per profile, two units per group and six
  in total, three residual degrees of freedom. Anything else is `untestable` with its reason.
- A model that stops for a designed reason is `untestable`; any other error fails the job.
- Adjusted fits are compared with the unadjusted fit on the same complete-case donors.
- Pseudobulk units use the canonical donor and library identifiers through an exact cell-ID
  join, so arms differ only in the cells they kept and the labels they gave them.

## Robustness classes

`06_summarise.py` assigns one class per claim from the paper-method panel. The rule is in its
docstring, including one extension made after the first two panels and why. Strata and
replicate-unit adaptations are reported next to the class, never folded into it.

## Rerun

On NEMO, through the container launcher in `env/` (see `env/README.md`); each step is one
`sbatch` call of the launcher with the script and the run directory:

```sh
01_inventory.py <run>
02_design_audit.py <run>
03_pseudobulk.py <run> fable_nobig          # one call per tag; ClawBio tags are per study
papers/nguyen2020_sens.py <run>             # and grubman2019, chia2025
05_pseudobulk_panels.py <run> GSE303823     # one call per study
```

Then copy the small outputs locally and run `06_summarise.py <copy>` and `07_figures.py <copy>`.

Tests: `python -m unittest discover -s tests -v` (pure logic; the R model is stubbed).

## What this does not do

- It does not re-derive cell states or subtypes. Claims that the validation registers as
  untestable stay untestable.
- Donor-level estimates for Farrell, Estrella and Rodriguez are adaptations on broad labels.
  They are not reproductions of those papers' methods.
- Rodriguez remains held pending the team's diagnosis and subtype review; its rows are
  provisional.
- No pooled cross-study model is fitted. Study-level factors are described, not tested.
- `technical_effects_GSE263468.csv` (2 MB) and the full donor-level table are kept in the NEMO run
  directory under `deliverables/`, not in git.
- The colour palette in the figures is the documented validated subset of the dataviz reference
  palette; the validator script itself could not be run locally (no Node).
