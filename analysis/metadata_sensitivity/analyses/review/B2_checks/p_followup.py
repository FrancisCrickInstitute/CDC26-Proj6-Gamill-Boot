"""Follow-up: expected false 'matters' for study rows, estimated from each row's own pseudo-study draws (each draw scored
against the others, as B2 does for two-level rows), against B2's 0.05 x rows."""
import numpy as np, pandas as pd
def loo_rate(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]; n = len(x); hits = 0
    for j in range(n):
        o = np.delete(x, j); p = (1 + (o >= x[j]).sum()) / (1 + len(o)); hits += (p < 0.05) and x[j] >= 1
    return hits / n
for pool, files in [("exc", ["res/exc3_studynull", "v2/res/exc3_mic_no327289_studynull"]), ("all", ["res/all3_studynull", "v2/res/all3_mic_no327289_studynull"])]:
    a = pd.read_csv(files[0] + "/study_interaction_null.tsv", sep="\t", dtype={"draws": str}); a = a[a["class"] != "microglial cell"]
    b = pd.read_csv(files[1] + "/study_interaction_null.tsv", sep="\t", dtype={"draws": str}); b = b[b["class"] == "microglial cell"]
    d = pd.concat([a, b]).dropna(subset=["draws"])
    d["rate"] = [loo_rate([float(v) for v in s.split(",") if v not in ("NA", "")]) for s in d.draws]
    print(pool, "study rows with a null:", len(d), "| expected false 'matters' (LOO):", round(d.rate.sum(), 2), "| B2's 0.05 x rows:", round(0.05 * len(d), 2))
    print("   per-row rate: median", round(d.rate.median(), 3), "max", round(d.rate.max(), 3))
