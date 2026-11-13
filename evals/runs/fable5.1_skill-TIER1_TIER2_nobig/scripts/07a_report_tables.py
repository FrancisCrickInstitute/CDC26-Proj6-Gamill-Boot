"""Small summary tables for the report (obs only, backed read of the final object).
Out: tables/02_qc/sample_sheet_all_studies.csv, tables/06_annotation/final_counts_per_study.csv,
     tables/06_annotation/final_cell_type_counts.csv, tables/06_annotation/final_stage_x_study_donors.csv,
     tables/06_annotation/study_overview.csv, tables/05_integration/scib_summary.csv, env/software_versions.csv
"""
from pathlib import Path
import importlib.metadata as im
import pandas as pd, anndata as ad
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
T = OUT / "tables"
STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]
ss = pd.concat([pd.read_csv(T / "02_qc" / f"{g}_sample_sheet.csv") for g in STUDIES])
ss.to_csv(T / "02_qc/sample_sheet_all_studies.csv", index=False)
a = ad.read_h5ad(OUT / "objects/06_annotation/06_final_annotated.h5ad", backed="r")
o = a.obs
filt = pd.read_csv(T / "03_04/cells_per_study_filtering_steps.csv", index_col=0)
fin = o.groupby("study", observed=True).size().rename("final_annotated")
cnt = filt.join(fin)
cnt["removed_in_annotation"] = cnt["kept"] - cnt["final_annotated"]
cnt.loc["TOTAL"] = cnt.sum(numeric_only=True)
cnt["pct_retained_overall"] = (100 * cnt["final_annotated"] / cnt["loaded_min100genes"]).round(1)
cnt.drop(columns=["pct_removed"], errors="ignore").to_csv(T / "06_annotation/final_counts_per_study.csv")
ctc = o.groupby(["cell_class", "cell_type_coarse", "cell_type", "cl_id"], observed=True).size().rename("n_nuclei").reset_index()
ctc["n_studies_ge20"] = [int((o.loc[o["cell_type"] == t, "study"].value_counts() >= 20).sum()) for t in ctc["cell_type"]]
ctc["n_samples_ge10"] = [int((o.loc[o["cell_type"] == t, "sample"].value_counts() >= 10).sum()) for t in ctc["cell_type"]]
ctc.sort_values(["cell_class", "n_nuclei"], ascending=[True, False]).to_csv(T / "06_annotation/final_cell_type_counts.csv", index=False)
don = o.groupby(["ad_pathology_stage", "study"], observed=True)["donor_id"].nunique().unstack(fill_value=0)
don.to_csv(T / "06_annotation/final_stage_x_study_donors.csv")
ov = ss.groupby("study").agg(n_samples=("sample", "nunique"), n_donors=("donor_id", "nunique"), region=("tissue_region", "first"),
                             chemistry=("chemistry", "first"), cellranger=("cellranger_version", "first"), enrichment=("enrichment", "first"),
                             diagnoses=("diagnosis", lambda x: "; ".join(f"{k} {v}" for k, v in x.value_counts().items())))
ov = ov.join(cnt["final_annotated"]); ov.to_csv(T / "06_annotation/study_overview.csv")
rows = []
for k in ["study", "sample"]:
    t = pd.read_csv(T / f"05_integration/scib_metrics_batch_{k}.csv", index_col=0).T
    t = t[t.index != "Metric Type"] if "Metric Type" in t.index else t
    for e in ["X_pca30", "X_pca_harmony", "X_scVI"]:
        rows.append({"batch_key": k, "embedding": e, "bio_conservation": round(float(t.loc["Bio conservation", e]), 3),
                     "batch_correction": round(float(t.loc["Batch correction", e]), 3), "total": round(float(t.loc["Total", e]), 3)})
pd.DataFrame(rows).to_csv(T / "05_integration/scib_summary.csv", index=False)
pk = ["scanpy", "anndata", "scvi-tools", "harmonypy", "scib-metrics", "celltypist", "umap-learn", "numpy", "pandas", "scipy", "torch", "igraph", "leidenalg", "scikit-misc"]
v = [{"language": "Python 3.12.3", "package": p, "version": im.version(p)} for p in pk]
for line in (OUT / "logs/02b_sessionInfo_GSE243292.txt").read_text().splitlines():
    for p in ["scDblFinder_", "celda_", "SingleCellExperiment_", "Matrix_", "rhdf5_", "BiocParallel_", "scuttle_"]:
        for tok in line.split():
            if tok.startswith(p):
                v.append({"language": "R 4.6.0 / Bioc 3.23", "package": p.rstrip("_"), "version": tok.split("_", 1)[1]})
pd.DataFrame(v).drop_duplicates().to_csv(OUT / "env/software_versions.csv", index=False)
print(cnt.to_string()); print(ctc.to_string()); print(don.to_string()); print("DONE")
