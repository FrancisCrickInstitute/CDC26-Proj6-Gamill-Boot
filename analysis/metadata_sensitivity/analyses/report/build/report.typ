// Pandoc template for the PDF version of the Track B report (pandoc -t typst --template, then typst-py).
#set document(title: "Track B: what metadata shapes the pooled data, and how sensitive the findings are to it")
#let accent = rgb("#004488")
#set page(
  paper: "a4",
  margin: (x: 2cm, top: 2.3cm, bottom: 2.2cm),
  header: context {
    if counter(page).get().first() > 1 [
      #set text(7pt, fill: luma(110))
      Track B report: what metadata shapes the pooled data, and how sensitive the findings are to it
      #h(1fr) Provisional version, built 2026-11-13 15:20 UTC · Track B repository commit a300f80 (branch metadata-sensitivity)
    ]
  },
  footer: context [
    #set text(8pt, fill: luma(60))
    #h(1fr) Page #counter(page).display("1") of #counter(page).final().first() #h(1fr)
  ],
)
#set text(font: ("Helvetica Neue", "Helvetica", "Arial", "Libertinus Serif"), size: 9.3pt, lang: "en")
#set par(justify: false, leading: 0.62em, spacing: 0.95em)
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  block(above: 0.4em, below: 0.9em, text(14.5pt, weight: "bold", fill: accent, it.body))
}
#show heading.where(level: 2): it => block(above: 1.3em, below: 0.6em, text(11pt, weight: "bold", it.body))
#show heading.where(level: 3): it => block(above: 1.1em, below: 0.5em, text(9.8pt, weight: "bold", it.body))
#set figure(numbering: none, gap: 0.6em)
#show figure: set block(breakable: false, above: 1.2em, below: 1.4em)
#show figure.where(kind: table): set block(breakable: true)
#show figure.where(kind: table): set figure.caption(position: top)
#show figure.caption: it => align(left, block(width: 100%, text(7.8pt, it.body)))
#set table(
  stroke: (x, y) => if y == 0 { (bottom: 0.8pt + black, top: 0.8pt + black) } else { (bottom: 0.25pt + luma(215)) },
  inset: (x: 3.5pt, y: 2.6pt),
)
#show table: set text(7.2pt)
#show table: set par(leading: 0.45em)
#show table.cell.where(y: 0): set text(weight: "bold")
#show raw: set text(font: ("Menlo", "DejaVu Sans Mono"), size: 0.88em)
#show link: set text(fill: accent)
#set list(indent: 0.6em, body-indent: 0.5em)

#block(width: 100%, below: 1.2em)[
  #text(17pt, weight: "bold", fill: accent)[Track B: what metadata shapes the pooled data, and how sensitive the findings are to it]
  #v(0.2em)
  #text(10.5pt, fill: luma(70))[Crick Data Challenge 2026, Project 6 (Gamill-Boot) · sort audit, Track B · for Mrinal Joshi]
  #v(0.1em)
  #text(8.5pt, fill: luma(90))[Provisional version, built 2026-11-13 15:20 UTC · Track B repository commit a300f80 (branch metadata-sensitivity)]
]

#block(above: 0.8em, below: 0.6em, text(12pt, weight: "bold", fill: accent)[Contents])
#outline(title: none, depth: 2, indent: auto)

#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Provisional.] 5 of the 5 analyses are in this version (B1, B4 (interim), B3, B2 (interim), B5); the others (none) are still running and their sections are placeholders. B3 (composition) and B5 (claims) appear in their corrected second versions, which the independent reviewer has since judged sound. B1 (metadata structure) appears in its third version, after the review and its follow-up. Where a review qualifies a result, this report says so next to it.

]
= Summary
<summary>
#strong[The question.] On the pooled Tier 1 and Tier 2 single-nucleus data, which metadata structures the data, and do the findings (cell populations, cell-type composition, differential expression, the published claims) hold when the data are split by a metadata flag such as sex? Every analysis uses donors as the unit, tests a flag directly with a flag-by-condition interaction, and compares each half with random subsets of the same size, so that a loss of power is not read as an effect.

#strong[What the answer is so far.]

- #strong[The donor is the largest structure in every team's embedding; disease leaves a small trace, sex a local one.] Donor (or library) explains 4.0% to 23.4% of the within-class variance of the embeddings, depending on the team's integration; then nuclear depth, within-study batch, study and region. With the library design held fixed (B1 version 3), AD against control explains variance beyond its null only in ALL custom (p 0.007, q 0.019), where age is beyond its null too (p 0.035), so disease cannot be separated from age there; in neighbourhoods it exceeds its null in ALL custom (combined p 0.002) and excGSE263468 custom (combined p 0.006), not with ClawBio and fable5.1: custom's lighter integration keeps a small AD signal. Sex explains no variance beyond the null in any object, but is a local neighbourhood signal in ALL custom (combined p 0.004, q 0.007). None of the 48 clusters that one metadata value defines is defined by condition, AD against control, sex, APOE or age, which is what chance gives (B1's rule would define 0.0 to 0.4 such clusters per object and covariate by chance). B1's post hoc Lamp5 candidate (a higher Lamp5 share of AD donors' inhibitory neurons in custom's ALL clustering) is not supported as a gain: B3's re-estimate finds Lamp5 flat against references outside GABAergic neurons (−0.42 to +0.06 log2) while Sst falls, so relative sparing at most; the shift within GABAergic neurons depends on whose labels are used (custom clusters +3.8 (p 0.010); custom MapMyCells +2.3 (p 0.096); fable5.1 +2.7 (p 0.074); ClawBio +0.3 (p 0.81)), and after selection its p is about 0.33 (0.010 × 35). The GFAP-high astrocyte shift is a weak, unreplicated candidate (sections 3 and 5).

- #strong[Composition: lower GABAergic and higher microglial share in AD, solid for these donors, not established across studies.] Measured over the six classes present in every unit, with study as a fixed covariate, the GABAergic share is lower in AD (−0.89 to −0.58 log2) and the microglial share higher (+0.50 to +1.09), at BH q ≤ 0.034 with every team's labels in both pools. With study treated as random, 0 of the 12 intervals for the two classes exclude 0, and modelling GSE263468's region and chemistry mix shrinks the ALL microglia effect to +0.37 to +0.43 (not significant with ClawBio labels) (section 5).

- #strong[No flag robustly modifies the composition finding, at a power that sees only large modifications.] Within-study interactions give 2 "matters" verdicts, both with custom labels only, and neither holds up: the PMI result is lost when one donor is left out, and the GSE138852 result rests on very few nuclei and one labelling (a post hoc minimum-count rule now excludes it); the design could detect only interactions of about 1.2 to 1.6 log2 or more for the categorical flags in ALL. Sorted material: GSE327289 shows the opposite AD effect on microglia relative to astrocytes, inseparable from that study and dependent on whose labels are used; NeuN+ sorting, compared within donor and region, changes nothing. The GFAP-high astrocyte shift is a candidate, not a finding: selected in these data, shared donors across the two teams, and weakened by adjustment (section 5).

- #strong[Cell populations (embedding and clustering) (B4, interim).] excGSE263468: no detectable effect of Sex, APOE4, Age and PMI; ALL: still running. Flags that split along study lines are not separable (section 4). Review of B4: sound with corrections, every "holds" stands, and "holds" means no detectable change in the overall partition or the neighbourhoods (AMI is dominated by seed noise and cannot see one population merging; kNN preservation is the informative measure). The age \< 72 y result is not a result: it was not stable on rerun. Reading the arm without integration for age and APOE has no basis; the Harmony arm was the pre-set primary. In ALL, the library flags (chemistry, region, sort) are expected to change by construction, as their halves hold different cells; B4 is fixing how they will be judged before reading them.

- #strong[Differential expression (B2, interim).] excGSE263468: no detectable effect of Sex, Age and Study left out; ALL: no detectable effect of Sex, Region, Sort, APOE4, Age, PMI and Study left out (some cell types still running). Flags that split along study lines are not separable (section 6). Review of B2: sound with corrections, three of them major, and no "matters" verdict stands: microglia without GSE327289 is a cell-type mismatch (perivascular macrophages against microglia, with effects of opposite sign); GABAergic neurons without GSE263468 is not assessable; chemistry in ALL is a Drop-seq against 10x v2 difference in a few donors, not AD biology. The endothelial, pericyte, fibroblast and T-cell AD genes rest mostly on one sorted study with few controls. B2 is correcting.

- #strong[The published claims: whether they hold in each half cannot be answered with these claims.] Under the registry's rule 10 of 45 tested claims reproduce in the full data (6 only at an uncorrected threshold); under the reviewer's claim-level rule, 40. 9 of the 10 cannot be split by any flag, the tenth fails in both halves as often as donor loss predicts, the testable interactions could detect only 1.3 to 4.2 log2, and the study with the most splittable donors has a batch present only in its controls (section 7).

- #strong[Several flags cannot be tested at all.] In the excGSE263468 pool, Chemistry, Region, Sort and APOE4 split along study lines (not separable from study); in ALL they become testable only through GSE263468's donors (section 1).

#figure(image("../figures/fig0-1_summary-matrix.svg", width: 100.0%),
  caption: [
    #strong[Figure 0.1.] Which metadata matters for which finding, so far. Rows: the eight flags; columns: the five kinds of finding, one per analysis; one panel per pool. Colour: the analysis's verdict for that flag over all the cell classes, clusters or claims it tested (any 'matters' makes the cell 'matters'). 'Matters' for the embedding (B1) means the flag explains more within-study variance than a restricted permutation of donors gives; for the other analyses it means the flag changes the AD-against-control finding by the analysis's own rule. 'Candidate': the rule is met only in part, in one labelling, or not robustly (B3: a 'matters' in one labelling or lost when one donor is left out). 'Not separable': the flag splits along study lines. 'Not assessable': too few donors of a condition in a half, or not testable. Dashed: analysis (or, for an interim analysis, that pool) still running; i: interim result. †: a caveat from the independent statistical review or from the analysis itself qualifies the cell (table below and section 9). Verdicts, no intervals; donors and intervals are in each section. Source: each section's verdict table (`build/verdicts/`), from the analyses' own tables.
  ]
)
<fig-summary-matrix>

#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[Three things a reader must not miss.]

+ #strong[The labels behind these analyses were not made blind.] They are the three teams' own cell labels and the authors' own labels and claims, made with knowledge of the design (including what was sorted). The blind cell typing of the sort-audit specification is a separate track.
+ #strong[The pooled objects are after each team's quality control.] The teams removed different nuclei and donors (ClawBio's excGSE263468 object holds no non-AD dementia donor), so "the same data" differ between teams.
+ #strong[Power is the binding limit.] Several studies have two to four control donors, most flags vary inside only one study, and a null verdict ("no detectable effect") means only that a large effect was not seen.

]
#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (6.59%, 6.59%, 16.48%, 16.48%, 18.68%, 16.48%, 18.68%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Embedding structure], [Cell populations (clustering)], [Composition], [Differential expression], [Published claims],),
    table.hline(),
    [excGSE263468], [Sex], [no detectable effect (within the null (design held fixed, B1) in all three objects)], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves (interim: 51--60 of 100 subsets); 3 cluster(s) flagged by the per-cluster screen (chance level with Harmony); fable5.1 check: no detectable change) \[interim\]], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [no detectable effect (10 classes tested) \[interim\]], [not assessable (cannot be answered: 1 of 10 reproduced claims splittable (reproduced in 0 of 1 halves; random subsets of that size reproduce it in 12% or fewer)) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Chemistry], [not separable (constant within every study)], [not separable (takes whole studies) \[interim\]], [not separable (split along study lines)], [not separable (split along study lines) \[interim\]], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Region], [not separable (constant within every study)], [not separable (takes whole studies) \[interim\]], [not separable (split along study lines)], [not separable (split along study lines) \[interim\]], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Sort], [not separable (constant within every study)], [not separable (takes whole studies) \[interim\]], [not separable (sorted material is GSE327289 alone) † review: GSE327289's microglia/astrocyte effect depends on whose labels are used], [not separable (split along study lines) \[interim\]], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [APOE4], [no detectable effect (within the null (design held fixed, B1) in all three objects; neighbourhoods beyond the design-fixed null (combined test) in ClawBio (p 0.012, q 0.072; both statistics); custom (p 0.014, q 0.024; both statistics); recorded for 38 donors of two studies (GSE243292, GSE327289))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves (interim: 52--60 of 100 subsets); 1 cluster(s) flagged by the per-cluster screen (chance level with Harmony)) \[interim\]], [not separable (split along study lines)], [not assessable (\< 3 donors of a condition in a half) \[interim\]], [not assessable (cannot be answered: 0 of 10 reproduced claims splittable) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Age], [no detectable effect (within the null (design held fixed, B1) in all three objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.032, q 0.038); numeric age within its null (q 0.17 to 0.34); recorded for 87 donors of two studies (GSE284141, GSE327289))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves (interim: 52--61 of 100 subsets); review: the interim 'changes' for \< 72 y flipped with the number of subsets (small AMI shortfall, cause unknown); within GSE327289 only) † review of B4: the interim "changes" was not a result (detail) \[interim\]], [no detectable effect (6 classes; detectable ≥ 0.8 log2)], [no detectable effect (4 classes tested; 1 crit. in 2) \[interim\]], [not assessable (cannot be answered: 0 of 10 reproduced claims splittable) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [PMI], [no detectable effect (within the null (design held fixed, B1) in all three objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.016, q 0.024); numeric pmi within its null (q 0.17 to 0.34); recorded for 16 donors of one study (GSE284141))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves (interim: 52--60 of 100 subsets); within GSE284141 only) \[interim\]], [candidate (candidate: Microglia (+PVM) (ClawBio); matters: Microglia (+PVM) (custom); candidate: Microglia (+PVM) (fable5.1); leave-one-donor-out largest q 0.62; 'matters' in one labelling only)], [not assessable (\< 3 donors of a condition in a half) \[interim\]], [not assessable (cannot be answered: 1 of 10 reproduced claims splittable (reproduced in 0 of 1 halves; random subsets of that size reproduce it in 12% or fewer)) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Study left out], [not separable (study itself: no null; 1.3 to 8.3% of within-class variance)], [not separable (each study left out) \[interim\]], [candidate (matters: Glutamatergic (custom); leave-one-donor-out largest q 0.09; 'matters' in one labelling only) † review: the GSE138852 result rests on very few nuclei and one labelling], [no detectable effect (36 leave-outs tested; 1 crit. in 7; † Microglia (+PVM) without GSE327289: cell-type mismatch, not a flag effect (B2's rule: matters; review)) † review: microglia without GSE327289 is a cell-type mismatch (perivascular macrophages), not a flag effect \[interim\]], [not assessable (n/a: each claim is tested in its own study) † review: the flag question cannot be answered with these claims],
    [ALL], [Sex], [no detectable effect (within the null (design held fixed, B1) in both objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.004, q 0.007))], [awaiting result (running (expected about 17:30 UTC))], [no detectable effect (6 classes; detectable ≥ 0.6 log2)], [no detectable effect (6 classes tested; 3 classes awaiting) \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Chemistry], [matters (beyond the null (design held fixed, B1; q \< 0.05) in custom (p 0.001, q 0.005); fable5.1 (p 0.001, q 0.005); neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.002, q 0.005; both statistics); fable5.1 (p 0.002, q 0.009; both statistics))], [awaiting result (running (expected about 17:30 UTC); expected to change by construction (library type not matched; review))], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [not assessable (\< 3 donors of a condition in a half; ‡ GABAergic: technology (Drop-seq against 10x v2), not AD biology (B2's rule: no detectable effect; review); 3 classes awaiting) † review: Drop-seq against 10x v2 in 5 AD and 3 control donors; technology, not AD biology \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Region], [matters (beyond the null (design held fixed, B1; q \< 0.05) in custom (p 0.001, q 0.005); fable5.1 (p 0.001, q 0.005); neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.002, q 0.005; both statistics); fable5.1 (p 0.002, q 0.009; both statistics))], [awaiting result (running (expected about 17:30 UTC); expected to change by construction (library type not matched; review))], [no detectable effect (6 classes; detectable ≥ 0.8 log2)], [no detectable effect (3 classes tested; 3 classes awaiting) \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Sort], [no detectable effect (within the null (design held fixed, B1) in both objects)], [awaiting result (running (expected about 17:30 UTC); expected to change by construction (library type not matched; review))], [no detectable effect (NeuN+ within donor and region: no class changes (q ≥ 0.60))], [no detectable effect (2 classes tested; 1 crit. in 1; 3 classes awaiting) \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [APOE4], [no detectable effect (within the null (design held fixed, B1) in both objects; recorded for 83 donors of three studies (GSE243292, GSE263468, GSE327289))], [awaiting result (running (expected about 17:30 UTC))], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [no detectable effect (2 classes tested; 3 classes awaiting) \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Age], [no detectable effect (within the null (design held fixed, B1) in both objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.032, q 0.048); numeric age p \< 0.05 but q ≥ 0.05 in custom (p 0.035, q 0.064); recorded for 133 donors of three studies (GSE263468, GSE284141, GSE327289))], [awaiting result (running (expected about 17:30 UTC))], [no detectable effect (6 classes; detectable ≥ 0.3 log2)], [no detectable effect (6 classes tested; 3 classes awaiting) \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [PMI], [no detectable effect (p \< 0.05 but q ≥ 0.05 (design held fixed, B1) in custom (p 0.025, q 0.055); fable5.1 (p 0.015, q 0.055); neighbourhoods beyond the design-fixed null (combined test) in fable5.1 (p 0.006, q 0.013; both statistics); numeric pmi within its null (q 0.17 to 0.30); recorded for 61 donors of two studies (GSE263468, GSE284141))], [awaiting result (running (expected about 17:30 UTC))], [no detectable effect (6 classes; detectable ≥ 0.3 log2)], [no detectable effect (3 classes tested; 3 classes awaiting) \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Study left out], [not separable (study itself: no null; 2.4 to 3.1% of within-class variance)], [awaiting result (running (expected about 17:30 UTC))], [candidate (candidate: Glutamatergic (fable5.1))], [no detectable effect (26 leave-outs tested; 1 crit. in 5; § GABAergic without GSE263468: no calibrated test (B2's rule: matters; review); † Microglia (+PVM) without GSE327289: cell-type mismatch, not a flag effect (B2's rule: matters; review); 3 classes awaiting) † review: microglia without GSE327289 is a cell-type mismatch; GABAergic neurons without GSE263468 have no calibrated test \[interim\]], [not assessable (claims are from the six excGSE263468 studies)],
  )]
  , caption: [#strong[Table 0.1.] Flag by finding type, with what lies behind each verdict.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Each cell: the verdict, then in brackets what it rests on (classes, clusters or claims tested; why a flag could not be tested), then any qualification by the independent review or by the analysis itself (†, with its source in `scripts/review_notes.tsv`). 'Awaiting result (running)': the analysis has not handed back. Table file: `analyses/report/tables/tab0-1_summary-matrix.tsv`.

]
]
]
= 1. Data and design
<data-and-design>
#strong[The pooled objects.] Five pooled objects were analysed (Table 1.1): the custom, fable5.1 and ClawBio teams' objects of the excGSE263468 pool, and the custom and fable5.1 objects of the ALL pool. ClawBio's ALL object was not present on NEMO when its size and date were last checked (2026-11-13 13:19 UTC). The objects hold 401,767, 396,375 and 355,586 nuclei (excGSE263468; custom, fable5.1, ClawBio) and 831,505 and 795,981 (ALL; custom, fable5.1). ClawBio's excGSE263468 object holds 78 donors, against 138 for the others: it lacks 60 Non-AD dementia donors.

#page(flipped: true)[

#figure(
  align(center)[#table(
    columns: (7.53%, 5.48%, 8.22%, 5.48%, 4.11%, 4.11%, 4.11%, 10.96%, 9.59%, 3.42%, 9.59%, 27.4%),
    align: (auto,auto,auto,right,right,right,right,auto,auto,right,auto,auto,),
    table.header([Object], [Team], [Pool], [Nuclei], [Donors], [Libraries], [Genes], [Graph built on], [Annotated from], [GB], [Modified (UTC)], [Path under results/],),
    table.hline(),
    [EXC\_custom], [custom], [excGSE263468], [401,767], [138], [143], [35,707], [X\_pca\_harmony (k=20)], [leiden\_r1], [10.4], [2026-11-12 21:57], [skills\_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468\_annotated.h5ad],
    [EXC\_fable], [fable5.1], [excGSE263468], [396,375], [138], [143], [34,221], [X\_pca\_harmony (k=15)], [leiden\_int\_r1.0], [9.1], [2026-11-12 22:50], [fable5.1\_skill/TIER1\_TIER2\_nobig/objects/06\_annotation/06\_final\_annotated.h5ad],
    [EXC\_clawbio], [ClawBio], [excGSE263468], [355,586], [78], [83], [9,614], [X\_scvi (k=15)], [], [5.0], [2026-11-13 00:14], [clawbio\_skill/TIER1\_TIER2\_EXCLUDING\_GSE263468/data/final/TIER1\_TIER2\_EXCLUDING\_GSE263468\_atlas\_annotated.h5ad],
    [ALL\_custom], [custom], [ALL], [831,505], [184], [386], [45,019], [X\_pca\_harmony (k=20)], [leiden\_r1], [34.8], [2026-11-12 22:02], [skills\_custom/TIER1n2/final/TIER1n2\_annotated.h5ad],
    [ALL\_fable], [fable5.1], [ALL], [795,981], [184], [386], [40,875], [X\_pca\_harmony (k=15)], [], [36.6], [2026-11-12 21:04], [fable5.1\_skill/TIER1\_TIER2/objects/06\_annotated.h5ad],
  )]
  , caption: [#strong[Table 1.1.] The pooled objects behind every analysis: one row per team and pool. All are after each team's quality control, so the teams kept different nuclei.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Nuclei and donors (a donor counts when it has at least one nucleus in the object) from `donor_flags.tsv`, checked equal to `object_keys.tsv`\; size and modification time read on NEMO with `stat` at 2026-11-13 13:19 UTC (`inputs/nemo_object_stat.tsv`). ClawBio's ALL object (`clawbio_skill/TIER1_TIER2/data/final/`) was not present at that check, so B1's inventory covers five objects. Table file: `analyses/report/tables/tab1-1_objects.tsv`.

]
]
#strong[Donors and conditions.] The deposited data hold 184 donors in 386 libraries from 7 studies (Figure 1.1, Table 1.2): 61 AD, 47 control, 16 intermediate and 60 with another neurodegenerative diagnosis. In GSE138852 each of the 6 units is a library pooling two donors. The excGSE263468 pool holds 138 donors (43 AD, 30 control). Condition is the shared definition as B1 applied it: AD is the custom team's `ad_path_stage` High, control is Low. That stage comes from different criteria in different studies (GSE138852: clinical diagnosis (stage assumed); GSE243292: amyloid/tau (AT) score; GSE263468: Braak stage; GSE284141: clinical diagnosis (stage assumed); GSE287652: Braak stage; GSE303823: clinical diagnosis (stage assumed); GSE327289: Braak stage), and "control" includes 18 low-pathology donors who were not diagnosed as controls (GSE263468 and GSE287652), against 29 diagnosed controls. Studies with few donors of a condition: GSE243292 (2 control, 8 AD), GSE303823 (4 control, 4 AD), GSE284141 (4 control, 12 AD) and GSE138852 (3 control, 3 AD).

#figure(image("../figures/fig1-1_cohort.svg", width: 100.0%),
  caption: [
    #strong[Figure 1.1.] The pooled data. (a) Donors per study by condition, all 184 deposited donors (6 GSE138852 units are libraries pooling two donors). GSE263468, in bold, is the study left out of the excGSE263468 pool. (b) Nuclei per study in each team's pooled object after its quality control (filled: ALL; open: excGSE263468). Counts, no intervals. Source: B1 `donor_flags.tsv` (five pooled objects, three teams).
  ]
)
<fig-cohort>

#page(flipped: true)[

#figure(
  align(center)[#table(
    columns: (6.57%, 16.06%, 13.14%, 5.84%, 16.06%, 2.19%, 2.92%, 2.92%, 2.92%, 2.92%, 2.92%, 5.11%, 5.11%, 5.11%, 5.11%, 5.11%),
    align: (auto,auto,auto,auto,auto,right,right,right,right,right,right,right,right,right,right,right,),
    table.header([Study], [Label], [Region], [Chemistry], [Sort fraction], [AD], [Control], [Interm.], [Non-AD dem.], [Donors], [Libraries], [EXC custom], [EXC fable], [EXC clawbio], [ALL custom], [ALL fable],),
    table.hline(),
    [GSE263468], [], [Precuneus (BA7); Prefrontal cortex (BA9); Primary visual cortex (BA17)], [10x v3; other], [All nuclei; NeuN+ (FANS)], [18], [17], [11], [0], [46], [243], [--], [--], [--], [394,349], [386,399],
    [GSE243292], [Nguyen2020\_DLPFC], [Prefrontal cortex (DLPFC)], [other], [Unsorted], [8], [2], [5], [0], [15], [15], [121,693], [106,166], [113,809], [121,693], [108,353],
    [GSE303823], [Chia2025\_PFC], [Prefrontal cortex], [10x v3], [Unsorted], [4], [4], [0], [12], [20], [20], [83,828], [84,803], [54,168], [86,930], [82,387],
    [GSE284141], [Farrell2025\_FCX], [Frontal cortex], [10x v3], [Unsorted], [12], [4], [0], [0], [16], [16], [125,952], [137,182], [139,148], [152,281], [147,243],
    [GSE327289], [Estrella2026\_ITG\_vascular], [Inferior temporal gyrus (BA20)], [10x v3], [NeuN-/OLIG2- (vascular/immune enriched)], [16], [7], [0], [48], [71], [76], [36,935], [35,335], [16,984], [36,958], [35,245],
    [GSE138852], [Grubman2019\_EC], [Entorhinal cortex], [other], [Unsorted], [3], [3], [0], [0], [6], [6], [11,332], [11,959], [12,847], [12,267], [12,417],
    [GSE287652], [Preprint2024\_EC\_incipientAD], [Entorhinal cortex], [10x v3], [Unsorted (nuclei, DNA-dye sorted in some samples)], [0], [10], [0], [0], [10], [10], [22,027], [20,930], [18,630], [27,027], [23,937],
    [All], [], [], [], [], [61], [47], [16], [60], [184], [386], [401,767], [396,375], [355,586], [831,505], [795,981],
  )]
  , caption: [#strong[Table 1.2.] The seven studies: design, donors by condition, libraries, and nuclei kept by each team.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Donors by condition (shared definition, applied by B1): AD = `ad_path_stage` High; Control = Low; Intermediate; Non-AD dementia = other neurodegenerative diagnoses whatever their stage. GSE138852: each of its 6 units is a library pooling two donors. The last five columns are nuclei in each pooled object (-- : study not in that pool). Chemistry 'other' includes GSE243292, whose chemistry B1 inferred as 10x v2 from its barcodes. Table file: `analyses/report/tables/tab1-2_studies.tsv`.

]
]
#strong[The flags] (Table 1.3). Sex is the recorded sex, or where none is recorded the custom team's call from XIST and chrY expression (31 donors in GSE138852, GSE243292 and GSE287652). Chemistry, region and sort are library-level: in GSE263468 one donor has several libraries that differ in all three. APOE is recorded for 83 donors in 3 studies, age for 133, the post-mortem interval (PMI) for 61. Age and PMI are split at each pool's donor median (ALL: 73.0 years and 15.5 hours; excGSE263468: 72.0 years and 26.5 hours). In the excGSE263468 pool PMI is recorded only for GSE284141 (16 donors), so its split compares donors of one study.

