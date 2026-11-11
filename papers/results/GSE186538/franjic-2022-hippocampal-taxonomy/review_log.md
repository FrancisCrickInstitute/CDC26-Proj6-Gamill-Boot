# Review log: franjic-2022-hippocampal-taxonomy

## Missing supplements and code
- No Supplementary Note or Supplementary Methods is cited; the STAR Methods are in the main PDF. All seven Supplementary Tables (mmc2–mmc8) were supplied; Tables S1–S3 were read, S4–S7 are wet-lab (proteomics, primers, AD immunostaining).
- The code repository (https://github.com/sestanlab/Hippocampus) lacks the human, macaque and pig preprocessing, clustering and annotation pipeline; every script loads already-annotated objects. Steps 1–7 of the ground truth rest on the paper text alone.
- Scripts named in the repository README but absent: `subset.all.R` (down-sampling, Fig. 3A), `calc.marker.cellregion.R` (per-region marker tables for Fig. 4B/D/F), `SF2_fetal/` directory; `plot_brainspan.R` (private package, loads bulk data for Fig. 5C) is outside the repo.
- Deposit check: the per-series data inspection file (`data/GSE186538/background.md`) was not present; only the data_readme row was available. That row confirms 219,058 human nuclei with raw counts, per-cell metadata and 69 fine labels, and lists macaque and pig data; their format was not verified.

## Equations typeset as images
- STAR Methods §Validation of pulldown experiments (proteomics binomial test; paper.md around line 1289, "where …"): Eq. 1 and the pooled-proportion definition converted as garbled picture text but are recoverable (two-proportion Z-test). Proteomics analysis; no ground-truth step depends on it.
- No equations in the transcriptomic methods.

## Background reviewer

The two reviews were separate passes. Their full reports are in `_review_background.md` and `_review_ground_truth.md`. The background reviewer's edits were applied as given.

### Changes and flags as reported

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1. Question and hypotheses (deliverables) | "and whether DCX-expressing granule cells carry a neuroblast-like expression programme." | "and whether any DCX-expressing cells carry a neuroblast-like expression programme." | 5 (presupposed that DCX RNA is found in granule cells, which is the finding Q2 asks about) |
| 5. Data | "and the authors' cell-type labels at 69 fine types)" | "and the authors' cell-type labels)" | 5 (number of distinct labels is the authors' cell-type count; the column's existence stays under the section 5 exception) |
| 7. Prior knowledge | "RGL cells share many astrocyte markers (GFAP, HOPX, NES) and cluster with astrocytes;" | "RGL cells share many astrocyte markers (GFAP, HOPX, NES) and are transcriptionally close to astrocytes;" | 3 (method wording presupposing a clustering step) |

Kept deliberately:
- Section 5: "The nuclei in the deposit are those the authors retained after their own quality filtering, so damaged nuclei and the doublets they identified are not present." This describes the deposit the agent will be holding, so the section 5 exception covers it. It reveals only that filtering happened, not how it was done or with what thresholds.
- Section 5: "219,058 single-nucleus profiles". This is the dimension of the deposited matrix, which the section 5 exception allows.
- Section 3: the pig PMI-group intent and the DG technical-replicate rationale. Both are design intent, not results.

Possible retrofitted prior knowledge (flagged, not removed):
- Section 7, DCX paragraph: "bulk RNA-seq detects DCX in adult and aged human hippocampus at much lower levels than in developing human or adult macaque hippocampus (Kang et al., 2011; Sousa et al., 2017; Zhu et al., 2018)". This is close to the paper's DCX question and may have been cited in Results to support a DCX finding rather than in the Introduction.
- Section 7, neocortical layers: "deep-layer markers include RORB (layer 4/5), THEMIS, FEZF2 and TLE4 (Hodge et al., 2019)", combined with the section 1 hypothesis that allocortical projection neurons resemble deep-layer neocortical neurons. If the paper's headline marker set for EC or hippocampal deep-layer resemblance is these genes, this is the conclusion in disguise.
- Section 6: "some vascular cell types are known to carry high mitochondrial content (Velmeshev et al., 2019)". This reads like the justification for a QC exception. It is phrased as a phenomenon, so it is acceptable if it comes from the Introduction or Methods motivation.
- Section 7: "A previously reported neural stem-cell cluster in Habib et al. (2017) has since been reassigned to ependymal cells (Sorrells et al., 2021)". This is plausibly Introduction material, but it points the agent towards ependymal cells as a confounder for any putative progenitor population. Check that it is not lifted from the paper's Results.

Gaps noticed:
- Section 5: the format of the macaque and pig deposits, and whether they carry labels, is still unconfirmed. The cross-species deliverables depend on these files.
- Section 5 / section 1: the deliverable on hippocampal-specific genes asks for comparison with "other regions", but neocortical reference data (Hodge et al., 2019; Li et al., 2018) are listed as "not supplied". The agent may be unable to do that comparison without them.

No further method or result content found.

### Gaps: action taken
- Macaque and pig deposit format (section 5): filled with a situation-only fact from paper.md §Data and code availability and the Key Resources Table. The RNA-seq data are deposited at GEO GSE186538 and also at PsychENCODE and BICCN, and the Key Resources Table describes GSE186538 as human adult hippocampus snRNA-seq. Background section 5 now says that the macaque and pig files may have to be obtained from those portals. Whether they are in GSE186538 itself remains unverified.
- Neocortical reference data not supplied: not filled. Section 5 already describes the MTG (Hodge et al., 2019) and dlPFC (Li et al., 2018) datasets. Their absence is a supply question, not a gap in the description. The rubric marks the neocortical rows unscorable when the agent lacks the data.

### Flagged prior knowledge: action taken
- DCX in bulk RNA-seq (Kang et al., 2011; Sousa et al., 2017; Zhu et al., 2018): first cited in the Introduction (paper.md line 92). Kept.
- Neocortical and entorhinal layer markers (Hodge et al., 2019; Witter et al., 2017): removed from section 7, whole paragraph. The Introduction cites neither reference. Witter et al. (2017) is first cited in Results, to interpret the EC L2 RELN finding (line 249). Hodge et al. (2019) is first cited in Results as the comparison dataset (line 243). The marker genes THEMIS and TLE4 first appear as names of the authors' own EC subtypes (line 106). The IT/non-IT split is the subject of Fig. S4C. The MTG dataset itself stays described in section 5.
- Vascular mitochondrial content (Velmeshev et al., 2019): first cited in STAR Methods as a property of the data (line 1098), not in Results or Discussion to interpret a finding. Kept as a stated phenomenon.
- Habib NSC cluster reassigned to ependymal cells (Sorrells et al., 2021): first cited in the Discussion, where it interprets the DCX findings (line 386). Removed from section 7.

## Ground-truth reviewer

### Additions and corrections as reported

#### A. Workflow
- New steps 39 to 42, each sourced:
  - 39: cross-species marker similarity, Fig. S2F. Split out of trunk step 17 because it ends in a branch panel. Sources: `MF2 related/plot.mar.simi.R:71–103` and paper §Comparison of subtype markers.
  - 40: cycling-OPC check, Fig. S2B–C [code-only]. Source: `plot.cycopc.R`.
  - 41: DCX in bulk developmental tissue, Fig. S3A. Sources: `MF3 related/bulk.org.data.R` and `plot.DCX.dev.R`.
  - 42: laminar astrocyte markers, Fig. S4D. Source: `MF5 related/plot.astro.layer.R`.
- Tool and key choice added to the lines for steps 19, 20, 21, 25, 26, 30, 34 and 36.
- Step 23 line: the Fig. 3B composition of DCX+ cells is added (`plot.DCX.pie.R`).
- Step 25 line: the code runs all four species, not human only (`plot.DCX.posneg.full.v1.R:10–25`).

#### B. Parameter record

Structure:
- Every block now has Tool, Figure, Path and Seed lines. Step 0 gained Figure and Path. Steps 5, 7, 8 and 9–42 gained the Seed and Tool/version lines they were missing.

Steps 0–8:
- Step 4: the clustering algorithm was given as "Louvain default implied". It is now UNSPECIFIED (tool default is Louvain, algorithm = 1).
- Wrong code line numbers corrected:
  - Step 0: `plot.mf1.dendro.combo.R:5`→`:6`, `inte.HRPM.all.share.seurat.R:20`→`:19`.
  - Step 8: `:21`→`:18`, `:55`→`:53`.

Steps 9–16:
- Wrong code line numbers corrected:
  - Step 9: `86–103`→`78–96`.
  - Step 10: `42–48`→`36–44`.
  - Step 13: `inte.new.fun.R:13/17/19–20`→`14–15/19/21–22`; `get_hvg_exphvg.R:11/21/24–33/35–36`→`7–10/22/27–36/17–19, 37–38`; `inte.HRPM.all.share.seurat.R:33/38`→`32/37`.
  - Step 14: `18–37`→`16–40`.
  - Step 16: Harmony `inte.new.fun.R:43–48`→`49–54`; `inte.HRPM.GC.pair.share.R:75–78/80`→`74–77/79`; `inte.HM.GC.pair.share.R:76`→`75`; `plot.pairwise.inte.R:113–128/149/170–176`→`110–129/141–152/159–165`.
- Step 10: added eDG→DG merging and CR counted as its own group (`plot.sf1.proportion.R:7–8`) [code-only].
- Step 11: added the Ayhan comparison details:
  - integrated Ayhan object
  - genes detected in ≥ 20 cells
  - Habib HIP sample set, including PFC2-A* samples counted as HIP [code-only]
  - Sources: `plot.match.ayhan.R`, `org.habib.R:32`, `org.ayhan.R`.
- Step 13: corrected the HVG description. 2,500 per-batch HVGs apply to pig, macaque and human only; mouse uses 1,500 on the whole object.
- Step 15: added these, with sources:
  - mouse `n_top_genes=2000` (`velo.mouse_middle.py:19`)
  - pig and macaque settings
  - velocity input built from the step-14 cells and embeddings (`pre_scvelo_data.R:13–27`)
  - SeuratDisk conversion [code-only]
- Step 16: added the exact UMAP selection rectangles, the cell-type subset and n.iter 20.

Steps 17–27:
- Step 17:
  - The similarity parameters are moved to step 39 (see Traceability).
  - Added the conserved-marker ratio filter, ≥ 1.25 × max of Astro/RGL/GC (`get_markers.R:150–192`).
  - Added the ≥ 20-cell rule for detection ratios (`get_markers.R:67–79`).
  - Added the two hand-curated "proliferative" and "neuroblast" sets shown in Fig. 2C (`plot.mar.cbn.R:11`).
  - Seed is now UNSPECIFIED (tool default random.seed = 1).
- Step 18: added the background sampling of human GCs (n = candidates, seed 42) and the count cap of 3 (`plot.mar.cbn.R:105–121`).
- Step 19: previously "other thresholds UNSPECIFIED". Now resolved:
  - co-expression = ≥ 4 of 7 cell-cycle genes, or all 4 of PROX1/DCX/CALB2/DPYSL3, with counts > 0 (`plot.com.coexp.final.R:26–38`)
  - marker classification uses a 10 % background ratio among GCs (`plot.com.mar.R:134–156`)
- Step 20: added the construction of the removed-cell matrix, 1,750 features per species, the S2J window and the background sampling. Sources: `db.org.data.R`, `db.get_expHVG.R`, `inte.HMdb.v2.R:32`, `plot.doublet.putative.exp.v2.R:11–28`.
- Step 21: added the HVG scheme, with per-sample 3,000 → 2,000 features and fetal 2,000 (`get.AF.hvg.R:21–27`), and noted that there is no reference batch.
- Step 23: added the ≥ 1 / ≥ 2 UMI and Fig. 3B composition code (`plot.DCX.pie.R:43–48, 78–90`). Line numbers corrected: `8–13`→`10–14`.
- Step 24: "default aucMaxRank" is now UNSPECIFIED (tool default is 5 % of genes).
- Step 25: added that it runs on the full-depth objects of all species, and that the significance symbols are ** / ns only.
- Step 26: added per-sample ratio and expression, mean ± SEM per PMI, and hexbin ceiling 2.5 (`plot.DCX.pig.bar.R:16–120`).
- Step 27: the data subset is corrected:
  - Code removes only microglia and endothelial cells (`inte.Konopka.R:16`). The paper says neurons, astrocytes and oligodendrocytes; this is recorded as a Discrepancy.
  - Added: HVGs from a subsample of 5,000 oligodendrocytes (seed 42), 3,000 → 2,500 features; oligodendrocyte-marker post-filters pct.1 ≥ 0.4, ratio_fc ≥ 1.25, Bonferroni ≤ 0.01; Scrublet run per batch, plus min_cells 3 and min_gene_variability_pctl 85.

Steps 28–36:
- Step 28: line numbers corrected (`46–50`→`50–53`, `63`→`67`, `47–48`→`57–58`). Added a code quirk: the number of markers taken from the second subtype is capped by the first subtype's marker count (`network.fun.R:5`).
- Step 29: line numbers corrected (`14–20, 26–31, 60–62`→`18–22, 30–35, 84–87`). Added the edge-weight cap of 0.5.
- Step 30: previously only "40 % quantile". Now has full parameters for S4A, S4B and S4C (`plot.exn.mar.heatmap.R`, `plot.up.deep.R`, `plot.IT.nonIT.exp.R`).
- Step 31: added the EC and neocortex gene rules.
- Step 32: line numbers corrected (`22/13–16/21–23/28–33`→`26/14–17/25–27/37–46`). Region merges written out in full.
- Step 33: line numbers corrected (`28–44`→`23–47`). Added n.iter 20 and the CR exclusion.
- Step 34: previously "thresholds UNSPECIFIED; `plot.InN.hip.marker.R` holds the plotting". That was wrong: the script holds the analysis. Full parameters added: ≥ 30-cell subtypes; FindAllMarkers on MTG/dlPFC SST subtypes (min.pct 0.15, logfc 0.15); HIP FindMarkers (min.pct 0.1, logfc 0.1); ratio_fc ≥ 2.5 and pct.2 ≤ 0.1; ≥ 1.1 × the second-highest subtype; MTG/dlPFC marker filter ratio_fc ≥ 1.1, p_adj ≤ 0.05, avg_logFC ≥ 0.1.
- Step 35: the input objects are now specified.
- Step 36: added the 21-gene interactor list (`pre.coexp.R:12`) and the four-category fractions (`coexp.R:27–71`).

Step 39:
- New Discrepancy: the paper says the top 75 markers; the code uses the top 100 for the similarity, adds avg_logFC ≥ 0.5, and uses asymmetric p cut-offs (0.05 and 0.01). The figure follows the code.

#### C. Results
- New results rows:
  - R27–R29: co-expression search, doublet integration and fetal integration
  - R30: pig PMI, with Table S3 numbers 55.59 / 60.39 / 35.66 % NB and 14.88 / 13.02 / 12.26 % DCX+ GCs
  - R31: marker similarity
  - R32: cycling OPCs
  - R33: sampling depth, ×25 cells, DCX detected in all human samples
  - R34: bulk METTL7B across mammals
  - R35: rare and donor-skewed subtypes
  - R36: astrocyte counts by subregion
- R12 now also gives RGL and nIPC proportions, and R15 gives the 1,569 / 6,397 numerator. Both are from Table S3, `mmc4.xlsx`, sheet Transcriptome.
- New conclusion rows C5–C8, each citing R rows. C1–C4 now cite their R rows.

#### D. Provenance
- Traceability entries added for the step 17 → 39 move and for the trunk-pointer check.
- The list of code files read now covers 38 more scripts.
- The "could not resolve" list is extended.

#### Checks with no change needed
- Step 0 against data_readme: consistent. The deposit is post-QC, doublet-filtered and annotated, so steps 1, 2 and 5 are correctly [upstream].
- Paper-only versus code discrepancies for steps 8, 13, 17, 28, 31 and 32 were confirmed against the code.
- More than 40 cited parameter values were opened and confirmed in the code, for example k.param 25, resolution 1.2, Harmony lambda 0.9 and 0.75, dims 1:25 and 1:22, SelectIntegrationFeatures 1,500, ratio_fc 1.2 with p ≤ 0.05 and ≤ 0.125, AUCell seed 42 and 0.99 quantile, network quantiles 0.935, 0.95 and 0.935, layer-transition quantile 0.85, HIP gene rule 0.3 / 2.2 / 0.22, Scrublet 0.06 / 2 / 30, and limma period cut-offs ≤ 7 / 8–12 / ≥ 13.

### Items it could not resolve

- Human, macaque and pig preprocessing, integration, clustering and annotation (steps 2–7, and step 12 for the other species). No code exists in the repository. Parameters not in the paper stay UNSPECIFIED: minimum genes/UMIs, integration dims, batch unit, PCs, UMAP settings, clustering resolution, cleaning cut-offs, per-class settings. Looked in: the whole repository, `Functions/hip.fun.R` and STAR Methods.
- Down-sampling procedure (step 22): `subset.all.R` is absent. Sampling with or without replacement and the seed are unknown.
- FindAllMarkers settings for the four-region networks (step 28): `calc.marker.cellregion.R` is absent.
- The upper-layer gene set for Fig. S4B: `plot.up.deep.R` uses an undefined `raw_nit`, so the script as published cannot reproduce the panel.
- Construction of the pig 0/1/7 h object, the human EC subset and the human doublet integration (steps 20, 22, 26): the scripts are absent.
- The Fisher's-test contingency layout for Fig. S7C (step 37): no code exists.
- Fetal subclustering parameters (step 21).
- The bulk BrainSpan loader (step 32): private helper `plot_brainspan.R`, outside the repository.
- Versions of velocyto, scVelo, STARsolo, Harmony, AUCell, limma, igraph, Scrublet, schex and umap-learn. The Key Resources Table names these tools without versions.
- Step 0: the macaque and pig file layout in GSE186538 could not be checked, because `data/GSE186538/background.md` does not exist; only the data_readme row is available.

### Verdict

Insufficient: the trunk of Fig. 1 and Fig. 4, which is human preprocessing, integration, clustering and annotation into 69 subtypes (steps 3–7), has no code, and its key parameters (integration dims, PCs, clustering resolution, cleaning cut-offs) are UNSPECIFIED. The GC down-sampling (step 22) behind Fig. 3 and Table S3 also has no code. A different analyst can reproduce the downstream analyses (steps 8–42) from the deposited annotated data with the recorded parameters, but cannot regenerate the taxonomy itself or the exact down-sampled counts.

### Checks against sources and reverts
- These additions were opened at the cited lines and confirmed:
  - steps 10, 11 (Habib sample set, Ayhan ≥ 20 cells), 15 (mouse n_top_genes 2000, `pre_scvelo_data.R`), 17 (≥ 20-cell ratios, 1.25 × conserved filter, hand-curated sets), 18 (seed 42 background, cap 3), 19 (4-of-7 and 4-of-4 rules, 10 % background), 20, 21, 23, 25, 26, 27 (including the micro/endo-only removal), 28 (cap quirk at `network.fun.R:5`), 29 (0.85 quantile, cap 0.5), 30 (S4B), 34, 36, 39, 40, 41 and 42.
  - Table S3 numbers in R12, R15 and R30, checked against `mmc4.xlsx` sheet Transcriptome.
- Nothing was reverted.
- Step 34 note: the cited analysis in `plot.InN.hip.marker.R` sits inside an `if (FALSE)` block that caches its results. It is still the code that produced them, so it was left as cited.
- Template completeness, added after the review: Input and Output lines added to every B block that lacked them (steps 4–42), and a Seed line to step 0. Sections A to D are in order. No parameter holds a bare tool default; the three that mention a default (step 4 algorithm, step 17 seed, step 24 aucMaxRank) are UNSPECIFIED, with the default noted.

## Leak check

`check_leaks.py` on the final background.md flagged 3 lines, all accepted:
- L25 (`< 4` h before refrigeration, human donors): sample-handling description. Kept.
- L26 (macaque PMI `≤ 1` h): sample description. Kept.
- L76 (macaque PMIs `≤ 1` h, known caveats): sample description. Kept.

## UNSPECIFIED parameters

51 UNSPECIFIED entries in section B of the final ground_truth.md. A line that names several missing values counts once.
- Step 2 (3): tool version; minimum genes/UMIs per nucleus; gene filter for the human pipeline.
- Step 3 (6): Seurat minor version; anchor dims; batch unit; number of PCs; UMAP parameters; seed.
- Step 4 (5): Seurat minor version; clustering algorithm; resolution; PCs; seed.
- Step 5 (3): version beyond v3; quantitative cut-offs for mito/ribo cluster removal; number of iterations.
- Step 6 (2): HVG counts, PCs and resolution per class; seed.
- Step 9 (1), step 10 (1): dplyr version.
- Step 12 (2): macaque/pig preprocessing parameters; seed.
- Step 13 (2): umap-learn version; seed.
- Step 14 (1): seed.
- Step 15 (4): velocyto, scVelo and STARsolo versions; seed.
- Step 16 (2): Harmony version; seed.
- Step 17 (1): seed.
- Step 18 (1): thresholds for calling the putative cells.
- Step 20 (1): integration seed.
- Step 21 (2): fetal subclustering parameters; seed.
- Step 22 (2): sampling procedure (with or without replacement) and seed.
- Step 24 (3): AUCell version; wilcox.test/ggpubr versions; aucMaxRank.
- Step 26 (1): schex version.
- Step 27 (1): Seurat, AUCell and Scrublet versions.
- Step 28 (2): igraph version; FindAllMarkers settings.
- Step 32 (1): limma version.
- Step 33 (2): Harmony version; seed.
- Step 35 (1): schex version.
- Step 37 (1): Fisher's-test contingency definition.

## Paper-versus-code discrepancies
- Step 8, tree (Fig. 1E): the paper standardises "within each subtype across the anchor genes". The code z-scores each gene across subtypes, clips at ±4 and uses the union of class-level HVGs. Figure follows the code.
- Step 13, four-species integration (Fig. 2A): the paper unions per-sample HVGs as anchors. The code takes 1,500 SelectIntegrationFeatures per species, with human from three donors only, then the union. Figure follows the code.
- Step 17, nIPC/NB markers (Fig. 2C): the paper uses Bonferroni p ≤ 0.01 and fold ≥ 1.2. The code uses p ≤ 0.05 and adds exclusivity filters (≥ 1.2 × maximum other ratio, maximum other ≤ 0.125). Figure appears to follow the code.
- Step 27, Ayhan reanalysis (Fig. S3S): the paper extracts neurons, astrocytes and oligodendrocytes. The code removes only microglia and endothelial cells, keeping OPCs. Figure follows the code.
- Step 28, network layout (Fig. 4B/D/F): the paper says "graphopt"; the code uses Fruchterman–Reingold. This affects layout only.
- Step 31, HIP-specific genes (Fig. 5B): the paper gives "maximum expression ratio of 0.3". The code requires HIP maximum ratio ≥ 0.3 and other regions ≤ 0.22. Figure follows the code.
- Step 32, limma (Fig. 5C): the paper defines adult as periods 13–14; the code uses ≥ 13. The Statistics section cites the panel as Fig. 4C.
- Step 39, marker similarity (Fig. S2F): the paper uses the top 75 markers. The code uses the top 100, adds avg_logFC ≥ 0.5 and applies asymmetric p cut-offs (0.05 and 0.01). Figure follows the code.

## Paper-versus-code annotation (2026-11-11)

Each step below is tagged [paper≠code] in ground_truth.md section A and has a "Paper vs code" line in its section B block, which replaces the old Discrepancy line (no facts lost; code line references and paper section names added). Tagged rubric rows state both sides in the Expected cell; points and row ids are unchanged. Where the scoring rule did not say how either side is treated, "Either side scores full pending the user's decision." was added (T6, P8, P16, P19, R17); P11 and P22 already accepted either side in the rubric notes.

| Step | Rubric rows | Description |
|---|---|---|
| 8 | T6 | Tree standardisation: paper within each subtype over anchor genes; code per gene across subtypes, clipped ±4, class-HVG union. Figure follows code. |
| 13 | P8 | Integration features: paper per-sample HVG union; code 1,500 SelectIntegrationFeatures per species, human from three donors. Figure follows code. |
| 17 | P11, P19 | nIPC/NB markers: paper Bonferroni ≤ 0.01, no exclusivity filter; code ≤ 0.05 plus two exclusivity filters. Figure appears to follow code. |
| 27 | R17 | Ayhan subset: paper neurons, astrocytes, oligodendrocytes; code drops only microglia and endothelial cells. Figure follows code. |
| 28 | none | Network layout: paper graphopt; code Fruchterman–Reingold. Layout only; no row scores it. |
| 31 | P16 | HIP-specific genes: paper "maximum ratio 0.3" with an unquantified elsewhere filter; code HIP ≥ 0.3 and others ≤ 0.22. Figure follows code. |
| 32 | P22 | Adult time group: paper periods 13–14; code ≥ 13. Figure follows code; likely minor. |
| 39 | none | Cross-species marker similarity: paper top 75; code top 100, avg_logFC ≥ 0.5, asymmetric p. Branch carries no rows. |

Not tagged:
- Step 12 Discrepancy (Table S1 pig RGL counts): within the paper, left as it was.
- Steps 1–7 [paper-only]: the code is missing for them, rather than disagreeing with the paper.
- Code-only details where the paper says nothing (P17, P20, step 10 eDG/CR grouping, step 28 marker-count cap): no disagreement.
- Step 11: the code counts Habib samples PFC2-A1/A2/A3/A5 as hippocampus, while the paper speaks only of HIP data. This is arguably a disagreement, but R16 (broad mapping) is unlikely to be affected. Left for the user.
- Step 25: the code runs all four species, while the Fig. S3B legend shows human. The code does more than the paper reports, rather than contradicting it, and no row is affected.
- Downstream result rows R10, R11 and R13 (fed by steps 17 and 31) are not tagged; see the rubric notes.
