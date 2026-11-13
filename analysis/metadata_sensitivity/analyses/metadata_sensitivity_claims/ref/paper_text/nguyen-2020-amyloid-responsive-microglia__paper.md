<!-- source: s00401-020-02200-3.pdf; backend: pymupdf4llm; pages: all -->
# s00401-020-02200-3

Acta Neuropathologica (2020) 140:477–493 https://doi.org/10.1007/s00401-020-02200-3 

**ORIGINAL PAPER** 



# **_APOE_ and** **_TREM2_ regulate amyloid‑responsive microglia in Alzheimer’s disease** 

**Aivi T. Nguyen**<sup>**1,7**</sup> **· Kui Wang**<sup>**2,3**</sup> **· Gang Hu**<sup>**2,4**</sup> **· Xuran Wang**<sup>**5**</sup> **· Zhen Miao**<sup>**6**</sup> **· Joshua A. Azevedo**<sup>**1,7**</sup> **· EunRan Suh**<sup>**7**</sup> **· Vivianna M. Van Deerlin**<sup>**7**</sup> **· David Choi**<sup>**8**</sup> **· Kathryn Roeder**<sup>**5,9**</sup> **· Mingyao Li**<sup>**2**</sup> **· Edward B. Lee**<sup>**1,7**</sup> 

Received: 17 June 2020 / Accepted: 23 July 2020 / Published online: 25 August 2020 © Springer-Verlag GmbH Germany, part of Springer Nature 2020 

#### **Abstract** 

Beta-amyloid deposition is a defining feature of Alzheimer’s disease (AD). How genetic risk factors, like _APOE_ and _TREM2_ , intersect with cellular responses to beta-amyloid in human tissues is not fully understood. Using single-nucleus RNA sequencing of postmortem human brain with varied _APOE_ and _TREM2_ genotypes and neuropathology, we identified distinct microglia subpopulations, including a subpopulation of CD163-positive amyloid-responsive microglia (ARM) that are depleted in cases with _APOE_ and _TREM2_ risk variants. We validated our single-nucleus RNA sequencing findings in an expanded cohort of AD cases, demonstrating that _APOE_ and _TREM2_ risk variants are associated with a significant reduction in CD163-positive amyloid-responsive microglia. Our results showcase the diverse microglial response in AD and underscore how genetic risk factors influence cellular responses to underlying pathologies. 

**Keywords** APOE · TREM2 · Microglia · Alzheimer’s disease · Transcriptomics · snRNA-seq 

## **Introduction** 

Aivi T. Nguyen, Kui Wang, and Gang Hu have contributed equally to this work. 

