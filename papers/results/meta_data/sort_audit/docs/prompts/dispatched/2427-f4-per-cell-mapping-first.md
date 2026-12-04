---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2427
dispatched: 2026-11-13T11:59Z
agent: general
description: F4: per-cell mapping first
background: True
follow_up_to: ses_e2b47ca30ffe6FnaN1wuc9aEvo
---
A clarification from Mrinal of what matters most in your job, and one rule. Carry on from where you are, but make sure your outputs deliver this.

**The core deliverable is a cell-by-cell mapping. The distributions and the Jaccard analysis sit on top of it.** In his words: for cell A from the paper, what does the paper say it is, and what does our cell typing say it is. So, before any summary statistic, write `cell_mapping.tsv.gz` (on NEMO in your folder, with a short `cell_mapping_README.md` beside it):

- one row per cell of the deposit, for all seven studies;
- the authors' label as the paper's deposit gives it (fine and major where both exist), and its broad class;
- for each labelling of that cell: the label as that source gives it (fine where it has one), its broad class, and the relation between it and the authors' label: `same`, `finer` (our label is a subtype of theirs), `coarser`, `different`, `not_comparable`, or `missing` (the source has no label for this cell, with the reason: dropped by that source's quality control, outside the vocabulary, not in that source's object);
- "Our" cell typing means the labellings made without metadata: our Pan-human Azimuth labels for the four Tier 1 studies, and F2's MapMyCells labels for GSE263468 when `results/sort_audit/fasttrack/mmc_gse263468/READY` exists. The teams' labels come next as further columns. For the three Tier 2 studies we have no labels of our own; say so in the README, and their mapping is against the teams' labels.

Then, built from that file and nothing else, at the level of the actual labels and not only the twelve broad classes: for each authors' label, the distribution of what each source called those cells (counts and shares, the full list, not just the top one), and the reverse. That is the "trajectory" of each paper-defined population. The per-class Jaccard with donor jackknife intervals, kappa, ARI and AMI then follow as you were briefed, computed from the same file, so that every number can be traced back to rows of it.

**The rule**: never read, list, open or copy `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/META_DATA.xlsx` without asking Mrinal first. It is an organisation rule recorded in the team's own skill.
