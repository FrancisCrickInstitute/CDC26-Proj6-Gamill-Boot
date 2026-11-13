"""Stage 8: export integrated UMAP coordinates and full cell metadata (obs) of the final annotated object to CSV.
Reads only obs, obsm and uns/graph_params from the h5ad (X and layers are never loaded)."""
from pathlib import Path
import h5py
import pandas as pd
from anndata.io import read_elem

OBJ6 = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation")
H5 = OBJ6 / "06_final_annotated.h5ad"

with h5py.File(H5, "r") as f:
    obsm_keys = list(f["obsm"].keys())
    print("obsm keys:", obsm_keys)
    if "uns" in f and "graph_params" in f["uns"]:
        print("uns/graph_params:", read_elem(f["uns/graph_params"]))
    obs = read_elem(f["obs"])
    umap = read_elem(f["obsm/X_umap"])

print("n_cells:", obs.shape[0], "| obs columns:", obs.shape[1], "| X_umap shape:", umap.shape)
assert umap.shape[0] == obs.shape[0]

u = pd.DataFrame(umap[:, :2], index=obs.index, columns=["UMAP_1", "UMAP_2"])
u.index.name = "cell_id"
u.to_csv(OBJ6 / "06_final_annotated_umap_integrated.csv")

obs.index.name = "cell_id"
obs.to_csv(OBJ6 / "06_final_annotated_metadata.csv")
print("obs columns:", list(obs.columns))
print("wrote:", OBJ6 / "06_final_annotated_umap_integrated.csv", OBJ6 / "06_final_annotated_metadata.csv")
