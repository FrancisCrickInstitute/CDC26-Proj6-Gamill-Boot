"""Write the training-data decision table (spec section 8, 9.4): for each classifier and study, was the
study part of what the classifier or its reference was built from? One row per pair, with what was
verified and what was inferred. The facts and their sources are in ../DECISION.md and request/README.md.

Run: python3 build_table.py
"""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

PHA = "panhuman_azimuth"
MMC = "mapmycells_seaad_mtg"
PHA_DATES = "Pan-human Azimuth corpus: CELLxGENE Census release 2023-05-15 (123 datasets) and DISCO tissue atlases incl. disco_brain_v01 (2022-08-01), per preprint doi:10.64898/2026.07.16.738997 and github satijalab/pha-training-data b38e1bcb."
SEAAD = ("SEA-AD MTG reference (precomputed_stats.20231120.sea_ad.MTG.h5): SEA-AD MTG snRNA-seq of donors from the Adult Changes in Thought study and the University of Washington ADRC "
         "(Gabitto et al. 2024 Nat Neurosci), on the Allen/BICAN MTG taxonomy.")

ROWS = [
    # classifier, accession, in_training_data, evidence, verified, inferred, sources
    (PHA, "GSE263468", "no", "inferred",
     "No GSE ID in pha-training-data; paper DOI not in Census 2023-05-15 (562-dataset table queried); GEO submitted 2024-04-08, after Census 2023-05-15 and DISCO brain v01. An earlier series of the same lab, GSE129308, IS in Census 2023-05-15 but shares no sample or (sample, barcode) pair. 6,932 nuclei are flagged non-primary on CELLxGENE today (another dataset holds them; not identified).",
     "Absent, from the dates: the 123 Census datasets used and the DISCO brain projects are not listed in the repository.",
     "Earlier agent (handback 1357; code/nemo/azimuth_panhuman/actions_reasons_log.txt, training-corpus entry)."),
    (PHA, "GSE243292", "no", "inferred",
     "No GSE ID in the repository; DOI not in Census 2023-05-15; GEO submitted 2023-09-14 (public 2023-10-02); the 2020 paper's data were 'available upon request'.",
     "Absent, from the dates.", "As above."),
    (PHA, "GSE303823", "no", "inferred",
     "No GSE ID in the repository; DOI not in Census 2023-05-15; GEO submitted 2025-07-28.", "Absent, from the dates.", "As above."),
    (PHA, "GSE284141", "no", "inferred",
     "No GSE ID in the repository; DOI not in Census 2023-05-15; GEO submitted 2024-12-12.", "Absent, from the dates.", "As above."),
    (PHA, "GSE327289", "no", "inferred",
     "GEO submitted 2026-04-07 (public 2026-08-05); the series it shares libraries with, GSE268599, submitted 2024-05-29 (public 2024-07-22): both after Census 2023-05-15 and DISCO brain v01. "
     "GitHub code search of satijalab/pha-training-data for GSE327289 and GSE268599: 0 hits.",
     "Absent, from the dates.", "GEO series records (text view), GitHub code search, 2026-11-13 (A13)."),
    (PHA, "GSE138852", "possible", "inferred",
     "Public on GEO 2019-10-16, before both sources. Not on CELLxGENE: none of the 406 current public collections carries its DOI (10.1038/s41593-019-0539-4), so it cannot have come from Census. "
     "GitHub code search of the repository for GSE138852, PRJNA577618 and 'Grubman': 0 hits.",
     "Not established whether DISCO's brain atlas v01 includes it; DISCO integrates public GEO brain datasets of this kind, so inclusion through DISCO is possible. "
     "Would need the project list of disco_brain_v01 (the 910 MB object, or DISCO's sample table).",
     "GEO; CELLxGENE Discover curation API /curation/v1/collections (fetched 2026-11-13); GitHub code search (A13)."),
    (PHA, "GSE287652", "no", "inferred",
     "GEO submitted and public 2025-01-22, after Census 2023-05-15 and DISCO brain v01; GitHub code search: 0 hits.",
     "Absent, from the dates.", "GEO; GitHub code search (A13)."),
]
DONORS = {
    "GSE263468": "UCLA Department of Pathology and Easton Center, NIH NeuroBioBank (Sepulveda, Mt Sinai), Stanford",
    "GSE243292": "University of Pennsylvania CNDR Brain Bank",
    "GSE303823": "Parkinson's UK Brain Bank (Imperial College London)",
    "GSE284141": "Newcastle Brain Tissue Resource, South West Dementia Brain Bank, UC Irvine ADRC, NIH NeuroBioBank",
    "GSE327289": "Massachusetts ADRC",
    "GSE138852": "Victorian Brain Bank (Florey Institute)",
    "GSE287652": "Bellvitge Hospital Brain Bank (Barcelona) and Netherlands Brain Bank",
}
for acc, src in DONORS.items():
    extra = ""
    if acc == "GSE263468":
        extra = (" Related, not training: the authors compared and aligned their clusters with SEA-AD DLPFC (scANVI; their Methods) and assigned BICCN subclasses, "
                 "so agreement between their labels and SEA-AD subclasses may be higher than for an independent labelling.")
    ROWS.append((MMC, acc, "no", "verified",
                 f"Tissue source in the paper: {src}. The SEA-AD reference is SEA-AD's own MTG nuclei from ACT and UW ADRC donors; no study here is SEA-AD data or uses those donors.{extra}",
                 "The reference file's cell list was not opened; that it holds only SEA-AD MTG cells rests on its name and the SEA-AD publication.",
                 f"Papers' methods (papers/results/<GSE>/<slug>/paper.md on the project repository); {SEAAD}"))

with open(HERE.parent / "decision.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["classifier", "accession", "in_training_data", "evidence", "verified", "inferred", "sources"])
    w.writerows(ROWS)
with open(HERE.parent / "training_data.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["classifier", "accession", "in_training_data", "evidence", "verified", "inferred", "sources"])
    w.writerows(ROWS)
print(len(ROWS), "rows")
