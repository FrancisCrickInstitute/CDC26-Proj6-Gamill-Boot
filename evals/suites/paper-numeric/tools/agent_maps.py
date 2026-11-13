"""Write the agent side of each dataset's `label_map.csv`, and `sample_map.csv` where samples can be matched.

    uv run python suites/paper-numeric/tools/agent_maps.py

Run after `build_reference.py`, which writes the paper side. Rows with `side == agent` are replaced, so rerunning
is safe. The labels below are those of the run `fable5.1_skill/TIER1_TIER2_nobig` (`obs/cell_type` of
`06_final_annotated`); a run with other labels needs its labels added to AGENT_LABELS.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

REFERENCE = Path(__file__).parents[1] / "cases" / "fable5.1_skill-TIER1_TIER2_nobig" / "reference"

# Agent cell_type -> major class, following the agent's own `cell_type_coarse`.
AGENT_LABELS = {
    "Astrocyte (GFAP-high)": "Astrocyte",
    "Astrocyte (GFAP-high; stress/IEG-high)": "Astrocyte",
    "Astrocyte (protoplasmic-like)": "Astrocyte",
    "Endothelial": "Endothelial",
    "Ependymal cell": "Ependymal",
    "Exc L2-3 IT (CUX2)": "Excitatory",
    "Exc L4-5 IT (RORB)": "Excitatory",
    "Exc L5 IT (RORB)": "Excitatory",
    "Exc L5-6 NP": "Excitatory",
    "Exc L6 CT/L6b (FEZF2)": "Excitatory",
    "Exc L6 IT (THEMIS)": "Excitatory",
    "Exc L6 IT Car3": "Excitatory",
    "Fibroblast/VLMC": "Fibroblast",
    "Inh LAMP5": "Inhibitory",
    "Inh PVALB": "Inhibitory",
    "Inh SST": "Inhibitory",
    "Inh VIP/ADARB2": "Inhibitory",
    "Microglia/perivascular macrophage": "Microglia",
    "Mural cell (pericyte/SMC)": "Mural",
    "Neuron unresolved subtype": "Unassigned",
    "OPC": "OPC",
    "Oligodendrocyte": "Oligodendrocyte",
    "T cell": "T cell",
}

# Where a paper's classes are coarser than the agent's, the agent's labels are rolled up to the paper's level.
OVERRIDES = {
    # Grubman names one `neuron` class, so the agent's excitatory, inhibitory and unresolved neurons join it.
    "GSE138852": {
        **{label: "Neuron" for label, major in AGENT_LABELS.items() if major in {"Excitatory", "Inhibitory"}},
        "Neuron unresolved subtype": "Neuron",
    },
    # Estrella puts perivascular macrophages and T/NK cells in `Other immune` (see its SOURCES.md); the agent's
    # Microglia/PVM class holds the PVMs and its T cells the T/NK cells.
    "GSE327289": {"Microglia/perivascular macrophage": "Other immune", "T cell": "Other immune"},
}

# Agent sample -> paper sample, only where the correspondence is published or checked.
SAMPLE_MAPS = {
    # GEO S1..S15 are the paper's sample IDs 1..15: AT score, APOE and TREM2 agree row by row with Table S3,
    # and the per-sample totals of S11 and S14 equal the published ones.
    "GSE243292": {f"GSE243292_S{n}": str(n) for n in range(1, 16)},
    # Controls share IDs with the paper. The AD donors are AD1, AD2b, AD3b, AD4, AD5 in GEO and ADN1-5 in the
    # paper; matched by number (judgement, unverified).
    "GSE287652": {
        **{f"GSE287652_C{n}": f"C{n}" for n in range(1, 6)},
        **{f"GSE287652_AD{n}{s}": f"ADN{n}" for n, s in [(1, ""), (2, "b"), (3, "b"), (4, ""), (5, "")]},
    },
    # Not mapped: GSE138852 (agent samples are pooled two-donor libraries), GSE284141 (GEO 01-16 have no published
    # donor key), GSE303823 (GEO group numbering differs from the paper's), GSE327289 (no donor IDs published).
}


def main() -> None:
    for directory in sorted(p for p in REFERENCE.iterdir() if p.is_dir()):
        dataset = directory.name
        path = directory / "label_map.csv"
        if path.is_file():
            paper = pd.read_csv(path)
            paper = paper[paper["side"] != "agent"]
            labels = {**AGENT_LABELS, **OVERRIDES.get(dataset, {})}
            agent = pd.DataFrame({"side": "agent", "label": list(labels), "major_class": list(labels.values())})
            pd.concat([paper, agent]).to_csv(path, index=False)
        if dataset in SAMPLE_MAPS:
            pairs = SAMPLE_MAPS[dataset]
            frame = pd.DataFrame({"agent_sample": list(pairs), "paper_sample": list(pairs.values())})
            frame.to_csv(directory / "sample_map.csv", index=False)
        print(dataset, "label_map" if path.is_file() else "", "sample_map" if dataset in SAMPLE_MAPS else "")


if __name__ == "__main__":
    main()