**Electronic supplementary material** The online version of this article (https ://doi.org/10.1007/s0040 1-020-02200 -3) contains supplementary material, which is available to authorized users. 

- Mingyao Li mingyao@pennmedicine.upenn.edu 

- Edward B. Lee 

   - edward.lee@pennmedicine.upenn.edu 

- 1 Translational Neuropathology Research Laboratory, Department of Pathology and Laboratory Medicine, Perelman School of Medicine, University of Pennsylvania, 613A Stellar Chance Laboratories, 422 Curie Blvd, Philadelphia, PA 19104, USA 

- 2 Department of Biostatistics, Epidemiology and Informatics, Perelman School of Medicine, University of Pennsylvania, 213 Blockley Hall, 423 Guardian Drive, Philadelphia, PA 19104, USA 

- 3 Department of Information Theory and Data Science, School of Mathematical Sciences and LPMC, Nankai University, Tianjin, China 

Alzheimer’s disease (AD) is a progressive and fatal neurodegenerative disease that affects more than 40 million people worldwide and remains the leading cause of dementia in the elderly [1]. Neuropathological hallmarks include intracellular hyperphosphorylated tau aggregates and extracellular β-amyloid plaques, which coincide with activation of innate immunity, synaptic dysfunction, and neuronal loss [2–5]. 

- 4 School of Statistics and Data Science, Key Laboratory for Medical Data Analysis and Statistical Research of Tianjin, Nankai University, Tianjin, China 

- 5 Department of Statistics and Data Science, Carnegie Mellon University, Pittsburgh, PA, USA 

- 6 Graduate Group in Genomics and Computational Biology, Perelman School of Medicine, University of Pennsylvania, Philadelphia, PA, USA 

- 7 Department of Pathology and Laboratory Medicine, Perelman School of Medicine, University of Pennsylvania, Philadelphia, PA, USA 

- 8 Heinz College of Public Policy and Information Systems, Carnegie Mellon University, Pittsburgh, PA, USA 

- 9 Computational Biology Department, Carnegie Mellon University, Pittsburgh, PA, USA 

Vol.:(0123456789)1 3 

Acta Neuropathologica (2020) 140:477–493 

478 

Genome-wide association studies (GWAS) have identified > 30 AD genetic risk loci, many of which appear to be related to innate immunity and microglial function, including _APOE_ and _TREM2_ variants, which are associated with high genetic risks for sporadic AD [6–10]. The _TREM2_ R47H variant is associated with an approximately threefold increased risk for AD, while the _APOE_ E4 variant is associated with a ~ 3 to 4-fold increased risk with one copy and ~ 10- to 12-fold increased risk with two copies [7, 11, 12]. 

Triggering receptor expressed on myeloid cells 2 (TREM2) is encoded by the AD risk gene _TREM2_ and is a single pass transmembrane receptor that, upon ligand binding, activates a series of downstream intracellular signaling cascades linked to immune function [13]. TREM2 expression is highly specific to microglia within the central nervous system (CNS), and as such has been studied in various mouse models. Microglia isolated from mice lacking _Trem2_ show deficient phagocytic functions and perturbed lipid metabolism [14]. 

_APOE_ encodes apolipoprotein E, a 33–37 kDa glycoprotein that is produced by hepatocytes, adipocytes, and macrophages outside of the CNS and affects cellular cholesterol content and lipoprotein metabolism by way of cholesterol efflux and reverse cholesterol transport [15, 16]. In the brain, APOE is commonly expressed by astrocytes and, to a lesser extent, microglia, and may be similarly involved in lipid transport as well as synaptogenesis within the CNS [16–19]. Three common isoforms of APOE exist as APOE E2, E3, and E4 which demonstrate altered structure and function [20]. Importantly, deletion of _Apoe_ in mice blocks the main response of microglia to beta-amyloid [21, 22]. 

While _APOE_ and _TREM2_ have been shown to influence microglial phenotype and activation states in mice [21, 23], how genetic risk in human disease translates to cellular responses to beta-amyloid deposition in human tissues is not completely characterized. In this study, we used singlenucleus RNA sequencing (snRNA-seq) of human tissue to characterize microglial responses to Alzheimer disease neuropathologic change as a function of _APOE_ and _TREM2_ risk genotypes. We use novel bioinformatics approaches to identify and characterize four different microglial subpopulations including amyloid-responsive microglia (ARM). Moreover, we found that _APOE_ and _TREM2_ risk variants were associated with the loss of ARM in the human brain, highlighting how genetic risk factors appear to converge on microglial cellular responses to human pathology. 

## **Materials and methods** 

### **Nuclei isolation from frozen human brain tissue** 

Fifteen samples with varying genotypes and pathologies, but matched for age and sex, were selected from the Center 

for Neurodegenerative Research (CNDR) Brain Bank at the University of Pennsylvania [24] (Table S1). Frozen middle frontal neocortex brain tissue was transferred to a pre-chilled dounce homogenizer. Homogenization buffer consisted of 0.25 M sucrose in TKM buffer (50 mM Tris–HCl, pH 7.5, 25 mM KCl, 14 mM  MgCl2, and 0.4 U/uL RNAse inhibitor (Promega)) and was added to the dounce homogenizer, at a ratio of 2 mL buffer per 125 mg of tissue. The homogenate was mixed with 2.3 M sucrose + TKM solution to generate a 1.6 M sucrose solution in a chilled ultracentrifuge tube prefilled with 3 mL cushion buffer (1.8 M sucrose in TKM) and spun at 100,000× _g_ for 45 min at 4 °C in a swinging bucket rotor (Sw-41Ti rotor on an XPN-80 ultracentrifuge). After ultracentrifugation, the myelin layer was removed, the supernatant aspirated and discarded, and the remaining pellet was re-suspended in 1X PBS and RNAsin Plus RNAse inhibitor. The samples were kept on ice for 5 min, passed through a Bel-Art FlowMi 40 um tip strainer, and then counted on a hemocytometer. 

### **Single‑nucleus RNA sequencing** 

Nuclei were sequenced using droplet-based single-nucleus RNA sequencing (snRNA-seq) using the Chromium system (10 × Genomics) to generate libraries for sequencing on the Illumina HiSeq 2500 platform as per manufacturer’s instructions by the Center for Applied Genomics Sequencing Core at the Children’s Hospital of Philadelphia. 

### **Quality control** 

The raw fastq files were aligned to the hg38 genome sequence (GRCh38.p12 NCBI: GCA_000001405.27) using CellRanger (v.3.0.2). The snRNA-seq captures both unspliced pre-mRNA as well as mature mRNA. To include intronic reads from unspliced pre-mRNA, we generated a ‘pre-mRNA’ reference and obtained gene counts that included both exonic and intronic reads the following steps recommended by 10 × Genomics: https ://suppo rt.10xge nomic s.com/singl e-cell-gene-expre ssion /softw are/pipel ines/ lates t/advan ced/refer ences . 

After alignment and gene counting, all 15 individual samples were merged into a single dataset with a median value of 845 genes and a median value of 1211 UMI counts. In total, we detected 146,437 nuclei including 33,538 (29,435) genes across 15 samples in the initial dataset. The number of nuclei in each individual sample ranges from 5526 (Sample 11) to 13,717 (Sample 8) and the median is 11,084 (Sample 1, Table S2). 

Before further analysis, nuclei with high RNA content, which are likely to be doublets, were removed from the dataset. For each nucleus, the following criteria was used for filtering: a nucleus was kept if (i) the number of expressed 

1 3 

Acta Neuropathologica (2020) 140:477–493 

479 

genes is between 200 and 4000 and (ii) mitochondrial gene UMI proportion is less than 5%. Genes expressed in less than ten cells were removed from further analysis. After filtering, the final dataset included 26,423 genes profiled in 131,239 nuclei. The number of nuclei in each individual sample ranges from 2838 (Sample 11) to 13,649 (Sample 8) and the median is 10,492 (Sample 4, Table S2). 

### **Preprocessing** 

Before clustering, the gene expression profiles were normalized using SCANPY 1.4.2 [25]. Within each nucleus, the UMI count for each gene was divided by the sum of UMI counts across all genes and then multiplied by 10,000, using function _normalize_per_cell_ with parameter counts_per_ cell_after = 10,000. The log transformation was performed on the normalized expression values using function _log1p_ . Next, we selected 2000 highly variable genes using function _highly_variable_genes_ with parameter n_top_genes = 2000. The expression values of highly variable genes were scaled to unit variation with zero mean for each sample. 

### **Clustering** 

The 131,239 nuclei were clustered based on the 2000 highly variable genes using DESC, an algorithm that can remove batch effect effectively. DESC is an unsupervised deepembedding algorithm for single-cell clustering. It projects the gene expression profiles to a low-dimensional non-linear latent space by an autoencoder network. Then, the network is connected to a cluster layer to perform iterative clustering. Batch effect is removed simultaneously during the iterative clustering procedure. We used two hidden layers for encoder with 256 nodes in the first layer and 128 nodes in the second layer. The cluster centers were initialized by Louvain’s clustering algorithm, which is a graph-based community detection algorithm [26]. The resolution parameter of the Louvain algorithm affects the number of the clusters. In general, lower resolution leads to fewer clusters and a higher resolution leads to more clusters. 

To identify an optimal resolution parameter, we performed the DESC analysis 15 times using different resolutions ranging from 0.1 to 0.8 with an incremental 0.05 step. The number of clusters ranged from 8 to 16. Figure S2 shows the clustering results from four selected resolutions [0.2, 0.4, 0.6, 0.8]. The t-SNE plot was colored by cluster ID, total UMI counts, maximum probability for cluster assignment, and sample ID, respectively. We found that some clusters expressed more RNA transcripts (e.g., neurons) than other clusters (e.g., non-neuronal cells). The maximum probability for cluster assignment is output from DESC. After clustering, DESC assigns a probability for a cell belonging to a cluster. Each cell was colored by maximum 

cluster assignment probability. A higher maximum probability means higher confidence for cluster assignment. Our results indicate that most nuclei were clustered with a high maximum probability. The t-SNE plot colored by sample ID shows that the nuclei were randomly mixed across different samples, indicating that the batch effect was appropriately removed in clustering. 

### **Batch effect analysis** 

To evaluate whether batch effect was successfully removed during clustering, we calculated the Kullback–Leibler (KL) divergence, also called relative entropy, to examine how randomly cells from different batches (i.e., samples) were mixed together. The KL divergence of batch mixing for _B_ different batches was calculated as KL = sum over b = 1..B of p_b * log(p_b / q_b), where q_b is the proportion of cells from batch _b_ among all cells, and p_b is the proportion of cells from batch _b_ in a given region based on results from a clustering algorithm, with sum_b q_b = 1 and sum_b p_b = 1. [patched by hand from PDF p. 479; formula was garbled in conversion] We calculated the KL divergence of batch mixing using regional mixing KL divergence defined above using _N_ randomly chosen cells from all batches. The regional proportion of cells from each batch was calculated based on the set of _K_ nearest-neighbor cells from each randomly chosen cell. Smaller KL divergence indicates better batch mixing, i.e., more effective in batch effect removal in clustering. 

We first set _N_ = 100 and _K_ = 100 to calculate the KL divergence for all clustering results obtained from 15 resolutions. The distances between cells were calculated based on the embedding space output by DESC. Figure S2b shows that the KL divergence is stable across 15 resolutions. The median KL divergence of each clustering result ranges from 0.23 to 0.32. The small range of KL divergence suggests that DESC clustering results are robust to batch effect. Next, we varied the value of _K_ = [100, 200, 300, 400, 500, 1000, 2000, 3000, 4000, 5000] when _N_ = 100 and the embedding space was obtained when resolution was set at 0.15. As expected, Fig. S2c shows that the KL divergence decreases as _K_ increases; the median KL divergence decreased from 0.30 to 0.13 as _K_ increased from 100 to 5000. 

To further evaluate if DESC is effective in removing batch effect, we compared with KL divergence obtained based on Euclidean distance of the top 2000 highly variable genes selected from the original expression data after they were normalized and scaled. In this situation, the median values for KL divergence are 0.85 ( _K_ = 100 ) and 0.29 ( _K_ = 5000 ), which are much larger than those obtained from DESC, suggesting that DESC is effective in removing batch effect. 

1 3 

Acta Neuropathologica (2020) 140:477–493 

480 

### **Cell type annotation** 

After clustering using a given resolution parameter, the resulting clusters were annotated using known marker genes for seven cell types, including microglia, endothelial cells, excitatory neurons, inhibitory neurons, astrocytes, oligodendrocytes, and oligodendrocyte progenitor cells (Fig. S3). Since we clustered the data using 15 resolutions in DESC, each nucleus has 15 cell type labels, one for each resolution. A consensus step was applied to get the final cell type annotation. A nucleus was labeled as one of the seven cell types if its 15 cell type labels were the same for all resolutions. This stringent cell type annotation procedure worked well for most nuclei except endothelial cells and oligodendrocyte progenitor cells. The reason is that endothelial cells are much less abundant than other types of cells (444 nuclei only) and oligodendrocyte progenitor cells are similar to oligodendrocytes. These two types of cells were mixed with oligodendrocytes in the partition of resolution 0.1. Due to this reason, endothelial and oligodendrocyte progenitor nuclei were annotated if a nucleus had the same cell type labels in 14 resolutions. Nuclei that could not be annotated using this consensus procedure were removed from further analysis. This left 122,606 well-annotated nuclei, which included 3982 microglia, 444 endothelial, 39,176 excitatory neurons, 12,286 inhibitory neurons, 15,683 astrocytes, 44,182 oligodendrocytes, and 6,853 oligodendrocyte progenitor cells. Table S3 shows the number of nuclei for different cell types across samples. The proportion of cell types across different genotypes ( _TREM2_ , _APOE_ ) and pathology (AT score) are shown in Fig. S4 **.** 

### **Identification of microglia subpopulations** 

To identify microglia subpopulations, we re-clustered the microglia cells using DESC. We selected 5000 highly variable genes to detect subtle cellular differences among the microglia. A single 128-node layer was applied for the encoder in DESC and the resolutions ranged from 0.1 to 0.8 with an incremental 0.05 increasing step. The numbers of clusters ranged from 2 to 7 with the 15 resolutions. Since the clustering results did not change much when the resolution parameter was greater than 0.6, we selected the clustering result with a resolution of 0.8 as the final cluster result. 

The microglia cells were grouped into seven subpopulations. Although we used a consensus procedure to annotate cells, upon further examination, we found that three of the subpopulations might be contaminants, because they express other marker genes for other cell types (oligodendrocytes, astrocytes, and neurons). Therefore, we labeled these three subpopulations as Oli_microglia, Ast_microglia, and Ex_ microglia, respectively. They were considered as contaminations and removed from further analysis. The other four 

subpopulations did not express other marker genes and are close to each other after projecting them onto a 2D t-SNE plot. Based on pathology and genotype information in these subpopulations, we annotated them as homeostatic microglia, amyloid-responsive microglia (ARM), motile microglia, and dystrophic microglia. These four subpopulations include 2773 nuclei in total, and Table S4 shows the number of nuclei in each subpopulation across samples. 

### **Microglia contamination** 

Contaminated microglia were identified by checking marker gene expression for other cell types. We found that cells in the Oli_Microglia cluster were enriched for _MBP_ , _MOG,_ and _OLIG1_ , known marker genes for oligodendrocytes; cells in Ast_Microglia were enriched for _GFAP_ , _ALDH1L1_ , _AQP4,_ and _SLC1A2_ , known marker genes for astrocytes; and cells in Ex_Microglia were enriched for excitatory neuron marker genes _SLC17A7_ , _GRIN1,_ and _GRIN2B_ (Fig. S5). These three subpopulations were considered as contaminated by oligodendrocytes, astrocytes, and excitatory neurons, respectively. Additionally, cells in these three subpopulations tended to have more expressed genes and RNA content than cells in the other four subpopulations (Fig. S5). 

For further confirmation, we clustered the microglia cells in our dataset with the Microglia_Macrophage and ImOLG cells reported in the Jakel et al _._ ’s dataset [27]. This paper identified an oligodendrocyte subpopulation named ImOLGs, because it was closely associated with microglia and expressed genes such as innate immune activation genes like _CD74_ , _HLA-DRA_ , _PTPRC,_ and _C3_ . To assess whether immune oligodendrocytes were a contaminant within the microglial populations, UMI expression and cell type annotation tables of the Jakel et al _._ ’s dataset were download from GEO (Accession No. GSE118257). This dataset includes 428 Microglia_Macrophage cells and 207 ImOLG cells. We merged our microglia data and the Jakel et al _._ data by genes names. The gene expression values were scaled to mean zero and one unit separately for these two datasets. 

Clustering analysis was performed on the merged dataset using DESC with the top 5000 highly variable genes and a single 128-node encoder layer and resolutions from 0.6 to 2.0. 

Figure S5 shows the t-SNE plot of clustering result when resolution was set at 1.4. We found that the Oli_Microglia subpopulation was mixed together with the ImOLGs cells and the four subpopulations without contamination were mixed together with Microglia_Macrophage cells. These results further confirmed that Oli_Microglia expressed microglia and oligodendrocyte markers simultaneously. Although Oli_Microglia was possibly contaminated by oligodendrocytes, we cannot completely rule out the possibility that this subpopulation might be genuine subpopulation. 

1 3 

Acta Neuropathologica (2020) 140:477–493 

481 

Further investigation is needed to have a better understanding on the role of this subpopulation. 

### **Differential expression analysis** 

Differential expression (DE) analysis for the microglia subpopulations was performed using SCANPY 1.4.2. Significant DE genes were identified based on Wilcoxon rank-sum test with a Benjamini–Hochberg corrected _P_ value < 0.05 and the log2-fold change greater than 0.1. The DE analysis was performed using function _rank_genes_groups_ with parameters method = ‘wilcoxon’ in SCANPY. 

We performed two different types of DE analysis. First, the ARM, motile and dystrophic subpopulations were compared to homeostatic microglia separately (i.e., one vs homeostatic). The number of upregulated significant DE genes is 72, 34, and 151 for ARM, motile and dystrophic vs homeostatic, respectively. The numbers of downregulated significant DE genes were 37, 20, and 22, respectively (Data S1). Second, each subpopulation was compared to the rest of the nuclei in the other three subpopulations (i.e., one vs rest). The number of upregulated significant DE genes was 28, 87, 109, and 127, respectively, for homeostatic, ARM, motile, and dystrophic microglia. The numbers of downregulated significant DE genes were 41, 86, 150, and 10 (Data S2). Figure S6 shows the volcano plots of DE genes for the four subpopulations in ‘one vs rest’ mode. 

### **GO enrichment analysis** 

We used the panther (pantherdb.org) server to perform statistical overrepresentation analysis for the DE genes to identify enriched gene-ontology (GO) categories [28]. All genes of _homo sapiens_ were used as background. The binomial test with FDR correction was applied to the Biological Processes ontology. A GO term was considered significantly enriched if the FDR adjusted _P_ value was < 0.05. 

The GO enrichment analysis was performed to two different sets of DE genes, ‘one vs homeostatic’ and ‘one vs rest’. The ‘one vs homeostatic’ GO enrichment terms are available in Data S3, and ‘one vs rest’ GO enrichment terms are shown in Fig. S6 and available in Data S4. 

### **Cell‑specific network (CSN) and MetaCell analysis** 

Cell-specific-networks (CSNs) are constructed by a method adopted from Dai et al _._ with modifications [29]. Starting from single-cell RNA-seq data, Dai et al.’s method produces a gene–gene network for each cell, which indicates if there is an edge between genes. The modifications made include assigning non-expressed genes with no edges, since the connectivity involving non-expressed genes are difficult to determine purely by test statistics due to dropout events. 

Second, the test statistics were calculated with adapted window sizes, which were determined by the local standard deviation rather than a quantile. This allowed us to treat outlying and interior points with equal power when calculating the test statistics, thus producing a better representation of gene co-expression for each cell. 

Due to the sparsity of expression, a direct application of the CSN algorithm failed to discover network structure, especially for small cells like microglia. Therefore, we applied the Metacell algorithm before constructing CSNs. Metacell partitions scRNA-seq datasets into metacells, defined as disjoint clusters of homogenous profiles [30]. After applying Metacell to pre-labeled single-cell data, we further divided metacells with multiple cell types or subtypes into pure-cell-type metacells. Expression of a metacell is defined as the mean of the cells in the cluster, which alleviates the problem of having zero expression for many genes per cell. The metacells were then treated as cells for the purpose of constructing metacell-specific-networks. 

Before forming metacells, we filtered genes to include only those with expression rate greater than 5% across all cells (7066 genes remaining). Then, we applied the Metacell algorithm to the expression data of those 7066 genes. When Metacell filtered small cells by library size, we set the cutoff at 200 to preserve microglia cells, which are relatively small. All other parameters for Metacells were set at default values. Suggested by Dai et al., gene expression is measured by FPKM. To avoid batch effects, we applied Metacell and construct CSNs for each subject independently. In total, we formed 17, 46, 43, and 20 metacells for microglia subtype homeostatic, motile, ARM, and dystrophic, respectively, and, on average, there were approximately 50 cells in each metacell. 

Next, we compared CSNs across microglia subtypes. CSNs can be viewed as random vectors, and the differences are tested by a simplified version of a multivariate data change point test [31]. 

Let _X_ 1, … , _Xk_ denote the vectorized CSNs from one subtype and _Yk_ +1, … , _Yn_ denote the vectorized CSNs from another subtype. This method makes following assumptions: 



(A1) X_i and Y_j are independent from each other;

(A2) X_1, ..., X_k iid ~ F_1 and Y_(k+1), ..., Y_n iid ~ F_2;

(A3) E|X_i|^alpha < infinity and E|Y_j|^alpha < infinity for some alpha in (0, 2). [patched by hand from PDF p. 481]

(A1) means that the CSNs from different subtypes are independent from each other and (A2) means that the CSNs from the same subtype are independent and follow the same distribution. These assumptions hold when CSNs are constructed from homogeneous subjects. Notice that this method is non-parametric and does not require specific form for distribution _F_ 1 and _F_ 2 . Because CSNs contain entries that are either 0 or 1, (A3) naturally holds. 

1 3 

Acta Neuropathologica (2020) 140:477–493 

482 

This non-parametric method viewed the sequence of vector _X_ 1, … , _Xk_ , _Yk_ +1, … , _Yn_ as a time series with known change point at time _k_ and test null hypothesis _H_ 0 ∶ _F_ 1 = _F_ 2 versus alternative _H_ 1 ∶ _F_ 1 ≠ _F_ 2 . The test statistic is a scaled alternative divergence measurement based on Euclidean distance (Eq. 1) and the p value is calculated by permutation test: 





Q(X, Y; alpha) = (2/n) * sum_{i=1..k} sum_{j=k+1..n} |X_i - Y_j|^alpha  -  [k(n-k)/n] * C(k,2)^(-1) * sum_{1<=i<i'<=k} |X_i - X_i'|^alpha  -  [k(n-k)/n] * C(n-k,2)^(-1) * sum_{k+1<=j<j'<=n} |Y_j - Y_j'|^alpha.    (1)

[Equation 1 patched by hand from PDF p. 482; it was typeset as display maths and garbled in conversion. C(a,2) is the binomial coefficient.] 

### **Cell‑specific network (CSN) heatmaps and Sankey plots** 

We restricted our CSN comparison between microglial subtypes to 477 differentially expressed genes, which were selected based on their _P_ values from an ANOVA test of FPKM measured expression across four microglia subtypes. With these 477 genes, we tested the differences across subtypes for all subjects by the multivariate data change point test and the unadjusted _P_ values (Table S5). There were significant differences between all pairs of subtypes, and the _P_ values confirmed the differences between microglia subtypes. The _P_ values calibrate that the differences between homeostatic and dystrophic as well as motile and ARM are smaller than that between other pairs of subtypes. 

We also investigated the sets of genes that are transferred across gene clusters between subtypes using PisCES [32]. As input, PisCES utilizes the average network for two subtypes and clusters genes by Laplacian smoothing and K-means. It also orders genes within clusters and infers how gene sets travel between subtypes. Gene connection within subtypes and transformation between subtypes are visualized by Sankey plots [32]. Heatmaps plot average CSNs for each subtype and the colors show strength of gene–gene connection, ranging from none (white) to strong (red). For each subtype, genes were ordered by PisCES and the order can be different between subtypes. The color bands connecting CSN heatmaps show the flow of major sets of genes from subtype to subtype. 

### **Trajectory analysis** 

Monocle 3 was employed for trajectory analysis on the 4 subpopulations of microglia [33]. We followed the Monocle 3 workflow to generate trajectories. First, the data were preprocessed by _preprocess_cds_ with parameter num_dim = 100 and method = ‘PCA’. Then, dimensionality reduction was performed by function _reduce_dimension_ with default parameters (UMAP method was applied). Next, nuclei in the reduced space were clustered by function _cluster_cells_ with default parameters. Finally, Monocle 3 constructed the trajectories of nuclei using function _learn_graph_ and estimated pseudotime using function _order_cells_ . The Homeostatic subpopulation was selected as root when estimating the pseudotime. [paragraph rejoined by hand from PDF pp. 481-482]

We also applied partition-based graph abstraction (PAGA) to build trajectories among the microglia subpopulations [28, 34]. PAGA generates graphic-like maps which preserves the global topology of the data. First, a kNN ( _k_ nearest neighbor, _k_ = 20) graph was constructed to represent the gene expression data using PCA-based representation and Euclidean distance. Then, we used the microglia subpopulations as partitions to get a PAGA graph via function _tl.paga_ in SCANPY. The PAGA graph represents each subpopulation as a node and connects nodes with weighted edges, which represent a statistical measure of connectivity between subpopulations. To estimate pseudotime, PAGA applies an extended version of diffusion pseudotime (DPT), and the reference was via function _tl.dpt_ . We picked a cell randomly from the homeostatic subpopulation as the root to infer pseudotemporal ordering.

### **GWAS analysis** 

404 AD-associated GWAS loci mapped genes were obtained from the GWAS Catalog together with six newly discovered genes from Kunkle et al. [9, 35]. We further required the genes to have non-zero UMI counts in at least 20% of microglia cells in at least one subpopulation, which resulted in a list of 32 AD-associated genes. For each gene, the mean expression value in each group (microglia subcluster or AT score) was calculated and normalized to Z-scores as the input of the heatmap.

### **Neuropathologic validation of snRNA‑seq tissue** 

The 15 fresh-frozen human brain tissue cases used for snRNA-seq were additionally fixed in 10% formalin for 48 h and processed in a routine fashion [24]. The formalin-fixed paraffin-embedded sections were then stained for beta-amyloid (NAB228) and phospho-tau (PHF1). Afterwards, AT scores, where presence of amyloid was designated A+ and 

1 3 

Acta Neuropathologica (2020) 140:477–493 

483 

tau tangles were designated T+ , were assigned to each portion of tissue by two independent neuropathologists blinded to clinical and genotype data (Table S1). 

### **Case selection of expanded autopsy cohort and immunohistochemistry** 

Forty-eight cases were selected from the Center for Neurodegenerative Disease Research (CNDR) Brain Bank at the University of Pennsylvania based on genotype and pathology [24]. Fifteen cases were first identified with _TREM2_ R47H variants. Cases were excluded with additional mutations, variants, or non-amyloid or non-tau co-pathology in the neocortex. Control _TREM2_ WT cases were selected to match pathology, _APOE_ allele genotype, sex, and age (Table S1). 

Single immunohistochemistry (IHC) was performed on 6 or 20 µm formalin- or ethanol-fixed, paraffin-embedded tissue sections from the middle frontal or angular neocortex. After deparaffinization and rehydration of the tissue, sections were treated with methanol/H202 for 30 min and then washed for another 10 min. Microwave antigen retrieval in citric acid-based antigen unmasking solution (Vector Laboratories, Burlingame, CA, USA) was then performed. Sections were washed in 0.1 M Tris buffer and blocked in 2% fetal bovine serum (FBS) in 0.1 M Tris buffer. Sections were then incubated with primary antibodies (Table S6) overnight at 4 °C in a humidified chamber. Sections were again washed in 0.1 M Tris buffer, blocked in 2% FBS in 0.1 M Tris buffer, and then incubated with species-specific antibodies for 1–2 h at room temperature. Afterwards, sections were once more washed and blocked and incubated with AB solution (Vectastain ABC kit, Vector Laboratories, Burlingame, CA, USA) for 1.5 h at room temperature. Sections were once more washed and developed using DAB (3,3′-diaminobenzidine) peroxidase substrate kit (Vector Laboratories, Burlingame, CA). Finally, sections were counterstained with Harris’s hematoxylin (Shandon Harris Hematoxylin, Thermo Scientific, Cheshire, WA, USA), dehydrated in an ascending ethanol series, and cleared using xylene. Mounting media (Cytoseal TM 60, Thermo Scientific, Cheshire, WA, USA) and glass coverslips (Fisherbrand Microscope Cover Glass, Pittsburgh, PA, USA) were used to coverslip the slides. 

Briefly, for dual immunohistochemistry, formalin-fixed, paraffin-embedded sections were processed as aforementioned and stained using an anti-CD163 antibody (Table S5) and developed using DAB, while beta-amyloid plaques were stained using an anti-amyloid antibody (Table S5) and developed using the VECTOR Red Alkaline Phosphatase (Vector Laboratories, Burlingame, CA, USA) detection kit. 

### **Digital image analyses** 

For digital image analysis, slides stained for CD163, amyloid (NAB228), and PU.1 were scanned at 20× magnification by the Lamina (Perkin Elmer, Waltham, MA) slide scanning system. Images were then analyzed using QuPath v0.2.0-m2 [36] where the cortex for each case was manually annotated as the region of interest (ROI), and the positive thresholds for hematoxylin and DAB were set for each case in a blinded manner. 

Percent positive area was calculated for CD163 and amyloid (NAB228) using the positive pixel count feature under region identification, and annotation measurements of percent area were exported as txt files. For PU.1 nuclei staining, after manual annotation of the cortex and thresholding values of hematoxylin and DAB, a custom script was written and employed to calculate positive cell detection under cell analysis. The results of absolute number of PU.1 positive and negative nuclei were exported as txt files. All traces and annotations were manually re-checked in a blinded fashion to ensure threshold value robustness and accuracy. 

## **Results** 

### **Single‑nucleus RNA sequencing of postmortem human tissue reveals distinct CNS populations** 

Consistent with the proposed biological definition of AD [37] and due to the known variability of AD neuropathology from region to region, human dorsolateral prefrontal cortex tissue specimens were scored neuropathologically for amyloid and tau pathologies as an “AT” score (Table S1) to obtain a series of annotated tissues with variable AD neuropathology. Cases were also genotyped for _APOE_ and _TREM2_ risk variants. Nuclei were isolated from 15 cases for snRNA-seq using the 10 × Genomics platform (Fig. 1a). 131,239 single-nuclei gene expression profiles were generated, with a median of 850 genes and 1445 transcripts per nucleus (Fig. S1). A novel machine-learning method known as deep-embedding algorithm for single-cell clustering (DESC) [38] was utilized to ensure accurate clustering through iterative learning. After serial clustering at various resolution parameters (Fig. S2), seven cell type clusters emerged at the optimum DESC resolution allowing for accurate classification of nearly all nuclei ( _n_ = 122,606; Fig. 1b, left). Nuclei from each case were admixed with each other within cell clusters (Fig. 1b, right), demonstrating that DESC removes batch effect and technical variability artifacts. Known cell-type-specific markers were used to annotate clusters allowing for identification of microglia, excitatory neurons, inhibitory neurons, astrocytes, oligodendrocytes, oligodendroglial precursors, and endothelial cells (Fig. 1c, Fig. S3, and Table S3). Tissues with neurofibrillary 

1 3 

Acta Neuropathologica (2020) 140:477–493 

484 

**Fig. 1  a** Schematic of the analysis pipeline. **b** The left figure is a t-distributed stochastic neighbor embedding (t-SNE) projection of all cells ( _n_ = 122,606 from 15 brains) after quality control filtering (Table S2 and S3): _Microglia_ ( _Mic_ ); _Excitatory neuron_ ( _Ex_ ); _Inhibitory neuron_ ( _In_ ); _Astrocytes_ ( _Ast_ ); _Oligodendroctyes_ ( _Oli_ ); _Oligodendrocyte progenitor cells_ ( _Opc_ ); _Endothelial_ ( _End_ ) _._ The right figure is a t-SNE plot colored by 15 samples. **c** Expression feature plots of known cell type-specific marker genes. **d** The proportions of neurons (excitatory and inhibitory neurons), astrocytes, and microglia across cases without or with AD neurofibrillary degeneration 



<!-- Start of picture text -->
a<br>Neuropathologic  Genotype<br>Verification Data<br>@2 a"<br>Human Brain Tissue<br>Single Nuclei Single Nucleus Bioinformatics Microscopic<br>Suspension RNA-Seq Validation<br>b<br>Cell Types Individuals<br>Astrocytes<br>Endothelial 1<br>Cells 2<br>3<br>4<br>5<br>6<br>Excitatory  Oligodendrocytes 78<br>Neurons 9<br>Inhibitory Neurons 1011<br>Le, &&, 12<br>13<br>OligodendrocyteProgenitor Cells Microglia 1415<br>(OPCs)<br>wie Ufeye<br>c d<br>Microglia Excitatory Inhibitory 1.0<br>Neurons Neurons<br>TYROBP APOE GRIN1 GAD1 0.8<br>0.6<br>0.4<br>Astrocytes Oligodendrocytes OPCs Endothelial Cells 0.2<br>GFAP SOX10 VCAN FLT1<br>0.0<br>. & we wee |<br>nonAD AD<br>Neurons<br>Astrocytes<br>wee Wp foe : Microglia<br>Cell Type Proportion<br><!-- End of picture text -->

degeneration (A+T+) demonstrated fewer neurons with a concomitant expansion of reactive glia relative to tissues without neurofibrillary tangles (A+T− or A−T−; Fig. 1d and Fig. S4). 

### **Transcriptional, pathologic, and genotypic heterogeneity in microglial subpopulations** 

DESC was used to subcluster the 3982 microglia which revealed four microglial subpopulations along with three smaller, separate clusters (Fig. 2a and Table S4). The smaller clusters showed both microglial transcripts and oligodendroglial, astrocytic, or neuronal transcripts, respectively. This 

might be attributed to artefactual instances of sequencing two nuclei formed from nuclei fusion during homogenization or library generation and not from the presence of hybrid cell types such as immune oligodendroglia (Fig. S5) [27]. The majority of the remaining nuclei ( _n_ = 2773) comprising the four microglial subclusters were designated based on pathologic characterization or differentially expressed genes (DEGs). One microglial subcluster expressed high levels of the canonical homeostatic marker _CX3CR1_ and was associated with normal tissues (A−T− pathologic classification) and thus designated as homeostatic microglia (Fig. 2a and Data S1–S2). Another cluster designated as motile microglia showed a modest number of uniquely upregulated DEGs 

1 3 

Acta Neuropathologica (2020) 140:477–493 

485 



<!-- Start of picture text -->
a<br>Cell type AT score TREM2 APOE<br>tee ; eee: oats ] wd rar i BIB<br>2 98:-Homeostatic pe oA dT- pyet wr bes 93/E4<br>b Motile vs Homeostatic ARM vs Homeostatic | Dystrophic vs Homeostatic<br>35 onan 50:<br>23 vy 0 2 3 2yg 40.<br>425 225 ane a omens<br>z res i B 30 one<br>210 ea 2 jo] scomonie Py 2 snare wan «'$<br>B 5 | et cag ” ey  5 tte ge B1 0) oe<br>ol 7. neti B e of ° ate<br>1 0 5 oO 5 10- 1 0 5 oO 5 10, “10 5S oO 5 10,<br>log2 fold change log2 fold change og2 fold change<br>c<br>Homeostatic Motile ARM Dystrophic<br>; are ae<br>a [eu eas ae =<br>eer ae eee mg eS ica ia<br>aii = = al<br>d e f<br>ge TREM2WT TREM2 R47H<br>jg = §8 10080; 10080 10080:.<br>%Sa 6040 4060 4060:.<br>© 20. 20 20.<br>& 0 0 0.<br>A T. AgT - Atte EES ES/E4 AMT . AGT+<br>i Homeostatic GE Motile GE ARM Gil Dystrophic<br><!-- End of picture text -->

**Fig. 2** Microglia subclusters are unique by pathologic characterization, differentially expressed genes, genotype, or co-expression network analysis. **a** t-SNE projections of microglia subpopulations additionally colored by cell type, AT score, _TREM2_ R47H genotype, and _APOE_ genotype. **b** Differentially expressed genes (DEGs) between subpopulations: motile vs homeostatic, ARM vs homeostatic, and dystrophic vs homeostatic. The genes in red are upregulated and those in blue are downregulated. Gene markers of interest per subcluster are highlighted with boxes. **c** Co-expression modules for each microglia subtype depicting gene–gene co-expression networks, colored by the strength of the gene–gene connection ranging from none (white) to strong (red). Intervening Sankey plots depict the flow of gene clusters from one subtype to the next, wherein the width 

demonstrates the magnitude of flow. Only major flows with more than 12 genes are plotted. **d** Bar plots of the differing microglia subpopulations (homeostatic, dystrophic, motile, and ARM) in _TREM2_ WT cases with varying amyloid and tau pathology (AT scores A−T−, A+T−, and A+T+; _n_ = 2, 4, and 5, respectively; Fisher’s exact test performed for each pair-wise comparison) or **e** separated by _APOE_ alleles, matched for pathology ( _n_ = 2 for E3/E3 and _n_ = 6 for E3/E4; Fisher’s exact test performed for ARM proportion calculation). **f** Cell type proportions in _TREM2_ R47H variant cases only, subdivided by pathologic classification (Fisher’s exact test performed for ARM proportion calculation compared to _TREM2_ WT A+T+ cases). Note that only one case with the _TREM2_ R47H variant and an A+T− score was available 

in comparison to the homeostatic population (Fig. 2b and Data S1), some of which are associated with cell motility, actin remodeling, and extracellular matrix remodeling ( _ARHGAP15, ARHGAP24, BMP2K, CSGALNACT1,_ 

_FGD4, FOXP1, N4BP2L2,_ and _USP39_ ). In contrast, the final two microglial subclusters significantly overexpressed pro-inflammatory related genes ( _C1QA, C1QB, FCGBP, FCGR1A, PAG, SKAP2, SLC11A1,_ and _SPP1_ ). One of these 

1 3 

Acta Neuropathologica (2020) 140:477–493 

486 

clusters was designated dystrophic microglia (Fig. 2b) based on the marked expression of _FTL_ and _FTH1_ (Data S1–S2), which are known markers of dystrophic microglia [39, 40]. By gene-ontology enrichment analyses, dystrophic microglia are characterized by alterations in mRNA and RNA catabolism, SRP-dependent co-translational protein targeting to the membrane, nuclear transcription, translation, and transport (Fig. S6 and Data S3). The final microglial subcluster was designated amyloid-responsive microglia (ARM) as they were associated with the A+T− pathologic classification (Fig. 2a). Compared to homeostatic microglia, the highest upregulated DEG was _CD163_ , a hemoglobin–haptoglobin receptor involved with both iron metabolism and inflammation, which was unique to this subcluster (Fig. 2b) [41]. Using gene-ontology enrichment analyses, over-represented terms for ARM were associated with responses to and sensing of stress, oxidation, and extracellular stimuli with concomitant regulation of immune system and cellular processing, while under-represented terms associated with locomotion, cell migration, secretion, and localization (Fig. S6, Data S3–S4). Together, the DEG and gene-ontology enrichment analyses suggest that ARM are potentially stationary sensors of the environment and are primed to elicit an activated immune response. 

To further validate these microglial subclusters, coexpression analysis was performed. Metacells obtained by combining statistically similar single nuclei (~ 50 nuclei per metacell) were used to create co-expression networks using a modified cell-specific network (CSNs) algorithm based on 477 significant DEGs obtained by ANOVA (Data S5) [29, 30]. Pairwise comparison of CSNs from homeostatic, motile, ARM, and dystrophic microglia using multivariate data change point tests showed significant differences in CSNs between all subtypes (Table S5). To visualize these significant alterations, Sankey plots were constructed to show the flow of co-expression gene modules between co-expression matrices from each microglial subtype from homeostatic to motile, ARM, and dystrophic (Fig. 2c). These results further confirmed the distinct gene expression patterns among the four microglial subclusters. 

Microglial subcluster proportions were then determined in relation to pathologic classification and genotype. In _TREM2_ wild-type cases, homeostatic microglia predominated in A−T− cases, while dystrophic microglia were exclusively seen, albeit in limited proportions, in A+T− and A+T+ cases (Fig. 2d). Interestingly, ARM were significantly increased in A+T− cases (77.5%) compared to A−T− cases (7.8%; Fisher’s exact test, OR 40.53, 95% CI 23.58–73.71, _P_ value < 0.0001). Moreover, ARM were significantly reduced A+T+ cases (25.7%) compared to A+T− cases (Fisher’s exact test, _P_ value < 0.0001, OR 0.101, 95% CI 0.082–0.124) (Fig. 2d). Conversely, motile microglia were the major population in A+T+ cases, suggesting that the presence of neurofibrillary 

degeneration is associated with a shift in microglial response. To further analyze _TREM2_ WT cases, microglial subcluster proportions were also stratified by _APOE_ genotype and matched for pathology (Fig. 2e). ARM cells composed 61.2% of the microglial population in _APOE_ E3/E3 cases and were significantly reduced to 45.5% in _APOE_ E3/E4 cases (Fisher’s exact test, OR 0.528, 95% CI 0.435–0.641, _P_ value < 0.0001), suggesting that _APOE_ risk genotypes are associated with a reduced proportion of ARM microglia. Similarly, _TREM2_ R47H cases, irrespective of pathologic classification, exhibited a relative paucity of ARM cells (15.0%) compared to _TREM2_ WT A+T+ cases (Fisher’s exact test, OR 0.509, 95% CI 0.381–0.676, _P_ value < 0.0001,) (Fig. 2f). Overall, microglial subcluster proportions appear to shift in response to amyloid and tau pathologies and are modified by genotype, most notably a reduction of ARM in cases with _APOE_ E4 and _TREM2_ R47H risk genotypes. 

### **Branched microglial transcriptional trajectory** 

To evaluate whether the clusters show discrete transcriptional fates, trajectory reconstruction and pseudotime analyses were performed using Monocle 3 [33, 42, 43]. The microglial cells were aligned to a highly branched trajectory, with the main branch emanating from the homeostatic cluster and diverging into either motile microglia or ARM (Fig. 3a). Dystrophic microglia were found as an end state to the ARM (Fig. 3a). The nodal point and divergence of transcriptional trajectories between microglial subtypes appeared to be related to underlying neuropathologic classification and genotype as the motile microglia trajectory was associated with A+T+ pathology, _TREM2_ R47H, and _APOE_ E4. In contrast, the ARM/Dystrophic trajectory was associated with A+T− pathology, wild-type _TREM2_ , and _APOE_ E3. Thus, human microglia may respond to different underlying AD neuropathologies in a complex and nonlinear fashion, somewhat different from single-cell RNA sequencing analyses performed in AD mouse models [14]. To validate these findings, a separate trajectory analysis using partition-based graph abstraction (PAGA) [44] was performed, which showed similar branched trajectories and associations (Fig. S7). 

### **Putative AD risk gene expression in microglial subpopulations** 

To explore whether expressions of AD risk variants were associated with microglial phenotypes, expressions of putative AD risk genes identified from genome-wide association studies were examined when grouping microglia by subcluster or pathology (Fig. 3b) [9, 10, 35]. Putative AD risk genes were upregulated in a discrete, often non-overlapping fashion by subcluster (Fig. 3b, left) and by pathology (Fig. 3b, 

1 3 

Acta Neuropathologica (2020) 140:477–493 

487 



<!-- Start of picture text -->
Fig. 3  a  Uniform Manifold  a Subclusters b ceLFt um e on<br>Approximation and Projection<br>(UMAP) visualization of the microglia cell trajectory colored  a etOBE con a a ournamer e rel<br>by subclusters, estimated<br>pseudotime, AT score,  TREM2 a | oeRee RE son y i merec |<br>R47H and  APOE  genotype.<br>b  Heatmap of putative AD<br>risk genes across microglia  5) a ) eeBereceesseam wroropcm .n I rrwo oval n<br>subpopulations (left) and AT<br>score (right) 4 2 sia.0 2 MEFeC-ASt.mane nt |. aawo n)||<br>uMaet C o |<br>Pseudotime AT score mse . ma y oon||<br>=0-5 10 15 @AsT+ @ AIT. @ AT ‘ADAM10co r« a | on o<br>eS ife |<br>2 af ‘gee 2 ae occCSE anawera ar ||| | Mo n)a<br>2 eae 2] erences KANSLI + Be vo w SE<br>aa aiiumarr ~ 4 2 agmari0 2 ‘AP003086.2RBFOX?cu .« | ev ensTREM2a rcri<br>oa eM na a e n Preis  | som o<br>ae ; ve r o fen | |<br>2 es o o | Me e l<br>J See 2 so ae C e mom ! i |<br>o R © | a ee ee Se<br>4 2 0 2 4 2 6 3 »<br>umaPt uMart beee8sa<br><!-- End of picture text -->

