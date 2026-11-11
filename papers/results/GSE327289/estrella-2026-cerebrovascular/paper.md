<!-- source: a5692271-a026-46d9-bd63-e7614d396480.pdf; backend: pymupdf4llm; pages: all -->
# a5692271-a026-46d9-bd63-e7614d396480



<!-- Start of picture text -->
They should not be considered conclusive, used to inform clinical practice,<br>2s Research Square oP r eprints are preliminaryreferenced by the media reportsas validated that haveinformation. not undergone peer review.<br><!-- End of picture text -->

**Cerebrovascular Single-Nucleus RNA-Seq Reveals Heat Shock Activation and Vascular Remodeling in Alzheimer’s Disease and Primary Tauopathies** 

### **L. Daniel Estrella** 

MassGeneral Institute for Neurodegenerative Disease 

### **Swarnali Dasgupta** 

MassGeneral Institute for Neurodegenerative Disease 

### **Akhila Gundavelli** 

MassGeneral Institute for Neurodegenerative Disease 

### **Huan Li** 

MassGeneral Institute for Neurodegenerative Disease 

**Stanley H. Yang** 

AbbVie Inc 

### **Sarah Chancellor** 

AbbVie Inc 

### **Tim Pastika** 

AbbVie Inc 

### **Aicha Abdourahman** 

AbbVie Inc 

### **Joseph Tamm** 

AbbVie Inc 

### **Kiran Yanamandra** 

AbbVie Inc 

### **Nandani Romanul** 

AbbVie Inc 

### **Fan Liao** 

AbbVie Inc 

### **Karen Zhao** 

AbbVie Inc 

### **Gen Lin** 

AbbVie Pte Ltd 

### **Pooja Srinivasa** 

AbbVie Inc 

**Xinge Wang** 

Page 1/32 

AbbVie (United States) 

**Annita Martin** 

AbbVie (United States) 

**Elizabeth Asque** 

AbbVie (United States) 

### **Astrid Doering** 

AbbVie Deutschland GmbH & Company KG 

**Janina S. Ried** 

AbbVie Deutschland GmbH & Company KG 

**Robert V. Talanian** 

AbbVie Inc 

**Taekyung Kwon** 

AbbVie Inc 

**Maya E. Woodbury** 

AbbVie Inc 

**Yelena Y. Grinberg** 

AbbVie Inc 

### **Ergina Agastra** 

MassGeneral Institute for Neurodegenerative Disease 

**Derek H. Oakley** 

Massachusetts General Hospital 

**Bradley T. Hyman** 

MassGeneral Institute for Neurodegenerative Disease 

### **Alberto Serrano-Pozo** 

MassGeneral Institute for Neurodegenerative Disease 

**Theodore Zwang** 

MassGeneral Institute for Neurodegenerative Disease 

**Sudeshna Das** 

MassGeneral Institute for Neurodegenerative Disease 

**Rachel E. Bennett** 



<!-- Start of picture text -->
rebennett@mgh. harvard, edu<br><!-- End of picture text -->

MassGeneral Institute for Neurodegenerative Disease 

### **Article** 

**Keywords:** 

**Posted Date:** July 13th, 2026 

Page 2/32 

**DOI:** https://doi.org/10.21203/rs.3.rs-10197270/v1 

**License:**   This work is licensed under a Creative Commons Attribution 4.0 International License. Read Full License 

**Additional Declarations:** Competing interest reported. MW, YG, SC, KY, NR, KZ, SY, PPS, XW, GL, AM, EA, AD, JR are employees of AbbVie. AA, TP, JT, TK, and RVT were AbbVie employees at the time of the study. The design, study conduct, and financial support for this research were provided by AbbVie. 

Page 3/32 

## **Abstract** 

Cerebrovascular alterations are widely observed in both Alzheimer’s Disease (AD) and primary tauopathies. Here, we hypothesized that mechanisms of cerebrovascular alterations are shared between AD and primary tauopathies. We performed single-nucleus RNA sequencing of _postmortem_ human inferior temporal gyrus to characterize transcriptomic changes across cerebrovascular cell types in AD and primary tauopathies (Corticobasal Degeneration, Pick’s disease, and Progressive Supranuclear Palsy). Differential gene expression analyses revealed disease-specific transcriptional programs across vascular cell populations. However, genes involved in the heat-shock response were consistently upregulated across all diseases, suggesting a conserved cerebrovascular stress response during neurodegeneration. We further identified marked cerebrovascular remodeling in AD relative to primary tauopathies, along with dysregulation of genes mapping to AD risk loci in endothelial cells. Transcriptomic findings were validated using tissue clearing, light-sheet microscopy, and immunofluorescence quantification of vascular markers. These results define a conserved vascular stress program alongside AD-specific remodeling, highlighting the vasculature as a therapeutic target in neurodegeneration. 

## **Introduction** 

Alzheimer’s disease (AD) and primary tauopathies are both characterized by the progressive accumulation of protein aggregates, the loss of neurons, and cognitive decline. Central to these disorders is the microtubule-associated protein tau, which undergoes post-translational modifications that promote oligomerization and the formation of intracellular inclusions. These inclusions acquire post-translational modifications and oligomerize to form intracellular deposits in each of these diseases<sup>1,2</sup> . Despite this shared tau pathology, the broader protein aggregation landscape differs across diseases. In AD, amyloid β plaques form in the extracellular space and tau forms distinct fibrillar tangles within neurons, particularly in brain regions related to memory and learning. In contrast, primary tauopathies are defined by tau pathology in the relative absence of amyloid β plaque deposition and exhibit substantial heterogeneity in their cellular and isoform-specific patterns. Primary tauopathies include Corticobasal Degeneration (CBD), Pick’s disease (PiD), and Progressive Supranuclear Palsy (PSP). In CBD and PSP, tau inclusions made up of mostly 4R tau isoforms accumulate in neurons, astrocytes, and oligodendrocytes. By comparison, Pick’s disease is characterized by round 3R tau inclusions in neurons and oligodendrocytes and profound cortical atrophy. 

While the accumulation of protein aggregates in neurons and glial cells neuropathologically define these diseases, growing evidence indicates that other cell types in the brain play a critical role in the disease processes – notably in the cerebrovasculature. For instance, in AD, neuroimaging has revealed that reduced vascular perfusion to affected brain areas may be one of the earliest indicators of disease, with other studies indicating that blood-brain barrier (BBB) permeability is also impacted<sup>3–6</sup> . These findings, however, are not specific to AD, as blood flow abnormalities have also been reported in other dementias<sup>7,8</sup> . Interestingly, reductions in perfusion are strongly associated with the accumulation of tau 

Page 4/32 

pathology, suggesting a link between pathological protein deposition and altered brain vascular functions<sup>9–11</sup> . 

To better understand this link, prior work from our group characterized the changes taking place in endothelial cells along the stereotypical spatiotemporal progression of AD using single nucleus RNA sequencing (snRNA-seq)<sup>12</sup> . We found a significant and unexpected upregulation of heat shock protein family genes, among other changes that were associated with disease stage. Building on these findings, we sought to determine whether this gene expression signature is specific to AD or represents a broader cerebrovascular response across tauopathies. We hypothesized that a substantial fraction of vascular transcriptional changes would be shared between AD and primary tauopathies, with a smaller subset being disease-specific. To test this, we compared AD-associated changes to those observed in primary tauopathies (CBD, PiD, PSP), thereby enabling us to disentangle the contribution of amyloid beta pathology to vascular alterations observed in AD. We expanded our analysis to include all vascularassociated cell types, including smooth muscle cells, pericytes, perivascular macrophages (PVMs), peripheral immune cells, and fibroblasts. Understanding these shared and disease-specific changes has the potential to provide novel insights into disease progression and identify new targets for diagnosis or treatment of AD and primary tauopathies. 

## **Methods** 

# **_Donor Tissues_** 

All donor tissues were obtained from the Massachusetts Alzheimer’s Disease Research Center (MADRC) and were collected with approval from the Institutional Review Board (MassGeneral Brigham protocol 1999P009556) and consent of the next of kin. Disease status and biospecimen reporting were based on detailed neuropathological analysis conducted by the MADRC Neuropathology Core and in accordance with BRISQ guidelines. Frozen inferior temporal cortex (ITG, Brodmann Area 20) was used for all snRNAseq experiments. Formalin-fixed paraffin embedded tissues from the contralateral hemisphere were used for histology and cleared tissue experiments, except 3D6 immunohistochemistry, which was done from cryostat sections. The brain area that was selected had minimal cerebral amyloid angiopathy (CAA), based on _postmortem_ neuropathological reports and previously established scoring system<sup>13</sup> . The cohort included three donors with CAA score = 2, two donors with CAA score = 3, and one donor with CAA score = 4. All other donors had CAA scores = 0/NA. Donor samples were derived from two cohorts: an AD cohort<sup>12,14</sup> and a tauopathy cohort (CBD, PiD, and PSP). Five control donors were shared across cohorts, with two additional controls unique to the AD cohort. In total, this study included _n_ = 7 healthy aged controls (CTRL), _n_ = 16 AD, _n_ = 7 CBD, _n_ = 8 Pick’s disease, and _n_ = 33 PSP samples. 

# **_Single-nucleus (sn)RNA-seq Analyses_** 

Page 5/32 

_Sample Preparation._ For snRNA-seq, frozen cryostat sections were first prepared from ITG tissue blocks ( **Figure 1A** ). All tissues were assessed for RNA quality and had average RIN values > 3.8 (Table 1). Next, adjacent sections were subjected to nuclei extraction, labeling with antibodies to NeuN and Olig2 and were sorted to obtain a fraction depleted of neurons and oligodendrocytes, as previously described<sup>12</sup> . The sorted nuclei were then used to prepare cDNA libraries using the Chromium Single-Cell 3’ Reagents Kit V3 according to the manufacturer’s protocol (10x Genomics). Sequencing was then performed using an Illumina HiSeq 2000 on pooled samples to a depth of 30K reads per cell. 

