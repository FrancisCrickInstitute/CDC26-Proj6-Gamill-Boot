# Pan-human Azimuth labels for four AD snRNA-seq studies

One row per nucleus, for every nucleus of each prepared object, labelled with Pan-human Azimuth
(`panhumanpy` 1.0.0, model v1) without any use of the authors' annotations. Nothing was filtered.

How it was made, every command, job ID and decision: `actions_reasons_log.txt`.

## Per-cell tables

| Study | Rows | Table |
|---|---|---|
| GSE263468 | 424,528 | `GSE263468/GSE263468_panhuman_azimuth_labels.csv.gz` (and `.parquet`) |
| GSE284141 | 178,406 | `GSE284141/GSE284141_panhuman_azimuth_labels.csv.gz` (and `.parquet`) |
| GSE243292 | 122,606 | `GSE243292/GSE243292_panhuman_azimuth_labels.csv.gz` (and `.parquet`) |
| GSE303823 | 87,470 | `GSE303823/GSE303823_panhuman_azimuth_labels.csv.gz` (and `.parquet`) |

The csv.gz and the parquet hold the same 44 columns. Rows are in the order of the input object and
`cell_id` is the input obs index, unchanged.

Read the CSV with `keep_default_na=False` (pandas) or the equivalent. The package uses the strings `NA`
(hierarchy not that deep) and `False` (refinement failed) as label values, and a label it returned as
`None` is an empty field in the CSV (a null in the parquet). A default reader merges `NA` with the empty
fields.

### Columns

| Column | Meaning |
|---|---|
| `cell_id` | obs index of the prepared object, e.g. `GSE243292:AAACCTGAGAGCTTCT-1-I2` |
| `azimuth_broad`, `azimuth_medium`, `azimuth_fine` | the package's refined labels at three granularities |
| `final_level_labels` | the deepest label the model predicted for the nucleus; filled for every nucleus |
| `<level>_CL`, `<level>_CL_ID` | Cell Ontology name and ID from the package's built-in crosswalk, for every label column; `unmapped` where there is none |
| `full_hierarchical_labels` | the predicted path, levels joined by `\|` |
| `final_level_confidence` | calibrated confidence of `final_level_labels` |
| `full_consistent_hierarchy` | whether the eight per-level predictions form one path |
| `level_1_labels` ... `level_8_labels` | the model's prediction at each hierarchical level (`NA` below the depth the path reaches) |
| `label_status` | `labelled`, `labelled_inconsistent_hierarchy`, `model_unassigned` (the model's own class for low-quality profiles) or `no_final_label` (did not occur) |
| `levels_without_label` | which of the refined levels came back as `False` or `None` for this nucleus |
| `n_counts`, `n_genes_detected` | total counts and genes detected, from the input matrix |

### Which label column to use

- `final_level_labels` is the only label that exists for all 813,010 nuclei. Its depth varies by nucleus.
- For a class-level label that exists for nearly all nuclei use `level_3_labels` (Excitatory neuron,
  Inhibitory neuron, Oligodendrocyte, Astrocyte, Macrophage ...) or `level_1_labels` (Neuron, Glial cell ...).
  At level 3, `Oligodendrocyte` includes OPCs and `Macrophage` includes microglia.
- `azimuth_medium` cannot be used for brain glia in this package version: it is `None` or `False` for
  oligodendrocytes, OPCs and astrocytes (22-58% of nuclei per study).
- `azimuth_broad` and `azimuth_fine` are the string `False` for every nucleus whose hierarchy is
  inconsistent (13-27% of nuclei per study). `azimuth_fine` merges OPCs into `Oligodendrocyte`.
- OPCs are a separate label only in `final_level_labels` and `level_4_labels`.

## Other files

- `<GSE>/<GSE>_manifest.json`: input path, size, modification time and sha256; cells in and rows out;
  package, model and weights checksum; normalisation; genes of the model found in the query; job, peak
  memory and run time.
- `<GSE>/checks/`: label counts per level, confidence summaries (overall, by chemistry, sort fraction,
  region, sample, label), marker expression by predicted label, labels missing per level, model genes
  missing from the query.
- `combined/label_catalogue_by_level.csv`: every distinct label at every level with its CL term and the
  number of nuclei per study. `combined/labels_unmapped_by_crosswalk.csv`: what the crosswalk left
  unmapped. `combined/row_checks.csv`, `combined/label_mix_by_study.csv`,
  `combined/label_mix_by_sample.csv`, `combined/jobs.csv`, and the per-study check tables stacked.
- `inspect/`: structure of the inputs; `inspect/gene_mapping_check/` has the gene-name and count checks.
- `GSE263468/checks/cellxgene_nonprimary_nuclei.csv`: 6,932 nuclei that CELLxGENE flags as also held in
  another dataset (see the log, training-corpus entry).
- `logs/pilot_run1_63967281_*`: the first complete pilot run, kept to show the re-run is identical.

## Things to know before comparing these labels with anything

1. **GSE263468 counts.** The authors' count matrix (spliced + unspliced, copied exactly by the prepared
   object) is missing most of the signal of a subset of genes, among them SNAP25, PLP1, AQP4, CLDN5 and
   about 3% of the model's commonly detected genes. The labels were made from those counts as given.
   Class-level markers that are measurable agree with the predictions, but this study's labels rest on
   weaker input than the other three.
2. **Drop-seq nuclei in GSE263468** are labelled much less confidently (median 0.77 against 0.97-0.99
   for 10x).
3. **GSE303823 medium spiny neurons.** 12.6% of nuclei, concentrated in 8 of 20 samples, are labelled
   striatal medium spiny neurons and carry striatal markers. The names `D1` and `D2` appear swapped in
   the model relative to DRD1/TAC1 and DRD2/PENK expression, and so would their CL terms be.
4. **The crosswalk is coarse for neurons.** 57% of all nuclei map to plain `CL:0000540` (neuron) at the
   final level, because most cortical neuron subtypes have only a narrow match.
5. **A few percent of nuclei carry labels of other organs** (eye melanocyte, ciliary body cell, plasma
   cell ...), mostly at low confidence.
6. **GSE284141 is a pre-QC matrix**: 1.2% `Unassigned`, 27% inconsistent hierarchies.

Details and numbers for each point are in `actions_reasons_log.txt`.
