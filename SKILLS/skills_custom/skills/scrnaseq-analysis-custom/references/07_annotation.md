# Step 7: cell-type annotation, structure in the gene space I

Principle (thesis): annotations are **retrospective** and hierarchical. Cell typing is done
with **Allen MapMyCells whenever a matching taxonomy exists**; markers remain the final arbiter
and are checked against every MapMyCells call; CellTypist and scANVI are support or fallback;
the clustree and condition behaviour corroborate.

## MapMyCells (primary cell typing, whenever possible)

MapMyCells (Allen Institute, Allen Brain Cell Atlas) maps each cell to a curated taxonomy by
correlating its marker-gene expression with the taxonomy's per-cluster averages, level by level
(hierarchical: class → subclass → supertype → cluster), with bootstrapping over marker genes to
give a per-level probability. No training is needed, and labels are directly comparable with
SEA-AD, the Allen atlases and any other dataset mapped to the same taxonomy version.

Ways to run it:

- **Web app:** https://knowledge.brain-map.org/mapmycells (upload an h5ad; fine for a quick look
  or small data). Not suitable for controlled-access or identifiable data.
- **Locally / on HPC (default in this skill):** the `cell_type_mapper` package
  (github.com/AllenInstitute/cell_type_mapper; install from git, see `scripts/environment.yml`).
  `scripts/07_annotate.py` calls its CLI when `annotation.mapmycells.enabled: true`.

Choosing the taxonomy (reference files live in `s3://allen-brain-cell-atlas/mapmycells/`,
also retrievable with `abc_atlas_access`; keep them on shared storage and record the version):

| Data | Taxonomy | Folder | Files | Mode |
|---|---|---|---|---|
| Human cortex, AD cohorts | SEA-AD MTG | `SEAAD/20240831/` | `precomputed_stats.20231120.sea_ad.MTG.h5` | `on_the_fly` |
| Other human brain regions | Whole Human Brain (Siletti et al. 2023) | `WHB-10Xv3/20240831/` | `precomputed_stats.siletti.training.h5`, `query_markers.n10.20240221800.json` | `specified_markers` |
| Mouse brain / AD models | Whole Mouse Brain (Yao et al. 2023, CCN20230722) | `WMB-10X/20240831/` | `precomputed_stats_ABC_revision_230821.h5`, `mouse_markers_230821.json` | `specified_markers` |

Check the Allen documentation for newer releases before starting a project, then keep one
version for every dataset in that project.

Equivalent CLI call (what the script runs, for reference):

```bash
python -m cell_type_mapper.cli.from_specified_markers \
  --query_path query.h5ad \
  --extended_result_path mapping.json --csv_result_path mapping.csv \
  --precomputed_stats.path precomputed_stats_ABC_revision_230821.h5 \
  --query_markers.serialized_lookup mouse_markers_230821.json \
  --drop_level CCN20230722_SUPT --cloud_safe False \
  --type_assignment.normalization raw --type_assignment.n_processors 4
# SEA-AD (no marker lookup shipped): cell_type_mapper.cli.map_to_on_the_fly_markers
#   --precomputed_stats.path precomputed_stats.20231120.sea_ad.MTG.h5
#   --query_markers.n_per_utility 15 --reference_markers.log2_fold_min_th 0.5
```

Input rules:

- `X` = **raw integer counts** (from `layers["counts"]`) with `normalization raw`; never
  `lognorm` or scaled values. QC-passed cells only.
- `var` index = **Ensembl IDs** without version suffix (the script uses
  `var["ensembl_id"]` from Step 1). Log how many genes survive. If many query genes lack
  IDs, `python -m cell_type_mapper.cli.validate_h5ad` can convert symbols.
- Mouse data → mouse taxonomy; human → human. Do not map across species.

Outputs (script): `obs["mmc_<level>"]` and `obs["mmc_<level>_prob"]` per taxonomy level
(e.g. `mmc_class`, `mmc_subclass`, `mmc_supertype`; the level names come from the CSV header),
crosstabs cluster × level, and `tables/07_annotate/mapmycells/mapping.{csv,json,log}`. The JSON
also holds runner-up assignments and the marker genes used per node, which are useful when a
cluster sits between two types.

Reading the results:

- Summarise per cluster: majority label and agreement fraction, mean bootstrap probability
  (in `cluster_consensus.csv`). A well-defined cluster has one dominant label at class and
  subclass level with high probability.
- Low probability (< 0.5) or a cluster split across labels at a level means: a state outside
  the reference (e.g. disease-associated glia, organoid progenitors), doublets/ambient RNA, or
  too few shared marker genes. Go to the markers before accepting a deeper label.
- MapMyCells always returns the nearest type. Use the deepest level that is confident and
  consistent within the cluster, and stop there (often subclass for snRNA-seq).
- Cell states (DAM-like microglia, reactive astrocytes) are usually not taxonomy types; label
  them in `cell_state` from markers.

When MapMyCells is **not** possible (no matching taxonomy: non-brain tissue, other species,
organoids without a fitting atlas), set `annotation.mapmycells.enabled: false`, rely on
markers + CellTypist (+ scANVI) and record the reason in `REPORT.md`.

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

GPU strongly recommended; the CELLxGENE h5ad keeps raw counts in `.raw.X`. For SEA-AD
labels without training, MapMyCells (above) is the default; use scANVI when you also need a
shared latent space or the SEA-AD pathology-aware context. Mapping is support for the same
hierarchy, not a replacement for marker review.

## Consensus and curation

`tables/07_annotate/cluster_consensus.csv` lists per cluster: size, MapMyCells majority
label, agreement fraction and mean bootstrap probability per taxonomy level, top marker set and
margin, CellTypist majority label(s) and agreement fraction, mean confidence, mean
`doublet_score`, mean `n_genes`, `pct_counts_mt`. Decide labels, write them to
`annotation.cluster_labels` in `config.yaml`, re-run the script to apply them
(`obs["cell_class"]`, `obs["cell_type"]`, `obs["cell_state"]`).

Before curation, `obs["cell_type"]` falls back to `cell_type_auto`: the MapMyCells
majority label per cluster at `annotation.mapmycells.auto_label_level` (default `subclass`),
or the CellTypist majority label if MapMyCells did not run.

Red flags: MapMyCells and markers disagree at class level; low MapMyCells probability across
a whole cluster; a cluster whose MapMyCells or CellTypist labels split evenly across lineages; marker margin near
zero; neuronal label with glial `n_genes`; labels unique to one sample.
