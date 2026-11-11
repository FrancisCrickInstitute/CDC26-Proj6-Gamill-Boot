# Rubric: Spatial transcriptomics of the middle temporal gyrus in early Alzheimer's disease

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Spot-level quantification from raw reads | Space Ranger count, GRCh38 2020-A | Any Visium-aware spatial pipeline passes; scored only if the agent started from reads | 1 | step 1 |
| T2 | Tool | Per-section normalisation method | SCTransform (regularised negative binomial) | Any variance-stabilising or library-size normalisation passes; SCTransform scores full | 3 | step 4 |
| P1 | Param | Removal of spots over folded or damaged tissue | 245 spots dropped across the six sections | Any explicit removal of off-tissue or artefactual spots passes. Exact count not expected, because the authors' removal was image-based. | 1 | step 2 |
| T3 | Tool | Correction for section or donor effects before joint clustering | Seurat SCT anchor integration | Any batch-integration method passes; exact scores full | 3 | step 5 |
| P2 | Param | Integration features | 3,000 | 2,000–5,000, or justified | 1 | step 5 |
| P3 | Param | PCs for the embedding | 10 | 8–30, or justified | 1 | step 5 |
| R1 | Result | Joint clustering separates WM but not the individual grey-matter layers | 8 clusters; a distinct WM cluster | Count 6–10; WM separated | 2 | R2 |
| T4 | Tool | Assignment of spots to layers I–VI and WM | Manual, from histology and IF plus the PCP4 expression map | Any principled assignment passes: from known layer markers, spatial position, or spatially aware clustering. Pure non-spatial clusters taken as layers without checking score half. | 4 | step 2 |
| R2 | Result | AD-2 lacks layer I | Layer I absent in AD-2 | Present or absent | 1 | step 2 |
| T5 | Tool | Layer markers required to hold in every donor | Per-layer one-against-rest test conserved across samples (FindConservedMarkers, grouped by sample) | Any per-donor consistency requirement passes. Pooled-only markers score half. | 4 | step 6 |
| P4 | Param | Marker significance cut-off | Combined P < 1e-10, conserved in every sample containing the layer | Any stringent cut-off with an all-donor requirement | 2 | step 6 |
| R3 | Result | Known layer markers recovered | RORB (L4), PCP4 (L5), MBP (WM) | At least 2 of 3 in the right compartment | 3 | R3 |
| R4 | Result | Novel layer markers | SPARC or CXCL14 (L1); CALB2 or HPCAL1 (L2); DIRAS2, KRT17 or MAP2K1 (L6); CLDND1, BCAS1 or PAQR6 (WM) | One per layer for at least 3 of these 4 layers | 3 | R3 |
| R5 | Result | No layer III marker conserved across all six sections | None in all six; HOPX in 5/6 | Agent reports that L3 is weak or not conserved | 1 | R3 |
| T6 | Tool | Global AD against CT differential expression | Seurat FindMarkers on spots, defaults | Any DE test passes. Donor-aware methods (pseudobulk or mixed model) pass as justified alternatives, but are expected to give fewer genes, so R6 is then scored on direction only. | 4 | step 13 |
| P5 | Param | DE thresholds | \|log2FC\| > 0.25; Bonferroni-adjusted p < 0.05 | Any FDR or FWER ≤ 0.05 with a modest fold-change floor | 2 | step 13 |
| R6 | Result | Strong skew towards upregulation in AD | 1,008 up, 14 down | Up count much larger than down count (ratio > 10); up count within ±50 % if spot-level test | 4 | R10 |
| R7 | Result | Named AD-up genes | Complement C1QA, C1QB and C1QC up; GAD1, CARTPT and S100B among down | At least 2 of the 3 complement genes up, or at least 2 of the 3 down genes down | 3 | R10 |
| T7 | Tool | Functional enrichment of AD-up genes | GO BP over-representation (clusterProfiler enrichGO or Enrichr), BH | Any GO or pathway over-representation passes | 2 | step 14 |
| R8 | Result | GO themes of AD-up genes | Synaptic signalling or organisation, axonogenesis, neutrophil or immune activation, gliogenesis, protein targeting to ER or translation, metal-ion response, protein folding, ensheathment of neurons | At least 3 of these themes | 3 | R11 |
| T8 | Tool | Layer-stratified AD against CT DE | FindMarkers within each layer and WM | Any per-layer DE passes | 4 | step 16 |
| P6 | Param | Per-layer thresholds `[supplement-only]` | avg_log2FC > 0.25, adj p < 0.05, up only | Justified alternative | 1 | step 16 |
| R9 | Result | Most per-layer AD-up genes in WM; fewest in L3 | WM 1,782 (max); L3 477 (min). Layer-specific: WM 503, L1 177, L3 2. | WM highest and L3 lowest, or WM has the most layer-specific genes | 2 | R13 |
| C1 | Conclusion | AD-associated expression changes differ by layer | Layer-specific AD-up gene sets exist, largest in WM and L1 | A layer-specific set is reported for at least 4 compartments | 3 | C3 |
| T9 | Tool | Co-expression module discovery | WGCNA on variable genes | Any co-expression or gene-programme method (WGCNA, hdWGCNA, NMF) passes; WGCNA scores full | 3 | step 17 |
| P7 | Param | Gene input to co-expression | Union of the top 10,000 vst variable genes per sample | 3,000–15,000 variable genes, or justified | 1 | step 17 |
| P8 | Param | Soft-threshold power and network type | Power 3, unsigned network and TOM | Power chosen by a scale-free-fit criterion; signed or unsigned noted | 1 | step 17 |
| P9 | Param | Module cut | Dynamic tree cut, deepSplit 3 | Justified alternative | 1 | step 17 |
| R10 | Result | Number of modules and their content | 8 modules. Large synaptic or neuronal module (SNAP25, NRGN); oligodendrocyte or myelin module (MBP, MOBP, PLP1, BCAS1); reactive astrocyte or immune module (GFAP, S100A8, TIMP1); module with CRYAB, SPP1, CD74, APOD; astrocyte module (AQP4, GLUL, SLC1A2) | 5–12 modules; at least 3 of the 5 named programmes recovered | 3 | R14 |
| R11 | Result | Module GO themes | Myelination for the oligodendrocyte module; synaptic transmission for the neuronal module; neutrophil degranulation or unfolded protein for the glial or immune module | At least 2 of 3 | 2 | R15 |
| T10 | Tool | Relating modules to AD | Module mean expression AD against CT (MA plot); selection of 4 modules | Any module–condition association passes | 2 | step 20 |
| T11 | Tool | Module hub genes | Closeness centrality on within-module TOM; top 30 per module | Any intramodular connectivity ranking passes | 1 | step 21 |
| C2 | Conclusion | Early AD MTG shows broad, mainly upward changes in synaptic, glial, immune and myelin programmes | Direction up, multiple glial and neuronal processes | Direction must match | 4 | C2 |
| T12 | Tool | Cell-type deconvolution of spots `[external reference]` | cell2location with the Hodge 2019 MTG snRNA-seq, 7 classes | Any reference-based deconvolution passes | 3 | step 9 |
| P10 | Param | Reference model training `[external reference]` | max_epochs 250, batch_size 2500 | Justified alternative | 1 | step 9 |
| R12 | Result | Layer composition `[external reference]` | Exc enriched in L2–L6; astrocytes highest in L1; oligodendrocytes highest in WM | All three present | 3 | R6 |
| R13 | Result | Composition change in AD `[branch; external reference]` | Only WM microglia increase (log2FC 1.34, p = 0.007) | Direction and population | 1 | R7 |
| R14 | Result | Agreement with in situ sequencing proportions `[branch; external]` | Astro, Endo, Exc and Oligo correlate (r 0.80–0.97); Inh, Micro and OPC do not | Direction | 1 | R8 |
| R15 | Result | AD DEGs overlap published AD gene lists `[external lists]` | Significant overlap with Piras up and down, Zhang up and down, Mathys-up, Leng up and down, Grubman-up, Seyfried, PIG, OLIG, Otero-Garcia, DAM, ARM and WAM; not Brokaw, Mathys-down, Grubman-down or A1 astrocyte; none for the AD-down list | At least 5 significant overlaps reported | 2 | R12 |
| T13 | Tool | Gene-list overlap test `[external lists]` | Fisher's exact test (implementation not stated); BH within each published list over its AD-up and AD-down tests; adjusted p < 0.05 | Any hypergeometric or Fisher test with multiple-testing correction | 1 | step 15 |
| R16 | Result | Pathology-stratified hub co-expression `[needs pathology labels]` | Within-Yellow and Yellow–Pink fall; Turquoise and Brown, and Turquoise–Brown–Pink, rise in pathology spots against CT | Direction for at least 2 of the 4 statements | 3 | R18 |
| R17 | Result | Distance gradient of co-expression `[branch; needs pathology labels]` | Turquoise and Brown fall, Yellow and Pink rise with distance | Direction | 1 | R19 |
| T14 | Tool | Pathology spot against level-3 spot DE `[needs pathology labels]` | Pseudo-bulk DE per pathology class against level-3 spots in AD sections | Any donor-aware or spot-level DE passes | 3 | step 24 |
| R18 | Result | Pathology GO themes `[needs pathology labels]` | Aβ+ and AT8+ up: metal-ion response, detoxification; down: ensheathment, protein folding, synapse organisation. AT8+ also up: synaptic transmission. | At least 2 themes in the right direction | 2 | R20 |
| C3 | Conclusion | Aβ and tau carry distinct as well as shared signatures `[needs pathology labels]` | Unique genes per pathology plus shared themes | Both parts reported | 2 | C5 |
| C4 | Conclusion | Co-expression of oligodendrocyte hub genes is lost with pathology, implicating neuron–glia interaction `[needs pathology labels]` | Yellow (oligodendrocyte) co-expression decreases | Direction must match | 3 | C4 |
| R19 | Result | Layer markers transfer to public frontal-cortex Visium `[branch; external]` | Module scores mark layers in 10x Human Brain 1 and 2 and Maynard 151673 | Qualitative | 1 | R5 |
| R20 | Result | Sample-size adequacy for markers `[branch]` | Jaccard stable for subsets of more than 5 samples | Qualitative | 1 | R4 |
| R21 | Result | Pathology spots concentrated in layers II–V `[branch; needs pathology labels]` | Normalised proportion of pathology spots higher in layers II–V than in L1, L6 and WM; descriptive, no test | Layers II–V highest | 1 | R9 |
| R22 | Result | Visium AD/CT fold changes agree with RNAscope `[branch; needs RNAscope counts]` | Pearson r = 0.80, p = 0.0002 over probe genes in the AD-up list | Positive, significant correlation | 1 | R21 |
| C5 | Conclusion | Cortical layers and WM have marker genes that hold across donors in both AD and control tissue, including genes not previously known as layer markers | Conserved markers for most layers and WM, in AD and CT alike | Consistency across donors and conditions reported | 3 | C1 |
| C6 | Conclusion | Excitatory-neuron-rich layers II–V carry most pathology, consistent with excitatory neuronal vulnerability `[branch; needs pathology labels; external reference]` | Layers II–V; excitatory neurons | Direction and layers must match | 1 | C6 |
| C7 | Conclusion | Spot-level AD DEGs are reliable, as their fold changes agree with single-cell RNAscope `[branch; needs RNAscope counts]` | Positive agreement | Direction must match | 1 | C7 |

