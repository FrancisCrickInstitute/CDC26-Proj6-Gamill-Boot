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
      #h(1fr) Provisional version, built 2026-11-13 14:20 UTC · Track B repository commit 9458ea5 (branch metadata-sensitivity)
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
  #text(8.5pt, fill: luma(90))[Provisional version, built 2026-11-13 14:20 UTC · Track B repository commit 9458ea5 (branch metadata-sensitivity)]
]

#block(above: 0.8em, below: 0.6em, text(12pt, weight: "bold", fill: accent)[Contents])
#outline(title: none, depth: 2, indent: auto)

#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Provisional.] 3 of the 5 analyses are in this version (B1, B3, B5); the others (B4, B2) are still running and their sections are placeholders. B3 (composition) and B5 (claims) appear in their corrected second versions, which the independent reviewer has since judged sound. B1 (metadata structure) is being corrected after its review, which found two major problems; until its corrected tables arrive, the report states the review's qualifications beside B1's results. Where a review qualifies a result, this report says so next to it.

]
= Summary
<summary>
#strong[The question.] On the pooled Tier 1 and Tier 2 single-nucleus data, which metadata structures the data, and do the findings (cell populations, cell-type composition, differential expression, the published claims) hold when the data are split by a metadata flag such as sex? Every analysis uses donors as the unit, tests a flag directly with a flag-by-condition interaction, and compares each half with random subsets of the same size, so that a loss of power is not read as an effect.

#strong[What the answer is so far.]

- #strong[The donor is the largest structure in every team's embedding; whether disease or sex structures it is not settled.] Donor (or library) explains 4.0% to 23.4% of the within-class variance of the embeddings, depending on the team's integration; then nuclear depth, within-study batch, study and region. AD against control exceeded B1's within-study null only with custom's integration; the review of B1, holding the library design fixed, finds it beyond the null only in custom's ALL object, where the PMI split and age exceed their nulls too, and the four-level condition in 2 of 5 objects. Sex explains no more within-study variance than the null in any object, but the neighbour-mixing test finds sex, AD and other donor covariates segregating in 4 cases (sex in ALL custom (q 0.002), AD against control in ALL fable5.1 (q 0.033), APOE in excGSE263468 custom (q 0.023) and age in excGSE263468 custom (q 0.038)). Of the 48 clusters that one metadata value defines, none is defined by condition, AD against control, sex, APOE or age, but that absence carries little weight: by the review's check, B1's rule would define only 0.0 to 0.4 such clusters per object and covariate by chance. The one cluster defined by the PMI split (custom's excGSE263468 cluster 4 (Doublet/ambient, 13,861 nuclei, 60% of them from GSE284141). In that pool PMI is recorded only for GSE284141, so only those nuclei carry a value, and 94% of them are below the pool's median) reflects that study, not PMI. B1 is correcting its analysis (section 3).
- #strong[Composition: lower GABAergic and higher microglial share in AD, solid for these donors, not established across studies.] Measured over the six classes present in every unit, with study as a fixed covariate, the GABAergic share is lower in AD (−0.89 to −0.58 log2) and the microglial share higher (+0.50 to +1.09), at BH q ≤ 0.034 with every team's labels in both pools. With study treated as random, 0 of the 12 intervals for the two classes exclude 0, and modelling GSE263468's region and chemistry mix shrinks the ALL microglia effect to +0.37 to +0.43 (not significant with ClawBio labels) (section 5).
- #strong[No flag robustly modifies the composition finding, at a power that sees only large modifications.] Within-study interactions give 2 "matters" verdicts, both with custom labels only, and neither holds up: the PMI result is lost when one donor is left out, and the GSE138852 result rests on very few nuclei and one labelling (a post hoc minimum-count rule now excludes it); the design could detect only interactions of about 1.2 to 1.6 log2 or more for the categorical flags in ALL. Sorted material: GSE327289 shows the opposite AD effect on microglia relative to astrocytes, inseparable from that study and dependent on whose labels are used; NeuN+ sorting, compared within donor and region, changes nothing. The GFAP-high astrocyte shift is a candidate, not a finding: selected in these data, shared donors across the two teams, and weakened by adjustment (section 5).
- #strong[The published claims: whether they hold in each half cannot be answered with these claims.] Under the registry's rule 10 of 45 tested claims reproduce in the full data (6 only at an uncorrected threshold); under the reviewer's claim-level rule, 40. 9 of the 10 cannot be split by any flag, the tenth fails in both halves as often as donor loss predicts, the testable interactions could detect only 1.3 to 4.2 log2, and the study with the most splittable donors has a batch present only in its controls (section 7).
- #strong[Several flags cannot be tested at all.] In the excGSE263468 pool, Chemistry, Region, Sort and APOE4 split along study lines (not separable from study); in ALL they become testable only through GSE263468's donors (section 1).

