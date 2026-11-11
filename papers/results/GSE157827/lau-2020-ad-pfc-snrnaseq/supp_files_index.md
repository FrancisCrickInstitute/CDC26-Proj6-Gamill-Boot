# Supplementary files for GSE157827/lau (not converted to Markdown)

Directory: `/mnt/user-data/uploads/cdc/papers/papers_and_sup/GSE157827/lau`


## pnas.2008762117.sd01.xlsx (0.0 MB)

- sheet `Patient_info` (dims A1:L22):
    - ID | CONDITION | AGE | SEX | PMD | HIST DIAGNOSIS | DIAG 1 | DIAG 2 | DIAG 3 | AGE-RELATED PLAQUE SCORE | Braak tangle stage | APOE
    - AD1 | AD | 69 | M | 7.75 | AD definite | AD | NO | NO | C | 6 | E3/E3
    - AD2 | AD | 71 | M | 14 | AD definite, severe CAA | AD | CAA | NO | C | 6 | E4/E4
    - AD4 | AD | 72 | F | 11.5 | AD definite, severe CAA, hippocampal sclerosis | AD | CAA | Hippocampal sclerosis | C | 6 | E4/E4
- sheet `Clinical diagnosis` (dims A1:U83):
    - Criteria of choosing brain tissue  |  |  |  |  |  |  |  |  |  |  |  |  | 
    - Phenotype | Age | Gender | Clinical Diagnose  | Clinical Diagnosis Details | Pathology | Braak tangle stage | Npath Diagnosis Details | Cause of death | P.M Delay | Available Tissue | Type of consent |  | 
    - Control | Between range 65 -95 | Male : Female, 1:1  | No abnormality detected, * Mainly exclude systemic disease | 1. Control brain 2. Old age, no significant history of neuro | No abnormality detected ,  |  | Normal brain | 1. old age,  2. sudden death,  3. natural death, 4. cancer ( | On or within 50 | 1. Unstained paraffin section/slide 2. Unstained frozen sect | 1. Animal Research 2. Brain 3. Genetic  4. Other consent 5.  |  | 
    - Moderate AD |  |  | * Alzheimer's disease,  (With decline in 1 or more cognitive | * Alzheimer's disease,  (With decline in 1 or more cognitive | 1. Cerebral amyloid angiopathy (amyloid plaques-Beta) 2. Bra | Braak tangle stage III,IV  (involvement of limbic regions su | Alzheimer's disease,  Braak stage 3, 4 with focal amyloid an | 1. old age,  2. increased falls,  3. delirium,  4. unknown,  |  |  |  |  | 
- sheet `snRNAseq_QC` (dims A1:K23):
    - ID | Number of transcript per nucleus | Number of genes per nucleus | Percentage of mito genes per nucleus (%) | Number of nucleus | Proportion of Astro (%) | Proportion of Endo (%) | Proportion of Excit (%) | Proportion of Inhibit (%) | Proportion of Mic (%) | Proportion of Oligo (%)
    - AD1 | 4865.765543591525 | 2056.6868704411254 | 0.9861673902565292 | 5758 | 5.140673845085099 | 1.5109412990621744 | 34.33483848558527 | 15.161514414727337 | 6.668982285515804 | 37.18304967002432
    - AD2 | 4283.185057935866 | 1966.8504446240906 | 0.6218066900758935 | 14844 | 12.927782268930207 | 0.22231204527081652 | 30.92832120722177 | 14.64564807329561 | 4.776340609000269 | 36.499595796281326
    - AD4 | 2811.186046511628 | 1459.0127743203407 | 2.5070656008570036 | 6106 | 13.069112348509663 | 10.56338028169014 | 43.46544382574517 | 8.074025548640682 | 7.943006878480184 | 16.88503111693416

## pnas.2008762117.sd02.xlsx (0.1 MB)

- sheet `cell_type_markers` (dims A1:D3423):
    - Gene | Target_cell_type | Target_cell_type_vs_others_log2fc | Adjusted_p_value
    - SLC1A2 | Astro | 3.08721040314255 | 0
    - ADGRV1 | Astro | 2.92568701698229 | 0
    - GPC5 | Astro | 2.73044120136454 | 0

## pnas.2008762117.sd03.xlsx (1.3 MB)

- sheet `Astro` (dims A1:C5365):
    - Gene | AD_vs_NC_log2fc | Adjusted_p_value
    - HSPA1A | 0.700989726155205 | 9.194471434688e-82
    - MT1G | 0.666150894914094 | 1.72568252963683e-60
    - MT1M | 0.540929933640533 | 5.87789446352167e-42
- sheet `Endo` (dims A1:C5359):
    - Gene | AD_vs_NC_log2fc | Adjusted_p_value
    - MT-ND3 | 0.753432006132128 | 9.78533076328673e-60
    - MT-CYB | 0.723166061121224 | 6.09692162193453e-51
    - MT-ATP6 | 0.644587722338786 | 7.55960017743904e-53
- sheet `Excit` (dims A1:C8006):
    - Gene | AD_vs_NC_log2fc | Adjusted_p_value
    - MT-ND3 | 0.451605247151776 | 8.57253732629201e-255
    - MT-CYB | 0.383878156993304 | 0
    - FP671120.1 | 0.376618465597701 | 0
- sheet `Inhit` (dims A1:C6307):
    - Gene | AD_vs_NC_log2fc | Adjusted_p_value
    - FP671120.1 | 0.43172705667632 | 5.89213246808127e-227
    - MT-ND3 | 0.412475363049948 | 5.06379750871481e-96
    - MT-ATP6 | 0.385508757120651 | 1.61557612902573e-148
- sheet `Mic` (dims A1:C3586):
    - Gene | AD_vs_NC_log2fc | Adjusted_p_value
    - PTPRG | 1.22469355656567 | 2.90682038399978e-78
    - AC068992.1 | 1.13159301677327 | 5.66833436696622e-89
    - AC008691.1 | 0.872385643474678 | 9.96591569260255e-68
- sheet `Oligo` (dims A1:C3767):
    - Gene | AD_vs_NC_log2fc | Adjusted_p_value
    - MT-ND3 | 0.57401806951215 | 2.81912720902718e-125
    - HSPA1A | 0.512152121385389 | 3.05259144705544e-26
    - MT-CYB | 0.489675341211499 | 3.00998689338525e-116

## pnas.2008762117.sd04.xlsx (0.1 MB)

- sheet `Result` (dims A1:E1689):
    -   | Frontal cortex |  | Temporal cortex | 
    - Gene | AD_vs_NC_log2FC | Adjusted_p_value | AD_vs_NC_log2FC | Adjusted_p_value
    - HSPA1A | 1.37343823485055 | 6.03892081199528e-12 | 0.351318123461557 | 0.0189264034520509
    - MT1G | 0.992273992063919 | 7.46520730362651e-12 | 0.421971202507349 | 0.00456145045585254

## pnas.2008762117.sd05.xlsx (0.6 MB)

- sheet `Astro` (dims A1:C6207):
    - Gene | Up_vs_Down_log2fc | Adjusted_p_value
    - MT-ATP6 | 2.13074853501922 | 0
    - MT-ND1 | 1.89228466466603 | 5.38679119557305e-297
    - MT-ND4 | 1.85554572544728 | 0
- sheet `Endo` (dims A1:C1435):
    - Gene | Up_vs_No_change_log2fc | Adjusted_p_value
    - KCNIP4 | 1.6408961453468 | 4.29972434690926e-43
    - FLT1 | 1.49384968161863 | 3.60928904814096e-103
    - CLDN5 | 1.47642247115227 | 7.57748398501211e-108
- sheet `Mic` (dims A1:C3509):
    - Gene | Up_vs_Down_log2fc | Adjusted_p_value
    - MT-ATP6 | 1.81716348997164 | 4.01423955587115e-125
    - MT-ND4 | 1.72829012929433 | 1.42869038263615e-123
    - MT-ND3 | 1.61678039274174 | 5.77034082215965e-125
- sheet `Oligo` (dims A1:C3970):
    - Gene | Up_vs_Down_log2fc | Adjusted_p_value
    - HSPA1A | 1.14714133808535 | 6.74732170174859e-221
    - MT-ND3 | 1.07776136757152 | 0
    - GRID2 | 1.00613402437857 | 0
