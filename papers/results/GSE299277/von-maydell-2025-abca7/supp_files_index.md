# Supplementary files for GSE299277 (not converted to Markdown)

Directory: `/mnt/user-data/uploads/cdc/papers/papers_and_sup/GSE299277`


## 41586_2025_9520_MOESM3_ESM.csv (0.0 MB)

    - sample_id,study,pmi,age_death,msex,amyloid,ceradsc,nft,braaksc,cogdx,niareagansc,ad_reagan,apoe_genotype,seq_batch,ABCA7LoF,passed_QC
    - D20-7432,ROS ,6,84,1,0,3,0.166021915,4,4,3,0,33,batch_1,1,yes
    - D20-7433,MAP ,5,85,0,1.15125,3,1.112530036,4,1,3,0,33,batch_1,0,yes
    - D20-7434,MAP ,5,85,1,11.79375,2,1.103749112,5,2,2,1,33,batch_1,0,yes

## 41586_2025_9520_MOESM4_ESM.csv (0.0 MB)

    - Sample ID,Chemistry,Include introns,Transcriptome,Pipeline Version,Estimated Number of Cells,Mean Reads per Cell,Median Genes per Cell,Number of Reads,Valid Barcodes,Sequencing Saturation,Q30 Bases in Barcode,Q30 Bases in RNA Read,Q30 Bases in UMI,Reads Mapped to Genome,Reads Mapped Confidently to Genome,Reads Mapped Confidently to Intergenic Regions,Reads Mapped Confidently to Intronic Regions,Re
    - D20-7452,Single Cell 3' v3,TRUE,GRCh38-2020-A,cellranger-6.1.2,"4,817","70,554","2,821","339,860,010",98.30%,69.20%,97.10%,94.30%,96.90%,96.00%,91.30%,7.00%,64.00%,20.30%,76.40%,6.70%,87.40%,"31,291","6,324",this study
    - D20-7437,Single Cell 3' v3,TRUE,GRCh38-2020-A,cellranger-6.1.2,"4,535","51,227","2,252","232,316,120",98.60%,68.70%,96.00%,93.10%,95.90%,91.70%,87.70%,6.80%,54.50%,26.30%,75.40%,4.30%,89.70%,"30,146","4,693",this study
    - D20-7448,Single Cell 3' v3,TRUE,GRCh38-2020-A,cellranger-6.1.2,"5,957","56,991","3,835","339,497,777",98.00%,59.40%,96.90%,92.50%,96.80%,96.40%,90.70%,8.30%,56.70%,25.70%,73.40%,7.90%,89.70%,"32,291","9,392",this study

## 41586_2025_9520_MOESM5_ESM.csv (3.0 MB)

    - gene,cell_type,logFC_ABCA7LoF:Control,AveExpr,t,P.Value,adj.P.Val
    - AFF2,Opc,-0.744595452,4.906369659,-4.982495166,3.28402912504129e-05,0.252804562
    - DTNBP1,Opc,0.596959672,5.598677582,4.554286222,0.000103174,0.350858615
    - KCNK1,Opc,-0.620754036,5.902441002,-4.375091386,0.000166393,0.350858615

## 41586_2025_9520_MOESM6_ESM.csv (0.0 MB)

    - cluster,GO_pathway,N_genes_overlap,pvalue,gene
    - 0,Regulation Of I-kappaB kinase/NF-kappaB Signaling (GO:0043122),7,0.009908711,SLC35B2;DDX21;TFG;RNF31;TRIM62;PELI1;TRAF4
    - 0,Negative Regulation Of Neuron Death (GO:1901215),5,0.002222639,CPEB4;TOX3;ATF4;PPT1;PTPRZ1
    - 0,Response To Ionizing Radiation (GO:0010212),4,0.004870313,GADD45A;BRSK1;UIMC1;MTA1

## 41586_2025_9520_MOESM7_ESM.xls (0.1 MB)

- sheet `ExN_Control_vs_LoF_FGSEA_WikiPa`:
    - pathway | pval | padj | log2err | ES | NES | size | leadingEdge
    - Retinoblastoma Gene in Cancer WP2446 | 1.26753076426613e-05 | 0.00507012305706453 | 0.593325476396405 | 0.597389586910753 | 2.03539881806093 | 50 | H2AFZ, CDC7, DHFR, MCM4, TFDP2, BARD1, MSH6, RRM1, POLA1, RF
    - Oxidative phosphorylation WP623 | 5.69454635879701e-05 | 0.00745484042590771 | 0.557332238758646 | 0.576782118048663 | 1.96518598093729 | 50 | NDUFV2, NDUFB4, NDUFA11, NDUFB8, NDUFS3, NDUFA9, NDUFA5, NDU
    - Cell Cycle WP179 | 6.94208666015926e-05 | 0.00745484042590771 | 0.538434096309916 | 0.519005914986557 | 1.86978273730085 | 68 | RBL2, CDC7, TGFB2, MCM4, TFDP2, ANAPC4, ORC6, MDM2, RBX1, CD
- sheet `ExN_Control_vs_LoF_KL_clusters`:
    - description | is_gene | cluster
    - ACLY | True | PM.0
    - ACSS2 | True | PM.0
    - ADSS | True | PM.6

## 41586_2025_9520_MOESM8_ESM.csv (4.2 MB)

    - ,genes,logFC,P.Value,adj.P.Val,comparison
    - ENSG00000131773.15,KHDRBS3,-8.2471466219371,1.41756227203749e-14,1.86692951227338e-10,WT vs p.Tyr622*
    - ENSG00000083750.13,RRAGB,-9.28878420709996,1.67395602860713e-13,1.1023000448377902e-09,WT vs p.Tyr622*
    - ENSG00000121691.7,CAT,-9.25146930214747,3.98407577380375e-12,1.655830017265e-08,WT vs p.Tyr622*