#figure(image("../figures/fig0-1_summary-matrix.svg", width: 100.0%),
  caption: [
    #strong[Figure 0.1.] Which metadata matters for which finding, so far. Rows: the eight flags; columns: the five kinds of finding, one per analysis; one panel per pool. Colour: the analysis's verdict for that flag over all the cell classes, clusters or claims it tested (any 'matters' makes the cell 'matters'). 'Matters' for the embedding (B1) means the flag explains more within-study variance than a restricted permutation of donors gives; for the other analyses it means the flag changes the AD-against-control finding by the analysis's own rule. 'Candidate': the rule is met only in part, in one labelling, or not robustly (B3: a 'matters' in one labelling or lost when one donor is left out). 'Not separable': the flag splits along study lines. 'Not assessable': too few donors of a condition in a half, or not testable. Dashed: analysis still running. †: the independent statistical review qualifies the cell (table below and section 9). Verdicts, no intervals; donors and intervals are in each section. Source: each section's verdict table (`build/verdicts/`), from the analyses' own tables.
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
    [excGSE263468], [Sex], [no detectable effect (within the null (design held fixed, B1's corrected table) in all three objects) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [awaiting result (running)], [not assessable (cannot be answered: 1 of 10 reproduced claims splittable (reproduced in 0 of 1 halves; random subsets of that size reproduce it in 12% or fewer)) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Chemistry], [not separable (constant within every study)], [awaiting result (running)], [not separable (split along study lines)], [awaiting result (running)], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Region], [not separable (constant within every study)], [awaiting result (running)], [not separable (split along study lines)], [awaiting result (running)], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Sort], [not separable (constant within every study)], [awaiting result (running)], [not separable (sorted material is GSE327289 alone) † review: GSE327289's microglia/astrocyte effect depends on whose labels are used], [awaiting result (running)], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [APOE4], [no detectable effect (within the null (design held fixed, B1's corrected table) in all three objects; B1's neighbour-mixing test below its null (p \< 0.05) in custom, fable5.1, ClawBio (q \< 0.05 in custom); recorded for 38 donors of two studies (GSE243292, GSE327289)) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [not separable (split along study lines)], [awaiting result (running)], [not assessable (cannot be answered: 0 of 10 reproduced claims splittable) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Age], [no detectable effect (within the null (design held fixed, B1's corrected table) in all three objects; B1's neighbour-mixing test below its null (p \< 0.05) in custom, ClawBio (q \< 0.05 in custom); numeric age within its null (q 0.17 to 0.34); recorded for 87 donors of two studies (GSE284141, GSE327289)) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.8 log2)], [awaiting result (running)], [not assessable (cannot be answered: 0 of 10 reproduced claims splittable) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [PMI], [no detectable effect (within the null (design held fixed, B1's corrected table) in all three objects; B1's neighbour-mixing test below its null (p \< 0.05) in custom, fable5.1, ClawBio (q \< 0.05 in custom); numeric pmi within its null (q 0.17 to 0.34); recorded for 16 donors of one study (GSE284141)) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [candidate (candidate: Microglia (+PVM) (ClawBio); matters: Microglia (+PVM) (custom); candidate: Microglia (+PVM) (fable5.1); leave-one-donor-out largest q 0.62; 'matters' in one labelling only)], [awaiting result (running)], [not assessable (cannot be answered: 1 of 10 reproduced claims splittable (reproduced in 0 of 1 halves; random subsets of that size reproduce it in 12% or fewer)) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Study left out], [not separable (study itself: no null; 1.3 to 8.3% of within-class variance)], [awaiting result (running)], [candidate (matters: Glutamatergic (custom); leave-one-donor-out largest q 0.09; 'matters' in one labelling only) † review: the GSE138852 result rests on very few nuclei and one labelling], [awaiting result (running)], [not assessable (n/a: each claim is tested in its own study) † review: the flag question cannot be answered with these claims],
    [ALL], [Sex], [no detectable effect (within the null (design held fixed, B1's corrected table) in both objects; B1's neighbour-mixing test below its null (p \< 0.05) in custom (q \< 0.05 in custom)) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.6 log2)], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Chemistry], [matters (beyond the null (design held fixed, B1's corrected table; q \< 0.05) in custom (p 0.001, q 0.005); fable5.1 (p 0.001, q 0.005))], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Region], [matters (beyond the null (design held fixed, B1's corrected table; q \< 0.05) in custom (p 0.001, q 0.005); fable5.1 (p 0.001, q 0.005))], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.8 log2)], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Sort], [no detectable effect (within the null (design held fixed, B1's corrected table) in both objects) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [no detectable effect (NeuN+ within donor and region: no class changes (q ≥ 0.60))], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [APOE4], [no detectable effect (within the null (design held fixed, B1's corrected table) in both objects; recorded for 83 donors of three studies (GSE243292, GSE263468, GSE327289)) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Age], [no detectable effect (within the null (design held fixed, B1's corrected table) in both objects; numeric age p \< 0.05 but q ≥ 0.05 in custom (p 0.035, q 0.064); recorded for 133 donors of three studies (GSE263468, GSE284141, GSE327289)) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.3 log2)], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [PMI], [no detectable effect (p \< 0.05 but q ≥ 0.05 (design held fixed, B1's corrected table) in custom (p 0.025, q 0.055); fable5.1 (p 0.015, q 0.055); numeric pmi within its null (q 0.17 to 0.30); recorded for 61 donors of two studies (GSE263468, GSE284141)) † review: sound with corrections, two major; B1 is correcting (design held fixed, neighbour test, cluster rule under chance)], [awaiting result (running)], [no detectable effect (6 classes; detectable ≥ 0.3 log2)], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Study left out], [not separable (study itself: no null; 2.4 to 3.1% of within-class variance)], [awaiting result (running)], [candidate (candidate: Glutamatergic (fable5.1))], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
  )]
  , caption: [#strong[Table 0.1.] Flag by finding type, with what lies behind each verdict.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Each cell: the verdict, then in brackets what it rests on (classes, clusters or claims tested; why a flag could not be tested), then any qualification by the independent review (†, with its source in `scripts/review_notes.tsv`). 'Awaiting result (running)': the analysis has not handed back. Table file: `analyses/report/tables/tab0-1_summary-matrix.tsv`.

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

- #strong[GSE243292 is 10x v2 and male-only.] Its chemistry is stated nowhere; all its barcodes are in the 10x v2 whitelist. Its male call rests on both XIST and chrY: XIST is measured in its 15 libraries but detected in a median of 0.03% of nuclei, while 36% to 55% of nuclei carry a chrY transcript.
- #strong[In GSE327289, condition is entangled with sequencing batch.] Every AD donor was sequenced in 1 batch (ADprogression), every non-AD dementia donor in another (Tauopathy), and 5 of its 7 control donors also have a library in that other batch. AD against control is therefore not clean there either.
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
#strong[Version of the flags.] B1's flag tables are live. This section reads the version of 2026-11-13 14:10 UTC (SHA-256 2dfa51fd3b8c). The results of B3 and B5 shown in this version were computed on an earlier version, in which GSE138852's pooled libraries had no sex; B1 has since assigned one to each, as each library is single-sex. Those libraries are therefore outside the sex halves of sections 5 and 7.

= 2. How each question was tested
<how-each-question-was-tested>
#strong[Rules shared by every analysis.] The donor is the unit of replication (in GSE138852, the pooled library); cells are never replicates. The primary contrast is AD against control. Whether a flag matters is tested directly, by a flag-by-condition interaction in one model of all donors, not by comparing significance in two halves. Each half is compared with many random subsets of the same numbers of donors, so that a half that finds less because it is smaller is not read as an effect. A flag that splits along study lines is "not separable"\; a half with fewer than three donors of a condition is "not assessable". Details are in each analysis's `methods.md`.

- #strong[Metadata structure (B1).] Share of each team's embedding variance explained by each covariate within cell class (cell-type-adjusted principal component regression, scIB definition), tested against a restricted permutation null that shuffles donors within study or libraries within donor; neighbour mixing on the teams' own graphs; clusters in which one metadata value makes up at least 90% of the nuclei.
- #strong[Cell populations (B4).] Running; see section 4.
- #strong[Composition (B3, version 2).] Per donor, each class's log-ratio to the geometric mean of the six classes present in every unit; AD against control with study as a fixed covariate (limma, robust empirical Bayes), cross-checked with study as random (Hartung--Knapp intervals) and with propeller; the flag-by-condition interaction fitted only within studies that hold every level-by-condition cell (age and PMI continuous); a flag "matters" for a class if its interaction has BH q \< 0.05 within the flag and pool-wide. Three teams' labels in turn.
- #strong[Differential expression (B2).] Running; see section 6.
- #strong[Published claims (B5, version 2).] Each of the registered claims tested within its own study on donor pseudobulk (edgeR quasi-likelihood; paired within donors for state-against-reference claims), under the registry's rule and, as a post hoc sensitivity, the reviewer's claim-level rule; in each half with at least three donors per group, against 200 matched random subsets; and with a flag-by-condition interaction, assessable only with at least three donors in every cell.

#figure(
  align(center)[#table(
    columns: (5.71%, 35.71%, 21.43%, 4.29%, 8.57%, 7.14%, 8.57%, 8.57%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Analysis], [Question], [Folder], [Report section], [Status], [Brought in], [report.md checksum], [methods.md checksum],),
    table.hline(),
    [B1-flags], [The metadata inventory and the per-donor flags (B1, step 1).], [analyses/metadata\_structure/], [1], [in this report], [2026-11-13], [6b86a73e84d5], [970cd377fdfc],
    [B1], [Which metadata structures each team's embedding and clustering, and which clusters one metadata value defines?], [analyses/metadata\_structure/], [3], [in this report], [2026-11-13], [6b86a73e84d5], [970cd377fdfc],
    [B4], [Do the cell populations (embedding and clustering) hold in each half of each flag?], [analyses/metadata\_sensitivity\_clustering/], [4], [awaiting result], [], [], [],
    [B3], [Does cell-type composition, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_composition/], [5], [in this report], [2026-11-13], [d697680a32d4], [c21685f53f33],
    [B2], [Does cell-type differential expression, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_de/], [6], [awaiting result], [], [], [],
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
B1 asked which metadata variables structure each team's embedding and clustering, how strongly, and which clusters a single metadata value defines. It worked on the teams' own objects: the excGSE263468 pool from all three teams (custom and fable5.1 138 donors each, ClawBio 78) and the ALL pool from custom and fable5.1 (custom and fable5.1 184 donors each). The ClawBio ALL object did not exist when B1 ran, and is not covered. Everything here uses the teams' embeddings, clusters and labels, which were made with knowledge of the design: these are not blind analyses. Methods in brief are in section 2; B1's `methods.md` has the detail.

#strong[In short.]

- The donor is the largest structure in every embedding (4.0 to 23.4% of the within-class variance), and the NeuN sort does not move nuclei of the same class within a donor. Study remains at 1.3 to 8.3% after integration, against 16.4 to 23.6% before it. How much donor and study remain depends on how each team integrated.
- #strong[Corrected by the independent review:] B1's within-study null treated donors as exchangeable although batch and library design differ by group. With the design held fixed, condition exceeds the null in two of the four objects where B1 found it (excGSE263468 custom and ALL custom), and AD against control only in ALL custom, where age and the PMI median split exceed it too, so disease cannot be separated from them there. The PMI median split exceeds it in ALL custom and ALL fable5.1 (p \< 0.05; BH q 0.055, so not past the summary's q \< 0.05); sex, APOE ε4 and the age split in none.
- Chemistry and region structure nuclei of the same GSE263468 donor (ALL pool, both teams), at about 50 to 57% of the size B1 stated once each is tested with the others held fixed; in excGSE263468 they, and the sort, are constant within every study and not separable from study.
- Sex explains little variance in any object, but #strong[segregates neighbourhoods in ALL custom] (B1's neighbour test, q = 0.002); in all, eight neighbour tests of donor-level covariates fall below their null where the variance test does not.
- 48 clusters are defined by one metadata value under B1's rule: 23 by one or two donors, 16 by a study, eight by a design variable and one by the PMI split. None is defined by AD against control, sex, APOE or age, which is what chance gives (0 to 0.4 such clusters per object under permuted values). The PMI-split cluster is a doublet/ambient artefact resting on GSE284141 alone, a study effect and not a PMI one, and it passes the rule only through an exception added after the results were seen.
- Two teams' clusterings give AD donors a larger share of astrocytes in a GFAP-high cluster. #strong[This is a candidate, not two-team evidence]: the same donors measured twice, not robust in custom's version to leaving out a study, partly tracking oligodendrocyte share, and not seen in GSE263468's independent donors (exploratory). The composition analysis (B3, section 5) is testing it.

== How strongly each covariate structures the embedding
<how-strongly-each-covariate-structures-the-embedding>
B1 measured, for each covariate, the share of the embedding's variance it explains #emph[within broad cell class]: cell-type-adjusted principal component regression (the scIB definition) on the representation each team built its neighbour graph and clusters on (Harmony PCA for custom and fable5.1, scVI for ClawBio). Adjusting for class removes 'the covariate changes the cell-type mix' (a NeuN sort moves nuclei simply by selecting neurons) and keeps 'the covariate moves nuclei of the same type'. The null is a restricted permutation (999 draws): donor-level covariates shuffled across donors #emph[within study], library-level covariates across libraries #emph[within donor]. The tested quantity is the variance the covariate explains inside study (or inside donor), so a covariate that is constant within every study of a pool has no valid null: it is #strong[not separable from study], whatever its size. Donor and library are the units of replication, study is the top of the design, and per-nucleus quality measures have effect sizes only. Figure 3.1 and Table 3.1 show the result.

#strong[Donor, depth and study.] Within cell class, donor explains custom 23.4%, fable5.1 4.0%, ClawBio 18.6% of the variance in the excGSE263468 objects and custom 15.8%, fable5.1 6.8% in ALL; library, the unit nested in donor, as much or slightly more in each object. Nuclear depth (genes and counts per nucleus) explains 7.2 to 13.0% in every object. Study explains custom 4.1%, fable5.1 1.3%, ClawBio 8.3% in excGSE263468 and custom 2.4%, fable5.1 3.1% in ALL, against 16.4 to 23.6% in the unintegrated PCA of the same objects (B1 `integration_effect.tsv`). For scale, broad cell class explains 35 to 80% of the total variance.

#strong[Under B1's null.] Within-study batch exceeds its null in excGSE263468 fable5.1, ALL custom and ALL fable5.1 and not in excGSE263468 custom and excGSE263468 ClawBio. The four-level condition exceeds it in excGSE263468 custom, excGSE263468 ClawBio, ALL custom and ALL fable5.1, not in excGSE263468 fable5.1; B1 attributes most of this to the non-AD dementias (GSE303823's DLB/PDD neurons form their own clusters, below; GSE327289's tauopathy donors were all sequenced in one batch). AD against control: excGSE263468 custom 2.7% against a null mean of 1.8% (p = 0.030, q = 0.090); excGSE263468 fable5.1 0.2% against a null mean of 0.1% (p = 0.10, q = 0.25); excGSE263468 ClawBio 1.6% against a null mean of 1.3% (p = 0.058, q = 0.17); ALL custom 2.0% against a null mean of 1.2% (p = 0.004, q = 0.009); ALL fable5.1 0.2% against a null mean of 0.2% (p = 0.40, q = 0.58). In ALL, the library-level covariates inside GSE263468 donors: chemistry ALL custom 1.6% against a null mean of 0.6% (p = 0.001, q = 0.003); ALL fable5.1 0.2% against a null mean of 0.1% (p = 0.001, q = 0.003); region ALL custom 1.8% against a null mean of 0.7% (p = 0.001, q = 0.003); ALL fable5.1 0.2% against a null mean of 0.1% (p = 0.001, q = 0.003); both 8 to 10 times larger in custom than in fable5.1. Sort does not: ALL custom 0.3% against a null mean of 1.0% (p = 1.00, q = 1.00); ALL fable5.1 0.1% against a null mean of 0.1% (p = 0.95, q = 0.95). Sex (p 0.18 to 0.78), APOE ε4 (p 0.11 to 0.79), age (numeric p 0.21 to 0.43; median split p 0.08 to 0.68) and numeric PMI (p 0.08 to 0.34) stay within the null in every object. The PMI median split exceeds it in excGSE263468 custom, excGSE263468 ClawBio, ALL custom and ALL fable5.1 (BH q \< 0.05 in ALL custom); in excGSE263468, PMI is recorded only for GSE284141's donors, so that test speaks for one study.

#strong[Not separable from study.] In the excGSE263468 pool, region (detailed), chemistry, region (frontal/other) and sort are constant within every study, so they have no valid null and their within-class variance (region (detailed) 1.2 to 7.3%, chemistry 0.6 to 3.7%, region (frontal/other) 0.2 to 2.7%, sort 0.2 to 2.3%) cannot be told apart from study. In ALL they vary between the libraries of GSE263468's donors and are tested there, as above.

#strong[With the design held fixed (independent review).] B1's null permutes a donor-level covariate across all donors of a study. That assumes the donors are exchangeable, and three studies break it: in GSE327289 every AD donor was sequenced in one batch, GSE284141 has two batches, and in GSE263468 (ALL) donors' libraries differ in chemistry, region and sort mix, differently by condition. The review recomputed each test inside study × batch × chemistry × region × sort cells, permuting donors within study × batch, and tested chemistry, region and sort each with the other two held fixed. Its p-values are given below with BH q within object computed here over the covariates it tested; they come from B1's corrected tables. Condition: excGSE263468 custom p = 0.001, q = 0.008; excGSE263468 ClawBio p = 0.14, q = 0.22; ALL custom p = 0.006, q = 0.019; ALL fable5.1 p = 0.38, q = 0.53 (the objects where B1's null was exceeded). The two that remain are excGSE263468 custom and ALL custom; in excGSE263468 custom the signal is B1's GSE303823 DLB/PDD study-by-condition cluster. AD against control: excGSE263468 custom p = 0.058, q = 0.17; ALL custom p = 0.007, q = 0.019; ALL custom's AD signal comes mainly from GSE263468 (44% of its sum of squares) and GSE284141 (26% of its sum of squares), and in that object age (p = 0.035, q = 0.064) and the PMI median split (p = 0.025, q = 0.055) exceed the null too: in GSE263468 age is nearly collinear with condition, so disease, age and PMI form one axis there that cannot be separated. The PMI median split: excGSE263468 custom p = 0.14, q = 0.17; excGSE263468 fable5.1 p = 0.12, q = 0.34; excGSE263468 ClawBio p = 0.10, q = 0.22; ALL custom p = 0.025, q = 0.055; ALL fable5.1 p = 0.015, q = 0.055: beyond the null in ALL custom and ALL fable5.1 at p \< 0.05, in none at q \< 0.05. Sex and APOE ε4 stay within the null everywhere (p 0.11 to 0.84).

#strong[Chemistry and region inside GSE263468 donors overlap.] They vary together inside donors, so each of B1's tests picked up the other. Held fixed against each other (and against the sort): ALL custom chemistry 0.82% against a null mean of 0.56% (p = 0.001; B1: 1.63%); ALL custom region 0.99% against a null mean of 0.74% (p = 0.001; B1: 1.78%); ALL fable5.1 chemistry 0.12% against a null mean of 0.09% (p = 0.001; B1: 0.22%); ALL fable5.1 region 0.10% against a null mean of 0.07% (p = 0.001; B1: 0.19%). Both remain beyond the null, at 50 to 57% of the size B1 stated. The sort still does not: ALL custom p = 1.00; ALL fable5.1 p = 0.16. Its within-donor neighbour mixing is 0.83 to 0.94 of chance: NeuN+ and all-nuclei nuclei of a donor are about as mixed as chance and less segregated than region or chemistry, not 'more mixed than chance' as B1's report says. The comparisons across teams describe; they do not calibrate, because the embeddings differ in size and construction.

#strong[Nuclear depth within library.] B1's depth figure mixes depth differences between libraries and studies with per-nucleus depth. Within class and library, genes per nucleus explain excGSE263468 custom 6.7%, excGSE263468 fable5.1 14.1%, excGSE263468 ClawBio 3.8%, ALL custom 12.3%, ALL fable5.1 11.1%: above donor in fable5.1 (donor 4.0% in excGSE263468, 6.8% in ALL), and in ClawBio under half of B1's figure. Within a broad class, gene count also tracks subtype, so 'per-nucleus quality' overstates the technical share (the review's suspicion, not tested).

#figure(image("../figures/fig3-1_structure-ranking.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.1.] Which metadata structures the teams' embeddings. (a) Share of the embedding's variance that each covariate explains within broad cell class (cell-type-adjusted principal component regression, on the representation each team built its neighbour graph on: Harmony PCA for custom and fable5.1, scVI for ClawBio). Rows in B1's order (mean over the five objects). (b) The test: the variance the covariate explains inside study (donor-level covariates; batch: libraries within study) or inside donor (chemistry, region and sort in ALL, which vary between a GSE263468 donor's libraries), against 999 restricted permutations (donors shuffled within study, libraries within donor). Grey bar: B1's null, mean to 95th percentile. Black ring: one-sided p \< 0.05 with the design held fixed (strata study × batch × chemistry × region × sort, donors permuted within study × batch; chemistry, region and sort each with the other two held fixed), from B1's corrected table `covariate_tests_design_fixed.tsv`\; dashed grey ring: p \< 0.05 under B1's original null only. Within-study batch and detailed region were not retested with the design held fixed; their rings use B1's null. The smallest p 999 permutations give is 0.001. Italic: covariates with no valid null ('exc: not separable': constant within every study of the excGSE263468 pool, tested in ALL only). Open markers: excGSE263468 pool; filled: ALL. Donors per object: custom, excGSE263468 138, fable5.1, excGSE263468 138, ClawBio, excGSE263468 78, custom, ALL 184, fable5.1, ALL 184. Point estimates, cell-weighted; no interval on them (B1 did not resample donors); the tests treat donors (libraries) as the units. Source: B1 `covariate_ranking.tsv`, `covariate_ranking_wide.tsv`\; design-fixed p from B1's corrected table `covariate_tests_design_fixed.tsv`.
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
    [11], [Age (numeric)], [donor], [1.2 (p 0.32 → 0.14)], [0.2 (p 0.21 → 0.20)], [4.3 (p 0.43 → 0.090)], [#strong[0.8 (p 0.21 → 0.035)]], [0.5 (p 0.32 → 0.39)], [donors within study],
    [12], [G2/M score], [cell], [4.4], [0.4], [--], [0.4], [0.3], [none: per nucleus],
    [13], [Age (median split)], [donor], [0.7 (p 0.20 → 0.15)], [0.2 (p 0.11 → 0.27)], [4.4 (p 0.13 → 0.20)], [0.7 (p 0.080 → 0.087)], [0.3 (p 0.68 → 0.25)], [donors within study],
    [14], [S score], [cell], [3.3], [0.2], [--], [0.7], [0.2], [none: per nucleus],
    [15], [Region (frontal/other)], [study (exc); library (ALL)], [0.3], [0.2], [2.7], [#strong[1.5 (p 0.001 → 0.001)]], [#strong[0.8 (p 0.001 → 0.001)]], [libraries within donor (ALL); excGSE263468: not separable from study],
    [16], [Doublet score], [cell], [1.4], [0.7], [1.1], [1.5], [0.8], [none: per nucleus],
    [17], [PMI (median split)], [donor], [2.7 (p 0.014 → 0.14)], [0.1 (p 0.053 → 0.12)], [1.7 (p 0.026 → 0.10)], [#strong[0.4 (p 0.009 → 0.025)]], [#strong[0.1 (p 0.031 → 0.015)]], [donors within study],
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
Columns: the five pooled objects (team, pool). Statistic: cell-type-adjusted principal component regression (scIB definition) on each team's graph representation, as % of the embedding's within-class variance; point estimates, cell-weighted. p: one-sided restricted permutation test of the variance the covariate explains inside study (donor-level covariates; within-study batch: libraries within study) or inside donor (chemistry, region and sort in ALL: libraries within donor); 999 permutations, so p = 0.001 is the smallest possible. 'p a → b': a under B1's null, b with the design held fixed (strata study × batch × chemistry × region × sort, donors permuted within study × batch; chemistry, region and sort each with the other two held fixed), from B1's corrected table `covariate_tests_design_fixed.tsv`\; bold: b \< 0.05. The review ran ClawBio with 199 permutations (smallest p 0.005). Rank: B1's, by the mean over objects; the independent review notes that it mostly orders nested quantities (library ⊇ donor ⊇ study), not strength. B1's and the design-fixed BH q within object, the observed and null values, and the mixing test are in the table file. A covariate constant within every study of a pool has no valid null and is not separable from study. Table file: `analyses/report/tables/tab3-1_structure-ranking.tsv`.

]
]
#strong[Neighbourhood mixing] (Figure 3.2) is B1's second statistic: on each team's own neighbour graph, among neighbours of the same class, how often a nucleus's neighbours carry a different value, relative to chance. The ratio depends on how many values a covariate has, so it does not rank covariates against each other: by it, donor and library are among the most mixed (mean over objects 0.79 and 0.80) and sort, chemistry and study the least (0.53 to 0.60), the reverse of the variance ranking. The cross-check's scaled CiLISI, which is normalised by the number of values, does put donor among the least mixed (0.06 to 0.10; below). Within a covariate, the mixing test inside study mostly agrees with the variance test, but not always. In eight object-covariate pairs of donor-level covariates, mixing inside study is lower than its null at p \< 0.05 while the variance stays within its null: sex in ALL custom (p = 0.001, q = 0.002); APOE ε4 in excGSE263468 custom (p = 0.010, q = 0.023); AD vs control in ALL fable5.1 (p = 0.018, q = 0.033); the age median split in excGSE263468 custom (p = 0.027, q = 0.038); APOE ε4 in excGSE263468 ClawBio (p = 0.015, q = 0.052); the age median split in excGSE263468 ClawBio (p = 0.046, q = 0.081); the PMI median split in excGSE263468 fable5.1 (p = 0.018, q = 0.094); APOE ε4 in excGSE263468 fable5.1 (p = 0.044, q = 0.094). After BH correction within object, sex in ALL custom, AD vs control in ALL fable5.1, APOE ε4 in excGSE263468 custom and the age median split in excGSE263468 custom remain below q = 0.05. B1's report says the mixing statistics agree with the ranking in order and direction; its tables show they do not on the order, and not on every test. Sex segregating neighbourhoods in ALL custom while explaining little variance may come from the chrY and XIST genes among the highly variable genes (B1 `hvg_sex_genes.tsv`), which separate the sexes along a few low-variance directions that the neighbour graph sees; the mixing nulls have not been rerun with the design held fixed, so some of these may weaken (both the review's suspicion, not tested). The variance test is the one B1 designated, and the one the summary uses. For the sort in ALL, same-class nuclei of a donor's NeuN+ and all-nuclei libraries mix more than the null predicts (custom 0.83 against 0.62; fable5.1 0.94 against 0.77), though less than chance (1).

#figure(image("../figures/fig3-2_structure-mixing.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.2.] Neighbourhood mixing by covariate, the second statistic B1 computed. On each team's own nearest-neighbour graph, keeping only neighbours of the same broad class: the share of a nucleus's neighbours carrying a different value of the covariate, divided by the share expected if values were spread at random within the class (1: mixed as by chance; 0: never mixed). (a) Over the whole pool, descriptive. (b) On edges inside one study (or one donor, for chemistry, region and sort in ALL), with the mean of the same restricted permutation null as the ranking (999 permutations; tick: null mean); ringed: fewer mixed than the null, one-sided p \< 0.05. Open markers: excGSE263468; filled: ALL. Donors per object: custom, excGSE263468 138, fable5.1, excGSE263468 138, ClawBio, excGSE263468 78, custom, ALL 184, fable5.1, ALL 184. Point estimates; no interval (B1 gives the null mean and p only). Source: B1 `covariate_ranking.tsv` (columns `mixing`, `mixing_within_unit`, `mixing_null_mean`, `p_mixing`).
  ]
)
<fig-structure-mixing>

== Clusters that one metadata value defines
<clusters-that-one-metadata-value-defines>
B1 called a cluster (the team's resolution-1 Leiden clusters, 34 to 39 per object) #emph[defined] by a value when that value makes up at least 90% of its nuclei, the share expected from the cluster's own cell classes is below 75% (otherwise the value is simply what nuclei of that class carry in this pool), and the value is recorded for at least half its nuclei; or when one donor holds 90% of it, or two donors do. Each cluster gets one explanation, following the nesting of the design: donor first, then study, then design variables that vary between libraries, then donor-level covariates. The thresholds are B1's and provisional; its table lists every share and expectation, so others can be read off. Figure 3.3 shows every cluster of every object; Table 3.2 lists the 48 defined ones.

#strong[What the table shows (measured).] 48 clusters across the five objects (excGSE263468 custom 13, excGSE263468 fable5.1 8, excGSE263468 ClawBio 7, ALL custom 12, ALL fable5.1 8): 23 defined by one or two donors, 16 by one study, eight by a design variable (chemistry 5, region 2, sort 1) and one by a donor-level covariate. No cluster is defined by AD against control, by the four-level condition, by sex, by APOE ε4 or by age. The one cluster defined by a donor-level covariate is excGSE263468 custom cluster 4 (Doublet/ambient, 13,861 nuclei), defined by the PMI median split: 94% of its nuclei with a recorded value come from donors below the median. #strong[This is a GSE284141 effect, not a PMI one.] In this pool PMI is recorded only for GSE284141's 16 donors (8 ≥ median and 8 \< median), so the split is a split of that study's donors. Only the cluster's GSE284141 nuclei carry a value (60% of the cluster; three studies contribute at least 5% each), and the 94% is computed on them: the rule detects that this cluster's GSE284141 nuclei come mostly from that study's shorter-PMI donors, which cannot be told apart from anything else that distinguishes those donors within GSE284141. B1's summary that no cluster is defined by PMI should be read with this: under its rule one cluster is, and that rests on one study. It passes the rule only through an exception B1 added after seeing the results: for its majority class (unresolved or low-quality) the expected share is taken over all nuclei, 54% (`clusters_defined_by_metadata.tsv`). The cluster's own class make-up gives 94% (`cluster_composition_all.tsv`) against 94.5% observed, so under the rule as first written it would have gone to the clusters dominated by composition (independent review, finding 6). Inside GSE284141, two short-PMI donors, D03 (13 h) and D06 (9 h), supply 82% of its nuclei (the review's count, in its text only): a two-donor QC artefact that happens to fall below the PMI median, which the donor rule misses because the other studies dilute it. Within study, six of the study-defined clusters (excGSE263468 custom 24, excGSE263468 custom 34, excGSE263468 fable5.1 33, ALL custom 30, ALL custom 37 and ALL fable5.1 22) hold only GSE303823's non-AD dementia donors.

#strong[B1's readings (interpretation, not measurement).] B1 reads the clusters as follows; these readings are its inference from the composition, the QC medians and the teams' labels, not results of a test.

- #emph[One donor (or two):] artefact or that donor's own state, not a property of any group. Each is one team's own: the best-matching cluster in another team has Jaccard index 0.00 to 0.18 with it, and the two above 0.06 (excGSE263468 ClawBio 27 in custom 8, J 0.18, the donor 10% of it and excGSE263468 ClawBio 28 in custom 8, J 0.18, the donor 16% of it) are absorbed into larger clusters in which the donor is a minority. Counted per object: excGSE263468 custom 8, excGSE263468 fable5.1 5, excGSE263468 ClawBio 2, ALL custom 4, ALL fable5.1 4.
- #emph[Ependymal nuclei of one GSE303823 donor] (excGSE263468 custom 33, excGSE263468 fable5.1 35, ALL custom 12 and ALL fable5.1 20; the top donor holds 81 to 82%): the same nuclei in each team (Jaccard 0.89 to 0.97); dissection that included ventricle lining. Real cells with no group meaning.
- #emph[GSE303823's DLB/PDD neurons:] not separable from study and condition; most likely artefact (B1 notes a median gene count well above the class's, and the team's own notes flag an implausible inhibitory share in these samples). Not AD-related; a filter on non-AD dementia removes them.
- #emph[GSE287652's entorhinal excitatory neurons, GSE327289's sorted vascular and immune nuclei:] not separable from study; plausibly regional biology or enrichment by the sort, but region, lab and cohort are fixed within each study.
- #emph[Region inside GSE263468 (ALL custom's visual-cortex L2/3 IT neurons) and frontal L4 IT neurons across studies:] biology most likely (areal identity), the first separable from study because the same donors contributed frontal tissue too; chemistry and region are partly crossed in that design.
- #emph[Chemistry splits (ClawBio's oligodendrocytes by 10x v3 against v2; small 10x-v3-only clusters in fable5.1):] technical most likely; formally chemistry is study-level in excGSE263468.
- #emph[QC classes] (the PMI-split cluster and a sort-defined doublet cluster, both labelled doublet or ambient by the custom team): artefact.

#strong[What chance gives (independent review).] With sex, condition and APOE values permuted across donors within study (`B1_checks/cluster_rule_null.tsv`), the rule before B1's nesting fires about as often as on the real values (observed 0 to 10 clusters per object and covariate, chance means 0.0 to 7.6); every such hit is inherited from a donor- or study-specific cluster, which is why the nesting is needed. After nesting, chance gives 0.0 to 0.4 defined clusters per object and covariate (at most a 38% chance of at least one, excGSE263468 ClawBio sex). So 'no cluster is defined by AD, sex or APOE' is what chance gives: the rule detects only a near-exclusive state, and says nothing about weaker associations, which the donor-level test below addresses. The rule also has no minimum size (two defined clusters hold 24 to 26 nuclei), and B1 tightened it twice after seeing the results; the review asks that the thresholds be reported as tuned on these data.

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (7.5%, 13.75%, 4.38%, 17.5%, 3.75%, 9.38%, 16.25%, 27.5%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Object], [Cluster (team label)], [Nuclei], [Defined by (share; expected)], [Donors for 90%], [Top study (share)], [Best match in other teams (Jaccard)], [Reading by B1's rule (inferred, not measured)],),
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
    [fable5.1, excGSE263468], [36 (Excitatory neuron)], [96], [donor = GSE303823\_PDD\_5 (81%; 0%)], [2], [GSE303823 (100%)], [custom 11: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, excGSE263468], [37 (Astrocyte)], [702], [donor = GSE303823\_DLB\_6 (97%; 2%)], [1], [GSE303823 (100%)], [custom 8: J 0.04], [one or two donors: artefact or the donor's own state; no group meaning],
    [ClawBio, excGSE263468], [27 (Astro)], [1,894], [donor = GSE284141\_D04 (52%; 3%)], [2], [GSE284141 (54%)], [custom 8: J 0.18; fable5.1 10: J 0.05], [one or two donors: artefact or the donor's own state; no group meaning],
    [ClawBio, excGSE263468], [28 (Astro)], [1,792], [donor = GSE243292\_D3 (92%; 5%)], [1], [GSE243292 (97%)], [custom 8: J 0.18; fable5.1 10: J 0.06], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, ALL], [7 (Oligodendrocyte)], [130], [donor = GSE303823\_DLB\_2 (57%; 1%)], [2], [GSE303823 (99%)], [fable5.1 18: J 0.04], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, ALL], [12 (Ependymal-like)], [1,169], [donor = GSE303823\_DLB\_6 (81%; 1%)], [2], [GSE303823 (94%)], [fable5.1 20: J 0.89], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, ALL], [34 (L2/3 IT)], [3,104], [donor = GSE263468\_D137 (77%; 3%)], [2], [GSE263468 (78%)], [fable5.1 9: J 0.02], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, ALL], [35 (Pvalb)], [555], [donor = GSE263468\_D137 (100%; 4%)], [1], [GSE263468 (100%)], [fable5.1 25: J 0.02], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [14 (Neuron (unresolved))], [24], [donor = GSE303823\_DLB\_2 (92%; 0%)], [1], [GSE303823 (100%)], [custom 30: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [20 (Ependymal cell)], [1,111], [donor = GSE303823\_DLB\_6 (82%; 1%)], [2], [GSE303823 (96%)], [custom 12: J 0.89], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [23 (Neuron (unresolved))], [26], [donor = GSE303823\_DLB\_7 (50%; 1%)], [2], [GSE303823 (100%)], [custom 30: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [fable5.1, ALL], [35 (Astrocyte)], [679], [donor = GSE303823\_DLB\_6 (96%; 1%)], [1], [GSE303823 (96%)], [custom 1: J 0.01], [one or two donors: artefact or the donor's own state; no group meaning],
    [custom, excGSE263468], [24 (Inhibitory neuron)], [2,582], [study = GSE303823 (98%; 37%)], [5], [GSE303823 (98%)], [fable5.1 5: J 0.11; ClawBio 18: J 0.00], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (98%)],
    [custom, excGSE263468], [27 (Excitatory neuron)], [437], [study = GSE287652 (97%; 4%)], [3], [GSE287652 (97%)], [fable5.1 0: J 0.03; ClawBio 31: J 0.40], [one study: not separable from study],
    [custom, excGSE263468], [34 (Inhibitory neuron)], [8,803], [study = GSE303823 (100%; 37%)], [5], [GSE303823 (100%)], [fable5.1 5: J 0.73], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (100%)],
    [custom, excGSE263468], [38 (Doublet/ambient)], [149], [study = GSE327289 (100%; 9%)], [14], [GSE327289 (100%)], [fable5.1 18: J 0.00; ClawBio 8: J 0.01], [one study: not separable from study; inside the study only apoe4 = no\_e4 donors (94%); inside the study only age\_flag = ge\_median donors (91%)],
    [fable5.1, excGSE263468], [33 (Neuron (unresolved))], [561], [study = GSE303823 (98%; 26%)], [4], [GSE303823 (98%)], [custom 24: J 0.21; ClawBio 10: J 0.00], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (98%)],
    [ClawBio, excGSE263468], [31 (Exc)], [1,052], [study = GSE287652 (97%; 4%)], [6], [GSE287652 (97%)], [custom 27: J 0.40; fable5.1 0: J 0.03], [one study: not separable from study],
    [ClawBio, excGSE263468], [34 (Exc)], [198], [study = GSE287652 (100%; 4%)], [3], [GSE287652 (100%)], [custom 2: J 0.01; fable5.1 6: J 0.01], [one study: not separable from study],
    [custom, ALL], [3 (SMC)], [1,865], [study = GSE327289 (99%; 66%)], [38], [GSE327289 (99%)], [fable5.1 21: J 0.44], [one study: not separable from study],
    [custom, ALL], [18 (Microglia-PVM)], [154], [study = GSE327289 (100%; 26%)], [14], [GSE327289 (100%)], [fable5.1 31: J 0.03], [one study: not separable from study; inside the study only apoe4 = no\_e4 donors (93%)],
    [custom, ALL], [22 (L2/3 IT)], [24,533], [study = GSE263468 (96%; 71%)], [20], [GSE263468 (96%)], [fable5.1 8: J 0.09], [one study: not separable from study; inside GSE263468 a region split, separable from study],
    [custom, ALL], [30 (Neuron, unresolved (study-specific))], [2,877], [study = GSE303823 (96%; 8%)], [5], [GSE303823 (97%)], [fable5.1 22: J 0.13], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (96%)],
    [custom, ALL], [36 (L2/3 IT)], [421], [study = GSE287652 (97%; 2%)], [3], [GSE287652 (97%)], [fable5.1 4: J 0.01], [one study: not separable from study],
    [custom, ALL], [37 (Neuron, unresolved (study-specific))], [8,803], [study = GSE303823 (100%; 8%)], [5], [GSE303823 (100%)], [fable5.1 9: J 0.07], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (100%)],
    [fable5.1, ALL], [21 (Unresolved)], [1,470], [study = GSE327289 (98%; 4%)], [50], [GSE327289 (98%)], [custom 3: J 0.44], [one study: not separable from study],
    [fable5.1, ALL], [22 (Neuron (unresolved))], [4,837], [study = GSE303823 (95%; 8%)], [6], [GSE303823 (95%)], [custom 37: J 0.38], [one study: not separable from study; inside the study only condition = Non-AD dementia donors (95%)],
    [fable5.1, ALL], [31 (Perivascular macrophage)], [2,671], [study = GSE327289 (100%; 27%)], [27], [GSE327289 (100%)], [custom 17: J 0.10], [one study: not separable from study],
    [fable5.1, excGSE263468], [5 (Neuron (unresolved))], [11,569], [chemistry = 10x\_v3 (99%; 69%)], [8], [GSE303823 (87%)], [custom 34: J 0.73; ClawBio 31: J 0.21], [design variable across 2 studies: technical or regional],
    [fable5.1, excGSE263468], [8 (Excitatory neuron)], [1,301], [chemistry = 10x\_v3 (100%; 63%)], [6], [GSE287652 (50%)], [custom 2: J 0.04; ClawBio 5: J 0.04], [design variable across 2 studies: technical or regional],
    [ClawBio, excGSE263468], [0 (Oligo)], [35,720], [chemistry = 10x\_v3 (93%; 61%)], [22], [GSE284141 (70%)], [custom 13: J 0.18; fable5.1 20: J 0.25], [design variable across 3 studies: technical or regional],
    [ClawBio, excGSE263468], [2 (Oligo)], [30,865], [chemistry = 10x\_v3 (99%; 61%)], [21], [GSE303823 (48%)], [custom 16: J 0.19; fable5.1 24: J 0.24], [design variable across 3 studies: technical or regional],
    [fable5.1, ALL], [32 (Oligodendrocyte)], [1,113], [chemistry = 10x\_v3 (99%; 65%)], [4], [GSE287652 (49%)], [custom 6: J 0.01], [design variable across 2 studies: technical or regional],
    [ClawBio, excGSE263468], [33 (PVM)], [229], [region = other (96%; 30%)], [12], [GSE327289 (89%)], [custom 15: J 0.02; fable5.1 18: J 0.01], [design variable across 2 studies: technical or regional],
    [custom, ALL], [28 (L4 IT)], [10,267], [region = frontal (92%; 73%)], [55], [GSE263468 (56%)], [fable5.1 4: J 0.26], [design variable across 4 studies: technical or regional],
    [custom, ALL], [5 (Doublet (astro-oligo))], [3,450], [sort = unsorted (100%; 67%)], [26], [GSE243292 (51%)], [fable5.1 19: J 0.00], [design variable across 2 studies: technical or regional],
    [custom, excGSE263468], [4 (Doublet/ambient)], [13,861], [the PMI median split = lt\_median (94%; 54%)], [21], [GSE284141 (60%)], [fable5.1 5: J 0.08; ClawBio 11: J 0.04], [donor-level covariate across donors: candidate biology or a donor-level confound],
  )]
  , caption: [#strong[Table 3.2.] The clusters one metadata value defines, by B1's rule, with the donors and studies behind them and B1's reading of each.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Rule (B1): at least 90% of the cluster's nuclei with a recorded value carry one value, the share expected from the cluster's own cell classes is below 75%, and the value is recorded for at least half its nuclei; or one donor holds 90%, or two donors do. Each cluster gets one explanation, following the nesting of the design: donor, then study, then design variables that vary between libraries, then donor-level covariates. 'Expected': the share of that value predicted from the cluster's class make-up. Best match: the other team's cluster holding most of these nuclei (shared nuclei matched by study and barcode), with the Jaccard index. The reading is the interpretation B1's rule attaches (artefact or a donor's own state, not separable from study, technical or regional, candidate biology); it is inferred, not measured. B1's full reading, its QC flags and its donor-level tests are in the table file. Table file: `analyses/report/tables/tab3-2_structure-defined.tsv`.

]
]
]
#page(flipped: true)[
#figure(image("../figures/fig3-3_structure-dominance.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.3.] Cluster-by-covariate composition. One row per resolution-1 Leiden cluster of each team's object (number and the team's label), one column per covariate; shade: the share of the cluster's nuclei, among those with a recorded value, that carry the covariate's most common value (a donor column near 1 means one donor makes the cluster; APOE, age and PMI are recorded for a few studies only, so their shares rest on those studies; white: no value recorded). n90: donors needed to make up 90% of the cluster. Orange: the 48 clusters B1's rule calls defined by one value, boxed on the covariate that defines them (at least 90% one value, a share expected from the cluster's own cell classes below 75%, the value recorded for at least half its nuclei; or one or two donors holding 90%). Counts of nuclei; no intervals. Source: B1 `cluster_composition_all.tsv`, `clusters_defined_by_metadata.tsv` (five pooled objects: custom, fable5.1 and ClawBio excGSE263468; custom and fable5.1 ALL).
  ]
)
<fig-structure-dominance>

]
== Where the three teams agree and disagree
<where-the-three-teams-agree-and-disagree>
#strong[They agree] on cell types (broad class agreement on shared nuclei 96.5 to 99.3%, Table 3.3), on what does not structure the data by the variance test (sex and APOE ε4 stay within the null in every object, with or without the design held fixed, although sex segregates neighbourhoods in ALL custom; the sort does not move same-class nuclei within donors in either ALL object), and on two artefact clusters (the one-donor ependymal cluster, and the GSE303823 DLB/PDD neurons where those donors are kept).

