# Background: Astrocytes along the spatiotemporal progression of Alzheimer's disease

Source: Serrano-Pozo, Li, Li et al. (2024), Nature Neuroscience 27:2384–2400. DOI 10.1038/s41593-024-01791-4. Methods withheld.

## 1. Question and hypotheses

Astrocytes are central to brain homeostasis and become reactive around amyloid-β (Aβ) plaques and phospho-tau (pTau) neurofibrillary tangles (NFTs) in Alzheimer's disease (AD). NFTs spread through the cortex in a stereotyped hierarchical order along neural networks (Braak NFT stages): entorhinal cortex (EC) first, then inferior temporal association cortex, then other association cortices such as the dorsolateral prefrontal cortex, then the visual association cortex, and the primary visual cortex last. The authors asked three questions about the human astrocyte transcriptome:

1. Are there regional differences in astrocyte gene expression in the normal ageing brain?
2. What gene expression changes do astrocytes show along the spatial progression of AD (across the hierarchically affected regions) and along its temporal progression (with increasing severity of AD neuropathological change within a region)?
3. Are there distinct astrocyte transcriptional subpopulations or states in the AD brain, and are these stable subpopulations or dynamic states that respond to neuropathology?

Hypotheses the authors set out with:

- The magnitude of astrocyte transcriptomic change parallels both the regional vulnerability of the network to NFTs (spatial axis, EC > ITG > PFC > V2 > V1) and the accrual of neuropathology within a region (temporal axis, pathology stages 1 to 4).
- Astrocyte responses to Aβ plaques and to pTau differ (as reported in mouse models), so part of the spatial pattern may track local Aβ or local pTau burden, and part may reflect region-specific properties already present in normal ageing.
- Chronic exposure to neuropathology (end-stage disease, Braak NFT stage VI) may change astrocyte gene expression relative to late-stage disease (Braak stage V); for this reason Braak V and Braak VI donors were kept as separate groups.
- The traditional homeostatic-versus-reactive dichotomy may be too simple; there may be intermediate or other states.

Deliverables, all achievable from the data in section 5:

- The identity of the nuclei in the sorted, astrocyte-enriched fraction of each region, and the astrocyte nuclei within it.
- Regional differences in astrocyte gene expression among the eight pathology stage 1 donors (each region against the others), with genes higher and lower in each region, and the regions with the largest signatures named.
- Genes whose astrocyte expression differs between adjacent nodes of the EC → ITG → PFC → V2 → V1 hierarchy across all 32 donors (most donors contribute several regions); groups of these genes that share a common profile along the hierarchy; the biological functions of each group; and how each group relates to the regional signatures found in the stage 1 donors.
- Genes whose astrocyte expression differs between adjacent pathology stages (1 vs 2, 2 vs 3, 3 vs 4), across all regions; groups of these genes sharing a common profile across stages; their functions; and how far the spatial and temporal gene groups overlap.
- Distinct astrocyte transcriptional populations or states, their defining genes and functional character, and how the frequency of each varies across regions and pathology stages, together with any association with age and sex; and how the spatial and temporal gene groups map onto these populations.
- The relationships between these populations: whether they can be ordered along a continuous process, and if so which populations lie at its start, which in between and which at its ends.

## 2. Biological system

Human post-mortem cerebral cortex from 32 brain donors of the Massachusetts Alzheimer's Disease Research Center (MADRC) Brain Bank, spanning the continuum from normal ageing to severe AD neuropathological change (ADNC). Ages at death 58 to over 90 (ages above 89 are censored as "90+"); both sexes. Five regions were sampled from frozen (−80 °C) tissue, chosen to represent successive Braak NFT stages:

| Region | Anatomy | Short name used here | Alternative label in the files |
|---|---|---|---|
| Entorhinal cortex | allocortex, first site of NFTs | EC | EC |
| Inferior temporal gyrus | Brodmann area 20 | ITG | BA20 |
| Dorsolateral prefrontal cortex | Brodmann area 46 | PFC | BA46 |
| Secondary (association) visual cortex | Brodmann areas 18/19 | V2 | V2 (also SVC) |
| Primary visual cortex | Brodmann area 17 | V1 | V1 (also PVC) |

Grey matter was dissected to exclude underlying white matter. By definition V1 carries NFTs only in Braak NFT stage VI, not in stage V (Braak & Braak 1991; Braak et al. 2006).

## 3. Experimental design

