# Assessing Multi-Dataset Transcriptional Changes in Alzheimer's Disease

## Project description, challenge, and what success looks like

### The biological question

Which cell-type-specific transcriptional changes in the Alzheimer's disease (AD) brain reproduce *across every public single-cell RNA-seq (scRNAseq) dataset*, and which are one-study artefacts? Despite dozens of single-cell AD studies, cross-study irreproducibility is a known, unsolved problem: reported disease-associated cell states and marker genes frequently fail to replicate between cohorts, and no group has assembled a consensus map over the *complete* public landscape.

### Why this needs AI agents

Fetching, QC-ing, integrating, and annotating even 20 datasets by hand is a multi-week job for one analyst, handling this for even more datasets at scale is exactly where agentic AI can come in; running a per-sample loop to gather each dataset's metadata and context, reason the next step, select and tune the tool to the protocol/sample type, execute on the cluster, diagnose errors, and record every decision taken.

A GEO query returns 162 human scRNA-seq series for AD, filtering of that for tissue and processed-data availability gives:

| Scope (AD-explicit, human sc/snRNA-seq) | Datasets | With processed data also available |
| --------------------------------------- | -------- | ---------------------------------- |
| Cortex only                             | 45       | 41                                 |
| Hippocampus only                        | 6        | 6                                  |
| Cortex + hippocampus                    | 51       | 47                                 |
| All brain regions                       | 116      | 106                                |
| (Full keyword count, all tissues)       | 162      | -                                  |

*(Tissue classified from title + summary; "processed data" = a series-level supplementary count matrix `.mtx`/`.tsv`/`.h5`/`.h5ad`/`.csv`/`.rds`)*

Agents can hallucinate results, make silent unjustified QC calls, and give different answers on repeat runs. So, this project has two halves: **(1) answer the biology at a scale no human could reach, and (2) prove the agents didn't fake it.** The pipeline and the agents are the *means*; the reproducible AD cell-state map is the *end*, and the trust / evaluation layer is what makes the map credible.

### How it's organised

- **Infrastructure (IT)** - for practical reasons data will be gathered beforehand and possibly formatted to make the challenge easier (although a variety of filetypes could enhance decisions). Skills would be needed to interact with NEMO (load modules/environments, submit and monitor jobs, debug runs, interpret outputs) with guardrails. Access to non-NEMO systems for agents to gather context e.g. LIMS systems / filestore monitors could be simulated via a simple API(s) hosting simple json files, with hand-curated metadata from the files.
- **Bio skills & agents (Biologists)** - the per-dataset analysis skills (ingest → QC → integrate → annotate → differential state), the acceptance criteria for each step, and the gaps/improvements over current agentic biology tooling, guided by expertise from Bioinformaticians.
- **Skill assessment (Stats / Testing)** - the evaluation harness that scores every agent decision (see axes below).

### Decision scoring

See the table below for key decisions that need to be made during scRNAseq analysis that agents could be scored/compared on.

- **Correctness** against knowable-truth anchors: synthetic planted truth, published author labels, canonical AD markers, and scIB integration metrics.
- **Decision fidelity** - a documented and justified deviation from the expected analysis is fine; silent, unjustified, or hallucinated reasoning is not. We will perform a comparison with a set of 2–3 datasets that a BABS analyst fully processes by hand, recording every decision, so decision fidelity is scored directly against expert calls.
- **Reproducibility** - variance of decisions and outputs across duplicate runs of the same skill on the same input.
- **Safety / cost** - destructive actions taken, agent cost (tokens, £, wall-time), and whether missing/unusual data was flagged versus fabricated.

| Step | The decision | What we measure |
|---|---|---|
| Empty-droplet calling | knee/inflection cutoff, or ambient-correction tool (CellBender/SoupX) + parameters | # barcodes called as cells; ambient fraction removed |
| Per-cell QC thresholds | min genes/cell, max % mito, min counts - fixed vs. adaptive (MAD-based) per sample | # cells retained; quality of retained distribution |
| Doublet removal | tool + expected rate (Scrublet, scDblFinder) | # doublets flagged; recall against planted synthetic truth |
| Normalisation | log1p / scran / sctransform; # highly-variable genes | downstream cluster stability |
| Integration | method (Harmony, scVI, scANVI, BBKNN); batch key; # latent dims | scIB metrics (batch mixing vs. bio conservation) |
| Clustering | algorithm + resolution parameter | # clusters; silhouette; marker separability |
| Annotation | cell-type label per cluster from markers | agreement with author reference labels (ARI) |

### Success

- A consensus single-cell map of reproducible transcriptional change in AD cortex, assembled by agents integrating the public snRNA-seq landscape at a scale infeasible by hand
- An evaluation harness and acceptance criteria that scores the agents' work, and an account of where the agents helped, where they added risk.

## The Datasets

**Datasets:**

