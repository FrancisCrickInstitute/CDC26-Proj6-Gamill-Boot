# Paper-to-benchmark results

Each benchmark has two halves. `papers/context/<GSE>/<slug>/background.md` is the only file the agent under test receives. `papers/results/<GSE>/<slug>/` holds what the marker uses (`ground_truth.md`, `rubric.md`), the converted paper and supplement, the code record (`code/SOURCES.md`, plus the authors' own code where they published it) and `review_log.md`. Marking runs use `ground_truth.md`, `rubric.md` and the run transcript only, never `paper.md`.

GSE233567 and GSE240153 come from the same paper (Febbraro 2023) and share the GSE233567 benchmark. GSE295998 and GSE345792 have no publication and have no benchmark.

## Finished (12 of 29, as of 2026-11-11)

Rubric counts are Tool / Parameter / Result / Conclusion. "Discrepancies" counts paper-versus-code or within-paper disagreements listed in `review_log.md`.

| GSE | Benchmark | Rubric T / P / R / C (total) | Steps | UNSPECIFIED | Discrepancies | Ground-truth reviewer verdict | Code |
|---|---|---|---|---|---|---|---|
| GSE129308 | `otero-garcia-2022-nft-susceptibility` | 15 / 27 / 25 / 6 (73) | 33 | 103 | 19 | Sufficient to reproduce, to the extent the published sources allow | none |
| GSE138852 | `grubman-2019-entorhinal-atlas` | 16 / 31 / 36 / 9 (92) | 30 | 77 | 13 | Insufficient | No author code. Third-party tools cloned for reference: edroaldo/Ce... |
| GSE146639 | `alsema-2020-microglia-ad-cortex` | 11 / 31 / 19 / 11 (72) | 33 | 56 | 9 | insufficient | none |
| GSE147528 | `leng-2021-selective-vulnerability` | 17 / 20 / 28 / 10 (75) | 26 | 81 | 6 | Insufficient | none |
| GSE202210 | `zhu-2024-parkinson-pfc` | 16 / 16 / 23 / 7 (62) | 24 | 76 | 20 | Insufficient | none from the authors |
| GSE220442 | `chen-2025-dap12-slit2` | 11 / 19 / 13 / 7 (50) | 23 | 68 | 10 | Insufficient | https://github.com/lifan36/Chen-et-al-Dap12-2025 @ b2e21cc555c5d195... |
| GSE233567 | `febbraro-2023-cerebral-organoids` | 9 / 6 / 17 / 5 (37) | 11 | 49 | 9 | Insufficient | none |
| GSE243292 | `nguyen-2020-amyloid-responsive-microglia` | 14 / 24 / 27 / 10 (75) | 26 | 79 | 9 | Sufficient to reproduce at the level the sources allow | none |
| GSE284141 | `farrell-2025-dsad-apoe` | 9 / 15 / 16 / 5 (45) | 18 | 58 | 13 | Insufficient for exact reproduction | none |
| GSE287652 | `rodriguez-rodriguez-2025-entorhinal-onset` | 10 / 12 / 28 / 7 (57) | 24 | 98 | 11 | Insufficient | none |
| GSE288106 | `gatt-2026-ftld-tdp` | 14 / 24 / 27 / 7 (72) | 26 | 91 | 13 | Insufficient | none |
| GSE293791 | `feleke-2025-tau-multimers` | 12 / 20 / 12 / 5 (49) | 18 | 73 | 6 | Insufficient | https://github.com/rahfel/tauPLA@cf412c9ab2be7a90177ce5feb6714bbc9a... |

## Still to build

GSE244209 (Chou 2023, authored, awaiting review), GSE263468, GSE303823, GSE327289, GSE157827 (Jiang 2022 and Lau 2020), GSE268599, GSE220442 (Chen 2022), GSE188545, GSE272082, GSE308007, GSE175814, GSE186538, GSE199762, GSE302285, GSE278619, GSE299277.