right). ARM demonstrated the greatest-fold changes for risk genes _BIN1_ , _CELF1_ , and _MS4A6A_ , wherein the _MS4A_ gene cluster was recently shown to be a key genetic modulator of soluble TREM2 in the CSF [45]. 

### **Reduced ARM response in** **_APOE_ E4 and** **_TREM2_ R47H cases** 

Because AD risk genes _APOE_ and _TREM2_ have been suggested to attenuate microglial responses to pathology, the effects of _APOE_ and _TREM2_ on microglial phenotype, specifically ARM, were examined histopathologically in an expanded cohort of cases of neuropathologically defined AD versus non-AD tissues (Table S1) [14, 21, 22, 46, 47]. Immunohistochemical markers for each microglial subpopulation were explored using a list of statistically significant (adjusted _P_ value < 0.05) DEGs generated for each subcluster (Fig. S6). The known homeostatic microglial gene _CX3CR1_ showed a statistically significant (adjusted _P_ value 0.001) 1.8 log2-fold change over ARM. CX3CR1 immunohistochemistry stained highly branched, ramified homeostatic microglia, similar to microglia from neurologically 

normal cases stained for the pan-microglial marker, Iba-1 (Fig. 4a, b). For motile microglia, _FGD4_ showed a 1.1 log2-fold change over homeostatic microglia (adjusted _p value_ 0.04) and stained microglia with amoeboid to unipolar and bi-polar processes and larger cell bodies (Fig. 4c) in AD human brain tissue. The scavenger receptor gene _CD163_ demonstrated a 5.1 log2-fold change over homeostatic microglia (adjusted _P_ value 2.48 × 10–7) in ARM cells versus homeostatic microglia, and IHC staining for CD163 showed clustered, amoeboid appearing microglia in AD human brain tissues (Fig. 4d). Finally, the ferritinlight chain gene _FTL_ showed a 3.9 log2-fold change in dystrophic microglia over homeostatic microglia (adjusted _P_ value 2.82 × 10–50). Immunohistochemistry in AD human brain tissues for ferritin-light chain demonstrated dystrophic microglia with a hypertrophied cell body and beaded processes as previously described [39] (Fig. 4e). Importantly, these four microglial markers appeared to label distinct, largely non-overlapping populations of microglia. Moreover, in normal (A−T−) human brain tissue, only very rare FGD4-positive cells were seen (~ 2–3 per case), and 