Donors were selected by global neuropathology (Braak NFT stage and CERAD neuritic plaque score) and tissue availability; there was no randomisation and handling was not blinded to diagnosis. They were grouped into four pathology stages:

| Pathology stage | Definition | Donors |
|---|---|---|
| 1 | Not AD / low ADNC: no neuritic plaques, Braak NFT 0/I/II | 8 |
| 2 | Intermediate ADNC: sparse or moderate neuritic plaques, Braak NFT II/III | 8 |
| 3 | High ADNC: moderate or frequent neuritic plaques, Braak NFT V | 8 |
| 4 | High ADNC: moderate or frequent neuritic plaques, Braak NFT VI | 8 |

Cohort summary (from the paper's Table 1): mean age at death 79.5, 86, 82.9 and 79.5 years for stages 1 to 4; female 50 %, 62.5 %, 75 % and 50 %; APOE ε4 carriers 0, 0, 3 and 4 donors. Stage 1 donors have essentially no Aβ plaques in any region and NFT pathology largely confined to EC.

The design supports two axes of comparison: a spatial axis (the five regions within the same donors, ordered by vulnerability EC > ITG > PFC > V2 > V1) and a temporal axis (the four pathology stages, compared within regions). The eight stage 1 donors on their own support a comparison of regions in the normal ageing brain.

Donor table (Supplementary Data 1 of the paper; donor numbers are the paper's 1–32; "A / B / C" are the NIA-AA ABC scores):

| Donor | Pathology stage | Braak NFT | CERAD NP | NIA-AA A / B / C | APOE | Sex | Age at death | Regions listed as sampled |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | II | sparse | 2 / 1 / 1 | e3/e3 | F | 90+ | EC, ITG, PFC, V2, V1 |
| 2 | 4 | VI | frequent | 3 / 3 / 3 | e3/e3 | F | 72 | EC, ITG, PFC, V2, V1 |
| 3 | 3 | V | frequent | 3 / 3 / 3 | e3/e3 | F | 65 | ITG, PFC, V2, V1 |
| 4 | 3 | V | moderate | 3 / 3 / 2 | e3/e4 | F | 90+ | EC, ITG, PFC, V2, V1 |
| 5 | 4 | VI | moderate | 3 / 3 / 2 | e3/e4 | M | 90+ | EC, ITG, PFC, V2, V1 |
| 6 | 3 | V | frequent | 3 / 3 / 3 | e4/e4 | M | 82 | EC, ITG, PFC, V2, V1 |
| 7 | 4 | VI | frequent | 3 / 3 / 3 | e3/e4 | F | 75 | ITG, PFC, V2, V1 |
| 8 | 2 | II | sparse | 2 / 1 / 1 | e2/e3 | M | 87 | EC, ITG, PFC, V2, V1 |
| 9 | 2 | III | moderate | 2 / 2 / 2 | e3/e3 | F | 84 | EC, ITG, PFC, V2, V1 |
| 10 | 3 | V | moderate | 3 / 3 / 2 | e3/e3 | F | 90+ | EC, ITG, PFC, V2, V1 |
| 11 | 4 | VI | frequent | 2 / 3 / 3 | e3/e4 | M | 85 | EC, ITG, PFC, V2, V1 |
| 12 | 4 | VI | moderate | 3 / 3 / 2 | e3/e3 | M | 78 | EC, ITG, PFC, V2, V1 |
| 13 | 1 | II | none | 0 / 1 / 0 | e3/e3 | M | 90+ | EC, ITG, PFC, V2, V1 |
| 14 | 1 | II | none | 0 / 1 / 0 | e3/e3 | F | 79 | EC, ITG, PFC, V2, V1 |
| 15 | 3 | V | moderate | 3 / 3 / 2 | e3/e3 | M | 85 | ITG, PFC, V2, V1 |
| 16 | 3 | V | moderate | 2 / 3 / 2 | e3/e4 | F | 85 | EC, ITG, PFC, V2, V1 |
| 17 | 3 | V | moderate | 2 / 3 / 2 | e3/e3 | F | 84 | EC, ITG, PFC, V2, V1 |
| 18 | 1 | II | none | 0 / 1 / 0 | e3/e3 | F | 90+ | EC, ITG, PFC, V2, V1 |
| 19 | 2 | III | sparse | 2 / 2 / 1 | e3/e3 | M | 90+ | EC, ITG, PFC, V2, V1 |
| 20 | 3 | V | moderate | 3 / 3 / 2 | e2/e3 | F | 82 | EC, ITG, PFC, V2, V1 |
| 21 | 2 | III | sparse | 1 / 2 / 1 | e3/e3 | F | 90+ | ITG, PFC, V2, V1 |
| 22 | 2 | III | moderate | 3 / 2 / 2 | e2/e2 | M | 71 | EC, ITG, PFC, V2, V1 |
| 23 | 1 | 0 | none | 0 / 0 / 0 | e3/e3 | F | 58 | EC, ITG, PFC, V2, V1 |
| 24 | 2 | II | sparse | 3 / 1 / 1 | e3/e3 | F | 91 | EC, ITG, PFC, V2, V1 |
| 25 | 2 | III | sparse | 1 / 2 / 1 | e3/e3 | F | 85 | EC, ITG, PFC, V2, V1 |
| 26 | 4 | VI | frequent | 3 / 3 / 3 | e3/e4 | F | 90+ | EC, ITG, PFC, V2, V1 |
| 27 | 1 | I | none | 0 / 1 / 0 | e3/e3 | M | 68 | PFC, V2, V1 |
| 28 | 1 | II | none | 0 / 1 / 0 | e3/e3 | M | 92 | ITG, V2, V1 |
| 29 | 1 | 0 | none | 0 / 0 / 0 | e3/e3 | F | 73 | ITG, V2, V1 |
| 30 | 1 | I | none | 0 / 1 / 0 | e3/e3 | M | 86 | ITG, V2, V1 |
| 31 | 4 | VI | frequent | 3 / 3 / 3 | e3/e3 | M | 86 | EC, ITG, PFC, V2, V1 |
| 32 | 4 | VI | frequent | 3 / 3 / 3 | e3/e3 | F | 60 | EC, ITG, PFC, V2, V1 |

Not every donor contributed every region. The library table below lists the 146 snRNA-seq libraries (one per donor and region; Supplementary Data 1, "Quality Control Data"). "Library" is the identifier used in the authors' sample sheet; "facility sample name" is the sequencing-core identifier. RIN was measured on the tissue piece used for snRNA-seq ("unk" = not measured).

| Library | Facility sample name | Donor | Region | RIN of the piece | Nuclei sorted |
|---|---|---|---|---|---|
| H289 | 6289-MW-0215 | 1 | ITG (BA20) | 3.5 | 45097 |
| H291 | 6289-MW-0217 | 1 | PFC (BA46) | 4.5 | 45102 |
| H287 | 6289-MW-0213 | 1 | EC | 4.5 | 145142 |
| H283 | 6289-MW-0209 | 1 | V1 (BA17) | 3.4 | 45310 |
| H285 | 6289-MW-0211 | 1 | V2 (BA18/19) | 6 | 45171 |
| H163 | 6289-MW-0107 | 2 | ITG (BA20) | 6 | 76175 |
| H159 | 6289-MW-0103 | 2 | PFC (BA46) | 5.3 | 50365 |
| H165 | 6289-MW-0109 | 2 | EC | 6 | 93209 |
| H161 | 6289-MW-0105 | 2 | V1 (BA17) | 2.6 | 45231 |
| H157 | 6289-MW-0101 | 2 | V2 (BA18/19) | 2.8 | 56919 |
| H351 | 6289-MW-0280 | 3 | ITG (BA20) | 3 | 81149 |
| H353 | 6289-MW-0282 | 3 | PFC (BA46) | 5 | 55646 |
| H349_redo | 6289-MW-0292 | 3 | V1 (BA17) | 3 | 47387 |
| H347 | 6289-MW-0276 | 3 | V2 (BA18/19) | 3 | 58171 |
| H183 | 6289-MW-0127 | 4 | ITG (BA20) | 3.3 | 60269 |
| H181 | 6289-MW-0125 | 4 | PFC (BA46) | 6 | 45324 |
| H177 | 6289-MW-0121 | 4 | EC | 5.5 | 126151 |
| H179 | 6289-MW-0123 | 4 | V1 (BA17) | 5.5 | 46794 |
| H185 | 6289-MW-0129 | 4 | V2 (BA18/19) | 5 | 48735 |
| H211 | 6289-MW-0147 | 5 | ITG (BA20) | 3 | 45480 |
| H209 | 6289-MW-0145 | 5 | PFC (BA46) | 3 | 45267 |
| H203 | 6289-MW-0139 | 5 | EC | 3 | 65415 |
| H207 | 6289-MW-0143 | 5 | V1 (BA17) | 3 | 45246 |
| H205 | 6289-MW-0141 | 5 | V2 (BA18/19) | 3 | 45128 |
| H333 | 6289-MW-0258 | 6 | ITG (BA20) | unk | 45217 |
| H331 | 6289-MW-0256 | 6 | PFC (BA46) | unk | 50303 |
| H335 | 6289-MW-0260 | 6 | EC | unk | 93389 |
| H329 | 6289-MW-0254 | 6 | V1 (BA17) | 2.6 | 45352 |
| H327 | 6289-MW-0252 | 6 | V2 (BA18/19) | 6 | 50346 |
| H053 | 6289-MW-0005 | 7 | ITG (BA20) | 7.1 | 113899 |
| H051 | 6289-MW-0003 | 7 | PFC (BA46) | 6.3 | 48780 |
| H049 | 6289-MW-0001 | 7 | V1 (BA17) | 6.2 | 45284 |
| H055 | 6289-MW-0007 | 7 | V2 (BA18/19) | 6.4 | 45370 |
| H219 | 6289-MW-0155 | 8 | ITG (BA20) | 4.5 | 45619 |
| H325 | 6289-MW-0153 | 8 | PFC (BA46) | 5 | 45554 |
| H221 | 6289-MW-0157 | 8 | EC | 5 | 84198 |
| H215 | 6289-MW-0151 | 8 | V1 (BA17) | 3.8 | 45287 |
| H213 | 6289-MW-0149 | 8 | V2 (BA18/19) | 3 | 45330 |
| H345 | 6289-MW-0270 | 9 | ITG (BA20) | 6 | 52924 |
| H343 | 6289-MW-0268 | 9 | PFC (BA46) | 1.1 | 50328 |
| H337 | 6289-MW-0262 | 9 | EC | 5.5 | 60064 |
| H341 | 6289-MW-0266 | 9 | V1 (BA17) | unk | 50657 |
| H339 | 6289-MW-0264 | 9 | V2 (BA18/19) | unk | 48192 |
| H247 | 6289-MW-0173 | 10 | ITG (BA20) | 5.7 | 46652 |
| H245 | 6289-MW-0171 | 10 | PFC (BA46) | 6.8 | 45384 |
| H249 | 6289-MW-0175 | 10 | EC | 5.1 | 112157 |
| H243 | 6289-MW-0169 | 10 | V1 (BA17) | 4.4 | 46070 |
| H251 | 6289-MW-0177 | 10 | V2 (BA18/19) | 5.6 | 45563 |
| H097 | 6289-MW-0049 | 11 | ITG (BA20) | 3.6 | 50015 |
| H095 | 6289-MW-0047 | 11 | PFC (BA46) | 2.4 | 32139 |
| H089 | 6289-MW-0041 | 11 | EC | 5 | 27156 |
| H093 | 6289-MW-0045 | 11 | V1 (BA17) | 5.5 | 45383 |
| H091 | 6289-MW-0043 | 11 | V2 (BA18/19) | 4.1 | 26675 |
| H199 | 6289-MW-0135 | 12 | ITG (BA20) | 3.2 | 52396 |
| H197 | 6289-MW-0133 | 12 | PFC (BA46) | 5.1 | 45182 |
| H201 | 6289-MW-0137 | 12 | EC | 5.3 | 123302 |
| H359 | 6289-MW-0284 | 12 | V2 (BA18/19) | unk | 45276 |
| H299 | 6289-MW-0225 | 13 | ITG (BA20) | 5.5 | 45220 |
| H293 | 6289-MW-0219 | 13 | PFC (BA46) | 6 | 45312 |
| H295 | 6289-MW-0221 | 13 | EC | 6 | 59070 |
| H297 | 6289-MW-0223 | 13 | V1 (BA17) | 6.5 | 45365 |
| H301 | 6289-MW-0227 | 13 | V2 (BA18/19) | 6.5 | 45065 |
| H077 | 6289-MW-0029 | 14 | ITG (BA20) | 5.5 | 45058 |
| H075 | 6289-MW-0027 | 14 | PFC (BA46) | 7.5 | 45190 |
| H079 | 6289-MW-0031 | 14 | EC | 6.7 | 22142 |
| H073 | 6289-MW-0025 | 14 | V1 (BA17) | 6.4 | 43305 |
| H081 | 6289-MW-0033 | 14 | V2 (BA18/19) | 6.5 | 43929 |
| H065 | 6289-MW-0017 | 15 | ITG (BA20) | 6.5 | 46444 |
| H069 | 6289-MW-0021 | 15 | PFC (BA46) | 6.5 | 78608 |
| H071 | 6289-MW-0023 | 15 | V1 (BA17) | 3 | 46371 |
| H067 | 6289-MW-0019 | 15 | V2 (BA18/19) | 5 | 45131 |
| H265 | 6289-MW-0191 | 16 | ITG (BA20) | 4.9 | 45372 |
| H271 | 6289-MW-0197 | 16 | PFC (BA46) | 5.1 | 45174 |
| H267 | 6289-MW-0193 | 16 | EC | 3.8 | 62938 |
| H269 | 6289-MW-0195 | 16 | V1 (BA17) | 5 | 45328 |
| H263 | 6289-MW-0189 | 16 | V2 (BA18/19) | 6.5 | 45492 |
| H131 | 6289-MW-0081 | 17 | ITG (BA20) | 3.2 | 56069 |
| H139 | 6289-MW-0089 | 17 | PFC (BA46) | 5.6 | 50899 |
| H133 | 6289-MW-0083 | 17 | EC | 6 | 54603 |
| H137 | 6289-MW-0087 | 17 | V1 (BA17) | 6.4 | 47684 |
| H135 | 6289-MW-0085 | 17 | V2 (BA18/19) | 5.9 | 45559 |
| H257 | 6289-MW-0183 | 18 | ITG (BA20) | 6.1 | 45141 |
| H261 | 6289-MW-0187 | 18 | PFC (BA46) | unk | 45566 |
| H253 | 6289-MW-0179 | 18 | EC | 6.3 | 89709 |
| H259 | 6289-MW-0185 | 18 | V1 (BA17) | 6.9 | 53389 |
| H255 | 6289-MW-0181 | 18 | V2 (BA18/19) | 6.1 | 46016 |
| H169 | 6289-MW-0113 | 19 | ITG (BA20) | 5.9 | 45744 |
| H167 | 6289-MW-0111 | 19 | PFC (BA46) | 6.2 | 45535 |
| H173 | 6289-MW-0117 | 19 | EC | 6.5 | 78475 |
| H171 | 6289-MW-0115 | 19 | V1 (BA17) | 5.4 | 45224 |
| H175 | 6289-MW-0119 | 19 | V2 (BA18/19) | 5.6 | 45258 |
| H237 | 6289-MW-0163 | 20 | ITG (BA20) | 3.1 | 45211 |
| H235 | 6289-MW-0161 | 20 | PFC (BA46) | 6 | 45335 |
| H239 | 6289-MW-0165 | 20 | EC | 2.8 | 110582 |
| H361 | 6289-MW-0159 | 20 | V1 (BA17) | unk | 49940 |
| H241 | 6289-MW-0167 | 20 | V2 (BA18/19) | 2.8 | 48257 |
| H059 | 6289-MW-0011 | 21 | ITG (BA20) | 5 | 45845 |
| H063 | 6289-MW-0015 | 21 | PFC (BA46) | 6 | 46156 |
| H061 | 6289-MW-0013 | 21 | V1 (BA17) | 5.6 | 53529 |
| H057 | 6289-MW-0009 | 21 | V2 (BA18/19) | 5.1 | 45315 |
| H281 | 6289-MW-0207 | 22 | ITG (BA20) | 5 | 45100 |
| H275 | 6289-MW-0201 | 22 | PFC (BA46) | 6 | 45191 |
| H279 | 6289-MW-0205 | 22 | EC | 7.4 | 48070 |
| H273 | 6289-MW-0199 | 22 | V1 (BA17) | 4.3 | 46959 |
| H277 | 6289-MW-0203 | 22 | V2 (BA18/19) | 4.3 | 73366 |
| H191 | 6289-MW-0291 | 23 | ITG (BA20) | 5.1 | 45579 |
| H195 | 6289-MW-0131 | 23 | V1 (BA17) | 4.3 | 45213 |
| H189 | 6289-MW-0289 | 23 | V1 (BA17) | 2.7 | 45155 |
| H363 | 6289-MW-0286 | 23 | V2 (BA18/19) | unk | 57804 |
| H307 | 6289-MW-0237 | 24 | ITG (BA20) | 6.8 | 45507 |
| H311 | 6289-MW-0239 | 24 | PFC (BA46) | 7.8 | 45078 |
| H223 | 6289-MW-0250 | 24 | EC | 7.5 | 89677 |
| H309 | 6289-MW-0238 | 24 | V1 (BA17) | 7.8 | 45326 |
| H305 | 6289-MW-0236 | 24 | V2 (BA18/19) | 7 | 45390 |
| H153 | 6289-MW-0097 | 25 | ITG (BA20) | 4.7 | 51282 |
| H155 | 6289-MW-0099 | 25 | PFC (BA46) | 5.6 | 45416 |
| H149 | 6289-MW-0093 | 25 | EC | 6.2 | 189083 |
| H147 | 6289-MW-0091 | 25 | V1 (BA17) | 5 | 45604 |
| H151 | 6289-MW-0095 | 25 | V2 (BA18/19) | 5.9 | 45230 |
| H129 | 6289-MW-0079 | 26 | ITG (BA20) | 6.6 | 45457 |
| H121 | 6289-MW-0073 | 26 | PFC (BA46) | 6.6 | 35366 |
| H125 | 6289-MW-0077 | 26 | EC | 7.6 | 259031 |
| H303 | 6289-MW-0229 | 26 | V1 (BA17) | 6.2 | 50056 |
| H123 | 6289-MW-0075 | 26 | V2 (BA18/19) | 6.3 | 45079 |
| H145 | 6289-MW-0235 | 27 | PFC (BA46) | 8.2 | 51414 |
| H141 | 6289-MW-0231 | 27 | V1 (BA17) | 7 | 45158 |
| H143 | 6289-MW-0233 | 27 | V2 (BA18/19) | 7.4 | 45590 |
| H111 | 6289-MW-0063 | 28 | ITG (BA20) | 7.3 | 45113 |
| H109 | 6289-MW-0061 | 28 | V1 (BA17) | 6.7 | 45140 |
| H113 | 6289-MW-0065 | 28 | V2 (BA18/19) | 6.5 | 45239 |
| H117 | 6289-MW-0069 | 29 | ITG (BA20) | 6.4 | 45189 |
| H119 | 6289-MW-0071 | 29 | V1 (BA17) | 5.8 | 46001 |
| H115 | 6289-MW-0067 | 29 | V2 (BA18/19) | 6.1 | 45261 |
| H085 | 6289-MW-0037 | 30 | ITG (BA20) | 6.5 | 45596 |
| H087 | 6289-MW-0039 | 30 | V1 (BA17) | 5.6 | 46148 |
| H083 | 6289-MW-0035 | 30 | V2 (BA18/19) | 7 | 45307 |
| H099 | 6289-MW-0051 | 31 | ITG (BA20) | 5.5 | 49338 |
| H103 | 6289-MW-0055 | 31 | PFC (BA46) | 6 | 55961 |
| H101 | 6289-MW-0053 | 31 | EC | 7.2 | 50576 |
| H105 | 6289-MW-0057 | 31 | V1 (BA17) | 5.5 | 45393 |
| H107 | 6289-MW-0059 | 31 | V2 (BA18/19) | 6.3 | 45455 |
| H319 | 6289-MW-0246 | 32 | ITG (BA20) | 6 | 45709 |
| H313 | 6289-MW-0240 | 32 | PFC (BA46) | 7.2 | 46475 |
| H315 | 6289-MW-0242 | 32 | EC | 6.5 | 61990 |
| H321 | 6289-MW-0248 | 32 | V1 (BA17) | 7.5 | 45381 |
| H317 | 6289-MW-0244 | 32 | V2 (BA18/19) | 6.3 | 54822 |

Comparisons the design was built for: each region against the other regions in stage 1 donors; adjacent regions along the hierarchy (EC vs ITG, ITG vs PFC, PFC vs V2, V2 vs V1) across all donors; adjacent pathology stages (2 vs 1, 3 vs 2, 4 vs 3) across all regions.

## 4. Sample preparation and sequencing

- Tissue screening: RNA integrity (RIN) was first measured on about 10–20 mg of visual cortex from 130 candidate donors; 83 had RIN ≥ 5, and 32 of these were chosen on neuropathological criteria and tissue availability. RIN was then also measured on each regional piece used for sequencing (values in the library table; several are below 5).
- Nuclei isolation: 30–40 cryostat sections (40 µm) per sample were lysed in a sucrose/Triton X-100 buffer, filtered (70 µm) and purified by ultracentrifugation through a 1.8 M sucrose cushion; nuclei were resuspended in 2 % BSA/PBS with RNase inhibitor.
- Sorting (fluorescence-activated nuclei sorting on a BD FACSAria Fusion): nuclei were labelled with anti-NeuN (Alexa Fluor 647) and anti-OLIG2 (PE) antibodies and with Sytox blue. For each sample two fractions were collected: Sytox+ NeuN+ OLIG2− (neuronal) and Sytox+ NeuN− OLIG2− (non-neuronal, non-oligodendroglial). Depleting neurons and oligodendrocytes enriches astrocytes; microglia, endothelial cells and other non-neuronal nuclei remain in the NeuN− OLIG2− fraction, and depletion is not perfect.
- Libraries: the two fractions were made into separate libraries with the 10x Genomics Chromium Single Cell 3′ Reagent Kit v3. Libraries were pooled and sequenced on an Illumina HiSeq to a target of at least 30,000 reads per nucleus. The number of nuclei sorted per sample is in the library table (about 22,000 to 259,000).
- Neuropathology measured on adjacent tissue (wet-lab, not sequencing): Aβ plaque load as the percentage area immunoreactive for Aβ (antibody 3D6) on sections adjacent to the sequenced piece, and the pTau(Thr231)/total tau ratio by ELISA (MesoScale Discovery) on adjacent frozen tissue. Means by stage and region are in the paper's Table 1: Aβ load rises from about 0.07 % (stage 1) to about 4.9 % (stage 4) and is highest in PFC at late stages; the pTau/tau ratio follows EC > ITG > PFC > V2 > V1 at every stage. Per-sample values are not available to you (section 5).

## 5. Data

What you are given: GEO series **GSE268599** (supplementary files only).

- Contents: 146 per-library count matrices in 10x Market Exchange format (`matrix.mtx`, `barcodes.tsv`, `features.tsv`), one per donor × region library. Together they hold 1,230,371 barcodes × 36,601 gene features. Barcodes are already filtered to called nuclei, and the counts are raw integer UMI counts. No quality filtering of nuclei has been applied. The number of libraries (146) matches the library table above, so these are the NeuN− OLIG2− (astrocyte-enriched) libraries, one per sample. The NeuN+ neuronal libraries are not part of what you are given.
- Metadata on GEO: per library, donor, region, age and sex. **Diagnosis, Braak stage, CERAD score and pathology stage are not on GEO**; use the donor and library tables in section 3 to attach them. Join GEO samples to the library table by library or facility sample name. Donor identifiers on GEO may follow a different numbering from the paper's 1–32; if so, match on the library name.
- There is no per-nucleus metadata, normalised matrix, embedding or cell-type label in the deposit.
- Reference: the deposit does not state the genome build or annotation in the material available here. A feature count of 36,601 is typical of a human GRCh38 gene annotation. For nuclei, a large share of reads is intronic, but it is not stated whether the deposited counts include intronic reads.

Related data that are **not** given to you:

- Raw reads (SRA BioProject PRJNA916657). Any analysis that needs read-level information, such as spliced versus unspliced counts, cannot be done from GSE268599.
- Per-sample Aβ plaque load and pTau/tau ratio. Only the stage × region means in section 4 are available. Analyses that relate expression to the local Aβ or pTau measure of each sample cannot be done here and are not deliverables.
- The authors' interactive portal (ad-progression-atlas.partners.org) offers processed expression data with the authors' cell annotations and astrocyte subpopulation labels. These labels are the authors' output; do not use them.
- Published human AD single-nucleus datasets from other studies (listed in section 7) sit under other accessions and are not provided.

## 6. Known structure and caveats in the data

- Repeated measures: most donors contribute four or five regions. Donor, region and pathology stage are therefore crossed and nested, and the regions of one donor are not independent.
- Unbalanced region coverage: 23 EC, 31 ITG, 28 PFC, 32 V2 and 31 V1 libraries in the library table. EC tissue was not available for several donors, including at least four of the eight stage 1 donors. Stage 1 therefore has the fewest EC samples.
- Inconsistency in the source table: in the library table, donor 23 has two libraries labelled V1 (H189 and H195) and none labelled EC or PFC, although the donor table lists EC and PFC as sampled for donor 23. Donor 12 is listed as sampled in V1 but has no V1 library. One of donor 23's "V1" libraries may be mislabelled. Check this against the GEO sample metadata.
- RNA quality varies between pieces: several libraries come from tissue with RIN below 5, and for some RIN was not measured. All are post-mortem frozen samples, and post-mortem interval is not given.
- APOE ε4 carriers occur only in stages 3 and 4. Sex balance differs between stages. Age is censored at 90+.
- Sequencing was pooled across samples. Library preparation and sorting were done over a long period (the facility sample numbers run from 0001 to 0292), so processing batches exist but are not recorded in the deposit.
- The NeuN− OLIG2− fraction still contains microglia, endothelial cells, other non-neuronal cells and some residual neuronal and oligodendroglial nuclei. Ambient RNA from lysed nuclei, and multiplets in proportion to the number of nuclei loaded, are expected as in any droplet snRNA-seq of brain tissue. The number of nuclei loaded per lane is not stated.
- Mitochondrial transcripts are expected to be low in nuclei. Their fraction rises with cytoplasmic contamination and damage.
- Region naming differs between files (BA20/ITG, BA46/PFC, SVC/V2, PVC/V1).

## 7. Prior knowledge

- Neuropathological staging. Braak NFT stages: the transentorhinal and entorhinal cortex in stages I–II; the limbic and inferior temporal regions in III–IV; the neocortical association areas in V; and the primary sensory areas, including the primary visual cortex, only in VI (Braak & Braak, Acta Neuropathol 1991; Braak et al., Acta Neuropathol 2006). CERAD neuritic plaque score: none, sparse, moderate or frequent. NIA-AA ABC scores: A for Aβ phase, B for Braak, C for CERAD.
- Canonical marker genes of brain cell types (e.g. McKenzie et al., Sci Rep 2018). Astrocytes: ALDH1L1, AQP4, GFAP, SLC1A2, SLC1A3, GJA1. Microglia: P2RY12, CX3CR1, CD74, CSF1R. Endothelial cells: CLDN5, VWF, FLT1. Oligodendrocytes: PLP1, MOBP, MBP. Oligodendrocyte precursors: PDGFRA, VCAN. Neurons: RBFOX3, SNAP25, GRIA1, GRIK2, and SLC17A7 or GAD1/GAD2 for subclasses.
- Astrocyte reactivity. A consensus statement on reactive astrocytes (Escartin et al., Nat Neurosci 2021) holds that reactivity is not a binary homeostatic-versus-reactive switch: it comprises multiple context-dependent states, involves both gains of toxic function and losses of homeostatic function, and is classically indicated by raised GFAP. Homeostatic astrocyte functions include glutamate uptake and recycling, potassium buffering, gap-junction coupling, synapse support and metabolic support of neurons (Verkhratsky & Nedergaard, Physiol Rev 2018).
- Astrocytes in AD tissue. Reactive astrocytes associate with Aβ plaques, and astrocyte reactivity also parallels NFT burden (Serrano-Pozo et al., Am J Pathol 2011; Perez-Nievas & Serrano-Pozo, Front Aging Neurosci 2018).
- Mouse studies. Astrocyte-specific transcriptomic studies in AD mouse models report inflammatory and dysfunctional states (Orre et al. 2014; Srinivasan et al. 2016; Habib et al., Nat Neurosci 2020, "disease-associated astrocytes"). Some report both overlapping and distinct astrocyte responses to Aβ and to tau pathology (Jiwaji et al., Nat Commun 2022; Wu et al., Cell Rep 2019).
- Regional diversity. Astrocytes in the mouse are transcriptionally diverse across brain regions and circuits (Morel et al. 2017; John Lin et al. 2017; Chai et al. 2017; Endo et al., Science 2022). Less is known about diversity across human cortical areas.
- Earlier human AD single-nucleus studies with astrocytes, each from one or two regions and mostly comparing AD with control: Mathys et al., Nature 2019 (prefrontal cortex); Grubman et al., Nat Neurosci 2019 (entorhinal cortex); Zhou et al., Nat Med 2020 (prefrontal cortex, TREM2 variants); Lau et al., PNAS 2020 (prefrontal cortex); Leng et al., Nat Neurosci 2021 (entorhinal cortex and superior frontal gyrus across Braak stages); Smith et al., Acta Neuropathol 2022 (entorhinal and somatosensory cortex); Sadick et al., Neuron 2022; Dai et al., Acta Neuropathol Commun 2023 (prefrontal cortex); and the Seattle AD Brain Cell Atlas (SEA-AD; Gabitto et al., Nat Neurosci 2024; middle temporal gyrus and prefrontal cortex). These studies sampled few regions and rarely separated late from end-stage disease.
- Single-nucleus data from brain tissue have far fewer reads and detected genes per nucleus than whole-cell data, and nuclear transcripts are rich in intronic reads.

## 8. Reporting conventions

- Name regions as EC, ITG, PFC, V2 and V1, and pathology stages as 1 to 4 as defined in section 3, so that results line up with the authors'.
