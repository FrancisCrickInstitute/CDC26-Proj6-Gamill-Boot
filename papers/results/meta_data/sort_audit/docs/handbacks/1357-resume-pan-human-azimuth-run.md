---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1357
received: 2026-11-13T10:18Z
agent_session: ses_e2f2504b3ffegpAQXbAVGedJra
state: completed
description: Resume Pan-human Azimuth run
---
<subagent sessionID="ses_e2f2504b3ffegpAQXbAVGedJra" state="completed" description="Resume Pan-human Azimuth run">
All four studies are labelled, one row per nucleus, in `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/<GSE>/<GSE>_panhuman_azimuth_labels.csv.gz` (same content as `.parquet`). Two things affect how the tables can be used: the three refined label columns are unreliable for brain, and the GSE263468 counts are depleted for a subset of genes.

## State on resume
- **Found intact:** all seven scripts were byte-identical to my local copies, the setup job had completed, the weights were present and checksum-verified, and the input inspection was done.
- **Not yet done:** no study had been annotated and the log had not been started.
- **Redone:** nothing from yesterday. One defect of yesterday's environment surfaced today: unpinned `pyarrow` 26 would not import with numpy 1.26. I pinned 17.0.0; the before/after freeze differs in that one line.

## Rows and jobs
| Study | Expected | Rows out | Model genes found (of 5,055) | Job | Run time | Peak memory |
|---|---|---|---|---|---|---|
| GSE263468 | 424,528 | 424,528 | 4,911 | 63967925 | 12 min 16 s | 8.4 GB |
| GSE284141 | 178,406 | 178,406 | 4,976 | 63967924 | 6 min 14 s | 5.2 GB |
| GSE243292 | 122,606 | 122,606 | 4,698 | 63967923 | 4 min 35 s | 4.0 GB |
| GSE303823 | 87,470 | 87,470 | 4,991 | 63967922 | 6 min 22 s | 12.6 GB |

- **Requests:** each annotation job asked for 8 CPUs and 32–48 GB. Setup was job 63930771 (13 min, 1.3 GB).
- **IDs:** unique, unchanged and in input order, re-read from the inputs after writing.
- **Chunking:** tables were produced in 50,000-cell chunks. For GSE303823 a single whole-object call gave identical labels for all 87,470 nuclei, which is why its peak memory is the highest.

## Method, as settled by reading the source
- **Input scale:** the model takes natural-log `log1p` of counts scaled to 10,000 per cell.
- **Built-in check:** it looks only at whether the first 100 cells are all integers. If so it normalises itself; otherwise it assumes the data are already log-normalised.
- **`normalization_override=True`:** skips normalisation unconditionally, so it is only right for already-normalised input.
- **Missing genes:** matched by exact symbol and zero-filled when absent.
- **What I did:** fed raw integer counts with the override off. Every stored value was confirmed integer, and the package reported doing its own normalisation in every chunk.
- **Versions:** panhumanpy 1.0.0, model v1, TensorFlow 2.17.0, keras 3.9.0, numpy 1.26.4, Python 3.12.3. Weights sha256 `fcbe1ecea36acf95e4189991bb5b6c1ace573b23c0e91b43499021fa0f7a8434`; the md5 matches Zenodo's.

## Which label column to use
- **`final_level_labels`** is the only label filled for all 813,010 nuclei.
- **`level_3_labels`** is the usable class level; there Oligodendrocyte includes OPCs and Macrophage includes microglia.
- **`azimuth_medium`** is empty or `False` for oligodendrocytes, OPCs and astrocytes (22–58% of nuclei per study). This is a defect in the package's refinement table.
- **`azimuth_broad` and `azimuth_fine`** are the string `False` wherever the eight per-level predictions do not form one path (13–27% of nuclei).
- **Reading the CSV:** use `keep_default_na=False`, because `NA` and `False` are label values.

## Label mix (% of nuclei)
| | GSE263468 | GSE284141 | GSE243292 | GSE303823 |
|---|---|---|---|---|
| `azimuth_broad`: Neuron | 76.1 | 39.5 | 39.1 | 42.1 |
| `azimuth_broad`: Glial cell | 5.7 | 25.0 | 39.8 | 39.6 |
| `azimuth_broad`: `False` | 16.1 | 27.1 | 18.1 | 13.0 |
| `azimuth_broad`: Immune cell | 1.0 | 4.4 | 2.2 | 3.0 |
| Level 3: Excitatory neuron | 64.0 | 29.7 | 32.5 | 20.8 |
| Level 3: Inhibitory neuron | 18.3 | 13.8 | 10.2 | 20.8 |
| Level 3: Oligodendrocyte incl. OPC | 6.6 | 27.2 | 37.2 | 37.3 |
| Level 3: Astrocyte | 3.1 | 9.2 | 13.5 | 9.3 |
| Level 3: Macrophage incl. microglia | 1.1 | 4.1 | 2.5 | 3.4 |