#figure(
  align(center)[#table(
    columns: (8.89%, 13.33%, 6.67%, 55.56%, 8.89%, 6.67%),
    align: (auto,auto,auto,auto,auto,auto,),
    table.header([Flag], [Groups], [Unit], [Rule], [Donors with a value], [Studies],),
    table.hline(),
    [Sex], [female; male], [donor], [recorded sex; where not recorded, the custom team's XIST/chrY call], [184 of 184], [7 of 7],
    [Chemistry], [10x v3; other], [library], [10x v3 against any other chemistry (10x v2, Drop-seq)], [184 of 184], [7 of 7],
    [Region], [frontal; other], [library], [frontal = BA9, DLPFC, prefrontal, frontal (BA10); other = BA7, BA17, inferior temporal gyrus, entorhinal cortex], [184 of 184], [7 of 7],
    [Sort], [sorted; unsorted], [library], [sorted = GSE263468's NeuN+ fraction and all of GSE327289; nuclei-only (DAPI, DyeCycle) sorts count as unsorted], [184 of 184], [7 of 7],
    [APOE4], [ε4 carrier; no ε4], [donor], [at least one ε4 allele, none; recorded genotypes only], [83 of 184], [3 of 7],
    [Age], [≥ median; \< median], [donor], [at or above the pool's donor median: ALL 73.0 y, excGSE263468 72.0 y], [133 of 184], [3 of 7],
    [PMI], [≥ median; \< median], [donor], [at or above the pool's donor median: ALL 15.5 h, excGSE263468 26.5 h], [61 of 184], [2 of 7],
    [Study left out], [without S; S alone], [donor], [each study left out in turn], [184 of 184], [7 of 7],
  )]
  , caption: [#strong[Table 1.3.] The eight metadata flags: groups, unit, rule and coverage (all 184 donors, ALL pool).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Definitions are the shared ones, as B1 applied them (`analyses/metadata_structure/README.md`). A library-level flag can put one donor in both groups: in GSE263468 one donor has several libraries that differ in chemistry, region and fraction. Table file: `analyses/report/tables/tab1-3_flags.tsv`.

]
#strong[Metadata facts that affect every analysis] (from B1's tables, corrected after the review of B1):

- #strong[GSE243292 is male-only and used a v2-generation kit.] Its chemistry is stated nowhere; all its barcodes are in the whitelist of the 10x v2 generation: 3' v2, or 5' v1/v2, which use the same list, most likely 3′ v2. It is male by both XIST and chrY: XIST is measured in its 15 libraries but detected in a median of 0.03% of nuclei, while 36% to 55% of nuclei carry a chrY transcript.
- #strong[In GSE327289, condition is entangled with sequencing batch.] Every AD donor was sequenced in 1 batch (ADprogression), every non-AD dementia donor in another (Tauopathy), and 5 of its 7 control donors also have a library in that other batch. AD against control there should be contrasted within the AD batch, or with batch in the model (B1's corrected `README.md`).
- #strong[The condition field differs between the pooled objects] (EXC custom: `ad_stage`\; EXC fable: `ad_pathology_stage`\; EXC clawbio: none of these; ALL custom: `ad_path_stage`\; ALL fable: `disease_group`), with different values. Every analysis takes condition from B1's `donor_flags.tsv`, not from an object.
- #strong[The PMI and APOE flags are thin in the excGSE263468 pool], as above.

#strong[Assessability.] A half with fewer than three donors of a condition cannot test AD against control (Figure 1.2, Table 1.4). On the deposited donors, the halves that cannot are, in excGSE263468: APOE4 ε4 carrier (13 AD, 0 control) and PMI ≥ median (7 AD, 1 control); in ALL: none. Leaving a study out always leaves enough donors, but the study alone cannot be tested for GSE243292 (8 AD, 2 control) and GSE287652 (0 AD, 10 control). Each analysis then applies its own filters (a minimum number of nuclei per donor, sorted libraries removed), so its own counts can be smaller; its section gives them.

#figure(image("../figures/fig1-2_assessability.svg", width: 100.0%),
  caption: [
    #strong[Figure 1.2.] Assessability of each half. AD (upper bar) and control (lower bar) donors in each half of each flag, and in each study alone (leaving a study out always leaves enough donors; the study alone may not). Grey rows and 'n.a.': fewer than 3 donors of a condition, so the half cannot test AD against control. Deposited donors of each pool; counts, no intervals; the team objects hold the same AD and control donors. Source: B1 `donor_flags.tsv`, `library_flags.tsv`, checked against `flag_donor_counts.tsv`.
  ]
)
<fig-assessability>

#figure(
  align(center)[#table(
    columns: (15%, 20%, 12.5%, 15%, 12.5%, 15%, 10%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Half 1], [AD/Ctrl 1], [Half 2], [AD/Ctrl 2], [Not recorded],),
    table.hline(),
    [ALL], [Sex], [female], [33/18], [male], [28/29], [0/0],
    [ALL], [Chemistry], [10x v3], [40/33], [other], [26/17], [0/0],
    [ALL], [Region], [frontal], [39/26], [other], [33/27], [0/0],
    [ALL], [Sort], [sorted], [34/24], [unsorted], [44/36], [0/0],
    [ALL], [APOE4], [ε4 carrier], [24/3], [no ε4], [18/22], [19/22],
    [ALL], [Age], [≥ median], [29/11], [\< median], [17/17], [15/19],
    [ALL], [PMI], [≥ median], [15/12], [\< median], [15/9], [31/26],
    [ALL], [Study: GSE138852], [without], [58/44], [alone], [3/3], [],
    [ALL], [Study: GSE243292], [without], [53/45], [alone], [#strong[8/2] (n.a.)], [],
    [ALL], [Study: GSE263468], [without], [43/30], [alone], [18/17], [],
    [ALL], [Study: GSE284141], [without], [49/43], [alone], [12/4], [],
    [ALL], [Study: GSE287652], [without], [61/37], [alone], [#strong[0/10] (n.a.)], [],
    [ALL], [Study: GSE303823], [without], [57/43], [alone], [4/4], [],
    [ALL], [Study: GSE327289], [without], [45/40], [alone], [16/7], [],
    [excGSE263468], [Sex], [female], [21/12], [male], [22/18], [0/0],
    [excGSE263468], [Chemistry], [10x v3], [32/25], [other], [11/5], [0/0],
    [excGSE263468], [Region], [frontal], [24/10], [other], [19/20], [0/0],
    [excGSE263468], [Sort], [sorted], [16/7], [unsorted], [27/23], [0/0],
    [excGSE263468], [APOE4], [ε4 carrier], [#strong[13/0] (n.a.)], [no ε4], [11/9], [19/21],
    [excGSE263468], [Age], [≥ median], [14/6], [\< median], [14/5], [15/19],
    [excGSE263468], [PMI], [≥ median], [#strong[7/1] (n.a.)], [\< median], [5/3], [31/26],
    [excGSE263468], [Study: GSE138852], [without], [40/27], [alone], [3/3], [],
    [excGSE263468], [Study: GSE243292], [without], [35/28], [alone], [#strong[8/2] (n.a.)], [],
    [excGSE263468], [Study: GSE284141], [without], [31/26], [alone], [12/4], [],
    [excGSE263468], [Study: GSE287652], [without], [43/20], [alone], [#strong[0/10] (n.a.)], [],
    [excGSE263468], [Study: GSE303823], [without], [39/26], [alone], [4/4], [],
    [excGSE263468], [Study: GSE327289], [without], [27/23], [alone], [16/7], [],
  )]
  , caption: [#strong[Table 1.4.] Assessability: AD and control donors in each half of each flag, per pool.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
AD/Ctrl: donors of each condition in the half (deposited donors; GSE138852 counted as pooled libraries). #strong[Bold (n.a.)]: fewer than 3 AD or 3 control donors, so the half cannot test AD against control (not assessable). Library-level flags count a donor in each half where it has a library. The team objects hold the same AD and control donors as the deposited data (differences: none). Each analysis applies its own unit filters (for example a minimum of nuclei per donor, or sorted libraries removed), so its own counts can be smaller; each section gives them. Table file: `analyses/report/tables/tab1-4_assessability.tsv`.

]
#strong[Which flags split along study lines] (Figure 1.3, Table 1.5). A flag can be told apart from study only where it varies inside a study that holds both conditions. In excGSE263468, Chemistry, Region, Sort and APOE4 do not vary inside any such study: they are #strong[not separable from study], and every analysis reports them as such, never as an effect. Age and PMI vary inside one study only there (Age (GSE327289) and PMI (GSE284141)). In ALL every flag varies inside at least one study, but Chemistry (GSE263468), Region (GSE263468), Sort (GSE263468), APOE4 (GSE263468) and PMI (GSE263468) do so inside one study only: any statement about them rests on that study's donors.

#figure(image("../figures/fig1-3_flag-study.svg", width: 100.0%),
  caption: [
    #strong[Figure 1.3.] Flags by study. Each cell gives the AD/control donors of a study in one half of a flag; the shade grows with their number. A study whose donors sit in one half only of a flag contributes nothing to telling that flag apart from study; a flag every study holds in one half only is not separable from study. Dotted cells: the flag is not recorded for that study. Library-level flags (chemistry, region, sort) count a donor in each half where it has a library. Age and PMI are split at each pool's own median. Deposited donors; counts, no intervals. Source: B1 `donor_flags.tsv`, `library_flags.tsv`.
  ]
)
<fig-flag-study>

#figure(
  align(center)[#table(
    columns: (10.08%, 7.56%, 5.88%, 5.88%, 25.21%, 5.88%, 5.88%, 33.61%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Unit], [Studies recording it], [Studies with both halves × both conditions], [… with ≥ 3 donors in each], [Cramér's V (study × half)], [Reading],),
    table.hline(),
    [ALL], [Sex], [donor], [7], [5 (GSE138852, GSE263468, GSE284141, GSE303823, GSE327289)], [2], [0.34], [separable within GSE263468 and GSE327289],
    [ALL], [Chemistry], [library], [7], [1 (GSE263468)], [1], [0.73], [separable within GSE263468],
    [ALL], [Region], [library], [7], [1 (GSE263468)], [1], [0.57], [separable within GSE263468],
    [ALL], [Sort], [library], [7], [1 (GSE263468)], [1], [0.57], [separable within GSE263468],
    [ALL], [APOE4], [donor], [3], [1 (GSE263468)], [1], [0.20], [separable within GSE263468],
    [ALL], [Age], [donor], [3], [2 (GSE263468, GSE327289)], [0], [0.60], [separable only within GSE263468 and GSE327289, with fewer than 3 donors of a condition in a half there],
    [ALL], [PMI], [donor], [2], [1 (GSE263468)], [1], [0.30], [separable within GSE263468],
    [excGSE263468], [Sex], [donor], [6], [4 (GSE138852, GSE284141, GSE303823, GSE327289)], [1], [0.41], [separable within GSE327289],
    [excGSE263468], [Chemistry], [library], [6], [0], [0], [1.00], [not separable from study],
    [excGSE263468], [Region], [library], [6], [0], [0], [1.00], [not separable from study],
    [excGSE263468], [Sort], [library], [6], [0], [0], [1.00], [not separable from study],
    [excGSE263468], [APOE4], [donor], [2], [0], [0], [0.28], [not separable from study],
    [excGSE263468], [Age], [donor], [2], [1 (GSE327289)], [0], [0.86], [separable only within GSE327289, with fewer than 3 donors of a condition in a half there],
    [excGSE263468], [PMI], [donor], [1], [1 (GSE284141)], [0], [NA], [separable only within GSE284141, with fewer than 3 donors of a condition in a half there],
  )]
  , caption: [#strong[Table 1.5.] Which flags split along study lines.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
A flag is separable from study only where it varies inside a study that holds both conditions: only there can a flag-by-condition interaction be told apart from a study-by-condition difference. Counts use AD and control donors with a recorded value (for library-level flags, a donor's libraries, so in GSE263468 the comparison is within donors). Cramér's V is descriptive: 1 means the half is fully determined by study. The study flag is not listed: leaving a study out is a study effect by definition. Table file: `analyses/report/tables/tab1-5_separability.tsv`.

]
#strong[Version of the flags.] B1's flag tables are live; its version 2 added columns (batch, barcode whitelist, sex-gene counts) and changed no existing value. This section reads the version of 2026-11-13 14:10 UTC (SHA-256 2dfa51fd3b8c). The results of B3 and B5 shown in this version were computed on an earlier version, in which GSE138852's pooled libraries had no sex; B1 has since assigned one to each, as each library is single-sex. Those libraries are therefore outside the sex halves of sections 5 and 7.

= 2. How each question was tested
<how-each-question-was-tested>
#strong[Rules shared by every analysis.] The donor is the unit of replication (in GSE138852, the pooled library); cells are never replicates. The primary contrast is AD against control. Whether a flag matters is tested directly, by a flag-by-condition interaction in one model of all donors, not by comparing significance in two halves. Each half is compared with many random subsets of the same numbers of donors, so that a half that finds less because it is smaller is not read as an effect. A flag that splits along study lines is "not separable"\; a half with fewer than three donors of a condition is "not assessable". Details are in each analysis's `methods.md`.

- #strong[Metadata structure (B1).] Share of each team's embedding variance explained by each covariate within cell class (cell-type-adjusted principal component regression, scIB definition), tested against a restricted permutation null that shuffles donors within study or libraries within donor; neighbour mixing on the teams' own graphs; clusters in which one metadata value makes up at least 90% of the nuclei.
- #strong[Cell populations (B4).] One fixed embedding and clustering protocol, taken from the teams' documented runs and not tuned per subset, run on the full data, on each half of each flag, and on many random subsets matched on donors per condition and study; each half's recovery of the full-data clusters (best-match Jaccard), agreement of the whole partition and preservation of neighbourhoods are compared with the matched subsets and with the full data's own seed-to-seed variation. Details in section 4 and B4's `methods.md`.
- #strong[Composition (B3, version 2).] Per donor, each class's log-ratio to the geometric mean of the six classes present in every unit; AD against control with study as a fixed covariate (limma, robust empirical Bayes), cross-checked with study as random (Hartung--Knapp intervals) and with propeller; the flag-by-condition interaction fitted only within studies that hold every level-by-condition cell (age and PMI continuous); a flag "matters" for a class if its interaction has BH q \< 0.05 within the flag and pool-wide. Three teams' labels in turn.
- #strong[Differential expression (B2).] Donor-by-cell-type pseudobulk; AD against control with study in the model; the flag-by-condition interaction in one model of all donors, with a permutation null; each half's agreement with the full-data fold changes compared with random subsets of matched size. Details in section 6 and B2's `methods.md`.
- #strong[Published claims (B5, version 2).] Each of the registered claims tested within its own study on donor pseudobulk (edgeR quasi-likelihood; paired within donors for state-against-reference claims), under the registry's rule and, as a post hoc sensitivity, the reviewer's claim-level rule; in each half with at least three donors per group, against 200 matched random subsets; and with a flag-by-condition interaction, assessable only with at least three donors in every cell.

#figure(
  align(center)[#table(
    columns: (5.71%, 35.71%, 21.43%, 4.29%, 8.57%, 7.14%, 8.57%, 8.57%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Analysis], [Question], [Folder], [Report section], [Status], [Brought in], [report.md checksum], [methods.md checksum],),
    table.hline(),
    [B1-flags], [The metadata inventory and the per-donor flags (B1, step 1).], [analyses/metadata\_structure/], [1], [in this report], [2026-11-13], [867cf172a765], [0cba75d4e950],
    [B1], [Which metadata structures each team's embedding and clustering, and which clusters one metadata value defines?], [analyses/metadata\_structure/], [3], [in this report], [2026-11-13], [867cf172a765], [0cba75d4e950],
    [B4], [Do the cell populations (embedding and clustering) hold in each half of each flag?], [analyses/metadata\_sensitivity\_clustering/], [4], [in this report, interim], [2026-11-13], [00cbd9bf2c30], [8de7f6d5cc1f],
    [B3], [Does cell-type composition, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_composition/], [5], [in this report], [2026-11-13], [3c188e534006], [9c7224240f05],
    [B2], [Does cell-type differential expression, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_de/], [6], [in this report, interim], [2026-11-13], [e04cd6076dd4], [37e5e9ec8d00],
    [B5], [Do the 59 published claims hold in each half of each flag?], [analyses/metadata\_sensitivity\_claims/], [7], [in this report], [2026-11-13], [d43ec1a09091], [6f4f1e9f246b],
  )]
  , caption: [#strong[Table 2.1.] The analyses behind this report and their status at this build.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
An analysis is brought in only when its author has handed back its report, methods and tables; partial outputs are never used. Checksums (SHA-256, first 12 characters) identify the version of each analysis's own report and methods read for this build. Table file: `analyses/report/tables/tab2-1_analyses.tsv`.

]
= 3. Which metadata shapes the pooled data? (B1)
<which-metadata-shapes-the-pooled-data-b1>
B1 asked which metadata variables structure each team's embedding and clustering, how strongly, and which clusters a single metadata value defines. It worked on the teams' own objects: the excGSE263468 pool from all three teams (custom and fable5.1 138 donors each, ClawBio 78) and the ALL pool from custom and fable5.1 (custom and fable5.1 184 donors each). The ClawBio ALL object did not exist when B1 ran, and is not covered. Everything here uses the teams' embeddings, clusters and labels, which were made with knowledge of the design: these are not blind analyses. Methods in brief are in section 2; B1's `methods.md` has the detail. This section follows B1's report version 3 (2026-11-13 14:30 UTC), which applies the independent statistical review; B1's §0 lists every change from version 1, which is kept under `superseded/`. All figures here are drawn by the report's own script from B1's corrected tables, not copied from B1's `figures/`, which still show the version-1 null.

#strong[In short.]

- The donor is the largest structure in every embedding (4.0 to 23.4% of the within-class variance), and the NeuN sort does not move nuclei of the same class within a donor. Study remains at 1.3 to 8.3% after integration, against 16.4 to 23.6% before it. How much donor and study remain depends on how each team integrated.
- With batch and library design held fixed (the corrected null), the four-level condition exceeds the null in two objects (excGSE263468 custom and ALL custom), and in excGSE263468 custom that is the GSE303823 dementia-neuron artefact cluster. AD against control exceeds it on variance only in ALL custom +1.0 points, p = 0.007, q = 0.019, and there it is not separable from age: GSE263468's AD donors are older (median 86.5 against 68.0 years; 16 of 18 AD donors and 5 of 17 controls at or above the pool's age median); in neighbourhoods it exceeds the null in ALL custom p = 0.002 and excGSE263468 custom p = 0.006 and in no fable5.1 or ClawBio object, so custom's lighter integration keeps a small AD signal and the others do not.
- The PMI median split exceeds the null on p in ALL custom and ALL fable5.1 (p = 0.025; p = 0.015), but BH q is 0.055, so under the summary's rule (p and q \< 0.05) the verdict is #strong[no detectable effect] for the embedding. B1 reads it as a post-mortem axis of the ALL pool, separate from disease (7 of 18 AD donors and 8 of 17 controls of GSE263468 are at or above the PMI median); neighbourhoods support it in ALL fable5.1 p = 0.006 and excGSE263468 custom p = 0.016, and B1 version 3 calls it a candidate axis.
- Sex and APOE ε4 explain no variance beyond the null anywhere. In neighbourhoods (B1's combined neighbour test, version 3), sex in ALL custom is a #strong[local neighbourhood signal, not a variance axis] (p = 0.004); APOE ε4 exceeds the null in excGSE263468 ClawBio p = 0.012 and excGSE263468 custom p = 0.014 but cannot be told from disease (no control carries ε4 in GSE243292 and GSE327289); the age split in ALL custom p = 0.032 and excGSE263468 custom p = 0.032. Of the 30 donor-level neighbour tests, 12 exceed the null by the combined test, six by version 2's stricter rule requiring both statistics.
- Chemistry and region structure nuclei of the same GSE263468 donor (ALL pool, both teams), at 50 to 57% of the size version 1 stated once each is tested with the other held fixed; in excGSE263468 they, and the sort, are constant within every study and not separable from study.
- 48 clusters are defined by one metadata value under B1's rule, whose thresholds were tuned on these data. None is defined by AD against control, sex, APOE or age, which is what chance gives (0.0 to 0.4 such clusters per object). The cluster version 1 listed as defined by the PMI split is a two-donor quality-control artefact.
- Among B1's 349 donor-level cluster tests, the strongest AD association is ALL custom cluster 25 (Lamp5 interneurons): +3.9 points of AD donors' inhibitory neurons with the design held fixed (p \< 0.001; about 0.021 after selection within the object, about 0.10 across objects). It is a #strong[credible post hoc candidate], weakest in GSE263468, where most of the data are, and as likely relative sparing as a gain, since Vip and Sst shares fall. The astrocyte GFAP-high shift is a weak, unreplicated candidate; B3 (section 5) tests both as composition.

== How strongly each covariate structures the embedding
<how-strongly-each-covariate-structures-the-embedding>
B1 measures, for each covariate, the share of the embedding's variance it explains #emph[within broad cell class]: cell-type-adjusted principal component regression (the scIB definition) on the representation each team built its neighbour graph and clusters on (Harmony PCA for custom and fable5.1, scVI for ClawBio). Adjusting for class removes 'the covariate changes the cell-type mix' and keeps 'the covariate moves nuclei of the same type'. #strong[The null holds the design fixed] (B1 version 2, adopting the review's correction): the variance is computed inside study × batch × chemistry × region × sort cells, donors are permuted within study × batch, and chemistry, region and sort are each tested with the other two held fixed. Version 1 permuted donors across all of a study, which treated them as exchangeable although batch and library design differ by group (in GSE327289 every AD donor was sequenced in one batch; in GSE263468 donors' libraries differ in chemistry, region and sort mix, differently by condition). A covariate constant within every study of a pool has no valid null: it is #strong[not separable from study]. Donor and library are the units of replication, study is the top of the design, and per-nucleus quality measures have effect sizes only. B1 calls a result beyond the null at p ≤ 0.05 and shows BH q within object; the report's summary requires both p and q \< 0.05. Figure 3.1 and Table 3.1 show the result; the table also gives version 1's p-values for comparison.

#strong[Donor, depth and study.] Within cell class, donor explains custom 23.4%, fable5.1 4.0%, ClawBio 18.6% of the variance in the excGSE263468 objects and custom 15.8%, fable5.1 6.8% in ALL; library, the unit nested in donor, as much or slightly more in each object. Study explains custom 4.1%, fable5.1 1.3%, ClawBio 8.3% in excGSE263468 and custom 2.4%, fable5.1 3.1% in ALL, against 16.4 to 23.6% in the unintegrated PCA of the same objects (B1 `integration_effect.tsv`). For scale, broad cell class explains 35 to 80% of the total variance. Nuclear depth (genes per nucleus) explains 7.5 to 13.0% within class, but that mixes differences between libraries and studies with per-nucleus depth; within class and library it explains excGSE263468 custom 6.7%, excGSE263468 fable5.1 14.1%, excGSE263468 ClawBio 3.8%, ALL custom 12.3%, ALL fable5.1 11.1% (the review's rerun, `B1_checks/rv_perm_all_objects.tsv`): above donor in fable5.1, under half the within-class figure in ClawBio. Within a class, gene count also tracks subtype, so not all of it is technical.

#strong[Donor-level covariates, design held fixed.] #emph[Condition (4 levels):] excGSE263468 custom +2.5 points, p = 0.001, q = 0.008 and ALL custom +0.9 points, p = 0.006, q = 0.019; within the null in excGSE263468 fable5.1, excGSE263468 ClawBio and ALL fable5.1. Version 1 had found it in four objects. In excGSE263468 custom the signal is the GSE303823 DLB/PDD neuron cluster, an artefact of one study's non-AD dementia donors (below). #emph[AD against control:] ALL custom +1.0 points, p = 0.007, q = 0.019; elsewhere excGSE263468 custom p = 0.058, excGSE263468 fable5.1 p = 0.21, excGSE263468 ClawBio p = 0.10, ALL fable5.1 p = 0.68. In ALL custom GSE263468 gives 44% and GSE284141 gives 26% of its sum of squares (the review's decomposition), and GSE263468's AD donors are older (median 86.5 against 68.0 years; 16 of 18 AD donors and 5 of 17 controls at or above the pool's age median), so disease and age cannot be separated there (numeric age: ALL custom +0.6 points, p = 0.035, q = 0.064). #emph[PMI median split:] ALL custom +0.8 points, p = 0.025, q = 0.055 and ALL fable5.1 +0.1 points, p = 0.015, q = 0.055; within the null in excGSE263468. Numeric PMI stays within its null everywhere. In the ALL pool PMI is recorded for GSE263468 and GSE284141 only. The review read PMI, age and AD as one inseparable GSE263468 axis; B1 disagrees for PMI, because 7 of 18 AD donors and 8 of 17 controls of GSE263468 are at or above the PMI median, unlike age. #emph[Sex] (p 0.11 to 0.84) and #emph[APOE ε4] (p 0.13 to 0.82) are within the null in every object; so is the age split.

#strong[Library-level covariates inside GSE263468 donors (ALL only).] Chemistry, region and sort vary together inside these donors, so each is now tested with the other two held fixed: ALL custom chemistry 0.82% against a null mean of 0.56% (p = 0.001; version 1: 1.63%); ALL custom region 0.99% against a null mean of 0.74% (p = 0.001; version 1: 1.78%); ALL fable5.1 chemistry 0.12% against a null mean of 0.09% (p = 0.001; version 1: 0.22%); ALL fable5.1 region 0.10% against a null mean of 0.07% (p = 0.001; version 1: 0.19%). Both remain beyond the null, at 50 to 57% of the size version 1 stated. The sort does not: ALL custom p = 1.00; ALL fable5.1 p = 0.16. The sort changes which cells are captured, not where a captured cell of a given class sits. Chemistry and region are 7 to 10 times larger in custom than in fable5.1, a description rather than a calibrated comparison, since the embeddings differ in size and construction.

#strong[Not separable from study.] In the excGSE263468 pool, region (detailed), chemistry, region (frontal/other) and sort are constant within every study, so they have no valid null and their within-class variance (region (detailed) 1.2 to 7.3%, chemistry 0.6 to 3.7%, region (frontal/other) 0.2 to 2.7%, sort 0.2 to 2.3%) cannot be told apart from study. The within-class variance of within-study batch includes study, so its size is mostly study's; inside study it adds 0.1 to 0.9%.

#figure(image("../figures/fig3-1_structure-ranking.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.1.] Which metadata structures the teams' embeddings. (a) Share of the embedding's variance that each covariate explains within broad cell class (cell-type-adjusted principal component regression, on the representation each team built its neighbour graph on: Harmony PCA for custom and fable5.1, scVI for ClawBio). Rows in B1's order (mean over the five objects). (b) The test: the variance the covariate explains inside study (donor-level covariates; batch: libraries within study) or inside donor (chemistry, region and sort in ALL, which vary between a GSE263468 donor's libraries), against 999 restricted permutations: B1 version 2's design-fixed test, from B1's `design_null_r2.tsv` (the independent review's rerun, adopted by B1 in its version 2). The covariate's variance is computed inside study × batch × chemistry × region × sort cells; donors are permuted within study × batch; chemistry, region and sort are each tested with the other two held fixed. Tick: null mean. Black ring: p ≤ 0.05 and BH q \< 0.05 within object (the summary's criterion); dashed grey ring: p ≤ 0.05 but q ≥ 0.05. Within-study batch and detailed region were not retested. B1's version-1 null, which ignored the design, is not shown; its p-values are in Table 3.1. The review ran ClawBio with 199 permutations (smallest p 0.005), the others with 999 (smallest p 0.001). Italic: covariates with no valid null ('exc: not separable': constant within every study of the excGSE263468 pool, tested in ALL only). Open markers: excGSE263468 pool; filled: ALL. Donors per object: custom, excGSE263468 138, fable5.1, excGSE263468 138, ClawBio, excGSE263468 78, custom, ALL 184, fable5.1, ALL 184. Point estimates, cell-weighted; no interval (no donor resampling). Drawn here from the tables; B1's own figure still shows the version-1 null. Source: B1 `covariate_ranking.tsv` (panel a) and `design_null_r2.tsv` (panel b).
  ]
)
<fig-structure-ranking>

#page(flipped: true)[

#figure(
  align(center)[#table(
    columns: (2.05%, 15.07%, 10.96%, 8.9%, 8.9%, 8.9%, 8.9%, 8.9%, 27.4%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([\#], [Covariate], [Varies at], [custom, excGSE263468], [fable5.1, excGSE263468], [ClawBio, excGSE263468], [custom, ALL], [fable5.1, ALL], [Null (999 restricted permutations)],),
    table.hline(),
    [1], [Library], [library], [23.4], [4.0], [18.7], [19.0], [7.4], [none: unit of replication],
    [2], [Donor], [donor], [23.4], [4.0], [18.6], [15.8], [6.8], [none: unit of replication],
    [3], [Genes per nucleus (log)], [cell], [7.7], [9.1], [8.3], [13.0], [7.5], [none: per nucleus],
    [4], [Counts per nucleus (log)], [cell], [7.8], [8.7], [9.0], [12.6], [7.2], [none: per nucleus],
    [5], [Batch within study], [library], [4.3 (p 1.00)], [1.4 (p 0.001)], [8.7 (p 0.32)], [3.2 (p 0.002)], [3.8 (p 0.001)], [libraries within study],
    [6], [Region (detailed)], [study (exc); library (ALL)], [4.0], [1.2], [7.3], [3.6 (p 0.001)], [3.2 (p 0.001)], [libraries within donor (ALL); excGSE263468: not separable from study],
    [7], [Study], [study], [4.1], [1.3], [8.3], [2.4], [3.1], [none: top of the design],
    [8], [Mitochondrial %], [cell], [4.9], [1.5], [--], [3.0], [1.3], [none: per nucleus],
    [9], [Condition (4 levels)], [donor], [#strong[6.9 (p 0.001 → 0.001)]], [0.8 (p 0.20 → 0.27)], [2.0 (p 0.037 → 0.14)], [#strong[1.6 (p 0.001 → 0.006)]], [1.1 (p 0.003 → 0.38)], [donors within study],
    [10], [Chemistry], [study (exc); library (ALL)], [1.1], [0.6], [3.7], [#strong[1.2 (p 0.001 → 0.001)]], [#strong[1.1 (p 0.001 → 0.001)]], [libraries within donor (ALL); excGSE263468: not separable from study],
    [11], [Age (numeric)], [donor], [1.2 (p 0.32 → 0.14)], [0.2 (p 0.21 → 0.20)], [4.3 (p 0.43 → 0.090)], [0.8 (p 0.21 → 0.035) †], [0.5 (p 0.32 → 0.39)], [donors within study],
    [12], [G2/M score], [cell], [4.4], [0.4], [--], [0.4], [0.3], [none: per nucleus],
    [13], [Age (median split)], [donor], [0.7 (p 0.20 → 0.15)], [0.2 (p 0.11 → 0.27)], [4.4 (p 0.13 → 0.20)], [0.7 (p 0.080 → 0.087)], [0.3 (p 0.68 → 0.25)], [donors within study],
    [14], [S score], [cell], [3.3], [0.2], [--], [0.7], [0.2], [none: per nucleus],
    [15], [Region (frontal/other)], [study (exc); library (ALL)], [0.3], [0.2], [2.7], [#strong[1.5 (p 0.001 → 0.001)]], [#strong[0.8 (p 0.001 → 0.001)]], [libraries within donor (ALL); excGSE263468: not separable from study],
    [16], [Doublet score], [cell], [1.4], [0.7], [1.1], [1.5], [0.8], [none: per nucleus],
    [17], [PMI (median split)], [donor], [2.7 (p 0.014 → 0.14)], [0.1 (p 0.053 → 0.12)], [1.7 (p 0.026 → 0.10)], [0.4 (p 0.009 → 0.025) †], [0.1 (p 0.031 → 0.015) †], [donors within study],
    [18], [Sort], [study (exc); library (ALL)], [0.3], [0.2], [2.3], [1.1 (p 1.00 → 1.00)], [1.1 (p 0.95 → 0.16)], [libraries within donor (ALL); excGSE263468: not separable from study],
    [19], [PMI (numeric)], [donor], [2.1 (p 0.11 → 0.12)], [0.1 (p 0.34 → 0.13)], [1.3 (p 0.11 → 0.13)], [0.5 (p 0.078 → 0.14)], [0.3 (p 0.20 → 0.11)], [donors within study],
    [20], [APOE ε4], [donor], [1.8 (p 0.11 → 0.13)], [0.1 (p 0.39 → 0.29)], [1.7 (p 0.14 → 0.24)], [0.5 (p 0.27 → 0.48)], [0.2 (p 0.79 → 0.82)], [donors within study],
    [21], [AD vs control], [donor], [1.3 (p 0.030 → 0.058)], [0.1 (p 0.10 → 0.21)], [1.1 (p 0.058 → 0.10)], [#strong[1.0 (p 0.004 → 0.007)]], [0.1 (p 0.40 → 0.68)], [donors within study],
    [22], [Sex], [donor], [0.7 (p 0.40 → 0.42)], [0.2 (p 0.78 → 0.81)], [1.5 (p 0.27 → 0.33)], [0.4 (p 0.18 → 0.11)], [0.1 (p 0.65 → 0.84)], [donors within study],
  )]
  , caption: [#strong[Table 3.1.] Covariates ranked by the share of within-class embedding variance they explain (%), with the p-values of the restricted permutation tests where one exists.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Columns: the five pooled objects (team, pool). Statistic: cell-type-adjusted principal component regression (scIB definition) on each team's graph representation, as % of the embedding's within-class variance; point estimates, cell-weighted. p: one-sided restricted permutation test of the variance the covariate explains inside study (donor-level covariates; within-study batch: libraries within study) or inside donor (chemistry, region and sort in ALL: libraries within donor); 999 permutations, so p = 0.001 is the smallest possible. 'p a → b': a under B1's version-1 null (superseded), b with the design held fixed (strata study × batch × chemistry × region × sort, donors permuted within study × batch; chemistry, region and sort each with the other two held fixed), from B1's `design_null_r2.tsv` (the independent review's rerun, adopted by B1 in its version 2); bold: b ≤ 0.05 and BH q \< 0.05 within object; †: b ≤ 0.05 but q ≥ 0.05. The review ran ClawBio with 199 permutations (smallest p 0.005). Rank: B1's, by the mean over objects; the independent review notes that it mostly orders nested quantities (library ⊇ donor ⊇ study), not strength. B1's and the design-fixed BH q within object, the observed and null values, and the mixing test are in the table file. A covariate constant within every study of a pool has no valid null and is not separable from study. Table file: `analyses/report/tables/tab3-1_structure-ranking.tsv`.

]
]
#strong[Neighbourhoods] (Figure 3.2). On each team's own neighbour graph, among neighbours of the same class, B1 computes two statistics with the design held fixed (its step 08): the mixing ratio (share of neighbours with a different value, relative to chance) and the same-value enrichment (share with the same value, relative to chance). They are two normalisations of one quantity. #strong[The primary neighbour result is now their valid combination, twice the smaller of the two p-values] (B1 version 3, `p_combined`); version 2's stricter rule, requiring both statistics, is reported beside it. Variance remains the primary test overall. To compare covariates, enrichment is used, because the mixing ratio compresses covariates with many values: same-donor neighbours are 3.8 to 13.4 times their chance rate and same-study neighbours 1.4 to 2.2 times, which puts donor first, as the variance does. Of 30 donor-level tests, 12 exceed the null by the combined test and six pass both statistics; in every disagreement it is the mixing ratio alone that exceeds its null. By covariate: #emph[AD against control] in ALL custom p = 0.002 and excGSE263468 custom p = 0.006, not in excGSE263468 fable5.1 p = 0.13, excGSE263468 ClawBio p = 0.072 and ALL fable5.1 p = 0.072 (in ClawBio both statistics are below 0.05 separately, but not their combination); #emph[condition] in ALL custom p = 0.002, ALL fable5.1 p = 0.006 and excGSE263468 custom p = 0.002; #emph[the age split] in ALL custom p = 0.032 and excGSE263468 custom p = 0.032, collinear with AD in GSE263468; #emph[the PMI split] in ALL fable5.1 p = 0.006 and excGSE263468 custom p = 0.016; #emph[APOE ε4] in excGSE263468 ClawBio p = 0.012 and excGSE263468 custom p = 0.014, confounded with disease (no control carries ε4 in GSE243292 (0 of 2 controls) and GSE327289 (0 of 7 controls)); #emph[sex] in ALL custom only (p = 0.004; mixing p = 0.002, enrichment p = 0.14, variance p = 0.11): a local neighbourhood signal, not a variance axis. chrY genes are among every team's highly variable genes (B1 `hvg_sex_genes.tsv`), a plausible source. For the sort in ALL, same-class nuclei of a donor's NeuN+ and all-nuclei libraries mix at 0.84 to 0.95 of chance, no less than the null: about as mixed as chance, and less segregated than region or chemistry.

#figure(image("../figures/fig3-2_structure-mixing.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.2.] Neighbourhoods on each team's own nearest-neighbour graph, keeping only neighbours of the same broad class. (a) Over all edges of the pool: the share of a nucleus's same-class neighbours that carry the same value, divided by the share expected by chance (B1 version 2; unlike the mixing ratio, comparable across covariates with different numbers of values). (b) On edges inside one study (or one donor, for chemistry, region and sort in ALL): the mixing ratio (share of same-class neighbours with a different value over the share expected by chance; 1: as by chance) against the mean of B1's design-fixed null (999 permutations; tick: null mean). Ringed: B1's combined neighbour test (version 3: twice the smaller of the mixing and same-value enrichment p-values) at p ≤ 0.05; dashed grey: one statistic alone below 0.05, not their combination. Whether both statistics pass (version 2's rule) is in the table file and the text. Open markers: excGSE263468; filled: ALL. Donors per object: custom, excGSE263468 138, fable5.1, excGSE263468 138, ClawBio, excGSE263468 78, custom, ALL 184, fable5.1, ALL 184. Point estimates; no interval (B1 gives the null mean, p and q). Source: B1 `neighbour_enrichment_all_edges.tsv`, `design_null_neighbours.tsv`.
  ]
)
<fig-structure-mixing>

== Clusters that one metadata value defines
<clusters-that-one-metadata-value-defines>
B1 calls a cluster (the team's resolution-1 Leiden clusters, 34 to 39 per object) #emph[defined] by a value when that value makes up at least 90% of its nuclei, the share expected from the cluster's own cell classes is below 75%, and the value is recorded for at least half its nuclei; or when one donor holds 90% of it, or two donors do. Each cluster gets one explanation, following the nesting donor, study, design, donor-level covariate. #strong[The thresholds were tuned on these data]: B1 tightened the rule twice after seeing the results, once adding a 'parent-group' exception for some classes (7 of the defined clusters pass only through it). The rule has no minimum size (3 defined clusters hold fewer than 100 nuclei). Figure 3.3 shows every cluster of every object; Table 3.2 lists the 48 defined ones as B1 now classifies them.

#strong[What chance gives.] With sex, condition and APOE values permuted across donors within study (the review's `B1_checks/cluster_rule_null.tsv`), the rule before nesting fires about as often as on the real values (observed 0 to 10 clusters per object and covariate, chance means 0.0 to 7.6), every hit inherited from a donor- or study-specific cluster. After nesting, chance gives 0.0 to 0.4 defined clusters per object and covariate (at most a 38% chance of at least one, excGSE263468 ClawBio sex). So 'no cluster is defined by AD, sex or APOE' is the chance result: the rule detects only near-exclusive states, and weaker associations are tested at donor level (below). B1 agrees (its §8).

#strong[What the table shows (measured, as B1 now classifies the clusters).] 48 clusters across the five objects (excGSE263468 custom 13, excGSE263468 fable5.1 8, excGSE263468 ClawBio 7, ALL custom 12, ALL fable5.1 8): 23 one donor (or two), 16 one study, 6 design variable, 1 two-donor QC artefact, 1 study × condition (just under the threshold), 1 region inside GSE263468 donors. No cluster is defined by AD against control, by the four-level condition, by sex, by APOE ε4, by age or by PMI. excGSE263468 custom cluster 4 (Doublet/ambient, 13,861 nuclei), which version 1's table listed as defined by the PMI median split, is #strong[a two-donor quality-control artefact]: 60% of it is GSE284141, the one study of the pool with PMI, and two short-PMI donors, D03 and D06, supply 82% of those nuclei; it passed the rule only through the parent-group exception (its own class make-up predicts 94% against 94.5% observed). It is a study and donor effect, not a PMI one, and Table 3.2 shows it as B1's `classification_final` column does (the `defined_by` column keeps version 1's label as a record). Within study, six of the study-defined clusters (excGSE263468 custom 24, excGSE263468 custom 34, excGSE263468 fable5.1 33, ALL custom 30, ALL custom 37 and ALL fable5.1 22) hold only GSE303823's non-AD dementia donors.

#strong[B1's readings (interpretation, not measurement).] These are B1's inference from the composition, the QC medians and the teams' labels, not results of a test.

- #emph[One donor (or two):] artefact or that donor's own state, not a property of any group. Each is mostly one team's own (best match in another team: Jaccard 0.00 to 0.18); the exceptions are excGSE263468 ClawBio 27 and excGSE263468 ClawBio 28, which lie inside custom's GFAP-high astrocyte cluster (Jaccard 0.18).
- #emph[Ependymal nuclei of one GSE303823 donor] (excGSE263468 custom 33, excGSE263468 fable5.1 35, ALL custom 12 and ALL fable5.1 20; the top donor holds 81 to 82%; Jaccard 0.89 to 0.97 across teams): dissection that included ventricle lining. The donor rule has no expectation check, and the class itself is mostly this donor.
- #emph[GSE303823's DLB/PDD neurons:] not separable from study and condition; likely artefact. They drive the condition result above. Not AD-related; a filter on non-AD dementia removes them.
- #emph[GSE287652's entorhinal excitatory neurons, GSE327289's sorted vascular and immune nuclei:] not separable from study; plausibly regional biology or enrichment by the sort.
- #emph[Region inside GSE263468 (ALL custom's visual-cortex L2/3 IT neurons) and frontal L4 IT neurons:] biology likely (areal identity), the first separable from study; the expectation is set at broad-class level, so the excess over what subtype abundance by area predicts is modest.
- #emph[Chemistry splits (ClawBio's oligodendrocytes by 10x v3 against v2):] technical most likely.
- #emph[Quality-control classes] (custom's doublet clusters, including the former 'PMI-defined' one): artefact.

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (7.32%, 14.63%, 4.27%, 18.29%, 3.66%, 9.15%, 14.63%, 28.05%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Object], [Cluster (team label)], [Nuclei], [Defined by (share; expected)], [Donors for 90%], [Top study (share)], [Best match in other teams (Jaccard)], [B1's reading (inferred, not measured)],),
    table.hline(),
    [custom, excGSE263468], [28 (Oligodendrocyte)], [1,230], [donor = GSE287652\_AD4 (97%; 1%)], [1], [GSE287652 (97%)], [fable5.1 22: J 0.02; ClawBio 2: J 0.03], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [29 (Oligodendrocyte)], [2,215], [donor = GSE284141\_D09 (98%; 3%)], [1], [GSE284141 (99%)], [fable5.1 24: J 0.02; ClawBio 1: J 0.06], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [30 (Excitatory neuron)], [727], [donor = GSE284141\_D04 (99%; 2%)], [1], [GSE284141 (99%)], [fable5.1 6: J 0.02; ClawBio 5: J 0.02], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [31 (Doublet/ambient)], [195], [donor = GSE303823\_DLB\_7 (50%; 1%)], [2], [GSE303823 (99%)], [fable5.1 23: J 0.00], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [33 (Ependymal)], [1,164], [donor = GSE303823\_DLB\_6 (82%; 1%)], [2], [GSE303823 (95%)], [fable5.1 35: J 0.97; ClawBio 3: J 0.00], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [35 (Astrocyte)], [303], [donor = GSE303823\_DLB\_8 (99%; 1%)], [1], [GSE303823 (99%)], [fable5.1 10: J 0.01; ClawBio 3: J 0.00], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [36 (Microglia/PVM)], [167], [donor = GSE303823\_DLB\_8 (99%; 1%)], [1], [GSE303823 (99%)], [fable5.1 18: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [37 (Excitatory neuron)], [1,094], [donor = GSE284141\_D12 (100%; 3%)], [1], [GSE284141 (100%)], [fable5.1 6: J 0.02; ClawBio 6: J 0.03], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, excGSE263468], [3 (Excitatory neuron)], [217], [donor = GSE303823\_PDD\_5 (99%; 0%)], [1], [GSE303823 (100%)], [custom 10: J 0.02], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, excGSE263468], [14 (Astrocyte)], [204], [donor = GSE284141\_D03 (97%; 3%)], [1], [GSE284141 (98%)], [custom 8: J 0.01; ClawBio 3: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, excGSE263468], [35 (Ependymal)], [1,175], [donor = GSE303823\_DLB\_6 (81%; 1%)], [2], [GSE303823 (96%)], [custom 33: J 0.97; ClawBio 3: J 0.00], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, excGSE263468], [36 (Excitatory neuron) \<100], [96], [donor = GSE303823\_PDD\_5 (81%; 0%)], [2], [GSE303823 (100%)], [custom 11: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, excGSE263468], [37 (Astrocyte)], [702], [donor = GSE303823\_DLB\_6 (97%; 2%)], [1], [GSE303823 (100%)], [custom 8: J 0.04], [one or two donors: artefact or the donor's own state; no group meaning],
    [ClawBio, excGSE263468], [28 (Astro)], [1,792], [donor = GSE243292\_D3 (92%; 5%)], [1], [GSE243292 (97%)], [custom 8: J 0.18; fable5.1 10: J 0.06], [B1: Astrocytes of GSE243292 D3. Has a counterpart: 96% inside custom's GFAP-high astrocyte cluster 8 (Jaccard 0.18)],
    [custom, ALL], [7 (Oligodendrocyte)], [130], [donor = GSE303823\_DLB\_2 (57%; 1%)], [2], [GSE303823 (99%)], [fable5.1 18: J 0.04], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, ALL], [12 (Ependymal-like)], [1,169], [donor = GSE303823\_DLB\_6 (81%; 1%)], [2], [GSE303823 (94%)], [fable5.1 20: J 0.89], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, ALL], [34 (L2/3 IT)], [3,104], [donor = GSE263468\_D137 (77%; 3%)], [2], [GSE263468 (78%)], [fable5.1 9: J 0.02], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, ALL], [35 (Pvalb)], [555], [donor = GSE263468\_D137 (100%; 4%)], [1], [GSE263468 (100%)], [fable5.1 25: J 0.02], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [14 (Neuron (unresolved)) \<100], [24], [donor = GSE303823\_DLB\_2 (92%; 0%)], [1], [GSE303823 (100%)], [custom 30: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [20 (Ependymal cell)], [1,111], [donor = GSE303823\_DLB\_6 (82%; 1%)], [2], [GSE303823 (96%)], [custom 12: J 0.89], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [23 (Neuron (unresolved)) \<100], [26], [donor = GSE303823\_DLB\_7 (50%; 1%)], [2], [GSE303823 (100%)], [custom 30: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [35 (Astrocyte)], [679], [donor = GSE303823\_DLB\_6 (96%; 1%)], [1], [GSE303823 (96%)], [custom 1: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [ClawBio, excGSE263468], [27 (Astro)], [1,894], [donor = GSE284141\_D04 (52%; 3%)], [2], [GSE284141 (54%)], [custom 8: J 0.18; fable5.1 10: J 0.05], [B1: Astrocytes of GSE284141 D04 and one other donor. Has a counterpart: 99% inside custom's GFAP-high astrocyte cluster 8 (Jaccard 0.18)],
    [ClawBio, excGSE263468], [33 (PVM)], [229], [#strong[one study] (v1 table: region = other (96%; 30%)) ‡], [12], [GSE327289 (89%)], [custom 15: J 0.02; fable5.1 18: J 0.01], [B1: PVM, 89% GSE327289, the vascular-sorted temporal-cortex study; listed under region because study is just under 90%],
    [custom, excGSE263468], [24 (Inhibitory neuron)], [2,582], [study = GSE303823 (98%; 37%)], [5], [GSE303823 (98%)], [fable5.1 5: J 0.11; ClawBio 18: J 0.00], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (98%)],
    [custom, excGSE263468], [27 (Excitatory neuron)], [437], [study = GSE287652 (97%; 4%)], [3], [GSE287652 (97%)], [fable5.1 0: J 0.03; ClawBio 31: J 0.40], [one study: not separable from study],
    [custom, excGSE263468], [34 (Inhibitory neuron)], [8,803], [study = GSE303823 (100%; 37%)], [5], [GSE303823 (100%)], [fable5.1 5: J 0.73], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (100%)],
    [custom, excGSE263468], [38 (Doublet/ambient)], [149], [study = GSE327289 (100%; 9%)], [14], [GSE327289 (100%)], [fable5.1 18: J 0.00; ClawBio 8: J 0.01], [one study: not separable from study; inside the study only apoe4 = no\_e4 donors (94%); inside the study only age\_flag = ge\_median donors (91%)],
    [fable5.1, excGSE263468], [33 (Neuron (unresolved)) §], [561], [study = GSE303823 (98%; 26%)], [4], [GSE303823 (98%)], [custom 24: J 0.21; ClawBio 10: J 0.00], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (98%)],
    [ClawBio, excGSE263468], [31 (Exc)], [1,052], [study = GSE287652 (97%; 4%)], [6], [GSE287652 (97%)], [custom 27: J 0.40; fable5.1 0: J 0.03], [one study: not separable from study],
    [ClawBio, excGSE263468], [34 (Exc)], [198], [study = GSE287652 (100%; 4%)], [3], [GSE287652 (100%)], [custom 2: J 0.01; fable5.1 6: J 0.01], [one study: not separable from study],
    [custom, ALL], [3 (SMC)], [1,865], [study = GSE327289 (99%; 66%)], [38], [GSE327289 (99%)], [fable5.1 21: J 0.44], [one study: not separable from study],
    [custom, ALL], [18 (Microglia-PVM)], [154], [study = GSE327289 (100%; 26%)], [14], [GSE327289 (100%)], [fable5.1 31: J 0.03], [one study: not separable from study; inside the study only apoe4 = no\_e4 donors (93%)],
    [custom, ALL], [30 (Neuron, unresolved (study-specific)) §], [2,877], [study = GSE303823 (96%; 8%)], [5], [GSE303823 (97%)], [fable5.1 22: J 0.13], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (96%)],
    [custom, ALL], [36 (L2/3 IT)], [421], [study = GSE287652 (97%; 2%)], [3], [GSE287652 (97%)], [fable5.1 4: J 0.01], [one study: not separable from study],
    [custom, ALL], [37 (Neuron, unresolved (study-specific)) §], [8,803], [study = GSE303823 (100%; 8%)], [5], [GSE303823 (100%)], [fable5.1 9: J 0.07], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (100%)],
    [fable5.1, ALL], [21 (Unresolved)], [1,470], [study = GSE327289 (98%; 4%)], [50], [GSE327289 (98%)], [custom 3: J 0.44], [one study: not separable from study],
    [fable5.1, ALL], [22 (Neuron (unresolved)) §], [4,837], [study = GSE303823 (95%; 8%)], [6], [GSE303823 (95%)], [custom 37: J 0.38], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (95%)],
    [fable5.1, ALL], [31 (Perivascular macrophage)], [2,671], [study = GSE327289 (100%; 27%)], [27], [GSE327289 (100%)], [custom 17: J 0.10], [one study: not separable from study],
    [fable5.1, excGSE263468], [5 (Neuron (unresolved)) §], [11,569], [#strong[study × condition (just under the threshold)] (v1 table: chemistry = 10x\_v3 (99%; 69%)) ‡], [8], [GSE303823 (87%)], [custom 34: J 0.73; ClawBio 31: J 0.21], [B1: GSE303823 DLB/PDD neurons: 87% GSE303823, 86% non-AD dementia; the same population as EXC custom 34 (Jaccard 0.73). Listed by the table under chemistry because study is just under 90%],
    [custom, ALL], [22 (L2/3 IT)], [24,533], [#strong[region inside GSE263468 donors] (v1 table: study = GSE263468 (96%; 71%)) ‡], [20], [GSE263468 (96%)], [fable5.1 8: J 0.09], [B1: BA17 L2/3 IT neurons (21,600 of 24,533 from BA17), 20 donors; region varies inside GSE263468 donors. The expectation is broad-class level; subtype abundance differs by area, so the excess is modest],
    [fable5.1, excGSE263468], [8 (Excitatory neuron)], [1,301], [chemistry = 10x\_v3 (100%; 63%)], [6], [GSE287652 (50%)], [custom 2: J 0.04; ClawBio 5: J 0.04], [design variable across 2 studies: technical or regional],
    [ClawBio, excGSE263468], [0 (Oligo)], [35,720], [chemistry = 10x\_v3 (93%; 61%)], [22], [GSE284141 (70%)], [custom 13: J 0.18; fable5.1 20: J 0.25], [design variable across 3 studies: technical or regional],
    [ClawBio, excGSE263468], [2 (Oligo)], [30,865], [chemistry = 10x\_v3 (99%; 61%)], [21], [GSE303823 (48%)], [custom 16: J 0.19; fable5.1 24: J 0.24], [design variable across 3 studies: technical or regional],
    [fable5.1, ALL], [32 (Oligodendrocyte)], [1,113], [chemistry = 10x\_v3 (99%; 65%)], [4], [GSE287652 (49%)], [custom 6: J 0.01], [design variable across 2 studies: technical or regional],
    [custom, ALL], [28 (L4 IT)], [10,267], [region = frontal (92%; 73%)], [55], [GSE263468 (56%)], [fable5.1 4: J 0.26], [design variable across 4 studies: technical or regional],
    [custom, ALL], [5 (Doublet (astro-oligo)) §], [3,450], [sort = unsorted (100%; 67%)], [26], [GSE243292 (51%)], [fable5.1 19: J 0.00], [design variable across 2 studies: technical or regional],
    [custom, excGSE263468], [4 (Doublet/ambient) §], [13,861], [#strong[two-donor QC artefact] (v1 table: the PMI median split = lt\_median (94%; 54%)) ‡], [21], [GSE284141 (60%)], [fable5.1 5: J 0.08; ClawBio 11: J 0.04], [B1: Doublet/ambient, 60% GSE284141; 82% of those from two short-PMI donors (D03, D06). Not a PMI-defined cluster: it passed only through the parent-group exception (class make-up gives 0.94 against 0.945 observed)],
  )]
  , caption: [#strong[Table 3.2.] The clusters one metadata value defines, by B1's rule, as B1's version 2 classifies them, with the donors and studies behind them and B1's reading of each.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Rule (B1): at least 90% of the cluster's nuclei with a recorded value carry one value, the share expected from the cluster's own cell classes is below 75%, and the value is recorded for at least half its nuclei; or one donor holds 90%, or two donors do. The thresholds were tuned on these data (B1 version 2). Each cluster gets one explanation, following the nesting of the design: donor, then study, then design variables that vary between libraries, then donor-level covariates. 'Expected': the share predicted from the cluster's class make-up. ‡: B1 has reclassified the cluster since version 1; the `defined_by` column of `clusters_defined_by_metadata.tsv` keeps version 1's label as a record, and the `classification_final` column (version 3) the current one, which this table uses: custom, excGSE263468 cluster 4 (v1: donor-level covariate, the PMI median split; v2: two-donor QC artefact), fable5.1, excGSE263468 cluster 5 (v1: design, chemistry; v2: study × condition (just under the threshold)), ClawBio, excGSE263468 cluster 33 (v1: design, region; v2: one study) and custom, ALL cluster 22 (v1: study; v2: region inside GSE263468 donors). In particular, custom excGSE263468 cluster 4 is listed by version 1 as defined by the PMI median split; it is a doublet/ambient cluster, 60% GSE284141, most of that from two short-PMI donors, and passed the rule only through the parent-group exception added after the results were seen, so it is shown here as a two-donor quality-control artefact. §: passed only through that exception. \<100: fewer than 100 nuclei (the rule has no minimum size). Best match: the other team's cluster holding most of these nuclei, with the Jaccard index. Readings are B1's interpretation, not measurements. Table file: `analyses/report/tables/tab3-2_structure-defined.tsv`.

]
]
]
#page(flipped: true)[
#figure(image("../figures/fig3-3_structure-dominance.png", width: 100.0%),
  caption: [
    #strong[Figure 3.3.] Cluster-by-covariate composition. One row per resolution-1 Leiden cluster of each team's object (number and the team's label), one column per covariate; shade: the share of the cluster's nuclei, among those with a recorded value, that carry the covariate's most common value (a donor column near 1 means one donor makes the cluster; APOE, age and PMI are recorded for a few studies only, so their shares rest on those studies; white: no value recorded). n90: donors needed to make up 90% of the cluster. Orange: the 48 clusters B1's rule calls defined by one value, boxed on the covariate that defines them (at least 90% one value, a share expected from the cluster's own cell classes below 75%, the value recorded for at least half its nuclei; or one or two donors holding 90%), as B1's version 2 classifies them; dashed: reclassified in version 2 (custom excGSE263468 cluster 4, listed by version 1 as defined by the PMI split, is boxed on donor as a two-donor quality-control artefact). Counts of nuclei; no intervals. Source: B1 `cluster_composition_all.tsv`, `clusters_defined_by_metadata.tsv` (five pooled objects: custom, fable5.1 and ClawBio excGSE263468; custom and fable5.1 ALL).
  ]
)
<fig-structure-dominance>

]
== Where the three teams agree and disagree
<where-the-three-teams-agree-and-disagree>
#strong[They agree] on cell types (broad class agreement on shared nuclei 96.5 to 99.3%, Table 3.3), on the donor as the largest structure, on the sort not moving same-class nuclei, on sex and APOE explaining no variance beyond the null, on the artefact clusters (ependymal; GSE303823 DLB/PDD neurons where those donors are kept), and on the Lamp5 shift, seen in every object with the same sign, but in the same donors, so this is agreement between clusterings, not replication.

#strong[They disagree on how much donor and study remain]: donor explains custom 23.4%, fable5.1 4.0%, ClawBio 18.6% of the within-class variance in excGSE263468, study custom 4.1%, fable5.1 1.3%, ClawBio 8.3%. fable5.1 integrated by sample, custom by study-chemistry batch, ClawBio by library with scVI on the genes all six studies share. #strong[On whether disease structures the embedding]: on variance, AD against control only in ALL custom; in neighbourhoods in ALL custom and excGSE263468 custom. One picture: custom's lighter integration keeps a small AD signal, and fable5.1's and ClawBio's do not; fable5.1's ALL object shows the four-level condition and the PMI split in neighbourhoods. The embeddings alone cannot say which integration is right. #strong[On which clusters exist]: the resolution-1 clusterings agree only moderately (ARI 0.49 to 0.56, NMI 0.77 to 0.78 on shared nuclei); the donor-defined clusters are each team's own, ClawBio alone splits oligodendrocytes by chemistry, custom and fable5.1 alone split astrocytes in two.

#figure(
  align(center)[#table(
    columns: (17.14%, 31.43%, 14.29%, 11.43%, 11.43%, 14.29%),
    align: (auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Pair], [Shared nuclei], [ARI of clusters], [NMI of clusters], [Broad class agreement],),
    table.hline(),
    [excGSE263468], [custom vs fable5.1], [354,512], [0.53], [0.78], [96.5%],
    [excGSE263468], [custom vs ClawBio], [318,599], [0.49], [0.77], [99.3%],
    [excGSE263468], [fable5.1 vs ClawBio], [331,679], [0.49], [0.77], [99.3%],
    [ALL], [custom vs fable5.1], [764,186], [0.56], [0.77], [98.3%],
  )]
  , caption: [#strong[Table 3.3.] Agreement between the teams' clusterings and broad classes on the nuclei they share.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Nuclei matched across objects by study and barcode (the teams kept different nuclei after their own quality control). Clusters: each team's resolution-1 Leiden clusters (34 to 39 per object). Broad class: the teams' own labels mapped to common classes by B1. Point values on all shared nuclei; no interval. Table file: `analyses/report/tables/tab3-3_structure-teams.tsv`.

]
== Donor-level associations with AD
<donor-level-associations-with-ad>
No cluster is defined by AD, which is the question the rule asks. The weaker question, whether AD donors have a larger share of their nuclei of a class in a given cluster, B1 tests per donor, within study, with labels permuted within study (`cluster_donor_level_tests_all.tsv`). There are 349 such tests across the five objects, so any cluster singled out is post hoc.

