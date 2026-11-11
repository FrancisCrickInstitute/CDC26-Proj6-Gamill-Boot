# Review log: febbraro-2023-cerebral-organoids

Authored by one agent (skill steps 2 to 6), then reviewed by two independent reviewer agents with fresh contexts (step 7); this log was finalised on 2026-11-11 after checking the reviewers' reports (`_review_background.md`, `_review_ground_truth.md`).

## Missing supplements

1. **Supplementary Figure 1 (image).** The Results cite "Figure 6A; Supplementary Figure S1" for the 16 clusters. `Table 2.DOCX` holds only the legend ("Heatmap showing the top ten most unique identifiers per cluster in the combined day 21 and day 100 single-cell RNAseq data set. Genes were identified using the Seurat function 'FindAllMarkers' and visualized using the Seurat function 'DoHeatmap'"); the file has no embedded image. The marker genes per cluster are therefore unknown, and they are the only place the paper could show what each cluster label rests on. This is the main gap: ground-truth step 9 has no marker list, and rubric row R17 can only be marked present-absent.
2. **No Supplementary Methods or Supplementary Note exists** for this paper, and the text points to none. The computational methods are one paragraph of the main Methods ("Single-cell RNA sequencing") plus Table 1. The large number of UNSPECIFIED entries below comes from that brevity and from the absence of code, not from an unsupplied document.
3. Supplementary Tables 1 to 3 (`Table 1.docx`: TaqMan probes, primary antibodies, secondary antibodies) were supplied and read. They are wet-lab only and carry no analysis parameter.
4. **Deposit description.** `data_readme.md` gives GSE233567 one overview row ("Wild-type cerebral organoid, day 100, 1 sample", Tier 5) and nothing on file format, matrix dimensions, raw or normalised counts, per-cell metadata or labels; the per-dataset note it points to (`data/GSE233567/background.md`) was not among the files supplied. Background section 5, ground-truth step 0 and the rubric's starting-layer note therefore say that the layer must be established from the files, and background section 5 carries a conditional instruction not to use any authors' labels found in the deposit. If the per-dataset note is available, section 5 and step 0 should be tightened from it.

## Equations not converted

None. The paper and supplement contain no equations.

## Code

The paper links no code repository or archive (`find_links.py` found only the two GEO series, a BioSample, and vendor, service-provider and database URLs). Nothing was cloned; see `code/SOURCES.md`. The ground truth is derived from the paper text, Table 1, Fig. 6 and the Supplementary Fig. 1 legend alone, and every parameter the text leaves out is UNSPECIFIED rather than filled from a tool default.

## Conversion patches to paper.md

- Table 1 was re-typed by hand from PDF page 4 (the conversion had split the header cells). The header of the fourth column reads "QC filter: Mitochondrial genes <20% genes/cell >700" and the fifth "GC filter: Doublet removal" in the PDF.
- The Methods subsection "Organoid protein isolation and detection" had been placed under "Results" by the two-column conversion; it was moved back in front of "Immunohistochemical analyses" to match the PDF.
- The Fig. 6A cluster key was re-typed by hand from PDF page 8 (the OCR picture text merged clusters 11 and 12), with a note of which clusters appear on the x-axes of panels B and C.
- The reference list remains interleaved across columns; it was not repaired because no parameter depends on it.

## Background reviewer

The reviewer read only `background.md` and `boundary.md` and edited `background.md` in place. Its edits stand as given; nothing it removed was restored.

