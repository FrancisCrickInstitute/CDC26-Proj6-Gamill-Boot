# Human curated skills

This skillset has first been written by humans (Ahsan Arif and Ferran Cardoso).
They have primed the text and then have set an agent to iterate 
Final formatting of the file may eventually by done by an LLM.

This should eventually cover the whole process for analysing a collection of scRNA-seq (and snRNA-seq) Alzheimer datasets and determining biological ground truths from the disease by looking at common and consistent biological components (e.g. cell types, markers,...).
For nor however we will only be focusing on testing 3 variant approaches for pre-processing, quality control, dimensionality reduction, clustering and potentially cell typing. Eventually integration and a formal framework for comparing datasets will be needed.

## Prompts for the agent to edit and write the skillset

### 1st Pass

Background: you are a bioinformatician specialising in analysis of scRNAseq data.
Task: Based on the instructions below (section called Instructions for Agent in SKILLS_custom.md) and best practices on scRNA-seq analysis where they don't explicit clash with my instructions and linked references (thesis and paper), define a workflow with the following steps; data loading from different modalities, pre-processing, QC, filtering, normalisation, scaling, dimensionality reduction, clustering, batch correction/harmonisation, and cell type annotation and differential expression. If any key steps are missing from this list please add. But stop after differential expression. You must use Python over R when possible, and the most important thing is that you follow my instructions and then think about best practices and gold standard analysis particularly around statistical methods. My opinionated instructions and philosophy as depicted in my thesis should take preference over alternatives.
Constraints: Perform no analysis, alter no files, ask if anything is unclear. You must not read any of the files in this repo, they are not relevant to this task.
Deliverable: Perform research of the best practices and write a SKILL.md and any other relevant accompanying files/scripts to go with it that will guide an agent through scRNAseq analysis.


# Instructions for Agent

## Workflow outline

1. Load count matrix
2. Quality control and filtering
   1. Gene filtering
   2. Cell filtering
   3. Mitochondrial content
   4. Doublet removal?
3. Dimensionality Reduction
4. Clustering (structure in cell space)
5. DE and cell typing (structure in gene space)
**FUTURE STEPS**
6. Integration

## Framework instructions

THis is mainly Ferran's opinionated approach for scRNA-seq. You can more information and examples on his workflows, philosophy and approaches within his [PhD thesis](https://github.com/fercrcode/FerranCardoso_ThesisPhD), [Cell publication](https://www.cell.com/cell/fulltext/S0092-8674(23)01221-7) and [companion github repo](https://github.com/TAPE-Lab/Qin-CardosoRodriguez-et-al). 

Insofar as you can use the scverse to process and analyse the data, including both the current steps (scRNA-seq analysis) but also future ones (integration with scvi-tools or other state-of-the-art approach). Normalisation should be consistent, biologically grounded and prefering a light touch to heavy handed methods.
Given that cell-phase is not an explicit question of interest feel free to remove its effects during normalisation unless the user dictates otherwise.
For quality control prefer to use sensible settings for the filters that are adequate for the biological question at hand and use quantile metrics when appropriate.
Dimensionality reduction should be based on utilising PCA first to a relatively large dimensionality (50 or even 100 components). THen you can establish whether or not relevant biology is captured as the largest sources of variation or if perhaps technical artefacts are at play that may indicate if stronger filtering is needed. 
Then you should aim to construct a single kNN graph that will be the basis for both unsupervised clustering using the Leiden algorithm and dimensionality reduction for visualisation using the PHATE algorithm.
For clustering I would recommend starting with a relatively high resolution and an algorithm like clustree to then group clusters together based on their pooling into clusters at a coarser resolution. Use also biological context if possible (i.e. DE genes, but this may result in a catch 22).
Once clusters have been defined, attempt to map them back to cell types (and/or states) using differential expression and potentially cell typing tools like CellTypist. For differential expression consider good modelling practices based on metadata and If using a cell typing tool however, take care to use a bona fide and established reference that has very solid bioligical information, both of normal biology but also a pathological context if possible (and if available). Eventually you will also work with metatadata and integration, where things like differential abundance (accounting for experimental design as is relevant) will be relevant.

