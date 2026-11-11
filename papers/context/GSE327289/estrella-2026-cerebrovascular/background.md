# Background: Cerebrovascular single-nucleus transcriptomes in Alzheimer's disease and primary tauopathies

Source: Estrella et al. (2026), Research Square preprint (not peer reviewed). DOI 10.21203/rs.3.rs-10197270/v1. Methods withheld.

## 1. Question and hypotheses

Cerebrovascular alterations (reduced perfusion, altered blood-brain barrier permeability) are reported in Alzheimer's disease (AD) and also in other dementias, and reduced perfusion tracks with tau pathology. AD combines amyloid β plaques with tau tangles; the primary tauopathies corticobasal degeneration (CBD), Pick's disease (PiD) and progressive supranuclear palsy (PSP) have tau pathology largely without amyloid β plaques. The authors' earlier single-nucleus work on brain endothelial cells in AD found an unexpected rise in heat shock protein family genes, among other changes associated with disease stage (Bryant et al. 2023).

The question: are the transcriptional changes in cerebrovascular cells shared between AD and the primary tauopathies, or disease-specific, and does comparing AD with tauopathies that lack plaques separate the contribution of amyloid β from that of tau?

Hypotheses the authors set out with:
- Some vascular transcriptional changes may be shared between AD and the primary tauopathies, and some may be disease-specific; the balance between the two is the question.
- The heat shock signature previously seen in AD endothelial cells may be a general cerebrovascular response across tauopathies rather than specific to AD.
- Vascular-associated cell types beyond endothelial cells (smooth muscle cells, pericytes, perivascular macrophages, fibroblasts and infiltrating peripheral immune cells) may also be affected.

Deliverables, each to be derived from the GEO deposit described in section 5:
1. The vascular-associated cell types present in the data, including the arterial, capillary and venous zones of the endothelium and the kinds of immune cells, with the number of nuclei of each.
2. The composition of these cell types in each diagnosis and in each donor, and whether the proportions of each type differ between diagnoses.
3. For each vascular-associated cell type, the genes whose expression differs in each disease (AD, CBD, PiD, PSP) relative to controls, and which of these changes are shared between diseases and which are specific to one.
4. The biological processes those changes represent in capillary endothelial cells, with particular attention to the heat shock response and to whether any processes separate AD from the tauopathies.
5. The expression of genes at AD genetic risk loci across the vascular-associated cell types, and which of these risk genes change in capillary endothelial cells in each disease.
6. Optional: whether the incidental amyloid β pathology present in some PSP donors influences the changes seen in PSP relative to controls.

## 2. Biological system

Human, post-mortem brain. Tissue: inferior temporal gyrus (ITG, Brodmann area 20), a region commonly affected by tau aggregation in AD and in the primary tauopathies (Kovacs et al. 2020; Jack et al. 2024; Dickson et al. 2002; Irwin et al. 2016). Grey matter only: white matter was excluded at dissection.

Conditions: neuropathologically confirmed AD, CBD, PiD and PSP, and healthy aged controls. In CBD and PSP, inclusions of mostly 4R tau accumulate in neurons, astrocytes and oligodendrocytes; PiD has round 3R tau inclusions (Pick bodies) in neurons and oligodendrocytes and marked cortical atrophy; AD has neurofibrillary tangles plus amyloid β plaques (Chung et al. 2021; Parra Bravo et al. 2024). Some CBD and PSP donors have areas of amyloid β positivity in ITG but CERAD neuritic plaque scores of none or sparse. The region chosen had minimal cerebral amyloid angiopathy (CAA): three donors had CAA score 2, two had score 3 and one had score 4 (Olichney et al. 1995 scale); all others 0 or not available.

Donors came from the Massachusetts Alzheimer's Disease Research Center brain bank. Ages at death range roughly from the mid-60s to the 80s (table in section 3); both sexes are represented.

## 3. Experimental design

71 donors: 7 controls (CTRL), 16 AD, 7 CBD, 8 PiD, 33 PSP. One ITG sample per donor. The design was built for four comparisons, each disease against the controls (AD vs CTRL, CBD vs CTRL, PiD vs CTRL, PSP vs CTRL), and for comparing AD with the tauopathies.

Donors come from two cohorts: an AD cohort (previously studied, Bryant et al. 2023; AD Progression Atlas) and a tauopathy cohort (CBD, PiD, PSP). Five control donors are shared between the two cohorts; two further controls belong only to the AD cohort.

Group summary (Table 1 of the paper; per-donor values are in the deposit metadata):

| | CTRL (n = 7) | AD (n = 16) | CBD (n = 7) | PiD (n = 8) | PSP (n = 33) |
|---|---|---|---|---|---|
| Age at death, mean ± s.d. | 80 ± 12 | 81 ± 9 | 66 ± 6 | 65 ± 16 | 72 ± 7 |
| Female, n (%) | 4 (57.1) | 10 (62.5) | 2 (28.5) | 3 (37.5) | 16 (48.5) |
| Post-mortem interval, mean ± s.d. (h) | 16.8 ± 6.8 | 17.0 ± 9.5 | 24.6 ± 13.1 | 20.4 ± 10.9 | 18.9 ± 14.3 |
| APOE ε4 carriers, n (%) | 0 (0) | 7 (43.8) | 1 (14.3) | 2 (25.0) | 6 (18.2) |
| CERAD neuritic plaque score | None | Moderate or frequent | None | None | None |
| MAPT H2 carriers, n (%) | 1 (14.3) | NA | 3 (42.9) | 2 (25.0) | 3 (9.1) |
| RIN, mean ± s.d. | 6.0 ± 0.5 | 4.7 ± 1.6 | 4.4 ± 0.9 | 3.9 ± 0.9 | 4.8 ± 1.0 |

