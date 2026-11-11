# Background: INPP5D perturbation in human iPSC-derived microglia

Source: Chou et al. (2023), Nature Communications 14:7552. DOI 10.1038/s41467-023-42819-w. Methods withheld.

## 1. Question and hypotheses

INPP5D (also called SHIP1) is a myeloid-expressed gene at a locus associated with late-onset Alzheimer's disease (AD) by genome-wide association. It is not known whether the risk variants act through higher or lower INPP5D activity, and mouse studies of reduced microglial INPP5D have given conflicting results. The study asks what the molecular consequences are, in human microglia, of changing INPP5D activity: acutely with a small-molecule inhibitor, chronically by genetic loss of one or both functional copies, and in the other direction by overexpression. Its wider aim is to decide whether microglia in the AD brain behave as though they have more or less INPP5D function.

The authors set out with these expectations and open questions:

- INPP5D expression in the brain is expected to be largely restricted to microglia, and iPSC-derived microglia-like cells (iMGs) are expected to be a usable human model of them.
- Because INPP5D is a negative regulator of PI3K/AKT signalling and its loss dysregulates immune reactivity in peripheral macrophages, reducing its activity in microglia is expected to alter innate immune processes. Which processes was left open; the profiling was described as unbiased.
- An acute, efficient inhibition and a chronic partial reduction may not have the same consequences.
- No direction was assumed for AD: loss-of-function and gain-of-function models were both made so that each could be compared with the disease state.

Deliverables for an analyst holding the data in section 5 (bulk RNA profiles of iMGs only):

- Which genes change in RNA abundance when INPP5D phosphatase activity is acutely inhibited, and which biological processes and signalling pathways those genes represent.
- How genes that define published microglial states (section 7) respond to inhibition, and whether the cells move from one defined state towards another.
- How AD GWAS candidate genes and genes of innate immune signalling respond to inhibition.
- The transcriptional consequences of genetic loss of INPP5D function and of INPP5D overexpression, the pathways each alters, and how the loss and gain models compare with each other.

The comparison with human brain microglia, the cell-level data and the protein-level data that the paper also reports rest on datasets that are not in this deposit (section 5) and are not deliverables here.

## 2. Biological system

- Organism and cells: human. Microglia-like cells (iMGs) differentiated from induced pluripotent stem cells over 40 days, following Abud et al. (2017, Neuron 94:278) and McQuade et al. (2018, Mol. Neurodegener. 13:67) with modifications: haematopoietic progenitors are generated first, then matured in medium with IL-34, TGF-β1 and M-CSF, with CD200 and CX3CL1 added for the last days. Cells were used after day 40.
- iPSC lines: derived from participants of the Religious Orders Study and Rush Memory and Aging Project (ROS/MAP), described in Lagomarsino et al. (2021, Neuron 109:3402). Lines used for RNA profiling are BR01, BR33 and BR24. BR33 is from a male donor who was cognitively normal, had minimal neuritic plaque and tangle burden, and died aged over 90.
- The gene: INPP5D encodes a 145 kDa membrane-associated phosphatase that hydrolyses the 5′-phosphate of phosphatidylinositol (3,4,5)P3, and so opposes PI3K/AKT signalling (Damen et al. 1996; Manning & Toker 2017). Loss-of-function mutations cause myeloproliferative disease; knockout mice show overproliferation of peripheral myeloid cells and early lethality (Kerr 2011).
- Perturbations:
  - 3-alpha-aminocholestane (3AC), described as a selective INPP5D inhibitor with a reported IC50 of 10 µM (Brooks et al. 2010). It was used at 1.25 µM for 6 h, a concentration reported to reduce INPP5D activity in primary mouse microglia (Pedicone et al. 2020). Vehicle was ethanol.
  - CRISPR-Cas9 loss-of-function mutations at the INPP5D locus: heterozygous clones (HET) in the BR33 background, and biallelic loss-of-function clones (KO) in the BR24 background, each with wild-type monoclonal lines that went through the same targeting process.
  - Overexpression (OE): a lentivirus encoding an INPP5D expression cassette, co-delivered with Vpx virus-like particles (Dolan et al. 2023), in BR24 iMGs; controls received an empty lentivirus with the same particles. Cells were transduced on day 42 and harvested 72 h later.

## 3. Experimental design

