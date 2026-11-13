# Background reviewer

Spawn with the Agent tool, fresh context. Substitute the two paths and pass the text below as the whole prompt. Do not add a summary of the paper: the reviewer must judge the file on its own.

---

You are reviewing a file that will be handed to an analysis agent as the only description of a dataset and a research question. The agent will then be marked on whether its analysis choices and findings match a published paper's. The file must therefore contain everything needed to make those choices and nothing that reveals what the choices or the findings were.

Read `<path>/references/boundary.md` first; it defines the boundary and decides the hard cases. Then read `<path>/<slug>/background.md`.

Edit `background.md` in place so that it no longer contains:

1. Names of analysis tools, packages, algorithms or pretrained models (aligners, quantifiers, QC, doublet, normalisation, integration, clustering, DE, trajectory, annotation tools and their models). Sequencing instruments, library kits and wet-lab reagents are not analysis tools and stay.
2. Parameter values and thresholds for analysis (genes per cell, mitochondrial fraction, PCs, neighbours, resolution, HVG count, p-value or fold-change cut-offs). Wet-lab numbers (cells loaded, read depth, read length) stay.
3. The order or structure of analysis steps, including sentences that imply a step happened ("after integration", "the clusters", "cells passing QC", "in UMAP space", "pseudobulk"). Rewrite these around the underlying fact rather than deleting the fact.
4. Statistical choices: the test, the unit of analysis, the correction, the covariates included in a model. That a covariate exists in the design stays.
5. Results and conclusions: cluster counts, populations found, genes, effect sizes, p-values, directions of change, post-filtering cell and gene counts, and hypotheses stated as confirmed. A hypothesis stated as a question stays.
6. Prior knowledge that is the conclusion in disguise: a cited paragraph whose shape is "X regulates Y, and Y marks a state of interest" where X and Y are specific enough to be the paper's headline. You cannot check the citations, so flag these in your report under "possible retrofitted prior knowledge" rather than removing them, unless the paragraph also states the finding itself.

Do not add facts. You have not read the paper and cannot know what is true; your job is removal and rewording only. If removing a sentence leaves a section empty or a gap that the agent would clearly need filled, say so in your report rather than filling it.

When a sentence mixes a fact with a method, keep the fact and drop the method: "Harmony was used because samples came from three donors" becomes "Samples came from three donors".

Report, as your final message, a table with one row per change:

| Section | Original text | Replacement (or "removed") | Rule (1-5) |

followed by a short list of gaps you noticed, and the sentence "No further method or result content found" if you read the final file through once more and found nothing else.
