# Supplementary files for GSE293791 (not converted to Markdown)

Directory: `/mnt/user-data/uploads/cdc/papers/papers_and_sup/GSE293791`


## 401_2025_2869_MOESM2_ESM.xlsx (0.0 MB)

- sheet `Table.1a.Neuropath.char` (dims A1:H73):
    - ​ | BRAAK 0​ | BRAAK I​ | BRAAK II​ | BRAAK III​ | BRAAK IV​ | BRAAK V​ | BRAAK VI​
    - N=67​ | 11​ | 12​ | 12​ | 9​ | 7​ | 8​ | 8​
    - AV. AGE AT DEATH​ | 54.6​ | 68.7​ | 82.6​ | 89.1​ | 87​ | 85.7​ | 76.5 ​
    - % DEMENTED INDIVIDUALS​ | 0%​ | 0%​ | 8.3%​ | 11.1%​ | 59.8%​ | 100%​ | 100%​
- sheet `Table.1b.Sample.Demographic` (dims A1:O17):
    - Case number​ | Sex​ | Age at death​ | Neurofibrillary Braak stage​ | Thal phase​ | AT8 (number of particles)​ | 4G8 (number of particles)​ | tau PLA - diffuse (number of particles)​ | tau PLA - diffuse (number of particles, log)​ | Condition ​ | Group | CSF available? | rs4420638​ | rs2373115​
    - C041​ | Male​ | 54​ | I​ | Thal phase 0 ​ | 0​ | 0​ | 6 | 0.8450980400142568 | tauPLA-/ AT8-​ | Double-Negative | No |  | ​
    - C079​ | Male​ | 74​ | 0​ | Thal phase 0 ​ | 0​ | 0​ | 15 | 1.2041199826559248 | tauPLA-/ AT8-​ | Double-Negative | Yes | ​ | ​
    - PDC1​ | Male​ | 76​ | 0​ | Thal phase 0 ​ | 0​ | 0​ | 0 | 0 | tauPLA-/ AT8-​ | Double-Negative | Yes | A/A​ | G/G​
- sheet `Table.2.Tau.Antibody.Statistics` (dims A1:Q72):
    - EC |  |  |  |  |  | TC |  |  |  |  |  | OC | 
    - Tau-PLA |  |  |  |  |  | Tau-PLA |  |  |  |  |  | Tau-PLA | 
    - Dunnett's multiple comparisons test | Mean Diff. | 95.00% CI of diff. | Summary | Adjusted P Value |  | Dunnett's multiple comparisons test | Mean Diff. | 95.00% CI of diff. | Summary | Adjusted P Value |  | Dunnett's multiple comparisons test | Mean Diff.
    - B0 vs. BI | -1.757 | -2.970 to -0.5447 | ** | 0.0012 |  | B0 vs. BI | -1.8 | -2.718 to -0.8819 | *** | 0.0001 |  | B0 vs. BI | -0.2517
- sheet `Table.3.QC Metrics.` (dims A1:U16):
    -  | Estimated.Number.of.Cells | Mean.Reads.per.Cell | Median.Genes.per.Cell | Number.of.Reads | Valid.Barcodes | Sequencing.Saturation | Q30.Bases.in.Barcode | Q30.Bases.in.RNA.Read | Q30.Bases.in.Sample.Index | Q30.Bases.in.UMI | Reads.Mapped.to.Genome | Reads.Mapped.Confidently.to.Genome | Reads.Mapped.Confidently.to.Intergenic.Regions
    - C041_metrics_summary | 1777 | 143307 | 1992 | 254656715 | 0.953 | 0.803 | 0.959 | 0.932 | 0.942 | 0.956 | 0.78 | 0.722 | 0.109
    - C046_metrics_summary | 3561 | 71408 | 1582 | 254284218 | 0.967 | 0.778 | 0.957 | 0.937 | 0.945 | 0.954 | 0.812 | 0.697 | 0.138
    - C079_metrics_summary | 1619 | 153510 | 395 | 248533993 | 0.944 | 0.907 | 0.956 | 0.939 | 0.928 | 0.953 | 0.813 | 0.573 | 0.139