#strong[ALL custom cluster 25, Lamp5 interneurons (16,566 nuclei): the strongest AD association, a credible post hoc candidate.] With the design held fixed (B1 step 09, `cluster_ad_design_check_ALL_custom.tsv`, 4,999 permutations), AD donors have +3.9 points more of their inhibitory neurons in it (p \< 0.001; version 1: +4.5 points, p = 0.003). The shift is positive in each of the five studies with both groups (+2.3 to +29.5 points), and leaving out any one study keeps p ≤ 0.006. The same population appears in the other objects with the same sign: ALL fable5.1 13 (+2.8 points, p = 0.032; Jaccard 0.83), excGSE263468 custom 22 (+7.8 points, p = 0.003), excGSE263468 fable5.1 26 (+5.2 points, p = 0.011; Jaccard 0.80) and excGSE263468 ClawBio 16 (+5.1 points, p = 0.038; Jaccard 0.97); but these are the same donors, so that is agreement between clusterings, not replication. #strong[How strong it is after selection] (B1 version 3, from the review's follow-up): it was picked as one of the two smallest AD p-values among 349 cluster tests, 171 of them AD against control (35 in ALL custom). A Bonferroni bound over ALL custom's 35 gives about 0.021, and over all 171 about 0.10, which is conservative because the objects re-cluster the same donors. It is #strong[weakest where most of the data are]: GSE263468, 65% of the cluster's nuclei, gives +2.3 points (p = 0.073); five of five studies positive is a sign-test p of 0.062, partly implied by selecting on the pooled sign. #strong[Shares sum to one:] in the same object, the shares of the other inhibitory types shift too (Vip −4.2 points, p = 0.071; Sst −3.1 points, p = 0.051; Pvalb +3.4 points, p = 0.073; version-1 scheme): Vip and Sst fall while Pvalb rises, so relative sparing of Lamp5 is at least as likely as a gain, given fewer GABAergic neurons in AD (section 5) and the well-replicated loss of Sst neurons. A credible candidate, not a finding. B3 (section 5) can test the inhibitory composition as a whole.

#strong[B3's re-estimate] (composition analysis, section 5; B3 report Addendum B, `lamp5_full.tsv`). At donor level in the unsorted ALL data, the within-GABAergic shift is +3.8 / +2.3 / +2.7 / +0.3 percentage points with custom clusters, custom MapMyCells, fable5.1 and ClawBio labels (41 AD, 32 control donors with custom's clusters; p = 0.010, about 0.33 once multiplied by the 35 AD tests of ALL custom it was selected from). Against references outside GABAergic neurons (glutamatergic neurons, all neurons, the six-class nuclei, a ten-part log-ratio basis), Lamp5 is flat (−0.42 to +0.06 log2 across labellings) while Sst falls (−0.78 to −0.27). #strong[B3's verdict: not a Lamp5 gain, and not a finding]\; the data favour relative sparing of Lamp5 as Sst and Vip lose ground, and the shift depends on the labelling. Two corrections to B1's numbers above: the GSE263468 share of the cluster's nuclei counts its NeuN+ sorted libraries, and in the unsorted data GSE263468 holds 28% of the Lamp5 nuclei; and B3 could not reproduce B1's GSE263468-only estimate, finding +1.0 points (p = 0.61; 17 AD, 11 controls) in the unsorted data. Section 5 gives the full re-estimate (Table 5.6).

#strong[ALL custom cluster 4, low-quality/mixed nuclei], had the other version-1 association at q \< 0.05. With the design held fixed it disappears (−0.6 points, p = 0.85), and its sign differs between studies (GSE243292 +26.0 points, p = 0.087; GSE263468 −7.7 points, p = 0.016; GSE284141 +21.8 points, p = 0.013). B1 reads it as library quality, not AD.

#strong[The astrocyte GFAP-high shift: a weak, unreplicated candidate.] In excGSE263468, custom and fable5.1 each split astrocytes into a protoplasmic and a GFAP-high cluster (Jaccard 0.42 between the GFAP-high ones), and AD donors have more of their astrocytes in the GFAP-high one: custom +23 points (p = 0.022, q = 0.19), fable5.1 +13 points (p = 0.003, q = 0.046). B1 and the review agree on why it is weak:

- the two teams' tests use the same donors (per-donor GFAP-high shares correlate at r = 0.55, 56 donors), so their agreement is not replication;
- custom's version loses p \< 0.05 without GSE138852 (p = 0.11), GSE284141 (p = 0.12) and GSE303823 (p = 0.098) (fable5.1's stays at p ≤ 0.017), and its GFAP-high cluster absorbs three AD donors whole (at least 98% of their astrocytes);
- both versions partly track the donor's oligodendrocyte share, a dissection proxy: adjusted for it, custom +15.6 points (p = 0.081); fable5.1 +10.7 points (p = 0.006);
- in GSE263468's 28 independent donors the shift is −5.4 points (p = 0.53; the review's exploratory test at a finer resolution, reported in its text only);
- ClawBio keeps one large astrocyte cluster and three small ones, none with an AD shift (p ≥ 0.13); neither ALL clustering splits astrocytes.

No cluster shows a sex association below q = 0.15.

== The teams' embeddings, as pictures
<the-teams-embeddings-as-pictures>
Figure 3.4 shows the three teams' UMAPs of the excGSE263468 pool coloured by donor, study, condition and sex. It is there to orient the reader. Distances and apparent separations in a UMAP are not measurements, and nothing in this section is concluded from it.

#figure(image("../figures/fig3-4_structure-umap.png", width: 100.0%),
  caption: [
    #strong[Figure 3.4.] The three teams' UMAPs of the excGSE263468 pool, side by side, coloured by donor, study, condition and sex (60,000 random nuclei per object, as B1 sampled them; donors per object in the column titles). A picture only: distances and cluster sizes in a UMAP are not measurements, and no conclusion of this section rests on these panels; the measurements are in the ranking and mixing figures. ClawBio's object has no Non-AD dementia nuclei (those donors were removed). The ALL layouts are in B1's `figures/fig3_layout_<object>.png`. No interval. Source: B1 `results/sort_audit/analyses/metadata_structure/results/<object>/layout_subsample.parquet` on NEMO, copied read-only to `analyses/report/inputs/b1_layouts/` (custom, fable5.1 and ClawBio excGSE263468 objects).
  ]
)
<fig-structure-umap>

== What was not covered, and what to keep in mind
<what-was-not-covered-and-what-to-keep-in-mind>
- #strong[Not covered.] The ClawBio ALL object (absent when B1 ran). A donor-weighted variance test (the statistic is cell-weighted, so donors with many nuclei count more). kBET, silhouette by covariate and gene-level variance partitioning (reasons in B1's `methods.md`). No re-embedding or re-clustering: that is section 4.
- #strong[Cross-check.] ClawBio PR \#542's scIB re-implementation (cell-type-adjusted iLISI on 30,000 nuclei per object; B1 `pr542_cross_check.tsv`) puts donor among the least-mixed covariates (scaled CiLISI 0.06 to 0.10); it used version 1's scheme and is descriptive.
- #strong[The classes come from the teams' labels], made from the same clusters. Adjusting for them removes composition, and also any covariate effect large enough to have changed a cluster's label.
- #strong[Thin and collinear covariates.] In excGSE263468, PMI is recorded for one study (GSE284141), age for two studies (GSE284141; GSE327289) and APOE for two studies (GSE243292; GSE327289, 23 of 71 donors): tests of these speak for those studies only. In GSE263468 age is collinear with AD; in GSE243292 and GSE327289 APOE ε4 is (no control carrier). In GSE327289 every AD donor and every non-AD dementia donor sit in different sequencing batches, so AD against control should be made within the AD Progression batch or with batch in the model (B1 `donor_flags.tsv`, column `batch`).
- #strong[Multiplicity.] Each object has 9 to 13 covariates with a permutation null; BH q within object is in the table file of Table 3.1. The cluster thresholds and the Lamp5 result are provisional (B1 §7).

#strong[Checked against B1's tables.] Every number above is computed from B1's tables (and, where marked, the review's). The discrepancies this section found between B1's version-1 report and its tables (the PMI-defined cluster, the claim that neighbour mixing agrees with the ranking, the one-donor clusters without counterparts, ClawBio's single astrocyte cluster, two omitted AD associations) are all corrected in version 2. The numbers of B1's current version used here agree with its tables. Custom excGSE263468 cluster 4 keeps its version-1 label (PMI-defined) in the `defined_by` column of `clusters_defined_by_metadata.tsv` as a record; B1's `classification_final` column marks it as a two-donor quality-control artefact, and Table 3.2 uses that column.

#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[Independent statistical review of B1] (`analyses/review/B1_structure_review.md`, checks in `analyses/review/B1_checks/`). Verdict on version 1: #emph[Sound with corrections, two of them major.] Every R² and permutation p in B1's version-1 tables reproduced exactly. Its corrections (a null that holds the design fixed; the neighbour statistics; the astrocyte shift as a candidate; chemistry and region at about half the size; the cluster rule's chance calibration and tuning; the PMI cluster as a quality-control artefact; metadata facts other sections rely on: GSE243292's XIST is measured, GSE327289's AD against control is confounded with batch, and the condition field differs between objects, so `donor_flags.tsv` should be used) were applied in B1's version 2.

#strong[Follow-up on version 2] (the review's addendum): #emph[Sound, with two corrections still to make.] The two corrections were that the 'both neighbour statistics' rule, chosen after the disagreement was seen, should give way to a valid combination of the two (twice the smaller p), and that the Lamp5 candidate should carry its strength after selection and the composition reading (relative sparing as likely as a gain). The reviewer also corrected its own count of GSE327289's controls (7, all in the AD Progression batch, 5 also in Tauopathy). #strong[B1's version 3 makes both corrections], and this section follows it.

#strong[B1's reply] (its §8): B1 accepts the review's findings and, after version 3, reports no remaining disagreement. Of its version-2 reply, one point stands and the review accepted it: PMI is not part of one inseparable GSE263468 axis with AD and age, because 7 of 18 AD donors and 8 of 17 controls of GSE263468 are at or above the PMI median, unlike age. Its other points: GSE243292's barcodes prove a v2-generation 10x kit and the GEO record describes 3′ libraries, so 3′ v2 remains the most likely reading; and the cluster rule answers the brief's question about near-exclusive states, while the donor-level tests answer the weaker one. Its version-2 positions on sex ('unresolved') and on requiring both neighbour statistics are superseded by version 3.

]
= 4. Do the cell populations hold? (B4)
<do-the-cell-populations-hold-b4>
#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[Interim.] This section is built from B4's interim report (about 14:40 UTC on 2026-11-13) and the tables behind it. #strong[Final:] fable5.1, excGSE263468: the 2 testable halves (100 matched random subsets each); fable5.1, excGSE263468: the ceiling at 50,000 nuclei (its other seeds of the full data are pending). #strong[Interim:] custom, excGSE263468: the 8 testable halves, with 51--61 of 100 matched random subsets per half so far (the rest expected about 15:40 UTC). #strong[Pending:] custom, excGSE263468: the measures of the 12 halves not separable from study (chemistry, region, sort and study; their verdict is fixed by design), expected after the matched random subsets; the ALL pool (custom team's object; 50 matched random subsets per half, decided before any ALL subset ran), expected about 17:30 UTC; custom, excGSE263468: the seed-to-seed ceiling (other seeds of the full data, and all donors at 50,000 nuclei), expected about 15:00 UTC. A verdict marked interim rests on fewer random subsets than planned and can still move.

]
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Independent review of B4 (2026-11-13, 14:40--15:05 UTC): Sound with corrections.] The design, the code and every verdict of no detectable change stand. Carried into this section until B4's corrected tables arrive: the one interim "changes" (age \< 72 y) is not a result, and is shown as the review reads it (§); "no detectable change" covers the overall partition and neighbourhoods, not single populations; the random subsets match donors, not nuclei; the version with Harmony stays the primary; the per-cluster screen is at chance with Harmony but not without integration; and in ALL the library-level flags will change by construction. The review and its checks: `analyses/review/B4_clustering_review.md` and `B4_checks/`.

]
The most basic finding of the pooled data is its cell populations: the clusters that an embedding and clustering find. B4 asked whether they come back when the data are cut by a flag. It ran one fixed protocol, the team's own (variable genes, normalisation, PCA, Harmony, a nearest-neighbour graph, Leiden at the team's resolution; fixed before any result), on every nucleus of an object, which gives the #emph[reference] clusters; then on each half of each flag; and compared each half with the reference restricted to the same nuclei. A smaller dataset clusters differently whatever the flag, so each half is judged against random subsets with the same number of donors (libraries, for chemistry, region and sort) from each study and condition, 100 per half (50 in the ALL pool), every run on at most 50,000 nuclei. A flag changes the structure only if its half does worse than these subsets: p ≤ 0.025 for the agreement of the whole partition (adjusted mutual information, AMI) or for the share of each nucleus's neighbours that it keeps (kNN preservation). Otherwise there is no detectable change in the overall partition or neighbourhoods. The version with Harmony, the team's own, is the primary, fixed in advance; the same protocol without integration is shown beside it. Objects: the custom team's excGSE263468 object and the fable5.1 team's excGSE263468 object (sex only, with that team's own protocol).

#strong[The answer so far.] In the custom team's excGSE263468 object, 8 of 8 testable halves (sex, APOE4, age and PMI) show no detectable change in the overall partition or neighbourhoods (counting Age: \< 72 y as the independent review reads it, §), and the structure changes in no half. Across 8 halves, about 0.4 "changes" are expected by chance (the rule allows up to 5% per half, with no correction across halves). Chemistry, region and sort take whole studies in this pool, so they cannot be separated from study, nor can leaving out a study; their verdict is fixed by design and their measures are still running. On the fable5.1 team's own object, with that team's own protocol, the female and male halves show no detectable change: the same verdicts as on the custom team's object.