_Data processing and quality control_ . Initial processing of raw reads was conducted using Cell Ranger (10x Genomics)<sup>15</sup> with default settings, pre-mRNA package and aligned to the human GRCh38 genome. Seurat<sup>16</sup> R package v5.0.0 was used for data processing, integration and clustering. Cells were subject to quality control and filtering to have greater than 800 detected genes (nFeature_RNA ≥ 800) but less than 6,000 detected genes (nFeature_RNA ≤ 6,000), less than 25,000 UMIs (nCount_RNA < 25,000) and less than 10% mitochondrial gene expression (percent.mt < 10). Subsequently, all mitochondrial genes were removed to avoid confounding downstream analyses. Doublets were identified and removed using the Python-based package Scrublet<sup>17</sup> v0.2.3 with the doublet score threshold set to the 98th percentile. The filtered gene expression data were log1p-normalized using NormalizeData() and the top 2000 highly variable genes were identified for each donor using FindVariableFeatures() with selection.method = “vst”. The data were then scaled and centered across cells for each gene using ScaleData(). Dimensionality reduction was performed with RunPCA() and sample effects were accounted for via integration. Integration was carried out using RunHarmony(), leveraging the top 30 principal components and correcting for sample identity. This integration step was used to correct for batch effects arising from the inclusion of samples across the two cohorts. Uniform manifold approximation and projection (UMAP) for non-linear dimensionality reduction was done using RunUMAP() with the first 15 dimensions. The data were visualized in 2D space using DimPlot() with reduction = “umap”. Graph-based nearest neighbor clustering was performed using FindNeighbors() with reduction = “harmony” and dims = 1:15, followed by FindClusters() at resolutions 0.1 through 0.5. Resolution 0.1 was selected based on canonical marker expression (feature and violin plots), as it yielded clear separation of biologically distinct cell types without over-clustering. Cell types were subsequently annotated using these markers, identifying endothelial cells, pericytes, smooth muscle cells, PVMs, fibroblasts, and immune cells. Endothelial cells were subset from the Seurat object containing all cell types and processed using the same workflow. Resolution 0.1 was selected to classify them into capillary, venous, and arterial endothelial cells. 

_Cell type proportions._ The proportion of each cell type was calculated within each diagnosis as the number of cells of that type divided by the total number of cells in that diagnosis. Donor-level cell-type proportions for each diagnosis were calculated as the number of cells of that type in a donor divided by the total number of cells in that donor. Differences in proportion across the diagnoses were assessed using Kruskal-Wallis tests, followed by Dunn’s post hoc tests with Benjamini–Hochberg (BH) correction for multiple comparisons. Bar plots were generated using the ggplot2 v4.0.1 package. 

Page 6/32 

_Differential expression analysis._ For each cell type, disease group versus control (AD _vs._ CTRL, CBD _vs._ CTRL, PiD _vs._ CTRL, and PSP _vs._ CTRL) differential expression analysis was performed using FindMarkers() and the model-based analysis of single-cell transcriptomics (MAST) algorithm as done in previous AD single-cell sequencing studies<sup>18–20</sup> . Donor ID was included as a latent variable in the model. Differentially expressed genes (DEGs) were retained if the gene was detected in at least 5% of nuclei, if the absolute average log2FC > 0.25, and if the BH adjusted _P_ value < 0.05. Overlap of DEGs across disease group versus control comparison was summarized using the ComplexUpset<sup>21</sup> v1.3.3 package for each cell type. 

_Functional enrichment analysis._ Functional enrichment of the significantly upregulated and downregulated DEGs was examined using the Gene Ontology (GO) database via enrichGO() from ClusterProfiler<sup>22</sup> v4.16.0. Semantically redundant GO terms were collapsed using simplify()<sup>23</sup> with similarity cutoff = 0.7. Six pathway categories of interest were defined from Gene Ontology (GO) enrichment results. For each disease _vs._ control comparison, collapsed GO outputs were filtered using pathway-specific keywords. Enriched terms were ranked by _P_ value, and a representative pathway was selected for each pathway category and disease comparison based on statistical significance and biological relevance. Gene sets for each category were defined as the union of genes corresponding to the selected pathways across all disease comparisons, followed by manual curation to retain the most biologically relevant genes. Pathway-level results were visualized using bar plots. 

_Protein-to-gene expression correlations._ Donor-level gene expression was computed using Seurat’s AverageExpression() on log-normalized counts. Spearman rank correlation was used to assess the association between gene expression and corresponding protein levels for selected genes. Correlation coefficients and associated _P_ values were calculated using the cor.test() function in R. Results were visualized using scatter plots with fitted linear trend lines. 

_AD GWAS enrichment._ AD GWAS genes reported by Yang _et al._ present in our single-nucleus RNA-seq dataset were retained for downstream analyses. To assess cell type–specific enrichment for these genes, average gene expression was computed across cells within each cell type using Seurat’s AverageExpression() on log-normalized counts. The resulting mean expression values were log1ptransformed, and gene-wise z-scores were calculated across cell types. The top 40 genes with the highest z-scores in capillary endothelial cells were selected and visualized using the **ComplexHeatmap** v2.24.1 package. The overlap between AD GWAS genes and DEGs in capillary endothelial cells (determined by MAST and filtered using previously mentioned criteria) was determined for each disease _vs._ control comparison. Genes significant by BH adjusted _P_ value in at least one disease _vs._ control comparison were retained, and the number of overlapping genes per disease was summarized using bar plots **.** Subsequently, these genes were ordered based on the mean scaled log2 fold change across all diagnoses, where log2 fold change values were derived from the MAST differential expression analysis. To enable symmetric visualization of up- and downregulation, log2 fold changes were transformed as 2^avg_log2FC for positive values and −(1/2^avg_log2FC) for negative values. 

Page 7/32 

# **_Donor Genotyping_** 

Genomic DNA was extracted from cerebellum samples corresponding to the same donors used for snRNA-seq. Cerebellum samples were disrupted and homogenized by beadmill with the TissueLyzer 2 (Qiagen, 85300) following the homogenization strategy at a frequency of 30 Hz for 30 sec. Cerebellum lysates then passed through QIAshredder columns (Qiagen, 79656) and were centrifuged per manufacturer’s instructions at top speed (20,000 xg) for 2 minutes. Homogenized lysates then followed the DNA extraction workflow on the Qiagen QIAcube HT (Qiagen, 9001896) with the QIAamp DNA mini kit chemistry (Qiagen, 51306) following the manufacturer's instructions. DNA eluate was assayed for quality with fluorescent quantification using the Qubit 1x dsDNA kit (Thermofisher Scientific, Q32853) and automated gel electrophoresis using the TapeStation with the genomic DNA screentape assay (Agilent, 5067-5365) was performed following manufacturer’s instructions respectively. Genotype microarray data was then generated from 200 ng of extracted DNA. The DNA was processed through the Illumina Infinium LCG workflow following manufacturer’s instructions and genotype data collected from the Global Diversity Array v1 with the iScan and Autoloader (Illumina, 20031669, SY-101-1001, PCE4-EX respectively). Call rate quality control (passing at or over 0.99) was assessed with Genome Studio v2.0 (Illumina) before entering downstream analysis workflows. 

_eQTL analysis_ . Donor-level gene expression was computed using Seurat’s AggregateExpression() on raw counts, followed by normalization and log1p transformation. For each gene, corresponding SNP identifiers were obtained, and genotype information was extracted from orthogonally collected genomic data to calculate allele dosage. Associations between gene expression and genotype dosage were evaluated using a linear model: Expression ~ Dosage + Age + Sex + Diagnosis. Genes with nominally significant associations were visualized using boxplots of donor-level expression. 

# **_Tau HT7-HT7 SIMOA_** 

Single Molecule Array (SIMOA; Quanterix) bead-based tau aggregates assay was developed using a mouse anti-HT7 antibody (Thermo Fisher Scientific, RRID: AB_2314654) as both capture and detection. The assay was prepared according to the manufacturer’s protocol. Recombinant full length P301L tau aggregates were made as described<sup>24</sup> and were used as a calibrator and included in each run to generate standard curve. HD-X instrument, buffers, helper beads and streptavidin B-galactosidase, and enzyme substrate resorufin Beta-D-galactopyranoside were obtained from Quanterix. Assays were performed according to manufacturer’s instructions. All samples were diluted in the Tau Calibrator Diluent (Quanterix). 

# **_3D6 DAB Immunohistochemistry_** 

Cryosections (10 µm thickness) were taken from the same pieces used for snRNA-seq. For Amyloid-beta immunohistochemistry, PFA-post fixed frozen cryostat sections adjacent to those used for snRNA-seq 

Page 8/32 

were subjected to immunohistochemistry with mouse monoclonal anti N-terminal Amyloid-beta antibody clone 3D6 (2 µg/mL). 

# **_Fluorescent Immunohistochemistry_** 

