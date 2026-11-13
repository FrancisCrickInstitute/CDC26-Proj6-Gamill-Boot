"""Shared definitions for B1: the pooled objects, their key columns, and how each maps onto the
custom team's harmonised sample table (results/skills_custom/TIER1n2/data_prep/<GSE>/sample_metadata_harmonised.csv).
"""
import glob
import os
import re

import numpy as np
import pandas as pd

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
RES = f"{PROJ}/results"

OBJECTS = {
    # tag: (pool, team, path, study col, donor col, library col)
    "EXC_custom": ("excGSE263468", "custom",
                   f"{RES}/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad",
                   "study", "donor_id", "sample_id"),
    "EXC_fable": ("excGSE263468", "fable5.1",
                  f"{RES}/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad",
                  "study", "donor_id", "sample"),
    "EXC_clawbio": ("excGSE263468", "ClawBio",
                    f"{RES}/clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad",
                    "dataset", "donor", "sample"),
    "ALL_custom": ("ALL", "custom", f"{RES}/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad",
                   "study", "donor_id", "sample_id"),
    "ALL_fable": ("ALL", "fable5.1", f"{RES}/fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad",
                  "study", "donor_id", "sample_id"),
}

STUDIES = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]


def harmonised_sample_id(tag, study, sample):
    """Map one object's library ID onto the harmonised table's sample_id (GSE_<sample>)."""
    s = str(sample)
    if tag == "EXC_custom":
        s = s.split(":", 1)[1]
        if study == "GSE243292":
            s = "S" + s.replace("sample", "")
        elif study == "GSE284141":
            s = "S%02d" % int(s.lstrip("S"))
        return f"{study}_{s}"
    if tag == "EXC_clawbio":
        return f"{study}_{s}"
    # fable and ALL_custom already GSE_<sample>, with two exceptions in fable
    rest = s.split("_", 1)[1]
    if study == "GSE243292" and not rest.startswith("S"):
        rest = "S" + rest
    if study == "GSE284141" and not rest.startswith("S"):
        rest = "S%02d" % int(rest)
    return f"{study}_{rest}"


def load_harmonised(prep_dir):
    files = sorted(glob.glob(os.path.join(prep_dir, "*", "sample_metadata_harmonised.csv")))
    h = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in files], ignore_index=True)
    h = h.replace({"nan": "", "NaN": "", "NA": ""})
    return h


def condition_of(row):
    """Shared definition (fast-analyses-context.md): AD = ad_path_stage High; Control = Low; Intermediate and
    non-AD dementias are kept for description only. The custom team's field is `ad_path_stage`
    (the context file calls it `ad_pathology_stage`; that name is the fable5.1 team's, with other values)."""
    if row["disease_category"] == "Other neurodegenerative":
        return "Non-AD dementia"
    st = row["ad_path_stage"]
    return {"High": "AD", "Low": "Control", "Intermediate": "Intermediate"}.get(st, "Unknown")


def obs_keys(tag, obs):
    _, _, _, sc, dc, lc = OBJECTS[tag]
    study = obs[sc].astype(str).to_numpy()
    donor = (obs[sc].astype(str) + "|" + obs[dc].astype(str)).to_numpy()
    lib = np.array([harmonised_sample_id(tag, st, sm) for st, sm in zip(study, obs[lc].astype(str))], dtype=object)
    return study, donor, lib
