"""B3 step 3: the units every model is fitted on, one table for R (limma) and Python (calibration, bootstrap).

A unit is a donor (GSE138852: a pooled library), or a donor's libraries at one level of a library-level flag.
Counts are nuclei per broad class, after dropping nuclei whose team label is excluded (QC labels, unresolved).

Inputs:  work/counts_sample.tsv.gz (step 2); B1's work/b1/donor_flags.tsv and work/b1/library_flags.tsv
Output:  work/units.tsv.gz with columns
         source, pool, variant, analysis (full | half | inter), flag, level, unit_id, donor_id, study, condition,
         n_classed, and one count column per class (CLASS_IDS)

Variants: primary = libraries selected by a sort removed (GSE263468 NeuN+ fraction, all of GSE327289);
          with_sorted = every library (the contrast that shows what the sort does).
Units with fewer than MIN_CELLS classed nuclei are dropped (fixed before any model was fitted).
"""
import sys

import numpy as np
import pandas as pd

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
ARGS = sys.argv[1:]
SET = ARGS[ARGS.index("--set") + 1] if "--set" in ARGS else "broad"
POS = [a for i, a in enumerate(ARGS) if not a.startswith("--") and (i == 0 or ARGS[i - 1] != "--set")]
if POS:
    OUT = POS[0]
if SET == "broad":
    MIN_CELLS = 200
    CLASSES = ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
               "oligodendrocyte precursor cell", "microglial cell", "endothelial cell",
               "brain vascular cell (mural/fibroblast)", "T cell", "ependymal cell"]
    CLASS_IDS = ["glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend"]
    IN_COUNTS, OUT_UNITS, OUT_TABLE = "work/counts_sample.tsv.gz", "work/units.tsv.gz", "tables/units_per_analysis.tsv"
elif SET == "core":  # review correction (13:50Z): log-ratio basis = the six classes present in >= 80% of units of every study
    MIN_CELLS = 200
    CLASSES = ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
               "oligodendrocyte precursor cell", "microglial cell"]
    CLASS_IDS = ["glut", "gaba", "astro", "oligo", "opc", "micro"]
    IN_COUNTS, OUT_UNITS, OUT_TABLE = ("work/counts_sample.tsv.gz", "work/core_units.tsv.gz",
                                       "tables/core_units_per_analysis.tsv")
else:  # follow-up: astrocyte states (step 9); unit = donor with >= 20 astrocytes (fixed 13:40Z)
    MIN_CELLS = 20
    CLASSES = ["astrocyte GFAP-high", "astrocyte other"]
    CLASS_IDS = ["gfap", "oastro"]
    IN_COUNTS, OUT_UNITS, OUT_TABLE = ("work/astro_counts_sample.tsv.gz", "work/astro_units.tsv.gz",
                                       "tables/astro_units_per_analysis.tsv")
B1_POOL = {"exc": "excGSE263468", "all": "ALL"}
DONOR_FLAGS = {"sex": "sex_flag", "apoe4": "apoe4_flag", "age": "age_flag_{pool}", "pmi": "pmi_flag_{pool}"}
LIB_FLAGS = {"chemistry": "chemistry_flag", "region": "region_flag"}
LEVELS = {"sex": ["female", "male"], "apoe4": ["e4_carrier", "no_e4"], "age": ["ge_median", "lt_median"],
          "pmi": ["ge_median", "lt_median"], "chemistry": ["10x_v3", "other"], "region": ["frontal", "other"],
          "sort": ["unsorted", "sorted"]}


def aggregate(c, keys):
    w = c.pivot_table(index=keys, columns="cid", values="n", aggfunc="sum", fill_value=0)
    for k in CLASS_IDS:
        if k not in w.columns:
            w[k] = 0
    w = w[CLASS_IDS].reset_index()
    w["n_classed"] = w[CLASS_IDS].sum(axis=1)
    return w


