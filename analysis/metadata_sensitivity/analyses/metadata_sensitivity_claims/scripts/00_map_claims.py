"""B5 step 00 (local): map each of the 59 registered claims onto the data, and build the donor table with flags.

Writes
  tables/claim_mapping.tsv               one row per claim: data group, comparison, unit of analysis, threshold, status, reason
  tables/claim_mapping_exploratory.tsv   post hoc panel (Nguyen states with a 3-cell floor), labelled exploratory
  tables/donors.tsv                      one row per donor of the six studies: claim diagnosis + the flags (B1's donor_flags.tsv)
  tables/sample_exclusions.tsv           samples left out (none: GSE327289's two-library donors share no barcodes)
All choices here were fixed before any half or random subset was tested.
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parents[1]
claims = pd.read_csv(HERE / "ref/claims_pkg_claims.csv", dtype=str).fillna("")
assert len(claims) == 59 and claims.claim_id.is_unique
assert (claims.sex_subset == "").all(), "a claim is sex-specific: test it in its stated subset first"

# claim cell type + comparison -> (unit, type, data group, reference group, case, control, status, note)
M = {}
for cid in [f"nguyen2020_C{i:02d}" for i in range(1, 12)]:
    c = claims.set_index("claim_id").loc[cid]
    st = c.case  # ARM / Motile / Dystrophic
    M[cid] = dict(unit=f"nguyen_{st}_vs_Homeostatic", type="paired", group=f"state:{st}", ref_group="state:Homeostatic",
                  case=st, control="Homeostatic", status="testable",
                  note="authors' microglial state labels (deposited GSE243292_Microglia_GEO.h5ad, microglia_subpopulations), "
                       "joined to the prepared object by exact cell ID (3,982/3,982). Paired within donors. "
                       + ("FTL/FTH1 were used by the authors to describe the dystrophic state: partly circular. "
                          if cid in ("nguyen2020_C10", "nguyen2020_C11") else ""))
for cid, ct, cmp_ in [("chia2025_C01", "Microglia", "AD"), ("chia2025_C02", "Oligodendrocyte", "AD"),
                      ("chia2025_C03", "Microglia", "DLB"), ("chia2025_C04", "Oligodendrocyte", "DLB"),
                      ("chia2025_C05", "Microglia", "PDD"), ("chia2025_C06", "Oligodendrocyte", "PDD")]:
    M[cid] = dict(unit=f"chia_{ct[:3]}_{cmp_}_vs_Control", type="condition", group=ct, ref_group="", case=cmp_,
                  control="Control", status="testable",
                  note=f"authors' cell.type == {ct} (sidecar); diagnosis {cmp_} vs Control (deposited group CTRL/ADD/DLB/PDD). "
                       "Registered criterion: nominal P < 0.05 (article).")
farrell_reason = ("the authors deposited no cell-type labels; their clusters were named by the majority Azimuth class with a "
                  "70% floor fixed in advance, and no cluster reached it for this class (endothelial cluster 7: 61%; "
                  "pericyte cluster 24: 62%)")
for cid, cls, case, ctrl, unit in [("farrell2025_C01", "endothelial cell", "DSAD", "EOAD", "farrell_End_DSAD_vs_EOAD"),
                                   ("farrell2025_C02", "pericyte", "DSAD", "EOAD", "farrell_Per_DSAD_vs_EOAD"),
                                   ("farrell2025_C03", "astrocyte", "DSAD", "EOAD", "farrell_Ast_DSAD_vs_EOAD"),
                                   ("farrell2025_C04", "microglial cell", "DSAD", "EOAD", "farrell_Mic_DSAD_vs_EOAD"),
                                   ("farrell2025_C05", "astrocyte", "DSAD", "Control", "farrell_Ast_DSAD_vs_Control")]:
    ok = cls in ("astrocyte", "microglial cell")
    M[cid] = dict(unit=unit, type="condition", group=f"cls:{cls}", ref_group="", case=case, control=ctrl,
                  status="adapted" if ok else "untestable",
                  note=("ADAPTATION, not the paper's subtype: the authors' own clusters (sidecar seurat_clusters, cells in the "
                        "authors' object) named by the majority class of our Pan-human Azimuth labels (>= 70%). "
                        + ("Astrocyte = clusters 4, 11, 22, 28. " if cls == "astrocyte" else "Microglia = cluster 10 (cluster 2, 60% microglia, left out). ")
                        + "The paper's claim is for a subtype of this class.") if ok else farrell_reason)
for i in range(1, 15):
    cid = f"estrella2026_C{i:02d}"
    M[cid] = dict(unit="estrella_CapEC_AD_vs_Control", type="condition", group="Capillary EC", ref_group="", case="AD",
                  control="Control", status="testable",
                  note="authors' CellTypeFinalAll == Capillary EC (sidecar); diagnosis AD vs Control; donors' libraries summed "
                       "(5 controls have a second library from the tauopathy sub-study; no shared barcodes, so not duplicate uploads).")
for i in range(1, 11):
    cid = f"grubman2019_C{i:02d}"
    t = "endo" if i <= 3 else "mg"
    M[cid] = dict(unit=f"grubman_{t}_AD_vs_Control", type="condition", group=f"type:{t}", ref_group="", case="AD",
                  control="Control", status="testable",
                  note=f"authors' oupSample.cellType == {t} (sidecar); unit = pooled library of two donors (3 AD, 3 control).")
M["grubman2019_C11"] = dict(unit="grubman_a2_AD_vs_Control", type="condition", group="sub:a2", ref_group="", case="AD",
                            control="Control", status="untestable",
                            note="a2 is the authors' AD-specific astrocyte subcluster: 213 of its 219 nuclei come from one AD "
                                 "library (AD3_AD4) and 3 from controls, so AD vs control within a2 cannot be formed. The paper's "
                                 "C3 result is a2 against other astrocytes; that is a different comparison and is not substituted.")
M["grubman2019_C12"] = dict(unit="grubman_OPCsub_AD_vs_Control", type="condition", group="", ref_group="", case="AD",
                            control="Control", status="untestable",
                            note="registry leaves the OPC subpopulation unmapped (UNMAPPED); the paper's APOE result is subcluster "
                                 "O1 against the rest of the OPCs, not AD vs control. Not substituted.")
rod = {"Oligodendrocyte": ("major:Oligo", "rodriguez_Oligo"), "Inhibitory neuron": ("major:Inh", "rodriguez_Inh"),
       "Excitatory neuron": ("major:Exc", "rodriguez_Exc"), "Astro_s2": ("sub:Astro_s2", "rodriguez_Astro_s2"),
       "Inh_s0": ("sub:Inh_s0", "rodriguez_Inh_s0"), "Inh_s1": ("sub:Inh_s1", "rodriguez_Inh_s1")}
for _, c in claims[claims.paper == "rodriguez2025"].iterrows():
    g, u = rod[c.cell_type]
    M[c.claim_id] = dict(unit=f"{u}_PreclinicalAD_vs_Control", type="condition", group=g, ref_group="", case="Preclinical AD",
                         control="Control", status="testable",
                         note="authors' deposited subset objects (membership = major class; subset seurat_clusters = "
                              "<Type>_s<k>), joined by exact cell ID (23,546/23,546). ADN2-ADN5 (AD2b, AD3b, AD4, AD5) vs "
                              "C1-C4; C5 and AD1 excluded as in the paper.")

rows = []
for _, c in claims.iterrows():
    m = M[c.claim_id]
    p_type = "nominal" if (c.paper == "chia2025" or c.claim_id == "rodriguez2025_C03") else "padj"
    rows.append(dict(claim_id=c.claim_id, study=c.study, paper=c.paper, gene=c.gene, claim_cell_type=c.cell_type,
                     direction=c.direction, comparison=c.comparison, paper_method=c.paper_method,
                     paper_effect=c.paper_effect, alpha=float(c.alpha), min_abs_logfc=float(c.min_abs_logfc),
                     p_type=p_type, **m))
mp = pd.DataFrame(rows)
mp["reason_untestable"] = mp.apply(lambda r: r.note if r.status == "untestable" else "", axis=1)
(HERE / "tables").mkdir(exist_ok=True)
mp.to_csv(HERE / "tables/claim_mapping.tsv", sep="\t", index=False)

ex = mp[mp.paper == "nguyen2020"].copy()
ex["unit"] = ex["unit"] + "_explore_min3"
ex["status"] = "exploratory"
ex["note"] = "POST HOC: same paired test with a 3-cell floor per state per donor (the primary 10-cell floor leaves < 3 donors)."
ex.to_csv(HERE / "tables/claim_mapping_exploratory.tsv", sep="\t", index=False)

# donors and flags
fl = pd.read_csv(HERE.parent / "metadata_structure/tables/donor_flags.tsv", sep="\t")
studies = sorted(mp.study.unique())
fl = fl[fl.study.isin(studies)].copy()


def diag(r):
    d = r.diagnosis
    if r.study == "GSE287652":
        if str(d).startswith("Preclinical AD"):
            return "Preclinical AD"
        return "Control" if d == "Control" else "excluded (" + str(d) + ")"
    return d


fl["diag"] = fl.apply(diag, axis=1)
don = pd.DataFrame({"study": fl.study, "donor_id": fl.donor_id, "diag": fl.diag,
                    "flag_sex": fl.sex_flag, "flag_apoe4": fl.apoe4_flag,
                    "flag_age": fl.age_flag_excGSE263468, "flag_pmi": fl.pmi_flag_excGSE263468,
                    "flag_chemistry": fl.chemistry_flag, "flag_region": fl.region_flag, "flag_sort": fl.sort_flag,
                    "sex_source": fl.sex_source, "age": fl.age, "pmi_h": fl.pmi_h, "apoe": fl.apoe})
don.to_csv(HERE / "tables/donors.tsv", sep="\t", index=False)
pd.DataFrame(columns=["sample_id", "reason"]).to_csv(HERE / "tables/sample_exclusions.tsv", sep="\t", index=False)
print(mp.groupby(["paper", "status"]).size())
print(don.groupby("study").size())
print(don[["study", "diag", "flag_sex"]].value_counts().sort_index().to_string())