The ALL pool is pending (B4 runs it with 50 matched random subsets per half, decided before any ALL subset ran; expected about 17:30 UTC). When it arrives, the chemistry, region and sort halves split GSE263468's libraries, which differ in cell content (NeuN+ libraries hold neurons only, regions differ in neuron subtypes, chemistries in depth), while random draws of libraries within study and condition mix those types, so these halves are expected to change by construction; the sorted half also holds all of GSE327289. They are shown as pending until B4 compares them with draws stratified by library type (independent review, S1).

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (7.18%, 10.26%, 10.26%, 6.67%, 5.64%, 8.72%, 8.72%, 6.67%, 9.23%, 10.26%, 12.31%, 4.1%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Object], [Half], [Units], [Nuclei (run)], [Random subsets], [AMI (pct; p)], [kNN preservation (pct; p)], [Mean best Jaccard (pct)], [Verdict, Harmony (primary)], [Without integration], [Review's recount (subsets: verdict)], [Studies split / whole],),
    table.hline(),
    [custom, excGSE263468], [Sex: female], [60 donors (21 AD, 12 control, 27 other)], [138,754 (50,000)], [60 of 100 matched], [0.838 (60th; p 0.61)], [0.499 (8th; p 0.098)], [0.675 (28th)], [no detectable change (interim)], [no detectable change (AMI 37th, kNN 5th)], [99: no detectable change (AMI p 0.61; kNN p 0.10)], [5 / 0],
    [custom, excGSE263468], [Sex: male], [78 donors (22 AD, 18 control, 38 other)], [263,013 (50,000)], [51 of 100 matched], [0.839 (45th; p 0.46)], [0.562 (49th; p 0.50)], [0.666 (29th)], [no detectable change (interim)], [no detectable change (AMI 41st, kNN 45th)], [85: no detectable change (AMI p 0.47; kNN p 0.49)], [5 / 1],
    [custom, excGSE263468], [APOE4: ε4 carrier], [17 donors (13 AD, 0 control, 4 other)], [72,397 (50,000)], [60 of 100 matched], [0.820 (83rd; p 0.84)], [0.287 (10th; p 0.11)], [0.679 (67th)], [no detectable change (interim)], [no detectable change (AMI 13th, kNN 13th)], [99: no detectable change (AMI p 0.87; kNN p 0.14)], [2 / 0],
    [custom, excGSE263468], [APOE4: no ε4], [21 donors (11 AD, 9 control, 1 other)], [66,759 (50,000)], [52 of 100 matched], [0.803 (96th; p 0.96)], [0.258 (92nd; p 0.92)], [0.587 (54th)], [no detectable change (interim)], [no detectable change (AMI 14th, kNN 86th)], [85: no detectable change (AMI p 0.97; kNN p 0.87)], [2 / 0],
    [custom, excGSE263468], [Age: ≥ 72 y], [44 donors (14 AD, 6 control, 24 other)], [26,278 (26,278)], [61 of 100 matched], [0.688 (80th; p 0.81)], [0.181 (1.6th; p 0.032)], [0.395 (59th)], [no detectable change (interim)], [no detectable change (AMI 56th, kNN 1.6th)], [99: no detectable change (AMI p 0.84; kNN p 0.030)], [1 / 0],
    [custom, excGSE263468], [Age: \< 72 y §], [43 donors (14 AD, 5 control, 24 other)], [136,609 (50,000)], [52 of 100 matched], [0.804 (0th; p 0.019)], [0.352 (27th; p 0.28)], [0.670 (15th)], [no detectable change § (B4 interim: changes)], [no detectable change (AMI 1.9th, kNN 33rd)], [85: no detectable change (AMI p 0.035; kNN p 0.27)], [1 / 1],
    [custom, excGSE263468], [PMI: ≥ 26.5 h], [8 donors (7 AD, 1 control)], [57,927 (50,000)], [60 of 100 matched], [0.822 (98th; p 0.98)], [0.236 (8th; p 0.098)], [0.650 (97th)], [no detectable change (interim)], [no detectable change (AMI 42nd, kNN 7th)], [98: no detectable change (AMI p 0.97; kNN p 0.071)], [1 / 0],
    [custom, excGSE263468], [PMI: \< 26.5 h], [8 donors (5 AD, 3 control)], [68,025 (50,000)], [52 of 100 matched], [0.757 (12th; p 0.13)], [0.269 (65th; p 0.66)], [0.542 (17th)], [no detectable change (interim)], [no detectable change (AMI 36th, kNN 64th)], [85: no detectable change (AMI p 0.12; kNN p 0.64)], [1 / 0],
    [custom, excGSE263468], [Chemistry: 10x v3 / other], [122 / 21 libraries], [268,742 / 133,025], [pending], [pending], [pending], [pending], [not separable from study (by design)], [--], [--], [0 / 4],
    [custom, excGSE263468], [Region: frontal / other], [51 / 92 libraries], [331,473 / 70,294], [pending], [pending], [pending], [pending], [not separable from study (by design)], [--], [--], [0 / 3],
    [custom, excGSE263468], [Sort: sorted / unsorted], [76 / 67 libraries], [36,935 / 364,832], [pending], [pending], [pending], [pending], [not separable from study (by design)], [--], [--], [0 / 1],
    [custom, excGSE263468], [each study left out (6)], [132 / 123 / 122 / 128 / 118 / 67 donors], [390,435 / 280,074 / 275,815 / 379,740 / 317,939 / 364,832], [pending], [pending], [pending], [pending], [not separable from study (by design)], [--], [--], [0 / 5],
    [fable5.1, excGSE263468], [Sex: female], [60 donors (21 AD, 12 control, 27 other)], [142,594 (50,000)], [100 matched], [0.829 (18th; p 0.19)], [0.356 (70th; p 0.70)], [0.662 (27th)], [no detectable change], [no detectable change (AMI 51st, kNN 28th)], [--], [5 / 0],
    [fable5.1, excGSE263468], [Sex: male], [78 donors (22 AD, 18 control, 38 other)], [253,781 (50,000)], [100 matched], [0.852 (89th; p 0.89)], [0.334 (62nd; p 0.62)], [0.760 (69th)], [no detectable change], [no detectable change (AMI 81st, kNN 84th)], [--], [5 / 1],
  )]
  , caption: [#strong[Table 4.1.] Clustering: each flag half against matched random subsets, by pooled object, interim.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Interim: verdicts marked interim rest on fewer random subsets than planned. §: verdict from the independent review, until B4's corrected tables give it: the half's label flipped with the number of random subsets, and reruns of the half with new seeds spread widely (see text). Review's recount: the independent review's recomputation of the same rule from B4's runs at a later snapshot (14:58 UTC), with more random subsets per half; the number before the colon. A verdict at the margin can flip as subsets arrive. Each half is run through one fixed protocol (the team's own: highly variable genes, PCA, Harmony, k-nearest-neighbour graph, Leiden) and compared with the same protocol on all the object's nuclei (the reference, seed 0), restricted to the half's nuclei. AMI: adjusted mutual information between the half's clusters and the reference clusters. kNN preservation: the share of each nucleus's nearest neighbours in the reference embedding that stay its neighbours in the half's own embedding. Mean best Jaccard: the mean, over reference clusters with at least 30 nuclei in the half, of the best Jaccard index with any of the half's clusters (descriptive). Brackets: the half's percentile among its random subsets (low: the half does worse than most) and the one-sided p, (1 + subsets at or below the half) / (subsets + 1). Random subsets draw the same number of donors (libraries for chemistry, region and sort) from each study and condition; they do not match the number of nuclei per donor or the cell-type mix. 'x of y': x run so far of the y planned. Verdict (B4's rule, fixed before any result; the version with Harmony is the primary): changes if p ≤ 0.025 for AMI or for kNN preservation. 'No detectable change' means no detectable change in the overall partition or neighbourhoods; it cannot see one population merging, and AMI's spread among random subsets is mostly seed noise, so kNN preservation is the more informative of the two (independent review). Not separable from study: the flag splits no study, and each study left out. Without integration: the same rule without Harmony, shown beside the primary. Studies split / whole: how many of the half's studies the flag divides and how many it takes whole; where some are whole, the test speaks for the divided ones only. Units: AD and control from B1's condition; 'other': intermediate pathology and non-AD dementia. Age and PMI halves are split at B1's medians in the pool. Table file: `analyses/report/tables/tab4-1_clustering-headline.tsv`.

]
]
]
#strong[Sex: no detectable change, in either team's object.] The female and male halves show no detectable change in the custom team's object or in fable5.1's, each with its own protocol, with and without integration. On AMI and mean best Jaccard they sit between the 12th and 89th percentiles of their matched random subsets. The lowest value is the female half's neighbourhood preservation in the custom object (8th percentile, p 0.098 with Harmony; 5th percentile, p 0.066 without), above the cut-off; in the fable5.1 object the same half and measure sit at the 70th and 28th percentiles. The fable5.1 result is the clean one. In the custom object the female half keeps neighbourhoods consistently a little worse than its subsets: over 7 runs (the original and the review's reruns with new seeds) its neighbourhood preservation is between the 1st and 9th percentiles with Harmony and the 2nd and 7th without, every run below the subsets' median, always above the cut-off. Part of it is that a few donors with large libraries dominate the half's nuclei (review, finding 7). "No detectable change" stands.

#strong[Age: \< 72 y (custom, excGSE263468): no detectable change, with a small AMI shortfall with Harmony, cause not identified (§, from the independent review).] In B4's interim table it changes on AMI with Harmony (0th percentile, p 0.019, 52 subsets) and holds without integration (1.9th percentile, p 0.038). With 85 subsets, at the review's snapshot, the labels had swapped: with Harmony it holds (p 0.035), without integration it changes (p 0.023). The 95% intervals for the half's tail probability, \[0.003, 0.082\] with Harmony and \[0.000, 0.064\] without, straddle the 0.025 cut-off; the label depends on how many subsets have run. Rerun 6 times with new seeds (same protocol and code), the half's AMI with Harmony falls between the 2nd and 46th percentiles of its subsets (median 12th); all 7 runs are below the subsets' median, so the half sits a little low, well short of the cut-off. The comparison is narrow: 92% of the half's nuclei come from GSE284141, identical in the half and in every subset, so only GSE327289 varies. The tauopathy-subtype explanation in B4's interim report is not supported: the enrichment of corticobasal degeneration and Pick's disease among the younger donors is weak, and it does not predict AMI among the matched subsets (review, finding 1).

#strong[What "no detectable change" covers.] AMI's spread among a half's random subsets is mostly the seed noise of a single run, and AMI cannot see one population merging into another: in the female half, merging the Sst interneurons into a neighbouring cluster moves AMI by 0.4 of the subsets' standard deviations, and no single merge moves it by more than 1.7 (independent review, finding 2). kNN preservation varies little from seed to seed and is the more informative of the two measures. A verdict of no detectable change therefore means no detectable change in the overall partition or neighbourhoods; whether any single population is lost rests on the per-cluster screen below.

#strong[What the random subsets match.] They hold the number of donors per study and condition, not the number of nuclei each donor brings, nor the cell-type mix that follows, and halves often sit at the extremes of their subsets on these (independent review, finding 3). A verdict at the margin can turn on them. Age: ≥ 72 y (custom, excGSE263468) is borderline on neighbourhood preservation in both versions (1.6th percentile, p 0.032 with Harmony; 1.6th percentile, p 0.032 without, interim). The review shows this is a matter of cell number, not of the flag: the half is under the 50,000 cap, so it runs on all its nuclei, and 95 of its 99 subsets ran on fewer; neighbourhood preservation falls with cell number, and among the 12 subsets with at least 26,000 nuclei the half sits at the 17th percentile. Some flags are recorded in one or two studies only, so their halves are small subsets of those studies: APOE4 in GSE243292 and GSE327289 only (17 and 21 donors); age in GSE284141 and GSE327289 only (44 and 43 donors); PMI in GSE284141 only (8 and 8 donors). Size moves the measures far more than any flag does: AMI ranges over 0.69 to 0.84 across the halves, because they differ in which studies and how many donors they hold, while the random subsets of one half spread by about ±0.02 (half the range from their 5th to 95th percentile, median over halves). That is why every half is read against its own subsets.

#figure(image("../figures/fig4-1_clustering-calibration.svg", width: 100.0%),
  caption: [
    #strong[Figure 4.1.] Interim. Each flag half against random subsets, for the three measures (the team's protocol with Harmony). One row per half that has been run, with its units (donors; libraries for chemistry, region and sort); the colour strip and diamond colour give the flag. Diamond: the half's value against the full-data reference restricted to its nuclei. Grey dots: the same measure for random subsets matched on units per study and condition (custom, excGSE263468: 51--61 of 100; fable5.1, excGSE263468: 100 of 100 per half so far). Ringed: the half falls at or below the cut-off (p ≤ 0.025) on that measure. §: verdict from the independent review (see text). kNN preservation is the more informative measure: AMI's spread among random subsets is mostly seed noise (review). Random subsets match donors, not nuclei: where a half runs on more nuclei than its subsets (halves under the 50,000 cap), its kNN preservation is lower for that reason alone. Blue band: the range of the same measure for 50,000 random nuclei from all donors (the ceiling at the size every half is run at), available so far for the objects where it is drawn. The seed-to-seed ceiling of the full data is pending. Every run has at most 50,000 nuclei. The spread of the random subsets is the interval against which each half is read. Objects: custom, excGSE263468 and fable5.1, excGSE263468. Source: B4 `headline.tsv`, `all_runs.tsv`, `ceiling.tsv`.
  ]
)
<fig-clustering-calibration>

#strong[With and without integration.] Without integration, kNN preservation is higher than with Harmony in 100% of the 668 runs and AMI in 88%. In excGSE263468 the two versions disagree on no half. In GSE327289 the AD and control donors share one sequencing batch and the tauopathy donors are in the other, with some controls' libraries in both. Harmony on batch removes the difference between the batches, mostly tauopathy against AD and control, but not differences within one condition. The random subsets are matched on condition, so every flag contrast inside GSE327289 is a contrast within a condition, which the version with Harmony can see. It therefore stays the primary for every half, as fixed in advance; B4's interim advice to read the version without integration for the age and APOE4 halves rested on misread batch facts (independent review, finding 5).

#strong[Which populations.] For each reference cluster in each half, B4 compared the cluster's best match in the half with its best match in the matched random subsets. With Harmony, 4 of 156 eligible pairs of a cluster and a half are flagged as lost with the flag (H7 Pvalb in the female half (best Jaccard 0.49, dissolved; matched median 0.86), H20 Sst in the female half (best Jaccard 0.39, merged; matched median 0.91), H2 L4 IT in the male half (best Jaccard 0.20, merged; matched median 0.86) and H8 Astrocyte protoplasmic in the ε4 carrier half (best Jaccard 0.26, merged; matched median 0.82)). Applying the same rule to each random subset against the others, the independent review finds about 3.9 such flags expected by chance in each version, so with Harmony no population was detectably lost. Without integration 10 pairs are flagged, against about 3.9 expected: more than chance, concentrated in a few halves (4 in Sex: female, 3 in PMI: \< 26.5 h, 2 in PMI: ≥ 26.5 h and 1 in Sex: male), and in 2 of them the half holds fewer than half as many of the cluster's nuclei as its subsets do, so the comparison is between unlike counts. The Sst merge in the female half, flagged in both versions, recurs in 1 of 6 reruns with new seeds: a seed event, not a lost population. In the fable5.1 object, 1 of 43 pairs are flagged with Harmony and 1 of 58 without. Another 60 pairs, over 23 clusters, are lost with size, not with the flag: the same clusters dissolve in subsets of the same size (most often H13 Stress-response mixed… (7 halves), H3 OPC (7 halves), H24 Oligodendrocyte… (6 halves), H25 Oligodendrocyte (5 halves), H26 Oligodendrocyte (5 halves), H4 Neuron+glia mixed (5 halves), H8 Astrocyte protoplasmic (4 halves) and H16 Pericyte/SMC (2 halves), and 15 other clusters in fewer halves). These are fragile partitions of the full data at the team's resolution, such as an oligodendrocyte continuum split several ways, not populations a flag removes. Clusters made by one or two donors (H1 Exc heat-shock, H10 L2/3 IT, H28 Oligodendrocyte heat-shock, H31 Oligo+MSN+microglia mixed, H35 Ependymal ciliated, H37 Reactive astrocyte CHI3L1+ and H38 SPP1+/APOC1+/MSR1+/CD163…) or by one study (H21 Striatal-like GABAergic (GSE303823), H33 Exc heat-shock high (GSE287652), H36 MSN-like striatal (GSE303823) and H39 Microglia+endothelial… (GSE327289)), which B1 also lists, are absent from every half that lacks their donor or study (43 and 20 pairs with Harmony): composition, not structure, and kept apart from the flags.

#figure(image("../figures/fig4-2_clustering-recovery.svg", width: 100.0%),
  caption: [
    #strong[Figure 4.2.] Interim. Which full-data populations come back in which half. Rows: the reference clusters (Leiden on every nucleus of the custom team's object, with Harmony), named by the team's majority label, with their size; ●: one or two donors hold at least 90% of the cluster's nuclei (B1's rule); ◆: at least 90% come from one study. Columns: the halves that have been run, grouped by flag (colour strip; ▼: structure changes for the whole partition; § as in the headline table). Shade: the cluster's best Jaccard with any of the half's clusters, on the shared nuclei (Hennig 2007: 0.5 or less is dissolved). Orange box: lost with the flag, by B4's rule fixed in advance: best Jaccard 0.5 or less, below the 5th percentile of the same cluster across the matched random subsets, whose median is above 0.5. A screen, not a finding: with Harmony it flags about as many pairs as chance gives, and a flagged merge can be a seed event (see text). A cluster absent from a half for lack of nuclei, or because its donor or study is not there, is a matter of composition, not structure. One run per half; up to 50,000 nuclei. Source: B4 `cluster_recovery.tsv`, `reference_clusters.tsv`.
  ]
)
<fig-clustering-recovery>

#strong[The ceiling: pending.] Table 4.2, the seed-to-seed variation of the full-data clustering, awaits B4's reruns with other seeds (expected about 15:00 UTC). One part is in: on the fable5.1 object, 50,000 random nuclei from all donors recover the full-data partition at a median AMI of 0.842 (range 0.836 to 0.852) with Harmony over 10 seeds. That baseline keeps every donor, so it is a reference for size, not the comparison for a half, which is judged against its matched subsets. B4's reference reproduces the teams' own clusterings: AMI 0.89 with the custom team's and 0.86 with fable5.1's (with Harmony).

#figure(image("../figures/fig4-3_clustering-umap.png", width: 100.0%),
  caption: [
    #strong[Figure 4.3.] The full data and each half of the custom team's excGSE263468 object that has been tested (and, in ALL, any half whose structure changes), each half in its own UMAP (computed on the half's own Harmony embedding), every nucleus coloured and numbered by its full-data reference cluster (numbers as in the recovery figure, H prefix dropped; colours repeat, numbers do not). About 30,000 random nuclei per panel. A picture only: UMAP distorts distances and neighbourhoods, and no conclusion is drawn from it; the measures decide. Source: B4's UMAP coordinates on NEMO (`work/<object>/reference/seed0/umap_H.npy` and each half's `results/half__*_umap.npz`), subsampled into `analyses/report/inputs/b4_layouts/`.
  ]
)
<fig-clustering-umap>

#strong[Caveats specific to this analysis.]

- Interim: the verdicts rest on fewer random subsets than planned (see the box at the top of this section).
- The labels that name the clusters are the teams' own, not made blind; they play no part in any measure. Every object is after its team's quality control.
- Each half is run once. AMI's spread among the random subsets is mostly seed noise, so a verdict at the margin can flip with the seed or with the number of subsets that have run; the independent review recommends several runs per half.
- No detectable change in the overall partition or neighbourhoods does not show that every single population is preserved: AMI cannot see one population merging, and the per-cluster screen is a screen.
- The random subsets match donors per study and condition, not nuclei per donor or the cell-type mix.
- Chemistry, region and sort take whole studies in excGSE263468 and cannot be separated from study there; in ALL they are expected to change by construction (above).
- Where a flag divides some studies and takes others whole, the test speaks for the divided studies only (the whole ones are identical in the half and in every random subset): Sex: male (whole: GSE243292) and Age: \< 72 y (whole: GSE284141).
- Every run uses at most 50,000 nuclei, a compute limit fixed before any run, so a population needs at least 30 nuclei in a run (about 0.06% of it) to be assessed. A half under the cap runs on all its nuclei, and its subsets on as many as they have.
- Neighbourhood preservation is low in absolute terms: a subset's own variable genes, PCA and Harmony differ from the full data's, so neighbour sets overlap only partly even when clusters agree. It is informative only against the random subsets.
- In 1 half run the per-batch selection of variable genes fell back to study as the batch, as the fixed protocol provides (Sex: male, fable5.1, excGSE263468).
- The UMAPs are pictures; every conclusion here rests on the measures.

= 5. Does cell-type composition hold? (B3)
<does-cell-type-composition-hold-b3>
#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[What the review changed.] This section reads B3's second version, corrected after an independent statistical review (`analyses/review/B3_composition_review.md`); the first version is kept in `analyses/metadata_sensitivity_composition/superseded/`. The log-ratio is now built over the six classes present in every unit, so that classes absent from a unit no longer turn sequencing depth into "effects"\; intervals are moderated-t, not the too-narrow bootstrap; study is also treated as random; the flag interaction is fitted within study; calibration against random subsets is dropped from the rule; the first version's sorted-material shifts are withdrawn. #strong[Not blind:] the labels are the three teams' own.

]
#strong[The finding] (Figure 5.1). With sorted material excluded (44 AD and 35 control units in ALL; 27 AD and 23 control in excGSE263468) and study as a fixed covariate, AD donors have a lower share of GABAergic interneurons and a higher share of microglia, with every team's labels in both pools:

- #strong[GABAergic], ALL: custom −0.62 \[−0.93, −0.31\], fable5.1 −0.61 \[−0.93, −0.30\], ClawBio −0.58 \[−0.89, −0.27\] (log2, 95% interval); BH q ≤ 0.002. excGSE263468: −0.89 to −0.68, q ≤ 0.017.
- #strong[Microglia], ALL: custom +0.60 \[+0.22, +0.99\], fable5.1 +0.53 \[+0.14, +0.91\], ClawBio +0.50 \[+0.12, +0.88\]; q ≤ 0.034. excGSE263468: +0.74 to +1.09, q ≤ 0.017.
- #strong[No other core class changes] at q \< 0.05 in either pool.

#strong[How far it generalises.] It is solid for these donors under a fixed-study model, and not established across studies:

- With study treated as random (four or five studies, Hartung--Knapp intervals), 0 of the 12 intervals for GABAergic and microglia exclude 0 (I² up to 67%).
- Modelling GSE263468's mix of regions and chemistries, which differs between its AD and control donors, shrinks the ALL microglia effect to +0.37 to +0.43, no longer significant with ClawBio labels; the GABAergic effect stays significant with 3 of three labellings.
- #strong[The microglia increase is the weaker of the two.]

#figure(image("../figures/fig5-1_comp-full.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.1.] The finding being tested, after the review: the change in each core class's share, AD against control, with sorted material excluded, measured over the six classes present in every unit (glutamatergic, GABAergic, astrocyte, oligodendrocyte, OPC, microglia), by whose labels are used. Left of each pair: study as a fixed covariate (limma; bars: 95% moderated-t intervals; filled: BH q \< 0.05 over the six classes). Right: study as random (DerSimonian--Laird estimate with 95% Hartung--Knapp--Sidik--Jonkman intervals over the four or five studies with both conditions; filled: interval excludes 0). Units: donors (GSE138852: pooled libraries) with at least 200 nuclei of the six classes. Source: B3 `corr_full.tsv`, `corr_meta.tsv`, version 2 (custom, fable5.1 and ClawBio pooled objects; ClawBio's ALL labels are its per-study labels).
  ]
)
<fig-comp-full>

#strong[Does any flag modify it?] (Figure 5.2, Table 5.1). The interaction is now fitted only within studies that hold every level-by-condition cell, so that differences between studies cannot leak into it. In excGSE263468, Chemistry, Region and APOE4 are not separable from study and Study left out: GSE243292 and Study left out: GSE287652 are not assessable; Sex, Age (continuous), PMI (continuous), Study left out: GSE138852, Study left out: GSE284141 and Study left out: GSE303823 can be tested. In ALL, Study left out: GSE243292 and Study left out: GSE287652 are not assessable. Of the 414 flag-by-class-by-labelling cells, 2 are "matters" (PMI (continuous) × Microglia (+PVM) in excGSE263468 (custom) and Study left out: GSE138852 × Glutamatergic in excGSE263468 (custom)) and 3 "candidate" (PMI (continuous) × Microglia (+PVM) in excGSE263468 (ClawBio), Study left out: GSE303823 × Glutamatergic in ALL (fable5.1) and PMI (continuous) × Microglia (+PVM) in excGSE263468 (fable5.1)). #strong[Neither "matters" verdict holds up] (Table 5.2): the PMI result loses q \< 0.05 when one donor is left out (largest q 0.62). The GSE138852 glutamatergic result does not fail that check (it keeps q \< 0.05 in 96% of leave-outs); it is set aside because it holds with one labelling only and rests on very few glutamatergic nuclei per library. A minimum-count rule B3 added after the review (a median of at least 20 nuclei per unit in every study) now excludes it by rule; that rule changes no other verdict. It strengthens the excGSE263468 glutamatergic decrease with custom labels (from −0.33 (q 0.38) to −0.79 (q 0.018)), which B3 reports but does not adopt.

#figure(image("../figures/fig5-2_comp-verdicts.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.2.] Does any flag modify the composition finding? B3's revised verdict for each flag and core class, both pools. The interaction is fitted only within studies that hold every level-by-condition cell (age and PMI as continuous variables, centred within study). Matters: BH q \< 0.05 both within the flag and pool-wide; candidate: within the flag only. Colour: the most severe verdict among the three labellings; where they differ, the cell shows custom·fable5.1·ClawBio (M matters, c candidate, -- no detectable modification). Row labels give the median interaction (log2) the design could detect with 80% power at α = 0.05, custom labels. Both 'matters' verdicts come from one labelling; the PMI one loses q \< 0.05 when one donor is left out (composition robustness table). Source: B3 `corr_verdicts.tsv`, version 2.
  ]
)
<fig-comp-verdicts>

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (6.55%, 13.1%, 15.48%, 23.81%, 27.38%, 5.36%, 8.33%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Interaction tested], [Studies holding every cell (units per cell)], [Verdicts], [Smallest q within flag, custom], [Median detectable (log2), custom; fable5.1; ClawBio],),
    table.hline(),
    [excGSE263468], [Sex], [AD effect at male minus at female], [GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7)], [no detectable modification (all six classes, all three labellings)], [0.61], [1.9; 1.9; 2.0],
    [excGSE263468], [Chemistry], [AD effect at other minus at 10x\_v3], [none (AD 10x\_v3=0; AD other=0; Control 10x\_v3=0; Control other=0)], [not separable (all three labellings)], [--], [--],
    [excGSE263468], [Region], [AD effect at other minus at frontal], [none (AD frontal=0; AD other=0; Control frontal=0; Control other=0)], [not separable (all three labellings)], [--], [--],
    [excGSE263468], [APOE4], [AD effect at e4\_carrier minus at no\_e4], [none (AD no\_e4=0; AD e4\_carrier=0; Control no\_e4=0; Control e4\_carrier=0)], [not separable (all three labellings)], [--], [--],
    [excGSE263468], [Age (continuous)], [change in AD effect per 10 years of age], [GSE284141 (AD=12; Control=4)], [no detectable modification (all six classes, all three labellings)], [0.58], [2.2; 1.8; 1.9],
    [excGSE263468], [PMI (continuous)], [change in AD effect per doubling of PMI], [GSE284141 (AD=12; Control=4)], [candidate: Microglia (+PVM) (ClawBio); matters: Microglia (+PVM) (custom); candidate: Microglia (+PVM) (fable5.1); no detectable modification otherwise], [0.006], [3.3; 3.0; 3.0],
    [excGSE263468], [Study left out: GSE138852], [AD effect in GSE138852 minus in the other studies], [GSE138852 (in study: AD=3, Control=3)], [matters: Glutamatergic (custom); no detectable modification otherwise], [0.005], [1.9; 1.8; 1.8],
    [excGSE263468], [Study left out: GSE243292], [AD effect in GSE243292 minus in the other studies], [GSE243292 (in study: AD=8, Control=2)], [not assessable (all three labellings)], [0.27], [1.9; 1.8; 1.8],
    [excGSE263468], [Study left out: GSE284141], [AD effect in GSE284141 minus in the other studies], [GSE284141 (in study: AD=12, Control=4)], [no detectable modification (all six classes, all three labellings)], [0.35], [1.6; 1.5; 1.5],
    [excGSE263468], [Study left out: GSE287652], [AD effect in GSE287652 minus in the other studies], [GSE287652 (in study: AD=0, Control=10)], [not assessable (all three labellings)], [--], [--],
    [excGSE263468], [Study left out: GSE303823], [AD effect in GSE303823 minus in the other studies], [GSE303823 (in study: AD=4, Control=4)], [no detectable modification (all six classes, all three labellings)], [0.20], [1.7; 1.6; 1.7],
    [ALL], [Sex], [AD effect at male minus at female], [GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16)], [no detectable modification (all six classes, all three labellings)], [0.40], [1.3; 1.2; 1.3],
    [ALL], [Chemistry], [AD effect at other minus at 10x\_v3], [GSE263468 (AD 10x\_v3=7; AD other=14; Control 10x\_v3=5; Control other=9)], [no detectable modification (all six classes, all three labellings)], [0.073], [1.4; 1.4; 1.5],
    [ALL], [Region], [AD effect at other minus at frontal], [GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6)], [no detectable modification (all six classes, all three labellings)], [0.60], [1.2; 1.2; 1.3],
    [ALL], [APOE4], [AD effect at e4\_carrier minus at no\_e4], [GSE263468 (AD no\_e4=7; AD e4\_carrier=10; Control no\_e4=9; Control e4\_carrier=3)], [no detectable modification (all six classes, all three labellings)], [0.90], [1.6; 1.6; 1.6],
    [ALL], [Age (continuous)], [change in AD effect per 10 years of age], [GSE263468,GSE284141 (AD=29; Control=16)], [no detectable modification (all six classes, all three labellings)], [0.89], [0.7; 0.7; 0.7],
    [ALL], [PMI (continuous)], [change in AD effect per doubling of PMI], [GSE263468,GSE284141 (AD=29; Control=16)], [no detectable modification (all six classes, all three labellings)], [0.057], [0.5; 0.5; 0.6],
    [ALL], [Study left out: GSE138852], [AD effect in GSE138852 minus in the other studies], [GSE138852 (in study: AD=3, Control=3)], [no detectable modification (all six classes, all three labellings)], [0.35], [1.7; 1.7; 1.7],
    [ALL], [Study left out: GSE243292], [AD effect in GSE243292 minus in the other studies], [GSE243292 (in study: AD=8, Control=2)], [not assessable (all three labellings)], [0.22], [1.7; 1.6; 1.7],
    [ALL], [Study left out: GSE263468], [AD effect in GSE263468 minus in the other studies], [GSE263468 (in study: AD=17, Control=12)], [no detectable modification (all six classes, all three labellings)], [0.71], [1.0; 1.0; 1.0],
    [ALL], [Study left out: GSE284141], [AD effect in GSE284141 minus in the other studies], [GSE284141 (in study: AD=12, Control=4)], [no detectable modification (all six classes, all three labellings)], [0.52], [1.3; 1.3; 1.3],
    [ALL], [Study left out: GSE287652], [AD effect in GSE287652 minus in the other studies], [GSE287652 (in study: AD=0, Control=10)], [not assessable (all three labellings)], [--], [--],
    [ALL], [Study left out: GSE303823], [AD effect in GSE303823 minus in the other studies], [GSE303823 (in study: AD=4, Control=4)], [candidate: Glutamatergic (fable5.1); no detectable modification otherwise], [0.14], [1.5; 1.5; 1.5],
  )]
  , caption: [#strong[Table 5.1.] Composition: verdict for each flag and pool, over the six core classes and the three teams' labels (B3 version 2).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Revised rule (B3, written after the review and after version 1's results were known, before any corrected result was computed): matters = interaction BH q \< 0.05 within the flag (six classes) and pool-wide (every testable flag × class of the pool and labelling); candidate = within the flag only; no detectable modification otherwise; not separable = no study holds every level × condition cell; not assessable = fewer than 3 AD or 3 control units at a level in those studies, or a study left out with fewer than 3 of a condition. Detectable: the interaction detectable with 80% power at α = 0.05, median over the six classes. Calibration against matched random subsets is no longer part of the rule (review finding 3). Table file: `analyses/report/tables/tab5-1_comp-headline.tsv`.

]
]
]

#figure(
  align(center)[#table(
    columns: (31.48%, 8.33%, 8.33%, 12.96%, 16.67%, 8.33%, 8.33%, 5.56%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Result], [Labelling], [Interaction (log2)], [q within · pool-wide], [Leave one donor out: estimate range], [Largest q within flag], [Share of leave-outs with q \< 0.05], [Donors],),
    table.hline(),
    [PMI (continuous) × Microglia (+PVM), excGSE263468], [ClawBio], [+3.36], [0.019 · 0.11], [+1.79 to +3.73], [0.59], [88%], [16],
    [PMI (continuous) × Microglia (+PVM), excGSE263468], [custom], [+4.50], [0.006 · 0.018], [+2.46 to +5.23], [0.62], [94%], [16],
    [Study left out: GSE138852 × Glutamatergic, excGSE263468], [custom], [+2.47], [0.005 · 0.018], [+1.90 to +3.12], [0.091], [96%], [50],
    [Study left out: GSE303823 × Glutamatergic, ALL], [fable5.1], [−1.72], [0.012 · 0.12], [−2.12 to −1.30], [0.14], [97%], [79],
    [PMI (continuous) × Microglia (+PVM), excGSE263468], [fable5.1], [+3.67], [0.019 · 0.12], [+1.99 to +3.98], [0.56], [88%], [16],
  )]
  , caption: [#strong[Table 5.2.] Composition: the results with q \< 0.05 within their flag, each re-fitted leaving out one donor at a time.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
A result that loses q \< 0.05 when one donor is left out rests on that donor. B3's own reading: the PMI result rests on one GSE284141 control donor (its controls span a narrow PMI range), and GSE138852's glutamatergic result on very few glutamatergic nuclei per library with custom labels (B3 `report.md`, section 1d). Table file: `analyses/report/tables/tab5-2_comp-robust.tsv`.

]
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[What "no detectable modification" means.] The design detects only large modifications: for the categorical flags in ALL, interactions of about 1.2 to 1.6 log2 at 80% power, against a finding of −0.89 to −0.58 (GABAergic) and +0.50 to +1.09 (microglia); across all flags and pools, 0.5 to 3.3. A flag would have to roughly cancel or reverse the effect to be seen. No equivalence margin was set, so no flag is shown to be irrelevant.

#strong[Pre-specification, stated plainly.] B3's first-version rule was logged as written before any interaction or calibration result was read; the review found that its scratch files do not show that order, and B3 agrees its logged time was wrong. The revised rule, and the threshold that defines the six core classes (non-zero in at least 80% of units), were set after the first version's results were known, though before any corrected result was computed.

]
#figure(image("../figures/fig5-3_comp-int-exc.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.3.] Every testable within-study interaction, TIER1+TIER2 excGSE263468 (6 studies), custom labels. Point and bar: the flag-by-condition interaction with its 95% moderated-t interval (filled: 'matters' or 'candidate'). Grey band: ± the interaction the design could detect with 80% power at α = 0.05; anything inside it could have been missed. The sign is the level named second minus the level named first (female·male, no ε4·ε4 carrier, 10x v3·other, frontal·other), the change per 10 years of age or per doubling of PMI, or the study's AD effect minus the other studies'. Units: donors (GSE138852: pooled libraries); for chemistry and region, a donor's libraries at one level. Source: B3 `corr_verdicts.tsv`, version 2.
  ]
)
<fig-comp-int-exc>

#figure(image("../figures/fig5-4_comp-int-all.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.4.] Every testable within-study interaction, TIER1+TIER2 ALL (7 studies), custom labels. Point and bar: the flag-by-condition interaction with its 95% moderated-t interval (filled: 'matters' or 'candidate'). Grey band: ± the interaction the design could detect with 80% power at α = 0.05; anything inside it could have been missed. The sign is the level named second minus the level named first (female·male, no ε4·ε4 carrier, 10x v3·other, frontal·other), the change per 10 years of age or per doubling of PMI, or the study's AD effect minus the other studies'. Units: donors (GSE138852: pooled libraries); for chemistry and region, a donor's libraries at one level. Source: B3 `corr_verdicts.tsv`, version 2.
  ]
)
<fig-comp-int-all>

#strong[Sorted material, corrected] (Figure 5.5). B3 withdraws the first version's sort shifts: they were the log-ratio turning absent classes into "effects", or came from a few donors with only NeuN+ libraries.

- #strong[GSE327289] (NeuN−/OLIG2− selected) is now compared only on what it contains, log2(microglia/astrocyte). Its AD effect there runs opposite to the unsorted studies: the difference is −1.9 to −0.5 log2 (p 0.003 to 0.437; p \< 0.05 in 4 of 6 labelling-by-pool fits; weakest fable5.1 in ALL (−0.5, p 0.44)). It is one study of another region and cohort, so it is not separable from study. It also depends on whose labels are used: GSE327289's own AD effect ranges from −1.40 to −0.19 log2 on the same donors (review addendum). Its "microglia" are plausibly perivascular macrophages: the authors label no microglia there, but 7,172 nuclei as "PVM", macrophage markers are 2--8 log2 higher than in the other studies, and all three labellings put these nuclei in "microglial cell (incl.~PVM)"\; so the opposite effect may reflect which cells are counted rather than a different AD response, and it stays not separable from study (B2's review, `analyses/review/B2_de_review.md`\; B3 `report.md`, section 2.1 and "In short").
- #strong[GSE263468's NeuN+ fraction], compared with the all-nuclei fraction within donor and region, changes the AD effect of no class (q ≥ 0.77), nor log2(glutamatergic/GABAergic) (difference +0.14 to +0.15, p 0.15 to 0.20).

#figure(image("../figures/fig5-5_comp-sort.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.5.] Sorted material, corrected. (a) GSE327289's NeuN−/OLIG2− selected nuclei, compared only on what they contain, log2(microglia/astrocyte): AD effect in GSE327289 alone, in the unsorted studies, in both together, and the difference (GSE327289 minus the unsorted studies); 95% t intervals. One study, so not separable from study. (b) GSE263468's NeuN+ fraction against its all-nuclei fraction, paired within donor and region (50 pairs; 17 AD and 12 control donors): the difference in the AD effect, for log2(glutamatergic/GABAergic) and each core class; 95% t intervals. Source: B3 `corr_gse327289.tsv`, `neun_paired.tsv`, version 2.
  ]
)
<fig-comp-sort>

