---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2658
dispatched: 2026-11-13T13:34Z
agent: general
description: B4 notes from B1 findings
background: True
follow_up_to: ses_e2b377c25ffeiJaJBk3QSq3XDf
---
B1 has finished. Things from its results that bear on your analysis; check each against what you have done, correct if needed, and carry on.

1. **GSE243292 is 10x v2** (all its barcodes are in the v2 whitelist; stated nowhere), so for the `chemistry` flag it belongs with "other", not 10x v3. It is male-only, called from chrY alone.
2. **The condition field in the custom team's objects is `ad_path_stage`**, not `ad_pathology_stage` (that is fable5.1's field, with other values). Use B1's `donor_flags.tsv`, which has the right one.
3. **Clusters that one metadata value defines**, which your cluster-recovery table should recognise rather than rediscover: about twenty one-donor clusters (mostly small, each in one team only); an ependymal cluster mostly from one GSE303823 donor (ventricle in the dissection); GSE303823 dementia neurons (8.8 to 11.6 thousand nuclei, labelled inhibitory by the custom team); GSE287652 entorhinal excitatory neurons; GSE327289 perivascular macrophage and smooth-muscle clusters; in the ALL pool, BA17 L2/3 and frontal L4 neuron clusters. B1's `report.md` and `tables/` have the list, with its reading of each. A full-data cluster made of one donor will vanish from any half without that donor; report such losses separately from losses that a flag explains.
4. **Within cell class, donor explains 4% (fable5.1), 19% (ClawBio) and 23% (custom) of the embedding's variance** in the excGSE263468 pool, because the teams integrated differently. That bears on your with-and-without-integration comparison.

B1's tables are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/tables/`, with `README.md`. You were reading B1's NEMO `work/` folder earlier; that remains read-only, and tell me in your hand-back whether you still need anything in it.