1 3 

Acta Neuropathologica (2020) 140:477–493 

488 



<!-- Start of picture text -->
a b c d e<br>Pan-microglia (Iba1) Homeostatic (CX3CR1) Motile (FGD4) ; ARM (CD163) Dystrophic (FTL)<br>See<br>Ve e ‘<br>aan G av — a 7<br>f g i 0.4<br>Iba1 CD163 TREM2  WT<br>TREM2  R47H<br>0.3<br>0.2<br>0.1<br>0.0<br>WT  WT  WT  R47H R47H R47H<br>E3/E3 E3/E4 E4/E4 E3/E3 E3/E4 E4/E4<br>h j<br>Amyloid Estimate Std. Error t-value Pr(>|t|)<br>CD163 (Intercept) 0.2572 0.0577 4.457 6.08x10 -05 ***<br>TREM2  R47H -0.0977 0.0132 -7.417 3.70x10 -09 ***<br>APOE  E3/E4 -0.0615 0.0144 -4.262 0.0001 ***<br>APOE  E4/E4 -0.1025 0.0163 -6.296 1.49x10 -07 ***<br>Sex male 0.0055 0.0139 0.394 0.6953<br>Age -0.0011 0.0007 -1.485 0.1451<br>k l m<br>4 WT E3 4 E3 TREM2  WT 4 E4 TREM2  WT<br>E4 TREM2  R47H TREM2  R47H<br>3 3 3<br>2 2 2<br>1 1 1<br>0 0 0<br>0 5 10 15 20 0 5 10 15 20 0 5 10 15 20<br>Amyloid (% area) Amyloid (% area) Amyloid (% area)<br>CD163:Amyloid Ratio<br>CD163 (% area) CD163 (% area) CD163 (% area)<br><!-- End of picture text -->