#strong[Whose labels] (Table 5.3). In ALL the three labellings agree (r = 0.99 to 1.00; 0 classes differ at q \< 0.05). In excGSE263468 the custom labels make the two main effects 0.19 to 0.35 log2 stronger than the other teams' labels do. The direction never depends on the labelling.

#figure(
  align(center)[#table(
    columns: (12.5%, 20.83%, 8.33%, 8.33%, 8.33%, 10.42%, 31.25%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Pair], [Shared donors], [r of the six effects], [Same sign (of 6)], [Largest difference (log2)], [Classes differing at q \< 0.05],),
    table.hline(),
    [excGSE263468], [ClawBio − custom], [50], [0.97], [5], [0.35], [GABAergic, OPC and Microglia (+PVM)],
    [excGSE263468], [ClawBio − fable5.1], [50], [1.00], [6], [0.07], [none],
    [excGSE263468], [custom − fable5.1], [50], [0.98], [5], [0.27], [GABAergic],
    [ALL], [ClawBio − custom], [79], [0.99], [6], [0.11], [none],
    [ALL], [ClawBio − fable5.1], [79], [1.00], [6], [0.05], [none],
    [ALL], [custom − fable5.1], [79], [1.00], [6], [0.08], [none],
  )]
  , caption: [#strong[Table 5.3.] Composition: agreement between the three teams' labels on the same donors (six-class basis).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Differences from limma on each unit's log-ratio difference between two labellings, with moderated-t intervals; BH over the six classes. The labellings share donors; each team ran its own quality control. Table file: `analyses/report/tables/tab5-3_comp-labelling.tsv`.

]

#figure(
  align(center)[#table(
    columns: 3,
    align: (auto,auto,auto,),
    table.header([Study], [excGSE263468], [ALL],),
    table.hline(),
    [GSE263468], [--], [17/12],
    [GSE243292], [8/2], [8/2],
    [GSE303823], [4/4], [4/4],
    [GSE284141], [12/4], [12/4],
    [GSE327289], [--], [--],
    [GSE138852], [3/3], [3/3],
    [GSE287652], [0/10], [0/10],
    [All (primary analysis)], [27/23], [44/35],
  )]
  , caption: [#strong[Table 5.4.] Composition: AD/control units per study in B3's analysis (custom labels).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
A unit is a donor (GSE138852: a library pooling two donors) with at least 200 nuclei of the six core classes. Sorted libraries are excluded (all of GSE327289, which enters only the sorted-material comparison, and GSE263468's NeuN+ fraction). A study with fewer than 3 units of a condition cannot be tested alone. Table file: `analyses/report/tables/tab5-4_comp-units.tsv`.

]
#strong[Addendum: astrocytes, a candidate, not a finding] (Table 5.5). B1 saw AD donors put a larger share of their astrocytes in a GFAP-high cluster with the custom and fable5.1 clusterings. B3 re-estimated it at donor level with study as covariate, and re-tested it after the review of B1:

- #strong[Not confirmatory.] The signal was selected in these data, so this is a re-estimate and its p-values are not confirmatory. The two teams' versions use the same donors (per-donor shares correlate at r = 0.55 over 56 donors, from the review's check), so two teams are not two replications.
- #strong[Custom's clusters:] +29.3 percentage points; +18.6 with the oligodendrocyte share (a proxy for white-matter content) as covariate; +19.8 without the three AD donors whose astrocytes sit almost wholly in the GFAP-high cluster; +10.9 (p 0.15) with both adjustments.
- #strong[fable5.1's clusters] hold at +11.7 (p 0.016) with both adjustments.
- #strong[Leaving out one study] keeps p ≤ 0.044 in the linear model (both teams), but custom's count (quasi-binomial) model is not significant in 3 of 4 such fits.
- #strong[The review of B1] found the shift going the other way in an exploratory check in GSE263468's independent donors (a number given in the review's prose, not in its tables).

#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (9.47%, 31.58%, 8.42%, 23.16%, 8.42%, 18.95%),
    align: (auto,auto,auto,auto,auto,auto,),
    table.header([Teams' clusters], [Check], [AD/control donors], [Share, percentage points \[95% CI\]], [p (linear)], [Quasi-binomial (log2), p],),
    table.hline(),
    [custom], [all donors (as in the addendum)], [27/23], [+29.3 \[+10.3, +48.3\]], [0.003], [+1.67, p 0.048],
    [custom], [leave out GSE138852], [24/20], [+22.7 \[+1.2, +44.1\]], [0.039], [+1.34, p 0.13],
    [custom], [leave out GSE243292], [19/21], [+39.8 \[+17.4, +62.2\]], [\< 0.001], [+2.75, p 0.016],
    [custom], [leave out GSE284141], [15/19], [+29.1 \[+5.5, +52.7\]], [0.018], [+1.09, p 0.23],
    [custom], [leave out GSE303823], [23/19], [+25.5 \[+3.9, +47.0\]], [0.022], [+1.52, p 0.086],
    [custom], [+ oligodendrocyte share as covariate], [27/23], [+18.6 \[+1.3, +35.9\]], [0.035], [+1.13, p 0.10],
    [custom], [without the 3 whole-donor AD donors], [24/23], [+19.8 \[+2.6, +37.0\]], [0.025], [+0.66, p 0.31],
    [custom], [without them, + oligodendrocyte share], [24/23], [+10.9 \[−3.9, +25.8\]], [0.15], [+0.45, p 0.40],
    [fable5.1], [all donors (as in the addendum)], [27/23], [+15.0 \[+5.1, +25.0\]], [0.004], [+0.65, p 0.017],
    [fable5.1], [leave out GSE138852], [24/20], [+14.6 \[+3.0, +26.3\]], [0.015], [+0.59, p 0.050],
    [fable5.1], [leave out GSE243292], [19/21], [+20.2 \[+8.6, +31.9\]], [0.001], [+0.86, p 0.008],
    [fable5.1], [leave out GSE284141], [15/19], [+13.4 \[+0.4, +26.4\]], [0.044], [+0.32, p 0.25],
    [fable5.1], [leave out GSE303823], [23/19], [+11.3 \[+1.7, +20.9\]], [0.022], [+0.73, p 0.017],
    [fable5.1], [+ oligodendrocyte share as covariate], [27/23], [+10.8 \[+1.7, +19.8\]], [0.021], [+0.55, p 0.031],
    [fable5.1], [without the 3 whole-donor AD donors], [24/23], [+15.5 \[+4.9, +26.2\]], [0.005], [+0.62, p 0.032],
    [fable5.1], [without them, + oligodendrocyte share], [24/23], [+11.7 \[+2.3, +21.2\]], [0.016], [+0.57, p 0.032],
  )]
  , caption: [#strong[Table 5.5.] Composition addendum: the GFAP-high astrocyte share, AD against control, excGSE263468, with B3's checks after the review of B1.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
A candidate, not a finding: the signal was selected in these data, so this donor-level re-estimate cannot confirm it and its p-values are not confirmatory. Donor-level, study as covariate, donors with at least 20 astrocytes; clusters are B1's (custom cluster 8, fable5.1 cluster 11). The 'whole-donor' AD donors are three whose astrocytes sit almost entirely in custom's GFAP-high cluster; the oligodendrocyte share is a proxy for white-matter content. Leave-one-study-out rows test robustness to a single study. Source: B3 `astro_checks.tsv`. Table file: `analyses/report/tables/tab5-5_comp-astro.tsv`.

]
]
#strong[Addendum: Lamp5 interneurons, not a gain, and not a finding] (Table 5.6). B1 singled out a higher Lamp5 share of AD donors' inhibitory neurons in custom's ALL clustering, post hoc. B3 re-estimated it with four labellings (B3 `report.md`, Addendum B):

- #strong[Within GABAergic neurons the shift depends on whose labels are used:] custom clusters +3.8 (p 0.010); custom MapMyCells +2.3 (p 0.096); fable5.1 +2.7 (p 0.074); ClawBio +0.3 (p 0.81), largely on the same nuclei.
- #strong[Against references outside GABAergic neurons Lamp5 is flat] (−0.42 to +0.06 log2; 0 positive at p \< 0.05), while Sst falls in 4 of 4 labellings. The data therefore favour relative sparing of Lamp5 over a gain; that is a reading of ratios, as there are no absolute counts. The Sst and Vip pattern was noticed during this work and is descriptive, not a finding.
- #strong[After selection] (B1's design-fixed AD tests in that object), p is about 0.33 (0.010 × 35).
- #strong[No flag modifies it detectably], but the categorical flags could detect only changes of 9 to 15 percentage points.
- #strong[A correction to B1:] B1's statement that GSE263468 holds most of the nuclei counts its NeuN+ libraries; in the unsorted data its share is much smaller, and B3 could not reproduce B1's GSE263468-alone estimate (B3's Addendum B).

#page(flipped: true)[

#figure(
  align(center)[#table(
    columns: (14.29%, 14.29%, 14.29%, 14.29%, 14.29%, 14.29%, 14.29%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Labelling], [Lamp5 share of GABAergic, pp], [Lamp5 against glutamatergic], [Lamp5 share of all neurons], [Lamp5 share of six-class nuclei], [Sst share of all neurons], [Sst share of six-class nuclei],),
    table.hline(),
    [custom clusters], [+3.8 (p 0.010)], [+0.02 (p 0.93)], [+0.06 (p 0.72)], [−0.17 (p 0.36)], [−0.44 (p 0.030)], [−0.75 (p \< 0.001)],
    [custom MapMyCells], [+2.3 (p 0.096)], [−0.01 (p 0.97)], [+0.05 (p 0.74)], [--], [−0.27 (p 0.12)], [--],
    [fable5.1], [+2.7 (p 0.074)], [−0.14 (p 0.49)], [−0.10 (p 0.53)], [−0.26 (p 0.051)], [−0.50 (p 0.024)], [−0.78 (p \< 0.001)],
    [ClawBio], [+0.3 (p 0.81)], [−0.28 (p 0.30)], [−0.23 (p 0.24)], [−0.42 (p 0.007)], [−0.47 (p 0.041)], [−0.66 (p 0.002)],
  )]
  , caption: [#strong[Table 5.6.] Composition addendum: Lamp5 interneurons, AD against control, within GABAergic neurons and against references outside them (ALL, sorted material excluded).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
B3's Addendum B. Donor-level, study as covariate; log2 unless marked pp (percentage points); p in brackets. A shift within GABAergic neurons can be a gain of Lamp5 or a loss of the other subtypes; the columns against references outside GABAergic neurons tell them apart, as ratios only (no absolute counts exist). Post hoc: selected by B1 from its donor-level cluster tests. The Sst columns are descriptive, noticed during this work. Units: up to 73 donors (41 AD, 32 control in the first fit). Source: B3 `lamp5_full.tsv`. Table file: `analyses/report/tables/tab5-6_comp-lamp5.tsv`.

]
]
#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[Independent review of B3 version 2: sound] (addendum to `analyses/review/B3_composition_review.md`). Points that remain:

- The astrocyte test is a donor-level re-estimate, not a confirmation; its p-values are not confirmatory. B3 has since re-tested it (addendum above).
- The GSE138852 glutamatergic result survives leaving one donor out but rests on very few nuclei per library and on one labelling; B3's post hoc minimum-count rule now excludes it.
- The GSE327289 microglia/astrocyte effect depends on whose labels are used (−1.40 to −0.19 log2 on the same donors).
- The reviewer accepts B3's three disagreements with the first review (B3 `report.md`, "Reply to the review").

]
#strong[Other caveats specific to B3.] Classes merged for comparability (perivascular macrophages with microglia, NK with T cells, mural cells with fibroblasts); the four rare classes (endothelial, mural/fibroblast, T cells, ependymal) are outside the log-ratio and reported only descriptively in B3's report, as they are zero in many units (ClawBio has no ependymal label); propeller re-implemented, and found identical to the package by the review; condition mixes pathological and clinical criteria across studies (section 1); B3's tables give most effects in natural-log units without saying so (ratio 1.443 to the log2 values), and this report converts them to log2, as B3's report does.

= 6. Does cell-type differential expression hold? (B2)
<does-cell-type-differential-expression-hold-b2>
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Interim.] This section is built from B2's interim hand-back, written 14:50 UTC, and its table states (`superseded/v1_interim_1450/tables/README.md`): excGSE263468 final; ALL partial, with Glutamatergic, Oligodendrocyte and OPC still running (job 63973893, expected about 15:10 UTC). Classes still running are shown as awaiting result and counted nowhere. Tables read from `superseded/v1_interim_1450/tables/`. The section is rebuilt from B2's corrected tables when they are handed back.

]
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Independent review of B2: sound with corrections, and three of them are major] (`analyses/review/B2_de_review.md`, checks in `analyses/review/B2_checks/`). B2 is applying the corrections. Until its corrected tables arrive, this section shows its interim tables with the review's reclassifications marked; B2's own verdict stays beside each.

- #strong[† Cell-type mismatch, not a flag effect: microglia without GSE327289.] GSE327289's microglia-class nuclei are perivascular macrophages (its authors label no microglia), so leaving it out compares the AD effect in two cell types; for 10 of the 11 interaction genes in excGSE263468 the AD effect in GSE327289 has the opposite sign, not a weaker one. The result is fragile in excGSE263468 (leaving out one GSE327289 donor gives 0 to 21 genes; dropping any one of three donors gives none) and stable in ALL (15--35 of its 25 genes when one donor is left out). Without GSE327289 every one of the 297 full-data microglia genes keeps its sign (341 of 341 in ALL). Shown in excGSE263468 and ALL as not assessable.
- #strong[‡ Chemistry in ALL: technology (Drop-seq against 10x v2), not AD biology.] The paired test uses 5 AD and 3 control donors of GSE263468. Their 'other' libraries are Drop-seq in every AD donor and mostly 10x v2 in the controls, so the interaction is a Drop-seq against 10x v2 contrast: its genes' effects correlate 0.90 to 0.92 with a pure technology contrast from donors outside the analysis; region (6 of the 8 pairs) and depth (ratio 0.3 to 330) differ within the pairs too. Shown as not assessable, and the pending glutamatergic count reads the same way.
- #strong[§ GABAergic neurons without GSE263468: no calibrated test.] The study rule's criterion (b), at least one interaction gene, is met by random pseudo-studies 17--45% of the time for GABAergic neurons in ALL, and no pseudo-study null can be drawn for GSE263468, so its two genes are uncalibrated; the replication shortfall reflects GSE263468's 54% share of the class's counts. Shown as not assessable.
- #strong[The replication r mostly measures data share.] Criterion (a) correlates a half with full data that contain it, over genes chosen on those data, so a half that holds much of the class correlates less (for a study left out, r's shortfall tracks the study's share of the class's counts, Spearman 0.70 and 0.73). The independent comparison is the two halves against each other, which share no donor: in excGSE263468, r 0.57 to 0.91 over 14 tested flag-and-class pairs, below its permutation null in Sex for GABAergic (P 0.040) and Sex for OPC (P 0.020); in ALL, r 0.63 to 0.95 over 23 tested flag-and-class pairs, below its permutation null in Sort for Astrocyte (P 0.030) ('Half against half' in Table 6.1).
- #strong[Calibration and provenance.] Limma's nominal interaction FDR is optimistic here: across 57 relabelling nulls, the chance of at least one FDR \< 0.05 gene has median 10% and exceeds 5% in 75% of them (maxima 3,861 genes), so a gene count means something only against its own null. The pseudo-study P values are a check B2 added after its first results (file times confirm the order), reported beside its rule, not part of it. The endothelial, pericyte, fibroblast and T-cell findings rest mostly on GSE327289 (74%, 62% and 78% of the first three classes' counts in excGSE263468, and all the T cells; 16 AD and 7 control donors in endothelial cells and pericytes; 14 AD and 5 control donors in fibroblasts; 15 AD and 7 control donors in T cells), a single sorted study, so leaving it out removes most of their data; zero interaction genes from that uncalibrated test is not evidence of no difference.

]
#strong[The finding being tested.] For each cell type, the genes that differ between AD and control donors in the pooled data: donor pseudobulk of the custom team's labels, limma-voom with study as a covariate, AD against control, GSE327289 restricted to its shared sequencing batch (B2 `methods.md`). In excGSE263468, 10 cell types could be tested (15--43 AD and 7--20 control donors per cell type); genes at FDR \< 0.05: Glutamatergic 1,009; GABAergic 30; Astrocyte 566; Oligodendrocyte 121; OPC 23; Microglia (+PVM) 297; Endothelial 201; Pericyte 11; Fibroblast 0; T cell (+NK) 21. In ALL, 8 cell types could be tested so far (14--60 AD and 5--30 control donors per cell type); genes at FDR \< 0.05: GABAergic 1,374; Astrocyte 1,064; Microglia (+PVM) 341; Endothelial 156; Pericyte 29; Fibroblast 3; T cell (+NK) 2; Smooth muscle 3. The 'microglial cell' class mixes microglia with GSE327289's perivascular macrophages (review box).

Figure 6.1 shows them by direction.

#figure(image("../figures/fig6-1_de-full.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.1.] The finding being tested: genes differentially expressed between AD and control donors in each cell type, full data (limma-voom on donor pseudobulk, TMM, robust empirical Bayes, \~ study + condition, over the studies holding both conditions in that cell type; GSE327289 restricted to its shared sequencing batch). Bars: genes at Benjamini-Hochberg FDR \< 0.05, higher (right) and lower (left) in AD; label: total, with AD/control donors. Counts, no interval. Not tested: fewer than 3 AD or 3 control donors with 10 nuclei. Not yet in (B2 still running): ALL: Glutamatergic, Oligodendrocyte and OPC. Source: B2 `full_de_<pool>.tsv` (custom team's pooled objects and labels).
  ]
)
<fig-de-full>

#strong[Does it hold in each half?] Of the 194 tests of a flag in a cell type so far (each study left out counts as a flag), B2's rule gives three 'matters' verdicts, all from leaving out a study (§ GABAergic without GSE263468 in ALL and † Microglia (+PVM) without GSE327289 in both pools). After the independent review, none stands as an effect of a flag. No donor or library flag matters detectably anywhere it can be tested so far. In excGSE263468, as shown here: none matters, 50 show no detectable effect, 18 are not separable from study and 40 are not assessable (one of them by the review); if no flag mattered, about 2.5 of its 50 tested rows would meet the replication criterion by chance. In ALL, as shown here: none matters, 48 show no detectable effect, seven are not separable from study and 31 are not assessable (three of them by the review); if no flag mattered, about 2.4 of its 48 tested rows would meet the replication criterion by chance. The two halves of a flag, compared with each other (the comparison the review recommends), agree with r 0.57 to 0.91 in excGSE263468 and 0.63 to 0.95 in ALL; agreement falls below its permutation null in three pairs (Sex for GABAergic (P 0.040) and Sex for OPC (P 0.020); Sort for Astrocyte (P 0.030)), none of them with an interaction beyond its null.

#strong[excGSE263468 (final).] Sex: no detectable effect (all 10 classes). Age: no detectable effect (4 classes); not assessable (6 classes); it varies within a study only in GSE327289, so that is where it is tested. APOE4: not assessable (all 10 classes). PMI: not assessable (all 10 classes). Chemistry, region and sort cannot be tested here: each is constant within every study holding both conditions, so they are not separable from study wherever they are assessable (18 flag-and-class pairs, and not assessable in the other 12); the leave-one-study-out rows stand in for them. Leaving out GSE327289 meets both criteria of B2's rule for Microglia (+PVM) (r 0.95 against a median of 0.98 for random subsets, P 0.030; 11 genes for GSE327289 against the rest, post hoc pseudo-study check 95th percentile 1, P 0.020), but † cell-type mismatch, not a flag effect (review box). B2 reads its named genes (TNS3, C3, CORO1C, ASAP1, IFNAR2, NRP1 and SPP1; LYVE1) as weaker or stronger AD effects in GSE327289; the review finds the opposite sign there for 10 of the 11 (IFNAR2 near zero). Every other study left out that could be tested shows no detectable effect (36 study-and-class pairs; one more not assessable). One criterion alone, which leaves the verdict at 'no detectable effect', is met by the interaction criterion in Age, Astrocyte (3 genes, permutation 95th pct 2, P 0.040); Age, Microglia (+PVM) (2 genes, permutation 95th pct 1, P 0.040); without GSE243292, Glutamatergic (1 gene; post hoc pseudo-study check: 95th pct 1, P 0.13); without GSE303823, Glutamatergic (1 gene; no pseudo-study null could be drawn); without GSE138852, OPC (5 genes; post hoc pseudo-study check: 95th pct 0.05, P 0.040) and by the replication criterion, which mostly measures data share, in without GSE284141, GABAergic (r 0.97, random subsets median 0.99, 5th pct 0.97, P 0.050); without GSE327289, Endothelial (r 0.90, random subsets median 0.98, 5th pct 0.96, P 0.010); without GSE327289, Pericyte (r 0.90, random subsets median 0.97, 5th pct 0.93, P 0.010); without GSE327289, Fibroblast (r 0.77, random subsets median 0.97, 5th pct 0.92, P 0.020).

#strong[ALL (partial; Glutamatergic, Oligodendrocyte and OPC still running).] Sex: no detectable effect (6 classes); not assessable (2 classes); awaiting result (3 classes). Age: no detectable effect (6 classes); not assessable (2 classes); awaiting result (3 classes); it varies within a study only in GSE263468 and GSE327289, so that is where it is tested. APOE4: no detectable effect (2 classes); not assessable (6 classes); awaiting result (3 classes). PMI: no detectable effect (3 classes); not assessable (5 classes); awaiting result (3 classes); it varies within a study only in GSE263468 and GSE284141, so that is where it is tested. Chemistry, region and sort vary inside donors of GSE263468 and are tested there by B2's paired within-donor test (5--17 AD and 3--12 control donors with both levels), in six flag-and-class pairs: none matters so far. Chemistry in GABAergic has 174 genes with an interaction (permutation 95th percentile 110, P 0.040), which B2's rule records as one criterion only; ‡ it is technology (Drop-seq against 10x v2), not AD biology (review box). B2's interim report adds, from the run still going, 518 chemistry interaction genes in glutamatergic neurons against a permutation 95th percentile of 9; that verdict is pending, and the review reads it the same way (‡ technology (Drop-seq against 10x v2), not AD biology). Leaving out GSE263468 meets both criteria of B2's rule for GABAergic (r 0.83 against a median of 0.96 for random subsets, P 0.040; 2 genes for GSE263468 against the rest, no pseudo-study null), but § no calibrated test (review box). Leaving out GSE327289 meets both criteria of B2's rule for Microglia (+PVM) (r 0.97 against a median of 0.99 for random subsets, P 0.010; 25 genes for GSE327289 against the rest, post hoc pseudo-study check 95th percentile 1, P 0.010), but † cell-type mismatch, not a flag effect (review box). Every other study left out that could be tested shows no detectable effect (26 study-and-class pairs; two more not assessable). One criterion alone, which leaves the verdict at 'no detectable effect', is met by the interaction criterion in without GSE138852, Pericyte (1 gene; post hoc pseudo-study check: 95th pct 3, P 0.18) and by the replication criterion, which mostly measures data share, in Sort, Astrocyte (sorted: r 0.73, within-donor swap 5th pct 0.79, P 0.010); without GSE284141, Microglia (+PVM) (r 0.98, random subsets median 0.99, 5th pct 0.99, P 0.020); without GSE327289, Endothelial (r 0.91, random subsets median 0.98, 5th pct 0.96, P 0.010); without GSE327289, Pericyte (r 0.96, random subsets median 0.98, 5th pct 0.97, P 0.030); without GSE327289, T cell (+NK) (r 0.54, random subsets median 0.87, 5th pct 0.63, P 0.030).

#strong[Calibrating the test of a study.] Study labels cannot be permuted within studies, so the test of a study against the rest has no permutation null. Because relabelled data give many nominal interaction genes (the permutation 95th percentile reaches 110 genes, for Chemistry, GABAergic in ALL), B2 added a pseudo-study null after its first results, as a check: 100 random groups with the left-out study's numbers of AD and control donors, drawn from the other studies and tested the same way. On study rows, `int_perm_q95` and `int_p_nsig` hold it. It exists for 31 of the 37 tested study rows in excGSE263468 and 24 of the 28 tested study rows in ALL; where none could be drawn, the study is larger than the donors outside it. B2's rule for a study is unchanged (criterion (b): at least one interaction gene); the review recommends putting the null into the rule, with 'not assessable' where it cannot be drawn, which B2 is doing.

#strong[What restricting GSE327289 to one batch changed.] B1 found that all of GSE327289's AD donors were sequenced in one batch and some of its controls in both, so B2's primary runs keep only that shared batch (no donor lost), with the earlier runs kept as 'unrestricted' (`tables/batch_restriction_effect.tsv`); the review finds the restriction sound. In excGSE263468 the number of genes at FDR \< 0.05 changed in five classes (Microglia (+PVM) 398 → 297, Endothelial 624 → 201, Pericyte 53 → 11, Fibroblast 6 → 0 and T cell (+NK) 9 → 21) and in none of the other five; the log fold changes of the classes that changed still correlate 0.99 or more. The GSE327289 heterogeneity B2's rule flagged fell: Microglia (+PVM) without GSE327289: 107 → 11 interaction genes. In ALL (the classes in so far), genes at FDR \< 0.05: Astrocyte 1,016 → 1,064, Microglia (+PVM) 305 → 341, Endothelial 521 → 156, Pericyte 77 → 29, Fibroblast 4 → 3, T cell (+NK) 1 → 2 and Smooth muscle 7 → 3. No ALL verdict is compared: B2 marks its unrestricted ALL runs partial and not to be used for results.

#strong[Amendments to the rule.] For chemistry, region and sort in ALL, a half is a donor's libraries at one level, with fewer nuclei than the whole donors from which random subsets are drawn; B2 amended criterion (a) for these flags, in `methods.md` before the full runs, to use the flag swapped within donor. The interaction for these flags is a paired test on within-donor differences, which needs at least three AD and three control donors with both levels; it replaced a first version whose null was invalid, before any verdict was read, though that version's counts were already on disk (B2 `methods.md`, `actions_reasons_log.txt`\; review).

The verdicts were recomputed for this report from B2's numbers with B2's rule and agree in every row.

Figure 6.2 shows every verdict, with the review's reclassifications marked; the rows behind it, with donors, the criteria met and the halves' agreement with each other, are in Table 6.1.