#strong[They disagree on how much donor and study remain]: donor explains custom 23.4%, fable5.1 4.0%, ClawBio 18.6% of the within-class variance in excGSE263468, study custom 4.1%, fable5.1 1.3%, ClawBio 8.3%. fable5.1 integrated by sample, custom by study-chemistry batch, ClawBio by library with scVI on the genes all six studies share (B1's account of the teams' pipelines). B1 reads the differences below as following from this. #strong[On whether disease structures the embedding]: under B1's null AD against control exceeds it in custom's objects only; with the design held fixed, only in ALL custom, where it cannot be separated from age and PMI. B1 reads this as the lighter integration leaving more donor and disease signal; the embedding alone cannot say which team is right. #strong[On which clusters exist]: the resolution-1 clusterings agree only moderately (ARI 0.49 to 0.56, NMI 0.77 to 0.78 on shared nuclei), and the clusters that carry metadata are the ones that differ: the donor-defined clusters are each team's own, ClawBio alone splits oligodendrocytes by chemistry, custom and fable5.1 alone split astrocytes in two. #strong[On region and chemistry inside GSE263468 donors]: both exceed the null in both ALL objects, and are 7 to 10 times larger in custom than in fable5.1 with the other held fixed, a description rather than a calibrated comparison, since the embeddings differ in size and construction.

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
== A donor-level association: astrocytes
<a-donor-level-association-astrocytes>
No cluster is defined by AD, but B1's donor-level test finds an AD shift in the same astrocyte state in two teams' clusterings. In excGSE263468, custom and fable5.1 each split astrocytes into two large clusters, which B1 identifies from the teams' marker notes as protoplasmic (SLC1A2, GPC5) and GFAP-high (the marker reading is B1's; its tables do not hold markers). The GFAP-high clusters match across the two teams with Jaccard 0.42. AD donors have a larger share of their astrocytes in the GFAP-high cluster: custom cluster 8, +23 percentage points (p = 0.022, q = 0.19; 30 AD and 16 control donors from five studies); fable5.1 cluster 11, +13 percentage points (p = 0.003, q = 0.046; 35 AD and 19 control donors from five studies). These are per-donor proportions compared within study and averaged across studies with at least two donors of each group, with labels permuted within study (999 permutations; BH within object over its clusters); B1's setting includes GSE327289's sorted nuclei. ClawBio keeps one large astrocyte cluster (30,677 nuclei, 85% of its astrocyte-majority nuclei) and three small ones; two of these are donor-defined and lie almost wholly inside custom's GFAP-high cluster (ClawBio 27: 99% of it inside custom 8 and ClawBio 28: 96% of it inside custom 8). In the ALL pool neither team splits astrocytes: each has one astrocyte cluster holding at least 10% of its astrocytes. B1 reads the shift as candidate biology (reactive astrocytes in AD) and passed it to the composition analysis, which is testing it (B3, section 5). The smallest BH q for a sex association in any cluster is 0.15.

