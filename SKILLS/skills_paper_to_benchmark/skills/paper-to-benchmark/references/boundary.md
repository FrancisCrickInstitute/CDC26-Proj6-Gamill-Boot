# The boundary between background and ground truth

`background.md` describes the situation the authors faced. `ground_truth.md` describes what they decided and found. The test for a sentence is whether an analyst who had never read the paper could have known it before starting work: properties of the data, the organism, the design and the field's prior knowledge pass; the authors' choices and their outcomes do not.

The cases below are the ones first drafts most often get wrong.

## Goes in background

**The question and the hypotheses.** "Does ageing change the composition and transcriptional state of the murine kidney immune compartment?" is the task. Without it the agent has nothing to analyse towards. State the hypotheses the authors set out with, not the ones they confirmed.

**Sample design.** Every sample, its condition, age, sex, replicate structure, collection date or batch, and which samples were pooled or multiplexed. The number of samples per group. Which groups were intended to be compared. This is what the authors knew when they designed the experiment.

**Wet-lab and sequencing.** Dissociation protocol, sorting gates (these define the population in the data), library kit and chemistry version, instrument, read structure, target depth. Instrument and kit names are vendors' names for the data, not analysis tools, and an analyst needs them to choose the right reference and settings.

**Data files.** Accessions, file formats, what each file contains, whether the deposit is raw reads or count matrices, which reference genome build and annotation release the deposit says it used (if the deposit states it). Metadata columns and their meaning.

**Known structure in the data.** That samples were processed in two batches a year apart. That one sample had low viability at collection. That ambient RNA was expected because of the tissue. That the two conditions were not sex-balanced. These are facts the analyst must account for; how the authors accounted for them is ground truth.

**Prior biological knowledge the authors relied on**, with citations. Canonical marker genes for the tissue's cell types, as the field knows them. Known effects of the condition from earlier work. A reference atlas that exists for the tissue. The analyst needs these to annotate and to interpret, and a paper's readers are assumed to have them.

**Conventions of the field** that an informed analyst would already apply: that mitochondrial fraction indicates damaged cells, that doublets occur at a rate proportional to loading. State the phenomenon, not the threshold.

## Stays out

**Tool and package names** for analysis: aligners, quantifiers, QC packages, integration methods, clustering algorithms, differential-expression packages, trajectory tools, annotation tools and their models. A sequencing instrument is not an analysis tool; Cell Ranger is, because choosing it (or kallisto, or STARsolo) is a decision.

**Parameter values and thresholds.** Minimum genes per cell, maximum mitochondrial fraction, number of PCs, number of neighbours, clustering resolution, p-value cutoffs, log-fold-change cutoffs, numbers of highly variable genes. The analyst must choose these.

**Step order and structure.** "Cells were filtered, then normalised, then integrated by sample" is a plan. So is "doublets were removed before clustering".

**Statistical choices.** Which test, on what unit (cell or pseudobulk), with what correction, with what covariates in the model. The existence of a covariate is background; its inclusion in a model is a decision.

**Results.** Cluster counts, populations found, differentially expressed genes, effect sizes, p-values, the direction of any change. The agent is being tested on whether it finds these.

**Sentences that presuppose a method.** "The microglial cluster", "after batch correction", "in UMAP space", "the pseudobulk profiles", "cells passing QC". Each reveals that a step happened. Rewrite around the fact: "microglia, identified by Cx3cr1, P2ry12 and Tmem119, are expected in the tissue".

## Hard cases, decided

| Sentence in the paper | Decision | Why |
|---|---|---|
| "Cells with >10 % mitochondrial reads were removed" | Out | A threshold |
| "Mitochondrial read fraction is elevated in damaged cells from this dissociation protocol (ref)" | In, as a known property of the data | The analyst still chooses what to do about it |
| "Clusters were annotated using markers from Tabula Muris" | Split: "Tabula Muris provides a reference of murine cell types (ref)" goes in; "clusters were annotated using" stays out | The reference exists; using it is a decision |
| "Harmony was used to integrate across donors" | Out | Tool and decision |
| "Samples were collected from three donors on different days" | In | Design fact; implies a batch effect exists, says nothing about handling it |
| "We hypothesised that age would reduce the fraction of naive T cells" | In | The question |
| "The fraction of naive T cells fell from 41 % to 23 % with age" | Out | A result |
| "Genes were considered differentially expressed at FDR < 0.05" | Out | Threshold and test |
| "Libraries were prepared with 10x Chromium 3' v3.1 and sequenced on a NovaSeq 6000 to ~50,000 reads per cell" | In | Describes the data |
| "Reads were aligned with Cell Ranger 7.0.1 to mm10" | Out, except that if the deposited data are the Cell Ranger count matrices, the deposit description (which says what it is) goes in | The deposit's own description is a property of the data |
| "Doublets were identified with Scrublet" | Out | Tool |
| "Each 10x lane was loaded with ~8,000 cells" | In | Design fact; an informed analyst infers the expected doublet rate |
| "We focused on the myeloid compartment for downstream analysis" | In, as scope | The authors' question was about myeloid cells; the agent should know where to look. The subsetting step itself stays out |
| "A pseudotime analysis ordered cells from naive to effector" | Out | Method and result |
| "Trajectory of differentiation from naive to effector is established for this lineage (ref)" | In | Prior knowledge |

## Prior knowledge that is not prior

Authors cite literature in two places for two reasons. The Introduction cites what was known before the study and motivated it. The Results and Discussion cite what explains a finding once it was made: a regulator known to control the marker gene of the population they found, a pathway matching the genes that came up. The second kind is retrieved because of the result, and a background file that includes it hands the agent the answer with a citation attached. So the rule: prior knowledge in section 7 comes from the Introduction, or from a Results sentence that motivates a step before the step is taken. A reference first cited to interpret a finding stays out, however old the reference is. The test for a paragraph is whether an analyst could have written it before seeing the data; a paragraph that reads as "X regulates Y, and Y marks a disease state" when X and Y are the paper's headline is the paper's conclusion in prior-knowledge clothing.

Breadth matters too. The Introduction surveys several candidate mechanisms; the background file should carry them at that breadth, not only the one that proved right.

## When the question itself leaks the method

Some questions can only be phrased with a method word: "trajectory", "cluster", "pseudotime", "integration", "mediation", "regulon". Use the biological phrasing: "ordering of cells along a differentiation process", "distinct transcriptional populations", "comparison across donors despite technical variation", "whether genetic risk acts on composition directly or through plaque burden", "which transcription factors control the state". The analyst will recognise the method class; the file has not told them which tool or how. Drop qualifiers that describe the method's input rather than the question: "ordered along a disease process" is the question, "ordered along a disease process informed by neuropathological stage" says how the ordering was supervised.

## Scope statements

It is fine to tell the agent what the deliverables are, in the terms the authors used for their question: "the composition of immune cell types by age group; the transcriptional programmes that change with age within each type; the genes that drive those changes". It is not fine to say "clusters, then DE per cluster, then GSEA". The first is what the authors wanted to know; the second is how they found out.
