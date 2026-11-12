# Step 7: cell-type annotation, structure in the gene space I

Principle (thesis): annotations are **retrospective** and hierarchical. Markers decide;
classifiers and reference mapping support; the clustree and condition behaviour corroborate.

## Hierarchy to fill

`cell_class` (neuron / glia / vascular / immune) → `cell_type` (subclass: excitatory
neuron, inhibitory neuron, astrocyte, oligodendrocyte, OPC, microglia, endothelial, pericyte,
VLMC/fibroblast, T cell …) → `cell_state` (cluster-level: DAM-like microglia, reactive
astrocyte, layer/subtype for neurons, cycling).

## Marker evidence (`assets/markers_human_brain.csv`)

- `sc.tl.score_genes` per marker set on `lognorm`; cluster mean score matrix; best set and
  margin per cluster; dotplot of canonical genes per cluster.
- Use **negative** markers too (a cluster "astrocyte" expressing `SNAP25` and `RBFOX3` at
  neuronal levels is a doublet/ambient cluster).
- Mouse datasets: symbols are title-cased by the script.

## CellTypist (Domínguez Conde et al. 2022)

Input: counts → `normalize_total(1e4)` → `log1p` (CellTypist checks this). Majority voting
over **our** high-resolution Leiden clusters (`over_clustering=obs["leiden_r1.5"]`).

| Model | Use for | Source |
|---|---|---|
| `Adult_Human_MTG.pkl` (127 types) | adult cortex, SEA-AD/Allen MTG taxonomy (aged donors across the AD spectrum underlie the SEA-AD taxonomy) | celltypes.brain-map.org |
| `Adult_Human_PrefrontalCortex.pkl` (113) | PFC datasets (Mathys/ROSMAP style) | doi:10.1126/science.abo7257 |
| `Human_AdultAged_Hippocampus.pkl` (15) | hippocampus, adult/aged | doi:10.1038/s41586-022-04912-w |
| `Adult_Human_Vascular.pkl` (42) | vascular/perivascular refinement | doi:10.1038/s41591-024-03376-x |
| `Mouse_Whole_Brain.pkl` (334), `Mouse_Isocortex_Hippocampus.pkl` (42) | mouse models | Allen |

Check `celltypist.models.models_description()` for updates. Store per model:
`celltypist_<model>_label`, `_conf` (max probability), `_mv` (majority voting).

## Reference mapping (optional; pathology-aware context)

When the user wants a bona fide reference with disease context: **SEA-AD** (Gabitto et al.
2024; 84 aged donors across the AD spectrum, MTG; CELLxGENE collection
`1ca90a2d-2943-483d-b678-b809bf464c30`, AWS bucket `sea-ad-single-cell-profiling`) mapped
with scANVI/scArches (the SEA-AD authors' own approach):

```python
import scvi
# reference (once): SCVI on counts with batch_key, then SCANVI.from_scvi_model(..., labels_key)
scvi.model.SCANVI.prepare_query_anndata(query, ref_model)      # gene order/padding
q = scvi.model.SCANVI.load_query_data(query, ref_model)          # scArches surgery
q.train(max_epochs=100, plan_kwargs={"weight_decay": 0.0})       # keeps reference latent fixed
query.obs["seaad_pred"] = q.predict(); query.obsm["X_scANVI"] = q.get_latent_representation()
```

GPU strongly recommended; the CELLxGENE h5ad keeps raw counts in `.raw.X`. Alternative
without training: Allen MapMyCells (web, hierarchical mapping to the SEA-AD taxonomy).
Mapping is support for the same hierarchy, not a replacement for marker review.

## Consensus and curation

`tables/07_annotate/cluster_consensus.csv` lists per cluster: size, top marker set and
margin, CellTypist majority label(s) and agreement fraction, mean confidence, mean
`doublet_score`, mean `n_genes`, `pct_counts_mt`. Decide labels, write them to
`annotation.cluster_labels` in `config.yaml`, re-run the script to apply them
(`obs["cell_class"]`, `obs["cell_type"]`, `obs["cell_state"]`).

Red flags: a cluster whose CellTypist labels split evenly across lineages; marker margin near
zero; neuronal label with glial `n_genes`; labels unique to one sample.