Four bulk RNA-sequencing experiments on iMG monocultures are described. The paper gives group-level information only; the per-sample assignment has to be read from the sample records of the GEO series.

| Experiment | Genetic background | Groups | Replicates as stated in the paper |
|---|---|---|---|
| Acute inhibition | BR01 and BR33 | 3AC (1.25 µM, 6 h) versus vehicle (ethanol) | 6 per condition |
| Heterozygous loss of function | BR33 | INPP5D HET versus wild-type monoclonal controls | not stated |
| Biallelic loss of function | BR24 | INPP5D KO versus isogenic wild-type | not stated |
| Overexpression | BR24 | INPP5D OE lentivirus versus empty-lentivirus control (72 h) | not stated for sequencing; 4 biologically independent samples per group in the assays run on parallel cultures |

CRISPR clones in the BR33 background (male donor, cognitively normal with low pathology):

| Clone | Editing | Genotype |
|---|---|---|
| 1 | none | wild-type |
| 6 | 7 bp deletion | heterozygous |
| 7 | 10 bp deletion | heterozygous |
| 47 | none | wild-type |
| 50 | 5 bp deletion | heterozygous |
| 78 | none | wild-type |
| 80 | 11 bp insertion | heterozygous |

The comparisons the design was built for are treatment against its own control within each experiment: 3AC against vehicle, HET against wild-type, KO against isogenic wild-type, and OE against control-transduced cells. The loss and gain models were made so that their effects could be set side by side.

The authors' general practice for cell-model work was at least three independent differentiations per reported result, with several replicate wells per differentiation.

## 4. Sample preparation and sequencing

- iMGs were treated or harvested as in section 2, lysed, and total RNA purified.
- For every sample 500 ng of total RNA was sent to a commercial provider (Genewiz) for poly-A selection and library preparation, and sequenced on an Illumina HiSeq with 2 × 150 bp reads and single indexing. Sequencing depth is not stated.
- The libraries are bulk: each sample is the pooled RNA of a culture well or wells, not single cells.

## 5. Data

Accession: NCBI GEO series GSE244209.

What the deposit contains, from inspection of the downloaded files for this collection: bulk RNA-seq expression of iPSC-derived microglia as a processed table of TPM values (transcripts per million, a length- and depth-scaled abundance). No integer count matrix and no single-cell or single-nucleus data were found in it. The analyst starts from this processed expression table. Raw reads are not part of what is handed over.

The paper describes the authors' gene-level expression matrix as holding normalised TPM values for 43,122 genes. Sample names, group labels and any processing notes are in the GEO series and sample records, which are the authority on which of the four experiments in section 3 the deposit covers. Work with the contrasts that are present.

Because the deposit is bulk, it ships no per-cell objects, and so carries no author cell-type labels or cluster assignments.

Datasets the paper uses that are not in GSE244209:

| Dataset | Where it is | Status for this benchmark |
|---|---|---|
| Single-nucleus RNA-seq of iMGs (two runs) | The paper's data statement places all RNA-seq generated in the study under GSE244209, but none was found in the downloaded files | Not available |
| Single-cell RNA-seq of iMG and neuron co-cultures (four libraries) | As above | Not available |
| Single-nucleus RNA-seq of post-mortem dorsolateral prefrontal cortex, 12 ROS/MAP donors (Cain et al. 2023, Nat. Neurosci. 26:1267) | AMP-AD Knowledge Portal | Not in this deposit |
| Single-nucleus RNA-seq of ROS/MAP cortex in several hundred donors (Green et al. 2023 preprint; Fujita et al. 2022 preprint) | AMP-AD Knowledge Portal | Not in this deposit |
| ROS/MAP bulk RNA-seq of prefrontal cortex (De Jager et al. 2018, Sci. Data 5:180142) | AMP-AD Knowledge Portal | Not in this deposit |
| Tandem-mass-tag proteomics of iMGs | PRIDE PXD046040; AMP-AD Knowledge Portal doi:10.7303/syn52052842; journal Supplementary Data | Not in this deposit |
| ROS/MAP brain proteomics (Johnson et al. 2022) and genotypes | AMP-AD Knowledge Portal; Rush Alzheimer's Disease Center on request | Not in this deposit |

## 6. Known structure and caveats in the data