**Fig. 4** CD163 + ARM are associated with amyloid plaques and show decreased expression with _TREM2_ R47H and _APOE_ E4 allele. **a** Panmicroglial marker Iba-1 stains microglia with a small cell body and highly ramified, branched processes in an adult brain without amyloid or tau pathology, and **b** homeostatic marker CX3CR1 highlights similar features in microglia, although astrocytes were also stained. In AD brains, **c** motile marker FGD4 highlights microglia with bi-polar processes and hypertrophic cell bodies, **d** ARM marker CD163 shows clustered, amoeboid microglia, and **e** FTL highlights dystrophic microglia with hypertrophic cell bodies and beaded processes. **f** Iba-1 staining shows clustered, amoeboid microglia and intervening evenly- 

dispersed microglia in neocortex of AD brain, while **g** CD163 highlights only clustered microglia. **h** CD163 + ARM (brown) co-localize with beta-amyloid plaques (pink) in AD brain. **i** CD163:amyloid ratios are decreased in cases with the _TREM2_ R47H variant and _APOE_ E4 allele. **j** Multiple linear regression model shows a significantly decreased CD163:amyloid ratio in **k** _TREM2_ WT cases with the _APOE_ E4 allele versus E3/E3. When matched for _APOE_ allele, cases with the _TREM2_ R47H variant showed a consistently decreased ARM:amyloid ratio in **l** _APOE_ E3/E3 cases and **m** _APOE_ E3/E4 cases. _***P_ < 0.001. Images ( **a** – **g** ) white balanced; scale bar, 10 µm 

