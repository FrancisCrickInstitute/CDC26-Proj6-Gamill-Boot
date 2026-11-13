"""B5 step 00 (local): map each of the 59 registered claims onto the data, and build the donor table with flags.

Writes
  tables/claim_mapping.tsv               one row per claim: data group, comparison, unit of analysis, threshold, status, reason
  tables/claim_mapping_exploratory.tsv   post hoc panel (Nguyen states with a 3-cell floor), labelled exploratory
  tables/donors.tsv                      one row per donor of the six studies: claim diagnosis + the flags (B1's donor_flags.tsv)
  tables/sample_exclusions.tsv           samples left out (none: GSE327289's two-library donors share no barcodes)
All choices here were fixed before any half or random subset was tested (v1).
v2 (after the independent review, 2026-11-13 ~13:50 UTC): Grubman C11 and C12 tested as adaptations on the authors'
broad astrocyte and OPC classes; all five Farrell claims moved from our Azimuth-named author clusters to the registry's
own label column (fable5.1 `cell_type_coarse`). v1 mapping kept in superseded/.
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
                       "Registered criterion: nominal P < 0.05 (article)."
                       + (" v3: the recorded region of every GSE303823 donor is prefrontal cortex, but 10 of the 12 DLB/PDD "
                          "donors hold medium-spiny-neuron-like (striatal) nuclei (up to 55% of a donor's nuclei; none in AD "
                          "or control donors; B3's gse303823_neuron_check.tsv), so their nuclear composition does not match "
                          "the recorded region. See sensitivity S6." if cmp_ != "AD" else ""))
REG = {"endothelial cell": "Endothelial", "pericyte": "Mural cell", "astrocyte": "Astrocyte",
       "microglial cell": "Microglia/PVM"}
for cid, cls, case, ctrl, unit in [("farrell2025_C01", "endothelial cell", "DSAD", "EOAD", "farrell_End_DSAD_vs_EOAD"),
                                   ("farrell2025_C02", "pericyte", "DSAD", "EOAD", "farrell_Per_DSAD_vs_EOAD"),
                                   ("farrell2025_C03", "astrocyte", "DSAD", "EOAD", "farrell_Ast_DSAD_vs_EOAD"),
                                   ("farrell2025_C04", "microglial cell", "DSAD", "EOAD", "farrell_Mic_DSAD_vs_EOAD"),
                                   ("farrell2025_C05", "astrocyte", "DSAD", "Control", "farrell_Ast_DSAD_vs_Control")]:
    lab = REG[cls]
    M[cid] = dict(unit=unit, type="condition", group=f"reg:{lab}", ref_group="", case=case, control=ctrl,
                  status="adapted",
                  note=("ADAPTATION, not the paper's subtype: the authors deposited no cell-type labels, so the registry's own "
                        "label column is used (`cell_type_coarse` of the fable5.1 excGSE263468 object, joined to the prepared "
                        f"object by cell ID): `{lab}`. "
                        + ("The registry's label 'Pericyte' does not exist in that column; 'Mural cell' (pericytes and smooth "
                           "muscle cells; the paper names pericytes by PDGFRB, which both express) is the nearest. "
                           if cls == "pericyte" else "")
                        + ("'Microglia/PVM' includes perivascular macrophages. " if cls == "microglial cell" else "")
                        + "The paper's claim is for a subtype of this class."))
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
M["grubman2019_C11"] = dict(unit="grubman_astro_AD_vs_Control", type="condition", group="type:astro", ref_group="",
                            case="AD", control="Control", status="adapted",
                            note="ADAPTATION (v2): the authors' broad astrocyte class (oupSample.cellType == astro). The paper: 'C3 "
                                 "was upregulated in Alzheimer's disease astrocytes ... specifically in the presently defined a2 "
                                 "subcluster' (paper.md line 71). AD vs control within a2 itself cannot be formed (213 of a2's 219 "
                                 "nuclei come from one AD library).")
M["grubman2019_C12"] = dict(unit="grubman_OPC_AD_vs_Control", type="condition", group="type:OPC", ref_group="", case="AD",
                            control="Control", status="adapted",
                            note="ADAPTATION (v2): the authors' broad OPC class (oupSample.cellType == OPC). The paper: 'APOE was "
                                 "downregulated in Alzheimer's disease OPC (O1)' (paper.md line 144); O1 is an AD subcluster "
                                 "(32/49/78 nuclei in AD libraries, 8/3/1 in controls). The registry left the subpopulation unmapped.")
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

# v2: the v1 exploratory Nguyen mapping (3-nucleus floor) is superseded by the low-floor sensitivity, which runs
# claim_mapping.tsv itself with a 2-nucleus floor on every unit where the floor binds (Nguyen, Grubman endothelial).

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
# one-batch Estrella sensitivity: drop the tauopathy sub-study ("...MG") libraries of the AD and control donors
sm = pd.read_csv(HERE / "inputs_local/GSE327289/sample_metadata_harmonised.csv")
adc = set(don.loc[(don.study == "GSE327289") & don.diag.isin(["AD", "Control"]), "donor_id"])
mg = sm[sm.donor_id.isin(adc) & sm.sample_id.str.endswith("MG")]
pd.DataFrame({"sample_id": mg.sample_id, "reason": "one-batch sensitivity: tauopathy sub-study library of an AD/control donor"}
             ).to_csv(HERE / "tables/sample_exclusions_estrella_one_batch.tsv", sep="\t", index=False)
print("one-batch exclusions:", mg[["sample_id", "donor_id", "diagnosis"]].to_string(index=False))
print(mp.groupby(["paper", "status"]).size())
print(don.groupby("study").size())
print(don[["study", "diag", "flag_sex"]].value_counts().sort_index().to_string())