- Expression values are TPM, not counts.
- The acute-inhibition experiment mixes two donor backgrounds (BR01 and BR33). The paper does not say how the 6 samples per condition divide between them or between differentiation rounds.
- The genetic models sit in different donor backgrounds: HET in BR33, KO and OE in BR24. Any comparison across experiments is also a comparison across donors and across sequencing submissions.
- HET clones carry different indels (table in section 3), and wild-type controls are separate monoclonal lines, so clone is a source of variation inside each genotype group.
- Strength of each perturbation, from the authors' wet-lab characterisation: HET iMGs have about half the INPP5D protein of wild-type; KO iMGs lack detectable INPP5D protein; OE cells were assessed 72 h after transduction. The OE control cells were also exposed to lentivirus and virus-like particles.
- 3AC acts on enzyme activity, so INPP5D transcript abundance is not itself a readout of the inhibition.
- iMG differentiations vary from round to round.
- iMGs are monocultures kept apart from other brain cell types, which the authors note may leave them in an activated state.
- The paper's description of its expression matrix (16 samples) does not obviously match the number of samples implied by the four experiments (the acute experiment alone has 12). Rely on the deposit's own sample records.

## 7. Prior knowledge

- Microglia in AD. Microglia contribute to disease through synaptic engulfment (Hong et al. 2016), cytokine release and phagocytosis of amyloid beta (Li & Barres 2018). GWAS implicate innate immune processes in late-onset AD.
- INPP5D and AD genetics. SNPs at the INPP5D locus are associated with late-onset AD (Lambert et al. 2013; Kunkle et al. 2019; Tan et al. 2021; Wightman et al. 2021). The lead SNPs rs10933431, rs35349669 and rs7597763 are intronic and are associated with differential promoter use and splicing, giving isoforms that lack the phosphatase domain (Zajac et al. 2023). INPP5D RNA has been reported to be elevated in AD brain and induced in plaque-associated microglia (Tsai et al. 2021).
- INPP5D functions reported before this study. Negative regulation of PI3K/AKT signalling, affecting metabolism and survival signalling. A scaffolding role, binding DAP12 and preventing PI3K association with TREM2 (Peng et al. 2010). Regulation of macrophage phagocytosis through Fcγ receptors (Nakamura et al. 2002) and of reactive oxygen species production through Dectin-1/CLEC7A (Blanco-Menéndez et al. 2015). Dysregulated immune reactivity in peripheral macrophages lacking INPP5D (Kerr 2011).
- Mouse AD models. Reduced microglial INPP5D expression lowered plaque burden in one study (Lin et al. 2022) and raised it in another (Castranio et al. 2022), so its function is thought to be context-dependent.
- Inflammatory cascades in microglia. Among innate immune signalling complexes, the inflammasome is a multimeric complex induced by inflammatory insults: NLR family members associate with the adapter ASC (PYCARD) and pro-caspase-1 (CASP1), active caspase-1 cleaves pro-IL-1β and pro-IL-18, and the cytokines are released (Broz & Dixit 2016). Its activity has been associated with AD, and in mouse models of familial AD it contributes to amyloid and tau pathology (Heneka et al. 2013; Ising et al. 2019; Swanson et al. 2019). How it is regulated in human microglia is poorly understood.
- Microglial states. Single-cell studies have defined microglial subtypes, some implicated in AD and its models: homeostatic microglia, disease-associated microglia (DAM) and the microglial neurodegenerative phenotype (MGnD). Gene sets for these come from Butovsky et al. (2013, Nat. Neurosci. 17:131), Hammond et al. (2019, Immunity 50:253), Keren-Shaul et al. (2017, Cell 169:1276), Mathys et al. (2017, Cell Rep. 21:366) and Olah et al. (2020, Nat. Commun. 11:6129).
- AD GWAS candidate genes. The list of candidate genes at AD risk loci from Wightman et al. (2021, Nat. Genet. 53:1276).
- Microglial identity. iMGs made by this protocol express microglial markers such as IBA1 (AIF1) and P2RY12, and the related proteins CX3CR1 and C1QA (Abud et al. 2017; McQuade et al. 2018).
- The inhibitor. 3AC has been used to reduce INPP5D activity in mice and in cultured cells in several studies (Brooks et al. 2010, 2015; Fuhler et al. 2012; Pedicone et al. 2020).

## 8. Reporting conventions

- Report each comparison separately, with direction stated relative to its own control (3AC relative to vehicle; mutant or overexpressing cells relative to their matched controls).
- For each comparison give the number of genes assessed and the number called changed.