#strong[The independent review's assessment: a candidate, not two-team evidence.] The review reproduced B1's test (custom p = 0.027 with 4,999 permutations) and found:

- #emph[The two teams' agreement is not independent evidence.] Both tests use the same donors and largely the same nuclei; the per-donor GFAP-high shares of the two teams correlate at r = 0.55 (Spearman 0.67; 56 donors in both). It shows the shift survives a change of clustering, not that it replicates, and the astrocyte pair was singled out after the fact among B1's several hundred cluster tests.
- #emph[Custom's version is not robust to leaving out a study.] Without GSE138852 (p = 0.11), GSE284141 (p = 0.12) and GSE303823 (p = 0.098) it no longer reaches p \< 0.05; fable5.1's stays at p ≤ 0.017 whichever study is left out. The sign is negative in GSE243292 in both teams. Custom's GFAP-high cluster absorbs whole donors: three AD donors have at least 98% of their astrocytes in it (AD1\_AD2 of GSE138852, against 53% in fable5.1, D04 of GSE284141, against 37% in fable5.1 and ADD\_5 of GSE303823, against 33% in fable5.1).
- #emph[It partly tracks tissue composition.] The donor's oligodendrocyte share predicts the GFAP-high share and is higher in AD donors (custom +8.7 points, p = 0.073; fable5.1 +5.9 points, p = 0.14). Adjusted for it, the shift is custom +15.6 points (p = 0.081); fable5.1 +10.7 points (p = 0.006). Oligodendrocyte share may itself rise with neuron loss in AD, so this is a sensitivity analysis, not a correction.
- #emph[The only test in independent donors is null (exploratory).] Neither ALL clustering splits astrocytes at the teams' resolution; at a finer resolution ALL custom does, and in GSE263468's 28 donors (17 AD, 11 controls) the shift is −5.4 percentage points (p = 0.53). It uses a resolution the team did not annotate, and GSE263468's region and chemistry mix differs by condition (review, finding 2; this number is in the review's text only).

