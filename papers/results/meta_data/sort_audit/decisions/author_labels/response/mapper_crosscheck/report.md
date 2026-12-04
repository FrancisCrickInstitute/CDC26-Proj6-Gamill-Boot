# Cell Ontology Mapping Report

**Date**: 2026-11-13 13:05 UTC
**Skill**: celltype-ontology-mapper
**Version**: 0.2.2
**Ontology**: Cell Ontology cl/releases/2026-06-08/cl-basic.owl
**Labels**: 30
**Input files**:
- `mapper_crosscheck_input.tsv`: `e026d3a195db3f1a30e5f447a5d20eff8d3fc25840d5105dd3ccc92d5445bbef`

---

## Summary

| Status | Labels |
|---|---|
| auto | 14 |
| needs-review | 13 |
| not-a-cell-type | 3 |

| Predicate | Labels |
|---|---|
| `skos:broadMatch` | 3 |
| `skos:closeMatch` | 5 |
| `skos:exactMatch` | 15 |

Curation errors: **0** · Hierarchy issues: **0**

## Mappings

| Label | CL term | Predicate | Status | Notes |
|---|---|---|---|---|
| OPC | CL:0002453 oligodendrocyte precursor cell | `skos:exactMatch` | auto |  |
| astro | CL:0002605 astrocyte of the cerebral cortex | `skos:exactMatch` | auto | tissue-refined from CL:0000127 astrocyte |
| doublet | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: label names a non-cell-type population (doublet) |
| endo | CL:1001602 cerebral cortex endothelial cell | `skos:exactMatch` | auto | tissue-refined from CL:0000115 endothelial cell |
| mg | sssom:NoTermFound | `skos:exactMatch` | needs-review | no candidate scored >= 0.5; none |
| neuron | CL:0010012 cerebral cortex neuron | `skos:exactMatch` | auto | tissue-refined from CL:0000540 neuron |
| oligo | CL:0000128 oligodendrocyte | `skos:exactMatch` | auto |  |
| unID | sssom:NoTermFound | `skos:exactMatch` | needs-review | no candidate scored >= 0.5; none |
| Endothelial | CL:1001602 cerebral cortex endothelial cell | `skos:exactMatch` | auto | tissue-refined from CL:0000115 endothelial cell |
| Pericytes | CL:2000043 brain pericyte | `skos:exactMatch` | auto | tissue-refined from CL:0000669 pericyte |
| VLMC | CL:4023051 vascular leptomeningeal cell | `skos:exactMatch` | auto |  |
| Arterial EC | CL:4047006 fetal artery endothelial cell | `skos:closeMatch` | needs-review |  |
| CD4 T | CL:0000545 T-helper 1 cell | `skos:broadMatch` | needs-review |  |
| CD8 T | CL:0000795 CD8-positive, alpha-beta regulatory T cell | `skos:broadMatch` | needs-review |  |
| Capillary EC | CL:0020023 effector chondrocyte | `skos:closeMatch` | needs-review |  |
| Fibroblasts | CL:0000057 fibroblast | `skos:exactMatch` | auto |  |
| NK | CL:0000823 immature natural killer cell | `skos:broadMatch` | needs-review |  |
| PVM | sssom:NoTermFound | `skos:exactMatch` | needs-review | no candidate scored >= 0.5; none |
| Pericytes | CL:2000043 brain pericyte | `skos:exactMatch` | auto | tissue-refined from CL:0000669 pericyte |
| SMC | CL:0000192 smooth muscle cell | `skos:exactMatch` | auto |  |
| Unknown | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: label names a non-cell-type population (unknown) |
| Venous EC | CL:4047011 fetal vein endothelial cell | `skos:closeMatch` | needs-review |  |
| other T | CL:0002038 T follicular helper cell | `skos:closeMatch` | needs-review |  |
| Endothelial | CL:0000115 endothelial cell | `skos:exactMatch` | needs-review | CL definition restricts location ('layer'): confirm the authors' cells come from there |
| Fibroblasts | CL:0000057 fibroblast | `skos:exactMatch` | auto |  |
| Immune | CL:0000738 leukocyte | `skos:closeMatch` | needs-review |  |
| PVM | sssom:NoTermFound | `skos:exactMatch` | needs-review | no candidate scored >= 0.5; none |
| Pericytes | CL:2000043 brain pericyte | `skos:exactMatch` | auto | tissue-refined from CL:0000669 pericyte |
| SMC | CL:0000192 smooth muscle cell | `skos:exactMatch` | auto |  |
| Unknown | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: label names a non-cell-type population (unknown) |

