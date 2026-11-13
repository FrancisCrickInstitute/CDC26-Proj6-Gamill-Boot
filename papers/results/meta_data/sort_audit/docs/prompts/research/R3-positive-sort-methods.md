# Research brief R3: how to test whether a sort captured the whole population

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` first. It explains the project, the two tests and where everything is.

## Why this is needed

I am writing the spec for the positive sort test. The question it answers: when a study sorted for a population, did it capture all of it, or did the sort marker leave part of it behind? Mrinal's approach is to pool many unsorted studies, cell-type the pool, pull out the population of interest computationally, and compare that population with the sorted one. I need you to work out, from the published literature and established practice, how that comparison should be made so that a difference means the sort missed something and not that two studies were prepared differently. Your report becomes the methods section of the spec for this test.

## The problem, concretely

Two sets of cells, both human brain, both typed by the same classifier on the same vocabulary (Cell Ontology terms, hierarchical):

- **Sorted**: one study's enriched population, for example NeuN-sorted nuclei, from a few to a few dozen donors.
- **Pseudo-enriched**: cells of the same population picked out of a pool of unsorted studies by their labels. The pool will be several studies and hundreds of thousands of cells.

Mrinal's three questions are: are the same subtypes present; in comparable proportions; and do matching subtypes have the same expression profiles (he calls the tool for the last one a correlation mapper)?

The hard parts, as I see them. Tell me if I have missed any.

- **Confounding by study.** Sorted and unsorted cells usually come from different studies, with different donors, brain regions, chemistries, depths and nuclear preparations. Sorting itself may change the transcriptome. How do published comparisons separate "this subtype is missing from the sort" from "these two studies differ"? One dataset we hold (GSE263468) has NeuN-sorted and unsorted nuclei from the same donors: how should a within-study paired design like that be used, as the primary analysis, as calibration for the cross-study one, or both?
- **Comparing composition.** Subtype proportions are compositional and vary by donor. Which methods are established for testing whether a subtype is depleted in one group (the differential-abundance literature), what does each assume, and which fit a sorted-versus-unsorted contrast where the denominators differ by design?
- **Comparing without trusting the labels.** If the classifier systematically mislabels a subtype, a label-based comparison inherits the error. What label-free approaches exist for asking whether one set of cells covers the same transcriptional space as another (mapping onto a shared reference embedding, neighbourhood-level abundance, coverage measures), and what are their known failure modes?
- **Comparing expression profiles.** How should profile similarity between matching subtypes be measured and judged: pseudobulk per donor, which genes, which correlation or distance, what null or baseline says how similar two independent samples of the same subtype normally are, and how depth differences are handled.
- **The marker itself.** A direct line of evidence: among pseudo-enriched cells of the population, which express little of the sort marker's transcript (RBFOX3 for NeuN), and are those the cells missing from the sorted set? What are the limits of inferring protein-level sorting behaviour from transcript levels in nuclei?
- **Uncertainty.** Donors are the unit, and here studies are a second level above them. What interval and what test are defensible when the sorted side is a single study?
- **Where set overlap belongs.** Mrinal mentioned Jaccard overlap. Say where an overlap index is the right measure in this test (shared subtypes, shared marker genes, neighbourhood overlap) and where it is not.

## What I want back

A recommended design for the test, step by step, with the reason for each step and the source behind it; the alternatives you considered and why you ranked them lower; the failure modes and how the design detects each; a proposal for what the correlation mapper should compute and report; and what remains unproven and would need a simulation or a control experiment in our own data. Where the literature offers nothing directly applicable, say so plainly and reason from the closest established method.

Read each source you cite and report what it says, with the DOI or URL. Mark anything you could not open as unverified. Search for work that contradicts the approach as well as work that supports it. I would much prefer "the evidence here is thin" to a confident recommendation resting on one paper.

## Access

Web research, plus read-only access to the repository and NEMO if a fact about our data would sharpen the answer (same limits as in the context file: small text files only, no jobs, nothing written on NEMO).

## Deliverable

Write one file: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R3-positive-sort-methods.md`.

Your final message to me should give the recommended design in a dozen lines, the two or three decisions where the evidence is weakest, and anything in my framing above that you think is wrong.
