# The mapper skill's proposals, and where the table departs from them

The `celltype-ontology-mapper` skill (0.2.2, CL 2026-06-08) was run once on the 30 strings PR #8 did not cover (GSE327289, GSE138852, and GSE263468's Pericytes, Endothelial, VLMC): `mapper_crosscheck/`. Its 13 review items were adjudicated in `../request/build_table.py` (one decision per string, with its basis), not through a curations file and a second run. Departures:

| String | Skill proposed | Table uses | Why |
|---|---|---|---|
| GSE327289 Arterial EC, Venous EC | fetal artery / fetal vein endothelial cell (review) | endothelial cell of artery; vein endothelial cell | Adult donors; the fetal terms are the lexical trap |
| GSE327289 Capillary EC | effector chondrocyte (review) | capillary endothelial cell | Token match on "EC" |
| GSE327289 CD4 T, CD8 T, other T, NK | T-helper 1, CD8 regulatory T, T follicular helper, immature NK (review) | CD4/CD8 alpha-beta T cell, T cell, natural killer cell | The labels name no subset or stage |
| GSE327289 PVM | none (review) | perivascular macrophage | Abbreviation; markers CD163, F13A1 in the authors' code |
| GSE327289 SMC | smooth muscle cell | vascular associated smooth muscle cell | Vascular nuclei; the generic term is not under mural in CL |
| GSE138852 mg, unID | none (review) | microglial cell; NoTermFound | Abbreviation; "unidentified" is not a cell type |
| GSE138852 astro, endo, neuron | cortex-qualified terms | astrocyte, endothelial cell, neuron | Entorhinal dissection depth (white matter) not established, so no cortex-only term is claimed |
| GSE263468 Endothelial | cerebral cortex endothelial cell | same | Grey matter only (PR #8 tissue context) |
