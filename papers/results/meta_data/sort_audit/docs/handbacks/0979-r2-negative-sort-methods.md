---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 979
received: 2026-11-13T09:18Z
agent_session: ses_e2bf03356ffeU4hz80r5T0XmHk
state: completed
description: R2 negative sort methods
---
<subagent sessionID="ses_e2bf03356ffeU4hz80r5T0XmHk" state="completed" description="R2 negative sort methods">
The report is written at `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R2-negative-sort-methods.md`. No published method exists for auditing the purity of a sorted single-cell dataset, so the design is assembled from adjacent literatures. It has not been validated end to end and needs calibrating on our own data before any number is quoted.

## Recommended design

1. **Fix everything first.** Target set per dataset, broad classes, marker panels and every threshold are fixed before any sorted dataset is scored; blind labelling and unblinded scoring are separate stages.
2. **Least-filtered counts.** Start from the least-filtered counts, keep libraries separate, and report on two denominators (all deposited barcodes, and those passing our quality control).
3. **Per-cell labels only.** Take unsmoothed calls from each classifier and map them to broad class through the Cell Ontology. Cluster-majority labels hide scattered contaminants.
4. **Label-free evidence per cell.** Counts, genes, mitochondrial fraction, a doublet score (recorded, not used as a filter), and the fraction of counts on canonical marker panels.
5. **One status per cell.** Each cell is on-target, confirmed off-target single nucleus, hybrid, unsupported classifier call, or unresolved. Marker thresholds come from genuine cells of each class in unsorted nuclei of the same preparation.
6. **Dataset purity as two bounds.** Lower bound is confirmed cells; upper bound adds hybrid and unresolved. The deposit is fully observed, so there is no sampling interval here.
7. **Protocol purity with a donor-clustered interval.** Korn-Graubard is primary near zero, with Wilson on the same effective sample size beside it.
8. **Donor-level statements where that interval fails.** With zero observed, or contamination concentrated in one or two donors, report per-donor fractions and a bound on the fraction of sorts affected (for zero of D donors: 18% at 15 donors, 6% at 46).
9. **Measure the false-positive floor and detection limit.** Build blanks, spike-ins at 0.1% to 5%, synthetic doublets and ambient-loaded cells from unsorted nuclei of the same study.
10. **Error-rate correction as a sensitivity analysis only.** Rogan-Gladen with the Bayer-Fay-Graubard melded interval, not the headline.
11. **Detection rule.** Confirmed fraction above the blank floor, at least 30 confirmed cells (50 to quote a number), a marker-coherent group, and two classifiers agreeing; then "in k of D donors".
12. **Positive control.** The GSE263468 "All nuclei" fraction (same donors, same sorter) must show a large glial fraction and the NeuN-positive fraction a much smaller one.

## Where the evidence is weakest

- **Whether classifier error rates transfer from unsorted to sorted material.** Off-target nuclei that pass a gate are a selected subset, and nothing in expression data alone can test whether they resemble ordinary nuclei of that type. This is why I ranked the correction you proposed below marker adjudication.
- **Any interval when contamination sits in a few donors.** Korn and Graubard give this as their own counterexample, and Franco et al. excluded zero-variance samples from their simulations. No paper covers 15 to 46 donors at fractions under 5%, so the concordance simulation needs extending to that regime.
- **The numbers in the detection rule.** The 30 and 50 cell thresholds are borrowed from rare-event flow cytometry (abstract only, and the event counts are my arithmetic). The three-donor threshold has no source. The spike-ins should replace them with measured limits.

## What I think is wrong in your framing

- **"Enriched for one population" does not hold for depletion sorts.** GSE268599 and GSE327289 removed NeuN-positive and OLIG2-positive nuclei, so microglia and vascular cells there are on-target. If the target is written as "astrocytes", the test reports half or more as contamination.
- **"The fraction off-target with an interval" conflates two quantities.** Purity of this deposit has classification uncertainty only; purity of the protocol has donor sampling uncertainty. The donor interval answers the second, and the team's question is mostly the first.
- **A doublet is not a false positive for purity.** A neuron-oligodendrocyte doublet needs an oligodendrocyte nucleus in the sorted tube. Doublets inflate an off-target population by roughly twice the multiplet rate and cannot create one.
- **"Agreement between independent classifiers" overstates it.** The three tools share training data, so I treat marker evidence as the independent line.
- **Ambient RNA matters less for labels than feared, on thin evidence.** One genotype-based benchmark in mouse kidney found reference classification robust to it. In grey matter the ambient pool is neuronal, so the bigger risk is real glia looking like hybrids.

## Limits

- **Not read in full.** Dean and Pagano 2015 was blocked by the publisher and is described only through two papers that cite it. About a dozen sources were read as abstracts only and are marked in section 10. I found no primary purity figure for NeuN nuclear sorting.
- **Not checked on NEMO.** Section 9 lists five facts to check; the most useful is how the authors' own non-neuronal labels in GSE263468 split between the two sort fractions.
- **Scratch files.** Downloaded source texts are in the OpenCode temp folder under `r2scratch/`; nothing else was written to the project or to NEMO.
</subagent>