Changes it made:

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1. Question and hypotheses (deliverable 3) | "A statement of which receptors are broadly expressed across cell types, which are confined to particular cell types, and which are scarce or absent in the mature organoid." | "A statement, for each receptor, of how broad or how restricted its expression is across cell types in the mature organoid." | 5 (the three-way split, in particular "scarce or absent", prefigures the shape of the finding) |
| 5. Data | "If any file in the deposit carries per-cell group assignments, cell-type names or reduced-dimension coordinates, those are the authors' output: do not use them, and work from the counts." | "If any file in the deposit carries per-cell annotations beyond the counts themselves, those are the authors' output: do not use them, and work from the counts." | 3 (named the products of specific analysis steps) |
| 7. Prior knowledge (marker table lead-in) | "Lineage and cell-type marker genes, as the authors use them:" | "Lineage and cell-type marker genes:" | 3 (implied the authors' annotation procedure; the table itself is unchanged) |

Gaps and items it listed for the main session (as reported):

- Section 5 does not describe the deposit: it says the collection's inspection note records no file format, matrix dimensions, raw-versus-processed status or per-cell metadata for GSE233567. The agent is told to establish this from the files. I could not fill this (no facts added); someone who has the deposit should state format, dimensions and metadata columns.
- Deliverables 4 and 5 (section 1) and the "per organoid age" reporting convention (section 8) depend on GSE240153, which the file says the agent is not given. If the rubric marks day-21 versus day-100 items, the agent cannot earn them from this file as written.
- No reference genome build or annotation release is stated; if the deposit states one, it belongs in section 5.
- Section 4 keeps "primary data processing was done by a commercial NGS service provider". It names no tool or parameter, so I left it, but it does tell the agent that processing happened upstream of the deposit.
- Possible retrofitted prior knowledge (flagged, not removed; I cannot check the citations):
  - Section 7 marker table. Its identity rows (deep-layer cortical neurons with BCL11B/TBR1, glutamatergic neurons with SLC17A6, intermediate progenitors with EOMES, astrocytes, oligodendrocyte lineage, proliferating cells) may mirror the populations the authors reported rather than a neutral field-level marker list. Check that these come from the paper's wet-lab marker panel or Introduction and not from the single-cell annotation in Results.
  - Section 7 reference resources. The gloss on Eze et al. 2021 ("neuroepithelial cells and early radial glia") and on Fleck et al. 2021 ("brain-region identity of organoid cells against reference atlases") is specific enough to be a citation first made in Results to interpret a population or to justify an annotation approach. If so, reduce each to the bare existence of the resource.
  - Section 7 "SORL1 is expressed in human microglia (Nott et al. 2019), with relatively little expression in mouse microglia", paired with section 6 "organoids ... inherently lack microglia". The file attributes this to the Introduction; if it is first cited in the Discussion to explain a SORL1 result, it should go.
  - Section 7 "SORCS2 in cortical neurons and astrocytes (Malik et al. 2020)": a receptor-to-cell-type statement of the same shape as the paper's headline deliverable; confirm it is an Introduction citation.

No further method or result content found.

What was done about the gaps:

- Deposit description (section 5): not filled. `paper.md` says only that the single-cell data are in GEO under GSE240153 (day 21) and GSE233567 (day 100); it gives no file format, dimensions or metadata, and the per-dataset note that `data_readme.md` links (`data/GSE233567/background.md`) is not on disk. Section 5 already names the series, says it is one day-100 sample, tells the agent to establish the layer from the files and not to use any authors' per-cell annotations. This does not stop the agent attempting deliverables 1 to 3. It remains open for the user (see Missing supplements, item 4).
- Deliverables 4 and 5 and the "per organoid age" convention: not a gap in section 5, which describes GSE240153 and says it is not supplied and that deliverables 4 and 5 need it. No change to the background. The rubric notes list which rows need GSE240153 and mark them unscorable, not failed, for an agent holding only GSE233567.
- Reference genome build: not added. The paper names GRCh38 only inside the sentence describing the authors' quantification software, which is a method statement, and no deposit description is available to state it as a property of the files.
- "Primary data processing was done by a commercial NGS service provider" (section 4): left as the reviewer left it.

No fact was added to `background.md` at this stage.

Flagged possible retrofitted prior knowledge, checked against where `paper.md` first cites each item:

| Item | Where paper.md first has it | Decision |
|---|---|---|
| Section 7 marker table | The genes are the authors' wet-lab panel: TaqMan probes and antibodies in Supplementary Tables 1 and 2 (`supplement.md`), described in the first Results subsection on qRT-PCR and immunostaining of lineage markers (Figs 2, 3), before and apart from the single-cell experiment. None is cited to interpret a single-cell finding, and the table does not mirror the single-cell annotation (it has oligodendrocyte lineage and synapses, which are not among the reported populations, and lacks Cajal-Retzius neurons, choroid plexus and radial glia, which are). | Kept |
| Eze et al. 2021 and Fleck et al. 2021, with their glosses | Cited once, in Methods §Single-cell RNA sequencing, as the published data the manual annotation was based on; not in the Introduction, Results or Discussion. The existence of a reference is background by `boundary.md` (the Tabula Muris case); the glosses were taken from the article titles, and one of them names a population the authors report (radial glia) while the other describes an annotation approach. | References kept; glosses reduced. "atlas of early human brain development, neuroepithelial cells and early radial glia" became "early human brain development"; "brain-region identity of organoid cells against reference atlases" became "cerebral organoids" |
| SORL1 in human microglia (Nott et al. 2019), little in mouse microglia (Gosselin et al. 2017; Hansen et al. 2018) | Introduction, second paragraph, as an example of human-rodent differences. The Discussion cites Gosselin and Hansen again, but the first citation is in the Introduction. | Kept |
| "Organoids inherently lack microglia" (section 6) | Stated in Results as a property of the model, not as a finding of the analysis. It was paired with the item above by the reviewer but is not itself a citation. | Kept as a known property of the system. It does make rubric row R8 (weight 1) easy to earn; see Notes |
| SORCS2 in cortical neurons and astrocytes (Malik et al. 2020) | Introduction, second paragraph. A later Results sentence cites the same paper for a different point (astrocytic induction under stress), which is not in the background. | Kept |

## Ground-truth reviewer

The reviewer read `ground_truth.md`, `paper.md`, `supplement.md` and `code/` (which holds only `SOURCES.md`) and edited `ground_truth.md` in place. Each addition was checked against the source it cites; all five are supported and none was reverted.

Additions and corrections it made:

| # | Where | Change | Source it cites | Check |
|---|---|---|---|---|
| 1 | B, step 0, Object | Within-paper wording difference on the cell target recorded: prose "a droplet emulsion targeting 8,000 cells"; Table 1 "Cells loaded" 8,000 and "Aim for recovery" 5,000; Table 1 followed | paper §Single-cell RNA sequencing; Table 1 | Confirmed: both wordings are in `paper.md` |
| 2 | B, step 0, Evidence | The per-dataset note linked from `data_readme.md` is absent from `/home/claude/cdc`, and GEO could not be fetched at review, so the deposit layer stays open | `data_readme.md`; file search | Confirmed: `data_readme.md` links `data/GSE233567/background.md` and there is no `data/` directory. The failed GEO request was not repeated |
| 3 | B, step 6, "PCA before UMAP" | Was an inferred value with no source; now UNSPECIFIED with the inference in brackets | paper §Single-cell RNA sequencing (silent on PCA) | Confirmed: the Methods name rPCA integration and UMAP and nothing else |
| 4 | B, step 10, new parameter "replication" | One pooled library per time point (nine organoids at day 21, five at day 100); the "minimum of 3 independent organoid differentiations" statement is not shown to apply to the single-cell libraries | paper §Single-cell sample preparation; §Statistical analysis | Confirmed: both passages read as recorded |
| 5 | D, Supplementary files read | `Table 2.DOCX` has no embedded image and is stored under `papers_and_sup/GSE240153/`, not the GSE233567 folder named in `supp_files_index.md` | file inspection | Location confirmed (the only copy found is under `papers_and_sup/GSE240153/`); `supplement.md` holds the legend only. The archive listing was not re-opened |

It checked and left unchanged: coverage of the Methods paragraph, the Fig. 6 legend and the Supplementary Fig. 1 legend by section A; block structure; 20 values against the paper (versions, the two QC cut-offs, Table 1 counts and derived percentages, sequencing depth, pooling, viability, the four annotation references, the Fig. 6A cluster key and the Fig. 6B,C axes); absence of tool defaults; the within-paper discrepancies; the results rows; and the trunk and branch attributions.

Structure of the final file, checked here: sections A to D are present in template order; steps 0 to 10 in A each have a block in B; step 0 follows the template's input block and steps 1 to 10 each carry Tool, Figure, Path, Input, Output, Parameters and Seed lines; no parameter holds a bare tool default (every value has a paper source or is UNSPECIFIED).

Items it could not resolve (as reported):

1. The layer of the GEO deposit for GSE233567 (raw reads, Cell Ranger matrix filtered or unfiltered, processed object, labels). Looked in `data_readme.md` (one overview row, no format), the per-dataset note it links (not on disk) and GEO itself (request blocked, HTTP 403). Step 0 cannot state the agent's starting layer.
2. The image of Supplementary Fig. 1. `Table 2.DOCX` contains the legend only, so step 9 has no marker list.
3. Every numerical setting of the computational workflow beyond the two QC cut-offs: Cell Ranger options, DoubletFinder settings, normalisation method, integration features and dimensions, number of PCs, UMAP settings, clustering resolution, marker-test settings, seeds.
4. Order of normalisation relative to doublet removal and integration.
5. Which steps the service provider Omiics ran and which the authors ran.
6. The basis of "significantly reduced" for SORCS1 at day 100: no test, effect size or p-value, and one library per time point.
7. Per-cluster cell counts or proportions at each time point: not given; R6 and R7 are descriptive and the figure-read statements approximate.
8. Day-21 data (GSE240153) are a separate series; an agent holding only GSE233567 cannot attempt integration or any day-21 result.

Verdict: **Insufficient.** In the reviewer's words: the paper gives no clustering resolution, number of PCs, normalisation method, integration settings or DoubletFinder settings, has no code and no marker list (Supplementary Fig. 1 image not supplied), so the 16-cluster partition and its labels cannot be regenerated exactly, and the starting layer of the GSE233567 deposit is unrecorded. The file is complete as a record of what the sources state and is sufficient to mark an attempt at the decision level (tools, order, the two QC cut-offs, Table 1 cell counts, cluster identities, receptor patterns R9 to R12), but not to repeat the analysis parameter for parameter.

Changes reverted: none.

Rubric sync after review: one row added, P6 (replication behind the day-21-versus-day-100 comparison; weight 2; source step 10; needs GSE240153), from the reviewer's addition 4. No existing row changed its id, expected value or source; additions 1, 2, 3 and 5 change no checkable item. Final rubric: 9 tool rows (T1 to T9), 6 parameter rows (P1 to P6), 17 result rows (R1 to R17), 5 conclusion rows (C1 to C5); 37 in all. The Notes block is kept, with P6 added to the list of rows that need GSE240153.

## Leak check

`check_leaks.py` was run on `background.md` after the background reviewer's edits and again after the two glosses in section 7 were reduced. Both runs: 0 lines flagged. There is therefore no flagged line to decide on, and none is carried as accepted.

Lines the script does not flag but that were read for the same purpose and kept: "primary data processing was done by a commercial NGS service provider" (section 4; names no tool or parameter); the 10x kit, chip and NovaSeq names and the loading, viability and read-depth numbers (sections 4 and 6; wet-lab and instrument facts).

## UNSPECIFIED parameters

49 entries in `ground_truth.md` section B (49 lines; the step 0 Evidence line holds two items, so 50 items), by step. The whole file has 54 lines containing the word, counting sections A and D.

- Step 0 (input), 3 items on 2 lines: what loads the data (no code); which steps the service provider Omiics ran and which the authors ran; the format and layer of the GEO deposit for GSE233567.
- Step 1 (Cell Ranger 3.1.0), 7: pipeline and any aggregation; expected or forced cell number; whether intronic reads were counted; chemistry setting; cell-calling method; reference package release and annotation version; seed.
- Step 2 (quality filter), 5: R version; maximum genes per cell; UMI-count limits; gene-level filter; pattern defining mitochondrial genes. The minimum genes per cell (> 700) is specified only by a Table 1 column header.
- Step 3 (DoubletFinder 2.0.3), 7: expected doublet rate (the removed fraction is 2.0 % in both libraries, derived from Table 1); pN; pK and how it was chosen; number of PCs; homotypic adjustment; pre-processing before detection; seed.
- Step 4 (normalisation), 5: method (log-normalisation or SCTransform); scale factor; variable-feature method and number; scaling and regressed variables; position relative to integration.
- Step 5 (rPCA integration), 5: number of integration features; dimensions; anchor settings; normalisation method declared; seed. The integration units (the two time-point libraries) are inferred, not stated.
- Step 6 (PCA and UMAP), 4: whether PCA preceded UMAP (implied by the rPCA workflow, not stated; changed to UNSPECIFIED by the reviewer); number of PCs; n.neighbors, min.dist and metric; seed.
- Step 7 (clustering), 4: resolution; algorithm; neighbour-graph dimensions and k; seed.
- Step 8 (markers, branch), 5: test; only.pos, min.pct and logfc.threshold; assay and slot; ranking criterion for the top ten; multiple-testing cut-off.
- Step 9 (annotation), 2: marker genes used for each label; criteria for "undefined".
- Step 10 (receptor expression), 3: plotting function; assay and slot plotted; threshold for calling a gene expressed. No statistical test is described, although the Results use the word "significantly" for the fall in SORCS1.

## Paper-versus-code discrepancies

There is no code, so there are no paper-versus-code discrepancies. Inconsistencies within the paper that a marker should know about:

1. **Quality filter.** The Methods prose gives one criterion (cells with more than 20 % mitochondrial reads removed). The Table 1 header gives two ("Mitochondrial genes <20% genes/cell >700"). The cell counts in Table 1 (5,200 to 4,858; 2,339 to 1,591) are the only reported outcome and belong to the Table 1 version, so the ground truth and rubric (P1, P2) follow Table 1.
2. **Cluster 4 and cluster 5 labels.** The Fig. 6A key has 4 = "subcortical neuronal progenitors" and 5 = "undefined neuronal progenitors"; the Results sentence reads "neuronal and subcortical neuronal progenitors (clusters 4 and 5)", which reverses them. The figure key is followed.
3. **Cluster 12 label.** "Cortical and retinal neurons" in the Fig. 6A key and in two Results sentences; "mature cortical neuron cluster 12" in a third. The figure key is followed; the rubric accepts either.
4. **"Significantly reduced" without a test.** The Results state that SORCS1 transcripts were significantly reduced at day 100; no test, effect size or p-value is given for any single-cell comparison, and the paper's Statistical analysis section describes only the qRT-PCR statistics. The ground truth records the comparison as descriptive.
5. **"Single-cell reference annotation was carried out by the NGS service provider Omiics"** sits beside "Annotation of clusters was assigned manually". The ground truth records annotation as manual and the division of labour as UNSPECIFIED.
6. **Abstract versus single-cell data for SORL1.** The Abstract's "SORL1 expression is abundant in stem cells" rests on qRT-PCR of embryoid bodies; the single-cell data cover days 21 and 100 only and show SORL1 as generally low. Conclusion C3 is split accordingly.
7. **Table 1 header "GC filter: Doublet removal"** is presumably a misprint for "QC filter".
8. **Cell target.** The Methods prose says "a droplet emulsion targeting 8,000 cells"; Table 1 gives 8,000 as cells loaded and 5,000 as the aim for recovery. Table 1 is followed (added by the ground-truth reviewer).

## Notes for the user

- Scope under GSE233567: the agent holds the day-100 library only. The authors' analysis clustered day 21 (GSE240153) and day 100 together after integration, so the 16-cluster result, all day-21 results and all between-age comparisons are out of reach for that agent. The rubric notes list the rows that remain attemptable.
- Background section 3 mentions that day 21 was chosen from the authors' qRT-PCR time course, without giving the direction of any qRT-PCR result. Background section 7 lists the lineage markers the authors used in their qRT-PCR and immunostaining panels as prior knowledge, without the timing at which each appeared in their cultures.
- Step 8 (marker detection) is classed as a branch ending in Supplementary Fig. 1 because the paper does not say the markers fed the manual annotation. If a reviewer reads the Methods order differently, it would become a trunk step feeding step 9; its parameters are all UNSPECIFIED either way.
- A pre-check with `check_leaks.py` on the draft background, before review, flagged three wet-lab phrases (Matrigel "embedding", and "after filtering" twice, both about a 40 µm cell strainer). They were reworded then; the formal check after review is under 'Leak check' above.
- Background section 6 states that these organoids inherently lack microglia. The paper presents this as a property of the model, so it was kept, but it hands the agent rubric row R8 (weight 1). Drop R8 or the sentence if that matters.
- Decisions for the user: (1) supply the deposit description for GSE233567 (format, dimensions, raw or filtered, any per-cell labels) so that background section 5, ground-truth step 0 and the rubric's starting-layer note can be made definite; (2) decide whether this benchmark is to be run with GSE233567 alone, in which case only the rows listed in the rubric notes are scorable, or with GSE240153 as well; (3) supply the Supplementary Fig. 1 image if the marker genes behind the cluster labels are wanted.