CD163-positive staining was limited to perivascular macrophages and negative in microglia (Fig. S8). 

In human AD brain tissues, CD163 was a specific marker for ARM when compared to the pan-microglial marker 

Iba-1 (Fig. 4f, g). CD163-positive ARM were seen exclusively associated with beta-amyloid plaques in contrast with homeostatic, motile, and dystrophic microglia, which were typically not associated with beta-amyloid plaques (Fig. 4h). 

1 3 

Acta Neuropathologica (2020) 140:477–493 

489 

Mice lacking _Trem2_ show a limited response to beta-amyloid plaques [14]. Moreover, _Apoe_ deletion has been suggested to reduce microglial reactivity to amyloid [21, 22]. Thus, we tested whether _TREM2_ R47H and _APOE_ E4 genotypes were associated with a reduction of a specific microglial subpopulation in AD human tissues. 48 AD cases with varying _TREM2_ and _APOE_ genotypes (Table S1) were immunostained for CX3CR1, FGD4, FTL, CD163, amyloid, and PU.1 (Table S6). Total microglia remained similar across cases, although sex-dependent differences in total microglia numbers were seen (Fig. S9). While markers for homeostatic and motile microglia did not reveal appreciable differences between cases, CD163 showed marked differences between genetic subgroups and were further analyzed using quantitative analysis of digitized histologic images. To measure the amount of ARM per plaque, a ratio of the percent area occupied by ARM versus percent area occupied by beta-amyloid was calculated for each case. ARM:amyloid ratios in _TREM2_ R47H cases were significantly reduced compared to _TREM2_ WT cases (Fig. 4i, j), suggesting that the _TREM2_ R47H genotype was associated with an impaired microglia response to amyloid. Moreover, _APOE_ genotype manifested the same effect as there was a step-wise reduction in ARM per plaque with the addition of each _APOE_ E4 allele (Fig. 4i, j). 

To visualize this relationship between ARM and amyloid, ARM (% area) was plotted as a function of amyloid (% area) (Fig. 4k–m). A decreased amount of ARM to amyloid burden was seen in _APOE_ E4 cases versus _APOE_ E3, suggesting that _APOE_ E4 attenuates the ARM response to amyloid (Fig. 4k). Similarly, there was a mitigated ARM response in _TREM2_ R47H versus WT cases when controlled for _APOE_ genotype, whether _APOE_ E3 (Fig. 4l) or _APOE_ E4 (Fig. 4m). These data suggest that both _APOE_ E4 and _TREM2_ R47H variants are associated with a dampened ARM response to beta-amyloid plaques, raising the possibility that _APOE_ and _TREM2_ risk genotypes may confer risk for AD by down-modulation of the ARM response. 

## **Discussion** 

The neuroimmune landscape in AD is complex, with mounting evidence demonstrating how glial cells, particularly microglia, play a key role in disease [48, 49]. Whether the microglial response is harmful, helpful, or both during disease progression remains unclear. Using an unbiased snRNA-seq approach and a novel bioinformatics pipeline DESC, which utilizes a machine-learning algorithm to perform iterative clustering, to study human brain tissue, we show distinct cell populations within the human brain. After subclustering the microglia, four microglial populations emerged with distinctive transcriptional, pathologic, and genotypic profiles, suggesting heterogeneity in microglial 

subpopulations. Among these subpopulations was ARM, an amyloid-responsive microglial subpopulation expressing CD163. Through differential expression analysis, coexpression module analysis, and trajectory reconstruction techniques, ARM was found to be a branch of homeostatic microglia, distinct from motile microglia, another reactive subpopulation. Moreover, the ARM response was reduced in human brain tissues with _APOE_ E4 and _TREM2_ R47H variants, demonstrating that AD risk genes appear to limit the CD163-positive ARM population in human disease. 

Microglial heterogeneity has long been documented in the literature and has been characterized on morphologic, immunohistochemical, and functional levels [50–52]. To date, a few studies utilizing single-cell or single-nucleus RNA sequencing of human tissue have shown the granularity of the microglial response in AD, particularly to betaamyloid deposition. Here, we demonstrate the capability of resolving distinct CNS populations in postmortem human brain which we validate neuropathologically with a wellcharacterized series of human brain autopsy cases, allowing for a better understanding of microglia population dynamics in AD. For example, snRNA-seq of human tissues has demonstrated sexually dimorphic cellular responses in AD [22, 53–55]. Due to the known sexual dimorphism of microglia, we chose to focus our snRNA-seq analysis on male cases. However, we do corroborate that there is a sexually dimorphic microglial response in AD in our larger immunohistochemistry validation cohort which included both male and female cases (Fig. S8). Similar to another recent snRNA-seq study in human AD tissue, we show the loss of neurons with concomitant gliosis in AD brain compared to normal cases [56]. However, we did not observe the same _IRF8_ -driven reactive phenotype or a generalized downregulation of metal-ion homeostasis. Rather by utilizing DESC, we were able to obtain a finer resolution of microglia subpopulations consisting of four key microglia subpopulations: homeostatic, motile, ARM, and dystrophic. DESC is an unsupervised deep-embedding algorithm for single-cell or singlenucleus clustering. By allowing for machine-learning-based iterative clustering and providing a probability for each cell or nucleus determining the confidence of cluster assignment, it provides a way to remove technical artifacts like batch effect and also allows for high-fidelity clustering [38]. 

The homeostatic subpopulation demonstrated _CX3CR1_ as a statistically significant upregulated differentially expressed gene, while other homeostatic markers such as _TMEM119_ and _P2RY12_ were not significant in our study, perhaps due to the sparsity of data inherent to snRNA-seq. Potential markers for the other microglial subpopulations were identified based on DEGs ( _FGD4_ , _FTL_ , and _CD163_ for motile, dystrophic, and ARM, respectively) and examined in an expanded autopsy cohort. ARM are characterized by their specific staining for CD163, a transmembrane scavenger 

1 3 

Acta Neuropathologica (2020) 140:477–493 

490 

receptor that is part of the scavenger receptor cysteine-rich (SRCR) domain family [57, 58]. While CD163 is mostly known as a scavenger receptor for hemoglobin–haptoglobin complexes and aids in receptor-mediated endocytosis after hemorrhage, it has a wide variety of immunoregulatory functions including, but not limited to, an innate immune sensor of bacteria, receptor for TNF-like weak inducer of apoptosis, and an attachment point for a number of viruses [59, 60]. Moreover, its soluble form may play a role in opsonizing bacteria to aid in phagocytosis [61]. While in neurologically normal postmortem human brain tissue, CD163 staining is limited to perivascular macrophages as seen in our results and observed in other studies, it has been shown to be upregulated in microglia in disease states such as Alzheimer’s disease, Parkinson’s disease, multiple sclerosis, HIV encephalitis, SIV encephalitis, and traumatic brain injury [62–64]. In human AD tissue, CD163-positive microglia have been shown in close apposition to beta-amyloid plaques, particularly in neuritic plaques, and demonstrated increased expression of CD68, a lysosomal marker, suggesting increased phagocytosis [63]. Though the mechanism remains unclear, ARM may act as a defense against beta-amyloid accumulation through barrier formation and increased phagocytosis. 

A heterogenous microglial response to AD neuropathologic inclusions has been seen in mice. Reactive mouse microglial populations, termed variably disease-associated microglia (DAM), microglial neurodegenerative phenotype (MGnD), or activated response microglia, are conceptually similar to the ARM described here in that they all appear to be associated with beta-amyloid plaques [14, 22, 46]. However, when comparing differentially expressed genes in these microglia subtypes and ARM, most genes did not overlap between subclusters with only _SPP1_ shared between all subclusters and ARM (Fig. S10). Overall, ARM DEGs overlapped the most with MGnD, but still only sharing genes _APOE_ , _SPP1_ , and _TLR2_ (Fig. S10). Osteopontin, the protein encoded by _SPP1_ , is a potential marker for activated microglia and macrophages [65]. Moreover, in various rodent models, secreted osteopontin acted as an opsonin for apoptotic cellular debris, ultimately facilitating increased phagocytosis [66]. 

Despite these differences between human and mouse microglial responses, activated mouse microglia and human ARM do share some similarities including the increased expression of APOE. Microglia have been demonstrated to express APOE protein in both mouse and human microglia, particularly in plaque-associated microglia [67–73]. In contrast, we observed TREM2 expression to be relatively decreased in ARM [74]. Although TREM2 protein expression is increased in AD, TREM2 protein levels do not correlate with amyloid plaque accumulation [74]. Rather, increased expression of TREM2 is frequently seen 

in microglia not associated with amyloid plaques but in close relation to tau positive dystrophic neurites [74]. Notably, many microglial genes including _APOE_ , _TREM2_ , and even the homeostatic microglial marker, _CX3CR1_ , appear to demonstrate graded expression changes upon activation. In contrast, CD163 appeared to be remarkably binary in terms of its expression, being essentially absent in microglia from neurologically normal controls and in non-plaque-associated microglia. 

Several recent studies have examined the relationship between _Apoe_ , _Trem2_ , and microglia, predominantly in murine models [14, 21, 22, 46, 54, 56]. scRNA-seq analysis of _Apoe_ knockout in AD amyloid mouse models has shown reduced numbers of activated response microglia, suggesting that _Apoe_ attenuates the microglial response to betaamyloid in mice [22]. A similar reduction was seen on a histological level in fibrillar plaque-associated microgliosis in _Apoe_ -deficient mice with AD amyloid pathology [21]. Correspondingly, by identifying a specific marker of ARM, our study found that the anti-amyloid microglial response was reduced according to _APOE_ E4 in a step-wise fashion: cases with either one or two copies of _APOE_ E4 demonstrated a reduced response to beta-amyloid when compared to _APOE_ E3. Thus, the human ARM response, while demonstrating some transcriptomic differences relative to mouse activated response microglia, appears to be similarly influenced by _APOE_ in the setting of beta-amyloid deposition. 

snRNA-seq of AD human tissue has also shown an overall decreased expression of genes related to microglial activation in _TREM2_ R47H cases without identifying a specific microglial subpopulation that is related to AD risk [56]. We further refine our understanding of the cellular responses in human AD tissues by showing that _TREM_ 2 R47H is associated with a reduction in a specific subpopulation of ARM rather than a generalized loss of microglial reactivity [56]. Moreover, using co-expression module analysis and trajectory reconstruction, the relationships between the human microglial subpopulations, particularly reactive populations, were found to be branched, rather than linear. This differs from the trajectory seen in murine DAM populations where stages of microglial activation in 5xFAD mice were sequential, with the final stage dependent upon _TREM2_ activation (i.e., stage 2 DAM). We found that the _TREM2_ R47H AD risk variants are associated with a shift in microglial phenotype from ARM to motile, and that the ARM and motile microglia appear to represent distinct activation phenotypes emanating from homeostatic microglia. While ARM are conceptually similar to stage 2 DAM, the branched and complex subpopulation trajectory of human microglia suggests that the innate immune response is complicated and heterogeneous, related to underlying pathology and genetics. 