ADNC A/B/C scores: controls A0, B1, C0 (one C1); AD A2–A3, B3, C2–C3; tauopathy donors mostly 0 or not available, with a few PSP donors at A1–A2 and B1–B2.

Each donor's tissue was also measured for aggregated tau (HT7–HT7 single-molecule array on ITG lysate) and for amyloid β burden (3D6 immunohistochemistry, percentage tissue area, on cryosections adjacent to those used for sequencing). These per-donor values are carried in the deposit metadata (section 5).

## 4. Sample preparation and sequencing

Frozen ITG blocks were cut on a cryostat; RNA quality was checked on each block (RIN above). Nuclei were extracted from adjacent sections, labelled with antibodies to NeuN and Olig2, and sorted by fluorescence-activated nuclei sorting to collect the NeuN−/Olig2− fraction, i.e. a fraction depleted of neurons and oligodendrocytes and enriched for vascular, immune and other glial nuclei (protocol as in Bryant et al. 2023). Libraries were prepared with the 10x Genomics Chromium Single Cell 3′ Reagent Kit v3 and sequenced on an Illumina HiSeq 2000 from pooled samples, to about 30,000 reads per nucleus. Reads were counted against the human GRCh38 genome with intronic (pre-mRNA) reads included, as is usual for nuclei.

## 5. Data

What is in GSE327289 (from inspection of the downloaded files):
- A Seurat v5 object (`.rds`) holding 37,265 nuclei × 17,191 genes, with both raw integer counts and a normalised layer, plus per-sample count matrices (`.mtx`) in `RAW.tar`.
- The nuclei in the deposit are vascular-associated and immune nuclei only; astrocytes and microglia from the sorted fraction are not included. The cell and gene numbers indicate that the deposit is already restricted to nuclei and genes the authors retained, not raw droplets.
- Rich per-nucleus metadata: donor, diagnosis (CTRL, AD, CBD, PiD, PSP), age, sex, APOE genotype, Braak stage, Thal phase, CERAD score, ADNC scores, aggregated-tau (HT7 SIMOA) and 3D6 amyloid β values.
- The object also carries the authors' own cell-type labels (at a major and a finer level) and may carry their cluster assignments and embeddings. These are the authors' output: do not use them for any deliverable. Work from the counts and the donor-level metadata.
- Caution: in `RAW.tar`, paired GSMs hold byte-identical matrices, so concatenating all GSMs double-counts nuclei. Use the `.rds` object, or de-duplicate the matrices, to obtain the 37,265 unique nuclei.

What is elsewhere or not public:
- Raw FASTQ files for a subset of the samples (the AD cohort) are in SRA under PRJNA916657; FASTQs for the remaining samples are not public. The agent is not given FASTQs.
- Donor genotypes (from a genotyping array on cerebellar DNA) are not public.
- Protein measurements from immunofluorescence of the contralateral hemisphere, and 3D vessel measurements from cleared tissue, are not public.
- Astrocyte and microglia nuclei from the same donors are not in this deposit.
- Supplementary Table (Excel) of the paper is not given to the agent.
- A list of AD GWAS risk genes is published by Yang et al. (2022, Nature 603:885) in its supplementary material; it is public but is not part of the deposit.

## 6. Known structure and caveats in the data

- Two cohorts processed for different studies (AD cohort and tauopathy cohort) contribute donors; five controls appear in both cohorts. Batch structure therefore partly coincides with diagnosis.
- Diagnosis groups are unbalanced (PSP 33 donors, CBD 7, CTRL 7) and differ in age (tauopathy donors younger than AD and control donors), sex ratio and APOE ε4 frequency.
- RNA quality is modest and differs between groups (controls RIN about 6, PiD about 3.9).
- Nuclei counts per donor vary; donors contribute unequal numbers of nuclei of each type, and nuclei are nested within donors.
- Some PSP and CBD donors carry incidental amyloid β; six donors have CAA scores of 2–4.
- The sort depleted neurons and oligodendrocytes but may not have removed them completely; mitochondrial fraction and multiplets are the usual concerns for nuclei from frozen post-mortem tissue.

## 7. Prior knowledge

- Marker genes of human brain vascular-associated cells (Yang et al. 2022, Nature; Serrano-Pozo et al. 2021, Nat Aging): endothelial cells CLDN5, VWF; pericytes ABCC9, SLC6A12; smooth muscle cells MYH11, SLIT3; perivascular macrophages CD163, F13A1; fibroblasts PDGFRA, FBLN1.
- Yang et al. (2022) describe a human brain vascular atlas with arterial, capillary and venous endothelial zonation, pericyte and smooth muscle subtypes, perivascular fibroblasts and perivascular macrophages.
- Reference atlases of human blood immune cells exist for classifying T cell and NK cell subsets.
- Yang et al. (2022) list AD GWAS genes.
- In AD, neuroimaging indicates reduced cerebral perfusion early in disease and blood-brain barrier breakdown (Iturria-Medina et al. 2016; Montagne et al. 2015, 2020; Ruitenberg et al. 2005); perfusion abnormalities are also reported in frontotemporal dementia and other dementias (Binnewijzend et al. 2014; Dopper et al. 2016) and are associated with tau burden (Albrecht et al. 2020; Weigand et al. 2022; Houck et al. 2025).
- Bryant et al. (2023, J Neurosci 43:4541) characterised brain endothelial cells along the AD spatiotemporal progression and found heat shock protein genes upregulated with disease.

## 8. Reporting conventions

- Report cell-type proportions per donor as well as per diagnosis.
- Report each disease against the control group separately, with the direction of change and a measure of significance corrected for multiple testing.
