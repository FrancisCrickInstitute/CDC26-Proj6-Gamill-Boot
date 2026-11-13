"""B5 step 03b (v2): the registry's own label column for the Farrell claims.

The registry (claims.csv) maps the five Farrell claims to `label_column = cell_type_coarse`: the fable5.1 team's labels
in the excGSE263468 pooled object. Reads only obs of that object (index, study, cell_type_coarse), keeps GSE284141,
joins each nucleus to the per-study prepared object's cell ID, and writes
work/labels/GSE284141_registry_cell_type_coarse.csv.gz (cell_id, cell_type_coarse). The join must cover >= 90% of
GSE284141's nuclei in the fable object, or the step fails.
"""
import h5py
import numpy as np
import pandas as pd

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
FABLE = f"{PROJ}/results/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad"
PREP = f"{PROJ}/results/skills_custom/TIER1n2/data_prep/GSE284141/GSE284141_prepared.h5ad"
OUT = f"{PROJ}/results/sort_audit/analyses/metadata_sensitivity_claims/work/labels/GSE284141_registry_cell_type_coarse.csv.gz"


def dec(a):
    return np.array([x.decode() if isinstance(x, bytes) else x for x in a], dtype=object)


def col(g, name):
    o = g[name]
    if isinstance(o, h5py.Group) and o.attrs.get("encoding-type", "") == "categorical":
        cats = o["categories"]
        cats = dec(cats["values"][:]) if isinstance(cats, h5py.Group) else dec(cats[:])
        codes = o["codes"][:]
        return np.where(codes >= 0, cats[np.clip(codes, 0, None)], None)
    if isinstance(o, h5py.Group):
        return dec(o["values"][:])
    return dec(o[:])


with h5py.File(FABLE, "r") as h:
    obs = h["obs"]
    idx = col(obs, obs.attrs["_index"])  # the index may be a string-array group (values + mask)
    study = col(obs, "study")
    ctc = col(obs, "cell_type_coarse")
    extra = {c: col(obs, c) for c in ["sample", "donor_id", "barcode", "orig_barcode", "cell_id"] if c in obs}
fab = pd.DataFrame({"fable_id": idx, "study": study, "cell_type_coarse": ctc, **extra})
fab = fab[fab.study == "GSE284141"].copy()
print("fable GSE284141 nuclei:", len(fab), "examples:", fab.fable_id.head(3).tolist(), {k: fab[k].head(2).tolist() for k in extra})
with h5py.File(PREP, "r") as h:
    pidx = col(h["obs"], h["obs"].attrs["_index"])
pset = set(pidx)
cands = {
    "as_is": lambda s: s,
    "colon_to_underscore": lambda s: s.replace("GSE284141:", "GSE284141_"),
    "prefix": lambda s: "GSE284141_" + s,
    "prefix_strip_study": lambda s: "GSE284141_" + s.split(":", 1)[-1].split("GSE284141_", 1)[-1],
}
rates = {k: np.mean([f(x) in pset for x in fab.fable_id]) for k, f in cands.items()}
print("join rates:", rates)
best = max(rates, key=rates.get)
assert rates[best] >= 0.90, f"cannot join fable IDs to the prepared object (best {best} {rates[best]:.3f})"
fab["cell_id"] = fab.fable_id.map(cands[best])
fab = fab[fab.cell_id.isin(pset)]
print("joined with", best, ":", len(fab))
print(fab.cell_type_coarse.value_counts().to_string())
fab[["cell_id", "cell_type_coarse"]].to_csv(OUT, index=False, compression="gzip")
print("written", OUT)
