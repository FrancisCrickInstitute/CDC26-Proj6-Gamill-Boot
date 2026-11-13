---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4918
received: 2026-11-13T17:02Z
agent_session: ses_e2adcfccfffevYxGw6u90bB0fv
state: completed
description: RS4: B4 ALL tables in
---
<subagent sessionID="ses_e2adcfccfffevYxGw6u90bB0fv" state="completed" description="RS4: B4 ALL tables in">
**BR can run the final build now.** The script is finished: I ran it once in the real build at 17:02:14 UTC, and I'm not running anything else. Every placeholder in section 4 resolves and all five figure and table blocks are in place. Before that, I checked the whole report through `assemble.py` in a temporary folder: no unfilled placeholders, all 3 figures and 2 tables of section 4 present.

## Your two corrections
- **Chance level:** every ALL row in the summary matrix now says the per-cluster screen's "chance level [was] not estimated in this pool". The two rows that still say "chance level with Harmony" are excGSE263468's, where the review did estimate it.
- **Region clusters, named as in B4's tables:** the frontal L4 IT cluster (H31, which B1 defines by region = frontal) is lost from the region "other" half. The L2-4 IT CUX2/RORB cluster (H29), mostly from GSE263468's non-frontal libraries, is lost from the frontal half, which holds overall. The section text and the matrix detail both say this.

## What section 4 now covers
- **Status box:** everything is final. Under "Not run": ALL's extra full-data seeds, the per-cluster screen's chance level for ALL, and the nuclei-matched random subsets the review recommends.
- **ALL donor-level halves** (sex, APOE ε4, age, PMI; 50 subsets each): all 8 show no detectable change, with and without integration. The female half is again the lowest on neighbourhoods (6th percentile, unresolved with Harmony).
- **ALL library-level halves**, judged against B4's library-type-matched draws (`headline_libmatch.tsv`, as fixed in B4's methods before any ALL result):
  - **Chemistry "other" changes:** 0th percentile on AMI and neighbourhood preservation, with and without integration; its five reruns sit at the 0th–2nd. The 10x v3 half is above every subset.
  - **Region "other" changes:** AMI at the 0th in both versions and in all 5 reruns.
  - Both are labelled unresolved, because 50 subsets cannot resolve a tail below 0.025.
  - **Sort holds within neurons.** The sorted half is labelled as GSE263468's NeuN+ libraries plus all of GSE327289.
  - The recovery figure for these halves uses `cluster_recovery_libmatch.tsv`.
  - The caveat that library-type matching doesn't match library size is stated.
- **Summary matrix:** ALL chemistry and region are "matters", each with † and its reading. Chemistry is technical (Drop-seq and 10x v2 against 10x v3); region is biological (the two region-specific neuron clusters above). Both are noted as unresolved at 50 subsets.
- **UMAPs:** refetched for both pools.
- **ALL ceiling:** the cell-subsample baseline only (14 of 43 clusters dissolve).

## One thing for BR
The † for chemistry and region is written into the matrix detail text. The † symbol on the summary figure comes from `scripts/review_notes.tsv`, which I didn't edit. For it to show there, BR needs to add two rows (B4, ALL, chemistry and B4, ALL, region) with those readings.
</subagent>