A limitation of this study is its correlative nature where we assume that microglia are responding to amyloid due 

1 3 

Acta Neuropathologica (2020) 140:477–493 

491 

to their spatial proximity to each other. Overall, the ARM response appears as one facet of the microglial response in AD and is closely associated with beta-amyloid plaques. Furthermore, the ARM response is reduced in the setting of sporadic AD genetic risk variants such as _TREM2_ R47H and _APOE_ E4. While it is plausible that the ARM response to beta-amyloid plaques is protective, the precise mechanism remains unclear. However, the reduction of beta-amyloid plaque-associated microglia resulted in increased neuronal dystrophy, suggesting that these plaque-associated microglia may be protective against downstream pathologic processes [47, 75]. 

The beta-amyloid cascade hypothesis faces scrutiny due to the failure of some beta-amyloid targeted therapeutics [76, 77]. However, it remains important to continue to examine how beta-amyloid deposition affects cellular phenotypes, particularly in the context of neuroinflammation. This study suggests that the disarming of an activated microglial subpopulation, ARM, may be associated with enhanced risk for AD, indicating that potential immunomodulatory therapeutics may need to discern between protective and deleterious effects of the activated microglial response. 

**Author contributions** EBL, ATN, and ML designed and conceived of the experiments. ATN and JA performed the experiments. KW, GH, ZM, XW, DC, KR, and ML performed bioinformatics analysis. ES and VMV performed genotype analysis. ATN and EBL wrote the manuscript and all authors edited and approved of the final manuscript. 

**Funding** National Institutes of Health Grants R01NS095793 (EBL), R56AG063344 (EBL), P30AG010124 (EBL), T32AG000255 (ATN), R01GM108600 (ML), R01GM125301 (ML), R37MH057881 (KR), University of Pennsylvania Institute on Aging Pilot Grant (ML). 

**Data and materials availability** All data are available in the main text or the supplementary materials, or are available upon request. 

### **Compliance with ethical standards** 

**Conflict of interest** Authors declare no competing interests. 

## **References** 

1. Disease GBD, Injury I, Prevalence C (2016) Global, regional, and national incidence, prevalence, and years lived with disability for 310 diseases and injuries, 1990–2015: a systematic analysis for the Global Burden of Disease Study 2015. Lancet (Lond, Engl) 388(10053):1545–1602 

2. Glenner GG, Wong CW (1984) Alzheimer’s disease: initial report of the purification and characterization of a novel cerebrovascular amyloid protein. Biochem Biophys Res Commun 120(3):885–890 

3. Scheff SW, Price DA (1993) Synapse loss in the temporal lobe in Alzheimer’s disease. Ann Neurol 33(2):190–199 

4. Terry RD et al (1991) Physical basis of cognitive alterations in Alzheimer’s disease: synapse loss is the major correlate of cognitive impairment. Ann Neurol 30(4):572–580 

5. Thal DR et al (2002) Phases of Aβ-deposition in the human brain and its relevance for the development of AD. Neurology 58(12):1791–1800 

6. Efthymiou AG, Goate AM (2017) Late onset Alzheimer’s disease genetics implicates microglial pathways in disease risk. Mol Neurodegener 12(1):43 

7. Guerreiro R et al (2012) TREM2 variants in Alzheimer’s disease. N Engl J Med 368(2):117–127 

8. Jonsson T et al (2012) Variant of TREM2 associated with the risk of Alzheimer’s disease. N Engl J Med 368(2):107–116 

9. Kunkle BW et al (2019) Genetic meta-analysis of diagnosed Alzheimer’s disease identifies new risk loci and implicates Abeta, tau, immunity and lipid processing. Nat Genet 51(3):414–430 

10. Lambert JC et al (2013) Meta-analysis of 74,046 individuals identifies 11 new susceptibility loci for Alzheimer’s disease. Nat Genet 45(12):1452–1458 

11. Neu SC et al (2017) Apolipoprotein E genotype and sex risk factors for Alzheimer disease: a meta-analysis. JAMA Neurol 74(10):1178–1189 

12. Sims R et al (2017) Rare coding variants in PLCG2, ABI3, and TREM2 implicate microglial-mediated innate immunity in Alzheimer’s disease. Nat Genet 49(9):1373–1384 

13. Kleinberger G et al (2014) TREM2 mutations implicated in neurodegeneration impair cell surface transport and phagocytosis. Sci Transl Med 6(243):243ra86 

14. Keren-Shaul H et al (2017) A unique microglia type associated with restricting development of Alzheimer’s disease. Cell 169(7):1276–1290.e17 

15. Mahley RW (2016) Apolipoprotein E: from cardiovascular disease to neurodegenerative disorders. J Mol Med JMM 94(7):739–746 

16. Kim J, Basak JM, Holtzman DM (2009) The role of apolipoprotein E in Alzheimer’s disease. Neuron 63(3):287–303 

17. Grehan S, Tse E, Taylor JM (2001) Two distal downstream enhancers direct expression of the human apolipoprotein E gene to astrocytes in the brain. J Neurosci 21(3):812–822 

18. Mauch DH et al (2001) CNS synaptogenesis promoted by gliaderived cholesterol. Science 294(5545):1354–1357 

19. Pfrieger FW (2003) Cholesterol homeostasis and function in neurons of the central nervous system. Cell Mol Life Sci 60:1158–1171 

20. Mahley RW, Weisgraber KH, Huang Y (2006) Apolipoprotein E4: a causative factor and therapeutic target in neuropathology, including Alzheimer’s disease. Proc Natl Acad Sci USA 103(5):5644–5651 

21. Ulrich JD et al (2018) ApoE facilitates the microglial response to amyloid plaque pathology. J Exp Med 215(4):1047–1058 

22. Sala Frigerio C et al (2019) The major risk factors for Alzheimer’s disease: age, sex, and genes modulate the microglia response to Aβ plaques. Cell Rep 27(4):1293–1306.e6 

23. Zhao Y et al (2018) TREM2 is a receptor for beta-amyloid that mediates microglial function. Neuron 97(5):1023–1031.e7 

24. Toledo JB et al (2014) A platform for discovery: the University of Pennsylvania Integrated Neurodegenerative Disease Biobank. Alzheimer’s dement 10(4):477–484e1 

25. Wolf FA, Angerer P, Theis FJ (2018) SCANPY: large-scale singlecell gene expression data analysis. Genome Biol 19(1):15 

26. Blondel VD, Guillaume JL, Lambiotte R, Lefebvre E (2008) Fast unfolding of communities in large networks. J Stat Mech Theory Exp 2008(10):P10008 

27. Jakel S et al (2019) Altered human oligodendrocyte heterogeneity in multiple sclerosis. Nature 566(7745):543–547 

28. Mi H et al (2019) Protocol update for large-scale genome and gene function analysis with the PANTHER classification system (v.14.0). Nat Protoc 14(3):703–721 

29. Dai H et al (2019) Cell-specific network constructed by single-cell RNA sequencing data. Nucleic Acids Res 47(11):e62 

1 3 

Acta Neuropathologica (2020) 140:477–493 

492 

30. Baran Y et al (2019) MetaCell: analysis of single-cell RNA-seq data using K-nn graph partitions. Genome Biol 20(1):206 

31. Matteson D, James N (2014) A nonparametric approach for multiple change point analysis of multivariate data. J Am Stat Assoc 109(505):334–345 

32. Liu F et al (2018) Global spectral clustering in dynamic networks. Proc Natl Acad Sci USA 115(5):927–932 

33. Trapnell C et al (2014) The dynamics and regulators of cell fate decisions are revealed by pseudotemporal ordering of single cells. Nat Biotechnol 32:381 

34. Jacomy M et al (2014) ForceAtlas2, a continuous graph layout algorithm for handy network visualization designed for the Gephi software. PLoS ONE 9(6):e98679 

35. Buniello A et al (2019) The NHGRI-EBI GWAS Catalog of published genome-wide association studies, targeted arrays and summary statistics 2019. Nucleic Acids Res 47(D1):D1005–D1012 

36. Bankhead P et al (2017) QuPath: open source software for digital pathology image analysis. Sci Rep 7(1):16878 

37. Jack CR Jr, Bennett DA, Blennow K et al (2018) NIA-AA research framework: toward a biological definition of Alzheimer’s disease. Alzheimers Dement 14(4):535–562. https ://doi.org/10.1016/j. jalz.2018.02.018 

38. Li X, Wang K, Lyu Y et al (2020) Deep learning enables accurate clustering with batch effect removal in single-cell RNA-seq analysis. Nat Commun. 11(1):2338. https ://doi.org/10.1038/s4146 7-020-15851 -3 **(Published 2020 May 11)** 

39. Streit WJ et al (2004) Dystrophic microglia in the aging human brain. Glia 45(2):208–212 

40. Lopes KO, Sparks DL, Streit WJ (2008) Microglial dystrophy in the aged and Alzheimer’s disease brain is associated with ferritin immunoreactivity. Glia 56(10):1048–1060 

41. Kristiansen M et al (2001) Identification of the haemoglobin scavenger receptor. Nature 409(6817):198–201 

42. Cao J et al (2019) The single-cell transcriptional landscape of mammalian organogenesis. Nature 566(7745):496–502 

43. Qiu X et al (2017) Single-cell mRNA quantification and differential analysis with Census. Nat Methods 14:309 

44. Wolf FA et al (2019) PAGA: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. Genome Biol 20(1):59 

45. Deming Y et al (2019) The _MS4A_ gene cluster is a key modulator of soluble TREM2 and Alzheimer’s disease risk. Sci Transl Med 11(505):eaau2291 

46. Krasemann S et al (2017) The TREM2-APOE pathway drives the transcriptional phenotype of dysfunctional microglia in neurodegenerative diseases. Immunity 47(3):566–581.e9 

47. Prokop S, Miller KR, Labra SR et al (2019) Impact of TREM2 risk variants on brain region-specific immune activation and plaque microenvironment in Alzheimer’s disease patient brain samples. Acta Neuropathol 138(4):613–630 

48. Gjoneska E et al (2015) Conserved epigenomic signals in mice and humans reveal immune basis of Alzheimer’s disease. Nature 518(7539):365–369 

49. Heneka MT, Golenblock DT, Latz E (2010) Innate immunity in Alzheimer’s disease. Nat Immunol 16(3):229–236 

50. del Rio-Hortega P (1919) El Tercer Elemento de los Centros Nerviosos. IV. Poder Fagocitario y Movilidad de la Microglía. Bol Soc Esp Biol VIII 1919:154–171 