In GSE263468, NeuN+ nuclei are 98.4% neurons and unsorted nuclei 66.0%.

## Checks
- **Markers, three studies:** predicted class and markers agree on 20,000 random nuclei each in GSE303823, GSE243292 and GSE284141. For example, PLP1 is detected in 84–91% of predicted oligodendrocytes and SNAP25 in 86–98% of excitatory neurons.
- **Markers, GSE263468 (looks wrong):** SNAP25 is in 6% of predicted excitatory neurons, PLP1 in 4% of oligodendrocytes, and AQP4 and CLDN5 are almost absent. RBFOX3, SLC17A7, GAD1/2, MBP, MOG and CSF1R behave normally and agree with the predictions.
  - It is not a naming error: every marker sits on its correct Ensembl ID.
  - It is not the prepared object: on 15,000 nuclei it equals the authors' `counts` layer exactly, which equals spliced plus unspliced.
  - For those genes the unspliced part is empty. About 3% of the model's commonly detected genes are depleted more than tenfold.
  - The deposit holds no fuller matrix, so I changed nothing. This study's labels rest on weaker input, and the effect on them is unknown.
- **Confidence:** medians are 0.96, 0.92, 0.95 and 0.98 in table order.
- **Drop-seq:** yes, much less confident. Median 0.77 with 30% below 0.5, against 0.99 (10x v3) and 0.97 (v2) with 9–11% below 0.5. The gap holds within sort fraction and within excitatory neurons; I did not establish the cause.
- **Implausible labels:** labels from other organs carry 1.6–5.2% of nuclei, mostly at low confidence; I saw no block that suggests a wrong input.
- **GSE303823 medium spiny neurons:** 12.6% of nuclei are labelled striatal medium spiny neurons, concentrated in 8 of 20 samples (up to 64%). They carry striatal markers, so I infer those samples contain striatum.
- **D1/D2 naming:** the model's names look swapped. `D1`-labelled nuclei express DRD2/PENK and `D2`-labelled express DRD1/TAC1, so their CL terms would be swapped too. This was seen in one study.
- **Crosswalk:** no real label is unmapped; only `False`, empty, `NA` and `Unassigned` are. It is coarse, though: 57% of nuclei map to plain `CL:0000540` (neuron) at the final level.

## Training corpus
None of the four appears to have been in it.

- **Verified:**
  - No GSE ID appears in `pha-training-data`.
  - None of the papers' DOIs is in CELLxGENE Census 2023-05-15, the release the corpus used.
  - All four GEO submissions are later than both that release and the DISCO brain atlas (2022).
  - The 2020 paper behind GSE243292 said its data were available on request only.
- **Inferred:** absence from the corpus, from those dates. The repository lists neither the 123 CELLxGENE datasets nor the DISCO brain projects.
- **Related:** an earlier series from the GSE263468 lab, GSE129308, is in that Census release, but shares no sample with GSE263468.
- **Loose end:** the current CELLxGENE copy of GSE263468 flags 6,932 nuclei as also held in another dataset. I could not identify which; they are listed in `GSE263468/checks/cellxgene_nonprimary_nuclei.csv`.

## Failures and housekeeping
- **Failed jobs:**
  - 63967094: the pyarrow import check failed.
  - 63967179: panhumanpy's crosswalk crashes on `None` labels. I worked around it without touching any label.
- **Cancelled:** one job of my own (63967095), which never started.
- **Deleted:** my private 2.8 GB uv cache, because the disk was 99% full, and two misnamed files of my own.
- **Other agent's jobs:** jobs 63968668 and 63968669 in `results/celltype_concordance` run under the same user. I did not submit or cancel them.
- **Blindness:** the sidecar files were never opened and no author label value was read. A GEO abstract I displayed mentions the authors' composition; I did not use it.

`README.md` and `actions_reasons_log.txt` in the folder carry the detail; the label catalogue is `combined/label_catalogue_by_level.csv`.
</subagent>
