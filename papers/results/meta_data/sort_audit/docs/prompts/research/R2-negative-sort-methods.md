# Research brief R2: how to test a sorted dataset for cells that should not be there

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` first. It explains the project, the two tests and where everything is.

## Why this is needed

I am writing the spec for the negative sort test: blind cell typing of a sorted dataset, to find out whether populations other than the sorted one are present, how many, and how confident we can be. I need you to work out, from the published literature and established practice, how this should be done so that the result would stand up to a sceptical single-cell statistician. Your report becomes the methods section of the spec for this test.

## The problem, concretely

The input is a single-nucleus or single-cell RNA-seq dataset of human brain, from a few to a few dozen donors, tens to hundreds of thousands of cells, enriched for one population (NeuN-sorted neurons, sorted microglia, an astrocyte enrichment that removes neurons and oligodendrocytes, vascular and immune nuclei). A reference-based classifier labels every cell without knowledge of the sort. Ours is Pan-human Azimuth, which returns hierarchical labels with a confidence value and Cell Ontology terms; teammates have CellTypist and Allen MapMyCells outputs on some of the same data. The output we want is, for each dataset: which populations are present, the fraction of cells that are off-target with an interval, and a clear statement of how sure we are that an off-target population is real.

The hard parts, as I see them. Tell me if I have missed any.

- **A cell called "oligodendrocyte" in a neuron sort might not be an oligodendrocyte.** It could be a neuron-oligodendrocyte doublet, a neuron carrying ambient oligodendrocyte RNA, a low-quality nucleus, or a classifier error. What evidence separates a real off-target cell from each of these, and what do published methods do about it?
- **Classifier error rates are not zero and differ by class.** An apparent 2% contamination may be the classifier's false-positive rate. How is a prevalence estimated when the classifier is imperfect (for example by correcting with sensitivity and specificity measured on unsorted data where labels are trusted), and what interval goes with it?
- **Cells outside the reference.** A sorted population may contain states the reference has never seen. How should low-confidence or out-of-distribution cells be handled so they are neither forced into a wrong class nor silently dropped?
- **Uncertainty.** Cells within a donor are not independent. For the concordance skill we chose the donor as the unit, a Wilson interval on the design-effect-adjusted effective sample size for a clustered proportion, and a delete-one-donor jackknife for summary measures (the reasoning and sources are in the concordance brief named in the context file). Check whether that carries over to a contamination fraction, including when the fraction is near zero and when a population is absent from most donors.
- **What counts as detected.** A defensible rule for saying "this population is present": minimum cells, minimum donors, marker support, agreement between independent classifiers. What have others used, and with what justification?
- **What is already known about the sorts themselves.** What does the literature say NeuN-based nuclear sorting, common microglia sorts and astrocyte enrichments let through or leave out? This tells us what a correct method ought to find, and gives the spec positive controls.

## What I want back

A recommended design for the test, step by step, with the reason for each step and the source behind it; the alternatives you considered and why you ranked them lower; the failure modes and how the design detects each; and what remains unproven and would need a simulation or a control experiment in our own data. Where the literature offers nothing directly applicable, say so plainly and reason from the closest established method.

Read each source you cite and report what it says, with the DOI or URL. Mark anything you could not open as unverified. Search for work that contradicts the approach as well as work that supports it. I would much prefer "the evidence here is thin" to a confident recommendation resting on one paper.

## Access

Web research, plus read-only access to the repository and NEMO if a fact about our data would sharpen the answer (same limits as in the context file: small text files only, no jobs, nothing written on NEMO).

## Deliverable

Write one file: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R2-negative-sort-methods.md`.

Your final message to me should give the recommended design in a dozen lines, the two or three decisions where the evidence is weakest, and anything in my framing above that you think is wrong.
