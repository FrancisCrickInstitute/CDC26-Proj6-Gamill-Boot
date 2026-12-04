---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3857
received: 2026-11-13T14:02Z
agent_session: ses_e2afcce85ffeckzfi5cdxHcC2H
state: completed
description: Resume F8 neighbourhood check
---
<subagent sessionID="ses_e2afcce85ffeckzfi5cdxHcC2H" state="completed" description="Resume F8 neighbourhood check">
Yes: the check that uses no labels agrees that the sort lost chandelier cells, by about a third, and it finds no loss inside any other subclass. `REPORT.md` is written, on NEMO in `results/sort_audit/fasttrack/neighbourhood/` and locally in `fasttrack/neighbourhood/`. Every job finished (checked with `sacct`; the only failure was a figure for the capped embedding, which isn't needed).

## 1. Chandelier cells: the check agrees, beyond the twofold margin

Chandelier cells form their own region of the embedding: 1,153 of the 1,159 nuclei in the depleted chandelier neighbourhoods carry the chandelier label. That region is depleted in the sorted fraction under every embedding and at both neighbourhood sizes.

| Analysis | Neighbourhoods depleted | Relative capture (95% interval) |
|---|---|---|
| **My embedding, corrected for donor, k = 100 (primary)** | 18 of 19 | **0.29 (0.23 to 0.38)** |
| Same, k = 50 | 30 of 34 | 0.39 (0.29 to 0.52) |
| Custom team's embedding, k = 100 | 28 of 32 | 0.31 (0.23 to 0.43) |
| My embedding, corrected for donor × region × chemistry | 20 of 20 | 0.35 (0.28 to 0.45) |
| Counts capped at 1,000 per nucleus | 29 of 29 | 0.34 (0.26 to 0.45) |
| F5, using labels | | 0.34 (0.26 to 0.44) |

- **It is not a depth effect.** Per unit, chandelier capture is unrelated to which library was sequenced deeper (Spearman 0.13). It stays depleted in 4 of the 5 units where the sorted library was the deeper one.
- **The control finds nothing where it should.** With fraction labels shuffled within unit, the same summary sits at 0.90 to 1.12, and no chandelier neighbourhood is depleted.
- **The intervals are too narrow.** In the shuffles, 8 of 30 intervals excluded 1, so treat the effect as "about 0.3 to 0.4, far outside a null of about 0.9 to 1.1" rather than as an exact 95% interval.
- **The condition in spec 7.11 is met.** Chandelier can be called "missed by the sort". The marker prediction (spec 7.8) is still pending. The neuron set and the naming of neighbourhoods (70% of cells sharing one label) still use labels.

## 2. No loss inside a "captured" subclass

The primary analysis first flagged 257 depleted neighbourhoods inside captured subclasses, in 16 groups (10 met my replication rule). They are an artefact of sequencing depth, not missing cells:

- **Who they are:** in both fractions, the nuclei in these groups carry 1.3 to 4 times the counts of other nuclei of the same subclass. Glial and doublet signals are no higher.
- **Why they look depleted:** unsorted libraries were usually sequenced deeper. Per unit, how depleted the groups look tracks that depth ratio (Spearman −0.91). Where the sorted library was the deeper one, the groups are enriched in the sorted fraction instead.
- **What removing depth does:** with every nucleus capped at 1,000 counts, none of these neighbourhoods remain at k = 100 (4 at k = 50), and chandelier is unchanged.

A loss that differs only in total RNA per nucleus can't be told apart from library depth in this design.

Once depth is removed, F5's modest shortfalls reappear, all below 1 and within the twofold margin:

| Subclass | Capped embedding (95%) | F5 |
|---|---|---|
| Sst | 0.75 (0.64 to 0.87) | 0.75 |
| Sncg | 0.78 (0.61 to 0.99) | 0.68 |
| Pax6 | 0.82 (0.65 to 1.02) | 0.70 |
| Vip | 0.85 (0.75 to 0.96) | 0.71 |

Vip's interval sits just above F5's value. Pvalb is 0.99, against F5's 0.95.

## 3. Diagnostics, read before any label

- **Do the two fractions of one unit mix?** On a scale where 1 means as mixed as random labels: 0.949 in my embedding (lowest unit 0.72), 0.922 in the custom team's, 0.981 with counts capped. None separates the fractions. The worst-mixing units are those whose two libraries differ most in depth.
- **Do donors mix?** 7.5 before correction, 2.5 after (1 = fully mixed). The custom team's embedding stays at 9.8, because it was not corrected for donor.
- **Neighbourhood size:** mean 342 cells at k = 100, which meets Milo's rule of thumb; k = 50 was the second size.
- **Shuffle control:**
  - My own pre-set rule fails for the three main embeddings. My embedding, for example, gave 0, 0, 0, 4 and 1 false hits out of about 5,500 neighbourhoods, though p-values below 0.05 ran at the expected 5%. Their counts of depleted neighbourhoods are therefore flagged, and the verdicts rest on effect sizes.
  - The custom team's embedding is genuinely over-liberal (5 to 13 false hits per shuffle).
  - The capped embedding passes (no false hits at k = 100).
- **Agreement between embeddings:** my two corrections agree closely (0.93); the custom team's agrees less (0.55) but matches on chandelier, Sst and Pax6.

## What I ran, inferred and left out

- **Ran:**
  - Environment build, then my own embedding from raw counts. Glial-marker genes, RBFOX3, mitochondrial, ribosomal and sex-linked genes were left out of the gene selection. 3,000 variable genes, 30 PCs, Harmony on donor.
  - The custom team's embedding as the second one, Milo-style neighbourhoods, the shuffles, the labels step, then the depth checks and the capped embedding.
  - The test differs from Milo's own model: edgeR isn't in the container, and the plan fixes donor-level jackknife intervals. I pooled units within each neighbourhood with a Mantel–Haenszel ratio, tested with a donor jackknife, and corrected for overlap with Milo's spatial FDR.
  - The code was tested first on synthetic data with a planted chandelier loss and a hidden sub-state; both were recovered.
- **Rule changes:**
  - One amendment: the first variable-gene method failed in one donor, so I switched to scanpy's dispersion method before any embedding existed.
  - The depth checks and the capped embedding were added after the false losses appeared. Each was written into `RULES.md` before it was run.
- **Inferred, not measured:** that the false losses come from library depth (no sequencing metrics per library were available). Also that chandelier cells were lost at the gate rather than through fragile nuclei during sorting.
- **Left out:**
  - the 500-gene quality threshold;
  - the Drop-seq nuclei;
  - the comparison across studies in spec 7.7;
  - a second integration method other than Harmony;
  - doublet filtering;
  - the marker prediction.

I didn't touch `META_DATA.xlsx` or `analyses/`.

Files are in `fasttrack/neighbourhood/`:
- `REPORT.md`
- `RULES.md`
- `actions_reasons_log.txt`
- `report_tables.md`
- `fig_nhoods_by_subclass.png`
</subagent>
