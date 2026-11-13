# Technical eval: step 1 (cell types)

Checks whether a workflow run got the cell types right. For every dataset in a run, it compares the
run's cell-type label for each nucleus with the label the dataset's authors gave the same nucleus.
It also checks the run's files, marker genes and QC, and an LLM judge reviews the run's reasoning.

It reads everything **where it already is on Nemo**: the runs in `results/<method>/<run>/` and the
authors' labels in the GEO files in `data/<dataset>/`. Nothing on Nemo is moved or changed. It only
writes its results file, to a folder you choose.

Step 2 (differential expression) isn't covered: it will be a separate eval if it's added.

## Contents

1. [What's in this folder](#whats-in-this-folder)
2. [How it works](#how-it-works)
3. [How to run it on Nemo](#how-to-run-it-on-nemo)
4. [What it reports](#what-it-reports)
5. [Settings](#settings)
6. [For the biologists: what to review](#for-the-biologists-what-to-review)
7. [Tested on Nemo](#tested-on-nemo)
8. [Things to know](#things-to-know)

## What's in this folder

| File | What it is | Who changes it |
|---|---|---|
| `technical.py` | The script checks | Nobody, normally |
| `technical_config.json` | Shared settings: where the other files are, where results go, QC ranges, levels | Anyone running the eval |
| `runs/` | **One file per run**: where the run is on Nemo, and where its per-cell labels are | Whoever adds a run |
| `datasets.json` | **One entry per dataset**: where its GEO file is on Nemo, and which column holds the authors' labels | Whoever adds a dataset |
| `cell_type_names.json` | The common cell-type names, and every spelling that means each one | **Biologists** |
| `marker_panel.json` | Known marker genes for each cell type | **Biologists** |
| `run_on_nemo.sh` | Runs the script checks as a SLURM job | Nobody, normally |
| `.claude/skills/judge-annotation/` | The LLM-judged checks, as a Claude Code skill | Rarely |
| `RUBRIC_technical.md` | What every check and level means | When levels change |

## How it works

### The problem it solves

Each method (clawbio, fable, skills_custom) writes its results differently, and every dataset's
authors label cells differently. To compare like with like, the eval lines up two things.

**1. The same nucleus.** Methods write a nucleus's barcode in different ways:

| Where | Example |
|---|---|
| GEO file (the authors) | `AGTACCATCCATCTGC-C0060` |
| skills_custom (several datasets merged) | `GSE263468:AGTACCATCCATCTGC-C0060` |
| fable (several datasets merged) | `GSE263468_AGTACCATCCATCTGC-C0060` |
| clawbio (one dataset at a time) | `AAACCCAAGGATTTAG-1--ADD_4` |

Each run file has a `barcode_regex` rule that pulls out the original barcode, and, for merged runs,
the dataset ID. Then nuclei can be matched to the GEO file.

**2. The same cell type.** One method says `Oli`, another `Oligodendrocyte`, the authors
`Oligodendrocytes`. Every label, from runs and authors alike, is translated into a **common name**
using `cell_type_names.json`. The common names are the Cell Ontology classes the team chose in the
`cell-type-ontology-mapping` branch (`harmonised_class` in
`papers/results/meta_data/cell_types/ontology/cell_types_top4_with_cl.tsv`), e.g.
`glutamatergic neuron`, `astrocyte`, `oligodendrocyte`.

### What happens for each run

```
run file (runs/x.json)
   │
   ├─ read the run's per-cell labels (CSV or .h5ad)          ─┐
   ├─ split barcodes into dataset + original barcode           │ for each dataset
   ├─ translate labels to common names                         │ in the run
   │                                                           │
   ├─ read that dataset's GEO file (datasets.json)             │
   ├─ translate the authors' labels to common names            │
   ├─ PROPORTIONS: each cell type's share, run vs authors      │
   └─ CELL AGREEMENT: same nucleus, same cell type?           ─┘
   │
   ├─ FORMAT: expected files and folders present?
   ├─ MARKERS: does each cell type's top marker list include known markers?
   └─ QC: are the QC numbers inside the agreed ranges?
```

Rules that keep the comparison fair:
- **Cell types the authors don't use are left out.** For example, the GSE243292 authors have no
  vascular class, so a run's vascular nuclei are left out of that dataset's comparison rather than
  counted as wrong. They're still reported.
- **When the authors use a broader type, the run is compared at that level.** If the authors say
  `brain vascular cell` and the run says `endothelial cell` or `pericyte`, the run's labels count as
  `brain vascular cell` (set by `parents` in `cell_type_names.json`).
- **Labels marked to exclude** (e.g. `LowQuality`, `Doublet`) are left out on both sides. The run's are
  counted in `excluded_nuclei`.
- **Labels the name list doesn't know** are left out and listed in the results, so they can be added.
- **Coverage shows how much was compared.** It's the share of the run's labelled nuclei (excluded ones
  aside) that were actually compared with the authors. Unknown labels on either side, unmatched
  barcodes and types the authors don't use all lower it. Agreement on a low coverage only describes
  the nuclei that were compared, so it's printed next to agreement.
- **Proportions aren't scored when coverage is below `min_coverage`** (0.9 at the moment). Dropping
  many nuclei, e.g. every neuron with an unknown subtype label, distorts both sides' shares, so a level
  would be misleading. The gap is still reported.

### The LLM-judged checks

The script compares numbers. The `judge-annotation` skill reads each run's own evidence (which cell
type each cluster got and why), its decision log and its report, and scores four things from 1 to 5:
labels supported by evidence, uncertainty handled honestly, decisions explained, and report matching
tables. It doesn't compare with the authors. See `RUBRIC_technical.md` for the levels.

## How to run it on Nemo

**Script checks.** Copy this folder somewhere on Nemo you can write to. Set `outputs_dir` in
`technical_config.json` to where results should go, then from inside the folder:

```bash
sbatch run_on_nemo.sh                                       # every run in runs/
sbatch run_on_nemo.sh --run runs/skills_custom_TIER1.json   # one run
```

The job loads `Anaconda3/2024.10-1` (Python 3.12 with `h5py`), runs `technical.py`, and writes
`<outputs_dir>/technical_results.json`. The printed summary is in `technical-evals-<job id>.out`.
Don't run it on a login node: reading GEO files is real compute.

**LLM-judged checks.** In Claude Code, with this folder as the working directory, run
`/judge-annotation` (every run) or `/judge-annotation skills_custom_TIER1` (one run). It writes
`<outputs_dir>/annotation_judgement.json`. Each judged run uses a noticeable amount of your Claude
plan, because it reads a lot of files.

**Adding a run:** copy the run file of a run laid out the same way, change `run_dir`, and check the
patterns. **Adding a dataset:** add an entry to `datasets.json` and make sure its authors' labels are
in `cell_type_names.json`.

## What it reports

`technical_results.json` has one entry per run:

```
runs
 └─ <run>
     ├─ run_dir
     ├─ format            passed; missing patterns; unwanted files found
     ├─ markers           per cell type: panel genes found; level   (or one per dataset)
     ├─ qc                each value, its range, whether it's inside (or one per dataset)
     └─ datasets
         └─ <dataset>
             ├─ cell_label_file, answer_key_file
             ├─ excluded_nuclei, unknown_labels, answer_key_unknown_labels
             ├─ proportions      per cell type: run share, authors' share, gap; max gap; coverage;
             │                   level (null, with not_scored saying why, when coverage is too low)
             └─ cell_agreement   nuclei matched and compared, coverage, agreement, ARI, per cell type,
                                 mismatches; level
```

The printed summary gives one line per dataset, with coverage in brackets after agreement (the coverage
here is illustrative):

```
run / dataset                                          proportions   cell agreement (coverage)
clawbio_skill_GSE243292   (format: ok)
  GSE243292                                      max diff 0.021 L4              99.4% L5 (99%)
    markers (run): 8/8 L5
    qc (run): 4/4 in range
```

Problems appear under the line they belong to, e.g. labels the name list doesn't know, a dataset
missing from `datasets.json`, "no nuclei matched" (a barcode rule is wrong), proportions not scored
because coverage is too low, or a markers file that couldn't be judged because it lists clusters
rather than cell types.

## Settings

### `technical_config.json` (shared)

| Setting | What it does |
|---|---|
| `run_configs_dir`, `datasets_file`, `cell_type_names_file`, `marker_panel_file` | Where the other settings files are. Relative paths are relative to this file |
| `outputs_dir` | Where results are written. Use a folder on Nemo you can write to |
| `temp_dir` | Where gzipped GEO files are unzipped while being read (deleted afterwards). `null` = the job's temp folder. Set it to your scratch space if a job runs out of disk |
| `min_coverage` | Proportions are only scored when at least this share of the run's labelled nuclei were compared (0 to 1). Set at 0.9 as a starting point |
| `markers` | `top_n`: how many top marker genes per cell type to look at. `min_found`: how many panel genes must be among them |
| `qc_ranges` | `[min, max]` for each QC value (names are matched to each run's `qc.values`) |
| `levels` | `[min, max]` ranges for levels 5 to 2. Level 1 is anything outside level 2 |

### `runs/<run>.json` (one per run)

| Setting | What it does |
|---|---|
| `run_dir` | The run's folder on Nemo |
| `dataset` | Which dataset(s) the run holds: a dataset ID (e.g. `"GSE243292"`) for a one-dataset run; `"from_barcode"` when the dataset is in each barcode; `"per_file"` when there's one label file per dataset |
| `cell_labels.pattern` | Where the per-cell labels are, as a pattern. `{dataset}` is replaced by each dataset ID (for `per_file`). CSV, `.csv.gz`, `.h5ad` and `.h5ad.gz` all work |
| `cell_labels.label_column` | The column holding the cell type. A list: the first one found is used |
| `cell_labels.barcode_column` | CSV only: the barcode column. `""` means the unnamed first column. `.h5ad` files use their cell index |
| `cell_labels.barcode_regex` | Optional rule to pull the original barcode, and the dataset, out of the run's barcode: `(?P<barcode>…)` and `(?P<dataset>…)` |
| `extra_names` | Optional: run labels to add to the name list for this run only, e.g. `{"Oligo MOG": "oligodendrocyte"}` |
| `markers` | `pattern` for the top-markers table, and its `cell_type_column` and `gene_column` |
| `qc` | `pattern` for the QC file, and `values`: how to read each QC value, as a `field` (e.g. `params.min_genes`) or a `numerator` ÷ `denominator` |
| `format` | `must_exist` and `must_not_exist` patterns |
| `llm_judge_files` | Patterns for the files the LLM judge reads |

Patterns: `*` matches any part of a name; `**/` matches any number of folders, including none.

### `datasets.json` (one entry per dataset)

| Setting | What it does |
|---|---|
| `answer_key` | The GEO file with the authors' labels, as a path or pattern. It must match exactly one file. `null` = no answer key yet (the dataset then shows an error and is skipped) |
| `label_column` | The column holding the authors' cell type. A list: the first one found is used |
| `extra_names` | The authors' labels for this dataset that aren't in `cell_type_names.json`, mapped to a common name, e.g. `{"13": "oligodendrocyte"}` for cluster numbers. Map a label to `null` to exclude it |

Mistakes in any settings file stop the eval with a list of what's wrong.

## For the biologists: what to review

Three files decide what counts as correct, and all three are drafts. Points 4 and 5 are decisions the
Nemo test run turned up.

**1. `cell_type_names.json`: which spellings mean which cell type.** This is the most important.
- `names`: each common name (from the team's Cell Ontology mapping) and the spellings that mean it.
  Is every spelling right? Should any be split or merged? For example, is `VLMC` correctly grouped
  under `brain vascular cell`, or should it be `fibroblast`?
- `parents`: finer types compared at a broader level when the authors only use the broader one. At
  the moment, endothelial cells, pericytes, smooth muscle cells and fibroblasts → `brain vascular cell`.
- `exclude`: labels that aren't cell types and are left out (e.g. `LowQuality`, `Doublet`).

**2. `marker_panel.json`: known markers for each cell type.** A cell type passes if at least 2 of its
genes are in its top 25 marker genes. snRNA-seq ranks long neuronal genes highly, so textbook markers
like `SLC17A7` are often missing from the top 25; the panel mixes textbook markers with ones common
in snRNA-seq. It was drafted after looking at one run's markers, so check it against the literature,
not against a run, or the check could end up confirming itself.

**3. `qc_ranges` in `technical_config.json`: sensible QC values.**

| Value | How it's worked out | Draft range |
|---|---|---|
| `fraction_of_nuclei_kept` | nuclei after QC ÷ nuclei in | 0.8 – 1.0 |
| `doublet_rate` | predicted doublets ÷ nuclei after cell QC | 0.02 – 0.12 |
| `min_genes_per_nucleus` | minimum genes per nucleus used as a filter | 100 – 500 |
| `max_mito_percent` | maximum mitochondrial % used as a filter | 1 – 10 |

**4. Labels the name list doesn't know yet.** The test run found these. Until they're in
`cell_type_names.json` (as a spelling of a common name, or under `exclude`), their nuclei are left out,
which lowers coverage and, for skills_custom, stops proportions being scored.

| Where | Unknown labels | Decision needed |
|---|---|---|
| Authors, GSE138852 | `unID` (925 nuclei), `neuron` (656), `mg` (449) | `mg` = microglial cell? `neuron` is unsplit: exclude, or compare at a broader level? `unID`: exclude? |
| skills_custom runs | `L2/3 IT`, `L4 IT`, `L5 IT`, `L6 IT`, `L2/3-L4 IT`, `L6 IT Car3`, `L5 ET`, `L5/6 NP`, `L6 CT`, `L6b`, `Pvalb`, `Vip`, `Sst`, `Lamp5`, `Sncg/Lamp5/Pax6 (CGE)`, `Chandelier`, `Striatal MSN-like`, `Neuron, unresolved (study-specific)` | Which are glutamatergic and which GABAergic neurons; what to do with `Striatal MSN-like` and unresolved neurons. The largest by far (e.g. `L2/3 IT`, 101,573 nuclei in GSE263468) |
| Immune labels, several runs | `Microglia-PVM`, `Microglia/Immune`, `PVM`, `Perivascular macrophage`, `T_NK`, `Lymphocyte (T/NK)` | Do macrophage labels count as microglial cell? Where do T/NK cells go? |
| Vascular labels, fable runs | `Vascular/Mural`, `Mural cell`, `Fibroblast/VLMC` | Probably brain vascular cell; confirm |
| Other | `Ependymal-like`, `Unresolved`, `Neuron (unresolved)`, `Low-quality / mixed`, `Doublet (astro-oligo)`, `Doublet (neuron-glia)` | Which to exclude |

**5. Thresholds.**
- **Doublet rate:** five of clawbio TIER1_TIER2's seven datasets have predicted doublet rates of
  0.0005–0.013, below the draft lower limit of 0.02. Is 0.02 right when some authors had already
  removed doublets?
- **Levels and `min_coverage`:** the level ranges in `technical_config.json` (and in
  `RUBRIC_technical.md`) and the 0.9 coverage cut-off are starting points. Every run scores 97.7–99.8%
  agreement where there's an answer key, so the agreement levels may need to be stricter to tell runs
  apart.

**Also needed: GSE284141's author labels.** (Besides being an R file, see "Tested on Nemo".) Its GEO data has only cluster numbers
(`seurat_clusters`). The cluster names are in the paper's Supplementary Information 2. Someone needs
to fill in `extra_names` for GSE284141 (cluster number → common name) and set its `answer_key`. Until
then it's skipped.

## Tested on Nemo

Every run file and dataset entry was tested on Nemo on 2026-11-13. A full run of all 7 run files takes
about 5 minutes and under 400 MB of memory. Coverage and `min_coverage` were added after that test, so
its results don't include them.

**Runs**: all 7 find their labels and match their nuclei to the GEO files.

| Run file | Status | Notes |
|---|---|---|
| `clawbio_skill_GSE243292` | Works | 99.4% agreement; markers 8/8; QC 4/4 |
| `clawbio_skill_TIER1_TIER2` | Works (settings fixed in the test) | No markers file in this run. QC: five datasets have doublet rates below 0.02 |
| `fable5.1_skill_GSE243292` | Works | Markers file is per cluster, so markers can't be judged |
| `fable5.1_skill_TIER1` | Works (label column fixed: `coarse_label`) | Markers per cluster |
| `fable5.1_skill_TIER1_TIER2` | Works (barcode rule fixed: `GSE…:barcode`) | Markers per cluster |
| `skills_custom_TIER1` | Works | Neuron subtype labels are unknown, so most neurons are left out (proportions gave a misleading L1; now not scored). Markers per cluster |
| `skills_custom_TIER1n2` | Works (labels now from `final/TIER1n2_annotated.h5ad`) | As TIER1 |

Where an answer key exists, every run reaches 97.7–99.8% agreement (L5). Until the unknown labels are
in the name list, read that next to coverage.

Not included yet:
- **`clawbio_skill/TIER1`**: no final per-cell labels were found; it may not have finished
  annotation.
- **`clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468`**, **`fable5.1_skill/TIER1_TIER2_nobig`** and
  **`skills_custom/TIER1n2excGSE263468`**: these can be added by copying the matching run file.
- **`azimuth_panhuman`**: it has no results yet.

**Datasets**

| Dataset | Author labels on Nemo | Status |
|---|---|---|
| GSE243292 | `GSE243292_ADsnRNAseq_GEO.h5ad.gz` (old AnnData format) | Works |
| GSE263468 | `GSE263468_processed_data.h5ad` (28.7 GB; only its small label table is read) | Works; all `Major_celltypes` labels known |
| GSE138852 | `GSE138852_covariates.csv.gz` | Works (`oupSample.cellType`). The authors' `unID`, `neuron` and `mg` labels are unknown, for the biologists |
| GSE303823, GSE284141, GSE287652, GSE327289 | **R `.rds` files only** | **Can't be read yet** (`answer_key` is `null`). Their labels need extracting with R, e.g. in the project's R container, into a CSV of barcode and cell type. GSE287652 is split into one file per cell type, GSE327289 has only a vascular-cells file, and GSE284141 has only cluster numbers |

**Still open**
- **Unknown labels** (run and author side): see "For the biologists", point 4.
- **Markers can't be judged for the fable or skills_custom runs**: their markers files list clusters,
  not cell types. The eval would need to map clusters to cell types from each run's cluster-label
  table, or the runs need to write a per-cell-type markers file.
- **QC is set up only for the two clawbio runs.**
- **The job asks for 64 GB and 2 hours**, far more than it uses. 8 GB would be plenty and would
  schedule faster.

## Things to know

- **Python 3.9 or newer is needed.** Nemo's system Python is 3.6, which is why the job loads the
  Anaconda module. Reading `.h5ad` files needs `h5py`; CSV inputs need nothing extra.
- **GEO files are gzipped**, so each one is unzipped to a temporary file while it's read. Each is read
  once per job, however many runs use it.
- **Proportions use all of the authors' nuclei**, while the run's use the nuclei left after its own
  QC. That accounts for some of any gap.
- **Only major cell types are compared.** Finer subtypes rarely line up between methods and authors.
- **The LLM judge varies a little between runs.** Spot-check it against a person's judgement before
  relying on its levels.
- **Results are overwritten** each time the eval runs.