FFPE tissue blocks containing ITG (BA20, contralateral to the transcriptomic samples) were cut coronally at the level of the lateral geniculate nucleus and were used for this analysis.  Tissues were cut at 8 µm thickness on a microtome and mounted on Superfrost Plus slides (Fisher Scientific). Sections were rehydrated in xylene and descending concentrations of ethanol, followed by epitope retrieval using citrate buffer (pH 6.0, containing 0.05% Tween-20) and heat (20% microwave power for 20 minutes). For immunolabeling, sections were incubated in blocking buffer (5% BSA and 0.25% Triton-X in TBS) for 1 h at RT. After blocking, sections were incubated overnight at 4 C with the following primary antibodies: GLUT1 (1:500, EMD Millipore, cat #07-1401), HSP90AA1 (1:250, Invitrogen, cat #PA3-013), HLA-A (1:400, Abcam, cat #ab52922), and PLCG2 (1:250, ThermoFisher, cat # PA5-86233). Sections were then thoroughly washed with TBS and incubated with Alexa dye-conjugated secondary antibodies in blocking buffer for 1 h at RT. After secondary antibody incubation, another round of washing steps was performed prior to Trueblack (Biotum) application for 30 sec to quench autofluorescence. Slides were mounted with Fluoromount G – DAPI solution, coverslipped, and imaged using an Olympus VS120 slide scanner under a 20x magnification objective. 

# **_Single-Cell Quantification of Fluorescent Immunohistochemistry Images_** 

Slide scans were analyzed using QuPath software<sup>25</sup> (Version 0.6.0) with the workflow described in **Supplemental Figure 1** . Here, an ROI with a consistent area was drawn within the ITG of each case. To achieve individual cell measurements similarly to the transcriptomics data, all DAPI-positive cells within the ROI were identified using QuPath’s cell detection tool. Following cell detection, an object classifier was applied to detect endothelial cells using GLUT1 intensity thresholds. The classification resulted in detection of DAPI-positive/Glut1-negative and DAPI-positive/Glut1-positive cell populations. The fluorescent intensity for the markers of interest (HSP90AA1, PLCG2, and HLA-A) was measured for each individual vascular cell that was identified. The reported intensity values were normalized to the ROI background intensity as follows: 



<!-- Start of picture text -->
Vascular Marker Expression = (Individual Marker cell intensity)<br>Pp (Average background intensity of parent ROI)<br><!-- End of picture text -->

Analysis of all individual cell intensity values was performed using the repeated measures Linear Mixed Model (LMM) statistical test. The data was log-transformed to achieve normality. LMM test was used having diagnosis, age, and sex as fixed variables and donor ID as a random effect variable. After each 

Page 9/32 

statistical test, the performance was validated by assessing the model’s linearity, homogeneity of variance, and the normality of random effects. 

# **_3D Imaging of Blood Vessels_** 

_Tissue clearing._ Formalin-fixed human ITG samples from a subset of donors included in the snRNA-seq study (contralateral side) were used for tissue clearing experiments to evaluate vasculature ( **Supplemental Figure 2** ). This included samples from n = 2 healthy controls, n = 4 AD, n = 2 PSP, n = 1 PiD, and n = 2 CBD donor cases, which underwent tissue clearing procedures similarly to those described previously<sup>26,27</sup> . 

To remove all formalin, brain samples were thoroughly washed in PBS for at least 24 h at RT with constant solution changes. Tissue samples were then transferred to individual 35 mm Petri dishes and embedded in a gel block by pouring warm 3% agarose gel solution in PBS over the tissue. The gel was then cooled to solidify and cut into a block to provide rigidity for cutting even slices. The tissue was secured on a vibratome (Leica Biosystems, VT1000 S Vibrating Blade Microtome) using super glue and 1 mm-thick sections were cut for each case. The agarose was removed from each section through gentle manipulation with blunt forceps and paintbrushes prior to starting the tissue clearing protocol. 

Brain sections were each incubated in 5 mL of SHIELD OFF solution composed of 50% SHIELD-Epoxy buffer (LifeCanvas Technologies), 25% SHIELD Buffer (LifeCanvas Technologies), and 25% distilled water for 24 h at 4 °C. Samples were then transferred to SHIELD ON solution (5 mL/tube) containing 7:1 SHIELD ON Buffer : SHIELD-Epoxy buffer (LifeCanvas Technologies) for 5 h at 37 °C wih light shaking, followed by overnight incubation with 100% SHIELD ON buffer under the same conditions.After crosslinking steps, sections were thoroughly washed four times for 10 min with PBS at RT while shaking. Sections were then incubated in 8-10 mL of delipidation buffer (LifeCanvas Technologies) for 24 h at 37 °C while shaking. 

After delipidation, sections underwent epitope retrieval through incubation in 8-10 mL of 0.1M Glycine for 1 h at RT with light shaking. After this, sections were transferred to 8-10 mL of PBS and placed in an oven at 70 °C for 1 h. Following epitope retrieval steps, sections were washed three times for 10 min with PBS, kept in PBS, and exposed to high-intensity LED white light (~250 cm separation) for 3-4 h to quench tissue autofluorescence. Tissue samples were then thoroughly washed and incubated for 5 days at RT with GLUT1 (1:500, EMD Millipore, cat #07-1401 conjugated to Alexa fluor 647) diluted in PBS-T (0.25% Tween 20). 

After immunolabeling, samples were thoroughly washed with PBS and later incubated in 50% DI water and 50% Easy Index (LifeCanvas Technologies) overnight at RT. Following this, samples were incubated in 100% Easy Index for at least 4 h at RT. Cleared tissues were placed on SuperFrost microscope slides and embedded by pouring agarose (2% in Easy Index) directly on the tissues. 

Page 10/32 

_Light-sheet microscope imaging_ . Cleared tissues were imaged using LifeCanvas Technologies megaSPIM light sheet microscope equipped with a 3.6x lens objective under the 639 nm laser channel. Captures from the light sheet microscope were stitched at a voxel size of 1.826 x 1.826 x 1.826 µm. Stitched images were then converted into Imaris files for visualization and image quality assessment. 

_Generation of a Vessel Segmentation Mask._ To facilitate computing processing, the generated Imaris file was downsized on the x and y planes by half, then converted into an OMEzarr file in order to be imported into Ilastik software and generate a vessel mask using Ilastik’s pixel classifier. Using all 37 available features, Ilastik’s pixel classifier was trained to detect positive and negative pixels and trace vessels across all z-stacks. Once the training was validated, all z-stacks were processed, and a simple segmentation mask was exported as an HDF5 file format. MATLAB (version R2022a 9.12.0) was then used to extract only the positive signal of the traced vessels and export this as a TIFF file. ImageJ was used to visualize the exported vessel segmentation mask and confirm accurate vessel tracing. The mask was converted into a binary image and the binary feature “Fill Holes” was used. The resulting z-series was exported as an OME-TIFF file, converted back into an Imaris file, and resized back to its original dimensions. 

_Imaris Filament Tracer and Vessel Quantification._ Using Imaris’ Filament Tracer feature (version 10.2.0), two cubic ROIs (~4 mm<sup>3</sup> each) were placed on the brain gyrus covering predominantly gray matter. Parameters were set for multiscale filament tracing, setting the smallest diameter at 3 µm and largest diameter between 60-80 µm. Both filament tracing seed points and detected segments were trained, and a filter was set to remove segments with lengths < 10 µm. Filament Tracer output statistics were used to quantify vessel features like volume, number of segments, length, and straightness. 

## **Results** 

# **Study Design and Neuropathological Characterization of Human Inferior Temporal Cortex Samples** 

To compare the gene expression signatures of vascular cells while avoiding region-specific differences, we selected a region of temporal cortex (ITG), as this brain area is commonly affected by tau aggregation in AD and primary tauopathies (Fig. 1A)<sup>28–31</sup> . Using a tau single-antibody sandwich ELISA, the extent of oligomeric tau varied considerably with AD samples showing the highest values and healthy aged controls showing the lowest values, as expected (Fig. 1B). While amyloid β accumulation in plaques is a defining feature of AD, some CBD and PSP individuals also had areas of amyloid β positivity in ITG (Fig. 1C), but had CERAD scores of none or sparse, indicating the absence of significant neuritic plaque pathology. In addition, histopathological assessment of tau aggregation showed the expected pathological tau profiles representative of each disease, having neurofibrillary tangles in AD, astrocytic inclusions in CBD and PSP, and Pick bodies in PiD (Fig. 1D). Only AD cases displayed profound amyloid β 

Page 11/32 

plaque accumulation in this cortical region (Fig. 1D). A full description of sample donors included in this study is depicted in Table 1. 

# **Disease-Specific Cerebrovascular Remodeling in Alzheimer’s Disease and Primary Tauopathies** 

Across all samples, we were able to identify 37,265 vascular-associated cell nuclei including: endothelial cells, smooth muscle cells, pericytes, PVMs, fibroblasts, and peripheral immune cells (Fig. 1E). Cell type was confirmed using previously published marker genes<sup>18,32</sup> (Fig. 1F). Endothelial cells were further categorized by zonation (arterial, capillary, or venous), with capillary endothelial cells comprising most of the population, as previously found using this analysis pipeline ( **Supplemental Fig. 3** ). Surprisingly, capillary endothelial cells were underrepresented in all primary tauopathies compared to the proportion observed in AD. By comparison, there was a slight trend towards an overrepresentation of capillary endothelial cells in AD samples compared to normal aging controls (Fig. 2A & 2B). Other cell types such as pericytes and PVMs did not follow this pattern. For instance, pericytes showed a significant overrepresentation in the primary tauopathies (CBD and PSP) compared to AD (Fig. 2A & 2C), while PVMs showed significant overrepresentation in Pick’s disease and PSP, compared to AD (Fig. 2A & 2D). 

To verify and better understand the observed cerebrovascular proportion differences between AD and primary tauopathies, we utilized light sheet microscopy on cleared ITG tissues from the same donors used in the transcriptomic analyses (CTRL = 2, AD = 4, CBD = 2, PiD = 1, PSP = 2). A 3D vessel reconstruction and vessel mask was generated to visualize the vascular architecture and measure vessel features such as volume, segments, length, and straightness. Since the snRNA-seq proportion analyses showed that endothelial cell proportions are underrepresented in primary tauopathies, samples from CBD, PiD, and PSP donors were pooled and categorized as primary tauopathies. The cerebrovasculature of AD tissues qualitatively appeared to have increased vessel density and a more complex vessel branch distribution compared to control and primary tauopathies, where vascular networks were less elaborate – particularly in deeper cortical layers and white matter (Fig. 2E). The quantification of vessel features showed that AD donors had a significant increase in the number of vessel segments and vessel length per volume, compared to controls and primary tauopathies (Fig. 2F). Together, these data suggest that vascular remodeling differentially occurs in AD _vs._ primary tauopathies. 

# **Shared and Distinct Differential Gene Expression Changes Between Alzheimer’s Disease and Primary Tauopathies** 

We next performed a differential gene expression (DGE) analysis to compare changes taking place in each disease versus control. Significantly up- and down-regulated genes were observed in all vascular cell types in each disease ( **Supplemental Fig. 4** ). However, clear differences were observed in the extent that each cell type appears to be impacted by disease. For example, capillary endothelial cells expressed the largest proportion of differentially expressed genes (DEGs) in AD and PSP (Fig. 3A; **Supplemental Fig. 4A & 4D** ), while pericytes appear to be more affected in PiD and CBD (Fig. 3B; **Supplemental Fig. 4B** 

Page 12/32 

**& 4C** ). Other cell types, such as fibroblasts in AD, CBD and PiD, PVMs in AD and CBD, and immune cells in CBD also showed significant gene expression differences (Fig. 3C-D; **Supplemental Fig. 4A-D)** . No significant DEGs were identified in smooth muscle cells. PSP was unique in that few DEGs were identified in vascular cell-types other than capillary endothelial cells. 

Since capillary endothelial cells were commonly affected across disease states, we focused on shared up- or down-regulated genes in these cells. Only 3 differentially expressed genes (DEGs) were shared across all comparisons (AD _vs._ CTRL, CBD _vs._ CTRL, PiD _vs._ CTRL, and PSP _vs._ CTRL), including _CLDN5, HSP90AA1 and RPL3_ (Fig. 3A). In the case of primary tauopathies, 7 DEGs were shared across their respective comparisons with controls, including _CLIC1, H3F3B, MALAT1_ and _PLCG2_ in addition to _CLDN5, HSP90AA1_ and _RPL3_ (Fig. 3A). No common genes were shared across all disease states in any other cell-type (Fig. 3B-D). 

In AD, _HSPA1A, HSPA1B, HSPH1, HSP90AA1_ , among other heat shock protein genes, were highly significantly enriched with average log2 fold change values ranging from 1.66 to 2.28 ( **Supplemental Table 1)** . While AD displayed the greatest enrichment of these genes, pathway analysis identified terms including protein folding and HSF1-transactivation (heat shock proteins), which were commonly enriched across disease states (Fig. 3E). This includes the gene _HSP90AA1_ , which was universally upregulated compared to controls. This was not unique to capillary endothelial cells. In pericytes, heat shock protein genes like _HSP90AA1_ were also upregulated in PiD and PSP with log2 fold change values ranging from 0.87 to 0.91 ( **Supplemental Table 1** ). Altogether, these data highlight that, in the setting of tau pathology, vascular cells commonly upregulate heat shock pathway genes. 

Similarly, several genes encoding proteins involved in ribosome biogenesis were significantly upregulated in AD but not in tauopathies. This upregulation included genes encoding both the small 40S ( _RPS11, RPS13, RPS27, RPS27A_ , etc.) and large 60S ( _RPL3, RPL9, RPL23A, RPL41_ , etc.) ribosomal subunits. Many of these genes were oppositely regulated in tauopathies, where they appeared to be less abundant. For example, _RPL3_ was significantly downregulated in CBD, PiD, and PSP _vs._ controls (Fig. 3F). Metallothionein genes, which we had previously observed to be upregulated in AD capillary endothelial cells<sup>12</sup> , were only increased in AD (Fig. 3G). Notably, major histocompatibility complex type I protein coding genes, including _HLA-A-, HLA-B, HLA-C_ , and _HLA-E_ were all significantly downregulated in CBD (log2FC -0.49 to -1.30) and in PSP (log2FC -0.45 to -0.84). No significant differences were observed in these genes in PiD, and in AD an increase in _HLA-B_ expression was noted (log2FC = 0.48) (Fig. 3H). Among other gene expression changes that were unexpectedly different between AD and primary tauopathies included, in capillary endothelial cells, the gene for tight junction protein claudin 5 ( _CLDN5_ ) which was significantly downregulated across all tauopathies but significantly upregulated in AD (Fig. 3I **& Supplemental Table 1** ). Interestingly, _PLCG2_ , a gene encoding for phospholipase C gamma 2 and a known AD risk gene<sup>18</sup> , was significantly upregulated in primary tauopathies but unchanged in AD _vs._ controls (Fig. 3J). 

Page 13/32 

Lastly, to confirm that incidental amyloid β pathology was not skewing these results, we separated the PSP cohort into “low”- and “high”- amyloid β and compared each to control. DEGs identified in each group were nearly identical, indicating the observed gene expression changes are likely independent of amyloid β pathology ( **Supplemental Fig. 5** ). In sum, AD-specific increases in _CLDN5_ , immune signaling, ribosomes, and metallothioneins are not shared by tauopathies, while other changes such as increased _PLCG2_ are unique to primary tauopathy. 

# **Heat Shock-Related Gene Changes Directly Translate into Protein Abundance Changes within Brain Endothelial Cells** 

To evaluate how the observed gene changes reflect protein expression differences, we performed immunofluorescent histology using FFPE sections from the contralateral hemisphere of a subset of donors (15 individuals, n = 3 per diagnosis). In line with gene expression data, we observed a significant increase of HSP90AA1 protein levels within the endothelial cells of AD, PiD, and PSP cases, when compared to controls (Fig. 4A & 4B). HSP90AA1 in CBD cases did not reach statistical significance, though still trended towards increased protein expression (Fig. 4B). Independent of diagnosis, the expression of _HSP90AA1_ gene correlated significantly with the abundance of HSP90AA1 protein in endothelial cells (Fig. 4C). 

Other gene-protein correlations were less robust. _PLCG2_ , for example, showed a transcriptomic upregulation in primary tauopathies ( **Supplemental Table 1** ), but histological assessment showed a significant increase in endothelial cell PLCG2 protein abundance in AD compared to controls with no change in tauopathies (Fig. 4D, E). No correlation was found between our snRNA-seq and histological data (Fig. 4F). Similarly, we assessed the expression of HLA-A protein in endothelial cells and, while expression trends were similar to gene expression patterns, these differences did not reach statistical significance (Fig. 4G-I). In sum, while strong gene-protein relationships were observed in HSP90AA1, gene expression changes were not always reflected by changes at the protein level, as highlighted by prior reports<sup>33,34</sup> . 

_AD GWAS Genes are Enriched in the Cerebrovasculature and are Differentially Expressed Between Alzheimer’s Disease and Primary Tauopathies_ 

Previous studies have noted that genes identified by AD Genome-Wide-Association-Studies (GWAS) are expressed at high levels in both myeloid and endothelial cells, suggesting a key role in AD pathogenesis<sup>18,35,36</sup> . We similarly evaluated a list of 651 AD-risk genes to determine their expression across cells. Of these, 588 were expressed in capillary endothelial cells. In many cases, the expression was pronounced in capillary endothelial cells compared to other vascular cell types and, surprisingly, also to microglia. The top 40 capillary endothelial cell enriched GWAS genes are summarized in Fig. 5A along with their relative enrichment in the other vascular cell types. This confirms that capillary endothelial cells express a substantial number of AD-risk genes. 

Page 14/32 

Having noted that the AD risk gene _PLCG2_ was upregulated in capillary endothelial cells of primary tauopathies, but not AD capillary endothelial cells, we next examined whether AD-risk genes are dysregulated across all diseases. As expected, the largest number of dysregulated AD-risk genes was observed in AD (14 genes). However, a small number of other genes were also significantly up- and down-regulated in CBD (6 genes), PiD (4 genes), and PSP (5 genes) (Fig. 5B). Many of these gene changes were unique to only one disease (Fig. 5C). In sum, these results highlight divergent transcription level changes in capillary endothelial cells within a subset of genes associated with AD risk. 

To better understand how genetic polymorphisms could be influencing the transcriptional differences that were observed in this cell population, we performed eQTL analysis using genomic data from these donors. We identified three single-nucleotide polymorphisms (SNPs) that were significantly associated with expression level differences in capillary endothelial cells involving _BSG_ , _EFNA1_ , and _HMCN1_ , which were all associated with reduced expression of these genes ( **Figure D-F** ). Altogether, these findings indicate that variations in these loci could be contributing to cell-type specific differences in gene expression that affect disease risk. 

## **Discussion** 

In this work, we systematically compared the relative contributions of cerebrovascular cell types across AD, CBD, PiD, and PSP. Our snRNA-seq analysis identified capillary endothelial cells and pericytes as the most transcriptionally perturbed vascular populations in the inferior temporal gyrus, with consistent upregulation of heat shock pathways across diseases and cell types, suggesting a shared cerebrovascular stress response. In contrast, AD exhibited a distinct transcriptional profile, characterized by broader gene expression changes and increased vascular remodeling, distinguishing it from primary tauopathies. 

Transcriptomic data indicated that AD cases display increased capillary endothelial cell proportions, compared to primary tauopathies. We validated this observation using clear tissue immunolabeling on 1 mm-thick tissue sections from the same donors used for the transcriptomic analysis. While our sample set did not include enough tissues from control individuals to compare tauopathy to normal healthy aging, the number of vascular segments and total length were significantly reduced in tauopathies compared to AD. Qualitatively, the cerebrovasculature in primary tauopathies appeared less elaborate with fewer small diameter vessels, particularly in deeper areas of cortex and white matter. A prior study that included 11 PSP donors similarly reported a reduction in endothelial cell clusters<sup>37</sup> . Since white matter areas were excluded from our snRNA-seq dataset (via dissection), future studies evaluating white matter vasculature may reveal additional disease-relevant transcriptional changes not described here. Our findings showing increased cerebrovascular complexity in AD are in line with prior reports that used other methods to visualize vascular networks in human brain and have reported increased vascular density, length, and branching in AD<sup>38–41</sup> . However, it should be noted that others have seen opposite trends in these measures<sup>42–44</sup> . These discrepancies could be associated with differences in regional responses to disease or interindividual variability – factors not addressed by with our limited histology 

Page 15/32 

dataset. Importantly, Biron _et al._ reported increased microvessel density and suspected angiogenesis in the hippocampus and cortex of a mouse model of amyloid β pathology, which was validated in the cortex of _postmortem_ human AD tissue<sup>38</sup> . In addition, Desai _et al._ showed that the hippocampus of human AD cases displayed increased vessel density that directly correlated with amyloid β plaque density, but not neurofibrillary tangles<sup>39</sup> . Together with our findings, the data suggest that the observed increase in vascular density in AD may be driven by amyloid β pathology, as we did not observe this in the primary tauopathy cases. 

Aberrant angiogenesis can lead to immature vessel formation and result in faulty BBB integrity, which is well reported to occur in the early stages of AD<sup>45,46</sup> . Interestingly, increased cell proportions of pericytes and PVMs were found in primary tauopathies, compared to AD. Evidence of pericyte loss and dysfunction has been reported in AD<sup>3,47</sup> ; however, the potential implications of increased pericyte and PVM cell populations in primary tauopathies remain widely unknown. Under pathological stress conditions, pericytes can modulate neuroimmune responses within the CNS and facilitate the entry of peripheral immune cells across the BBB<sup>48</sup> . Related to AD, amyloid β oligomers have been shown to target and contribute to pericyte cell dysfunction, which could lead to changes in cerebral blood flow<sup>49,50</sup> . While our data showed comparable pericyte cell populations between AD and control cases, we found that primary tauopathies with relatively absent amyloid β pathology display increased pericyte cell populations. These findings highlight the potential influence of amyloid β on cerebrovascular pericytes and could explain the drastic changes in cerebral blood flow that take place in these conditions. 

PVMs have also been shown to regulate peripheral immune cell infiltration into the central nervous system and have been reported to accumulate ROS that can damage the neurovascular unit<sup>51,52</sup> . Peripheral immune cell infiltration in AD and related tauopathies remains a controversial research topic. However, convincing reports have shown the infiltration of T-cells across the BBB into the brain parenchyma of both AD brains and brains of tauopathies without amyloid beta aggregation<sup>53,54</sup> . Importantly, not amyloid β, but rather tau pathology was found to significantly correlate with T-cell infiltration in cases in which both pathologies were present<sup>55</sup> . Our data here indicate that pericyte and PVM cell populations increase in the presence of tau pathology, but that this may be halted by amyloid β pathology in AD. 

In addition to cerebrovascular remodeling, the upregulation of heat shock proteins across disease states suggests a common stressor. The heat shock protein family is comprised of molecular chaperones that fold peptides, degrade misfolded proteins, and inhibit aggregation. In our data, _HSP90AA1_ was upregulated in all diseases, and this was directly translated to the protein level. _HSP90AA1_ encodes the protein HSP90α and is induced in cells under stress, unlike the constitutively active _HSP90AB1_<sup>56</sup> . While HSP90α can interact with an estimate 10% of all human proteins, it notably interacts with tau and can impact its degradation<sup>57,58</sup> . Prior studies have shown that endothelial cells are capable of taking up 

Page 16/32 

misfolded tau, and this may be one explanation for the universal upregulation of this protein across diseases<sup>59,60</sup> . 

Other gene expression signatures that were also unique to AD capillary endothelial cells involve enhanced ribosome biogenesis, which is important for cell migration and proliferation, and increased expression of immune signaling molecules. Interestingly, the upregulation of _HLA-B_ in AD endothelial cells could indicate that these cells are acting as antigen presenting cells and interacting with CD8<sup>+</sup> T- cell populations, which have been implicated in AD pathogenesis. By contrast, _HLA-A_ , which performs similar functions, appeared to be reduced in tauopathy. However, evaluation by histology showed that protein expression may not fully recapitulate changes seen at the gene expression level. Additional studies in a larger histological cohort, which includes co-labeling for T cell populations, would be required to confirm these relationships. Similarly, increases in cysteine-rich metal ion binding proteins – metallothioneins – suggests a response to oxidative stress not observed in tauopathies. Last, increased _CLDN5_ expression in AD was unexpected based on prior reports of BBB disruption in AD but indicates that disruption may be occurring via mechanisms other than depletion of tight junction proteins. This finding is consistent with an AD proteomics study that similarly observed increased CLDN5<sup>61</sup> . 

Lastly, genes associated with AD-risk were notably enriched in capillary endothelial cells and overlapped to the greatest extent with AD DEGs, confirming a role for these cell types in influencing disease progression. However, AD-risk genes were also significantly altered in tauopathies and may reveal divergent roles for endothelial cells in neurodegeneration. By evaluating cell-type eQTLs in this dataset, we identified SNPs that impact expression of three AD-risk associated genes. _BSG and EFNA11_ SNPs were associated with reduced expression of these genes in tauopathy. _BSG_ encodes the protein Basigin (CD147), which is involved in VEGF signaling and _EFNA1_ encodes an EphA2 receptor ligand implicated in endothelial cell migration and tumor growth<sup>62–65</sup> . The downregulation of both genes in tauopathy indicates a suppression of pro-angiogenesis pathways that could help explain the relative reduction in capillary endothelial cells observed. A SNP in _HMCN1_ , which encodes the extracellular matrix protein Hemicentin, was associated with reduced expression in AD. In our prior work, _HMCN1_ was also a marker gene of capillary endothelial cells in primary visual cortex, a region that develops limited AD pathology, indicating that _HMCN1_ may have different roles in other brain areas<sup>12</sup> . Further exploration would be needed to understand the influence of this protein on disease. 

Our findings highlight fundamental differences in cerebrovascular alterations between AD and primary tauopathies. While neuroimaging studies have described reduced cerebral blood flow as an early feature common to dementias<sup>7,43</sup> , our work indicates that the underlying cause of cerebral blood flow reductions are unlikely to be shared mechanisms across diseases. Rather, these results indicate that diverse transcriptional programs impact vascular structure and function. By contrast, heat shock protein upregulation appears to be a shared biological process among the neurodegenerative conditions studied here. Our results warrant future studies that evaluate heat shock responses in other neurodegenerative diseases such as Huntington’s and Parkinson’s disease to determine whether these are general 

Page 17/32 

responses of vascular cells to aggregated protein stressors, or a specific feature of tauopathies. Overall, by selectively enriching vascular cells and using methods to evaluate brain vasculature, this work reveals significant changes in transcriptional and translational signatures, vascular remodeling, and genetic polymorphic influences within these cell types in AD and primary tauopathies. Understanding how these vascular changes contribute to disease progression and pathogenesis may enable the development of more precise, mechanism-informed therapeutic strategies targeting cerebrovascular dysfunction in neurodegeneration. 

## **Declarations** 

### **Data Availability** 

The snRNA-seq dataset generated in this study will be made available at Gene Expression Omnibus (GEO: GSE327289) upon acceptance of the paper. Raw sequencing data (FASTQ files) for a subset of samples have been previously deposited in the Sequence Read Archive (SRA) under PRJNA916657. Due to ongoing analyses and related unpublished studies, raw FASTQ files for the remaining samples are not publicly available at this time. 

### **Code Availability** 

All code generated in this study is available at https://github.com/mindds/Vascular-AD-Tauopathy. All software used in this study is publicly available. 

### **Author Contributions** 

RB, SD, LDE, SD, AG, AD, TK, MW, RVT, and YG conceived of and designed the study. LDE, SD, AG, SC, TP, AA, JT, KY, NR, KZ, AM, EA, TK and YG performed the experiments.  LDE, SD, AG, SY, PPS, XW, GL, and EA analyzed the data. BTH, TJZ, ASP, DO, FL, LG, JR, RT, MW, YG provided critical feedback and guidance for experimental and analysis design. LDE, SD, AG, SD, and RB wrote the manuscript. All authors read and approved of the final manuscript. 

### **Ethics Declarations** 

MW, YG, SC, KY, NR, KZ, SY, PPS, XW, GL, AM, EA, AD, JR are employees of AbbVie. AA, TP, JT, TK, and RVT were AbbVie employees at the time of the study. The design, study conduct, and financial support for this research were provided by AbbVie. 

### **Acknowledgements** 

ASP, BTH and SD were supported by the NIH/NIA P30AG062421 (Massachusetts Alzheimer’s Disease Research Center). TJZ supported by Coins for Alzheimer's Research Trust. RB supported by the NIH/NIA R01AG071567. 

Page 18/32 

## **References** 

1. Chung, D.-E. C., Roemer, S., Petrucelli, L. & Dickson, D. W. Cellular and pathological heterogeneity of primary tauopathies. _Mol Neurodegener_ 16, 57 (2021). 

2. Parra Bravo, C., Naguib, S. A. & Gan, L. Cellular and pathological functions of tau. _Nat Rev Mol Cell Biol_ 25, 845–864 (2024). 

3. Iturria-Medina, Y. _et al._ Early role of vascular dysregulation on late-onset Alzheimer’s disease based on multifactorial data-driven analysis. _Nat Commun_ 7, 11934 (2016). 

4. Montagne, A. _et al._ Blood-brain barrier breakdown in the aging human hippocampus. _Neuron_ 85, 296–302 (2015). 

5. Montagne, A. _et al._ APOE4 leads to blood-brain barrier dysfunction predicting cognitive decline. _Nature_ 581, 71–76 (2020). 

6. Ruitenberg, A. _et al._ Cerebral hypoperfusion and clinical onset of dementia: the Rotterdam Study. _Ann Neurol_ 57, 789–794 (2005). 

7. Binnewijzend, M. A. A. _et al._ Distinct perfusion patterns in Alzheimer’s disease, frontotemporal dementia and dementia with Lewy bodies. _Eur Radiol_ 24, 2326–2333 (2014). 

8. Dopper, E. G. P. _et al._ Cerebral blood flow in presymptomatic MAPT and GRN mutation carriers: A longitudinal arterial spin labeling study. _Neuroimage Clin_ 12, 460–465 (2016). 

9. Albrecht, D. _et al._ Associations between Vascular Function and Tau PET Are Associated with Global Cognition and Amyloid. _J Neurosci_ 40, 8573–8586 (2020). 

10. Weigand, A. J., Hamlin, A. M., Breton, J. & Clark, A. L. Cerebral blood flow, tau imaging, and memory associations in cognitively unimpaired older adults. _Cereb Circ Cogn Behav_ 3, 100153 (2022). 

11. Houck, A. L. _et al._ Cerebral blood flow is associated with plasma and PET biomarkers of tau pathology in middle age. _Brain Commun_ 7, fcaf249 (2025). 

12. Bryant, A. _et al._ Endothelial Cells Are Heterogeneous in Different Brain Regions and Are Dramatically Altered in Alzheimer’s Disease. _J Neurosci_ 43, 4541–4557 (2023). 

13. Olichney, J. M. _et al._ Cerebral infarction in Alzheimer’s disease is associated with severe amyloid angiopathy and hypertension. _Arch Neurol_ 52, 702–708 (1995). 

14. AD Progression Atlas. https://ad-progression-atlas.partners.org/?page=home. 

15. Zheng, G. X. Y. _et al._ Massively parallel digital transcriptional profiling of single cells. _Nat Commun_ 8, 14049 (2017). 

16. Hao, Y. _et al._ Dictionary learning for integrative, multimodal and scalable single-cell analysis. _Nat Biotechnol_ 42, 293–304 (2024). 

17. Wolock, S. L., Lopez, R. & Klein, A. M. Scrublet: Computational Identification of Cell Doublets in Single-Cell Transcriptomic Data. _Cell Syst_ 8, 281–291.e9 (2019). 

18. Yang, A. C. _et al._ A human brain vascular atlas reveals diverse mediators of Alzheimer’s risk. _Nature_ 603, 885–892 (2022). 

Page 19/32 

19. Morabito, S., Miyoshi, E., Michael, N. & Swarup, V. Integrative genomics approach identifies conserved transcriptomic networks in Alzheimer’s disease. _Hum Mol Genet_ 29, 2899–2919 (2020). 

20. Finak, G. _et al._ MAST: a flexible statistical framework for assessing transcriptional changes and characterizing heterogeneity in single-cell RNA sequencing data. _Genome Biol_ 16, 278 (2015). 

21. Michał Krassowski, Arts, M., Lagger, C. & Max. krassowski/complex-upset: v1.3.5. Zenodo https://doi.org/10.5281/ZENODO.7314197 (2022). 

22. Xu, S. _et al._ Using clusterProfiler to characterize multiomics data. _Nat Protoc_ 19, 3292–3320 (2024). 

23. Yu, G. _et al._ GOSemSim: an R package for measuring semantic similarity among GO terms and gene products. _Bioinformatics_ 26, 976–978 (2010). 

24. Yanamandra, K. _et al._ Anti-tau antibodies that block tau aggregate seeding in vitro markedly decrease pathology and improve cognition in vivo. _Neuron_ 80, 402–414 (2013). 

25. Bankhead, P. _et al._ QuPath: Open source software for digital pathology image analysis. _Sci Rep_ 7, 16878 (2017). 

26. Hoglund, Z. _et al._ Brain Vasculature Accumulates Tau and Is Spatially Related to Tau Tangle Pathology in Alzheimer’s Disease. _bioRxiv_ 2024.01.27.577088 (2024) doi:10.1101/2024.01.27.577088. 

27. Zwang, T. J. _et al._ Tissue libraries enable rapid determination of conditions that preserve antibody labeling in cleared mouse and human tissue. _Elife_ 12, e84112 (2023). 

28. Kovacs, G. G. _et al._ Distribution patterns of tau pathology in progressive supranuclear palsy. _Acta Neuropathol_ 140, 99–119 (2020). 

29. Jack, C. R. _et al._ Revised criteria for diagnosis and staging of Alzheimer’s disease: Alzheimer’s Association Workgroup. _Alzheimers Dement_ 20, 5143–5169 (2024). 

30. Dickson, D. W. _et al._ Office of Rare Diseases neuropathologic criteria for corticobasal degeneration. _J Neuropathol Exp Neurol_ 61, 935–946 (2002). 

31. Irwin, D. J. _et al._ Deep clinical and neuropathological phenotyping of Pick disease. _Ann Neurol_ 79, 272–287 (2016). 

32. Serrano-Pozo, A. _et al._ Effect of APOE alleles on the glial transcriptome in normal aging and Alzheimer’s disease. _Nat Aging_ 1, 919–931 (2021). 

33. Liu, Y., Beyer, A. & Aebersold, R. On the Dependency of Cellular Protein Levels on mRNA Abundance. _Cell_ 165, 535–550 (2016). 

34. Tasaki, S. _et al._ Inferring protein expression changes from mRNA in Alzheimer’s dementia using deep neural networks. _Nat Commun_ 13, 655 (2022). 

35. Efthymiou, A. G. & Goate, A. M. Late onset Alzheimer’s disease genetics implicates microglial pathways in disease risk. _Mol Neurodegener_ 12, 43 (2017). 

36. Bellenguez, C. _et al._ New insights into the genetic etiology of Alzheimer’s disease and related dementias. _Nat Genet_ 54, 412–436 (2022). 

Page 20/32 

37. Rexach, J. E. _et al._ Cross-disorder and disease-specific pathways in dementia revealed by single-cell genomics. _Cell_ 187, 5753–5774.e28 (2024). 

38. Biron, K. E., Dickstein, D. L., Gopaul, R. & Jefferies, W. A. Amyloid triggers extensive cerebral angiogenesis causing blood brain barrier permeability and hypervascularity in Alzheimer’s disease. _PLoS One_ 6, e23789 (2011). 

39. Desai, B. S., Schneider, J. A., Li, J.-L., Carvey, P. M. & Hendey, B. Evidence of angiogenic vessels in Alzheimer’s disease. _J Neural Transm (Vienna)_ 116, 587–597 (2009). 

40. Henao-Restrepo, J. _et al._ Gliovascular alterations in sporadic and familial Alzheimer’s disease: APOE3 Christchurch homozygote glioprotection. _Brain Pathol_ 33, e13119 (2023). 

41. Perlmutter, L. S., Chui, H. C., Saperia, D. & Athanikar, J. Microangiopathy and the colocalization of heparan sulfate proteoglycan with amyloid in senile plaques of Alzheimer’s disease. _Brain Res_ 508, 13–19 (1990). 

42. Buée, L., Hof, P. R. & Delacourte, A. Brain microvascular changes in Alzheimer’s disease and other dementias. _Ann N Y Acad Sci_ 826, 7–24 (1997). 

43. Fischer, V. W., Siddiqi, A. & Yusufaly, Y. Altered angioarchitecture in selected areas of brains with Alzheimer’s disease. _Acta Neuropathol_ 79, 672–679 (1990). 

44. Hyman, M. _et al._ Mesoscopic vascular alterations in Alzheimer’s disease. _Alzheimers Dement_ 21, e70907 (2025). 

45. Tregub, P. P., Averchuk, A. S., Baranich, T. I., Ryazanova, M. V. & Salmina, A. B. Physiological and Pathological Remodeling of Cerebral Microvessels. _Int J Mol Sci_ 23, 12683 (2022). 

46. Gao, F. _et al._ Pathological angiogenesis was associated with cerebrovascular lesion and neurodegeneration in Alzheimer’s disease. _Alzheimers Dement_ 21, e14521 (2025). 

47. Miners, J. S., Kehoe, P. G., Love, S., Zetterberg, H. & Blennow, K. CSF evidence of pericyte damage in Alzheimer’s disease is associated with markers of blood-brain barrier dysfunction and disease pathology. _Alzheimers Res Ther_ 11, 81 (2019). 

48. Procter, T. V., Williams, A. & Montagne, A. Interplay between Brain Pericytes and Endothelial Cells in Dementia. _Am J Pathol_ 191, 1917–1931 (2021). 

49. Chen, S. _et al._ Amyloid β oligomer induces cerebral vasculopathy via pericyte-mediated endothelial dysfunction. _Alzheimers Res Ther_ 16, 56 (2024). 

50. Li, Y.-Y., Guo, D.-D., Duan, R.-N. & Li, Y. Interactions between Beta-Amyloid and Pericytes in Alzheimer’s Disease. _Front Biosci (Landmark Ed)_ 29, 136 (2024). 

51. Park, L. _et al._ Brain Perivascular Macrophages Initiate the Neurovascular Dysfunction of Alzheimer Aβ Peptides. _Circ Res_ 121, 258–269 (2017). 

52. Sterling, J. K. _et al._ Retinal perivascular macrophages regulate immune cell infiltration during neuroinflammation in mouse models of ocular disease. _J Clin Invest_ 134, e180904 (2024). 

53. Chen, X. _et al._ Microglia-mediated T cell infiltration drives neurodegeneration in tauopathy. _Nature_ 615, 668–677 (2023). 

Page 21/32 

54. Hartnell, I. J. _et al._ Glial reactivity and T cell infiltration in frontotemporal lobar degeneration with tau pathology. _Brain_ 147, 590–606 (2024). 

55. Merlini, M., Kirabali, T., Kulic, L., Nitsch, R. M. & Ferretti, M. T. Extravascular CD3 + T Cells in Brains of Alzheimer Disease Patients Correlate with Tau but Not with Amyloid Pathology: An Immunohistochemical Study. _Neurodegener Dis_ 18, 49–56 (2018). 

56. Zuehlke, A. D., Beebe, K., Neckers, L. & Prince, T. Regulation and function of the human HSP90AA1 gene. _Gene_ 570, 8–16 (2015). 

57. Karagöz, G. E. _et al._ Hsp90-Tau complex reveals molecular basis for specificity in chaperone action. _Cell_ 156, 963–974 (2014). 

58. Zhao, R. _et al._ Navigating the chaperone network: an integrative map of physical and genetic interactions mediated by the hsp90 chaperone. _Cell_ 120, 715–727 (2005). 

59. Guzmán-Hernández, R. & Fossati, S. Fibrillar tau alters cerebral endothelial cell metabolism, vascular inflammatory activation, and barrier function in vitro and in vivo. _Alzheimers Dement_ 21, e70077 (2025). 

60. Hussong, S. A. _et al._ Soluble pathogenic tau enters brain vascular endothelial cells and drives cellular senescence and brain microvascular dysfunction in a mouse model of tauopathy. _Nat Commun_ 14, 2367 (2023). 

61. Wojtas, A. M. _et al._ Proteomic changes in the human cerebrovasculature in Alzheimer’s disease and related tauopathies linked to peripheral biomarkers in plasma and cerebrospinal fluid. _Alzheimers Dement_ 20, 4043–4065 (2024). 

62. Khayati, F. _et al._ EMMPRIN/CD147 is a novel coreceptor of VEGFR-2 mediating its activation by VEGF. _Oncotarget_ 6, 9766–9780 (2015). 

63. Bougatef, F. _et al._ EMMPRIN promotes angiogenesis through hypoxia-inducible factor-2alphamediated regulation of soluble VEGF isoforms and their receptor VEGFR-2. _Blood_ 114, 5547–5556 (2009). 

64. Brantley-Sieders, D. M. _et al._ EphA2 receptor tyrosine kinase regulates endothelial cell migration and vascular assembly through phosphoinositide 3-kinase-mediated Rac1 GTPase activation. _J Cell Sci_ 117, 2037–2049 (2004). 

65. Hao, Y. & Li, G. Role of EFNA1 in tumorigenesis and prospects for cancer therapy. _Biomed Pharmacother_ 130, 110567 (2020). 

## **Table** 

**Table 1. Donor Summary Demographics** . Abbreviations: PMI – Postmortem interval, RIN – RNA integrity number, MAPT – Microtubule-associated protein tau haplotype, ADNC – Alzheimer’s disease neuropathological change score, s.d. – Standard deviation, NA – Not applicable or no available pathological examination. 

Page 22/32 



<!-- Table 1 transcribed by hand from PDF page 23 (the extracted text was garbled) -->

| Summary | CTRL (n = 7) | AD (n = 16) | CBD (n = 7) | PiD (n = 8) | PSP (n = 33) |
|---|---|---|---|---|---|
| Age at death (mean ± s.d.) | 80 ± 12 | 81 ± 9 | 66 ± 6 | 65 ± 16 | 72 ± 7 |
| Sex, n (% female) | 4 (57.1) | 10 (62.5) | 2 (28.5) | 3 (37.5) | 16 (48.5) |
| PMI (mean ± s.d.) | 16.8 ± 6.8 | 17.0 ± 9.5 | 24.6 ± 13.1 | 20.4 ± 10.9 | 18.9 ± 14.3 |
| APOE ε4, n (%) | 0 (0) | 7 (43.8) | 1 (14.3) | 2 (25.0) | 6 (18.2) |
| CERAD NP score | None | Moderate or Frequent | None | None | None |
| MAPT, n (% H2) | 1 (14.3) | NA | 3 (42.9) | 2 (25.0) | 3 (9.1) |
| ADNC_A, n (score) | 7 (0) | 3 (2); 13 (3) | 3 (NA); 4 (0) | 7 (NA); 1 (0) | 23 (NA); 8 (0); 1 (1); 1 (2) |
| ADNC_B, n (score) | 7 (1) | 16 (3) | 3 (NA); 3 (0); 1 (2) | 7 (NA); 1 (0) | 17 (NA); 10 (0); 5 (1); 1 (2) |
| ADNC_C, n (score) | 6 (0); 1 (1) | 8 (2); 8 (3) | 2 (NA); 5 (0) | 5 (0); 3 (NA) | 18 (NA); 15 (0) |
| RIN (mean ± s.d.) | 6.0 ± 0.5 | 4.7 ± 1.6 | 4.4 ± 0.9 | 3.9 ± 0.9 | 4.8 ± 1.0 |

## **Figures** 

Page 23/32 



<!-- Start of picture text -->
A wrain samote<br>wil) Pe won (Neu and Obg2 |<br>_ scree tacos a \f<br>3 c D ATs ‘Amyloid Beta<br>Foon >i2:<br>;2<br>i §5 t Diagnosisorn<br>H = es F<br>; é ’ pe<br>ool<br>i> te 4<br>E A<br>F,<br>10: sa<br>n=946 F<br>.<br>Bs5 55 69997 / n=2515 sN=3751)  . EndothelialPiast (aan» ee ous<br>4 © Immune bt - aril<br>- n=7240 Unknown = | LM<br>n=10653 PhiDP low<br>-10 rarer<br>oT Broom<br>15-9 6 10 aorSs 2A<br>UMAP 1 ‘ ‘<br><!-- End of picture text -->

**Figure 1** 

**Single-cell SnRNA-seq workflow and characterization of human tissues.** A) Illustration of sample processing and project workflow used for experimental assays and single-cell RNA-seq on human ITG (BA20) samples. Created in Biorender.com. B) Graphical quantifications from HT7 Simoa Tau assay using dissected ITG (BA20) human brain tissue lysates. C) Quantification of amyloid beta 3D6 immunohistochemistry from ITG (BA20) cryostat human brain tissue sections. Comparisons made using Kruskal-Wallis rank-sum test with Dunn’s post hoc analysis; * _p_ ≤ 05, ** _p_ ≤ 01, **** _p_ ≤ 0001. D) Representative immunofluorescent images from contralateral ITG (BA20) tissue stained with AT8 (pTauSer202/Thr205, left) and amyloid beta (right) for neuropathological validation. Scale bars = 100 