None of ClawBio's astrocyte clusters shows an AD shift (p ≥ 0.13).

B1's table holds two other donor-level AD associations at q \< 0.05 that its report does not discuss, both in ALL custom: cluster 4 (Low-quality / mixed, 22,917 nuclei), +12.6 percentage points of the donor's unresolved or low-quality nuclei (p = 0.001, q = 0.035; 42 AD and 25 control donors) and cluster 25 (Lamp5, 16,566 nuclei), +4.5 percentage points of the donor's inhibitory nuclei (p = 0.002, q = 0.035; 44 AD and 29 control donors). They are listed here as found, not interpreted. Both are led by GSE263468 and so carry the exchangeability problem of the design-fixed correction above; a QC cluster that tracks condition is more likely chemistry or library quality than biology (the review's reading, not tested).

== The teams' embeddings, as pictures
<the-teams-embeddings-as-pictures>
Figure 3.4 shows the three teams' UMAPs of the excGSE263468 pool coloured by donor, study, condition and sex. It is there to orient the reader. Distances and apparent separations in a UMAP are not measurements, and nothing in this section is concluded from it.

#figure(image("../figures/fig3-4_structure-umap.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.4.] The three teams' UMAPs of the excGSE263468 pool, side by side, coloured by donor, study, condition and sex (60,000 random nuclei per object, as B1 sampled them; donors per object in the column titles). A picture only: distances and cluster sizes in a UMAP are not measurements, and no conclusion of this section rests on these panels; the measurements are in the ranking and mixing figures. ClawBio's object has no Non-AD dementia nuclei (those donors were removed). The ALL layouts are in B1's `figures/fig3_layout_<object>.png`. No interval. Source: B1 `results/sort_audit/analyses/metadata_structure/results/<object>/layout_subsample.parquet` on NEMO, copied read-only to `analyses/report/inputs/b1_layouts/` (custom, fable5.1 and ClawBio excGSE263468 objects).
  ]
)
<fig-structure-umap>

