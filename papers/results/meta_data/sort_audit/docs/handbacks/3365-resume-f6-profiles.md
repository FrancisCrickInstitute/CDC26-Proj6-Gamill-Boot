---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3365
received: 2026-11-13T13:37Z
agent_session: ses_e2b4757a3ffe9dBD3ov3Zb4VY1
state: completed
description: Resume F6 profiles
---
<subagent sessionID="ses_e2b4757a3ffe9dBD3ov3Zb4VY1" state="completed" description="Resume F6 profiles">
**Mrinal's question: how does NeuN (RBFOX3) expression relate to neurons and to other cell types?** In unsorted nuclei, the NeuN transcript is neuronal. Glia sit a median 17- to 20-fold below neurons (6- to 68-fold depending on the study), and microglia and vascular cells 6- to 11-fold below. No non-neuronal class carries it often enough to suggest a NeuN-positive population. Chandelier cells are the one exception among neurons: their transcript is about 5.5-fold below the average neuronal subclass, which puts them in the non-neuronal range. They are also the one subclass F5 found the sort under-captures. Across all subclasses, though, the prespecified test (spec 7.8) that RBFOX3 predicts capture did not reach significance.

## RBFOX3 numbers

Detection below is the expected share of nuclei with at least one RBFOX3 count when each nucleus is thinned to 1,000 counts.

**By class and subclass, unsorted nuclei** (`rbfox3_by_class.tsv`, `rbfox3_by_subtype.tsv`). Classes are read through A13's tables, with the custom team's `cell_state` and the SEA-AD supertype. Values are medians over 6 studies.

| Group | Fold below all neurons | Detection |
|---|---|---|
| Excitatory neurons | (above the neuronal mean) | 27% |
| Inhibitory neurons | 1.5 | 22% |
| Neuronal subclasses other than chandelier | | 15–39% |
| Chandelier cells | about 7 (4–12) | 5% |
| Endothelial cells | 5.9 | 3.5% |
| Mural cells | 10 | 2.4% |
| Microglia | 11 | 3.1% |
| Astrocytes | 17 | 1.7% |
| Oligodendrocytes | 18 | 1.5% |
| Oligodendrocyte precursors | 20 | 1.2% |

The subclass ranking agrees well between the four frontal studies (Spearman 0.85–0.93 for every pair).

**(A) Against F5's capture** (`rbfox3_vs_capture.tsv`). This is a confirmatory test of a fixed prediction. The ranking code was written at 11:59 UTC and the ranking rule at 13:00:20 UTC. F5's table was written at 13:01:20, and I first opened an F5 file at about 13:35. One correction to your note: the rule predates F5's result, not only my seeing it.

| Subset (subclasses) | Spearman | One-sided permutation p | Donor bootstrap 95% |
|---|---|---|---|
| All (17) | 0.35 | 0.083 | 0.24–0.57 |
| Without chandelier (16) | 0.22 | 0.20 | |
| Interneurons (8) | 0.38 | 0.18 | |
| Interneurons without chandelier (7) | 0.07 | 0.45 | |
| Excitatory (9) | −0.25 | | |

- **Why these intervals.** The bootstrap resamples donors, with GSE263468's donors drawn once for both the RBFOX3 score and the capture estimate, because they feed both. It shows the estimate is stable to which donors were sampled. The permutation over subclasses tests the hypothesis itself. The jackknife over GSE263468 donors gives 0.04–0.67.
- **Pearson** is 0.79 (p = 0.007), but only because of chandelier cells; without them it is 0.32.
- **Share of nuclei with zero RBFOX3 counts** against capture: Spearman −0.38 (p = 0.066), Pearson −0.70. Chandelier nuclei are 95% zero; every other subclass is 61–85%.
- **The ranking does not explain the rest.** Pvalb has the second-lowest RBFOX3 but is captured at 0.95. The 0.68–0.75 capture of Sncg, Pax6, Vip and Sst is not explained by RBFOX3.
- **Independence check.** A score built without GSE263468, so sharing no donors with F5's estimate, gives the same answer (0.39, p = 0.06).
- **Caveat.** This is transcript, not NeuN protein; within nuclei the two have been found inversely related (Chung 2021).

**(C) GSE263468, sorted against unsorted** (`rbfox3_sorted_vs_unsorted.tsv`), 26 paired 10x units, 21 donors.
- **Chandelier cells.** Sorted chandelier nuclei carry twice the transcript of unsorted ones: 117 against 57 CPM. The donor-paired log2 ratio is +0.89 (95% 0.43 to 1.36), higher in 14 of 15 donors. This fits a gate that keeps the NeuN-higher part of a NeuN-low population.
- **Other neurons.** Within every other subclass the two fractions are the same, except Vip at +0.13.
- **Glia in the sorted fraction.** Pooled, they have about twice the transcript of the same class unsorted, but are still 14- to 35-fold below neurons, and paired by donor the difference is not consistent. They look like glia carrying more neuronal ambient RNA, not neurons or doublets.
- **Small exceptions.** About 140 sorted nuclei that MapMyCells calls oligodendrocyte precursors, and about 50 called vascular, sit at neuron-like RBFOX3 levels.

**(D)** `rbfox3_per_cell.tsv.gz` is on NEMO in `profiles/`: 891,195 nuclei with `cell_key`, raw RBFOX3 count, the total over the 9,784 genes I use as the CPM denominator, and the total over all genes. A README beside it says which.

## Correlation mapper: does each label mean the same thing on both sides?

As spec 7.9 says, this checks that a label means the same thing on both sides. It is not evidence that the sort was complete: stray RNA changes profiles even under a perfect sort, and an even loss across every subtype would still match.