Page 24/32 

µm. E) UMAP visualization of the identified vascular-associated cell clusters, each containing their corresponding number of identified nuclei. F) Violin plots illustrating the expression levels of cell typespecific marker genes in NEUN<sup>−</sup> /OLIG2<sup>−</sup> nuclei used to identify vascular-associated cells. 



<!-- Start of picture text -->
A<br>100 Fe | C CTRL<br>| E CTRL<br>=<br>Bcvtteyec<br>§ 50 par =-<br>& ar AD<br>2 Boat AD<br>* ea<br>“Han<br>a BH "Ee<br>—_— =<br>0 L<br>=<br>Pe~£ OP eeSO FS cep<br>B Diagnosis cep _<br>80<br>c d m PiD<br>z% . PID<br>5 og i; i ¢<br>é<br>D so : —_<br>se: PsP<br>0<br>0 + f PsP<br>; -<br>& oS OP<br>Diagnosis — Me<br>F Vessel Volume Vessel Segments Vessel Length Vessel Straightness<br>“Were “gre = ore ptser ore<br>E;™<br>*a<br>i” oe: + ’<br>; . $<br>crm AD Tropacnes crm. AD Tavopatioes crm AD Tawopaehinn a AD Tawopathies<br><!-- End of picture text -->

**Figure 2** 