== What was not covered, and what to keep in mind
<what-was-not-covered-and-what-to-keep-in-mind>
- #strong[Not covered.] The ClawBio ALL object (absent when B1 ran). kBET (it treats the nuclei of a neighbourhood as independent draws and saturates at this size), silhouette by covariate (shown to reward poor integration; Rautenstrauch and Ohler 2025) and gene-level variance partitioning (it needs the counts and is differential expression's ground, section 6). No re-embedding or re-clustering: that is section 4.
- #strong[Cross-check.] ClawBio PR \#542's scIB re-implementation (cell-type-adjusted iLISI on 30,000 nuclei per object) puts donor among the least-mixed covariates in every object (scaled CiLISI 0.06 to 0.10) and sex and APOE among the most mixed (0.43 to 0.89). In excGSE263468, region and sort are as unmixed as donor (0.03 to 0.17), which there reflects study (B1 `pr542_cross_check.tsv`).
- #strong[Effect sizes are cell-weighted.] Donors with many nuclei count more in the variance shares; the permutation null keeps that weighting, so the tests stay valid.
- #strong[The classes come from the teams' labels], made from the same clusters. Adjusting for them removes composition, and also any covariate effect large enough to have changed a cluster's label.
- #strong[Thin covariates.] In excGSE263468, PMI is recorded for one study (GSE284141), age for two studies (GSE284141; GSE327289) and APOE for two studies (GSE243292; GSE327289, 23 of 71 donors): tests of these speak for those studies only. Inside GSE327289 every non-AD dementia donor and every AD donor was sequenced in a different batch, and only some controls share the AD donors' batch: the four-level condition is confounded with batch, and AD against control is not clean of it either (the review's correction of B1's 'clean').
- #strong[Multiplicity.] Each object has 9 to 13 covariates with a permutation null; B1's BH q-values within object are in the table file of Table 3.1. The 90% and 75% thresholds of the cluster rule are provisional.