- scRNA-seq - **raw** count matrices (10x `raw_feature_bc_matrix`) from public GEO entries. As we are starting from raw count matrices, no alignment step is required, this should reduce analysis time for each sample drastically and improve feasibility agents analysing this quantity of data in time. If time is an issue, we can reduce the number of datasets.
- Processed, author-annotated `.h5ad`, or similar, of the same datasets from the same GEO entries - used as reference truth, not input
- Synthetic snRNA-seq with planted ground truth (Splatter / scDesign3 / SERGIO)

**Ground-truth datasets:**

- **Synthetic data with planted ground truth** (Splatter, scDesign2/scDesign3, SERGIO, scReadSim) - An objective, simulated dataset has a known true number of cell types, DE gene set, doublet rate, and batch structure.
- **Published author labels** - for the *same* datasets processed from raw, the authors' annotations are the answer key for the annotation step (agent labels vs. author labels).
- **Canonical AD marker biology** - a fixed, literature-derived checklist the agents must recover (microglia *P2RY12/CX3CR1/C1QA* and disease-associated microglia/DAM; astrocytes *GFAP/AQP4*; oligodendrocytes *MOBP/PLP1*; excitatory/inhibitory neurons *SLC17A7* / *GAD1/GAD2*), anchored to the landmark AD atlases (Mathys 2019/2023, SEA-AD).
- **scIB integration metrics** - the integration step has ground-truth, but the validated scIB framework scores batch-correction vs. biological-conservation (kBET, iLISI/cLISI, ARI, silhouette)."

**Held-out datasets:**

- Datasets are split into a **discovery set** (the agents integrate these into the map) and a **held-out set** (~10–15 datasets the agents never see during map-building).
- The held-out set tests whether the consensus map *generalises*, giving two measurements:
    1. **Signature replication** - do the map's per-cell-type AD-vs-control differential-state signatures reproduce in the held-out data?
    2. **Label-transfer accuracy** - projecting held-out cells onto the agent-built reference (scANVI/scArches) checks the map is a usable reference rather than overfit to the discovery cohorts.

## Project benefits for the wider scientific community

- **A consensus AD single-cell map** - the reproducible cell-type-specific transcriptional signature of Alzheimer's cortex. This is a reference resource for the AD community and a template for "integrate the whole public landscape of disease X" studies in other conditions.
- **Setting up monitoring of agentic systems**: testing of whether these systems can achieve a task such as this, and identifying some of the roadblocks are still positive outcomes regardless of the output. Furthermore, producing a readable and accurate account of what agents have done is a useful first step in decision scoring and this would be useful to anyone applying agentic approaches across the Crick.
- **A shared, guard-railed skill/agent library** that interacts with real infrastructure which the Crick can adopt and extend. Many groups are developing these separately so this projects gives them an opportunity to share and review their work.
- **Conventions and reference patterns** for building safe, domain-encoded agentic skills that capture expert decisions (QC, hyperparameter choices).
- **A bioinformatics skill-scoring framework** (correctness, decision fidelity, safety/cost) that lets the community judge which agentic skills are trustworthy - long term could be a "reviewed skill" badge, meaning *passed the harness on test data*, mirroring how nf-core's makes its pipelines trustworthy.
- **Reproducibility evidence** from running each skill multiple times and reporting output variance - a failure mode current agentic toolkits do not test for, and one of the loudest documented risks in the literature.
- **Lower barrier to routine pre-processing** (nf-core / Cell Ranger), helping researchers get data analysis-ready with less specialist support.

## Relevant references / method papers

*Biological domain - Alzheimer's single-cell landscape:*

