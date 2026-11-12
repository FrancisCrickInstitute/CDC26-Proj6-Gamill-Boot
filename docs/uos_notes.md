# Units of Study (UoS): notes, caveats and items to review

Companion notes for [uos_table.csv](uos_table.csv). One unit = one combination of brain area × assay × disease group within a study (plus any other split the authors made).

## Conventions used across the table

- **Nuclei (Post Processing):** nuclei that passed the authors' QC, as deposited (GEO object) or reported (paper). Not filtered to particular cell types.
- **Sorted/Unsorted:** whether nuclei were put through FANS or a similar flow-sorting step at all, not whether a cell type was selected.
- **Assay:** the 10x "3'" means the 3'-end gene expression kit, not the chemistry version. Version (V2/V3) is given only where the source states it.
- **Tissue state:** "Fresh-frozen" where the source says so; "Frozen" where it only says frozen.
- **Donors:** number of distinct donors contributing nuclei to that unit. Where donors contributed to several units (GSE263468), the column does not sum to the cohort size.
- **PMI (hours):** study-level range (and median where available); "Not reported" if absent from the paper and its supplements.

---

## GSE263468: Dharshini SAP et al., *Nature Communications* (2026)

DOI [10.1038/s41467-026-68920-4](https://doi.org/10.1038/s41467-026-68920-4). Rows `GSE263468-01` to `-20`.

### Notes (how values were derived)

- 20 units: 3 brain areas (Frontal Cx BA9, Precuneus BA7, Primary Visual Cx BA17) × 3 assays (10X-Chr-V2, 10X-Chr-V3, DropSeq) × 3 disease groups (low / int / high), for the combinations present.
- **Nuclei counts:** taken from the provided breakdown table, then cross-checked against the GEO object (`GSE263468_processed_data.h5ad` on the share, `obs` columns `Brain.Region`, `Assay`, `Disease.Group`). The 20 counts sum to the object total of **424,528**.
- **Disease groups:** defined by Braak stage: low = Braak 0–II (18 donors), intermediate = III–IV (10), high = V–VI (18).
- **Donors:** distinct `Donor` IDs among each unit's nuclei in the object (1–14 per unit). Most of the 46 donors contributed several regions and/or assays, so the column sums to 99, not 46.
- **Sorting:** every sample was FANS-sorted into an "All Nuclei" fraction (165,074 nuclei) and a "NeuN+" neuron fraction (259,454). Both are combined in each unit, labelled "Sorted (FANS)".
- **PMI:** from `obs['PMI.hr.']` across 46 donors: range 1–44 h, median 14 h (one donor, #19, recorded as "unknown" and excluded).
- **Tissue:** post-mortem fresh-frozen neocortex; snRNA-seq.

### Issues and caveats

- **Neuron-enriched:** the NeuN+ fraction makes up about 61% of nuclei (around 80% of nuclei are neurons overall), so cell-type proportions do not reflect the tissue. Use only the "All Nuclei" fraction (`SORT == "All Nuclei"`) for composition analyses.
- **Single-donor units:** BA9 10X-Chr-V2 high and BA17 10X-Chr-V3 low each contain one donor, so between-donor variation cannot be estimated within them.
- **Mixed chemistries:** Drop-seq, 10x v2 and 10x v3 are batch-confounded with region and group (e.g. BA7/BA17 have no 10x v2; BA17 10x V3 has no intermediate group).
- **Post-QC only:** GEO text says ~500,000 nuclei; the object has 424,528. Pre-QC counts per unit are not available from the object.
- **Spelling:** the object labels the precuneus "Precuneous (BA7)"; the table uses "Precuneus (BA7)".
- `obs['total_counts']` in the object is stale and should not be trusted (recompute QC metrics).

### To review

- [ ] Confirm the FANS step and fraction definitions in the paper's methods (currently sourced from GEO).
- [ ] Decide whether units should be split by sort fraction (All Nuclei vs NeuN+). The split counts are available from `obs['SORT']`.
- [ ] Check whether "low pathology (Braak 0–II)" should be relabelled as controls for cross-study comparison.

---

## GSE243292: Nguyen AT et al., *Acta Neuropathologica* (2020)

DOI [10.1007/s00401-020-02200-3](https://doi.org/10.1007/s00401-020-02200-3). Rows `GSE243292-01` to `-03`.

### Notes (how values were derived)

- 3 units: one brain area (dorsolateral prefrontal cortex / middle frontal neocortex) × one assay (10x Chromium 3') × three amyloid/tau groups.
- **Nuclei counts:** from `obs['atscore']` in the GEO object (`GSE243292_ADsnRNAseq_GEO.h5ad.gz` on the share): A−T− 19,892 (2 donors), A+T− 41,162 (5), A+T+ 61,552 (8). Total **122,606**, matching the object.
- **Post-QC:** nuclei with 200–4,000 genes and <5% mitochondrial reads; all 7 major cell types retained.
- **Sorting:** none. The paper's methods ("Nuclei isolation from frozen human brain tissue") describe sucrose-cushion ultracentrifugation, a 40 µm FlowMi strainer and hemocytometer counting, with no FANS.
- **Tissue:** the paper describes "fresh frozen human brain tissue"; snRNA-seq ("droplet-based single-nucleus RNA sequencing").

### Issues and caveats

- **Chemistry version unknown:** neither GEO nor the paper states 10x v2 or v3, so Assay is `10X-Chr-3'`.
- **PMI not reported:** not on GEO, in the object or in the main text. It may be in Supplementary Table S1 (not checked).
- **No Braak staging:** groups are defined by amyloid/tau (AT) score only, so the disease labels are not directly comparable to the Braak-based groups in the other studies.
- **Small control group:** only 2 A−T− donors.
- **No age, sex or PMI** in the object or on GEO.
- The GEO series also contains an astrocyte object that appears to come from a separate, unlinked analysis and includes labelled doublets. It is not used in the table.

### To review

- [ ] Determine 10x chemistry (v2 vs v3) by matching cell barcodes against the official 10x whitelists; update Assay to match the other studies.
- [ ] Check Supplementary Table S1 for PMI, age and sex.
- [ ] Note that published correction PMID 37589745 exists; check whether it affects anything in the table.

---

## GSE303823: Chia SY et al., *Genome Medicine* (2025)

DOI [10.1186/s13073-025-01519-4](https://doi.org/10.1186/s13073-025-01519-4) (PMC12359983). Rows `GSE303823-01` to `-04`.

### Notes (how values were derived)

- Sourced from the paper and its supplementary Tables S1–S3 only (GEO object not inspected).
- 4 units: one brain area (middle frontal gyrus, prefrontal cortex; grey + white matter) × one assay (10x Chromium 3' v3) × four diagnosis groups.
- **Nuclei counts:** from Table S1 group totals: Control 22,683, AD 34,734, DLB 22,846, PDD 10,470 (sum 90,733).
- **Disease groups:** Control = non-cognitively impaired, Braak I–III, CERAD 1; AD = Braak VI, Thal 4–5, CERAD 2 (Table S3). DLB and PDD have descriptive neuropathology only.
- **Sorting:** none. Nuclei were isolated by Dounce homogenisation, a 40 µm strainer, centrifugation and an OptiPrep gradient; no FANS.
- **Tissue:** "frozen postmortem tissues"; snRNA-seq; HiSeq 4000. Brain bank: Parkinson's UK Brain Bank, Imperial College London.

### Issues and caveats

- **Nuclei count discrepancy:** the Results report **87,470** nuclei retained after QC, but the Figure 1 legend and Table S1 give **90,733**. The table uses Table S1 (only source split by group), so these counts may be pre-final-QC. **Update:** Table S1's eight cell-type columns sum to exactly 87,470, so the Results figure is the cell-type-annotated total and 90,733 is the "All cell types" column. The 3,263 gap is not a clean "unannotated" set, because DLB_2 (+12) and DLB_4 (+302) have more typed nuclei than their stated total. See the cell-type table section below.
- **PMI not reported** in the main text or Tables S1–S3.
- **Tissue state** recorded as "Frozen": the paper does not say "fresh-frozen".
- **No Brodmann area** given, and grey + white matter were sampled together, so oligodendrocytes are over-represented compared with grey-matter-only studies.
- **Only 8 of 20 donors relevant to AD:** 6 DLB and 6 PDD donors are Lewy-body dementias. Several have very few nuclei (DLB_2 269, PDD_2 307, PDD_3 339, PDD_1 403).
- **Inconsistent staging:** Braak/Thal/CERAD for Control and AD; free-text grading for DLB/PDD.
- **Supplement copy:** in the simplified `supp.xlsx`, Excel autofill incremented the group-level Age and Age of onset values down the rows (e.g. 86.25±5.50, 5.51, 5.52…). Only the first value per group is correct.
- A correction to the article exists (Genome Med. 2025;17:96), not yet checked.

### To review

- [ ] Resolve 87,470 vs 90,733: count nuclei per `group` in the GEO object (`GSE303823_rna_annotated.rds`) and update the table if they differ.
- [ ] Decide whether to keep the DLB and PDD units (rows 03 and 04) in an AD-focused table.
- [ ] Check the correction (Genome Med. 2025;17:96) for changes to methods or counts.
- [ ] Fix the autofilled Age and Age of onset values in `supp.xlsx`.

---

## GSE284141: Farrell C et al., *Acta Neuropathologica* (2025)

DOI [10.1007/s00401-025-02889-0](https://doi.org/10.1007/s00401-025-02889-0) (PMC12089208). Rows `GSE284141-01` to `-03`.

### Notes (how values were derived)

- Sourced from the paper (Methods, Table 1) and Supplementary Information 2 (`401_2025_2889_MOESM3_ESM.xlsx`, sheet "Cell cluster ID + nuclei number"). GEO object not inspected.
- 3 units: one brain area (frontal cortex, BA10) × one assay (10x Chromium 3' v3) × three diagnosis groups.
- **Nuclei counts:** per-sample totals from Supplementary Information 2, summed by group: Healthy ageing (HA) 24,667 (4 donors), Down syndrome–AD (DSAD) 48,324 (8), early-onset AD (EOAD) 16,658 (4). Total **89,649**, matching the paper's text ("a total of 89,649 nuclei across all samples"). Each sample's stated total equals the sum of its 38 cluster counts.
- **Disease groups (Table 1):** HA = Braak 0, APOE 3/3, no dementia. DSAD = Down syndrome with AD; 4 cases Braak VI, 4 with neuropathology reports of severe AD pathology but no formal Braak stage. EOAD = Braak VI, non-DS, genetic cause unknown.
- **Sorting:** none. Nuclei were isolated by hand homogenisation in sucrose buffer, a sucrose cushion and centrifugation; no FANS or flow sorting.
- **Assay:** "single cell 3' library kit v3", Chromium (10x Genomics); NovaSeq 6000 (UCL Genomics), ≥100,000 reads/nucleus.
- **PMI (Table 1):** study range 4–84 h, median 26.5 h. By group: HA 19–29 h, DSAD 4–84 h, EOAD 11–70 h (no significant difference between groups; ANOVA p = 0.515). Post-mortem delay was regressed out during normalisation.
- **Tissue:** "frozen frontal cortex"; snRNA-seq. Brain bank: Newcastle Brain Tissue Resource (discovery cohort).

### Issues and caveats

- **Grey/white matter mix:** the authors "made an effort to source grey matter" but say white matter "may also have been included", so oligodendrocyte proportions may vary by sample (e.g. single oligodendrocyte clusters dominate HA2, DSAD3 and DSAD4).
- **Low-yield samples:** DSAD6 (4,410), DSAD8 (4,410), EOAD2 (3,134) and EOAD3 (1,494) yielded fewer than 5,000 nuclei, as the paper notes. DSAD6 and DSAD8 having identical totals was checked: their cluster breakdowns differ, so it is not a copy error.
- **Uneven staging in DSAD:** 4 of 8 DSAD cases have no Braak stage, only descriptive reports; CERAD is missing for several cases.
- **Age imbalance:** HA donors are younger at death (46–59) than EOAD (58–67), and DSAD spans 45–67.
- **QC thresholds not stated:** low-quality nuclei were removed on detected genes and UMIs, plus scDblFinder doublet removal, but no numeric cut-offs are given.
- **Tissue state** recorded as "Frozen": the paper does not say "fresh-frozen".
- **Not standard AD:** DSAD is a genetic form of AD (trisomy 21, extra APP copy), so it may not be directly comparable to sporadic AD in other studies.
- **Not checked from these sources:** the GEO object reportedly needs special handling to load (double-gzipped `.rds`); it was not used.

### To review

- [ ] Confirm the GEO object's nuclei total and per-group counts match 89,649 (24,667 / 48,324 / 16,658).
- [ ] Decide whether DSAD belongs alongside sporadic AD units, or should be flagged separately.
- [ ] Decide whether low-yield samples (<5,000 nuclei) need flagging at unit level.

---

## Cell-type table (`uos_table_high_cell_type.csv`)

Each unit in `uos_table.csv` is split by major cell type: 223 rows. Each row inherits its parent unit's metadata (paper, diagnosis, brain area, assay, sorting, tissue, PMI) and links to it through **Parent unit Id**. Row Ids are the parent Id plus a cell-type code, e.g. `GSE263468-01-Ex`.

### Conventions

- **Cell type:** the authors' major class, in a common spelling (Excitatory neurons, Inhibitory neurons, Astrocytes, Oligodendrocytes, OPCs, Microglia, Endothelial cells, ...).
- **Cell class (harmonised):** for comparing across studies. Endothelial cells, pericytes, smooth muscle cells and fibroblasts all map to **Vascular**. T cells and ependymal cells are kept as their own classes (each appears in only one study).
- **Author label(s):** the exact label in the source. **Author subclusters merged:** filled in for GSE284141 only, where finer clusters were summed into a class.
- **Alzheimer's state** (after "Diagnosis / state"): **Yes** = AD neuropathology at intermediate or high level (Braak III–VI, A+T+, sporadic, early-onset or Down syndrome AD). **No** = controls and low-pathology groups (e.g. GSE263468 Braak 0–II). **Other pathology** = a different disease, or partial / preclinical AD-type pathology without clinical AD:
  - DLB and PDD (GSE303823);
  - CBD, PiD and PSP (GSE327289);
  - A+T− pathological aging (GSE243292);
  - GSE287652's asymptomatic ADN (Braak II, CERAD B), amyloid-only (C5) and tau-only (ADN1) units.
  - Judgement calls: GSE263468 intermediate (Braak III–IV) = Yes; GSE287652 ADN = Other pathology, although its Braak stage (II) is the same as GSE263468's "low" group (No), because these donors were selected for amyloid + tau.
- **Diagnosis columns ("Dx: …")** come straight after Alzheimer's state, one per diagnosis stated by the authors: Control, Alzheimer's disease, Early-onset AD, Down syndrome, Pathological aging (A+T−), Preclinical AD neuropathology (asymptomatic), Primary tauopathy, PART, Corticobasal degeneration, Pick's disease, Progressive supranuclear palsy, Dementia with Lewy bodies, Parkinson's disease dementia.
  - Values are **Yes** / **No**, or **"Yes (k of n donors)"** when a unit mixes diagnoses.
  - **Primary tauopathy** = Yes for CBD, PiD, PSP and PART. AD (a secondary tauopathy) is not counted.
  - DSAD = Alzheimer's disease + Down syndrome; EOAD = Alzheimer's disease + Early-onset AD.
  - **GSE263468:** from per-donor obs `NP.Diagonis` (sic; values AD / PART / Control), counted per unit. The "low pathology" units are mixed: Control + PART + some donors with an **AD** neuropathological diagnosis, although the unit's Alzheimer's state is No (Braak 0–II). Unit -17 is PART only. All high/intermediate units are AD only.
  - **GSE287652:** C5 is labelled Control (authors' "C" group) even though it has amyloid (CERAD B). ADN1 is under Preclinical AD neuropathology (authors' "ADN" group) even though it has no amyloid.
- **Donors:** donors with at least 1 nucleus of that type in the unit, so it can be lower than the parent unit's donor count.
- **% of parent unit:** this row's nuclei ÷ parent unit nuclei.
- Cell types with 0 nuclei in a unit are left out (e.g. no Vascular row for GSE263468-12, -14, -17).
- Finer subtypes were not split out at this level. GSE263468 has 51 author subtypes (`obs['author_annotation']`), and GSE284141 has 38 clusters, listed per row in "Author subclusters merged".

### Per study

| GSE | Source of cell-type counts | Classes | Rows | Adds up to parent? |
|---|---|---|---|---|
| GSE263468 | GEO h5ad, `obs['Major_celltypes']` × unit, donors from `obs['Donor']` | 7 (incl. Vascular) | 137 | Yes, all 20 units (424,528) |
| GSE243292 | GEO h5ad, `obs['final_celltype']` × `atscore`, donors from `obs['sampleID']` | 7 (Ex, In, Ast, Oli, Opc, Mic, End) | 21 | Yes, all 3 units (122,606) |
| GSE303823 | Additional file 1, Table S1 cell-type columns per sample | 8 (incl. Ependymal) | 32 | **No:** sums to 87,470 vs parent 90,733 |
| GSE284141 | Supplementary Information 2, 38 clusters × 16 samples, grouped by cluster name | 11 (incl. Pericytes, SMC, Fibroblasts, T cells) | 33 | Yes, all 3 units (89,649) |

### Issues and caveats

- **GSE263468 proportions are skewed by the sort:** about 61% of nuclei are NeuN+ FANS-sorted, so neurons make up 55–85% of each unit. These percentages reflect the experimental design, not tissue composition, and shouldn't be compared directly with unsorted studies. Each row's Source notes give the All Nuclei vs NeuN+ split; the All Nuclei fraction alone is the closer comparator.
- **GSE263468 vascular and microglia counts are tiny in some units** (e.g. -01: 1 microglia, 2 vascular), so these rows are unusable on their own.
- **GSE303823 DLB excitatory neurons are almost absent:** 157 nuclei across 6 donors, with 0 in DLB_3, DLB_5 and DLB_7, while inhibitory neurons make up 41% of the unit. This is biologically implausible for cortex and probably an annotation issue. PDD_2 (0) and PDD_5 (5) show the same pattern.
- **GSE303823 ependymal cells:** 970 of the 1,111 DLB ependymal nuclei come from DLB_4, which suggests ventricle-adjacent tissue in that sample.
- **GSE303823 doesn't add up** to the parent units (see the GSE303823 caveat above). Cell-type rows use the typed counts; the parent rows use "All cell types".
- **White-matter content differs between studies:** oligodendrocytes are 2–30% of units in GSE263468 and GSE284141 but up to 51% in GSE243292-01 and GSE303823-02.
- **Labels are not harmonised at the source:** each study ran its own clustering and annotation. Matching class names doesn't guarantee matching marker definitions (e.g. GSE263468 "Vascular" vs GSE284141's four vascular classes).

### To review

- [ ] Decide whether a further table at subtype level is needed (GSE263468 `author_annotation`, GSE284141 clusters; GSE243292 and GSE303823 publish major classes only).
- [ ] Check the GSE303823 DLB excitatory-neuron deficit against the paper's figures and the GEO object, and decide whether to exclude those rows.
- [ ] Decide whether to report only the All Nuclei fraction for GSE263468 for cross-study comparison.

---

## GSE327289: Estrella LD et al., *Research Square* preprint (2026)

DOI [10.21203/rs.3.rs-10197270/v1](https://doi.org/10.21203/rs.3.rs-10197270/v1). Not peer reviewed. These rows are in `uos_table_high_cell_type.csv` only, as `GSE327289-01-*` to `-05-*`; there are **no parent rows in `uos_table.csv` yet**.

### Notes (how values were derived)

- **Sources:**
  - The preprint PDF, Methods and Figure 1.
  - Table 1 (an image in the PDF, read visually).
  - The GEO object `GSE327289_Vascular_Cells.rds` (Seurat v5) on the project share. Only its `meta.data` was read, in Python with the `rdata` parser (R is not installed).
- **5 units:** one brain area (inferior temporal gyrus, BA20) × one assay (10x 3' v3) × five diagnoses: CTRL 8,430 nuclei (7 donors), AD 9,182 (16), CBD 2,312 (7), PiD 3,008 (8), PSP 14,333 (33). Total **37,265**, matching the Results text.
- **Cell types:** the 7 `MajorCellType` classes (Endothelial, Pericytes, SMC, Fibroblasts, PVM, Immune, Unknown). Study-wide totals match the Figure 1E UMAP labels exactly. Finer `CellTypeFinalAll` subtypes are listed with counts in "Author subclusters merged":
  - Endothelial → Capillary/Venous/Arterial EC.
  - Immune → CD8 T, CD4 T, other T, NK.
- **Sorting:** nuclei labelled with NeuN and Olig2 antibodies and FANS-sorted to a fraction **depleted** of neurons and oligodendrocytes (Methods; Fig. 1A).
- **Assay:** "Chromium Single-Cell 3' Reagents Kit V3". The Methods say HiSeq 2000, while the GEO background notes say NovaSeq 6000.
- **Tissue:** "Frozen inferior temporal cortex (ITG, Brodmann Area 20)", MADRC brain bank.
- **PMI (Table 1):** given only as group mean ± s.d. (CTRL 16.8 ± 6.8, AD 17.0 ± 9.5, CBD 24.6 ± 13.1, PiD 20.4 ± 10.9, PSP 18.9 ± 14.3 h), so the table reports it per unit, not as a study range.
- **QC (Methods):**
  - Thresholds: 800 < genes < 6,000; UMIs < 25,000; mitochondrial < 10%.
  - Scrublet doublet removal at the 98th percentile.

### Issues and caveats

- **Vascular and immune cells only:** sorting removed neurons and oligodendrocytes, and there are no astrocyte, OPC or microglia classes. Proportions describe the sorted non-neuronal fraction, not tissue composition, so they can't be compared with the other studies' units.
- **Control libraries span both batches:** 5 of the 7 control donors were sequenced in both the "AD Progression" and "Tauopathy" batches, giving 12 control libraries for 7 donors. I checked that these are different nuclei, not duplicates: across the five donors, only 1 cell barcode is shared between batches. In the RAW.tar on GEO, though, the paired control GSMs are reported to hold identical merged matrices, so use the RDS.
- **Only 16 of 71 donors are AD:** CBD, PiD and PSP are primary tauopathies without significant amyloid.
- **Staging mismatch:** Table 1 reports all controls as ADNC B1 (Braak I–II), but the object's `Braak` column has some control nuclei at Braak 0. Tauopathy Braak is mostly NA.
- **"Unknown" class:** 2,515 nuclei (3–9% per unit) the authors did not annotate. They are kept as their own row and not merged into other classes.
- **Preprint:** counts and annotations may change on publication.

### To review

- [ ] Add parent rows for GSE327289 to `uos_table.csv` (5 units).
- [ ] Decide whether a sorted vascular-only study belongs alongside whole-tissue units, or should be flagged separately.
- [ ] Decide whether to keep the CBD/PiD/PSP units in an AD-focused table.
- [ ] Harmonised classes new to this study: "Perivascular macrophages", "T/NK cells" (GSE284141's "T cells" is the closest match) and "Unknown".

---

## GSE138852: Grubman A et al., *Nature Neuroscience* (2019)

DOI [10.1038/s41593-019-0539-4](https://doi.org/10.1038/s41593-019-0539-4). These rows are in `uos_table_high_cell_type.csv` only, as `GSE138852-01-*` (Control) and `-02-*` (AD); there are **no parent rows in `uos_table.csv` yet**.

### Notes (how values were derived)

- **Sources:**
  - GEO `GSE138852_covariates.csv.gz` on the project share (per-nucleus condition, cell type and subcluster).
  - The paper's Methods, read in the bioRxiv version ([10.1101/628347](https://doi.org/10.1101/628347)) because the Nature article is paywalled.
  - Nature supplementary files: the Reporting Summary (MOESM2) and Supplementary Table 1 (MOESM3, patient pathology and clinical history).
- **2 units:** entorhinal cortex × 10x 3' v2 × Control / AD. Control: 6,541 nuclei, 6 donors. AD: 6,673 nuclei, 6 donors. Total **13,214**, matching the paper.
- **Cell types:** `oupSample.cellType` gives 6 major types plus "unID" and "doublet". Study-wide totals match the paper exactly: oligo 7,432, astro 2,171, OPC 1,078, neuron 656, mg 449, endo 98, unidentified 925, hybrid 405.
  - The 43 subclusters (`oupSample.subclustID`) are listed with counts in "Author subclusters merged".
- **Hybrid vs doublet:** the GEO "doublet" label is the paper's **"hybrid"** cell group, which the authors kept as possible intermediate states. True doublets had already been removed in QC.
- **Neurons are not split** into excitatory and inhibitory at this level. They are harmonised as "Neurons (not split)"; the n1–n6 subclusters are listed.
- **Library design:** 8 libraries were made, each pooling 2 donors. Two (AD7_AD8 and Ct7_Ct8) were discarded for high neuronal enrichment, leaving 6 libraries and 12 donors.
- **Sorting:** Nuclei EZ Prep, Dounce homogenisation and a 40 µm strainer, then DAPI staining and **FACS of DAPI+ singlets** (BD FACSAria III / Influx; >99% pure). This counts as FANS, but it selects nuclei, not cell types.
- **Assay:** "Chromium Single Cell 3' Library & Gel Bead Kit v2", NextSeq 500, Cell Ranger with GRCh38 pre-mRNA.
- **PMI (Supplementary Table 1, the 12 analysed donors):** 8–53.5 h, median 27.75. By group: AD 8–34 (median 15.5); Control 24–53.5 (median 35.5).
- **Braak:** all 6 analysed AD donors are Braak VI. Braak is blank for controls.
- **QC (Methods):**
  - Genes kept if ≥2 transcripts in ≥10 cells.
  - Cells outside the 5th–95th percentile of genes and UMIs removed.
  - Cells with >10% mitochondrial UMIs removed.
  - This left 10,850 genes.

### Issues and caveats

- **Donors aren't demultiplexed:** each library pools 2 donors, and the GEO data link nuclei only to the library. The Donors column is 2 × libraries containing the cell type, so whether each individual donor contributes to a cell type can't be confirmed.
- **Diagnosis matches library:** every library is all-AD or all-control. Library/batch effects therefore can't be separated from disease, and many subclusters are almost condition-specific (e.g. astrocytes a1/a2 are AD-only, oligodendrocytes o5/o6 are control-only).
- **Very few neurons** (656; 4–6% of each unit), and AD is dominated by oligodendrocytes (70%). The two neuron-enriched libraries were discarded, so composition is biased.
- **One library dominates the AD "Unknown" and hybrid rows:** 540 of 614 unidentified nuclei and 279 of 295 hybrids come from AD1_AD2. Check that library's quality.
- **PMI is confounded with diagnosis:** controls have systematically longer PMI (median 35.5 vs 15.5 h). The authors removed PMI-associated genes.
- **Tissue state is not stated** in the Methods or Reporting Summary.
- **Gene set is pre-filtered** to 10,850 genes in the GEO matrix.
- **Sex:** AD is 4 male / 2 female, and Control is 4 male / 2 female (Supplementary Table 1).

### To review

- [ ] Add parent rows for GSE138852 to `uos_table.csv` (2 units).
- [ ] Decide whether "Unknown" and "Hybrid" rows should be kept in downstream counts or dropped.
- [ ] Decide whether pooled, non-demultiplexed donors are acceptable, given that donor-level statistics aren't possible.

---

## GSE287652: Rodriguez-Rodriguez P et al., *bioRxiv* preprint (2024, v3)

DOI [10.1101/2024.12.31.630881](https://doi.org/10.1101/2024.12.31.630881) (PMC11722323). Not peer reviewed. These rows are in `uos_table_high_cell_type.csv` only, as `GSE287652-01-*` to `-04-*`; there are **no parent rows in `uos_table.csv` yet**.

### Notes (how values were derived)

- **Sources:**
  - The preprint full text via Europe PMC (bioRxiv was rate-limiting).
  - Supplementary Table 1 (`media-4.pdf`: Braak, CERAD, sex, age, brain bank).
  - The GEO Seurat objects on the project share. Their metadata was read with a streaming Python RDS parser because R isn't installed.
- **4 units** (entorhinal cortex × 10x 3' v3):
  - **-01 Control:** C1–C4, Braak 0 / CERAD 0. 7,126 nuclei, 4 donors.
  - **-02 Early AD neuropathology (ADN2–5):** Braak II / CERAD B, all asymptomatic at death. 11,858 nuclei, 4 donors.
  - **-03 Amyloid only (C5):** Braak 0 / CERAD B. 6,711 nuclei, 1 donor.
  - **-04 Tau only (ADN1):** Braak II / CERAD 0. 2,011 nuclei, 1 donor.
  - The authors compare only C1–C4 vs ADN2–5. C5 and ADN1 were clustered but excluded because their amyloid status didn't match their group, so they are kept here as separate single-donor units.
- **Sample names:** GEO's AD1, AD2b, AD3b, AD4 and AD5 are the paper's ADN1–ADN5.
- **Cell types:**
  - The main object (`General_clusters`) has only numeric clusters, no labels. Each cell type comes from the authors' per-cell-type subset objects (Exc_neu, Inh_neu, Astro, Oligo, OPC, Micro), counted per `sample`.
  - The Exc object also contains 4,110 cells from Leng et al.; only this study's cells (`set` = Rodriguez, 8,814) were counted.
  - No nucleus appears in more than one subset.
- **"Other" row:** 4,160 nuclei aren't in any subset object. Each sample's count is its total in `General_clusters` (per-sample totals from the GEO background notes) minus its typed nuclei. The row includes the pericytes (1.8%) and endothelial cells (1.2%) the paper reports, plus nuclei of the main types that weren't carried into the subset objects. The paper gives 39% excitatory neurons overall, but the Exc subset holds only 32%. `General_clusters` (2.6 GB) wasn't parsed: it has only numeric clusters, so it couldn't separate these nuclei anyway.
- **Subclusters:** the numeric `seurat_clusters` of each subset object (e.g. cl0, cl1, …), listed with counts in "Author subclusters merged".
- **Sorting varies by sample (Methods):**
  - C1–C3 and AD1 were FANS-sorted on DyeCycle Ruby singlets (nuclei only, no cell-type selection).
  - C4, C5, AD4 and AD5 were loaded unsorted because the Chromium chip clogged.
  - AD2 and AD3 clogged and were re-run as AD2b/AD3b with the 10x protocol, myelin-removal beads and a sucrose gradient, unsorted.
  - So unit -01 is **Mixed**, -02 and -03 are Unsorted, and -04 is Sorted.
- **Tissue:** "fresh frozen EC brain tissue", Bellvitge Hospital Brain Bank. **PMI is not reported** anywhere.
- **QC (Methods):** Scrublet doublet removal; nuclei excluded if >2.5% mitochondrial, <200 or >7,500 genes, or in the top 1% of UMIs. SCT integration.

### Issues and caveats

- **Not clinical AD:** every donor was asymptomatic at death. "ADN" means incipient neuropathology (Braak II, CERAD B), so these units aren't comparable to Braak V–VI AD units in other studies.
- **The "Other" row is large and uneven:** 26% of C5's nuclei, against 8–15% in the other units. C5 may have more vascular or other cells, or more nuclei left out of the subset objects; this can't be resolved without the expression data.
- **Excitatory neurons may be under-counted** in the typed rows compared with the paper (32% vs 39%). The difference sits in "Other".
- **Sorting differs within the Control unit,** and the protocol differs within the ADN unit (AD2b/AD3b used a different isolation). These batch differences are confounded with sample.
- **Single-donor units** (-03, -04) can't support group-level statistics.
- **Small study:** 10 donors and 27,706 nuclei.
- **Preprint (v3):** counts may change on publication. A later related paper (PMC12727228) has not been checked.

### To review

- [ ] Add parent rows for GSE287652 to `uos_table.csv` (4 units).
- [ ] Decide whether incipient-pathology units belong alongside clinical AD units, or should be flagged as a separate disease stage.
- [ ] If pericytes and endothelial cells are needed separately, parse the `General_clusters` expression data for markers (STEAP4/JAG1, FLT1/CLDN5).
- [ ] Decide what to do with the C5 and ADN1 single-donor units.