## Review queue

Compare each label with the CL **definition**, not just the name. Record decisions in a curations TSV and re-run with `--curations`.

### mg (`GSE138852:oupSample.cellType:mg`)
Proposed: sssom:NoTermFound  · `skos:exactMatch` · no candidate scored >= 0.5; none

### unID (`GSE138852:oupSample.cellType:unID`)
Proposed: sssom:NoTermFound  · `skos:exactMatch` · no candidate scored >= 0.5; none

### Arterial EC (`GSE327289:CellTypeFinalAll:Arterial EC`)
Proposed: CL:4047006 fetal artery endothelial cell · `skos:closeMatch` · —
- CL:4047006 **fetal artery endothelial cell** (0.8, fuzzy:label): An endothelial cell that lines an artery in the fetal circulatory system.
- CL:0020023 **effector chondrocyte** (0.6365, fuzzy:label): A metabolically highly active chondrocyte that is identified in the cartilaginous tissues, including articular cartilage and intervertebral disc cartilage. In the human articular cartilage, this cell is marked by genes s
- CL:1000413 **endothelial cell of artery** (0.4639, fuzzy:label): A blood vessel endothelial cell that is part of an arterial endothelium.

### CD4 T (`GSE327289:CellTypeFinalAll:CD4 T`)
Proposed: CL:0000545 T-helper 1 cell · `skos:broadMatch` · —
- CL:0000545 **T-helper 1 cell** (0.7303, fuzzy:label): A CD4-positive, alpha-beta T cell that has the phenotype T-bet-positive, CXCR3-positive, CCR6-negative, and is capable of producing interferon-gamma.
- CL:0002489 **double negative thymocyte** (0.7303, fuzzy:label): A thymocyte that lacks expression of CD4 and CD8.
- CL:0000899 **T-helper 17 cell** (0.725, fuzzy:label): CD4-positive, alpha-beta T cell with the phenotype RORgamma-t-positive, CXCR3-negative, CCR6-positive, and capable of producing IL-17.

### CD8 T (`GSE327289:CellTypeFinalAll:CD8 T`)
Proposed: CL:0000795 CD8-positive, alpha-beta regulatory T cell · `skos:broadMatch` · —
- CL:0000795 **CD8-positive, alpha-beta regulatory T cell** (0.95, exact_synonym:label): A CD8-positive, alpha-beta T cell that regulates overall immune responses as well as the responses of other T cell subsets through direct cell-cell contact and cytokine release.
- CL:0000919 **CD8-positive, CD25-positive, alpha-beta regulatory T cell** (0.8, fuzzy:label): A CD8-positive alpha beta-positive T cell with the phenotype FoxP3-positive and having suppressor function.
- CL:0000920 **CD8-positive, CD28-negative, alpha-beta regulatory T cell** (0.8, fuzzy:label): CD8-positive, alpha-beta positive regulatory T cell with the phenotype CD28-negative and FoxP3-positive.

### Capillary EC (`GSE327289:CellTypeFinalAll:Capillary EC`)
Proposed: CL:0020023 effector chondrocyte · `skos:closeMatch` · —
- CL:0020023 **effector chondrocyte** (0.6321, fuzzy:label): A metabolically highly active chondrocyte that is identified in the cartilaginous tissues, including articular cartilage and intervertebral disc cartilage. In the human articular cartilage, this cell is marked by genes s
- CL:4028002 **alveolar capillary type 1 endothelial cell** (0.4988, fuzzy:label): An alveolar capillary endothelial cell that is located distally to alveolar capillary type 2 endothelial cells.
- CL:4028003 **alveolar capillary type 2 endothelial cell** (0.4988, fuzzy:label): An alveolar capillary endothelial cell that is located proximally to alveolar capillary type 1 endothelial cells and in close apposition to alveolar type 1 epithelial cells (also known as type I pneumocytes).