**Cell proportion changes and disease-specific vascular remodeling in AD and primary tauopathies.** A) Stacked bar chart demonstrating the percent contribution of the identified cell types to the total number of identified nuclei within each diagnosis. B) – D) Individual bar plots displaying the percent number of 

Page 25/32 

capillary endothelial cells (Capillary ECs, B), pericytes (C), and perivascular macrophages (PVMs, D) in each donor to the total number of identified nuclei within that donor. Bars represent the mean proportion across donors within each diagnosis group, and points indicate individual donors. Error bars denote SEM. Overall differences across diagnosis groups were assessed using a Kruskal–Wallis rank-sum test. When significant, post hoc pairwise Dunn’s tests were performed, with Benjamini–Hochberg correction for multiple comparisons. Significance is denoted as adjusted _P_ value < 0.05 (*), < 0.01 (**), and < 0.001 (***). E) Representative immunofluorescent images of 3D-reconstructed vascular networks from 1-mm thick tissue samples from contralateral ITG (BA20) stained with endothelial cell maker GLUT1 (red). Individual zoomed-in ROIs focus at cortical layers II/III grey matter. Whole tissue image scale bars = 1mm; zoomed-in ROI scale bars = 200 µm. F) Graphical quantifications of 3D vessel reconstruction characteristics including volume, length, segments, and straightness from control (n = 2), AD (n = 4), and primary tauopathy samples (total n = 5 including CBD n = 2, PiD n = 1, and PSP n = 2). One AD outlier sample was removed due to poor quality staining. Statistical comparisons between AD and primary tauopathies using two-tailed Welch’s t test. Statistical significance: *** _p_ ≤ 001. 