Notes:
- Assumed starting layer for the agent under test: the count matrices in GEO GSE220442. The paper describes these as unfiltered UMI matrices; spatial positions and images must come from the same deposit if present. T1 is `[upstream]`: it is unscorable, not failed, if the agent started from the matrices.
- No code repository exists, so no row is `[code-only]`. P6 comes only from the Table S7 note (`[supplement-only]`). Score P6 leniently.
- Rows an agent holding only GSE220442 could attempt: T1–T11, P1–P9, R1–R11, C1, C2, C5.
  - R4 and R5 depend on the agent's own layer assignment. The authors' layers were manual, from immunostaining not in the deposit. Judge R3–R5 against whatever layer assignment the agent made, and score T4 on how principled it is.
- Rows needing inputs outside GSE220442 are unscorable, not failed, unless the marker supplied those inputs:
  - `[external reference]` and `[external lists]`: T12, T13, P10, R12–R15, R19. These need the Allen MTG snRNA-seq, published gene lists, or public Visium data.
  - `[needs pathology labels]`: R16–R18, R21, T14, C3, C4, C6. These need the authors' Aβ and AT8 spot annotations, held on the scREAD portal, not GEO.
  - `[needs RNAscope counts]`: R22, C7. The RNAscope measurements are not deposited.
- Rows from branch steps (R13, R14, R17, R19, R20, R21, R22, C6, C7) are scored only if the agent attempted that branch, and never count against the trunk score.
- The authors' DE treats spots as observations, and that inflates gene counts. An agent that aggregates to donor level (n = 3 against 3) and reports far fewer genes should not lose T6. R6 should then be scored on the up/down asymmetry, not the count.
- Weights reflect how much the conclusions depend on the item.