Within GSE263468: NeuN-sorted against unsorted nuclei of the same 21 donors, 10x, 440 genes chosen from the other studies only. Position runs from the similarity to the nearest different subclass (0) to the similarity of two random halves of the donors (1). Interval: delete-one-donor jackknife. Across studies: sorted BA9 nuclei against GSE263468 unsorted, GSE243292, GSE303823 and GSE284141, in that order (M = matches, X = does not match, n/a = too few unsorted nuclei).

| Subclass | Best match (mutual) | ρ [95% CI] | Position | Verdict | Across studies |
|---|---|---|---|---|---|
| L2/3 IT | itself (yes) | 0.844 [0.842, 0.846] | 1.01 | matches | M M M M |
| L4 IT | itself (yes) | 0.843 [0.841, 0.845] | 1.02 | matches | M M M M |
| L5 IT | itself (yes) | 0.830 [0.829, 0.832] | 1.00 | matches | M M M M |
| L6 IT | itself (yes) | 0.853 [0.852, 0.854] | 0.99 | matches | M M M M |
| L6 IT Car3 | itself (yes) | 0.872 [0.869, 0.875] | 1.01 | matches | M M M M |
| L5 ET | itself (yes) | 0.646 [0.558, 0.735] | 0.98 | matches | n/a X X X |
| L5/6 NP | itself (yes) | 0.831 [0.827, 0.835] | 1.00 | matches | M M X M |
| L6 CT | itself (yes) | 0.815 [0.810, 0.820] | 1.01 | matches | M M M M |
| L6b | itself (yes) | 0.849 [0.847, 0.852] | 1.02 | matches | M M M M |
| Lamp5 | itself (yes) | 0.866 [0.864, 0.869] | 1.03 | matches | M M M M |
| Lamp5 Lhx6 | itself (yes) | 0.883 [0.880, 0.886] | 1.03 | matches | M M M M |
| Pax6 | itself (yes) | 0.825 [0.812, 0.838] | 1.03 | matches | M M M M |
| Sncg | itself (yes) | 0.817 [0.805, 0.829] | 1.03 | matches | M M X M |
| Vip | itself (yes) | 0.829 [0.825, 0.833] | 1.02 | matches | M M M M |
| Pvalb | itself (yes) | 0.851 [0.849, 0.853] | 1.01 | matches | M M M M |
| Chandelier | itself (yes) | 0.870 [0.861, 0.878] | 1.03 | matches | M M M M |
| Sst | itself (yes) | 0.828 [0.823, 0.832] | 1.03 | matches | M M X M |
| Sst Chodl | itself (yes) | 0.756 [0.699, 0.814] | 1.05 | matches | M M M M |

- **No subclass shows a shift.** Every one sits at its ceiling.
- **The five across-study failures are not caused by the sort.** GSE263468's own unsorted fraction fails against the same studies identically: the sort changes cross-study similarity by −0.02 to +0.04 for every subclass. Four failures involve GSE303823, which contains non-cortical tissue. L5 ET is not recognised even between unsorted studies (2 of 6 directed pairs).
- **The same holds** in Drop-seq (18 of 18 match), at ≥ 500 genes, and with all three GSE263468 regions on the sorted side.

## Genes that differ, by cause

- **Within the study, the sort leaves no gene-level mark.** Across 16 subclasses only 3 genes are flagged, against 1–34 between random halves of one fraction. The flags in the small L5 ET and Sst Chodl groups are below that random-halves level, so they are noise.
- **Whole categories shift only slightly.** Sorted neurons carry a little more transcript of other neurons (+0.12 log2) and of mitochondrial and ribosomal genes (+0.14), and no less glial transcript.
- **Across studies, 78–80% of flagged genes are study differences.** GSE263468's unsorted fraction shows them too. The rest are glial-ambient markers and genes just over the cut-off. GSE263468 as a whole has less mitochondrial, ribosomal and immediate-early transcript (both its fractions passed a sorter) and 1.4–2.6-fold more RBFOX3.
- **The detection floor caught GSE263468's under-counted genes.** 891 genes fail there, including SNAP25, PLP1, AQP4 and GFAP; all are listed and excluded.

## What I ran, inferred and left out

- **Ran.** All work ran as NEMO jobs, listed in `actions_reasons_log.txt`. Labels from F1's table agree with the custom team's object for every cell. The pairing reproduces R3's 26 units and 21 donors. My re-implementation of F5's estimator reproduces its table exactly. Synthetic tests with planted answers pass, including that gene choice cannot see the sorted side.
- **After the first real run** I added three descriptive tables: the random-halves null, the "study difference" category, and the category shifts. No threshold was changed.
- **Corrected.** Earlier times in my log were estimates; the corrected file times are now in the log and the report.
- **Inferred, not tested.** That the extra RBFOX3 in sorted chandelier nuclei reflects selection on NeuN. That the low RBFOX3 in glia is ambient RNA. What GSE303823's mismatching labels contain.
- **Left out.** MetaNeighbor and a proportionality measure, F2's labels, a synaptic gene category, and figures (the report agent is making those).

Files are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/profiles/`, also on NEMO:
- `REPORT.md`
- `verdicts_by_subtype.tsv`
- `similarity_matrix.tsv`
- `rbfox3_by_subtype.tsv`
- `rbfox3_vs_capture.tsv`
- `rbfox3_vs_capture_by_subclass.tsv`
- `rbfox3_by_class.tsv`
- `rbfox3_sorted_vs_unsorted.tsv`
- `rbfox3_per_cell.tsv.gz` (NEMO only; README in both places)
</subagent>