#figure(image("../figures/fig6-2_de-verdicts.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.2.] Differential expression verdicts. One row per flag (and per study left out), one column per cell type, one panel per pool, titled with B2's state of its tables. Colour: the verdict of B2's rule, which needs both (a) a half replicating the full data's log fold changes worse than random donor subsets of its size and (b) a flag-by-condition interaction beyond its null (for a study left out: at least one interaction gene). 'One criterion only' (letter: which) leaves the verdict at 'no detectable effect'. Marked by the independent review of B2 (`analyses/review/B2_de_review.md`), until B2's corrected tables arrive: † cell-type mismatch, not a flag effect (finding 1); ‡ technology (Drop-seq against 10x v2), not AD biology (finding 2); § no calibrated test (finding 3); each is shown as not assessable, with B2's own verdict beside it. Not separable: the interaction cannot be estimated within any study holding both conditions. Not assessable: a half has fewer than 3 AD or 3 control donors. Not applicable: the study holds no AD and control donors of that cell type, so there is nothing to leave out. Awaiting result (dashed): classes B2 is still running (ALL: Glutamatergic, Oligodendrocyte and OPC). Cell types: the custom team's labels mapped to the common class names (microglia include perivascular macrophages and T cells NK cells; in excGSE263468 smooth muscle cells are counted with pericytes). Donors per half are in the headline table of this section; no interval: verdicts. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Source: B2 `verdicts_<pool>.tsv` and `tables/README.md` (custom team's pooled objects and labels); review: `analyses/review/B2_de_review.md`.
  ]
)
<fig-de-verdicts>

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (6.82%, 11.36%, 13.64%, 17.05%, 20.45%, 10.23%, 20.45%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool (B2's state)], [Flag (half 1; half 2)], [AD/control donors per half (range over classes)], [Verdict by cell type], [\(a) Half against the full data, below random subsets], [Half against half], [\(b) Interaction beyond its null],),
    table.hline(),
    [excGSE263468 (final)], [Sex (female; male)], [female 9--21/3--8; male 6--22/3--12], [no detectable effect (all 10 classes)], [--], [r 0.74 to 0.91; below its null in GABAergic (P 0.040), OPC (P 0.020)], [--],
    [excGSE263468 (final)], [Chemistry (10x v3; other)], [10x v3 15--32/7--15; other 0--11/0--5], [not separable (6 classes); not assessable (4 classes)], [--], [--], [--],
    [excGSE263468 (final)], [Region (frontal; other)], [frontal 0--24/0--10; other 0--19/0--10], [not separable (7 classes); not assessable (3 classes)], [--], [--], [--],
    [excGSE263468 (final)], [Sort (sorted; unsorted)], [sorted 0--16/0--7; unsorted 0--27/0--13], [not separable (5 classes); not assessable (5 classes)], [--], [--], [--],
    [excGSE263468 (final)], [APOE4 (ε4 carrier; no ε4)], [ε4 carrier 6--13/0; no ε4 2--11/2--9], [not assessable (all 10 classes)], [--], [--], [--],
    [excGSE263468 (final)], [Age (≥ median; \< median)], [≥ median 0--14/0--6; \< median 2--14/1--5], [no detectable effect (4 classes); not assessable (6 classes)], [--], [r 0.57 to 0.87], [Astrocyte (3 genes, permutation 95th pct 2, P 0.040); Microglia (+PVM) (2 genes, permutation 95th pct 1, P 0.040)],
    [excGSE263468 (final)], [PMI (≥ median; \< median)], [≥ median 0--7/0--1; \< median 0--5/0--3], [not assessable (all 10 classes)], [--], [--], [--],
    [excGSE263468 (final)], [Study left out: GSE243292], [without it 16--35/8--18], [no detectable effect (all 9 classes)], [--], [], [Glutamatergic (1 gene; post hoc pseudo-study check: 95th pct 1, P 0.13)],
    [excGSE263468 (final)], [Study left out: GSE303823], [without it 20--39/6--16], [no detectable effect (all 8 classes)], [--], [], [Glutamatergic (1 gene; no pseudo-study null could be drawn)],
    [excGSE263468 (final)], [Study left out: GSE284141], [without it 12--31/6--16], [no detectable effect (all 9 classes)], [GABAergic (r 0.97, random subsets median 0.99, 5th pct 0.97, P 0.050)], [], [--],
    [excGSE263468 (final)], [Study left out: GSE327289], [without it 0--27/0--13], [no detectable effect (4 classes); not assessable (1 class); † Microglia (+PVM): cell-type mismatch, not a flag effect (B2's rule: matters)], [† Microglia (+PVM) (r 0.95, random subsets median 0.98, 5th pct 0.95, P 0.030); Endothelial (r 0.90, random subsets median 0.98, 5th pct 0.96, P 0.010); Pericyte (r 0.90, random subsets median 0.97, 5th pct 0.93, P 0.010); Fibroblast (r 0.77, random subsets median 0.97, 5th pct 0.92, P 0.020)], [], [† Microglia (+PVM) (11 genes; post hoc pseudo-study check: 95th pct 1, P 0.020)],
    [excGSE263468 (final)], [Study left out: GSE138852], [without it 24--40/8--17], [no detectable effect (all 6 classes)], [--], [], [OPC (5 genes; post hoc pseudo-study check: 95th pct 0.05, P 0.040)],
    [ALL (partial; 3 classes pending)], [Sex (female; male)], [female 8--32/2--10; male 6--28/2--20], [no detectable effect (6 classes); not assessable (2 classes); awaiting result (3 classes)], [--], [r 0.76 to 0.91], [--],
    [ALL (partial; 3 classes pending)], [Chemistry (10x v3; other), paired test], [10x v3 14--39/5--19; other 0--25/0--17; paired test: 4--5/1--3 with both levels], [not separable (1 class); not assessable (6 classes); ‡ GABAergic: technology (Drop-seq against 10x v2), not AD biology (B2's rule: no detectable effect); awaiting result (3 classes)], [--], [r 0.76], [‡ GABAergic (paired test, 5 AD and 3 control donors, 174 genes, permutation 95th pct 110, P 0.040)],
    [ALL (partial; 3 classes pending)], [Region (frontal; other), paired test], [frontal 0--39/0--26; other 14--31/5--15; paired test: 7--11/4--6 with both levels], [no detectable effect (3 classes); not separable (3 classes); not assessable (2 classes); awaiting result (3 classes)], [--], [r 0.77 to 0.84], [--],
    [ALL (partial; 3 classes pending)], [Sort (sorted; unsorted), paired test], [sorted 14--20/5--17; unsorted 0--44/0--25; paired test: 4--17/1--12 with both levels], [no detectable effect (2 classes); not separable (3 classes); not assessable (3 classes); awaiting result (3 classes)], [Astrocyte (sorted: r 0.73, within-donor swap 5th pct 0.79, P 0.010)], [r 0.70 to 0.95; below its null in Astrocyte (P 0.030)], [--],
    [ALL (partial; 3 classes pending)], [APOE4 (ε4 carrier; no ε4)], [ε4 carrier 6--23/0--3; no ε4 7--18/5--17], [no detectable effect (2 classes); not assessable (6 classes); awaiting result (3 classes)], [--], [r 0.73 to 0.83], [--],
    [ALL (partial; 3 classes pending)], [Age (≥ median; \< median)], [≥ median 11--28/5--8; \< median 3--17/0--16], [no detectable effect (6 classes); not assessable (2 classes); awaiting result (3 classes)], [--], [r 0.63 to 0.88], [--],
    [ALL (partial; 3 classes pending)], [PMI (≥ median; \< median)], [≥ median 0--15/0--12; \< median 0--15/0--9], [no detectable effect (3 classes); not assessable (5 classes); awaiting result (3 classes)], [--], [r 0.75 to 0.84], [--],
    [ALL (partial; 3 classes pending)], [Study left out: GSE263468], [without it 26--43/13--20], [no detectable effect (2 classes); § GABAergic: no calibrated test (B2's rule: matters); awaiting result (3 classes)], [§ GABAergic (r 0.83, random subsets median 0.96, 5th pct 0.91, P 0.040)], [], [§ GABAergic (2 genes; no pseudo-study null could be drawn)],
    [ALL (partial; 3 classes pending)], [Study left out: GSE243292], [without it 31--52/14--28], [no detectable effect (5 classes); awaiting result (3 classes)], [--], [], [--],
    [ALL (partial; 3 classes pending)], [Study left out: GSE303823], [without it 36--56/13--26], [no detectable effect (5 classes); awaiting result (3 classes)], [--], [], [--],
    [ALL (partial; 3 classes pending)], [Study left out: GSE284141], [without it 15--48/7--26], [no detectable effect (6 classes); awaiting result (3 classes)], [Microglia (+PVM) (r 0.98, random subsets median 0.99, 5th pct 0.99, P 0.020)], [], [--],
    [ALL (partial; 3 classes pending)], [Study left out: GSE327289], [without it 0--44/0--27], [no detectable effect (4 classes); not assessable (2 classes); † Microglia (+PVM): cell-type mismatch, not a flag effect (B2's rule: matters); awaiting result (3 classes)], [† Microglia (+PVM) (r 0.97, random subsets median 0.99, 5th pct 0.98, P 0.010); Endothelial (r 0.91, random subsets median 0.98, 5th pct 0.96, P 0.010); Pericyte (r 0.96, random subsets median 0.98, 5th pct 0.97, P 0.030); T cell (+NK) (r 0.54, random subsets median 0.87, 5th pct 0.63, P 0.030)], [], [† Microglia (+PVM) (25 genes; post hoc pseudo-study check: 95th pct 1, P 0.010)],
    [ALL (partial; 3 classes pending)], [Study left out: GSE138852], [without it 39--57/17--27], [no detectable effect (4 classes); awaiting result (3 classes)], [--], [], [Pericyte (1 gene; post hoc pseudo-study check: 95th pct 3, P 0.18)],
  )]
  , caption: [#strong[Table 6.1.] Differential expression: verdict for each flag and pool, over the cell types, with the cell types meeting either criterion of the rule and the agreement between the two halves.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Marked by the independent review of B2 (`analyses/review/B2_de_review.md`), until B2's corrected tables arrive: † cell-type mismatch, not a flag effect (finding 1); ‡ technology (Drop-seq against 10x v2), not AD biology (finding 2); § no calibrated test (finding 3); each is shown as not assessable, with B2's own verdict beside it. Verdict rule (B2, written down before any sensitivity result was seen): a flag matters for a cell type only if (a) the correlation r of a half's log fold changes with the full data's, over the full data's reference genes, is below that of random donor subsets of the same numbers of AD and control donors (one-sided P \< 0.025 for either half; for a study left out, P \< 0.05), and (b) the flag-by-condition interaction, fitted within studies in one model of all donors, has more genes at FDR \< 0.05 (at least one) or a larger π1 over the reference genes than 95% of 100 permutations of the flag within study and condition. For a study left out, (b) is at least one gene at FDR \< 0.05 for that study against the rest, which random pseudo-studies of the same size also meet 1--48% of the time (median 10%; review); the pseudo-study P is a check B2 added after its first results, reported beside the rule. Criterion (a) mostly measures how much of the full data a half holds (review: for a study left out, r's shortfall tracks the study's share of the class's counts, Spearman 0.70 and 0.73); 'Half against half' is the independent comparison: the correlation of the two halves' log fold changes (they share no donor) over the reference genes, against the flag permuted within study and condition. Not assessable: a half has fewer than 3 AD or 3 control donors (paired test: fewer than 3 of either with both levels). Not separable: the interaction cannot be estimated within any study holding both conditions. Paired test: library flags of the ALL pool, varying inside donors of GSE263468; criterion (a) uses the flag swapped within donor (B2's amendment, written before the full runs), and the interaction is a paired test on within-donor differences, AD against control, with the AD labels permuted for its null. Each entry under (a) and (b) is a cell type meeting that criterion, whatever the verdict. P values from 100 draws (resolution about 0.01); no correction across the verdicts; limma's nominal interaction FDR is optimistic here (review), so gene counts are read only against their nulls. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class; GSE327289 restricted to its shared sequencing batch. Custom team's labels. Pending (B2's state, `tables/README.md`): ALL: Glutamatergic, Oligodendrocyte and OPC. The table file holds every class and flag. Table file: `analyses/report/tables/tab6-1_de-headline.tsv`.

]
]
]
Criterion (a), each half against the full data and random donor subsets of the same size, is in Figure 6.3; as the review box says, it mostly measures how much of the data a half holds, and the halves' agreement with each other is the independent comparison.

#figure(image("../figures/fig6-3_de-replication.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.3.] Does each half replicate the full data's differential expression as well as random donor subsets of its size? One panel per cell type (with the range of AD and control donors in its halves), one row per half of each flag that could be tested there (assessable and separable) and per study left out; circles excGSE263468, squares ALL; colour: the flag. Point: r, the correlation of the half's AD-against-control log fold changes with the full data's over the full data's reference genes (genes at FDR \< 0.05, or the 100 smallest P values where fewer than 20 reach it). Grey bar: 5th percentile to median (tick) of r over 100 random subsets with the half's numbers of AD and control donors, drawn from all the cell type's donors; for chemistry, region and sort in ALL, the flag swapped within donor (depth-matched). Filled: r below the random subsets, one-sided P \< 0.025 (a study left out: P \< 0.05), criterion (a) of the rule; it decides nothing alone. This r mostly measures how much of the full data the half holds, not replication: the full data contain the half and the reference genes are chosen on them, so a half carrying a large share of the class (as a study left out often does) correlates less with the rest (the shortfall tracks the left-out study's share of the class's counts, Spearman 0.70 in excGSE263468 and 0.73 in ALL), and with a top-100 reference set r is high even without signal (independent review). The independent comparison is the two halves against each other, which share no donor (headline table, 'Half against half'). Marked points: † cell-type mismatch, not a flag effect; ‡ technology (Drop-seq against 10x v2), not AD biology; § no calibrated test (review). Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Not yet in (B2 still running): ALL: Glutamatergic, Oligodendrocyte and OPC. Source: B2 `verdicts_<pool>.tsv`, from `subsets_<pool>.tsv` (custom team's pooled objects and labels); review: `analyses/review/B2_de_review.md`.
  ]
)
<fig-de-replication>

Criterion (b), the direct test of whether the AD effect differs between the halves or between a study and the rest, is in Figure 6.4.

#figure(image("../figures/fig6-4_de-interaction.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.4.] The direct test: does the AD effect differ between the two halves of a flag, or between a study and the rest? One row per flag and cell type that could be tested (assessable and separable; excGSE263468 6--22 AD and 3--12 control donors per half; ALL 8--44 AD and 3--26 control donors per half), then the studies left out with at least one interaction gene (58 other study rows, all with none, not shown); circles excGSE263468, squares ALL. Flags: limma-voom on donor pseudobulk, \~ 0 + study + study:AD + flag + flag:AD, so the flag-by-AD term is estimated within studies; the null permutes the flag within study and condition. Chemistry, region and sort in ALL: a paired test on within-donor differences between the two levels (GSE263468 donors with both), AD against control; the null permutes the AD labels. Study against the rest: \~ study + AD + (study = s):AD; the null is B2's pseudo-study null (100 random groups of the study's numbers of AD and control donors drawn from the other studies), a check added after its first results and not part of the rule; ×: none could be drawn, because the study is larger than the donors outside it. Limma's nominal interaction FDR is optimistic here, so a count means something only against its null (independent review). Marked points: † cell-type mismatch, not a flag effect; ‡ technology (Drop-seq against 10x v2), not AD biology; § no calibrated test (review). Left: genes with the interaction at FDR \< 0.05 (symmetric log axis); right: π1 = 1 − π0 (Storey, λ = 0.5) of the interaction P values over the full data's reference genes (no null for study rows). Grey bar: 0 to the null's 95th percentile (tick). Filled: beyond the null, one-sided P \< 0.05 (left: with at least one gene). For flags this is criterion (b) of the rule; for a study, criterion (b) is at least one gene, and the pseudo-study null is reported beside it. Not yet in (B2 still running): ALL: Glutamatergic, Oligodendrocyte and OPC. Source: B2 `verdicts_<pool>.tsv`, `interactions_<pool>.tsv` (custom team's pooled objects and labels); review: `analyses/review/B2_de_review.md`.
  ]
)
<fig-de-interaction>

#strong[Caveats specific to this analysis.]

- The labels are the custom team's, made by a pipeline that saw study, sort and diagnosis; nothing here is blind. Only one team's labels were used, and its 'microglial cell' class includes perivascular macrophages.
- The random subsets of criterion (a) match each half's numbers of AD and control donors, not their studies; B2's study-matched permutations, which do, are its secondary null (in its tables).
- P values come from 100 draws or permutations (resolution about 0.01) and are not corrected across the 98 tested rows.
- Most interactions rest on cells of three to five donors, so 'no detectable effect' means no large modification (review).
- A flag that is not separable or not assessable is untested, not robust; in excGSE263468 that is most flags other than sex.
- Interim: classes still running are absent from every count above.

= 7. Do the published claims hold? (B5)
<do-the-published-claims-hold-b5>
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[The flag question cannot be answered with these claims.] That is a statement about the design, not a finding that the claims are robust. Four reasons, from B5's corrected tables:

+ #strong[The claims that reproduce cannot be split.] 9 of the 10 claims reproduced under the registry's rule have no half with at least three donors of each group: in their studies a sex split leaves female 3/2, male 1/2 and male 3/2 case/control donors (GSE303823) or female 2/2 and male 2/2 (GSE287652), and no other flag varies inside them.
+ #strong[The tenth] (farrell2025\_C01) is reproduced in 0 of its 2 assessable halves, but random subsets of the same size reproduce it in only 12% of draws (p(weaker) 0.09 to 0.48): failing in a half is what losing donors predicts.
+ #strong[The interaction tests cannot see a plausible flag effect.] Only 14 of the 64 estimated interactions have at least three donors in every cell (estrella2026 by sex); 0 has p \< 0.05, and the smallest difference they could detect with 80% power is 1.3 to 4.2 log2, larger than every effect tested.
+ #strong[The study with the most splittable donors has a batch present only in its controls] (Estrella 2026: most controls carry a summed second library from another sub-study, and no AD donor does).

#strong[Not blind:] the authors' labels and claims are used by design.

]
#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[What the review changed.] This section reads B5's third version (the second, corrected after an independent review, plus sensitivity analysis S6) (`analyses/review/B5_claims_review.md`); earlier versions are in `analyses/metadata_sensitivity_claims/superseded/`. Two Grubman claims are now tested at broad class and all five Farrell claims on the registry's label column, as adaptations ("mural cell" stands in for pericyte and also includes smooth muscle cells); the claims reproduced only at an uncorrected threshold are counted apart; interactions with a cell of fewer than three donors are "not assessable"\; and post hoc sensitivity analyses report every count under both the registry's rule and the reviewer's claim-level rule. "Direction is stable" is no longer a conclusion.

]
#strong[The claims in the full data] (Figure 7.1, Table 7.1). Of the 59 registered claims, 45 are tested (38 on the authors' own labels, 7 in adapted form) and 14 are untestable (Table 7.4). #strong[Under the registry's rule], 10 reproduce, from Chia 2025 (GSE303823), Farrell 2025 (GSE284141) and Rodriguez-Rodriguez 2025 (GSE287652): 4 at a corrected threshold (Farrell C01, Rodriguez-Rodriguez C01, Rodriguez-Rodriguez C09 and Rodriguez-Rodriguez C11) and 6 only at the registry's uncorrected threshold (Chia C01, Chia C02, Chia C04 (striatal tissue in DLB/PDD donors, S6), Chia C05 (striatal tissue in DLB/PDD donors, S6), Chia C06 (striatal tissue in DLB/PDD donors, S6) and Rodriguez-Rodriguez C03; their BH FDR is 0.13 to 0.83). 33 point the paper's way but miss its threshold, 2 go the other way (near zero), and 0 are contradicted.

#figure(image("../figures/fig7-1_claims-grid.png", width: 100.0%),
  caption: [
    #strong[Figure 7.1.] The 59 published claims, in the full data and in each half of each flag. First column: the claim's verdict in the full data, within its own study (donor pseudobulk, edgeR quasi-likelihood; paired within donors for state-against-reference claims); hatched 'nom.': reproduced only at the registry's uncorrected threshold, not after Benjamini-Hochberg correction. Other columns: the verdict in each assessable half, with the share of 200 random subsets of the same numbers of case and control donors (drawn from the claim's donors regardless of the flag) in which the claim is reproduced. Pale grey: the half has fewer than 3 donors of a group (case/control donors shown); hatched: the flag is constant within the study, so it cannot split the claim; dotted: not recorded there. Units: donors (GSE138852: pooled libraries). †S6: Chia claims whose DLB/PDD donors hold striatal-like tissue that the AD and control donors lack (B5 sensitivity S6). Source: B5 `claims_full_data.tsv`, `claims_by_half.tsv` (per-study prepared objects of the custom team, authors' own labels; 'adapted': authors' clusters named by our Azimuth labels).
  ]
)
<fig-claims-grid>

#page(flipped: true)[

#figure(
  align(center)[#table(
    columns: (20%, 4.62%, 6.15%, 4.62%, 6.92%, 6.92%, 6.15%, 6.15%, 6.15%, 7.69%, 7.69%, 16.92%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Study (paper)], [Claims], [Untestable], [Tested], [Reproduced, corrected], [Reproduced, uncorrected only], [Direction only], [Not reproduced], [Contradicted], [Tested claims with an assessable half], [Reproduced claims with an assessable half], [Flags splitting the study],),
    table.hline(),
    [GSE303823 (Chia 2025)], [6], [0], [6], [0], [5], [1], [0], [0], [0], [0], [Sex],
    [GSE287652 (Rodriguez-Rodriguez 2025)], [11], [0], [11], [3], [1], [7], [0], [0], [0], [0], [Sex],
    [GSE327289 (Estrella 2026)], [14], [0], [14], [0], [0], [14], [0], [0], [14], [0], [Age, APOE4, Sex],
    [GSE284141 (Farrell 2025)], [5], [0], [5], [1], [0], [2], [2], [0], [5], [1], [PMI, Sex],
    [GSE138852 (Grubman 2019)], [12], [3], [9], [0], [0], [9], [0], [0], [0], [0], [Sex],
    [GSE243292 (Nguyen 2020)], [11], [11], [0], [0], [0], [0], [0], [0], [0], [0], [none],
    [All six studies], [59], [14], [45], [4], [6], [33], [2], [0], [19], [1], [],
  )]
  , caption: [#strong[Table 7.1.] Claims: summary per study.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Reproduced: claimed direction, p below the claim's threshold and |log2FC| above its minimum (team skill `ad-sc-claim-reproducer`). 'Corrected': the claim's p is BH-adjusted, or its BH FDR also passes; 'uncorrected only': the registry's criterion for that claim is a nominal p and the BH FDR does not pass. Direction only: claimed direction, threshold not met. A half is assessable with at least 3 donors of each compared group. Counts include the three Farrell 2025 claims tested in adapted form (authors' clusters named by our Azimuth labels). Table file: `analyses/report/tables/tab7-1_claims-summary.tsv`.

]
]
#strong[How many reproduce depends on the rule and the analysis] (Table 7.2). Under the reviewer's claim-level rule (the gene's one-sided p, corrected across the tested claims) 40 of 45 pass; with Holm instead of BH in that rule, 21 of 45. Across the primary and the post hoc sensitivity analyses, the registry rule gives 8 to 17 reproduced claims and the claim-level rule 32 to 46. Every sensitivity analysis was chosen after the primary results were seen.

#figure(
  align(center)[#table(
    columns: (29.55%, 11.36%, 11.36%, 11.36%, 13.64%, 11.36%, 11.36%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Analysis], [Tested of registered], [Reproduced, registry rule], [… of which uncorrected tier only], [Reproduced, claim-level rule (review)], [Direction only (registry)], [Against the claim (registry)],),
    table.hline(),
    [Primary (v2)], [45 of 59], [10], [6], [40], [33], [2],
    [S2 Chia with sex], [45 of 59], [9], [5], [38], [34], [2],
    [S3 Rodriguez-Rodriguez with DESeq2], [45 of 59], [17], [6], [40], [26], [2],
    [S4 Estrella one batch], [45 of 59], [10], [6], [33], [33], [2],
    [S2+S3+S4 together], [45 of 59], [16], [5], [32], [27], [2],
    [S5 2-nucleus floor], [59 of 59], [13], [6], [46], [43], [3],
    [S6a Chia, striatal fraction as covariate], [45 of 59], [8], [4], [39], [35], [2],
    [S6b Chia, DLB/PDD donors \< 20% striatal], [43 of 59], [9], [5], [38], [32], [2],
  )]
  , caption: [#strong[Table 7.2.] Claims: how many reproduce depends on the rule and the analysis (B5 version 2).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Registry rule (primary): claimed direction, the claim's own p below its threshold (BH-adjusted, or nominal where the registry says so) and |log2FC| above its minimum. Claim-level rule (the reviewer's): the claim gene's one-sided p, BH-corrected across the tested claims. Every sensitivity analysis (S2 to S5) was chosen after the primary results were seen: S2 adds sex as a covariate for Chia; S3 uses DESeq2 for Rodriguez-Rodriguez, as the paper did; S4 keeps one library per Estrella donor (removing the controls' second, other-batch library); S5 lowers the nucleus floor to 2, which makes every claim testable; S6a adds each donor's striatal fraction as a covariate for the Chia DLB/PDD claims, S6b keeps only DLB/PDD donors with less than 20% striatal tissue. With Holm instead of BH in the claim-level rule, B5's report gives 21 of 45 for the primary analysis (stated in its report, not in its tables). Table file: `analyses/report/tables/tab7-2_claims-scenarios.tsv`.

]
#strong[The Chia DLB/PDD claims and striatal tissue] (Table 7.3). GSE303823's DLB and PDD donors hold striatal-like nuclei that its AD and control donors lack. B5's sensitivity analysis S6 takes that into account: with the striatal fraction as a covariate (S6a), 8 of 45 (registry rule), 39 (claim-level rule); keeping only DLB/PDD donors with less than 20% striatal tissue (S6b), 9 of 43 (registry rule), 38 (claim-level rule). The claims concerned (C03, C04, C05 and C06) are marked †S6 in the grid. B5's reading: the MSR1 claims are not explained by tissue (their effect grows with the covariate); HSPA1A keeps its direction but its fold change drops by about 1 log2, so C04 is reproduced only without the adjustment and C06 holds only in S6b.

#figure(
  align(center)[#table(
    columns: (13.79%, 25.86%, 18.97%, 20.69%, 20.69%),
    align: (auto,auto,auto,auto,auto,),
    table.header([Claim], [Gene, cells, comparison], [Primary: log2FC, p, verdict], [S6a (striatal covariate)], [S6b (\< 20% striatal)],),
    table.hline(),
    [chia2025\_C03], [MSR1, Microglia, DLB vs control], [+1.72, p 0.087, direction only], [+2.15, p 0.087, direction only], [untestable (only 2 case donors below 20%)],
    [chia2025\_C04], [HSPA1A, Oligodendrocyte, DLB vs control], [+2.95, p 0.003, reproduced], [+1.96, p 0.051, direction only], [untestable (only 2 case donors below 20%)],
    [chia2025\_C05], [MSR1, Microglia, PDD vs control], [+1.76, p 0.006, reproduced], [+2.23, p 0.002, reproduced], [+2.00, p 0.008, reproduced],
    [chia2025\_C06], [HSPA1A, Oligodendrocyte, PDD vs control], [+2.90, p 0.017, reproduced], [+1.85, p 0.11, direction only], [+2.22, p 0.023, reproduced],
  )]
  , caption: [#strong[Table 7.3.] Claims: the Chia 2025 DLB/PDD claims with the striatal tissue taken into account (B5 sensitivity S6, post hoc).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
GSE303823's DLB and PDD donors hold striatal (medium-spiny-like) nuclei that its AD and control donors lack, although all are recorded as prefrontal cortex (B3's check). S6a adds each donor's striatal fraction as a covariate; S6b keeps only DLB/PDD donors with less than 20% striatal tissue. Verdicts under the registry rule; p as the registry's criterion (nominal for Chia). Table file: `analyses/report/tables/tab7-3_claims-s6.tsv`.

]
#figure(image("../figures/fig7-2_claims-summary.svg", width: 100.0%),
  caption: [
    #strong[Figure 7.2.] How much of the claims test could be done. (a) The 59 claims by study and full-data verdict; 'uncorrected only': reproduced at the registry's nominal threshold (P \< 0.05) but not after Benjamini-Hochberg correction. (b) For each flag, the tested claims by how many of their two halves hold at least 3 donors of each group: chemistry, region and sort are constant within every study, so they never split a claim. Counts, no intervals. Source: B5 `claims_full_data.tsv`, `claims_by_half.tsv`.
  ]
)
<fig-claims-summary>

#strong[What the halves can say.] Halves with at least three donors of each group exist only for GSE284141 and GSE327289: 66 claim-halves of 19 claims. Matched random subsets of a half's size reproduce these claims in 0% to 14% of draws, and no half did worse than its matched subsets (smallest p(weaker) 0.09); the halves share most of their donors with those subsets, so this check can only flag a gross departure. #strong[Chemistry, region and sort never vary within a study], so they cannot split any claim (0 splits).

#figure(
  align(center)[#table(
    columns: (18.31%, 4.23%, 28.17%, 49.3%),
    align: (auto,auto,auto,auto,),
    table.header([Reason], [Claims], [Which], [Detail (B5)],),
    table.hline(),
    [too few donors with enough nuclei in a group or reference state], [14], [nguyen2020 C01, nguyen2020 C02, nguyen2020 C03, nguyen2020 C04, nguyen2020 C05, nguyen2020 C06, nguyen2020 C07, nguyen2020 C08, nguyen2020 C09, nguyen2020 C10, nguyen2020 C11, grubman2019 C01, grubman2019 C02, grubman2019 C03], [fewer than 3 donors with \>= 10 cells in a group (case 2, control paired) / fewer than 3 donors with \>= 10 cells in a group (case 1, control paired) / fewer than 3 donors with \>= 10 cells in a group (case 1, control 3)],
  )]
  , caption: [#strong[Table 7.4.] Claims: the untestable claims and why.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Reasons as B5 recorded them for each claim (`claims_full_data.tsv`, `claim_mapping.tsv`). A donor enters a comparison with at least 10 nuclei in the group; a comparison needs at least 3 donors per group. Subtypes were never inferred from the claimed marker genes. Table file: `analyses/report/tables/tab7-4_claims-untestable.tsv`.

]
#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[Independent review of B5 version 2: sound] (addendum to `analyses/review/B5_claims_review.md`). A point that remained: #strong[Chia 2025 claims C03 to C06 carry a tissue confound.] GSE303823's DLB and PDD donors contain striatal-like nuclei and its AD and control donors do not. The MSR1 increase holds in donors with little striatal content; HSPA1A's direction holds, but the fold changes of C04 and C06 are probably inflated. B5's version 3 answers it with sensitivity analysis S6 (above). B5's disagreements with the first review are set out in its `report.md`, section "Reply to the review".

]
#strong[Other caveats specific to B5.] Sex is inferred from expression for 2 studies (GSE243292 and GSE287652). One method for all claims means no covariates in the primary analysis and pseudobulk instead of cell-level tests for Nguyen, Grubman and Estrella; B5's `methods.md` lists where it differs from each paper.

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (9.04%, 16.95%, 10.17%, 3.95%, 22.6%, 22.6%, 14.69%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Claim], [Gene, cells, comparison], [Full data], [Flag], [Half 1], [Half 2], [Interaction log2FC, half 2 − half 1],),
    table.hline(),
    [farrell2025\_C01 (adapted)], [APOE, Endothelial cell, DSAD vs EOAD], [reproduced], [PMI], [≥ median (4/3): direction only; random 0.12 reproduce, p(weaker) 0.48], [\< median (4/1): not assessable], [not assessable (a cell \< 3 donors): +0.17; detectable ≥ 2.3],
    [farrell2025\_C01 (adapted)], [APOE, Endothelial cell, DSAD vs EOAD], [reproduced], [Sex], [female (4/3): direction only; random 0.12 reproduce, p(weaker) 0.09], [male (4/1): not assessable], [not assessable (a cell \< 3 donors): +0.87; detectable ≥ 2.5],
    [rodriguez2025\_C01], [BIN1, Oligodendrocyte, preclinical AD vs control], [reproduced], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −0.09; detectable ≥ 1.0],
    [rodriguez2025\_C03], [RELN, Inhibitory neuron, preclinical AD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): +0.74; detectable ≥ 1.9],
    [rodriguez2025\_C09], [AQP4, Astro\_s2, preclinical AD vs control], [reproduced], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): +0.36; detectable ≥ 1.3],
    [rodriguez2025\_C11], [FGF1, Inh\_s1, preclinical AD vs control], [reproduced], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −0.41; detectable ≥ 2.1],
    [chia2025\_C01], [MSR1, Microglia, AD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (3/2): not assessable], [male (1/2): not assessable], [not assessable (a cell \< 3 donors): +2.20; detectable ≥ 2.8],
    [chia2025\_C02], [HSPA1A, Oligodendrocyte, AD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (3/2): not assessable], [male (1/2): not assessable], [not assessable (a cell \< 3 donors): −3.57; detectable ≥ 3.1],
    [chia2025\_C04], [HSPA1A, Oligodendrocyte, DLB vs control], [reproduced (uncorrected threshold only); †S6 striatal tissue in DLB/PDD donors], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [not assessable (a cell \< 3 donors): −0.82; detectable ≥ 3.7],
    [chia2025\_C05], [MSR1, Microglia, PDD vs control], [reproduced (uncorrected threshold only); †S6 striatal tissue in DLB/PDD donors], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [not assessable (a cell \< 3 donors): +1.89; detectable ≥ 2.5],
    [chia2025\_C06], [HSPA1A, Oligodendrocyte, PDD vs control], [reproduced (uncorrected threshold only); †S6 striatal tissue in DLB/PDD donors], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [not assessable (a cell \< 3 donors): −2.25; detectable ≥ 4.2],
    [grubman2019\_C04], [CX3CR1, Microglia, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −0.46; detectable ≥ 2.6],
    [grubman2019\_C05], [P2RY12, Microglia, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −1.47; detectable ≥ 2.5],
    [grubman2019\_C06], [P2RY13, Microglia, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −2.62; detectable ≥ 4.4],
    [grubman2019\_C07], [CD86, Microglia, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −2.24; detectable ≥ 3.1],
    [grubman2019\_C08], [CD83, Microglia, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): +1.78; detectable ≥ 6.4],
    [grubman2019\_C09], [LPAR6, Microglia, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −0.58; detectable ≥ 2.2],
    [grubman2019\_C10], [GPR183, Microglia, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −1.29; detectable ≥ 3.6],
    [grubman2019\_C11 (adapted)], [C3, a2, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −3.22; detectable ≥ 3.9],
    [grubman2019\_C12 (adapted)], [APOE, OPC subpopulations, AD vs control], [direction only], [Sex], [female (1/1): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): +1.11; detectable ≥ 2.6],
    [farrell2025\_C02 (adapted)], [APOE, Pericyte, DSAD vs EOAD], [direction only], [PMI], [≥ median (4/3): direction only; random 0.11 reproduce, p(weaker) 0.12], [\< median (4/1): not assessable], [not assessable (a cell \< 3 donors): +1.48; detectable ≥ 2.6],
    [farrell2025\_C02 (adapted)], [APOE, Pericyte, DSAD vs EOAD], [direction only], [Sex], [female (4/3): direction only; random 0.14 reproduce, p(weaker) 0.74], [male (4/1): not assessable], [not assessable (a cell \< 3 donors): −0.71; detectable ≥ 2.1],
    [farrell2025\_C03 (adapted)], [APOE, Astrocyte, DSAD vs EOAD], [not reproduced], [PMI], [≥ median (4/3): not reproduced; random 0.00 reproduce, p(weaker) 0.14], [\< median (4/1): not assessable], [not assessable (a cell \< 3 donors): +0.62; detectable ≥ 2.3],
    [farrell2025\_C03 (adapted)], [APOE, Astrocyte, DSAD vs EOAD], [not reproduced], [Sex], [female (4/3): not reproduced; random 0.00 reproduce, p(weaker) 0.29], [male (4/1): not assessable], [not assessable (a cell \< 3 donors): +0.65; detectable ≥ 2.6],
    [farrell2025\_C04 (adapted)], [APOE, Microglia, DSAD vs EOAD], [direction only], [PMI], [≥ median (4/3): direction only; random 0.00 reproduce, p(weaker) 0.62], [\< median (4/1): not assessable], [not assessable (a cell \< 3 donors): +0.38; detectable ≥ 1.9],
    [farrell2025\_C04 (adapted)], [APOE, Microglia, DSAD vs EOAD], [direction only], [Sex], [female (4/3): direction only; random 0.00 reproduce, p(weaker) 0.61], [male (4/1): not assessable], [not assessable (a cell \< 3 donors): +0.27; detectable ≥ 2.2],
    [farrell2025\_C05 (adapted)], [APOE, Astrocyte, DSAD vs control], [not reproduced], [PMI], [≥ median (4/1): not assessable], [\< median (4/3): direction only; random 0.00 reproduce, p(weaker) 0.68], [not assessable (a cell \< 3 donors): −0.36; detectable ≥ 2.3],
    [farrell2025\_C05 (adapted)], [APOE, Astrocyte, DSAD vs control], [not reproduced], [Sex], [female (4/1): not assessable], [male (4/3): direction only; random 0.00 reproduce, p(weaker) 0.91], [not assessable (a cell \< 3 donors): +2.01; detectable ≥ 2.5],
    [rodriguez2025\_C02], [FBN2, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −0.06; detectable ≥ 1.4],
    [rodriguez2025\_C04], [SPRY4-AS1, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): +0.13; detectable ≥ 2.2],
    [rodriguez2025\_C05], [FGF1, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −1.00; detectable ≥ 1.6],
    [rodriguez2025\_C06], [RELN, Excitatory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): +0.43; detectable ≥ 5.4],
    [rodriguez2025\_C07], [SNX31, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −0.19; detectable ≥ 3.1],
    [rodriguez2025\_C08], [SNX31, Excitatory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −0.17; detectable ≥ 2.8],
    [rodriguez2025\_C10], [ENC1, Inh\_s0, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [not assessable (a cell \< 3 donors): −1.00; detectable ≥ 1.6],
    [chia2025\_C03], [MSR1, Microglia, DLB vs control], [direction only; †S6 striatal tissue in DLB/PDD donors], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [not assessable (a cell \< 3 donors): −3.08; detectable ≥ 3.7],
    [estrella2026\_C01], [HSPA1A, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.01 reproduce, p(weaker) 0.38], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +2.83; detectable ≥ 7.8],
    [estrella2026\_C01], [HSPA1A, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.09 reproduce, p(weaker) 0.76], [not estimable (no donor in a cell)],
    [estrella2026\_C01], [HSPA1A, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.95], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.21], [−2.12 (p 0.15; BH 0.93; detectable ≥ 4.1)],
    [estrella2026\_C02], [HSPA1B, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.37], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +3.03; detectable ≥ 8.1],
    [estrella2026\_C02], [HSPA1B, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.05 reproduce, p(weaker) 0.81], [not estimable (no donor in a cell)],
    [estrella2026\_C02], [HSPA1B, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.00 reproduce, p(weaker) 0.99], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.13], [−2.28 (p 0.13; BH 0.93; detectable ≥ 4.2)],
    [estrella2026\_C03], [HSPH1, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.04 reproduce, p(weaker) 0.48], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +1.47; detectable ≥ 5.9],
    [estrella2026\_C03], [HSPH1, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.14 reproduce, p(weaker) 0.86], [not estimable (no donor in a cell)],
    [estrella2026\_C03], [HSPH1, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.03 reproduce, p(weaker) 0.77], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.48], [−0.55 (p 0.66; BH 0.93; detectable ≥ 3.5)],
    [estrella2026\_C04], [HSP90AA1, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.09 reproduce, p(weaker) 0.31], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +1.06; detectable ≥ 4.6],
    [estrella2026\_C04], [HSP90AA1, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.14 reproduce, p(weaker) 0.89], [not estimable (no donor in a cell)],
    [estrella2026\_C04], [HSP90AA1, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.03 reproduce, p(weaker) 0.85], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.15], [−1.09 (p 0.28; BH 0.93; detectable ≥ 2.8)],
    [estrella2026\_C05], [RPS11, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.05 reproduce, p(weaker) 0.33], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.04; detectable ≥ 1.9],
    [estrella2026\_C05], [RPS11, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.04 reproduce, p(weaker) 0.42], [not estimable (no donor in a cell)],
    [estrella2026\_C05], [RPS11, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.03 reproduce, p(weaker) 0.40], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.54], [+0.29 (p 0.53; BH 0.93; detectable ≥ 1.3)],
    [estrella2026\_C06], [RPS13, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.34], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.41; detectable ≥ 2.5],
    [estrella2026\_C06], [RPS13, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.01 reproduce, p(weaker) 0.13], [not estimable (no donor in a cell)],
    [estrella2026\_C06], [RPS13, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.41], [male (6/3): direction only; random 0.02 reproduce, p(weaker) 0.53], [+0.25 (p 0.69; BH 0.93; detectable ≥ 1.7)],
    [estrella2026\_C07], [RPS27, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.04 reproduce, p(weaker) 0.21], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.51; detectable ≥ 2.8],
    [estrella2026\_C07], [RPS27, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.06 reproduce, p(weaker) 0.19], [not estimable (no donor in a cell)],
    [estrella2026\_C07], [RPS27, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.69], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.33], [+0.13 (p 0.85; BH 0.93; detectable ≥ 1.9)],
    [estrella2026\_C08], [RPS27A, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.35], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.34; detectable ≥ 2.6],
    [estrella2026\_C08], [RPS27A, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.23], [not estimable (no donor in a cell)],
    [estrella2026\_C08], [RPS27A, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.52], [male (6/3): direction only; random 0.02 reproduce, p(weaker) 0.45], [+0.17 (p 0.78; BH 0.93; detectable ≥ 1.8)],
    [estrella2026\_C09], [RPL3, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.38], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.22; detectable ≥ 2.5],
    [estrella2026\_C09], [RPL3, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.31], [not estimable (no donor in a cell)],
    [estrella2026\_C09], [RPL3, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.00 reproduce, p(weaker) 0.32], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.63], [+0.27 (p 0.65; BH 0.93; detectable ≥ 1.7)],
    [estrella2026\_C10], [RPL9, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.02 reproduce, p(weaker) 0.37], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.23; detectable ≥ 2.4],
    [estrella2026\_C10], [RPL9, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.04 reproduce, p(weaker) 0.17], [not estimable (no donor in a cell)],
    [estrella2026\_C10], [RPL9, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.35], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.58], [+0.21 (p 0.73; BH 0.93; detectable ≥ 1.7)],
    [estrella2026\_C11], [RPL23A, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.01 reproduce, p(weaker) 0.34], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.61; detectable ≥ 2.5],
    [estrella2026\_C11], [RPL23A, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.04 reproduce, p(weaker) 0.17], [not estimable (no donor in a cell)],
    [estrella2026\_C11], [RPL23A, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.43], [male (6/3): direction only; random 0.02 reproduce, p(weaker) 0.49], [+0.11 (p 0.86; BH 0.93; detectable ≥ 1.7)],
    [estrella2026\_C12], [RPL41, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.21], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +1.34; detectable ≥ 3.5],
    [estrella2026\_C12], [RPL41, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.18], [not estimable (no donor in a cell)],
    [estrella2026\_C12], [RPL41, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.70], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.36], [+0.01 (p 0.99; BH 0.99; detectable ≥ 2.3)],
    [estrella2026\_C13], [HLA-B, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.47], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.05; detectable ≥ 2.5],
    [estrella2026\_C13], [HLA-B, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.26], [not estimable (no donor in a cell)],
    [estrella2026\_C13], [HLA-B, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.00 reproduce, p(weaker) 0.54], [male (6/3): direction only; random 0.00 reproduce, p(weaker) 0.51], [+0.12 (p 0.85; BH 0.93; detectable ≥ 1.8)],
    [estrella2026\_C14], [CLDN5, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.01 reproduce, p(weaker) 0.21], [\< median (2/1): not assessable], [not assessable (a cell \< 3 donors): +0.82; detectable ≥ 1.8],
    [estrella2026\_C14], [CLDN5, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.49], [not estimable (no donor in a cell)],
    [estrella2026\_C14], [CLDN5, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.73], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.25], [−0.31 (p 0.50; BH 0.93; detectable ≥ 1.3)],
  )]
  , caption: [#strong[Table 7.5.] Claims: every tested claim in each flag that splits its study.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Half: case/control donors (state claims: donors), verdict in the half, share of 200 matched random subsets (same case and control numbers, drawn from all the claim's donors) that reproduce the claim, and p(weaker): the share of those subsets whose evidence for the claim is as weak as the half's or weaker (small: the half did worse than losing donors explains). Half order is alphabetical by level (female, male; ε4 carrier, no ε4; ≥ median, \< median). Interaction: difference in log2 fold change between the halves in a model of all the claim's donors (edgeR QL); p nominal, BH over the estimable interaction tests; 'weak': a flag-by-group cell has fewer than 3 donors. Claims reproduced in the full data first. Grubman 2019's tested claims do not appear: no flag split its six pooled libraries in B5's flag table. Table file: `analyses/report/tables/tab7-5_claims-headline.tsv`.

]
]
]
= 8. Synthesis (provisional)
<synthesis-provisional>
With every analysis in (two of them on interim results) and every one reviewed, the flag-by-finding matrix (Figure 0.1, Table 0.1) reads as follows.