- sheet `Table.4a.CellType.Proportions` (dims A1:L26):
    - Double-Negative | Astro | Excitatory | Inhibitory | Microglia | Oligo | OPC | Vascular | Total |  |  | 
    - C041 | 156 | 844 | 106 | 343 | 893 | 71 | 50 | 2463 |  |  | 
    - C079 | 116 | 368 | 45 | 53 | 226 | 180 | 5 | 993 |  |  | 
    - PDC1 | 194 | 1901 | 279 | 219 | 816 | 118 | 35 | 3562 |  |  | 
- sheet `Table.4b.GenesPerCell.Type` (dims A1:B8):
    - Cell Type  | Expressed Genes 
    - Astrocytes | 16915
    - Excitatory | 17422
    - Inhibitory | 17049

## 401_2025_2869_MOESM3_ESM.xls (2.8 MB)

- sheet `Sheet1`:
    - comparison | cell_type | Genes | p.values | coef | fdr | Direction.of.Effect
    - Double_Negative_vs_Double_Positive | Excitatory | RIOK3 | 9.99942231151758e-15 | 11.8283237803333 | 9.0206346889712e-14 | up
    - Intermediate_vs_Double_Positive | Excitatory | SPTBN1 | 9.99929422071085e-15 | -0.923851812698653 | 5.34610583671828e-13 | down
    - Intermediate_vs_Double_Positive | OPC | BSG | 9.99911192212949e-05 | 0.608145135174412 | 0.00596636429128293 | up

## 401_2025_2869_MOESM4_ESM.csv (0.3 MB)

    - go_id,go_term,go_type,FDR,CellTypes,Comparison,Direction.of.Effect,overlap,parentGo,parentTerm,score,termUniqueness,termUniquenessWithinCluster,termDispensability
    - GO:0000018,regulation of DNA recombination,BP,3.48E-02,Excitatory,Double_Negative vs Double_Positive,UpRegulated,42,GO:0031440,regulation of mRNA 3'-end processing,3.48E-02,8.56E-01,5.24E-01,5.30E-01
    - GO:0000027,ribosomal large subunit assembly,BP,1.11E-02,OPC,Double_Negative vs Intermediate,DownRegulated,4,GO:0051131,chaperone-mediated protein complex assembly,1.11E-02,9.21E-01,5.74E-01,4.55E-01
    - GO:0000028,ribosomal small subunit assembly,BP,7.41E-03,Excitatory,Double_Negative vs Double_Positive,UpRegulated,12,GO:0051131,chaperone-mediated protein complex assembly,7.41E-03,9.21E-01,5.74E-01,4.55E-01

## 401_2025_2869_MOESM5_ESM.xls (0.0 MB)

- sheet `GWAS2.SEPT2024 copy`:
    - Category | Prop._SNPs | Prop._h2 | Prop._h2_std_error | Enrichment | Enrichment_std_error | Enrichment_p | Coefficient | Coefficient_std_error | Coefficient_z-score | cell_type | FDR | Direction.of.Effect | Comparison
    - L2_0 | 0.101443024754 | 0.148231637344 | 0.0117926125164 | 1.46123045625 | 0.116248628676 | 0.000132318602023559 | 9.2701551685e-09 | 3.85304632342e-09 | 2.4059288133 | Astrocytes | 0.0022494162344005 | Up | Double_Negative vs Intermediate
    - L2_0 | 0.0557889833168 | 0.0759229727802 | 0.00896258219288 | 1.36089543609 | 0.160651470237 | 0.0287615596889971 | 5.35250265039e-09 | 4.96645922706e-09 | 1.07773011026 | Astrocytes | 0.316377156578968 | Up | Double_Negative vs Double_Positive
    - L2_0 | 0.0197292170868 | 0.0256790305849 | 0.00436303773088 | 1.3015737255 | 0.221146014648 | 0.175626760754284 | -1.06650168605e-09 | 6.44949101447e-09 | -0.165362147751 | Astrocytes | 1 | Up | Intermediate vs Double_Positive