Page 26/32 



<!-- Start of picture text -->
A Capillary EC B Pericytes<br>200<br>200<br>§ 4 S<br>1001 eo 100 Se<br>5 Wibessssco2eas 5 | errr<br>AD * I ee AD . I les<br>CBD . | l Bros CBD . I | Bis<br>PiD . | | | Bs PID * | ] Mss:<br>PSP. e Gi PSP . In<br>“88 “83<br>Cc Fibroblasts Sot size D PVM Sat size<br>oo! 90} 4?<br>§ * &<br>pe Hall] ¢ 2<br>ad 20 © Om<br>5 eo 5 BOOSa2-55<br>AD ¢ i iss AD . ] Bes<br>cBD . | l as CBD « I | E10<br>PiD . la PID . | | ] an<br>PsP lo PsP . Lio<br>°38 o883<br>Capillary Set size Set size<br>Wh Loreguiates [ll] DownreguiatesEC ' |cupns J<br>E Heat Shock F Ribosomal sees e sane<br>DNAJBI, HSP9OAA1, HSPSOABI, FRPL29, RPL30. APL34, APLISA_ ” thee<br>HSPATA HSPATB, HSPAS, HSPH! APL3TA. RIPS23, RPSAX, RPS4Y — 7 | =.<br>AD aD = el<br>cso CBO: - 3 be $<br>PID PO: $ |. ‘<br>G oo _Metatlothioneins25 50 ms H__ oo Immune10.0 200Signaling300 3, I] bd f iamene + id<br>MTIE, MT2A, MTIX, MTIM, MTTE, B2M, HLA-B, HSPAS, HLA-E, = le z > q ?<br>An) FTL, MT3, B2M, FTHI HLA-A, HLA-C ee Le!ea a<br>cao: AD) P| > vs ri al ae cS<br>PID. ceo. ad e. P<br>PsP PsPPO. 2 ei)° ¢ $<br>00 20 40 60 oo 620040 80 CTRL AD CBD PiD PSP CTRL AD CBD PID PSP<br>—log10(padij)<br><!-- End of picture text -->