- #strong[Across the analyses in, no metadata flag robustly changes a finding.] No flag-by-analysis cell of the four sensitivity analyses (cell populations, composition, differential expression, published claims) is 'matters' without a qualification; the 3 cells that had been 'matters' by an analysis's own rule were withdrawn on review, as cell-type mismatches, uncalibrated tests or instability on rerun (marked †). Each analysis could detect only large effects, so this means that no flag changes a finding by much, not that none changes it at all. For the embedding itself (B1), chemistry and region structure nuclei of the same donors inside GSE263468 in ALL: a property of the library design, not a change in a finding. Still to come: B2's unfinished pool or cell types and B4's unfinished pool or cell types.

- #strong[Which metadata matters.] For the embedding, donor and library dominate, and region and chemistry structure nuclei of the same donor inside GSE263468. Whether disease, sex, APOE, age or PMI structure it depends on the test and on how the library design is held: sex explains no variance in any object but is a local neighbourhood signal in one; AD explains variance beyond the null in one object only, where it cannot be separated from age, and shows in neighbourhoods only with custom's lighter integration (section 3). For composition, no flag robustly modifies the finding, at a power that sees only large modifications (section 5). For the published claims, the question cannot be answered (section 7).

- #strong[What is robust so far.] The lower GABAergic share in AD holds with every team's labels, in both pools and under every model B3 tried except study treated as random. The higher microglial share has the same direction everywhere but is weaker. No metadata-defined cluster carries AD, sex, APOE or age, though by chance few would be expected to.

- #strong[Where the teams' pipelines disagree.] Integration strength decides how much donor and disease structure remains in an embedding (section 3); labels change composition effect sizes in the smaller pool and GSE327289's microglia/astrocyte effect, but not the direction of the finding (section 5).

- #strong[Candidates, not findings.] The Lamp5 share of inhibitory neurons (B1, post hoc): not supported as a gain, relative sparing at most, and label-dependent (B3's re-estimate); the GFAP-high astrocyte shift (B1, B3 addendum), weak and unreplicated; the PMI-by-condition interaction for microglia (B3); GSE327289's opposite microglia/astrocyte effect (one study).

- #strong[The cell populations (B4, interim, excGSE263468 only).] Every "holds" stands after review: no flag detectably changes the overall partition or the neighbourhoods, kNN preservation being the informative measure. The one interim "changes" (age \< 72 y) was not stable on rerun and is not a result. In ALL, the library flags will change by construction, and B4 is fixing how they are judged before reading them.

= 9. Limitations
<limitations>
- #strong[Not blind, and after quality control.] See the summary. A composition difference that a team's annotation created would pass through every analysis unchanged.
- #strong[Power.] Most studies have few donors of a condition, and most flags vary inside one study at most. Null verdicts are statements about large effects only.
- #strong[Confounding with study.] Chemistry, region and sort are not separable from study in excGSE263468, and are separable in ALL only through GSE263468, where region, chemistry and age are themselves entangled with condition. In GSE327289 condition is entangled with sequencing batch (section 1).
- #strong[The condition definition] mixes pathological and clinical criteria across studies, and "control" includes low-pathology donors without a control diagnosis.
- #strong[Decisions made after results.] B3's revised rule and core-class threshold, B5's sensitivity analyses and B3's astrocyte test were set after earlier results were known; each section says which.
- #strong[Independent review.] B2: sound with corrections, three of them major; no "matters" verdict stands, and B2 is correcting (`analyses/review/B2_de_review.md`). B4: sound with corrections, every "holds" stands; B4 is applying the corrections (`analyses/review/B4_clustering_review.md`). B3 and B5: sound after correction (reviews `analyses/review/B3_composition_review.md`, `B5_claims_review.md`, with addenda). B1: corrected in versions 2 and 3 after its review and the follow-up (`analyses/review/B1_structure_review.md`, with addendum).
- #strong[What the design cannot see.] Anything below the broad cell classes for composition; any effect the teams' quality control removed; anything in the ClawBio ALL object, which did not exist.

= Appendix
<appendix>
== A. Build and provenance
<a.-build-and-provenance>
This report was built on 2026-11-13 15:20 UTC by `analyses/report/scripts/build_report.sh`, from the analyses' tables at the versions identified by checksum in the table below. Track B's repository was at commit a300f80 on branch `metadata-sensitivity` (2026-11-13 15:16); the report folder may hold changes not yet pushed there. Every number in the text, figures and tables is produced by a script from those tables; none is typed by hand. The log of Track B is `docs/log-track-b.md`, and each analysis keeps an `actions_reasons_log.txt` of every step and job.

