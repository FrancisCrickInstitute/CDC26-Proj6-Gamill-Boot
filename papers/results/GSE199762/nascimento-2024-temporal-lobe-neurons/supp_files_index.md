# Supplementary files for GSE199762 (not converted to Markdown)

Directory: `/mnt/user-data/uploads/cdc/papers/papers_and_sup/GSE199762`


## 41586_2023_6981_MOESM10_ESM.xlsx (0.1 MB)

- sheet `Test` (dims A1:C2):
    - Test | Interface | Parameters
    - Quase-likelihood F test (QLF) | edgeR v3.42 | pseudobulk, (~ cluster + donor) 
- sheet `QLF` (dims A1:G810):
    - gene | logFC* | logCPM | F | PValue |  | 
    - COL5A2 | 5.68206622426678 | 7.78021390184317 | 569.435156245587 | 6.41086574237942e-23 |  | *Positive logFC values correspond to genes enriched in super
    - ROBO1 | 3.50949774018989 | 9.659997771496 | 463.694668699887 | 2.61181898307077e-20 |  | 
    - CDH9 | 2.83275456795534 | 8.38844879535306 | 350.539540937503 | 3.19040727905426e-20 |  | 

## 41586_2023_6981_MOESM5_ESM.xlsx (0.0 MB)

- sheet `Primary Antibodies` (dims A1:H36):
    - Antigen | Species | Dilution | Manufacturer | Cat. No. | Antigen Retrieval | Lot No. | Manufacturer Specificity Description
    - Calbindin | Rabbit | 1:1000 | Swant | CB-38a | 30 min | 9.03 | Human reactivity
    - Calretinin | Mouse | 1:1000 | Swant | 6B3 | 30 min | 7699/4 | Human reactivity
    - CoupTFII | Mouse | 1:250 | R&D Systems | PP-H7147-00 | 30 min | A-2 | Raised against human COUPTFII
- sheet `Secondary Antibodies` (dims A1:E25):
    - Antibody | Dilution (1:__) | Manufacturer | Cat. # | 
    - Alexa Fluor® 488 Donkey anti-Rabbit IgG (H+L) | 2000 | Invitrogen | Cat. # A32790, lot # TI271741 | 
    - Alexa Fluor® 555 Donkey anti-Rabbit IgG (H+L) | 2000 | Invitrogen | Cat. # A32794, lot # WG322207 | 
    - Donkey anti-Rabbit IgG (H+L) Highly Cross-Adsorbed Secondary | 2000 | Invitrogen | Cat. # a32795, lot # UG289708 | 

## 41586_2023_6981_MOESM6_ESM.xlsx (1.5 MB)

- sheet `Test Information` (dims A1:B3):
    - Test Used | Wilcoxon Rank Sum
    - Interface | FindAllMarkers() function in Seurat 4.2
    - Adjustments | P-values adjusted for multiple comparisons in p_val_adj colu
- sheet `Results` (dims A1:G19400):
    - p_val | avg_log2FC | pct.1 | pct.2 | p_val_adj | cluster | gene
    - 0 | 2.80332073453052 | 0.993 | 0.484 | 0 | Radial glia | ADGRV1
    - 0 | 2.5276603288683 | 0.978 | 0.284 | 0 | Radial glia | DEC1
    - 0 | 2.21509380811109 | 0.775 | 0.167 | 0 | Radial glia | TSHR

## 41586_2023_6981_MOESM7_ESM.xlsx (5.6 MB)

- sheet `Tests` (dims A1:C3):
    - Test | Interface | Parameters
    - Quase-likelihood F test (QLF) | edgeR v3.42 | pseudobulk, (~ cluster + sample) 
    - Wilcoxon rank sum | Seurat v4.2 | default FindAllMarkers()
- sheet `QLF` (dims A1:F53459):
    - gene | logFC | logCPM | F | PValue | comparison
    - AHCYL1 | 2.6043425976425 | 6.99032656533806 | 609.509157752332 | 5.37916105495211e-46 | Astrocytes_vs_others
    - ATP13A4 | 3.82514051016958 | 6.78405133611961 | 499.308620121498 | 4.15775175962576e-42 | Astrocytes_vs_others
    - MTSS2 | 2.63877742299817 | 6.39097164926263 | 417.875055178631 | 9.50606993277923e-39 | Astrocytes_vs_others
- sheet `Wilcoxon` (dims A1:M16391):
    - gene | p_val | avg_log2FC | pct.1 | pct.2 | p_val_adj | cluster |  |  |  |  |  | 
    - IQGAP2 | 0 | 3.05936379654187 | 0.799 | 0.115 | 0 | Progenitor Cells |  |  |  |  |  | 
    - ADGRV1 | 0 | 2.91608592012729 | 0.94 | 0.421 | 0 | Progenitor Cells |  |  |  |  |  | 
    - GLIS3 | 0 | 2.74510123681708 | 0.788 | 0.256 | 0 | Progenitor Cells |  |  |  |  |  | 

## 41586_2023_6981_MOESM8_ESM.xlsx (1.0 MB)

- sheet `Tests` (dims A1:C3):
    - Test | Interface | Parameters
    - Quase-likelihood F test (QLF) | edgeR v3.42 | pseudobulk, (~ cluster + sample) 
    - Wilcoxon rank sum | Seurat v4.2 | default FindAllMarkers()
- sheet `QLF` (dims A1:F1052):
    - gene | logFC | logCPM | F | PValue | comparison
    - LINC01060 | 1.62278788162179 | 3.31029833130196 | 15.4765394894463 | 0.000134074909218765 | Chandelier_vs_others
    - ABCC10 | 0.70375141425874 | 4.37121936798842 | 15.1706579809531 | 0.000263433425574111 | Chandelier_vs_others
    - SYNPR-AS1 | 0.581353690632441 | 5.9457485976628 | 13.352039381434 | 0.000380017467924931 | Chandelier_vs_others
- sheet `Wilcoxon` (dims A1:H11034):
    - gene | p_val | avg_log2FC | pct.1 | pct.2 | p_val_adj | cluster | 
    - NFIA | 0 | 2.50542830839214 | 0.853 | 0.324 | 0 | Immature Interneurons - Mix | 
    - CASC15 | 0 | 2.30154785042283 | 0.98 | 0.54 | 0 | Immature Interneurons - Mix | 
    - HBG2 | 0 | 2.29597166742053 | 0.629 | 0.127 | 0 | Immature Interneurons - Mix | 

## 41586_2023_6981_MOESM9_ESM.xlsx (0.0 MB)

- sheet `Sheet1` (dims A1:C580):
    - module | gene | kME
    - INH-M1 | SNHG14 | 0.7270613432215915
    - INH-M1 | AHI1 | 0.7216649468659662
    - INH-M1 | CSMD1 | 0.7079480867166676