**Figure 3** 

**Analysis of differentially expressed genes (DEGs) in AD and primary tauopathies.** A) – D) Upset plots displaying the number of DEGs for each pathological diagnosis vs control and whether DEGs are shared between such comparisons in capillary endothelial cells (Capillary ECs, A), pericytes (B), Fibroblasts (C), and perivascular macrophages (PVMs, D). E) – H) Representative bar plots from functional pathway analysis in capillary endothelial cells, showing pathway-level changes for each diagnosis relative to 

Page 27/32 

control across heat shock response (E), ribosomal processes (F), metallothionein (G), and immune signaling (H). Bar length represents −log10(adjusted _P_ value) for each diagnosis vs control comparison. Bar color indicates the direction of the pathway (red, upregulation; blue, downregulation). The dashed vertical line marks the significance threshold at adjusted _P_ value = 0.05. Gene labels above each panel show representative genes contributing to the pathway. I) – J) Box plot representations of donoraveraged log1p expression for CLDN5 (I) and PLCG2 (J) in capillary endothelial cells across all diagnoses. Each point represents a donor. Significance annotations correspond to MAST-derived adjusted _P_ values from capillary endothelial cell differential expression analyses for each diagnosis vs. control comparison and are denoted as adjusted _P_ value < 0.05 (*), < 0.01 (**), < 0.001 (***), and < 0.0001 (****). 