def main():
    cnt = pd.read_csv(f"{OUT}/{IN_COUNTS}", sep="\t", keep_default_na=False)
    cnt = cnt[cnt["class"].isin(CLASSES)].copy()
    cnt["cid"] = cnt["class"].map(dict(zip(CLASSES, CLASS_IDS)))
    assert cnt["cid"].notna().all()
    don = pd.read_csv(f"{OUT}/work/b1/donor_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
    lib = pd.read_csv(f"{OUT}/work/b1/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
    cnt["condition"] = cnt["donor_id"].map(don["condition"])
    cnt = cnt[cnt["condition"].isin(["AD", "Control"])]
    for f in ["chemistry_flag", "region_flag", "sort_flag"]:
        cnt[f] = cnt["sample_id"].map(lib[f])
    assert cnt[["chemistry_flag", "region_flag", "sort_flag"]].ne("").all().all()

    parts = []

    def emit(w, source, pool, variant, analysis, flag, level, level_in_unit_id=False):
        w = w[w["n_classed"] >= MIN_CELLS].copy()
        if w.empty:
            return
        w.insert(0, "unit_id", w["donor_id"] + "|" + w["_lvl"] if level_in_unit_id else w["donor_id"])
        w.insert(0, "level", level if not isinstance(level, pd.Series) else level.loc[w.index])
        w.insert(0, "flag", flag)
        w.insert(0, "analysis", analysis)
        w.insert(0, "variant", variant)
        w.insert(0, "pool", pool)
        w.insert(0, "source", source)
        parts.append(w)

    keys = ["donor_id", "study", "condition"]
    for (source, pool), c0 in cnt.groupby(["source", "pool"]):
        for variant in ["primary", "with_sorted"]:
            c = c0[c0["sort_flag"] == "unsorted"] if variant == "primary" else c0
            full = aggregate(c, keys)
            emit(full, source, pool, variant, "full", "none", "all")
            kept = full[full["n_classed"] >= MIN_CELLS]
            if variant == "with_sorted":
                flags = {"sort": "sort_flag"}
                lib_flags = flags
                donor_flags = {}
            else:
                lib_flags = LIB_FLAGS
                donor_flags = DONOR_FLAGS
            # donor-level flags: halves and interaction units are the donor's full unit
            for flag, col in donor_flags.items():
                col = col.format(pool=B1_POOL[pool])
                lv = kept["donor_id"].map(don[col])
                for level in LEVELS[flag]:
                    emit(kept[lv == level].copy(), source, pool, variant, "half", flag, level)
                inter = kept[lv.isin(LEVELS[flag])].copy()
                emit(inter, source, pool, variant, "inter", flag, lv[lv.isin(LEVELS[flag])])
            # library-level flags: a unit is a donor's libraries at one level
            for flag, col in lib_flags.items():
                w = aggregate(c, keys + [col])
                for level in LEVELS[flag]:
                    emit(w[w[col] == level].drop(columns=[col]).copy(), source, pool, variant, "half", flag, level)
                w = w[w[col].isin(LEVELS[flag])].copy()
                lvl = w[col]
                w = w.drop(columns=[col])
                w["_lvl"] = lvl
                emit(w, source, pool, variant, "inter", flag, lvl, level_in_unit_id=True)
            if variant == "primary":
                for st in sorted(kept["study"].unique()):
                    emit(kept[kept["study"] != st].copy(), source, pool, variant, "half", f"study:{st}", "without")
                    emit(kept[kept["study"] == st].copy(), source, pool, variant, "half", f"study:{st}", "only")
                    lv = pd.Series(np.where(kept["study"] == st, "in", "out"), index=kept.index)
                    emit(kept.copy(), source, pool, variant, "inter", f"study:{st}", lv)
    u = pd.concat(parts, ignore_index=True)
    u = u.drop(columns=[c for c in u.columns if c == "_lvl"])
    cols = ["source", "pool", "variant", "analysis", "flag", "level", "unit_id", "donor_id", "study", "condition",
            "n_classed"] + CLASS_IDS
    u = u[cols]
    u.to_csv(f"{OUT}/{OUT_UNITS}", sep="\t", index=False, compression="gzip")
    s = (u.groupby(["source", "pool", "variant", "analysis", "flag", "level", "condition"]).size()
         .unstack("condition", fill_value=0).reset_index())
    s.to_csv(f"{OUT}/{OUT_TABLE}", sep="\t", index=False)
    print(s[s["analysis"] != "inter"].to_string())
    print("units:", u.shape, flush=True)


if __name__ == "__main__":
    main()