#strong[Checked against B1's tables.] Every number above is computed from B1's tables and, where marked, the independent review's. Where B1's report reads them differently, the table is followed here; the independent review found each of these too:

- B1's report says no cluster is defined by PMI and that every defined cluster is a donor, a study or a design variable; its table defines excGSE263468 custom cluster 4 by the PMI median split (a donor-level covariate). The report lists it as a QC class (doublet/ambient), its table's reading as candidate biology or a donor-level confound. Within this pool PMI is one study's, so the definition is a GSE284141 effect (above), and B1's two tables give different expected shares for it.
- The report says the mixing statistics agree with the variance ranking in order and direction; the descriptive mixing ratio orders the covariates differently (donor among the most mixed), and eight mixing tests of donor-level covariates fall below their null where the variance test does not (above).
- The report gives Jaccard ≤ 0.06 for every donor-defined cluster's best match in another team; two reach 0.18 (ClawBio's donor-defined astrocyte clusters inside custom's GFAP-high cluster).
- The report says ClawBio keeps one astrocyte cluster; it keeps one large one and three small ones.
- The report mentions only the astrocyte association; the table has two more at q \< 0.05 (above).

#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[Independent statistical review of B1] (`analyses/review/B1_structure_review.md`, checks in `analyses/review/B1_checks/`). Verdict: #emph[Sound with corrections, two of them major.] Every R² and permutation p in B1's tables reproduces exactly. Its corrections are carried into this section:

- the design-fixed null (condition, AD against control, the PMI split; above);
- sex and the neighbour tests (above);
- the astrocyte shift as a candidate, with its reasons (above);
- chemistry and region at about half the stated size, and the sort's mixing (above);
- the cluster rule's chance calibration and the PMI cluster's exception (above);
- metadata facts other sections rely on: GSE243292's XIST is measured (and male-like), not absent; in GSE327289 AD against control is not clean of batch (every AD donor in one batch); the condition field differs between objects, so `donor_flags.tsv` should be used (sections 1, 5 and 6).

B1 has published corrected tables; the design-fixed results above come from them.

]
= 4. Do the cell populations hold? (B4)
<do-the-cell-populations-hold-b4>
#block(fill: luma(246), stroke: (paint: luma(150), dash: "dashed", thickness: 0.6pt), inset: 8pt, radius: 2pt, width: 100%)[
#strong[Running: B4] (`analyses/metadata_sensitivity_clustering/`). Do the cell populations (embedding and clustering) hold in each half of each flag? This section is filled when B4 hands back its report, methods and tables; nothing from its partial outputs is used here.

Planned figures and tables (numbers reserved):

- Table 4.1: Flag by half: each stability measure, its percentile among matched random subsets, verdict.
- Figure 4.1: Each stability measure per flag half against matched random subsets and the seed-to-seed ceiling.
- Figure 4.2: Recovery of each full-data cluster in each half.
- Table 4.2: Seed-to-seed variation of the full-data clustering.
- Figure 4.3: Full-data and half UMAPs coloured by the full-data clusters (display only).

]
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

