"""Print value tables of original metadata for each raw per-study h5ad (obs only, backed read).
Usage: python 01_inspect_obs.py GSE1 [GSE2 ...] -> tables/01_load/<GSE>_obs_inspect.txt"""
import sys
from pathlib import Path
import anndata as ad, pandas as pd
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500); pd.set_option("display.max_columns", 50)
for gse in sys.argv[1:]:
    a = ad.read_h5ad(OUT / "objects/01_raw" / f"{gse}_raw.h5ad", backed="r")
    obs = a.obs.copy(); lines = [f"{gse} shape {a.shape}", "first obs_names: " + ", ".join(obs.index[:5])]
    lines.append("first var_names: " + ", ".join(a.var_names[:10])); lines.append("var columns: " + ", ".join(a.var.columns))
    lines.append("MT genes: " + ", ".join([g for g in a.var_names if g.upper().startswith("MT-")]))
    suf = obs.index.str.extract(r"[-_]([^-_]+)$")[0]
    lines.append("barcode suffix counts:\n" + suf.value_counts().head(100).to_string())
    for c in obs.columns:
        nu = obs[c].nunique(dropna=False)
        if nu <= 100:
            lines.append(f"\n== {c} ({nu})\n" + obs[c].value_counts(dropna=False).to_string())
        elif pd.api.types.is_numeric_dtype(obs[c]):
            lines.append(f"\n== {c} numeric\n" + obs[c].describe().to_string())
        else:
            lines.append(f"\n== {c}: {nu} unique; head " + ", ".join(map(str, obs[c].head(3))))
    # sample-level cross-tabs of low-cardinality columns vs the most likely sample key
    for key in [k for k in ["orig_sampleID", "orig_sample", "orig_Sample", "orig_sample_number"] if k in obs]:
        low = [c for c in obs.columns if c != key and 1 < obs[c].nunique() <= 30 and "cell" not in c.lower() and "clust" not in c.lower()]
        lines.append(f"\n== per-{key} metadata (first value per sample)\n" + obs.groupby(key, observed=True)[low].first().to_string())
        lines.append(f"\n== cells per {key}\n" + obs[key].value_counts().sort_index().to_string())
    (OUT / "tables/01_load" / f"{gse}_obs_inspect.txt").write_text("\n".join(lines))
    print("wrote", gse)