### NK (`GSE327289:CellTypeFinalAll:NK`)
Proposed: CL:0000823 immature natural killer cell · `skos:broadMatch` · —
- CL:0000823 **immature natural killer cell** (0.7583, fuzzy:label): A natural killer cell that is developmentally immature and expresses natural killer cell receptors (NKR).
- CL:0002338 **CD56-positive, CD161-positive immature natural killer cell, human** (0.7583, fuzzy:label): A natural killer cell that is developmentally immature, has the phenotype CD34-negative, CD56-positive, CD117-positive, CD122-positive,and CD161-positive.
- CL:0002344 **CD56-negative, CD161-positive immature natural killer cell, human** (0.7583, fuzzy:label): A natural killer cell that is developmentally immature, has the phenotype CD34-negative, CD56-negative, CD117-positive, CD122-positive,and CD161-positive.

### PVM (`GSE327289:CellTypeFinalAll:PVM`)
Proposed: sssom:NoTermFound  · `skos:exactMatch` · no candidate scored >= 0.5; none

### Venous EC (`GSE327289:CellTypeFinalAll:Venous EC`)
Proposed: CL:4047011 fetal vein endothelial cell · `skos:closeMatch` · —
- CL:4047011 **fetal vein endothelial cell** (0.8, fuzzy:label): An endothelial cell that lines the veins in the fetal circulatory system.
- CL:0020023 **effector chondrocyte** (0.6477, fuzzy:label): A metabolically highly active chondrocyte that is identified in the cartilaginous tissues, including articular cartilage and intervertebral disc cartilage. In the human articular cartilage, this cell is marked by genes s
- CL:0002543 **vein endothelial cell** (0.4542, fuzzy:label): An endothelial cell that is part of the vein.

### other T (`GSE327289:CellTypeFinalAll:other T`)
Proposed: CL:0002038 T follicular helper cell · `skos:closeMatch` · —
- CL:0002038 **T follicular helper cell** (0.625, fuzzy:label): A CD4-positive, CXCR5-positive, CCR7-negative alpha-beta T cell located in follicles of secondary lymph nodes that is BCL6-high, ICOS-high and PD1-high, and stimulates follicular B cells to undergo class-switching and an
- CL:0000795 **CD8-positive, alpha-beta regulatory T cell** (0.4667, fuzzy:label): A CD8-positive, alpha-beta T cell that regulates overall immune responses as well as the responses of other T cell subsets through direct cell-cell contact and cytokine release.
- CL:0000084 **T cell** (0.4632, fuzzy:label): A type of lymphocyte whose defining characteristic is the expression of a T cell receptor complex.

### Endothelial (`GSE327289:MajorCellType:Endothelial`)
Proposed: CL:0000115 endothelial cell · `skos:exactMatch` · CL definition restricts location ('layer'): confirm the authors' cells come from there
- CL:0000115 **endothelial cell** (0.95, exact_name:expanded): An endothelial cell comprises the outermost layer or lining of anatomical structures and can be squamous or cuboidal. In mammals, endothelial cell has vimentin filaments and is derived from the mesoderm.
- CL:0002350 **endocardial cell** (0.76, fuzzy:expanded): An endothelial cell that lines the intracavitary lumen of the heart, separating the circulating blood from the underlying myocardium. This cell type releases a number of vasoactive substances including prostacyclin, nitr
- CL:0000131 **gut endothelial cell** (0.76, fuzzy:expanded): An endothelial cell that lines the blood and lymphatic vessels of the digestive tract. This cell forms the gut–vascular barrier (GVB) through tight junctions and crosstalk with pericytes and enteric glial cells, regulati

### Immune (`GSE327289:MajorCellType:Immune`)
Proposed: CL:0000738 leukocyte · `skos:closeMatch` · —
- CL:0000738 **leukocyte** (0.7662, fuzzy:label): An achromatic cell of the myeloid or lymphoid lineages capable of ameboid movement, found in blood or other tissue.
- CL:4042031 **immune oligodendroglia** (0.7107, fuzzy:label): An oligodendrocyte of the central nervous system that exhibits immune properties such as self-presentation and non-self antigen presentation to T cells, phagocytosis of debris, and cytokine and chemokine production. Immu

### PVM (`GSE327289:MajorCellType:PVM`)
Proposed: sssom:NoTermFound  · `skos:exactMatch` · no candidate scored >= 0.5; none


---

## Disclaimer

*ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses. Consult a healthcare professional before making any medical decisions.*