51. Sierra A, Paolicelli RC, Kettenmann H (2019) Cien Anos de microglia: milestones in a century of microglial research. Trends Neurosci 42(11):778–792 

52. Stratoulias V et al (2019) Microglial subtypes: diversity within the microglial community. EMBO J 38:1–18 

53. Kodama L, Guzman E, Etchegaray JI et al (2020) Microglial microRNAs mediate sex-specific responses to tau pathology. 

   - Nat Neurosci 23(2):167–171. https ://doi.org/10.1038/s4159 3-019-0560-7 

54. Mathys H et al (2019) Single-cell transcriptomic analysis of Alzheimer’s disease. Nature 570(7761):332–337 

55. Zhao N, Ren Y, Yamazaki Y et al (2020) Alzheimer’s risk factors age, APOE genotype, and sex drive distinct molecular pathways. Neuron 106(5):727–742.e6. https ://doi.org/10.1016/j.neuro n.2020.02.034 

56. Zhou Y et al (2020) Human and mouse single-nucleus transcriptomics reveal TREM2-dependent and TREM2-independent cellular responses in Alzheimer’s disease. Nat Med 26:131–142 

57. Gordon S (2001) Homeostasis: a scavenger receptor for haemoglobin. Curr Biol 11(10):R399–R401. https ://doi.org/10.1016/s0960 -9822(01)00218 -4 

58. Sarrias MR, Grønlund J, Padilla O, Madsen J, Holmskov U, Lozano F (2004) The Scavenger Receptor Cysteine-Rich (SRCR) domain: an ancient and highly conserved protein module of the innate immune system. Crit Rev Immunol 24(1):1–37. https ://doi. org/10.1615/critr evimm unol.v24.i1.10 

59. Kristiansen M, Graversen JH, Jacobsen C et al (2001) Identification of the haemoglobin scavenger receptor. Nature 409(6817):198–201. https ://doi.org/10.1038/35051 594 

60. Bover LC, Cardó-Vila M, Kuniyasu A et al (2007) A previously unrecognized protein-protein interaction between TWEAK and CD163: potential biological implications. J Immunol 178(12):8183–8194. https ://doi.org/10.4049/jimmu nol.178.12.8183 

61. Kneidl J, Löffler B, Erat MC et al (2012) Soluble CD163 promotes recognition, phagocytosis and killing of Staphylococcus aureus via binding of specific fibronectin peptides. Cell Microbiol 14(6):914–936. https ://doi.org/10.1111/j.1462-5822.2012.01766 

- .x 

- 62. Galea J, Cruickshank G, Teeling JL et al (2012) The intrathecal CD163-haptoglobin-hemoglobin scavenging system in subarachnoid hemorrhage. J Neurochem 121(5):785–792. https ://doi.org/1 0.1111/j.1471-4159.2012.07716 .x 

63. Pey P, Pearce RK, Kalaitzakis ME, Griffin WS, Gentleman SM (2014) Phenotypic profile of alternative activation marker CD163 is different in Alzheimer’s and Parkinson’s disease. Acta Neuropathol Commun. 2:21. https ://doi.org/10.1186/2051-5960-2-21 **(Published 2014 Feb 14)** 

64. Roberts ES, Masliah E, Fox HS (2004) CD163 identifies a unique population of ramified microglia in HIV encephalitis (HIVE). J Neuropathol Exp Neurol 63(12):1255–1264. https :// doi.org/10.1093/jnen/63.12.1255 

65. Yu H, Liu X, Zhong Y (2017) The effect of osteopontin on microglia. Biomed Res Int 2017:1879437. https ://doi. org/10.1155/2017/18794 37 

66. Shin YJ, Kim HL, Choi JS, Choi JY, Cha JH, Lee MY (2011) Osteopontin: correlation with phagocytosis by brain macrophages in a rat model of stroke. Glia 59(3):413–423. https :// doi.org/10.1002/glia.21110 

67. Mori K, Yokoyama A, Yang L et al (2004) L-serine-mediated release of apolipoprotein E and lipids from microglial cells. Exp Neurol 185(2):220–231. https ://doi.org/10.1016/j.expne urol.2003.10.010 

68. Olah M, Patrick E, Villani AC et al (2018) A transcriptomic atlas of aged human microglia. Nat Commun. 9(1):539. https ://doi. org/10.1038/s4146 7-018-02926 -5 **(Published 2018 Feb 7)** 

69. Polazzi E, Mengoni I, Peña-Altamira E et al (2015) Neuronal regulation of neuroprotective microglial apolipoprotein E secretion in rat in vitro models of brain pathophysiology. J Neuropathol Exp Neurol 74(8):818–834. https ://doi.org/10.1097/NEN.00000 00000 00022 2 

70. Qin S, Colin C, Hinners I, Gervais A, Cheret C, Mallat M (2006) System Xc- and apolipoprotein E expressed by microglia have 

1 3 

Acta Neuropathologica (2020) 140:477–493 

493 

opposite effects on the neurotoxicity of amyloid-beta peptide 1–40. J Neurosci 26(12):3345–3356. https ://doi.org/10.1523/ JNEUR OSCI.5186-05.2006 

71. Rangaraju S, Dammer EB, Raza SA et al (2018) Quantitative proteomics of acutely-isolated mouse microglia identifies novel immune Alzheimer’s disease-related proteins. Mol Neurodegener. 13(1):34. https ://doi.org/10.1186/s1302 4-018-0266-4 **(Published 2018 Jun 28)** 

72. Saura J, Petegnief V, Wu X, Liang Y, Paul SM (2003) Microglial apolipoprotein E and astroglial apolipoprotein J expression in vitro: opposite effects of lipopolysaccharide. J Neurochem 85(6):1455–1467. https ://doi.org/10.104 6/j.1471-4159.2003.01788 .x 

73. Uchihara T, Duyckaerts C, He Y et al (1995) ApoE immunoreactivity and microglial cells in Alzheimer’s disease brain. Neurosci Lett 195(1):5–8. https ://doi.org/10.1016/0304-3940(95)11763 -m 

temporal cortices. Brain Pathol 25(4):469–480. https ://doi. org/10.1111/bpa.12190 

75. Condello C, Yuan P, Schain A, Grutzendler J (2015) Microglia constitute a barrier that prevents neurotoxic protofibrillar Aβ42 hotspots around plaques. Nat Commun. 6:6176. https ://doi. org/10.1038/ncomm s7176 **(Published 2015 Jan 29)** 

76. Mehta D et al (2017) Why do trials for Alzheimer’s disease drugs keep failing? A discontinued drug perspective for 2010–2015. Expert Opin Investig Drugs 26(6):735–739 

77. Hardy J, Selkoe D (2002) The amyloid hypothesis of Alzheimer’s disease: progress and problems on the road to therapeutics. Science 297:353–356 

**Publisher’s Note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

74. Lue LF, Schmitz CT, Serrano G, Sue LI, Beach TG, Walker DG (2015) TREM2 protein expression changes correlate with Alzheimer’s disease neurodegenerative pathologies in post-mortem 

1 3 




---

<!-- source: s00401-023-02620-x.pdf; backend: pymupdf4llm; pages: all -->
# s00401-023-02620-x

Acta Neuropathologica (2023) 146:661 https://doi.org/10.1007/s00401-023-02620-x 

**CORRECTION** 



# **Correction:** **_APOE_ and** **_TREM2_ regulate amyloid‑responsive microglia in Alzheimer’s disease** 

**Aivi T. Nguyen**<sup>**1,7**</sup> **· Kui Wang**<sup>**2,3**</sup> **· Gang Hu**<sup>**2,4**</sup> **· Xuran Wang**<sup>**5**</sup> **· Zhen Miao**<sup>**6**</sup> **· Joshua A. Azevedo**<sup>**1,7**</sup> **· EunRan Suh**<sup>**7**</sup> **· Vivianna M. Van Deerlin**<sup>**7**</sup> **· David Choi**<sup>**8**</sup> **· Kathryn Roeder**<sup>**5,9**</sup> **· Mingyao Li**<sup>**2**</sup> **· Edward B. Lee**<sup>**1,7**</sup> 

Published online: 17 August 2023 

© Springer-Verlag GmbH Germany, part of Springer Nature 2023 

**Correction: Acta Neuropathologica (2020) 140:477–493** https:// doi. org/ 10. 1007/ s00401- 020- 02200-3 

The authors would like to make corrections in Figure S1, Figure S2, Table S2 and Table S4 corresponding to quality control (QC) plots and individual sample numbers where the following sample labels were transposed: 3 and 4; 9 and 13; 11 and 14. These corrections do not alter any of the other reported results or any of the study conclusions. The authors would like to thank David Dai for informing us of these errors and for assisting in generating an updated supplementary file1. 

## **Reference** 

1. Nguyen AT, Wang K, Hu G, Wang X, Miao Z, Azevedo JA et al (2020) APOE and TREM2 regulate amyloid-responsive microglia in Alzheimer’s disease. Acta Neuropathol 140(4):477–493 

**Publisher's Note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

**Supplementary Information** The online version contains supplementary material available at https:// doi. org/ 10. 1007/ s00401- 023- 02620-x. 

The original article can be found online at https:// doi. org/ 10. 1007/ s00401- 020- 02200-3. 

- Mingyao Li mingyao@pennmedicine.upenn.edu 

- Edward B. Lee 

   - edward.lee@pennmedicine.upenn.edu 

- 1 Translational Neuropathology Research Laboratory, Department of Pathology and Laboratory Medicine, Perelman School of Medicine, University of Pennsylvania, 613A Stellar Chance Laboratories, 422 Curie Blvd, Philadelphia, PA 19104, USA 

- 2 Department of Biostatistics, Epidemiology and Informatics, Perelman School of Medicine, University of Pennsylvania, 213 Blockley Hall, 423 Guardian Drive, Philadelphia, PA 19104, USA 

- 3 Department of Information Theory and Data Science, School of Mathematical Sciences and LPMC, Nankai University, Tianjin, China 

- 4 School of Statistics and Data Science, Key Laboratory for Medical Data Analysis and Statistical Research of Tianjin, Nankai University, Tianjin, China 

- 5 Department of Statistics and Data Science, Carnegie Mellon University, Pittsburgh, PA, USA 

- 6 Graduate Group in Genomics and Computational Biology, Perelman School of Medicine, University of Pennsylvania, Philadelphia, PA, USA 

- 7 Department of Pathology and Laboratory Medicine, Perelman School of Medicine, University of Pennsylvania, Philadelphia, PA, USA 

- 8 Heinz College of Public Policy and Information Systems, Carnegie Mellon University, Pittsburgh, PA, USA 

- 9 Computational Biology Department, Carnegie Mellon University, Pittsburgh, PA, USA 

Vol.:(0123456789)1 3 


