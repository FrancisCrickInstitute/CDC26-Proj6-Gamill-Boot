# Paper-to-benchmark results

Each benchmark has two halves. `papers/context/<GSE>/<slug>/background.md` is the only file the agent under test receives. `papers/results/<GSE>/<slug>/` holds what the marker uses (`ground_truth.md`, `rubric.md`, and `rubric.toml`, which `evaluation/rubric_to_toml.py` generates from `rubric.md` with the fields defined in `rubric.schema.json`), the converted paper and supplement, the code record (`code/SOURCES.md`, plus the authors' own code where they published it) and `review_log.md`. Marking runs use `ground_truth.md`, `rubric.md` and the run transcript only, never `paper.md`.

GSE233567 and GSE240153 come from the same paper (Febbraro 2023) and share the GSE233567 benchmark. GSE295998 and GSE345792 have no publication and have no benchmark.

## Finished (29 of 29, as of 2026-11-11)

All 29 benchmarks are built. Rubric counts are Tool / Parameter / Result / Conclusion. "Discrepancies" counts paper-versus-code or within-paper disagreements listed in `review_log.md`, where each benchmark's open decisions for the marker are also recorded.

Where the authors published code, it is in `code/` (as `<repo>.zip`, without git history, for the benchmarks delivered in the second batch) and `code/SOURCES.md` gives the URL and commit. Clones of third-party tools are not included.

| GSE | Benchmark | Rubric T / P / R / C (total) | Steps | UNSPECIFIED | Discrepancies | Ground-truth reviewer verdict | Code |
|---|---|---|---|---|---|---|---|
| GSE129308 | `otero-garcia-2022-nft-susceptibility` | 15 / 27 / 25 / 6 (73) | 33 | 103 | 19 | Sufficient to reproduce, to the extent the published sources allow | none |
| GSE138852 | `grubman-2019-entorhinal-atlas` | 16 / 31 / 36 / 9 (92) | 30 | 77 | 13 | Insufficient | No author code. Third-party tools cloned for reference: edroaldo/Ce... |
| GSE146639 | `alsema-2020-microglia-ad-cortex` | 11 / 31 / 19 / 11 (72) | 33 | 56 | 9 | insufficient | none |
| GSE147528 | `leng-2021-selective-vulnerability` | 17 / 20 / 28 / 10 (75) | 26 | 81 | 6 | Insufficient | none |
| GSE157827 | `jiang-2022-il1rl1-sst2` | 7 / 12 / 8 / 3 (30) | 24 | 37 | 9 | Insufficient | https://github.com/yjiangah/sST2-in-AD @ 08b712bf23ceb7ddcc5171aa35... |
| GSE157827 | `lau-2020-ad-pfc-snrnaseq` | 12 / 11 / 24 / 10 (57) | 26 | 59 | 8 | Insufficient | none |
| GSE175814 | `soreq-2023-ad-scrnaseq` | 8 / 9 / 18 / 5 (40) | 14 | 25 | 8 | Insufficient | none |
| GSE186538 | `franjic-2022-hippocampal-taxonomy` | 13 / 22 / 25 / 8 (68) | 43 | 51 | 8 | Insufficient | https://github.com/sestanlab/Hippocampus@d17dcd235e87b7baf0876d90c6... |
| GSE188545 | `zhang-2023-mtg-atlas` | 10 / 11 / 23 / 4 (48) | 30 | 102 | 8 | Insufficient | none |
| GSE199762 | `nascimento-2024-temporal-lobe-neurons` | 10 / 16 / 15 / 4 (45) | 22 | 46 | 8 | Insufficient | https://github.com/massisnascimento/ECstream @ 5d4326f90d9152f6387a... |
| GSE202210 | `zhu-2024-parkinson-pfc` | 16 / 16 / 23 / 7 (62) | 24 | 76 | 20 | Insufficient | none from the authors; third-party tool only: https://github.com/Te... |
| GSE220442 | `chen-2022-spatial-ad-mtg` | 14 / 10 / 22 / 7 (53) | 26 | 65 | 9 | Insufficient | none |
| GSE220442 | `chen-2025-dap12-slit2` | 11 / 19 / 13 / 7 (50) | 23 | 68 | 10 | Insufficient | https://github.com/lifan36/Chen-et-al-Dap12-2025 @ b2e21cc555c5d195... |
| GSE233567 | `febbraro-2023-cerebral-organoids` | 9 / 6 / 17 / 5 (37) | 11 | 49 | 9 | Insufficient | none |
| GSE243292 | `nguyen-2020-amyloid-responsive-microglia` | 14 / 24 / 27 / 10 (75) | 26 | 79 | 9 | Sufficient to reproduce at the level the sources allow | none |
| GSE244209 | `chou-2023-inpp5d-microglia` | 19 / 16 / 25 / 8 (68) | 30 | 72 | 10 | Insufficient | none |
| GSE263468 | `dharshini-2026-layer4-resilience` | 16 / 19 / 21 / 4 (60) | 34 | 76 | 10 | Sufficient to reproduce | none |
| GSE268599 | `serrano-pozo-2024-astrocytes` | 18 / 12 / 21 / 5 (56) | 37 | 52 | 16 | Sufficient to reproduce the trunk that GSE268599 supports | https://github.com/mindds/ad-progression-study @ c21eecdc4a6d871955... |
| GSE272082 | `liu-2025-eoad-multiome` | 23 / 32 / 43 / 8 (106) | 48 | 71 | 18 | Insufficient | https://github.com/bsml320/snMultiome_seOAD @ 04f30cabd0c91ff085f87... |
| GSE278619 | `acosta-ingram-2025-gramd1b` | 8 / 15 / 15 / 4 (42) | 23 | 23 | 9 | Insufficient | https://github.com/eturkes/acosta-organoid-scRNAseq @ ab166ea322911... |
| GSE284141 | `farrell-2025-dsad-apoe` | 9 / 15 / 16 / 5 (45) | 18 | 58 | 13 | Insufficient for exact reproduction | none |
| GSE287652 | `rodriguez-rodriguez-2025-entorhinal-onset` | 10 / 12 / 28 / 7 (57) | 24 | 98 | 11 | Insufficient | none |
| GSE288106 | `gatt-2026-ftld-tdp` | 14 / 24 / 27 / 7 (72) | 26 | 91 | 13 | Insufficient | none |
| GSE293791 | `feleke-2025-tau-multimers` | 12 / 20 / 12 / 5 (49) | 18 | 73 | 6 | Insufficient | https://github.com/rahfel/tauPLA@cf412c9ab2be7a90177ce5feb6714bbc9a... |
| GSE299277 | `von-maydell-2025-abca7` | 13 / 13 / 20 / 5 (51) | 34 | 28 | 15 | Sufficient to reproduce | https://github.com/djunamay/ABCA7lof2 @ e30884dfae1be79dfaa0592dd33... |
| GSE302285 | `diaz-riano-2026-refractory-epilepsy` | 19 / 19 / 33 / 6 (77) | 33 | 58 | 11 | Insufficient | https://github.com/jidiaz/scRNASeq-RefractoryEpilepsy_Colombia @ 3c... |
| GSE303823 | `chia-2025-dlb-microglia` | 15 / 19 / 20 / 5 (59) | 26 | 79 | 14 | Insufficient | https://github.com/JinmiaoChenLab/NNI_paper at 74a1a4c0eb987b6004d1... |
| GSE308007 | `huuki-myers-2025-apoe-entorhinal` | 15 / 26 / 19 / 6 (66) | 37 | 23 | 10 | Sufficient to reproduce | https://github.com/LieberInstitute/LFF_spatial_ERC @ 8d898bc775eb17... |
| GSE327289 | `estrella-2026-cerebrovascular` | 9 / 15 / 23 / 6 (53) | 26 | 52 | 13 | Insufficient | https://github.com/mindds/Vascular-AD-Tauopathy @ 377a1c17b13cd7cc2... |

## Revisions (2026-11-11)

- Paper versus code: in the 13 benchmarks with the authors' code, each disagreement is tagged `[paper≠code]` on the step in `ground_truth.md` (section A, with a "Paper vs code" line in section B) and on the affected rubric rows, which state both sides and which side the figures follow. Rows score either side until the marker's side is chosen.
- GSE175814: the library-to-diagnosis mapping comes from the GEO sample records (A1 and A3 AD, A2 and A4 control). GEO gives Braak III–IV for the AD libraries; the paper gives I and II.
- GSE157827 (Jiang 2022): the inferred per-donor rs1921622 genotypes were removed because no source publishes them. Genotype-dependent rows are marked unscorable, and C4 was added.
- GSE188545: the per-donor median genes and UMIs were replaced by the GEO sample table. GEO gives diagnosis only (no sex, no link to the paper's donor IDs). Sex-dependent rows follow rule S in the rubric.