Page 28/32 



<!-- Start of picture text -->
A ontrot ‘AD ‘BO mo se B.<br>. & E 4 i LU th<br>‘ a 4 « | a+<br>E él 4 <i 0 & 2s he $ -<br>he Si + be Le Mad “LAs « eibereion<br>»*<br>;i]<br>®« iy<br>ee rae Lo [ee J ip<br>I<br>ee |<br><!-- End of picture text -->

**Figure 4** 

**Cross-modal validation of vascular transcriptomic changes at the protein level.** A) Representative immunofluorescent images of human ITG across diagnoses (BA20, contralateral to transcriptomic samples) stained for HSP90AA1 (white), endothelial cell marker GLUT1 (magenta), and nuclear counterstain DAPI. B) Quantification of HSP90AA1 mean fluorescent intensity within GLUT1<sup>+</sup> endothelial cells across diagnoses. C, F, I) Spearman correlation analysis between donor-averaged log1p gene expression (snRNA-seq) and corresponding protein expression (IHC) for HSP90AA1 (C), PLCG2 (F), and HLA-A (I) in brain endothelial cells, independent of diagnosis. Correlation strength was assessed using 

Page 29/32 

**Spearman rank correlation** , and the reported statistics indicate **Spearman’s rho** and the corresponding _P_ value. Red lines represent the fitted linear trend. D) Representative immunofluorescent images stained for PLCG2 (yellow), GLUT1 (magenta), and DAPI. E) Quantification of PLCG2 mean fluorescent intensity within GLUT1<sup>+</sup> endothelial cells across diagnoses. G) Representative immunofluorescent images stained for HLA-A (green), GLUT1 (magenta), and DAPI. H) Quantification of HLA-A mean fluorescent intensity within GLUT1<sup>+</sup> endothelial cells across diagnoses. Slide overview scale bar = 2 mm. Red arrows correspond to vascular expression of the protein marker of interest. Fluorescence intensity was quantified within GLUT1⁺ endothelial cells as a proxy of vascular protein expression and normalized to each individual parent ROI background signal. IHC statistical comparisons across diagnoses were performed using a linear mixed-effects model with diagnosis, age, and sex as fixed effects and donor ID as a random effect. n = 3 donors per diagnosis. Statistical significance: *p ≤ 0.05; **p ≤ 0.01. 

Page 30/32 



<!-- Start of picture text -->
A Lo | o pealjor 92 |r06 o1 0603 aonAP2B1 = B Bi DownregulatedIl Upreguiated<br>[0605(8)06 -05-08 -07 OT08 -0401 0 42 -98 ‘C C COC5ODC60<br>04 02 0 COCA2ZEP3<br>06 iy-01[ENB] 02 02 -03 cocaa<br>06 03 04 COR2L g<br>08-06-06<br>07 03 -02 06 06# 07 =07-05 COX7AIcucs, 8 "AD ‘CBD PID<br>105 | 1-07-0403 -02 -0506 -0702 -0 83 -05 DOx18EFNA1] c pLoG2<br>Z-ecore ME 06 | co: ae\-03 -07 -01 euroENPPS || aad mars<br>fs [ov 08 -05 02 -07 08 08 HMCNI] = 120" 127 198 PICALM<br>° ener ert<br>” 08 -04-04 08 -05 |08)KCTO2 = tos 437 tap 108 C180r125<br>22) eee} or 103 SESTO1<br>a oe Hama -0 | 02 |LAre “zr 125 409 ADAMTS1<br>0 07| 01 -03 -07 MAPS15 foe) 12-180 UBB<br>| 0604 | 02 030101 -0604/40708 -04-03 |-0406 -05 MB)01 NAA6BONDUFV2NROC2 = -111,_(-150 -127—_ «437-100105 1 .1590 PTPRGBAIAP2L1 4"2<br>07 os es 07 pool! 147-148 1.34106 ETS!<br>os05Mo|caylee08 -08 0 31]| 0450802 JHB)-05=01,  POLAZEPRKCEPoucePLEKHG! = [436-104-116NOt4s 498tar a198tas |=1.19"_EFNAT]tar"105  eMp2THSD7A C)5-2<br>o8 oe ial Arco (14T -124 -155 101 DISCY<br>| 03 | PaEDES08 iS -01 (08 RHOC = |-13" 121-102 | -1.14 GRAMDIA TE -4<br>}-080705 | 6 0 03 05 SAP3OL _=1.14| -1.25 | -1.08 SULF2<br>03 03 -02 SAVE En COX7AI<br>“01 | 08) -04 |-07| -07 |-07' SPC25 |=102_-137" | =1.07_CNTNI<br>os 02 “oa 206/203“01 TSPANISTMEM1068  PotMSiL=t2t<br>os 05 -02 aim -os xm: = L122 | -180) —144_ HCN]<br>02 -01 07 06-07 jasc_|<br>08 ° 03 01 -- 0 27 -08 UBBuse2Qq1 «|| == 1 .155e"| -127 | =122ber) CLUABCAI<br>POETB<br>gee 3 &<br>D BSG ‘EFNAT HMCNT<br> peta=-0.301p=9.000-08 = Epetas-otzip=7.77e-03 © FF eta = -0.11 1p = 4760-02<br>q . 20: a .<br>3 . Ie 09 “4. 5 » | ecm<br>. 2 15 23):<br>2 .<br>03.<br>e . @ . le os . ‘a SextL<br>1 WA 2 00. a<br>AG as cc cor ™ cc cr mw<br><!-- End of picture text -->

**Figure 5** 

**GWAS gene expression changes and polymorphic genetic influences within vascular-related cells.** A) Heatmap displaying the top 40 AD GWAS genes (from 651 reported by Yang _et al._ ) ranked by highest enrichment in capillary endothelial cells (Capillary ECs) _._ Values represent z-scored average log1p expression across cells within each cell type. B) Bar plot summarizing the number of AD GWAS genes that are differentially expressed in capillary endothelial cells in each diagnosis vs control comparison. C) Heatmap showing scaled fold-change values for all 25 AD GWAS genes overlapping with capillary endothelial cell differentially expressed genes identified in at least one diagnosis vs. control comparison. Genes are ordered by mean scaled fold change across all four diagnoses. Asterisks indicate significant 

Page 31/32 

differential expression (MAST) in the corresponding diagnosis comparison. D-F) Boxplots showing donor-level log1p expression for the three genes from C) (BSG (D), EFNA1 (E) and HMCN1 (F)) with significant eQTL associations between genotype dosage and expression. eQTL analysis was performed using a linear model (Expression ~ Dosage + Age + Sex + Diagnosis). Points represent individual donors, colored by diagnosis and shaped by sex. 

## **Supplementary Files** 

This is a list of supplementary files associated with this preprint. Click to download. 

- SupplementaryTable.xlsx 

- SupplementalFigures.docx 

Page 32/32 