#figure(
  align(center)[#table(
    columns: (13.04%, 32.61%, 54.35%),
    align: (auto,auto,auto,),
    table.header([Software], [Version], [Used for],),
    table.hline(),
    [Python], [3.12.13], [report scripts],
    [pandas], [3.1.1], [tables],
    [NumPy], [2.5.4], [tables],
    [matplotlib], [3.11.2], [figures],
    [pandoc], [3.9], [Markdown to HTML and to Typst (pypandoc\_binary)],
    [typst-py], [0.15.2], [Typst to PDF],
    [pypdf], [7.1.0], [PDF checks],
    [pypdfium2], [5.15.2], [PDF page rendering for checks],
    [Playwright], [1.65.1], [HTML check in a headless browser with the network blocked],
    [Platform], [macOS-27.2.1-arm64-arm-64bit], [where the report was built],
  )]
  , caption: [#strong[Table A.1.] Software used to build this report. The analyses' own software is listed in each analysis's `methods.md`.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Table file: `analyses/report/tables/tabA-1_software.tsv`.

]
#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (8.05%, 28.74%, 5.17%, 6.32%, 28.74%, 22.99%),
    align: (auto,auto,auto,auto,auto,auto,),
    table.header([Used in], [Input table], [SHA-256 (12)], [Modified (UTC)], [GitHub (branch:path)], [NEMO],),
    table.hline(),
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B1.tsv`], [8c7fc7b9dc0c], [2026-11-13 15:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B1.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B2.tsv`], [d9c71132877b], [2026-11-13 15:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B2.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B3.tsv`], [947baa71fa21], [2026-11-13 15:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B3.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B4.tsv`], [428346de9e88], [2026-11-13 15:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B4.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B5.tsv`], [aa237aacbe99], [2026-11-13 15:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B5.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/scripts/review_notes.tsv`], [e100bf33d294], [2026-11-13 15:15], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/review_notes.tsv`], [],
    [Table 1.1, Figure 1.1, Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5, Figure 3.1, Figure 3.2], [`analyses/metadata_structure/tables/donor_flags.tsv`], [2dfa51fd3b8c], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/donor_flags.tsv`], [`…/analyses/metadata_structure/tables/donor_flags.tsv`],
    [Table 1.1], [`analyses/metadata_structure/tables/object_keys.tsv`], [e421bca48dde], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/object_keys.tsv`], [`…/analyses/metadata_structure/tables/object_keys.tsv`],
    [Table 1.1], [`analyses/report/inputs/nemo_object_stat.tsv`], [e65dabe42014], [2026-11-13 13:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/nemo_object_stat.tsv`], [],
    [Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5], [`analyses/metadata_structure/tables/library_flags.tsv`], [3c5289466220], [2026-11-13 14:11], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/library_flags.tsv`], [`…/analyses/metadata_structure/tables/library_flags.tsv`],
    [Table 1.2], [`analyses/metadata_structure/tables/metadata_inventory.tsv`], [c88ceb72294c], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/metadata_inventory.tsv`], [`…/analyses/metadata_structure/tables/metadata_inventory.tsv`],
    [Table 1.3], [`analyses/metadata_structure/tables/flag_medians.json`], [58e10a53c192], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_medians.json`], [`…/analyses/metadata_structure/tables/flag_medians.json`],
    [Figure 1.2, Table 1.4], [`analyses/metadata_structure/tables/flag_donor_counts.tsv`], [2c419b4eb178], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_donor_counts.tsv`], [`…/analyses/metadata_structure/tables/flag_donor_counts.tsv`],
    [Table 2.1], [`analyses/report/scripts/analyses.json`], [a10d9a9b9d13], [2026-11-13 15:15], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/analyses.json`], [],
    [Figure 3.1, Table 3.1], [`analyses/metadata_structure/tables/covariate_ranking.tsv`], [15a68b47ba36], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/covariate_ranking.tsv`], [`…/analyses/metadata_structure/tables/covariate_ranking.tsv`],
    [Figure 3.1, Table 3.1], [`analyses/metadata_structure/tables/covariate_ranking_wide.tsv`], [28410d636e72], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/covariate_ranking_wide.tsv`], [`…/analyses/metadata_structure/tables/covariate_ranking_wide.tsv`],
    [Figure 3.1, Table 3.1], [`analyses/metadata_structure/tables/design_null_r2.tsv`], [353487ecb0f7], [2026-11-13 14:28], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/design_null_r2.tsv`], [`…/analyses/metadata_structure/tables/design_null_r2.tsv`],
    [Figure 3.2], [`analyses/metadata_structure/tables/design_null_neighbours.tsv`], [a09ca12d5adc], [2026-11-13 14:28], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/design_null_neighbours.tsv`], [`…/analyses/metadata_structure/tables/design_null_neighbours.tsv`],
    [Figure 3.2], [`analyses/metadata_structure/tables/neighbour_enrichment_all_edges.tsv`], [6ce55af18237], [2026-11-13 14:28], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/neighbour_enrichment_all_edges.tsv`], [`…/analyses/metadata_structure/tables/neighbour_enrichment_all_edges.tsv`],
    [Figure 3.3], [`analyses/metadata_structure/tables/cluster_composition_all.tsv`], [0d308149fec9], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/cluster_composition_all.tsv`], [`…/analyses/metadata_structure/tables/cluster_composition_all.tsv`],
    [Figure 3.3, Table 3.2], [`analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`], [ad47c1be0138], [2026-11-13 14:28], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`], [`…/analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`],
    [Table 3.3], [`analyses/metadata_structure/tables/cross_team_agreement.tsv`], [61e7b240ed95], [2026-11-13 13:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/cross_team_agreement.tsv`], [`…/analyses/metadata_structure/tables/cross_team_agreement.tsv`],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_clawbio.parquet`], [cf7cc0bddc6f], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_clawbio.parquet`], [],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_custom.parquet`], [db3409433fad], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_custom.parquet`], [],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_fable.parquet`], [a89ee46d88ba], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_fable.parquet`], [],
    [Table 4.1, Figure 4.1, Figure 4.2, Figure 4.3], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/headline.tsv`], [b5fb2807c5d1], [2026-11-13 14:30], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/headline.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/headline.tsv`],
    [Table 4.1, Figure 4.1, Figure 4.2, Figure 4.3], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/headline.tsv`], [26272f54b380], [2026-11-13 14:29], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/headline.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/headline.tsv`],
    [Table 4.1], [`analyses/review/B4_checks/out/c6_pvalue_resolution.txt`], [d03ab77261cb], [2026-11-13 14:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_checks/out/c6_pvalue_resolution.txt`], [`…/analyses/review/B4_checks/out/c6_pvalue_resolution.txt`],
    [Table 4.1], [`analyses/review/B4_checks/out/c7_rerun_summary.txt`], [71325bd0185a], [2026-11-13 14:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_checks/out/c7_rerun_summary.txt`], [`…/analyses/review/B4_checks/out/c7_rerun_summary.txt`],
    [Table 4.1], [`analyses/review/B4_checks/out/out_EXC_custom_cluster_screen.tsv`], [b06cb02284aa], [2026-11-13 14:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_checks/out/out_EXC_custom_cluster_screen.tsv`], [`…/analyses/review/B4_checks/out/out_EXC_custom_cluster_screen.tsv`],
    [Table 4.1], [`analyses/review/B4_checks/out/out_EXC_custom_headline_recomputed.tsv`], [d0801b5a0583], [2026-11-13 14:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_checks/out/out_EXC_custom_headline_recomputed.tsv`], [`…/analyses/review/B4_checks/out/out_EXC_custom_headline_recomputed.tsv`],
    [Table 4.1], [`analyses/review/B4_checks/out/out_EXC_custom_pvalue_resolution.tsv`], [9240af3a7809], [2026-11-13 14:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_checks/out/out_EXC_custom_pvalue_resolution.tsv`], [`…/analyses/review/B4_checks/out/out_EXC_custom_pvalue_resolution.tsv`],
    [Table 4.1], [`analyses/review/B4_checks/out/out_ami_sensitivity_female.tsv`], [852fa8ac60fa], [2026-11-13 14:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_checks/out/out_ami_sensitivity_female.tsv`], [`…/analyses/review/B4_checks/out/out_ami_sensitivity_female.tsv`],
    [Table 4.1], [`analyses/review/B4_checks/out/out_rerun_summary.tsv`], [546e09b936fe], [2026-11-13 14:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_checks/out/out_rerun_summary.tsv`], [`…/analyses/review/B4_checks/out/out_rerun_summary.tsv`],
    [Table 4.1], [`analyses/review/B4_clustering_review.md`], [0b9cac8db610], [2026-11-13 15:03], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B4_clustering_review.md`], [`…/analyses/review/B4_clustering_review.md`],
    [Figure 4.1], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/all_runs.tsv`], [555982fbaaa0], [2026-11-13 14:30], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/all_runs.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/all_runs.tsv`],
    [Figure 4.1], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/all_runs.tsv`], [8e2be87cbc55], [2026-11-13 14:29], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/all_runs.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/all_runs.tsv`],
    [Figure 4.1], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling.tsv`], [5535ed860f93], [2026-11-13 14:29], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/cluster_recovery.tsv`], [06204068ba1f], [2026-11-13 14:30], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/cluster_recovery.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/cluster_recovery.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/reference_clusters.tsv`], [3ae60cdf0f9c], [2026-11-13 14:30], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/reference_clusters.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/reference_clusters.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/cluster_recovery.tsv`], [601b14738b26], [2026-11-13 14:29], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/cluster_recovery.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/cluster_recovery.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/reference_clusters.tsv`], [2b7e3ca57c00], [2026-11-13 14:29], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/reference_clusters.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/reference_clusters.tsv`],
    [Figure 4.3], [`analyses/report/inputs/b4_layouts/EXC_custom.parquet`], [f8384f380abe], [2026-11-13 14:46], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b4_layouts/EXC_custom.parquet`], [],
    [Figure 5.1], [`analyses/metadata_sensitivity_composition/tables/corr_full.tsv`], [8698db900f5d], [2026-11-13 13:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/corr_full.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/corr_full.tsv`],
    [Figure 5.1], [`analyses/metadata_sensitivity_composition/tables/corr_meta.tsv`], [fa68383fe5d3], [2026-11-13 13:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/corr_meta.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/corr_meta.tsv`],
    [Figure 5.2, Table 5.1, Figure 5.3, Figure 5.4, Table A.3], [`analyses/metadata_sensitivity_composition/tables/corr_verdicts.tsv`], [95e68640233e], [2026-11-13 13:52], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/corr_verdicts.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/corr_verdicts.tsv`],
    [Table 5.2], [`analyses/metadata_sensitivity_composition/tables/corr_robustness.tsv`], [278a5beef083], [2026-11-13 13:52], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/corr_robustness.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/corr_robustness.tsv`],
    [Figure 5.5], [`analyses/metadata_sensitivity_composition/tables/corr_gse327289.tsv`], [4f6d69470b05], [2026-11-13 13:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/corr_gse327289.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/corr_gse327289.tsv`],
    [Figure 5.5], [`analyses/metadata_sensitivity_composition/tables/neun_paired.tsv`], [4903c07b7192], [2026-11-13 13:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/neun_paired.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/neun_paired.tsv`],
    [Table 5.3], [`analyses/metadata_sensitivity_composition/tables/corr_labelling.tsv`], [c29af8971643], [2026-11-13 13:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/corr_labelling.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/corr_labelling.tsv`],
    [Table 5.4], [`analyses/metadata_sensitivity_composition/tables/core_units_per_analysis.tsv`], [a5a5972da7b3], [2026-11-13 13:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/core_units_per_analysis.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/core_units_per_analysis.tsv`],
    [Table 5.5], [`analyses/metadata_sensitivity_composition/tables/astro_checks.tsv`], [00ca5bf52263], [2026-11-13 14:08], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/astro_checks.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/astro_checks.tsv`],
    [Table 5.5], [`analyses/metadata_sensitivity_composition/tables/astro_models.tsv`], [e383a3fce97b], [2026-11-13 13:40], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/astro_models.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/astro_models.tsv`],
    [Table 5.5], [`analyses/review/B1_checks/astro_per_donor_both_teams.tsv`], [091a96a20eaa], [2026-11-13 13:54], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B1_checks/astro_per_donor_both_teams.tsv`], [`…/analyses/review/B1_checks/astro_per_donor_both_teams.tsv`],
    [Table 5.6], [`analyses/metadata_sensitivity_composition/tables/lamp5_full.tsv`], [2971a0935603], [2026-11-13 14:33], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/tables/lamp5_full.tsv`], [`…/analyses/metadata_sensitivity_composition/tables/lamp5_full.tsv`],
    [Figure 6.1], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/full_de_all.tsv`], [8b290e3b1731], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/full_de_all.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/full_de_all.tsv`],
    [Figure 6.1], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/full_de_exc.tsv`], [f919750e0adc], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/full_de_exc.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/full_de_exc.tsv`],
    [Figure 6.2, Table 6.1], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/README.md`], [1286266756ff], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/README.md`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/README.md`],
    [Figure 6.2, Table 6.1, Figure 6.3, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/verdicts_all.tsv`], [615959c8f2ff], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/verdicts_all.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/verdicts_all.tsv`],
    [Figure 6.2, Table 6.1, Figure 6.3, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/verdicts_exc.tsv`], [22cfdddd8aa1], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/verdicts_exc.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/verdicts_exc.tsv`],
    [Figure 6.2, Table 6.1, Figure 6.3, Figure 6.4, Table A.4], [`analyses/review/B2_de_review.md`], [22adf83f0c54], [2026-11-13 15:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B2_de_review.md`], [`…/analyses/review/B2_de_review.md`],
    [Table 6.1], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/crosstabs_all.tsv`], [f7b846ee2a83], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/crosstabs_all.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/crosstabs_all.tsv`],
    [Table 6.1], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/crosstabs_exc.tsv`], [cf16f6a98e7c], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/crosstabs_exc.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/crosstabs_exc.tsv`],
    [Table 6.1, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/interactions_all.tsv`], [35500e9d4563], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/interactions_all.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/interactions_all.tsv`],
    [Table 6.1, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/interactions_exc.tsv`], [2fb532abd190], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/interactions_exc.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/interactions_exc.tsv`],
    [Table 6.1, Figure 6.3], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/subsets_all.tsv`], [7099a655f39c], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/subsets_all.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/subsets_all.tsv`],
    [Table 6.1, Figure 6.3], [`analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/subsets_exc.tsv`], [8f1f074f862f], [2026-11-13 15:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/subsets_exc.tsv`], [`…/analyses/metadata_sensitivity_de/superseded/v1_interim_1450/tables/subsets_exc.tsv`],
    [Figure 7.1, Table 7.1, Figure 7.2, Table 7.5], [`analyses/metadata_sensitivity_claims/tables/claims_by_half.tsv`], [f4ba87d4e3e6], [2026-11-13 14:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/tables/claims_by_half.tsv`], [`…/analyses/metadata_sensitivity_claims/tables/claims_by_half.tsv`],
    [Figure 7.1, Table 7.1, Figure 7.2, Table 7.3, Table 7.4, Table 7.5], [`analyses/metadata_sensitivity_claims/tables/claims_full_data.tsv`], [0b9ca7746a6b], [2026-11-13 14:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/tables/claims_full_data.tsv`], [`…/analyses/metadata_sensitivity_claims/tables/claims_full_data.tsv`],
    [Table 7.1], [`analyses/metadata_sensitivity_claims/tables/summary_by_study.tsv`], [63026815a00f], [2026-11-13 14:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/tables/summary_by_study.tsv`], [`…/analyses/metadata_sensitivity_claims/tables/summary_by_study.tsv`],
    [Table 7.2], [`analyses/metadata_sensitivity_claims/report.md`], [d43ec1a09091], [2026-11-13 14:13], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/report.md`], [`…/analyses/metadata_sensitivity_claims/report.md`],
    [Table 7.2], [`analyses/metadata_sensitivity_claims/tables/counts_side_by_side_v2.tsv`], [55b8a6bde7b5], [2026-11-13 14:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/tables/counts_side_by_side_v2.tsv`], [`…/analyses/metadata_sensitivity_claims/tables/counts_side_by_side_v2.tsv`],
    [Table 7.3], [`analyses/metadata_sensitivity_claims/tables/sensitivity_chia_striatal_v3.tsv`], [a1c16f25c7f3], [2026-11-13 14:13], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/tables/sensitivity_chia_striatal_v3.tsv`], [`…/analyses/metadata_sensitivity_claims/tables/sensitivity_chia_striatal_v3.tsv`],
    [Table 7.4], [`analyses/metadata_sensitivity_claims/tables/claim_mapping.tsv`], [8580285ac066], [2026-11-13 14:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/tables/claim_mapping.tsv`], [`…/analyses/metadata_sensitivity_claims/tables/claim_mapping.tsv`],
    [Table 7.5], [`analyses/metadata_sensitivity_claims/tables/claims_interactions.tsv`], [a35fa28f917c], [2026-11-13 14:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/tables/claims_interactions.tsv`], [`…/analyses/metadata_sensitivity_claims/tables/claims_interactions.tsv`],
    [Table A.1], [`analyses/report/scripts/requirements.txt`], [3aa2863e16f3], [2026-11-13 13:26], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/requirements.txt`], [],
  )]
  , caption: [#strong[Table A.2.] Every table behind every figure and table of this report.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Local paths are relative to the package root (`cdc26-sort-audit/`). GitHub: repository `FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot`, branch `metadata-sensitivity`, where the Track B package is pushed by `tools/push_track_b.sh` (only files under 5 MB). NEMO: `…/analyses/` stands for `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/`\; the analyses keep the same `tables/` there, and larger tables only there. The checksum identifies the version read for this build. Each report table's own file is named under that table. Table file: `analyses/report/tables/tabA-2_sources.tsv`.

]
]
]
#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (8.27%, 19.55%, 10.53%, 18.05%, 10.53%, 6.02%, 27.07%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Class], [Interaction log2 \[95% CI\]], [q within · pool-wide], [Detectable], [Verdict (custom; fable5.1; ClawBio)],),
    table.hline(),
    [excGSE263468], [Sex], [Glutamatergic], [+0.37 \[−0.92, +1.67\]], [0.67 · 0.71], [1.83], [no detectable effect (all three)],
    [excGSE263468], [Sex], [GABAergic], [−0.77 \[−2.02, +0.47\]], [0.61 · 0.56], [1.76], [no detectable effect (all three)],
    [excGSE263468], [Sex], [Astrocyte], [+0.13 \[−1.36, +1.62\]], [0.86 · 0.91], [2.11], [no detectable effect (all three)],
    [excGSE263468], [Sex], [Oligodendrocyte], [−0.87 \[−2.57, +0.84\]], [0.61 · 0.57], [2.41], [no detectable effect (all three)],
    [excGSE263468], [Sex], [OPC], [+0.54 \[−0.21, +1.30\]], [0.61 · 0.50], [1.08], [no detectable effect (all three)],
    [excGSE263468], [Sex], [Microglia (+PVM)], [+0.59 \[−0.83, +2.01\]], [0.61 · 0.63], [2.01], [no detectable effect (all three)],
    [excGSE263468], [Chemistry], [all six], [], [], [], [not separable (all three)],
    [excGSE263468], [Region], [all six], [], [], [], [not separable (all three)],
    [excGSE263468], [APOE4], [all six], [], [], [], [not separable (all three)],
    [excGSE263468], [Age (continuous)], [Glutamatergic], [+0.36 \[−0.91, +1.63\]], [0.58 · 0.71], [1.79], [no detectable effect (all three)],
    [excGSE263468], [Age (continuous)], [GABAergic], [+0.70 \[−0.48, +1.88\]], [0.58 · 0.56], [1.67], [no detectable effect (all three)],
    [excGSE263468], [Age (continuous)], [Astrocyte], [+0.81 \[−1.10, +2.72\]], [0.58 · 0.63], [2.69], [no detectable effect (all three)],
    [excGSE263468], [Age (continuous)], [Oligodendrocyte], [−0.81 \[−2.61, +0.99\]], [0.58 · 0.61], [2.54], [no detectable effect (all three)],
    [excGSE263468], [Age (continuous)], [OPC], [+0.26 \[−0.71, +1.22\]], [0.58 · 0.71], [1.36], [no detectable effect (all three)],
    [excGSE263468], [Age (continuous)], [Microglia (+PVM)], [−1.32 \[−3.13, +0.49\]], [0.58 · 0.50], [2.55], [no detectable effect (all three)],
    [excGSE263468], [PMI (continuous)], [Glutamatergic], [−0.88 \[−3.20, +1.43\]], [0.52 · 0.65], [3.26], [no detectable effect (all three)],
    [excGSE263468], [PMI (continuous)], [GABAergic], [−1.68 \[−3.59, +0.24\]], [0.17 · 0.43], [2.70], [no detectable effect (all three)],
    [excGSE263468], [PMI (continuous)], [Astrocyte], [−1.47 \[−4.00, +1.06\]], [0.36 · 0.56], [3.57], [no detectable effect (all three)],
    [excGSE263468], [PMI (continuous)], [Oligodendrocyte], [+0.91 \[−2.55, +4.36\]], [0.59 · 0.71], [4.87], [no detectable effect (all three)],
    [excGSE263468], [PMI (continuous)], [OPC], [−1.38 \[−2.85, +0.09\]], [0.17 · 0.38], [2.07], [no detectable effect (all three)],
    [excGSE263468], [PMI (continuous)], [Microglia (+PVM)], [+4.50 \[+2.11, +6.90\]], [0.006 · 0.018], [3.38], [matters; candidate; candidate],
    [excGSE263468], [Study left out: GSE138852], [Glutamatergic], [+2.47 \[+1.06, +3.89\]], [0.005 · 0.018], [2.01], [matters; no detectable effect; no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [GABAergic], [−0.21 \[−1.46, +1.04\]], [0.74 · 0.83], [1.78], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852], [Astrocyte], [−0.97 \[−2.23, +0.29\]], [0.26 · 0.50], [1.80], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852], [Oligodendrocyte], [+0.83 \[−0.63, +2.29\]], [0.38 · 0.56], [2.09], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852], [OPC], [−0.58 \[−1.71, +0.56\]], [0.38 · 0.57], [1.62], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852], [Microglia (+PVM)], [−1.55 \[−2.91, −0.19\]], [0.078 · 0.29], [1.94], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE243292], [all six], [], [], [], [not assessable (all three)],
    [excGSE263468], [Study left out: GSE284141], [Glutamatergic], [−0.29 \[−1.56, +0.98\]], [0.91 · 0.75], [1.80], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141], [GABAergic], [+0.94 \[−0.04, +1.92\]], [0.35 · 0.38], [1.40], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141], [Astrocyte], [+0.06 \[−0.98, +1.10\]], [0.91 · 0.91], [1.48], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141], [Oligodendrocyte], [−0.42 \[−1.64, +0.80\]], [0.91 · 0.68], [1.74], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141], [OPC], [−0.46 \[−1.35, +0.44\]], [0.91 · 0.57], [1.27], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141], [Microglia (+PVM)], [+0.17 \[−0.99, +1.32\]], [0.91 · 0.84], [1.64], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE287652], [all six], [], [], [], [not assessable (all three)],
    [excGSE263468], [Study left out: GSE303823], [Glutamatergic], [−1.48 \[−2.84, −0.13\]], [0.20 · 0.29], [1.93], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823], [GABAergic], [−0.64 \[−1.76, +0.48\]], [0.39 · 0.56], [1.60], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823], [Astrocyte], [−0.07 \[−1.23, +1.09\]], [0.91 · 0.91], [1.65], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823], [Oligodendrocyte], [+1.10 \[−0.23, +2.43\]], [0.31 · 0.47], [1.89], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823], [OPC], [+0.64 \[−0.37, +1.65\]], [0.39 · 0.56], [1.44], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823], [Microglia (+PVM)], [+0.45 \[−0.83, +1.73\]], [0.58 · 0.68], [1.82], [no detectable effect (all three)],
    [ALL], [Sex], [Glutamatergic], [+0.66 \[−0.21, +1.53\]], [0.40 · 0.50], [1.23], [no detectable effect (all three)],
    [ALL], [Sex], [GABAergic], [−0.14 \[−0.84, +0.56\]], [0.68 · 0.86], [1.00], [no detectable effect (all three)],
    [ALL], [Sex], [Astrocyte], [+0.39 \[−0.54, +1.31\]], [0.68 · 0.77], [1.32], [no detectable effect (all three)],
    [ALL], [Sex], [Oligodendrocyte], [−0.86 \[−1.96, +0.25\]], [0.40 · 0.50], [1.58], [no detectable effect (all three)],
    [ALL], [Sex], [OPC], [+0.16 \[−0.30, +0.63\]], [0.68 · 0.77], [0.66], [no detectable effect (all three)],
    [ALL], [Sex], [Microglia (+PVM)], [−0.21 \[−1.13, +0.71\]], [0.68 · 0.86], [1.31], [no detectable effect (all three)],
    [ALL], [Chemistry], [Glutamatergic], [+0.54 \[−0.41, +1.49\]], [0.46 · 0.67], [1.35], [no detectable effect (all three)],
    [ALL], [Chemistry], [GABAergic], [+0.95 \[+0.22, +1.68\]], [0.073 · 0.36], [1.03], [no detectable effect (all three)],
    [ALL], [Chemistry], [Astrocyte], [−0.26 \[−1.30, +0.78\]], [0.62 · 0.86], [1.48], [no detectable effect (all three)],
    [ALL], [Chemistry], [Oligodendrocyte], [−0.46 \[−1.67, +0.76\]], [0.54 · 0.77], [1.73], [no detectable effect (all three)],
    [ALL], [Chemistry], [OPC], [+0.38 \[−0.36, +1.12\]], [0.46 · 0.70], [1.05], [no detectable effect (all three)],
    [ALL], [Chemistry], [Microglia (+PVM)], [−1.16 \[−2.39, +0.07\]], [0.19 · 0.50], [1.75], [no detectable effect (all three)],
    [ALL], [Region], [Glutamatergic], [+0.01 \[−0.84, +0.85\]], [0.99 · 0.99], [1.21], [no detectable effect (all three)],
    [ALL], [Region], [GABAergic], [−0.24 \[−0.96, +0.48\]], [0.60 · 0.77], [1.02], [no detectable effect (all three)],
    [ALL], [Region], [Astrocyte], [−0.32 \[−1.20, +0.55\]], [0.60 · 0.77], [1.24], [no detectable effect (all three)],
    [ALL], [Region], [Oligodendrocyte], [+0.38 \[−0.66, +1.41\]], [0.60 · 0.77], [1.48], [no detectable effect (all three)],
    [ALL], [Region], [OPC], [−0.43 \[−1.06, +0.21\]], [0.60 · 0.55], [0.90], [no detectable effect (all three)],
    [ALL], [Region], [Microglia (+PVM)], [+0.61 \[−0.46, +1.67\]], [0.60 · 0.67], [1.52], [no detectable effect (all three)],
    [ALL], [APOE4], [Glutamatergic], [−0.06 \[−1.14, +1.02\]], [0.90 · 0.97], [1.53], [no detectable effect (all three)],
    [ALL], [APOE4], [GABAergic], [−0.44 \[−1.30, +0.43\]], [0.90 · 0.70], [1.22], [no detectable effect (all three)],
    [ALL], [APOE4], [Astrocyte], [−0.13 \[−1.25, +0.98\]], [0.90 · 0.92], [1.58], [no detectable effect (all three)],
    [ALL], [APOE4], [Oligodendrocyte], [+0.69 \[−0.69, +2.07\]], [0.90 · 0.70], [1.96], [no detectable effect (all three)],
    [ALL], [APOE4], [OPC], [+0.20 \[−0.56, +0.95\]], [0.90 · 0.86], [1.07], [no detectable effect (all three)],
    [ALL], [APOE4], [Microglia (+PVM)], [−0.25 \[−1.49, +0.99\]], [0.90 · 0.86], [1.76], [no detectable effect (all three)],
    [ALL], [Age (continuous)], [Glutamatergic], [+0.04 \[−0.42, +0.49\]], [0.89 · 0.97], [0.64], [no detectable effect (all three)],
    [ALL], [Age (continuous)], [GABAergic], [+0.05 \[−0.32, +0.41\]], [0.89 · 0.92], [0.52], [no detectable effect (all three)],
    [ALL], [Age (continuous)], [Astrocyte], [−0.14 \[−0.70, +0.42\]], [0.89 · 0.86], [0.80], [no detectable effect (all three)],
    [ALL], [Age (continuous)], [Oligodendrocyte], [+0.08 \[−0.55, +0.71\]], [0.89 · 0.92], [0.90], [no detectable effect (all three)],
    [ALL], [Age (continuous)], [OPC], [−0.06 \[−0.33, +0.22\]], [0.89 · 0.86], [0.39], [no detectable effect (all three)],
    [ALL], [Age (continuous)], [Microglia (+PVM)], [+0.04 \[−0.54, +0.62\]], [0.89 · 0.97], [0.82], [no detectable effect (all three)],
    [ALL], [PMI (continuous)], [Glutamatergic], [−0.42 \[−0.80, −0.03\]], [0.075 · 0.45], [0.55], [no detectable effect (all three)],
    [ALL], [PMI (continuous)], [GABAergic], [−0.26 \[−0.58, +0.06\]], [0.13 · 0.50], [0.45], [no detectable effect (all three)],
    [ALL], [PMI (continuous)], [Astrocyte], [−0.32 \[−0.67, +0.04\]], [0.12 · 0.50], [0.51], [no detectable effect (all three)],
    [ALL], [PMI (continuous)], [Oligodendrocyte], [+0.55 \[+0.03, +1.07\]], [0.075 · 0.45], [0.74], [no detectable effect (all three)],
    [ALL], [PMI (continuous)], [OPC], [−0.18 \[−0.44, +0.07\]], [0.15 · 0.54], [0.36], [no detectable effect (all three)],
    [ALL], [PMI (continuous)], [Microglia (+PVM)], [+0.62 \[+0.16, +1.08\]], [0.057 · 0.36], [0.66], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852], [Glutamatergic], [+1.01 \[−0.23, +2.25\]], [0.35 · 0.50], [1.77], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852], [GABAergic], [−0.40 \[−1.46, +0.65\]], [0.47 · 0.77], [1.50], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852], [Astrocyte], [−0.80 \[−1.96, +0.36\]], [0.35 · 0.55], [1.65], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852], [Oligodendrocyte], [+1.01 \[−0.43, +2.45\]], [0.35 · 0.55], [2.05], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852], [OPC], [−0.36 \[−1.21, +0.49\]], [0.47 · 0.77], [1.21], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852], [Microglia (+PVM)], [−0.47 \[−1.75, +0.82\]], [0.47 · 0.77], [1.83], [no detectable effect (all three)],
    [ALL], [Study left out: GSE243292], [all six], [], [], [], [not assessable (all three)],
    [ALL], [Study left out: GSE263468], [Glutamatergic], [+0.27 \[−0.48, +1.02\]], [0.71 · 0.77], [1.07], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468], [GABAergic], [+0.34 \[−0.28, +0.97\]], [0.71 · 0.70], [0.90], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468], [Astrocyte], [+0.17 \[−0.53, +0.87\]], [0.75 · 0.86], [1.00], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468], [Oligodendrocyte], [+0.04 \[−0.83, +0.91\]], [0.93 · 0.98], [1.25], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468], [OPC], [−0.23 \[−0.74, +0.28\]], [0.71 · 0.77], [0.73], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468], [Microglia (+PVM)], [−0.59 \[−1.36, +0.17\]], [0.71 · 0.50], [1.09], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141], [Glutamatergic], [−0.03 \[−0.97, +0.92\]], [0.98 · 0.99], [1.35], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141], [GABAergic], [+0.68 \[−0.10, +1.46\]], [0.52 · 0.50], [1.11], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141], [Astrocyte], [−0.01 \[−0.89, +0.87\]], [0.98 · 0.99], [1.25], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141], [Oligodendrocyte], [−0.44 \[−1.53, +0.65\]], [0.98 · 0.77], [1.55], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141], [OPC], [−0.08 \[−0.72, +0.56\]], [0.98 · 0.92], [0.91], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141], [Microglia (+PVM)], [−0.12 \[−1.09, +0.85\]], [0.98 · 0.92], [1.38], [no detectable effect (all three)],
    [ALL], [Study left out: GSE287652], [all six], [], [], [], [not assessable (all three)],
    [ALL], [Study left out: GSE303823], [Glutamatergic], [−1.26 \[−2.33, −0.18\]], [0.14 · 0.45], [1.53], [no detectable effect; candidate; no detectable effect],
    [ALL], [Study left out: GSE303823], [GABAergic], [−0.80 \[−1.71, +0.12\]], [0.18 · 0.50], [1.30], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823], [Astrocyte], [−0.23 \[−1.26, +0.80\]], [0.66 · 0.86], [1.47], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823], [Oligodendrocyte], [+0.81 \[−0.47, +2.08\]], [0.25 · 0.61], [1.82], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823], [OPC], [+0.58 \[−0.16, +1.32\]], [0.18 · 0.50], [1.05], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823], [Microglia (+PVM)], [+0.90 \[−0.23, +2.02\]], [0.18 · 0.50], [1.60], [no detectable effect (all three)],
  )]
  , caption: [#strong[Table A.3.] Composition: every flag and core class, within-study interaction with the custom labels, verdicts with all three (B3 version 2).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Interaction: within-study flag-by-condition coefficient, log2, 95% moderated-t interval; sign as in the interaction figures. Detectable: interaction detectable with 80% power at α = 0.05. Rows of flags that are not separable or not assessable for every class are collapsed. Table file: `analyses/report/tables/tabA-3_comp-full-table.tsv`.

]
]
]
#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (5.56%, 10%, 7.78%, 18.89%, 18.89%, 18.89%, 6.67%, 13.33%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Class], [Half 1 (or the data without the study)], [Half 2], [Interaction], [Half against half, r (perm. P)], [Verdict],),
    table.hline(),
    [excGSE263468], [Sex], [Glutamatergic], [female 10/3: r 0.91 (random 0.94 \[0.85\]), P 0.25], [male 14/7: r 0.96 (random 0.98 \[0.96\]), P 0.12], [0 genes (perm. 95th 3.05, P 1.00); π1 0.03 (P 0.57)], [0.79 (0.069)], [no detectable effect],
    [excGSE263468], [Sex], [GABAergic], [female 11/4: r 0.90 (random 0.96 \[0.87\]), P 0.14], [male 15/9: r 0.98 (random 0.99 \[0.96\]), P 0.099], [0 genes (perm. 95th 1.15, P 1.00); π1 0.20 (P 0.36)], [0.80 (0.040)], [no detectable effect],
    [excGSE263468], [Sex], [Astrocyte], [female 16/8: r 0.95 (random 0.96 \[0.90\]), P 0.33], [male 19/11: r 0.98 (random 0.98 \[0.94\]), P 0.53], [0 genes (perm. 95th 1, P 1.00); π1 0.04 (P 0.40)], [0.87 (0.34)], [no detectable effect],
    [excGSE263468], [Sex], [Oligodendrocyte], [female 11/4: r 0.92 (random 0.95 \[0.88\]), P 0.27], [male 16/9: r 0.99 (random 0.99 \[0.96\]), P 0.40], [0 genes (perm. 95th 0, P 1.00); π1 0.00 (P 1.00)], [0.85 (0.17)], [no detectable effect],
    [excGSE263468], [Sex], [OPC], [female 11/4: r 0.86 (random 0.96 \[0.89\]), P 0.030], [male 16/9: r 0.98 (random 0.99 \[0.97\]), P 0.17], [0 genes (perm. 95th 1.10, P 1.00); π1 0.30 (P 0.14)], [0.74 (0.020)], [no detectable effect],
    [excGSE263468], [Sex], [Microglia (+PVM)], [female 21/8: r 0.91 (random 0.94 \[0.89\]), P 0.089], [male 22/12: r 0.97 (random 0.97 \[0.94\]), P 0.48], [0 genes (perm. 95th 1.10, P 1.00); π1 0.11 (P 0.31)], [0.78 (0.11)], [no detectable effect],
    [excGSE263468], [Sex], [Endothelial], [female 19/7: r 0.98 (random 0.97 \[0.93\]), P 0.85], [male 20/9: r 0.96 (random 0.98 \[0.95\]), P 0.079], [0 genes (perm. 95th 2, P 1.00); π1 0.04 (P 0.45)], [0.88 (0.24)], [no detectable effect],
    [excGSE263468], [Sex], [Pericyte], [female 19/6: r 0.96 (random 0.94 \[0.84\]), P 0.64], [male 20/9: r 0.97 (random 0.97 \[0.93\]), P 0.43], [1 gene (perm. 95th 10.40, P 0.18); π1 0.10 (P 0.49)], [0.87 (0.72)], [no detectable effect],
    [excGSE263468], [Sex], [Fibroblast], [female 12/3: r 0.92 (random 0.93 \[0.53\]), P 0.47], [male 15/7: r 0.98 (random 0.98 \[0.96\]), P 0.54], [0 genes (perm. 95th 0.05, P 1.00); π1 0.16 (P 0.17)], [0.83 (0.18)], [no detectable effect],
    [excGSE263468], [Sex], [T cell (+NK)], [female 9/4: r 0.97 (random 0.98 \[0.95\]), P 0.19], [male 6/3: r 0.98 (random 0.97 \[0.86\]), P 0.77], [0 genes (perm. 95th 3.05, P 1.00); π1 0.05 (P 0.56)], [0.91 (0.53)], [no detectable effect],
    [excGSE263468], [Chemistry], [Glutamatergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Chemistry], [GABAergic], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Chemistry], [Astrocyte], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Chemistry], [Oligodendrocyte], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Chemistry], [OPC], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Chemistry], [Microglia (+PVM)], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Chemistry], [Endothelial], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Chemistry], [Pericyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Chemistry], [Fibroblast], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Chemistry], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Region], [Glutamatergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Region], [GABAergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Region], [Astrocyte], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Region], [Oligodendrocyte], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Region], [OPC], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Region], [Microglia (+PVM)], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Region], [Endothelial], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Region], [Pericyte], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Region], [Fibroblast], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Region], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Sort], [Glutamatergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Sort], [GABAergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Sort], [Astrocyte], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Sort], [Oligodendrocyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Sort], [OPC], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Sort], [Microglia (+PVM)], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Sort], [Endothelial], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Sort], [Pericyte], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Sort], [Fibroblast], [--], [--], [--], [--], [not separable],
    [excGSE263468], [Sort], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [Glutamatergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [GABAergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [Astrocyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [Oligodendrocyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [OPC], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [Microglia (+PVM)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [Endothelial], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [Pericyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [APOE4], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Age], [Glutamatergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Age], [GABAergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Age], [Astrocyte], [≥ median 6/5: r 0.65 (random 0.87 \[0.55\]), P 0.12], [\< median 14/5: r 0.97 (random 0.93 \[0.81\]), P 1.00], [3 genes (perm. 95th 2, P 0.040); π1 0.01 (P 0.55)], [0.57 (0.30)], [no detectable effect (b only)],
    [excGSE263468], [Age], [Oligodendrocyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Age], [OPC], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Age], [Microglia (+PVM)], [≥ median 14/6: r 0.86 (random 0.89 \[0.78\]), P 0.29], [\< median 14/5: r 0.94 (random 0.89 \[0.74\]), P 0.98], [2 genes (perm. 95th 1, P 0.040); π1 0.00 (P 1.00)], [0.75 (0.68)], [no detectable effect (b only)],
    [excGSE263468], [Age], [Endothelial], [≥ median 14/6: r 0.98 (random 0.95 \[0.87\]), P 0.96], [\< median 14/5: r 0.94 (random 0.94 \[0.81\]), P 0.46], [4 genes (perm. 95th 4.10, P 0.069); π1 0.13 (P 0.35)], [0.87 (0.52)], [no detectable effect],
    [excGSE263468], [Age], [Pericyte], [≥ median 14/6: r 0.97 (random 0.94 \[0.83\]), P 0.96], [\< median 14/5: r 0.93 (random 0.93 \[0.78\]), P 0.49], [2 genes (perm. 95th 5.05, P 0.14); π1 0.10 (P 0.52)], [0.84 (0.80)], [no detectable effect],
    [excGSE263468], [Age], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Age], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [Glutamatergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [GABAergic], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [Astrocyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [Oligodendrocyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [OPC], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [Microglia (+PVM)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [Endothelial], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [Pericyte], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [PMI], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [excGSE263468], [Study left out: GSE243292], [Glutamatergic], [16/8: r 0.99 (random 0.99 \[0.98\]), P 0.61], [], [1 gene (post hoc pseudo-study check: 95th pct 1, P 0.13)], [--], [no detectable effect (b only)],
    [excGSE263468], [Study left out: GSE243292], [GABAergic], [18/11: r 1.00 (random 1.00 \[0.98\]), P 0.79], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Astrocyte], [27/17: r 1.00 (random 0.99 \[0.99\]), P 0.77], [], [0 genes (post hoc pseudo-study check: 95th pct 4, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Oligodendrocyte], [19/11: r 0.99 (random 0.99 \[0.99\]), P 0.14], [], [0 genes (post hoc pseudo-study check: 95th pct 8.10, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [OPC], [19/11: r 0.99 (random 0.99 \[0.99\]), P 0.58], [], [0 genes (post hoc pseudo-study check: 95th pct 0, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Microglia (+PVM)], [35/18: r 1.00 (random 0.99 \[0.99\]), P 0.96], [], [0 genes (post hoc pseudo-study check: 95th pct 3.10, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Endothelial], [31/14: r 1.00 (random 1.00 \[0.99\]), P 0.97], [], [0 genes (post hoc pseudo-study check: 95th pct 2.05, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Pericyte], [31/14: r 1.00 (random 0.99 \[0.99\]), P 0.98], [], [0 genes (post hoc pseudo-study check: 95th pct 6.15, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Fibroblast], [23/9: r 1.00 (random 1.00 \[0.99\]), P 1.00], [], [0 genes (post hoc pseudo-study check: 95th pct 2.05, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Glutamatergic], [20/6: r 0.99 (random 0.98 \[0.97\]), P 0.79], [], [1 gene (no pseudo-study null could be drawn)], [--], [no detectable effect (b only)],
    [excGSE263468], [Study left out: GSE303823], [GABAergic], [22/9: r 0.99 (random 0.99 \[0.98\]), P 0.22], [], [0 genes (post hoc pseudo-study check: 95th pct 0.05, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Astrocyte], [31/15: r 0.99 (random 0.99 \[0.99\]), P 0.26], [], [0 genes (post hoc pseudo-study check: 95th pct 2, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Oligodendrocyte], [23/9: r 0.99 (random 0.99 \[0.98\]), P 0.55], [], [0 genes (post hoc pseudo-study check: 95th pct 0, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [OPC], [23/9: r 0.99 (random 0.99 \[0.98\]), P 0.43], [], [0 genes (post hoc pseudo-study check: 95th pct 0, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Microglia (+PVM)], [39/16: r 0.99 (random 0.99 \[0.98\]), P 0.24], [], [0 genes (post hoc pseudo-study check: 95th pct 0.05, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Endothelial], [36/13: r 1.00 (random 0.99 \[0.99\]), P 0.97], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Pericyte], [36/12: r 1.00 (random 0.99 \[0.98\]), P 1.00], [], [0 genes (post hoc pseudo-study check: 95th pct 2.15, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Glutamatergic], [12/6: r 0.97 (random 0.97 \[0.94\]), P 0.47], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [GABAergic], [14/9: r 0.97 (random 0.99 \[0.97\]), P 0.050], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect (a only)],
    [excGSE263468], [Study left out: GSE284141], [Astrocyte], [23/15: r 0.98 (random 0.99 \[0.98\]), P 0.23], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Oligodendrocyte], [15/9: r 0.97 (random 0.99 \[0.97\]), P 0.089], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [OPC], [15/9: r 0.98 (random 0.99 \[0.97\]), P 0.19], [], [0 genes (post hoc pseudo-study check: 95th pct 0, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Microglia (+PVM)], [31/16: r 0.98 (random 0.99 \[0.98\]), P 0.11], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Endothelial], [27/12: r 1.00 (random 0.99 \[0.98\]), P 0.98], [], [0 genes (post hoc pseudo-study check: 95th pct 1.10, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Pericyte], [27/11: r 0.99 (random 0.98 \[0.97\]), P 0.85], [], [0 genes (post hoc pseudo-study check: 95th pct 12.15, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Fibroblast], [19/8: r 1.00 (random 0.99 \[0.98\]), P 0.95], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE327289], [Astrocyte], [27/13: r 0.99 (random 0.99 \[0.98\]), P 0.98], [], [0 genes (post hoc pseudo-study check: 95th pct 0, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE327289], [Microglia (+PVM)], [27/13: r 0.95 (random 0.98 \[0.95\]), P 0.030], [], [11 genes (post hoc pseudo-study check: 95th pct 1, P 0.020)], [--], [† not assessable: cell-type mismatch, not a flag effect (B2's rule: matters)],
    [excGSE263468], [Study left out: GSE327289], [Endothelial], [23/9: r 0.90 (random 0.98 \[0.96\]), P 0.010], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect (a only)],
    [excGSE263468], [Study left out: GSE327289], [Pericyte], [23/8: r 0.90 (random 0.97 \[0.93\]), P 0.010], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect (a only)],
    [excGSE263468], [Study left out: GSE327289], [Fibroblast], [13/5: r 0.77 (random 0.97 \[0.92\]), P 0.020], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect (a only)],
    [excGSE263468], [Study left out: GSE327289], [T cell (+NK)], [--], [], [--], [--], [not assessable],
    [excGSE263468], [Study left out: GSE138852], [GABAergic], [24/10: r 1.00 (random 1.00 \[0.99\]), P 1.00], [], [0 genes (post hoc pseudo-study check: 95th pct 8.70, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [Astrocyte], [32/16: r 1.00 (random 0.99 \[0.99\]), P 0.73], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [Oligodendrocyte], [24/10: r 1.00 (random 0.99 \[0.99\]), P 0.91], [], [0 genes (post hoc pseudo-study check: 95th pct 0, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [OPC], [24/10: r 1.00 (random 1.00 \[0.99\]), P 0.81], [], [5 genes (post hoc pseudo-study check: 95th pct 0.05, P 0.040)], [--], [no detectable effect (b only)],
    [excGSE263468], [Study left out: GSE138852], [Microglia (+PVM)], [40/17: r 1.00 (random 0.99 \[0.99\]), P 1.00], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [Fibroblast], [26/8: r 1.00 (random 0.99 \[0.98\]), P 0.78], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [ALL], [Sex], [GABAergic], [female 23/10: r 0.92 (random 0.94 \[0.71\]), P 0.18], [male 21/20: r 0.95 (random 0.97 \[0.94\]), P 0.11], [0 genes (perm. 95th 1, P 1.00); π1 0.06 (P 0.37)], [0.76 (0.069)], [no detectable effect],
    [ALL], [Sex], [Astrocyte], [female 26/10: r 0.95 (random 0.95 \[0.91\]), P 0.55], [male 22/18: r 0.97 (random 0.97 \[0.96\]), P 0.64], [0 genes (perm. 95th 6.10, P 1.00); π1 0.00 (P 1.00)], [0.87 (0.54)], [no detectable effect],
    [ALL], [Sex], [Microglia (+PVM)], [female 32/10: r 0.92 (random 0.94 \[0.89\]), P 0.19], [male 28/20: r 0.97 (random 0.98 \[0.96\]), P 0.34], [0 genes (perm. 95th 1, P 1.00); π1 0.04 (P 0.35)], [0.84 (0.41)], [no detectable effect],
    [ALL], [Sex], [Endothelial], [female 19/7: r 0.98 (random 0.97 \[0.92\]), P 0.83], [male 20/9: r 0.96 (random 0.98 \[0.95\]), P 0.079], [0 genes (perm. 95th 2, P 1.00); π1 0.00 (P 1.00)], [0.88 (0.22)], [no detectable effect],
    [ALL], [Sex], [Pericyte], [female 19/8: r 0.97 (random 0.97 \[0.91\]), P 0.75], [male 22/12: r 0.97 (random 0.98 \[0.96\]), P 0.27], [0 genes (perm. 95th 6.25, P 1.00); π1 0.03 (P 0.65)], [0.91 (0.47)], [no detectable effect],
    [ALL], [Sex], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [ALL], [Sex], [T cell (+NK)], [female 12/5: r 0.97 (random 0.97 \[0.92\]), P 0.50], [male 8/5: r 0.96 (random 0.96 \[0.87\]), P 0.51], [1 gene (perm. 95th 1.05, P 0.12); π1 0.00 (P 1.00)], [0.86 (0.64)], [no detectable effect],
    [ALL], [Sex], [Smooth muscle], [--], [--], [--], [--], [not assessable],
    [ALL], [Chemistry], [GABAergic], [10x v3 24/16: r 0.89 (random 0.92 \[0.71\]), P 0.37], [other 25/17: r 0.93 (random 0.97 \[0.91\]), P 0.079], [paired, 5/3 donors: 174 genes (perm. 95th 110, P 0.040); π1 0.31 (P 0.069)], [0.76 (0.27)], [‡ not assessable: technology (Drop-seq against 10x v2), not AD biology (B2's rule: no detectable effect)],
    [ALL], [Chemistry], [Astrocyte], [--], [--], [--], [--], [not assessable],
    [ALL], [Chemistry], [Microglia (+PVM)], [--], [--], [--], [--], [not assessable],
    [ALL], [Chemistry], [Endothelial], [--], [--], [--], [--], [not assessable],
    [ALL], [Chemistry], [Pericyte], [--], [--], [--], [--], [not separable],
    [ALL], [Chemistry], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [ALL], [Chemistry], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [ALL], [Chemistry], [Smooth muscle], [--], [--], [--], [--], [not assessable],
    [ALL], [Region], [GABAergic], [frontal 39/26: r 0.99 (random 0.99 \[0.98\]), P 0.39], [other 16/10: r 0.90 (random 0.90 \[0.83\]), P 0.47], [paired, 11/6 donors: 0 genes (perm. 95th 0, P 1.00); π1 0.00 (P 1.00)], [0.84 (0.50)], [no detectable effect],
    [ALL], [Region], [Astrocyte], [frontal 38/23: r 0.99 (random 0.99 \[0.98\]), P 0.88], [other 21/10: r 0.86 (random 0.89 \[0.82\]), P 0.16], [paired, 11/5 donors: 2 genes (perm. 95th 4.05, P 0.069); π1 0.01 (P 0.31)], [0.81 (0.24)], [no detectable effect],
    [ALL], [Region], [Microglia (+PVM)], [frontal 36/19: r 0.96 (random 0.96 \[0.95\]), P 0.83], [other 31/15: r 0.90 (random 0.92 \[0.90\]), P 0.099], [paired, 7/4 donors: 0 genes (perm. 95th 1, P 1.00); π1 0.05 (P 0.48)], [0.77 (0.22)], [no detectable effect],
    [ALL], [Region], [Endothelial], [--], [--], [--], [--], [not separable],
    [ALL], [Region], [Pericyte], [--], [--], [--], [--], [not separable],
    [ALL], [Region], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [ALL], [Region], [T cell (+NK)], [--], [--], [--], [--], [not separable],
    [ALL], [Region], [Smooth muscle], [--], [--], [--], [--], [not assessable],
    [ALL], [Sort], [GABAergic], [sorted 18/17: r 0.98 (random 0.97 \[0.97\]), P 1.00], [unsorted 43/25: r 0.99 (random 0.99 \[0.98\]), P 0.73], [paired, 17/12 donors: 0 genes (perm. 95th 0, P 1.00); π1 0.00 (P 1.00)], [0.95 (0.93)], [no detectable effect],
    [ALL], [Sort], [Astrocyte], [sorted 15/10: r 0.73 (random 0.86 \[0.79\]), P 0.010], [unsorted 44/25: r 1.00 (random 0.99 \[0.99\]), P 1.00], [paired, 11/7 donors: 0 genes (perm. 95th 0, P 1.00); π1 0.00 (P 1.00)], [0.70 (0.030)], [no detectable effect (a only)],
    [ALL], [Sort], [Microglia (+PVM)], [--], [--], [--], [--], [not assessable],
    [ALL], [Sort], [Endothelial], [--], [--], [--], [--], [not separable],
    [ALL], [Sort], [Pericyte], [--], [--], [--], [--], [not separable],
    [ALL], [Sort], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [ALL], [Sort], [T cell (+NK)], [--], [--], [--], [--], [not separable],
    [ALL], [Sort], [Smooth muscle], [--], [--], [--], [--], [not assessable],
    [ALL], [APOE4], [GABAergic], [ε4 carrier 17/3: r 0.94 (random 0.80 \[0.24\]), P 0.99], [no ε4 9/15: r 0.93 (random 0.92 \[0.83\]), P 0.65], [0 genes (perm. 95th 19.85, P 1.00); π1 0.30 (P 0.11)], [0.83 (0.60)], [no detectable effect],
    [ALL], [APOE4], [Astrocyte], [ε4 carrier 17/3: r 0.89 (random 0.81 \[0.55\]), P 0.89], [no ε4 12/14: r 0.89 (random 0.94 \[0.88\]), P 0.099], [0 genes (perm. 95th 2.05, P 1.00); π1 0.02 (P 0.46)], [0.73 (0.67)], [no detectable effect],
    [ALL], [APOE4], [Microglia (+PVM)], [--], [--], [--], [--], [not assessable],
    [ALL], [APOE4], [Endothelial], [--], [--], [--], [--], [not assessable],
    [ALL], [APOE4], [Pericyte], [--], [--], [--], [--], [not assessable],
    [ALL], [APOE4], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [ALL], [APOE4], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [ALL], [APOE4], [Smooth muscle], [--], [--], [--], [--], [not assessable],
    [ALL], [Age], [GABAergic], [≥ median 16/5: r 0.92 (random 0.87 \[0.34\]), P 0.80], [\< median 14/16: r 0.94 (random 0.95 \[0.88\]), P 0.35], [0 genes (perm. 95th 2.05, P 1.00); π1 0.09 (P 0.36)], [0.82 (0.80)], [no detectable effect],
    [ALL], [Age], [Astrocyte], [≥ median 17/5: r 0.73 (random 0.88 \[0.73\]), P 0.059], [\< median 16/14: r 0.97 (random 0.95 \[0.90\]), P 0.93], [0 genes (perm. 95th 38.25, P 1.00); π1 0.02 (P 0.58)], [0.63 (0.19)], [no detectable effect],
    [ALL], [Age], [Microglia (+PVM)], [≥ median 28/8: r 0.88 (random 0.93 \[0.83\]), P 0.20], [\< median 17/13: r 0.95 (random 0.94 \[0.88\]), P 0.68], [0 genes (perm. 95th 1, P 1.00); π1 0.13 (P 0.28)], [0.74 (0.27)], [no detectable effect],
    [ALL], [Age], [Endothelial], [≥ median 13/6: r 0.97 (random 0.96 \[0.89\]), P 0.93], [\< median 15/5: r 0.95 (random 0.95 \[0.80\]), P 0.50], [7 genes (perm. 95th 7.05, P 0.089); π1 0.17 (P 0.33)], [0.88 (0.70)], [no detectable effect],
    [ALL], [Age], [Pericyte], [≥ median 13/6: r 0.98 (random 0.94 \[0.83\]), P 0.94], [\< median 15/5: r 0.94 (random 0.93 \[0.81\]), P 0.55], [2 genes (perm. 95th 6, P 0.18); π1 0.24 (P 0.33)], [0.87 (0.76)], [no detectable effect],
    [ALL], [Age], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [ALL], [Age], [T cell (+NK)], [≥ median 12/6: r 0.98 (random 0.98 \[0.94\]), P 0.64], [\< median 8/4: r 0.87 (random 0.94 \[0.84\]), P 0.14], [0 genes (perm. 95th 1, P 1.00); π1 0.18 (P 0.27)], [0.78 (0.61)], [no detectable effect],
    [ALL], [Age], [Smooth muscle], [--], [--], [--], [--], [not assessable],
    [ALL], [PMI], [GABAergic], [≥ median 15/12: r 0.93 (random 0.94 \[0.84\]), P 0.33], [\< median 15/9: r 0.97 (random 0.93 \[0.81\]), P 0.95], [0 genes (perm. 95th 4.10, P 1.00); π1 0.15 (P 0.27)], [0.84 (0.35)], [no detectable effect],
    [ALL], [PMI], [Astrocyte], [≥ median 15/11: r 0.96 (random 0.94 \[0.88\]), P 0.87], [\< median 14/7: r 0.87 (random 0.90 \[0.75\]), P 0.29], [1 gene (perm. 95th 29.15, P 0.15); π1 0.00 (P 1.00)], [0.76 (0.31)], [no detectable effect],
    [ALL], [PMI], [Microglia (+PVM)], [≥ median 15/8: r 0.93 (random 0.89 \[0.73\]), P 0.82], [\< median 14/6: r 0.83 (random 0.87 \[0.69\]), P 0.37], [0 genes (perm. 95th 4, P 1.00); π1 0.09 (P 0.59)], [0.75 (0.44)], [no detectable effect],
    [ALL], [PMI], [Endothelial], [--], [--], [--], [--], [not assessable],
    [ALL], [PMI], [Pericyte], [--], [--], [--], [--], [not assessable],
    [ALL], [PMI], [Fibroblast], [--], [--], [--], [--], [not assessable],
    [ALL], [PMI], [T cell (+NK)], [--], [--], [--], [--], [not assessable],
    [ALL], [PMI], [Smooth muscle], [--], [--], [--], [--], [not assessable],
    [ALL], [Study left out: GSE263468], [GABAergic], [26/13: r 0.83 (random 0.96 \[0.91\]), P 0.040], [], [2 genes (no pseudo-study null could be drawn)], [--], [§ not assessable: no calibrated test (B2's rule: matters)],
    [ALL], [Study left out: GSE263468], [Astrocyte], [31/14: r 0.97 (random 0.97 \[0.95\]), P 0.53], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect],
    [ALL], [Study left out: GSE263468], [Microglia (+PVM)], [43/20: r 0.98 (random 0.98 \[0.97\]), P 0.30], [], [0 genes (post hoc pseudo-study check: 95th pct 13.05, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE243292], [GABAergic], [36/28: r 1.00 (random 0.99 \[0.99\]), P 0.99], [], [0 genes (post hoc pseudo-study check: 95th pct 61.60, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Astrocyte], [40/26: r 1.00 (random 1.00 \[0.99\]), P 0.72], [], [0 genes (post hoc pseudo-study check: 95th pct 3, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Microglia (+PVM)], [52/28: r 1.00 (random 1.00 \[0.99\]), P 0.94], [], [0 genes (post hoc pseudo-study check: 95th pct 15.50, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Endothelial], [31/14: r 1.00 (random 1.00 \[0.99\]), P 0.92], [], [0 genes (post hoc pseudo-study check: 95th pct 3.05, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Pericyte], [33/18: r 1.00 (random 1.00 \[0.99\]), P 0.98], [], [0 genes (post hoc pseudo-study check: 95th pct 3, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE303823], [GABAergic], [40/26: r 1.00 (random 1.00 \[0.99\]), P 0.78], [], [0 genes (post hoc pseudo-study check: 95th pct 8.10, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Astrocyte], [44/24: r 0.99 (random 1.00 \[0.99\]), P 0.29], [], [0 genes (post hoc pseudo-study check: 95th pct 4.10, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Microglia (+PVM)], [56/26: r 1.00 (random 1.00 \[0.99\]), P 0.61], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Endothelial], [36/13: r 1.00 (random 1.00 \[0.99\]), P 0.96], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Pericyte], [38/16: r 1.00 (random 1.00 \[0.99\]), P 0.98], [], [0 genes (post hoc pseudo-study check: 95th pct 3.05, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE284141], [GABAergic], [32/26: r 0.99 (random 0.99 \[0.98\]), P 0.72], [], [0 genes (post hoc pseudo-study check: 95th pct 6, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Astrocyte], [36/24: r 0.99 (random 0.99 \[0.99\]), P 0.25], [], [0 genes (post hoc pseudo-study check: 95th pct 1.05, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Microglia (+PVM)], [48/26: r 0.98 (random 0.99 \[0.99\]), P 0.020], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect (a only)],
    [ALL], [Study left out: GSE284141], [Endothelial], [27/12: r 0.99 (random 0.99 \[0.98\]), P 0.94], [], [0 genes (post hoc pseudo-study check: 95th pct 3, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Pericyte], [29/16: r 0.99 (random 0.99 \[0.99\]), P 0.40], [], [0 genes (post hoc pseudo-study check: 95th pct 2, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE284141], [T cell (+NK)], [15/7: r 1.00 (random 0.99 \[0.95\]), P 1.00], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE327289], [Astrocyte], [44/27: r 1.00 (random 1.00 \[1.00\]), P 0.97], [], [0 genes (post hoc pseudo-study check: 95th pct 66.25, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE327289], [Microglia (+PVM)], [44/23: r 0.97 (random 0.99 \[0.98\]), P 0.010], [], [25 genes (post hoc pseudo-study check: 95th pct 1, P 0.010)], [--], [† not assessable: cell-type mismatch, not a flag effect (B2's rule: matters)],
    [ALL], [Study left out: GSE327289], [Endothelial], [23/9: r 0.91 (random 0.98 \[0.96\]), P 0.010], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect (a only)],
    [ALL], [Study left out: GSE327289], [Pericyte], [25/13: r 0.96 (random 0.98 \[0.97\]), P 0.030], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect (a only)],
    [ALL], [Study left out: GSE327289], [Fibroblast], [--], [], [--], [--], [not assessable],
    [ALL], [Study left out: GSE327289], [T cell (+NK)], [5/3: r 0.54 (random 0.87 \[0.63\]), P 0.030], [], [0 genes (no pseudo-study null could be drawn)], [--], [no detectable effect (a only)],
    [ALL], [Study left out: GSE327289], [Smooth muscle], [--], [], [--], [--], [not assessable],
    [ALL], [Study left out: GSE138852], [GABAergic], [42/27: r 1.00 (random 1.00 \[0.99\]), P 1.00], [], [0 genes (post hoc pseudo-study check: 95th pct 29.15, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE138852], [Astrocyte], [45/25: r 1.00 (random 1.00 \[0.99\]), P 0.79], [], [0 genes (post hoc pseudo-study check: 95th pct 1, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE138852], [Microglia (+PVM)], [57/27: r 1.00 (random 1.00 \[0.99\]), P 0.99], [], [0 genes (post hoc pseudo-study check: 95th pct 2, P 1.00)], [--], [no detectable effect],
    [ALL], [Study left out: GSE138852], [Pericyte], [39/17: r 1.00 (random 1.00 \[0.99\]), P 0.96], [], [1 gene (post hoc pseudo-study check: 95th pct 3, P 0.18)], [--], [no detectable effect (b only)],
  )]
  , caption: [#strong[Table A.4.] Differential expression: every flag, cell type and pool.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Marked by the independent review of B2 (`analyses/review/B2_de_review.md`), until B2's corrected tables arrive: † cell-type mismatch, not a flag effect (finding 1); ‡ technology (Drop-seq against 10x v2), not AD biology (finding 2); § no calibrated test (finding 3); each is shown as not assessable, with B2's own verdict beside it. Half: AD/control donors, r of the half's log fold changes with the full data's over the reference genes, the median and 5th percentile of r over the random subsets criterion (a) uses, and the one-sided P; this r mostly measures how much of the full data the half holds (review). Half against half: correlation of the two halves' log fold changes (they share no donor), with its permutation P: the independent comparison. Interaction: genes at FDR \< 0.05 with the 95th percentile and P of its null (flags: permutations within study and condition, or of the AD labels for the paired test; a study left out: the post hoc pseudo-study check), and π1 over the reference genes with its permutation P. 'a only', 'b only': one criterion of the rule met. Rows of untested flags (not assessable, not separable) show no number. Not yet in (B2 still running): ALL: Glutamatergic, Oligodendrocyte and OPC. Table file: `analyses/report/tables/tabA-4_de-full-table.tsv`.

]
]
]