- #strong[GSE327289] (NeuN−/OLIG2− selected) is now compared only on what it contains, log2(microglia/astrocyte). Its AD effect there runs opposite to the unsorted studies: the difference is −1.9 to −0.5 log2 (p 0.003 to 0.437; p \< 0.05 in 4 of 6 labelling-by-pool fits; weakest fable5.1 in ALL (−0.5, p 0.44)). It is one study of another region and cohort, so it is not separable from study. It also depends on whose labels are used: GSE327289's own AD effect ranges from −1.40 to −0.19 log2 on the same donors (review addendum).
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
#block(fill: luma(246), stroke: (paint: luma(150), dash: "dashed", thickness: 0.6pt), inset: 8pt, radius: 2pt, width: 100%)[
#strong[Running: B2] (`analyses/metadata_sensitivity_de/`). Does cell-type differential expression, AD against control, hold in each half of each flag? This section is filled when B2 hands back its report, methods and tables; nothing from its partial outputs is used here.

Planned figures and tables (numbers reserved):

- Figure 6.1: Differential expression: the full-data AD-against-control genes per cell type, both pools.
- Figure 6.2: Differential expression: verdict for each flag and cell type.
- Table 6.1: Differential expression: flag by cell type, replication against matched random subsets, interaction, verdict.
- Figure 6.3: Differential expression: agreement of each half with the full data against matched random subsets.
- Figure 6.4: Differential expression: genes with a flag-by-condition interaction against the permutation null.

]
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

#figure(image("../figures/fig7-1_claims-grid.svg", width: 100.0%),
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
With three of five analyses in, and two of them corrected after review, the flag-by-finding matrix (Figure 0.1, Table 0.1) reads as follows.

- #strong[Which metadata matters.] For the embedding, donor and library dominate, and region and chemistry structure nuclei of the same donor inside GSE263468. Whether disease, sex, APOE, age or PMI structure it depends on the test and on how the library design is held: the variance test with B1's null finds sex in no object, the neighbour test finds sex segregating in one, and the review's design-fixed test leaves AD beyond the null in one object only, alongside age and PMI there (section 3; B1 is correcting). For composition, no flag robustly modifies the finding, at a power that sees only large modifications (section 5). For the published claims, the question cannot be answered (section 7).
- #strong[What is robust so far.] The lower GABAergic share in AD holds with every team's labels, in both pools and under every model B3 tried except study treated as random. The higher microglial share has the same direction everywhere but is weaker. No metadata-defined cluster carries AD, sex, APOE or age, though by chance few would be expected to.
- #strong[Where the teams' pipelines disagree.] Integration strength decides how much donor and disease structure remains in an embedding (section 3); labels change composition effect sizes in the smaller pool and GSE327289's microglia/astrocyte effect, but not the direction of the finding (section 5).
- #strong[Candidates, not findings.] The GFAP-high astrocyte shift (B1, B3 addendum); the PMI-by-condition interaction for microglia (B3); GSE327289's opposite microglia/astrocyte effect (one study).
- #strong[What cannot be said yet.] Whether the cell populations themselves (B4) and differential expression (B2) hold; both are running.

= 9. Limitations
<limitations>
- #strong[Not blind, and after quality control.] See the summary. A composition difference that a team's annotation created would pass through every analysis unchanged.
- #strong[Power.] Most studies have few donors of a condition, and most flags vary inside one study at most. Null verdicts are statements about large effects only.
- #strong[Confounding with study.] Chemistry, region and sort are not separable from study in excGSE263468, and are separable in ALL only through GSE263468, where region, chemistry and age are themselves entangled with condition. In GSE327289 condition is entangled with sequencing batch (section 1).
- #strong[The condition definition] mixes pathological and clinical criteria across studies, and "control" includes low-pathology donors without a control diagnosis.
- #strong[Decisions made after results.] B3's revised rule and core-class threshold, B5's sensitivity analyses and B3's astrocyte test were set after earlier results were known; each section says which.
- #strong[Independent review.] B3 and B5: sound after correction (reviews `analyses/review/B3_composition_review.md`, `B5_claims_review.md`, with addenda). B1: sound with corrections, two of them major; B1 is correcting (`analyses/review/B1_structure_review.md`). B2 and B4 not yet reviewed.
- #strong[What the design cannot see.] Anything below the broad cell classes for composition; any effect the teams' quality control removed; anything in the ClawBio ALL object, which did not exist.

= Appendix
<appendix>
== A. Build and provenance
<a.-build-and-provenance>
This report was built on 2026-11-13 14:20 UTC by `analyses/report/scripts/build_report.sh`, from the analyses' tables at the versions identified by checksum in the table below. Track B's repository was at commit 9458ea5 on branch `metadata-sensitivity` (2026-11-13 14:19); the report folder may hold changes not yet pushed there. Every number in the text, figures and tables is produced by a script from those tables; none is typed by hand. The log of Track B is `docs/log-track-b.md`, and each analysis keeps an `actions_reasons_log.txt` of every step and job.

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
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B1.tsv`], [e239469f8a12], [2026-11-13 14:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B1.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B3.tsv`], [947baa71fa21], [2026-11-13 14:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B3.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B5.tsv`], [aa237aacbe99], [2026-11-13 14:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B5.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/scripts/review_notes.tsv`], [f0e6794cb7ec], [2026-11-13 14:17], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/review_notes.tsv`], [],
    [Table 1.1, Figure 1.1, Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5, Figure 3.1, Figure 3.2], [`analyses/metadata_structure/tables/donor_flags.tsv`], [2dfa51fd3b8c], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/donor_flags.tsv`], [`…/analyses/metadata_structure/tables/donor_flags.tsv`],
    [Table 1.1], [`analyses/metadata_structure/tables/object_keys.tsv`], [e421bca48dde], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/object_keys.tsv`], [`…/analyses/metadata_structure/tables/object_keys.tsv`],
    [Table 1.1], [`analyses/report/inputs/nemo_object_stat.tsv`], [e65dabe42014], [2026-11-13 13:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/nemo_object_stat.tsv`], [],
    [Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5], [`analyses/metadata_structure/tables/library_flags.tsv`], [3c5289466220], [2026-11-13 14:11], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/library_flags.tsv`], [`…/analyses/metadata_structure/tables/library_flags.tsv`],
    [Table 1.2], [`analyses/metadata_structure/tables/metadata_inventory.tsv`], [c88ceb72294c], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/metadata_inventory.tsv`], [`…/analyses/metadata_structure/tables/metadata_inventory.tsv`],
    [Table 1.3], [`analyses/metadata_structure/tables/flag_medians.json`], [58e10a53c192], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_medians.json`], [`…/analyses/metadata_structure/tables/flag_medians.json`],
    [Figure 1.2, Table 1.4], [`analyses/metadata_structure/tables/flag_donor_counts.tsv`], [2c419b4eb178], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_donor_counts.tsv`], [`…/analyses/metadata_structure/tables/flag_donor_counts.tsv`],
    [Table 2.1], [`analyses/report/scripts/analyses.json`], [b99b262a3c4f], [2026-11-13 14:15], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/analyses.json`], [],
    [Figure 3.1, Table 3.1, Figure 3.2], [`analyses/metadata_structure/tables/covariate_ranking.tsv`], [15a68b47ba36], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/covariate_ranking.tsv`], [`…/analyses/metadata_structure/tables/covariate_ranking.tsv`],
    [Figure 3.1, Table 3.1], [`analyses/metadata_structure/tables/covariate_ranking_wide.tsv`], [28410d636e72], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/covariate_ranking_wide.tsv`], [`…/analyses/metadata_structure/tables/covariate_ranking_wide.tsv`],
    [Figure 3.1, Table 3.1], [`analyses/review/B1_checks/rv_perm_all_objects.tsv`], [ee92402f7719], [2026-11-13 13:54], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/review/B1_checks/rv_perm_all_objects.tsv`], [`…/analyses/review/B1_checks/rv_perm_all_objects.tsv`],
    [Figure 3.3], [`analyses/metadata_structure/tables/cluster_composition_all.tsv`], [0d308149fec9], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/cluster_composition_all.tsv`], [`…/analyses/metadata_structure/tables/cluster_composition_all.tsv`],
    [Figure 3.3, Table 3.2], [`analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`], [d20d33b2bfb6], [2026-11-13 14:19], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`], [`…/analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`],
    [Table 3.3], [`analyses/metadata_structure/tables/cross_team_agreement.tsv`], [61e7b240ed95], [2026-11-13 13:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/cross_team_agreement.tsv`], [`…/analyses/metadata_structure/tables/cross_team_agreement.tsv`],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_clawbio.parquet`], [cf7cc0bddc6f], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_clawbio.parquet`], [],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_custom.parquet`], [db3409433fad], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_custom.parquet`], [],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_fable.parquet`], [a89ee46d88ba], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_fable.parquet`], [],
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