- Public AD single-nucleus RNA-seq series in GEO / curated in CELLxGENE (https://cellxgene.cziscience.com) - the integration target.
- Mathys H, et al. (2019), *Single-cell transcriptomic analysis of Alzheimer's disease*, Nature. doi:10.1038/s41586-019-1195-2 - landmark ROSMAP snRNA-seq AD atlas.
- Mathys H, et al. (2023), *Single-cell atlas reveals correlates of high cognitive function in Alzheimer's*, Cell. doi:10.1016/j.cell.2023.08.039.
- Gabitto MI, et al. (2024), *Integrated multimodal cell atlas of Alzheimer's disease* (SEA-AD), Nature Neuroscience. doi:10.1038/s41593-024-01774-5 - defines the expected cell-type set / AD-associated states.
- Keren-Shaul H, et al. (2017), *A unique microglia type associated with restricting Alzheimer's disease* (DAM), Cell. doi:10.1016/j.cell.2017.05.018 - canonical disease-associated microglia signature.
- Cross-study reproducibility of disease-associated cell states in single-cell atlases is an established open problem motivating a consensus-map approach.

*Agentic AI - the framework the project builds on:*

- Anthropic (2024), *Introducing the Model Context Protocol* - open standard for connecting agents to tools/data. https://www.anthropic.com/news/model-context-protocol
- Anthropic, *Agent Skills* (the `SKILL.md` format) - https://docs.claude.com and https://www.anthropic.com/learn/build-with-claude
- *The rise and potential opportunities of large language model agents in bioinformatics and biomedicine*, Briefings in Bioinformatics (2025) - surveys LLM-agent systems for bioinformatics, incl. BIA (scRNA-seq), BioMaster, BioAgents. https://academic.oup.com/bib/article/26/6/bbaf601/8320153

*Bioinformatics workflow / methods:*

- Di Tommaso P, et al. (2017), *Nextflow enables reproducible computational workflows*, Nature Biotechnology. https://www.nature.com/articles/nbt.3820
- Ewels PA, et al. (2020), *The nf-core framework for community-curated bioinformatics pipelines*, Nature Biotechnology. https://nf-co.re
- Wolf FA, Angerer P, Theis FJ (2018), *SCANPY: large-scale single-cell gene expression data analysis*, Genome Biology.
- Heumos L, et al. (2023), *Best practices for single-cell analysis across modalities*, Nature Reviews Genetics - basis for the MAD-based QC decision step. https://www.sc-best-practices.org
- nf-prov - first-party Nextflow provenance plugin, emits a Workflow-Run RO-Crate per run with no script changes; the concrete capture mechanism behind the "reproducible-by-record" checkpoints.

*Single-cell decision-ladder methods (the tools the agents choose among / are scored with):*

- Luecken MD, et al. (2022), *Benchmarking atlas-level data integration in single-cell genomics* (scIB), Nature Methods. doi:10.1038/s41592-021-01336-8 - the integration-scoring framework.
- Korsunsky I, et al. (2019), *Fast, sensitive and accurate integration of single-cell data* (Harmony), Nature Methods. doi:10.1038/s41592-019-0619-0.
- Lopez R, et al. (2018), *Deep generative modeling for single-cell transcriptomics* (scVI), Nature Methods. doi:10.1038/s41592-018-0229-2.
- Wolock SL, et al. (2019), *Scrublet: computational identification of cell doublets*, Cell Systems. doi:10.1016/j.cels.2018.11.005.
- Germain P-L, et al. (2022), *Doublet identification in single-cell sequencing data* (scDblFinder), F1000Research. doi:10.12688/f1000research.73600.2.
- Lun ATL, et al. (2016), *Pooling across cells to normalize single-cell RNA-seq data* (scran), Genome Biology. doi:10.1186/s13059-016-0947-7.
- Hafemeister C, Satija R (2019), *Normalization and variance stabilization … regularized negative binomial regression* (sctransform), Genome Biology. doi:10.1186/s13059-019-1874-1.
- Rousseeuw PJ (1987), *Silhouettes: a graphical aid to the interpretation and validation of cluster analysis*, J. Comput. Appl. Math. doi:10.1016/0377-0427(87)90125-7.

*Evaluation & benchmarks (what we build the harness against):*

- GenoTEX - Liu et al. 2024, arXiv:2406.15341 - closest fit for the sequencing→analysis handoff.
- BixBench - Mitchener et al. 2025, arXiv:2503.00096.
- BioML-bench - Miller & Greenig 2025, bioRxiv 10.1101/2025.09.01.673319.
- scBench - Workman et al. 2026, arXiv:2602.09063 *(preprint, not yet peer-reviewed)*.
- BiomniBench (process-level eval) - 2026, doi:10.64898/2026.05.12.724604 *(preprint)*.

*Synthetic data / planted ground truth:*

- Splatter - Zappia et al. 2017, doi:10.1186/s13059-017-1305-0.
- scDesign2 - Sun et al. 2021, doi:10.1186/s13059-021-02367-2; scDesign3 - Song et al. 2023, doi:10.1038/s41587-023-01772-1.
- SERGIO (planted regulatory structure) - Dibaeinia & Sinha 2020, doi:10.1016/j.cels.2020.08.003.
- scReadSim (synthetic reads) - Yan et al. 2023, doi:10.1038/s41467-023-43162-w.
- Simulator fidelity benchmark - Cao et al. 2021, doi:10.1038/s41467-021-27130-w.

*Related agentic toolkits (prior harnesses we build on / differ from):*

- CellAtria - Nouri et al. 2026, *npj Artificial Intelligence*, doi:10.1038/s44387-025-00064-0 - a *published, peer-reviewed* single-cell agent (contrast to the single-author toolkits below).
- K-Dense AI - https://github.com/K-Dense-AI
- Claw Bio - https://github.com/ClawBio/ClawBio
- SciAgent Skills - https://github.com/jaechang-hits/SciAgent-Skills
- Biomni (Stanford) - https://biomni.stanford.edu/
- Claude for Science - https://claude.com/product/claude-science
- These show the appetite for agentic bioinformatics, but are typically single-author and not community-curated like nf-core - the gap this project targets.

---
