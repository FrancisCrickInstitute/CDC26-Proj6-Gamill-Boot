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
      #h(1fr) Provisional version, built 2026-11-13 14:05 UTC · Track B repository commit 0b1b07d (branch metadata-sensitivity)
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
  #text(8.5pt, fill: luma(90))[Provisional version, built 2026-11-13 14:05 UTC · Track B repository commit 0b1b07d (branch metadata-sensitivity)]
]

#block(above: 0.8em, below: 0.6em, text(12pt, weight: "bold", fill: accent)[Contents])
#outline(title: none, depth: 2, indent: auto)

#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Provisional.] 3 of the 5 analyses are in this version (B1, B3, B5); the others (B4, B2) are still running and their sections are placeholders. An independent statistical review has qualified B3 (composition) and B5 (claims); both are correcting their analyses, and their corrected tables will replace the results shown here. Where the review qualifies a result, this report says so beside it.

]
= Summary
<summary>
#strong[The question.] On the pooled Tier 1 and Tier 2 single-nucleus data, which metadata structures the data, and do the findings (cell populations, cell-type composition, differential expression, the published claims) hold when the data are split by a metadata flag such as sex? Every analysis uses donors as the unit, tests a flag directly with a flag-by-condition interaction, and compares each half with random subsets of the same size, so that a loss of power is not read as an effect.

#strong[What the answer is so far.]

- #strong[The donor is the largest structure in every team's embedding; sex barely structures any.] Donor (or library) explains 4.0% to 23.4% of the within-class variance of the embeddings, depending on the team's integration; then nuclear depth, within-study batch, study and region. On the variance test, AD against control exceeds a within-study permutation null only with custom's integration, and sex in 0 of 5 objects; the neighbour-mixing test is below its null in 4 further cases (sex in ALL custom (q 0.002), AD against control in ALL fable5.1 (q 0.033), APOE in excGSE263468 custom (q 0.023) and age in excGSE263468 custom (q 0.038)). PMI structures the embedding in ALL only, through its median split in ALL custom (p 0.009, q 0.017); numeric PMI is within its null in every object, and in ALL PMI is recorded for only 61 donors of GSE263468 and GSE284141. Of the 48 clusters that one metadata value defines, none is defined by condition, AD against control, sex, APOE or age; every one is a donor, a study or a design variable, except 1 defined by the PMI split: custom's excGSE263468 cluster 4 (Doublet/ambient, 13,861 nuclei, 60% of them from GSE284141). In that pool PMI is recorded only for GSE284141, so only those nuclei carry a value, and 94% of them are below the pool's median. That reflects that study, not PMI as a property of donors across studies (section 3).
- #strong[The composition finding: fewer GABAergic neurons and more microglia in AD, the microglia increase the weaker of the two.] With sorted material excluded and study as a covariate, the GABAergic share is lower in AD with all three teams' labels (log2 −0.63 to −0.50 in ALL) and the microglial share higher (+0.54 to +0.59); the GABAergic change passes BH q \< 0.05 with 2 of three labellings in ALL, microglia with 0. The independent review confirms the computation; with its corrected intervals the microglia increase is not established under a random-effects meta-analysis, while the GABAergic decrease holds (section 5).
- #strong[No flag meets B3's rule for changing that finding, but this is a statement about power, not an absence of effect.] The review finds that only an interaction large enough to reverse the effect could have been detected, and that a within-study interaction model makes the post-mortem interval cross the rule for microglia, on one study and fragilely. The sorted-material results are mostly an artefact of the log-ratio method and are not findings (section 5).
- #strong[The published claims: whether they hold in each half cannot be answered with these claims.] 41 of 59 claims are testable; under the registry's rule 9 are reproduced in the full data, 6 of them only at an uncorrected threshold. None of the 9 has a half with at least three donors of each group, and the interaction tests detect only very large differences (section 7).
- #strong[Several flags cannot be tested at all.] In the excGSE263468 pool, Chemistry, Region, Sort and APOE4 split along study lines (not separable from study); in ALL they become testable only through GSE263468's donors (section 1).

#figure(image("../figures/fig0-1_summary-matrix.svg", width: 100.0%),
  caption: [
    #strong[Figure 0.1.] Which metadata matters for which finding, so far. Rows: the eight flags; columns: the five kinds of finding, one per analysis; one panel per pool. Colour: the analysis's verdict for that flag over all the cell classes, clusters or claims it tested (any 'matters' makes the cell 'matters'). 'Matters' for the embedding (B1) means the flag explains more within-study variance than a restricted permutation of donors gives; for the other analyses it means the flag changes the AD-against-control finding beyond what matched random subsets and the interaction test allow. 'Not separable': the flag splits along study lines. 'Not assessable': too few donors of a condition in a half, or not testable. Dashed: analysis still running. †: the independent statistical review qualifies the cell (table below and section 9). Verdicts, no intervals; donors and intervals are in each section. Source: each section's verdict table (`build/verdicts/`), from the analyses' own tables.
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
    [excGSE263468], [Sex], [no detectable effect (within the null in all three objects)], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 1) † review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (0 of 9 reproduced claims assessable; 17 others tested) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [excGSE263468], [Chemistry], [not separable (constant within every study)], [awaiting result (running)], [not separable (split along study lines)], [awaiting result (running)], [not separable (constant within every study) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [excGSE263468], [Region], [not separable (constant within every study)], [awaiting result (running)], [not separable (split along study lines)], [awaiting result (running)], [not separable (constant within every study) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [excGSE263468], [Sort], [not separable (constant within every study)], [awaiting result (running)], [not separable (split along study lines) † review: shifts mostly a log-ratio artefact of classes absent from GSE327289], [awaiting result (running)], [not separable (constant within every study) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [excGSE263468], [APOE4], [no detectable effect (within the null in all three objects; mixing test below its null (p \< 0.05) in custom, fable5.1, ClawBio; recorded for 38 donors of two studies (GSE243292, GSE327289))], [awaiting result (running)], [not assessable (\< 3 units in a half)], [awaiting result (running)], [not assessable (0 of 9 reproduced claims assessable; 14 others tested) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [excGSE263468], [Age], [no detectable effect (within the null in all three objects; mixing test below its null (p \< 0.05) in custom, ClawBio; numeric age within its null (q 0.32 to 0.43); recorded for 87 donors of two studies (GSE284141, GSE327289))], [awaiting result (running)], [not assessable (\< 3 units in a half)], [awaiting result (running)], [not assessable (0 of 9 reproduced claims assessable; 14 others tested) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [excGSE263468], [PMI], [no detectable effect (p \< 0.05 but q ≥ 0.05 in custom, ClawBio; mixing test below its null (p \< 0.05) in fable5.1; numeric pmi within its null (q 0.19 to 0.44); recorded for 16 donors of one study (GSE284141))], [awaiting result (running)], [not assessable (\< 3 units in a half)], [awaiting result (running)], [not assessable (0 of 9 reproduced claims assessable; 3 others tested) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [excGSE263468], [Study left out], [not separable (study itself: no null; 1.3 to 8.3% of within-class variance)], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 2) † review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (n/a: each claim is tested in its own study) † review: cannot be answered with these claims (no reproduced claim has an assessable half; interaction tests detect only very large differences)],
    [ALL], [Sex], [no detectable effect (within the null in both objects; mixing test below its null (p \< 0.05) in custom)], [awaiting result (running)], [no detectable effect (10 classes tested) † review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Chemistry], [matters (beyond the null (q \< 0.05) in custom (p 0.001, q 0.003); fable5.1 (p 0.001, q 0.003))], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 2) † review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Region], [matters (beyond the null (q \< 0.05) in custom (p 0.001, q 0.003); fable5.1 (p 0.001, q 0.003))], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 6) † review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Sort], [no detectable effect (within the null in both objects)], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 9) † review: not a within-donor test; the paired NeuN+ analysis is null; review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [APOE4], [no detectable effect (within the null in both objects; recorded for 83 donors of three studies (GSE243292, GSE263468, GSE327289))], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 1) † review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Age], [no detectable effect (within the null in both objects; numeric age within its null (q 0.25 to 0.52); recorded for 133 donors of three studies (GSE263468, GSE284141, GSE327289))], [awaiting result (running)], [not assessable (\< 3 units in a half)], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [PMI], [matters (beyond the null (q \< 0.05) in custom (p 0.009, q 0.017); not in fable5.1 (p 0.031, q 0.067); numeric pmi within its null (q 0.12 to 0.37); recorded for 61 donors of two studies (GSE263468, GSE284141))], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 3) † review: under a within-study interaction PMI meets the rule for microglia; one study, fragile, confounded with chemistry; review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Study left out], [not separable (study itself: no null; 2.4 to 3.1% of within-class variance)], [awaiting result (running)], [no detectable effect (10 classes tested; 1 crit. in 1) † review: only an interaction large enough to reverse the effect could be detected], [awaiting result (running)], [not assessable (claims are from the six excGSE263468 studies)],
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
#strong[Metadata facts that affect every analysis] (B1, from the deposits and the barcodes):

- #strong[GSE243292 is 10x v2 and male-only.] Its chemistry is stated nowhere; all its barcodes are in the 10x v2 whitelist. Its sex comes from chrY detection alone: the deposit has no XIST counts.
- #strong[In GSE327289, condition coincides with sequencing batch for the tauopathies.] Every non-AD dementia donor was sequenced in one batch and every AD donor in another; controls are in both. AD against control is clean there; the non-AD dementia contrast is not.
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
#strong[Version of the flags.] B1's flag tables are live. This section reads the version of 2026-11-13 13:18 UTC (SHA-256 e010fa2815df). The results of B3 and B5 shown in this version were computed on an earlier version, in which GSE138852's pooled libraries had no sex; B1 has since assigned one to each, as each library is single-sex. Those libraries are therefore outside the sex halves of sections 5 and 7.

= 2. How each question was tested
<how-each-question-was-tested>
#strong[Rules shared by every analysis.] The donor is the unit of replication (in GSE138852, the pooled library); cells are never replicates. The primary contrast is AD against control. Whether a flag matters is tested directly, by a flag-by-condition interaction in one model of all donors, not by comparing significance in two halves. Each half is compared with many random subsets of the same numbers of donors, so that a half that finds less because it is smaller is not read as an effect. A flag that splits along study lines is "not separable"\; a half with fewer than three donors of a condition is "not assessable". Details are in each analysis's `methods.md`.

- #strong[Metadata structure (B1).] Share of each team's embedding variance explained by each covariate within cell class (cell-type-adjusted principal component regression, scIB definition), tested against a restricted permutation null that shuffles donors within study or libraries within donor; neighbour mixing on the teams' own graphs; clusters in which one metadata value makes up at least 90% of the nuclei.
- #strong[Cell populations (B4).] Running; see section 4.
- #strong[Composition (B3).] Per donor, each class's centred log-ratio; AD against control with study as a covariate (limma, robust empirical Bayes; propeller as a cross-check); the flag-by-condition interaction; each half against 1,000 random subsets matched on donors per study and condition. A flag "matters" for a class only if the interaction has BH q \< 0.05 and a half departs from the full data beyond the matched subsets. Three teams' labels in turn.
- #strong[Differential expression (B2).] Running; see section 6.
- #strong[Published claims (B5).] Each of the registered claims tested within its own study on donor pseudobulk (edgeR quasi-likelihood; paired within donors for state-against-reference claims), in each half with at least three donors per group, against 200 matched random subsets, and with a flag-by-condition interaction; verdicts by the team's `ad-sc-claim-reproducer` rule.

#figure(
  align(center)[#table(
    columns: (5.71%, 35.71%, 21.43%, 4.29%, 8.57%, 7.14%, 8.57%, 8.57%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Analysis], [Question], [Folder], [Report section], [Status], [Brought in], [report.md checksum], [methods.md checksum],),
    table.hline(),
    [B1-flags], [The metadata inventory and the per-donor flags (B1, step 1).], [analyses/metadata\_structure/], [1], [in this report], [2026-11-13], [6b86a73e84d5], [56d5b7b55c8f],
    [B1], [Which metadata structures each team's embedding and clustering, and which clusters one metadata value defines?], [analyses/metadata\_structure/], [3], [in this report], [2026-11-13], [6b86a73e84d5], [56d5b7b55c8f],
    [B4], [Do the cell populations (embedding and clustering) hold in each half of each flag?], [analyses/metadata\_sensitivity\_clustering/], [4], [awaiting result], [], [], [],
    [B3], [Does cell-type composition, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_composition/], [5], [in this report], [2026-11-13], [91b5b83b0fe4], [5e1f349ca962],
    [B2], [Does cell-type differential expression, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_de/], [6], [awaiting result], [], [], [],
    [B5], [Do the 59 published claims hold in each half of each flag?], [analyses/metadata\_sensitivity\_claims/], [7], [in this report], [2026-11-13], [bd3f7540ee51], [bb663b11774e],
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

- The donor is the largest structure in every embedding (4.0 to 23.4% of the within-class variance), then nuclear depth (7.2 to 13.0%). Study remains at 1.3 to 8.3% after integration, against 16.4 to 23.6% before it. How much donor and study remain depends on how each team integrated.
- Of the eight flags, those that structure the embedding beyond the restricted null after BH correction are chemistry, region and the PMI median split in ALL, none in excGSE263468. Chemistry and region are tested between the libraries of the same GSE263468 donors; in excGSE263468 they, and the sort, are constant within every study and so not separable from study. The PMI split reaches p \< 0.05 in four of five objects but BH q \< 0.05 only in ALL custom (q = 0.017); numeric PMI stays within its null everywhere (q 0.12 to 0.44), and in ALL PMI is recorded for two studies only. Sex, APOE ε4 and age stay within their null in every object. The NeuN sort does not move nuclei of the same class within a donor.
- AD against control exceeds the null in the custom objects only (excGSE263468 custom and ALL custom; BH q \< 0.05 in ALL custom); not in excGSE263468 fable5.1 (p = 0.10), excGSE263468 ClawBio (p = 0.058) and ALL fable5.1 (p = 0.40).
- 48 clusters are defined by one metadata value under B1's rule: 23 by one or two donors, 16 by a study, eight by a design variable (chemistry, region or sort) and one by a donor-level covariate (the PMI split, in a cluster the custom team labelled doublet/ambient; the definition rests on GSE284141 alone, the only study of that pool with PMI, so it is a study effect, not a PMI one). None is defined by AD against control, sex, APOE or age.
- Two teams' clusterings give AD donors a larger share of astrocytes in a GFAP-high cluster. B1 reads this as candidate biology; the composition analysis (B3, section 5) is testing it.

== How strongly each covariate structures the embedding
<how-strongly-each-covariate-structures-the-embedding>
B1 measured, for each covariate, the share of the embedding's variance it explains #emph[within broad cell class]: cell-type-adjusted principal component regression (the scIB definition) on the representation each team built its neighbour graph and clusters on (Harmony PCA for custom and fable5.1, scVI for ClawBio). Adjusting for class removes 'the covariate changes the cell-type mix' (a NeuN sort moves nuclei simply by selecting neurons) and keeps 'the covariate moves nuclei of the same type'. The null is a restricted permutation (999 draws): donor-level covariates shuffled across donors #emph[within study], library-level covariates across libraries #emph[within donor]. The tested quantity is the variance the covariate explains inside study (or inside donor), so a covariate that is constant within every study of a pool has no valid null: it is #strong[not separable from study], whatever its size. Donor and library are the units of replication, study is the top of the design, and per-nucleus quality measures have effect sizes only. Figure 3.1 and Table 3.1 show the result.

#strong[Donor, depth and study.] Within cell class, donor explains custom 23.4%, fable5.1 4.0%, ClawBio 18.6% of the variance in the excGSE263468 objects and custom 15.8%, fable5.1 6.8% in ALL; library, the unit nested in donor, as much or slightly more in each object. Nuclear depth (genes and counts per nucleus) explains 7.2 to 13.0% in every object. Study explains custom 4.1%, fable5.1 1.3%, ClawBio 8.3% in excGSE263468 and custom 2.4%, fable5.1 3.1% in ALL, against 16.4 to 23.6% in the unintegrated PCA of the same objects (B1 `integration_effect.tsv`). For scale, broad cell class explains 35 to 80% of the total variance.

#strong[Covariates tested against the null.] Within-study batch exceeds its null in excGSE263468 fable5.1, ALL custom and ALL fable5.1 and not in excGSE263468 custom and excGSE263468 ClawBio. The four-level condition exceeds it in excGSE263468 custom, excGSE263468 ClawBio, ALL custom and ALL fable5.1, not in excGSE263468 fable5.1; B1 attributes most of this to the non-AD dementias (GSE303823's DLB/PDD neurons form their own clusters, below; GSE327289's tauopathy donors were all sequenced in one batch). AD against control: excGSE263468 custom 2.7% against a null mean of 1.8% (p = 0.030, q = 0.090); excGSE263468 fable5.1 0.2% against a null mean of 0.1% (p = 0.10, q = 0.25); excGSE263468 ClawBio 1.6% against a null mean of 1.3% (p = 0.058, q = 0.17); ALL custom 2.0% against a null mean of 1.2% (p = 0.004, q = 0.009); ALL fable5.1 0.2% against a null mean of 0.2% (p = 0.40, q = 0.58). In ALL, the library-level covariates inside GSE263468 donors: chemistry ALL custom 1.6% against a null mean of 0.6% (p = 0.001, q = 0.003); ALL fable5.1 0.2% against a null mean of 0.1% (p = 0.001, q = 0.003); region ALL custom 1.8% against a null mean of 0.7% (p = 0.001, q = 0.003); ALL fable5.1 0.2% against a null mean of 0.1% (p = 0.001, q = 0.003); both 8 to 10 times larger in custom than in fable5.1. Sort does not: ALL custom 0.3% against a null mean of 1.0% (p = 1.00, q = 1.00); ALL fable5.1 0.1% against a null mean of 0.1% (p = 0.95, q = 0.95). Sex (p 0.18 to 0.78), APOE ε4 (p 0.11 to 0.79), age (numeric p 0.21 to 0.43; median split p 0.08 to 0.68) and numeric PMI (p 0.08 to 0.34) stay within the null in every object. The PMI median split exceeds it in excGSE263468 custom, excGSE263468 ClawBio, ALL custom and ALL fable5.1 (BH q \< 0.05 in ALL custom); in excGSE263468, PMI is recorded only for GSE284141's donors, so that test speaks for one study.

#strong[Not separable from study.] In the excGSE263468 pool, region (detailed), chemistry, region (frontal/other) and sort are constant within every study, so they have no valid null and their within-class variance (region (detailed) 1.2 to 7.3%, chemistry 0.6 to 3.7%, region (frontal/other) 0.2 to 2.7%, sort 0.2 to 2.3%) cannot be told apart from study. In ALL they vary between the libraries of GSE263468's donors and are tested there, as above.

#figure(image("../figures/fig3-1_structure-ranking.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.1.] Which metadata structures the teams' embeddings. (a) Share of the embedding's variance that each covariate explains within broad cell class (cell-type-adjusted principal component regression, on the representation each team built its neighbour graph on: Harmony PCA for custom and fable5.1, scVI for ClawBio). Rows in B1's order (mean over the five objects). (b) The test: the variance the covariate explains inside study (donor-level covariates; batch: libraries within study) or inside donor (chemistry, region and sort in ALL, which vary between a GSE263468 donor's libraries), against 999 restricted permutations (donors shuffled within study, libraries within donor). Grey bar: null mean to its 95th percentile; ringed: one-sided p \< 0.05 (the smallest p 999 permutations give is 0.001). Italic: covariates with no valid null ('exc: not separable': constant within every study of the excGSE263468 pool, tested in ALL only). Open markers: excGSE263468 pool; filled: ALL. Donors per object: custom, excGSE263468 138, fable5.1, excGSE263468 138, ClawBio, excGSE263468 78, custom, ALL 184, fable5.1, ALL 184. Point estimates, cell-weighted; no interval on them (B1 did not resample donors); the tests treat donors (libraries) as the units. Source: B1 `covariate_ranking.tsv`, `covariate_ranking_wide.tsv`.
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
    [5], [Batch within study], [library], [4.3 (p 1.00)], [#strong[1.4 (p 0.001)]], [8.7 (p 0.32)], [#strong[3.2 (p 0.002)]], [#strong[3.8 (p 0.001)]], [libraries within study],
    [6], [Region (detailed)], [study (exc); library (ALL)], [4.0], [1.2], [7.3], [#strong[3.6 (p 0.001)]], [#strong[3.2 (p 0.001)]], [libraries within donor (ALL); excGSE263468: not separable from study],
    [7], [Study], [study], [4.1], [1.3], [8.3], [2.4], [3.1], [none: top of the design],
    [8], [Mitochondrial %], [cell], [4.9], [1.5], [--], [3.0], [1.3], [none: per nucleus],
    [9], [Condition (4 levels)], [donor], [#strong[6.9 (p 0.001)]], [0.8 (p 0.20)], [#strong[2.0 (p 0.037)]], [#strong[1.6 (p 0.001)]], [#strong[1.1 (p 0.003)]], [donors within study],
    [10], [Chemistry], [study (exc); library (ALL)], [1.1], [0.6], [3.7], [#strong[1.2 (p 0.001)]], [#strong[1.1 (p 0.001)]], [libraries within donor (ALL); excGSE263468: not separable from study],
    [11], [Age (numeric)], [donor], [1.2 (p 0.32)], [0.2 (p 0.21)], [4.3 (p 0.43)], [0.8 (p 0.21)], [0.5 (p 0.32)], [donors within study],
    [12], [G2/M score], [cell], [4.4], [0.4], [--], [0.4], [0.3], [none: per nucleus],
    [13], [Age (median split)], [donor], [0.7 (p 0.20)], [0.2 (p 0.11)], [4.4 (p 0.13)], [0.7 (p 0.080)], [0.3 (p 0.68)], [donors within study],
    [14], [S score], [cell], [3.3], [0.2], [--], [0.7], [0.2], [none: per nucleus],
    [15], [Region (frontal/other)], [study (exc); library (ALL)], [0.3], [0.2], [2.7], [#strong[1.5 (p 0.001)]], [#strong[0.8 (p 0.001)]], [libraries within donor (ALL); excGSE263468: not separable from study],
    [16], [Doublet score], [cell], [1.4], [0.7], [1.1], [1.5], [0.8], [none: per nucleus],
    [17], [PMI (median split)], [donor], [#strong[2.7 (p 0.014)]], [0.1 (p 0.053)], [#strong[1.7 (p 0.026)]], [#strong[0.4 (p 0.009)]], [#strong[0.1 (p 0.031)]], [donors within study],
    [18], [Sort], [study (exc); library (ALL)], [0.3], [0.2], [2.3], [1.1 (p 1.00)], [1.1 (p 0.95)], [libraries within donor (ALL); excGSE263468: not separable from study],
    [19], [PMI (numeric)], [donor], [2.1 (p 0.11)], [0.1 (p 0.34)], [1.3 (p 0.11)], [0.5 (p 0.078)], [0.3 (p 0.20)], [donors within study],
    [20], [APOE ε4], [donor], [1.8 (p 0.11)], [0.1 (p 0.39)], [1.7 (p 0.14)], [0.5 (p 0.27)], [0.2 (p 0.79)], [donors within study],
    [21], [AD vs control], [donor], [#strong[1.3 (p 0.030)]], [0.1 (p 0.10)], [1.1 (p 0.058)], [#strong[1.0 (p 0.004)]], [0.1 (p 0.40)], [donors within study],
    [22], [Sex], [donor], [0.7 (p 0.40)], [0.2 (p 0.78)], [1.5 (p 0.27)], [0.4 (p 0.18)], [0.1 (p 0.65)], [donors within study],
  )]
  , caption: [#strong[Table 3.1.] Covariates ranked by the share of within-class embedding variance they explain (%), with the p-value of the restricted permutation test where one exists.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Columns: the five pooled objects (team, pool). Statistic: cell-type-adjusted principal component regression (scIB definition) on each team's graph representation, as % of the embedding's within-class variance; point estimates, cell-weighted. p: one-sided restricted permutation test of the variance the covariate explains inside study (donor-level covariates; within-study batch: libraries within study) or inside donor (chemistry, region and sort in ALL: libraries within donor); 999 permutations, so p = 0.001 is the smallest possible; bold: p \< 0.05. B1's BH q within object, the observed and null values, and the mixing test are in the table file. A covariate constant within every study of a pool has no valid null and is not separable from study. Rank: B1's (mean over the five objects). Table file: `analyses/report/tables/tab3-1_structure-ranking.tsv`.

]
]
#strong[Neighbourhood mixing] (Figure 3.2) is B1's second statistic: on each team's own neighbour graph, among neighbours of the same class, how often a nucleus's neighbours carry a different value, relative to chance. The ratio depends on how many values a covariate has, so it does not rank covariates against each other: by it, donor and library are among the most mixed (mean over objects 0.79 and 0.80) and sort, chemistry and study the least (0.53 to 0.60), the reverse of the variance ranking. The cross-check's scaled CiLISI, which is normalised by the number of values, does put donor among the least mixed (0.06 to 0.10; below). Within a covariate, the mixing test inside study mostly agrees with the variance test, but not always. In eight object-covariate pairs of donor-level covariates, mixing inside study is lower than its null at p \< 0.05 while the variance stays within its null: sex in ALL custom (p = 0.001, q = 0.002); APOE ε4 in excGSE263468 custom (p = 0.010, q = 0.023); AD vs control in ALL fable5.1 (p = 0.018, q = 0.033); the age median split in excGSE263468 custom (p = 0.027, q = 0.038); APOE ε4 in excGSE263468 ClawBio (p = 0.015, q = 0.052); the age median split in excGSE263468 ClawBio (p = 0.046, q = 0.081); the PMI median split in excGSE263468 fable5.1 (p = 0.018, q = 0.094); APOE ε4 in excGSE263468 fable5.1 (p = 0.044, q = 0.094). After BH correction within object, sex in ALL custom, AD vs control in ALL fable5.1, APOE ε4 in excGSE263468 custom and the age median split in excGSE263468 custom remain below q = 0.05. B1's report says the mixing statistics agree with the ranking in order and direction; its tables show they do not on the order, and not on every test. The variance test is the one B1 designated, and the one the summary uses. For the sort in ALL, same-class nuclei of a donor's NeuN+ and all-nuclei libraries mix more than the null predicts (custom 0.83 against 0.62; fable5.1 0.94 against 0.77), though less than chance (1).

#figure(image("../figures/fig3-2_structure-mixing.svg", width: 100.0%),
  caption: [
    #strong[Figure 3.2.] Neighbourhood mixing by covariate, the second statistic B1 computed. On each team's own nearest-neighbour graph, keeping only neighbours of the same broad class: the share of a nucleus's neighbours carrying a different value of the covariate, divided by the share expected if values were spread at random within the class (1: mixed as by chance; 0: never mixed). (a) Over the whole pool, descriptive. (b) On edges inside one study (or one donor, for chemistry, region and sort in ALL), with the mean of the same restricted permutation null as the ranking (999 permutations; tick: null mean); ringed: fewer mixed than the null, one-sided p \< 0.05. Open markers: excGSE263468; filled: ALL. Donors per object: custom, excGSE263468 138, fable5.1, excGSE263468 138, ClawBio, excGSE263468 78, custom, ALL 184, fable5.1, ALL 184. Point estimates; no interval (B1 gives the null mean and p only). Source: B1 `covariate_ranking.tsv` (columns `mixing`, `mixing_within_unit`, `mixing_null_mean`, `p_mixing`).
  ]
)
<fig-structure-mixing>

== Clusters that one metadata value defines
<clusters-that-one-metadata-value-defines>
B1 called a cluster (the team's resolution-1 Leiden clusters, 34 to 39 per object) #emph[defined] by a value when that value makes up at least 90% of its nuclei, the share expected from the cluster's own cell classes is below 75% (otherwise the value is simply what nuclei of that class carry in this pool), and the value is recorded for at least half its nuclei; or when one donor holds 90% of it, or two donors do. Each cluster gets one explanation, following the nesting of the design: donor first, then study, then design variables that vary between libraries, then donor-level covariates. The thresholds are B1's and provisional; its table lists every share and expectation, so others can be read off. Figure 3.3 shows every cluster of every object; Table 3.2 lists the 48 defined ones.

#strong[What the table shows (measured).] 48 clusters across the five objects (excGSE263468 custom 13, excGSE263468 fable5.1 8, excGSE263468 ClawBio 7, ALL custom 12, ALL fable5.1 8): 23 defined by one or two donors, 16 by one study, eight by a design variable (chemistry 5, region 2, sort 1) and one by a donor-level covariate. No cluster is defined by AD against control, by the four-level condition, by sex, by APOE ε4 or by age. The one cluster defined by a donor-level covariate is excGSE263468 custom cluster 4 (Doublet/ambient, 13,861 nuclei), defined by the PMI median split: 94% of its nuclei with a recorded value come from donors below the median. #strong[This is a GSE284141 effect, not a PMI one.] In this pool PMI is recorded only for GSE284141's 16 donors (8 ≥ median and 8 \< median), so the split is a split of that study's donors. Only the cluster's GSE284141 nuclei carry a value (60% of the cluster; three studies contribute at least 5% each), and the 94% is computed on them: the rule detects that this cluster's GSE284141 nuclei come mostly from that study's shorter-PMI donors, which cannot be told apart from anything else that distinguishes those donors within GSE284141. B1's summary that no cluster is defined by PMI should be read with this: under its rule one cluster is, and that rests on one study. B1's two tables also disagree on the share expected from the cluster's class make-up: 54% in `clusters_defined_by_metadata.tsv`, 94% in `cluster_composition_all.tsv`\; with the second, the cluster would fail the rule's 75% limit. Within study, six of the study-defined clusters (excGSE263468 custom 24, excGSE263468 custom 34, excGSE263468 fable5.1 33, ALL custom 30, ALL custom 37 and ALL fable5.1 22) hold only GSE303823's non-AD dementia donors.

#strong[B1's readings (interpretation, not measurement).] B1 reads the clusters as follows; these readings are its inference from the composition, the QC medians and the teams' labels, not results of a test.

- #emph[One donor (or two):] artefact or that donor's own state, not a property of any group. Each is one team's own: the best-matching cluster in another team has Jaccard index 0.00 to 0.18 with it, and the two above 0.06 (excGSE263468 ClawBio 27 in custom 8, J 0.18, the donor 10% of it and excGSE263468 ClawBio 28 in custom 8, J 0.18, the donor 16% of it) are absorbed into larger clusters in which the donor is a minority. Counted per object: excGSE263468 custom 8, excGSE263468 fable5.1 5, excGSE263468 ClawBio 2, ALL custom 4, ALL fable5.1 4.
- #emph[Ependymal nuclei of one GSE303823 donor] (excGSE263468 custom 33, excGSE263468 fable5.1 35, ALL custom 12 and ALL fable5.1 20; the top donor holds 81 to 82%): the same nuclei in each team (Jaccard 0.89 to 0.97); dissection that included ventricle lining. Real cells with no group meaning.
- #emph[GSE303823's DLB/PDD neurons:] not separable from study and condition; most likely artefact (B1 notes a median gene count well above the class's, and the team's own notes flag an implausible inhibitory share in these samples). Not AD-related; a filter on non-AD dementia removes them.
- #emph[GSE287652's entorhinal excitatory neurons, GSE327289's sorted vascular and immune nuclei:] not separable from study; plausibly regional biology or enrichment by the sort, but region, lab and cohort are fixed within each study.
- #emph[Region inside GSE263468 (ALL custom's visual-cortex L2/3 IT neurons) and frontal L4 IT neurons across studies:] biology most likely (areal identity), the first separable from study because the same donors contributed frontal tissue too; chemistry and region are partly crossed in that design.
- #emph[Chemistry splits (ClawBio's oligodendrocytes by 10x v3 against v2; small 10x-v3-only clusters in fable5.1):] technical most likely; formally chemistry is study-level in excGSE263468.
- #emph[QC classes] (the PMI-split cluster and a sort-defined doublet cluster, both labelled doublet or ambient by the custom team): artefact.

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
#strong[They agree] on cell types (broad class agreement on shared nuclei 96.5 to 99.3%, Table 3.3), on the order of the ranking, on what does not structure the data (sex, APOE and age stay within the null in every object under the variance test; the sort does not move same-class nuclei within donors in either ALL object), and on two artefact clusters (the one-donor ependymal cluster, and the GSE303823 DLB/PDD neurons where those donors are kept).

#strong[They disagree on how much donor and study remain]: donor explains custom 23.4%, fable5.1 4.0%, ClawBio 18.6% of the within-class variance in excGSE263468, study custom 4.1%, fable5.1 1.3%, ClawBio 8.3%. fable5.1 integrated by sample, custom by study-chemistry batch, ClawBio by library with scVI on the genes all six studies share (B1's account of the teams' pipelines). B1 reads the differences below as following from this. #strong[On whether disease structures the embedding]: AD against control exceeds the null in custom only; the lighter the integration, the more donor and disease signal remain, and the embedding alone cannot say which is right. #strong[On which clusters exist]: the resolution-1 clusterings agree only moderately (ARI 0.49 to 0.56, NMI 0.77 to 0.78 on shared nuclei), and the clusters that carry metadata are the ones that differ: the donor-defined clusters are each team's own, ClawBio alone splits oligodendrocytes by chemistry, custom and fable5.1 alone split astrocytes in two. #strong[On region and chemistry inside GSE263468 donors]: both exceed the null in both ALL objects, but are 8 to 10 times larger in custom than in fable5.1.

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
No cluster is defined by AD, but B1's donor-level test finds one AD shift in two teams. In excGSE263468, custom and fable5.1 each split astrocytes into two large clusters, which B1 identifies from the teams' marker notes as protoplasmic (SLC1A2, GPC5) and GFAP-high (the marker reading is B1's; its tables do not hold markers). The GFAP-high clusters match across the two teams with Jaccard 0.42. AD donors have a larger share of their astrocytes in the GFAP-high cluster: custom cluster 8, +23 percentage points (p = 0.022, q = 0.19; 30 AD and 16 control donors from five studies); fable5.1 cluster 11, +13 percentage points (p = 0.003, q = 0.046; 35 AD and 19 control donors from five studies). These are per-donor proportions compared within study and averaged across studies with at least two donors of each group, with labels permuted within study (999 permutations; BH within object over its clusters); B1's setting includes GSE327289's sorted nuclei. ClawBio keeps one large astrocyte cluster (30,677 nuclei, 85% of its astrocyte-majority nuclei) and three small ones; two of these are donor-defined and lie almost wholly inside custom's GFAP-high cluster (ClawBio 27: 99% of it inside custom 8 and ClawBio 28: 96% of it inside custom 8). In the ALL pool neither team splits astrocytes: each has one astrocyte cluster holding at least 10% of its astrocytes. B1 reads the shift as candidate biology (reactive astrocytes in AD) and passed it to the composition analysis, which is testing it (B3, section 5). The smallest BH q for a sex association in any cluster is 0.15.

B1's table holds two other donor-level AD associations at q \< 0.05 that its report does not discuss, both in ALL custom: cluster 4 (Low-quality / mixed, 22,917 nuclei), +12.6 percentage points of the donor's unresolved or low-quality nuclei (p = 0.001, q = 0.035; 42 AD and 25 control donors) and cluster 25 (Lamp5, 16,566 nuclei), +4.5 percentage points of the donor's inhibitory nuclei (p = 0.002, q = 0.035; 44 AD and 29 control donors). They are listed here as found, not interpreted.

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
- #strong[Thin covariates.] In excGSE263468, PMI is recorded for one study (GSE284141), age for two studies (GSE284141; GSE327289) and APOE for two studies (GSE243292; GSE327289, 23 of 71 donors): tests of these speak for those studies only. Inside GSE327289 the four-level condition is confounded with sequencing batch (B1); AD against control is not.
- #strong[Multiplicity.] Each object has 9 to 13 covariates with a permutation null; B1's BH q-values within object are in the table file of Table 3.1. The 90% and 75% thresholds of the cluster rule are provisional.

#strong[Checked against B1's tables.] Every number above is computed from B1's tables. Where B1's report reads them differently, the table is followed here:

- B1's report says no cluster is defined by PMI and that every defined cluster is a donor, a study or a design variable; its table defines excGSE263468 custom cluster 4 by the PMI median split (a donor-level covariate). The report lists it as a QC class (doublet/ambient), its table's reading as candidate biology or a donor-level confound. Within this pool PMI is one study's, so the definition is a GSE284141 effect (above), and B1's two tables give different expected shares for it.
- The report says the mixing statistics agree with the variance ranking in order and direction; the descriptive mixing ratio orders the covariates differently (donor among the most mixed), and eight mixing tests of donor-level covariates fall below their null where the variance test does not (above).
- The report gives Jaccard ≤ 0.06 for every donor-defined cluster's best match in another team; two reach 0.18 (ClawBio's donor-defined astrocyte clusters inside custom's GFAP-high cluster).
- The report says ClawBio keeps one astrocyte cluster; it keeps one large one and three small ones.
- The report mentions only the astrocyte association; the table has two more at q \< 0.05 (above).

#block(fill: luma(246), stroke: (paint: luma(150), dash: "dashed", thickness: 0.6pt), inset: 8pt, radius: 2pt, width: 100%)[
#strong[Independent statistical review of B1.] The review has handed back (`analyses/review/B1_structure_review.md`); its findings are to be summarised here and in section 9.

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
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Under correction.] An independent statistical review (`analyses/review/B3_composition_review.md`) found B3's primary computation correct and two of its conclusions not supported as written: the sorted-material results, and the headline that no flag matters. B3 is correcting them; this section reads the tables B3 first handed back, which it has since moved to `analyses/metadata_sensitivity_composition/superseded/`, and its corrected tables will replace them. Until then this section gives the primary finding as a finding, and the sorted-material results and the null verdicts only with the reviewer's caveats beside them. #strong[Not blind:] the labels are the three teams' own.

]
#strong[The finding being tested] (Figure 5.1). With sorted material excluded (44 AD and 35 control units in ALL; 27 AD and 23 control in excGSE263468) and study as a covariate, AD donors have a lower share of GABAergic interneurons and a higher share of microglia than control donors, with all three teams' labels. The effect is the change in the class's log-ratio to the geometric mean of the ten classes:

- #strong[GABAergic] (ALL): custom −0.63 \[−1.00, −0.30\], fable5.1 −0.60 \[−0.94, −0.24\], ClawBio −0.50 \[−0.87, −0.14\]; BH q \< 0.05 with custom and fable5.1. In excGSE263468 the effect is −1.03 to −0.77, with q \< 0.05 for custom only.
- #strong[Microglia] (ALL): custom +0.59 \[+0.15, +1.04\], fable5.1 +0.54 \[+0.11, +0.98\], ClawBio +0.58 \[+0.15, +1.05\]; q \< 0.05 with none of the three. In excGSE263468, +0.67 to +0.96, with q \< 0.05 for custom only.
- #strong[The microglia increase is the weaker of the two.] The review found B3's bootstrap intervals too narrow, and with intervals suited to four or five studies (Hartung--Knapp--Sidik--Jonkman) the random-effects meta-analysis no longer establishes the microglia increase in any labelling; the GABAergic decrease holds. No other class changes with q \< 0.05 in either pool.

#figure(image("../figures/fig5-1_comp-full.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.1.] The finding being tested: the change in each class's share, AD against control, in the full data with sorted material excluded, by whose labels are used. Effect: study-adjusted change in the class's log-ratio to the geometric mean of the ten classes, log2. Bars: 95% intervals from 1,000 bootstrap resamples of units (donors; GSE138852 pooled libraries) within study and condition. Filled markers: BH q \< 0.05 across the ten classes (limma, robust empirical Bayes). The three labellings share donors. Source: B3 `verdicts.tsv` (effects, log2) and `limma_results.tsv` (q) (custom, fable5.1 and ClawBio pooled objects; ClawBio's ALL labels are its per-study labels).
  ]
)
<fig-comp-full>

#strong[Does any flag change it?] (Figure 5.2, Table 5.1). B3's rule: a flag matters for a class only if the flag-by-condition interaction has BH q \< 0.05 across the ten classes #strong[and] a half departs from the full data more than 1,000 random subsets matched on donors per study and condition. B3 says it wrote the rule down after seeing the full-data effects and before reading any interaction or calibration result; the review found that B3's scratch files do not show this order, so pre-specification cannot be confirmed. Under that rule, 0 of the 250 flag-by-class cells "matter", in either pool, with any team's labels, and the three labellings give the same verdict in every cell (0 disagreements). In excGSE263468, Chemistry, Region and Sort are not separable from study and Age, APOE4, PMI, Study left out: GSE243292 and Study left out: GSE287652 are not assessable; only Sex, Study left out: GSE138852, Study left out: GSE284141 and Study left out: GSE303823 can be tested. In ALL, Age, Study left out: GSE243292 and Study left out: GSE287652 are not assessable.

#figure(image("../figures/fig5-2_comp-verdicts.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.2.] Composition verdicts. One row per flag and pool, one column per cell class; colour: the verdict, the same with all three teams' labels (custom, fable5.1, ClawBio) in every cell. 'c' followed by a number: a half departs from the full data more than matched random subsets (calibration p \< 0.05) in that many labellings, but the interaction is not significant, so the rule's second criterion is not met (one criterion only). Row labels give the AD/control units of each half (custom labels). Halves: donors (GSE138852: pooled libraries) with at least 200 classed nuclei; sorted material excluded except for the sort flag. No interval: verdicts; the numbers behind them are in the composition tables. Source: B3 `verdicts.tsv` (pooled objects of the custom, fable5.1 and ClawBio teams; ClawBio's ALL labels are its per-study labels).
  ]
)
<fig-comp-verdicts>

#page(flipped: true)[

#figure(
  align(center)[#table(
    columns: (6.82%, 12.5%, 7.95%, 19.32%, 19.32%, 28.41%, 5.68%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Data], [Halves (AD/control units)], [Verdict, all three labellings], [One criterion only (labellings meeting it)], [Smallest interaction q],),
    table.hline(),
    [excGSE263468], [Sex], [sorted excluded], [female 10/7, male 14/13], [no detectable effect], [Endothelial (calibration, 3 of 3)], [0.76],
    [excGSE263468], [Chemistry], [sorted excluded], [10x v3 16/18, other 11/5], [not separable], [--], [--],
    [excGSE263468], [Region], [sorted excluded], [frontal 24/10, other 3/13], [not separable], [--], [--],
    [excGSE263468], [Sort], [sorted included], [sorted 16/7, unsorted 27/23], [not separable], [--], [--],
    [excGSE263468], [APOE4], [sorted excluded], [ε4 carrier 6/0, no ε4 2/2], [not assessable], [--], [--],
    [excGSE263468], [Age], [sorted excluded], [\< median 12/4], [not assessable], [--], [--],
    [excGSE263468], [PMI], [sorted excluded], [≥ median 7/1, \< median 5/3], [not assessable], [--], [--],
    [excGSE263468], [Study left out: GSE138852], [sorted excluded], [alone 3/3, without 24/20], [no detectable effect], [Glutamatergic (calibration, 2 of 3); Mural/fibroblast (calibration, 1 of 3)], [0.096],
    [excGSE263468], [Study left out: GSE243292], [sorted excluded], [alone 8/2, without 19/21], [not assessable], [--], [--],
    [excGSE263468], [Study left out: GSE284141], [sorted excluded], [alone 12/4, without 15/19], [no detectable effect], [OPC (calibration, 1 of 3)], [0.48],
    [excGSE263468], [Study left out: GSE287652], [sorted excluded], [alone 0/10, without 27/13], [not assessable], [--], [--],
    [excGSE263468], [Study left out: GSE303823], [sorted excluded], [alone 4/4, without 23/19], [no detectable effect], [Oligodendrocyte (calibration, 3 of 3); OPC (calibration, 3 of 3); T cell (+NK) (calibration, 1 of 3)], [0.14],
    [ALL], [Sex], [sorted excluded], [female 21/10, male 20/22], [no detectable effect], [--], [0.53],
    [ALL], [Chemistry], [sorted excluded], [10x v3 23/23, other 25/14], [no detectable effect], [GABAergic (calibration, 2 of 3); Microglia (+PVM) (calibration, 3 of 3)], [0.35],
    [ALL], [Region], [sorted excluded], [frontal 38/21, other 17/19], [no detectable effect], [Glutamatergic (calibration, 3 of 3); Astrocyte (calibration, 2 of 3); Oligodendrocyte (calibration, 1 of 3); OPC (calibration, 3 of 3); Mural/fibroblast (calibration, 1 of 3); Ependymal (calibration, 2 of 3)], [0.19],
    [ALL], [Sort], [sorted included], [sorted 34/22, unsorted 44/35], [no detectable effect], [Glutamatergic (calibration, 3 of 3); GABAergic (calibration, 2 of 3); Astrocyte (calibration, 2 of 3); Oligodendrocyte (calibration, 3 of 3); OPC (calibration, 3 of 3); Microglia (+PVM) (calibration, 2 of 3); Mural/fibroblast (calibration, 1 of 3); T cell (+NK) (calibration, 2 of 3); Ependymal (calibration, 1 of 3)], [0.22],
    [ALL], [APOE4], [sorted excluded], [ε4 carrier 16/3, no ε4 9/11], [no detectable effect], [GABAergic (calibration, 3 of 3)], [0.50],
    [ALL], [Age], [sorted excluded], [≥ median 15/2, \< median 14/14], [not assessable], [--], [--],
    [ALL], [PMI], [sorted excluded], [≥ median 15/10, \< median 14/6], [no detectable effect], [Oligodendrocyte (calibration, 1 of 3); Microglia (+PVM) (calibration, 3 of 3); T cell (+NK) (calibration, 1 of 3)], [0.086],
    [ALL], [Study left out: GSE138852], [sorted excluded], [alone 3/3, without 41/32], [no detectable effect], [Glutamatergic (calibration, 1 of 3)], [0.44],
    [ALL], [Study left out: GSE243292], [sorted excluded], [alone 8/2, without 36/33], [not assessable], [--], [--],
    [ALL], [Study left out: GSE263468], [sorted excluded], [alone 17/12, without 27/23], [no detectable effect], [Endothelial (calibration, 2 of 3)], [0.20],
    [ALL], [Study left out: GSE284141], [sorted excluded], [alone 12/4, without 32/31], [no detectable effect], [--], [0.40],
    [ALL], [Study left out: GSE287652], [sorted excluded], [alone 0/10, without 44/25], [not assessable], [--], [--],
    [ALL], [Study left out: GSE303823], [sorted excluded], [alone 4/4, without 40/31], [no detectable effect], [Glutamatergic (calibration, 2 of 3); OPC (calibration, 3 of 3)], [0.081],
  )]
  , caption: [#strong[Table 5.1.] Composition: verdict for each flag and pool, over the ten cell classes and the three teams' labels.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Verdict rule (B3, written down after the full-data effects were seen and before any interaction or calibration result was read): a flag matters for a class only if the flag-by-condition interaction has BH q \< 0.05 across the ten classes and a half departs from the full-data effect more than matched random subsets do (calibration p \< 0.05; 1,000 subsets matched on donors per study and condition). Not assessable: a half has fewer than 3 AD or 3 control units. Not separable: counting only studies that hold both levels and both conditions, a level has fewer than 3 units of a condition. One criterion only: calibration p \< 0.05 without interaction q \< 0.05 (or the reverse), with the number of the three labellings (custom, fable5.1, ClawBio) in which it occurs; the labellings share donors, so agreement among them is not independent replication. Units: donors (GSE138852: pooled libraries); for chemistry, region and sort, a donor's libraries at one level. Halves as counted with the custom labels (identical for the three labellings except one GSE263468 control in the sorted-included data). Table file: `analyses/report/tables/tab5-1_comp-headline.tsv`.

]
]
#strong[One criterion only] (Table 5.2). Several flags and classes meet one criterion of the rule and not the other; they are listed, not promoted. With all three labellings (which share donors, so this is not independent replication): in excGSE263468, Sex (Endothelial), Study left out: GSE303823 (Oligodendrocyte) and Study left out: GSE303823 (OPC); in ALL, APOE4 (GABAergic), Chemistry (Microglia (+PVM)), PMI (Microglia (+PVM)), Region (Glutamatergic), Region (OPC), Sort (Glutamatergic), Sort (Oligodendrocyte), Sort (OPC) and Study left out: GSE303823 (OPC). Across all labellings, 7 such flag-class cells in excGSE263468 and 25 in ALL; 0 meet the interaction criterion alone. Over all assessable, separable tests, calibration p \< 0.05 occurred in 5% to 17.5% of tests per labelling and pool, against 5% if nothing mattered.

#page(flipped: true)[

#figure(
  align(center)[#table(
    columns: (8.11%, 16.22%, 10.81%, 9.46%, 16.22%, 9.46%, 14.86%, 14.86%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Class], [Criterion met], [Labellings], [Half departing], [Calibration p (custom, fable5.1, ClawBio)], [Interaction q (same order)],),
    table.hline(),
    [excGSE263468], [Sex], [Endothelial], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [female], [0.013, 0.013, 0.011], [1.00, 0.99, 0.99],
    [excGSE263468], [Study left out: GSE303823], [Oligodendrocyte], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [leave-out half], [0.017, 0.043, 0.027], [0.14, 0.24, 0.18],
    [excGSE263468], [Study left out: GSE303823], [OPC], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [leave-out half], [0.004, 0.013, 0.004], [0.14, 0.24, 0.18],
    [excGSE263468], [Study left out: GSE138852], [Glutamatergic], [calibration only], [2 of 3 (custom, ClawBio)], [leave-out half], [\< 0.001, 0.27, 0.039], [0.096, 0.53, 0.54],
    [excGSE263468], [Study left out: GSE138852], [Mural/fibroblast], [calibration only], [1 of 3 (fable5.1)], [leave-out half], [0.051, 0.040, 0.22], [0.43, 0.53, 0.58],
    [excGSE263468], [Study left out: GSE284141], [OPC], [calibration only], [1 of 3 (custom)], [leave-out half], [0.037, 0.31, 0.38], [0.58, 0.61, 0.68],
    [excGSE263468], [Study left out: GSE303823], [T cell (+NK)], [calibration only], [1 of 3 (custom)], [leave-out half], [0.018, 0.24, 0.73], [0.16, 0.58, 0.83],
    [ALL], [APOE4], [GABAergic], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [no ε4], [0.030, 0.036, 0.031], [0.75, 0.73, 0.95],
    [ALL], [Chemistry], [Microglia (+PVM)], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [10x v3], [0.024, 0.007, 0.006], [0.90, 0.93, 0.59],
    [ALL], [PMI], [Microglia (+PVM)], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [\< median], [0.007, 0.007, 0.004], [0.19, 0.32, 0.16],
    [ALL], [Region], [Glutamatergic], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [frontal], [\< 0.001, \< 0.001, \< 0.001], [0.74, 0.83, 0.86],
    [ALL], [Region], [OPC], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [other], [\< 0.001, \< 0.001, \< 0.001], [0.54, 0.41, 0.19],
    [ALL], [Sort], [Glutamatergic], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [sorted], [\< 0.001, \< 0.001, \< 0.001], [0.79, 0.38, 0.79],
    [ALL], [Sort], [Oligodendrocyte], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [sorted], [\< 0.001, \< 0.001, \< 0.001], [0.95, 0.40, 0.79],
    [ALL], [Sort], [OPC], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [unsorted], [0.020, 0.003, 0.004], [0.79, 0.52, 0.79],
    [ALL], [Study left out: GSE303823], [OPC], [calibration only], [3 of 3 (custom, fable5.1, ClawBio)], [leave-out half], [0.022, 0.036, 0.034], [0.34, 0.25, 0.25],
    [ALL], [Chemistry], [GABAergic], [calibration only], [2 of 3 (fable5.1, ClawBio)], [other], [0.083, 0.010, 0.017], [0.90, 0.93, 0.72],
    [ALL], [Region], [Astrocyte], [calibration only], [2 of 3 (fable5.1, ClawBio)], [other], [0.055, 0.028, 0.041], [0.74, 0.56, 0.86],
    [ALL], [Region], [Ependymal], [calibration only], [2 of 3 (custom, ClawBio)], [frontal], [\< 0.001, 0.12, 0.035], [0.79, 0.93, 0.86],
    [ALL], [Sort], [GABAergic], [calibration only], [2 of 3 (fable5.1, ClawBio)], [sorted], [0.067, \< 0.001, \< 0.001], [0.79, 0.22, 0.79],
    [ALL], [Sort], [Astrocyte], [calibration only], [2 of 3 (fable5.1, ClawBio)], [sorted], [0.20, \< 0.001, \< 0.001], [1.00, 0.52, 0.79],
    [ALL], [Sort], [Microglia (+PVM)], [calibration only], [2 of 3 (fable5.1, ClawBio)], [sorted], [0.068, \< 0.001, \< 0.001], [0.79, 0.81, 0.79],
    [ALL], [Sort], [T cell (+NK)], [calibration only], [2 of 3 (fable5.1, ClawBio)], [unsorted], [0.080, 0.034, 0.026], [0.95, 0.40, 0.79],
    [ALL], [Study left out: GSE263468], [Endothelial], [calibration only], [2 of 3 (custom, ClawBio)], [leave-out half], [0.037, 0.070, 0.011], [0.77, 0.52, 0.20],
    [ALL], [Study left out: GSE303823], [Glutamatergic], [calibration only], [2 of 3 (fable5.1, ClawBio)], [leave-out half], [0.091, 0.007, 0.015], [0.41, 0.081, 0.25],
    [ALL], [PMI], [T cell (+NK)], [calibration only], [1 of 3 (ClawBio)], [≥ median], [0.12, 0.33, 0.048], [0.19, 0.58, 0.16],
    [ALL], [PMI], [Oligodendrocyte], [calibration only], [1 of 3 (custom)], [\< median], [0.046, 0.051, 0.058], [0.14, 0.086, 0.11],
    [ALL], [Region], [Oligodendrocyte], [calibration only], [1 of 3 (ClawBio)], [frontal], [0.059, 0.068, 0.035], [0.74, 0.83, 0.86],
    [ALL], [Region], [Mural/fibroblast], [calibration only], [1 of 3 (ClawBio)], [frontal], [0.27, 0.35, 0.037], [0.79, 0.99, 0.86],
    [ALL], [Sort], [Ependymal], [calibration only], [1 of 3 (ClawBio)], [sorted], [0.38, 0.88, \< 0.001], [0.98, 0.98, 0.79],
    [ALL], [Sort], [Mural/fibroblast], [calibration only], [1 of 3 (fable5.1)], [sorted], [0.39, \< 0.001, 0.11], [0.79, 0.52, 0.79],
    [ALL], [Study left out: GSE138852], [Glutamatergic], [calibration only], [1 of 3 (fable5.1)], [leave-out half], [0.17, 0.039, 0.077], [0.59, 0.44, 0.51],
  )]
  , caption: [#strong[Table 5.2.] Composition: flags and classes that meet one criterion of the verdict rule only.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Each row is a flag and class in which one criterion of the verdict rule is met in at least one labelling and the other is not, so the verdict stays 'no detectable effect'. Calibration p: share of 1,000 matched random subsets departing from the full-data effect at least as much as the half (for a study flag, the half without the study). Interaction q: BH over the ten classes of that flag. Rows met in all three labellings come first. Partial evidence is listed, not promoted. Table file: `analyses/report/tables/tab5-2_comp-one-criterion.tsv`.

]
]
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[What the null verdicts can and cannot say (the review's findings 2 to 4).]

- #strong[Power.] The review computed the smallest interaction the design could detect: for the classes that carry the finding, only an interaction large enough to reverse the AD effect. "No detectable effect" here means that no flag reverses the effect, not that no flag modifies it.
- #strong[The interaction is not a within-study test.] B3's model has one AD effect common to all studies, so the interaction also absorbs differences in the AD effect between studies. Refitted within study, nothing changes for sex, APOE4, chemistry, region or sort, but the PMI interaction in ALL crosses B3's rule for microglia with all three labellings (and for oligodendrocytes with custom labels). That signal comes entirely from GSE263468, where high- and low-PMI controls also differ in chemistry; it does not survive a correction across all flags and classes, nor leaving single donors out. The review's reading, adopted here: an unresolved, chemistry-confounded candidate, neither "matters" nor "no detectable effect".
- #strong[Calibration for library-level flags is not valid.] For chemistry, region and sort the halves are parts of donors while the random subsets are whole donors, so the calibration criterion fires by construction. Its hits for those flags in Figure 5.5 and Table 5.2 are not evidence.
- #strong[Multiplicity] was corrected only across the ten classes of each flag.

]
#figure(image("../figures/fig5-3_comp-halves-exc.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.3.] Each half against the full data, TIER1+TIER2 excGSE263468 (6 studies), for the flags that can be tested there (assessable and separable), custom labels. Diamond: full data; filled and open circles: the flag's two halves (for a study: the data without it, and the study alone), with their AD/control units in the panel title. Bars: 95% intervals from 1,000 bootstrap resamples of units within study and condition. Ringed: the half departs from the full data more than in 95% of 1,000 random subsets matched on donors per study and condition (for a study, the half without it, matched per condition). Sorted material excluded, except in the sort panel, where the full data include it. A half's estimate differing from the full data is not by itself evidence that the flag matters: the interaction test decides (composition headline table). Source: B3 `verdicts.tsv`, custom team's pooled object.
  ]
)
<fig-comp-halves-exc>

#figure(image("../figures/fig5-4_comp-halves-all.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.4.] Each half against the full data, TIER1+TIER2 ALL (7 studies), for the flags that can be tested there (assessable and separable), custom labels. Diamond: full data; filled and open circles: the flag's two halves (for a study: the data without it, and the study alone), with their AD/control units in the panel title. Bars: 95% intervals from 1,000 bootstrap resamples of units within study and condition. Ringed: the half departs from the full data more than in 95% of 1,000 random subsets matched on donors per study and condition (for a study, the half without it, matched per condition). Sorted material excluded, except in the sort panel, where the full data include it. A half's estimate differing from the full data is not by itself evidence that the flag matters: the interaction test decides (composition headline table). Source: B3 `verdicts.tsv`, custom team's pooled object.
  ]
)
<fig-comp-halves-all>

#figure(image("../figures/fig5-5_comp-calibration.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.5.] How far each half departs from the full data, against matched random subsets. Rows: the halves of the assessable, separable flags (for a study, the half without it), with their AD/control units; columns: cell classes. Shade: calibration p with the custom labels, the share of 1,000 random subsets (matched on units per study and condition; per condition for a study left out) whose effect departs from the full-data effect at least as much as the half's. Number: how many of the three labellings give p \< 0.05 in that cell. With about 20 halves and 10 classes per labelling, some p \< 0.05 are expected by chance; B3 reports the share per labelling against the 5% expected. No interval: p values; effects with intervals are in the half figures. Source: B3 `verdicts.tsv`.
  ]
)
<fig-comp-calibration>

#strong[What including sorted material does: not a finding] (Figure 5.6). B3 reported that adding sorted material moves the microglia effect by −0.80 to −0.72 log2 in excGSE263468 (sorted material there is GSE327289 alone) and the GABAergic effect by +0.49 to +0.70, and that in ALL it flips the sign of the OPC effect (+0.39 to +0.48). The review found these to be mostly artefacts or misattributed:

- GSE327289's vascular-selected nuclei contain essentially none of five of the ten classes (glutamatergic, GABAergic, oligodendrocyte, OPC, ependymal). For an absent class the log-ratio "effect" is minus the change in the geometric mean, whatever the class, so the shifts for those classes carry no information about them.
- For microglia, which the fraction does contain, the shift overstates what the study contributes; what remains is a property of one gated fraction of one study, not separable from that study.
- In ALL, the OPC sign flip comes from a few control donors with only NeuN+ libraries and from GSE327289, not from comparing a donor's NeuN+ and all-nuclei material. Compared within donor and region, the NeuN+ fraction does not change the AD effect of any class.

#figure(image("../figures/fig5-6_comp-sort.svg", width: 100.0%),
  caption: [
    #strong[Figure 5.6.] What including sorted material does to the composition finding. Shift: the AD-against-control effect with sorted libraries included (each GSE263468 donor's NeuN+ and all-nuclei libraries summed; GSE327289 added) minus the effect without them. Bars: 95% intervals from 1,000 paired bootstrap resamples of donors. In excGSE263468 the sorted material is GSE327289 alone, so this panel shows what adding that study does: sorting cannot be separated from GSE327289's other differences (region, cohort). In ALL, GSE263468's NeuN+ fraction is compared within donors. Source: B3 `sort_contrast.tsv` (custom, fable5.1 and ClawBio labels).
  ]
)
<fig-comp-sort>

#strong[Whose labels] (Table 5.3). On the same donors the ten effects correlate at r = 0.88 to 0.99 between labellings with sorted material excluded (0.82 to 0.99 including it); the largest difference is 0.47 log2. In excGSE263468 the custom labels give GABAergic and microglia effects 0.24 to 0.28 log2 stronger than the other two (4 of 4 of B3's intervals exclude 0), which is why only the custom labels reach q \< 0.05 there: a difference in significance that is partly, not wholly, a difference in effect. With the review's wider intervals, fewer of the between-labelling differences exclude 0 than B3's table shows. The rare classes (T cells, ependymal, the vascular classes) are measured mostly as sequencing depth (review finding 5): ClawBio has no ependymal label at all, so its ependymal "effects" are an identity, not a measurement.

#figure(
  align(center)[#table(
    columns: (12.77%, 14.89%, 21.28%, 8.51%, 10.64%, 8.51%, 10.64%, 12.77%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Data], [Pair], [Shared donors], [Pearson r, ten effects], [Same sign (of 10)], [Largest difference (log2)], [Classes whose difference interval excludes 0],),
    table.hline(),
    [ALL], [sorted excluded], [ClawBio vs custom], [79], [0.92], [7], [0.22], [4],
    [ALL], [sorted excluded], [ClawBio vs fable5.1], [79], [0.88], [8], [0.44], [3],
    [ALL], [sorted excluded], [custom vs fable5.1], [79], [0.91], [7], [0.28], [1],
    [ALL], [sorted included], [ClawBio vs custom], [107], [0.96], [9], [0.19], [1],
    [ALL], [sorted included], [ClawBio vs fable5.1], [107], [0.90], [10], [0.38], [1],
    [ALL], [sorted included], [custom vs fable5.1], [107], [0.92], [9], [0.27], [2],
    [excGSE263468], [sorted excluded], [ClawBio vs custom], [50], [0.91], [7], [0.47], [4],
    [excGSE263468], [sorted excluded], [ClawBio vs fable5.1], [50], [0.99], [9], [0.10], [0],
    [excGSE263468], [sorted excluded], [custom vs fable5.1], [50], [0.93], [8], [0.38], [5],
    [excGSE263468], [sorted included], [ClawBio vs custom], [73], [0.82], [8], [0.29], [3],
    [excGSE263468], [sorted included], [ClawBio vs fable5.1], [73], [0.95], [10], [0.15], [1],
    [excGSE263468], [sorted included], [custom vs fable5.1], [73], [0.84], [8], [0.28], [3],
  )]
  , caption: [#strong[Table 5.3.] Composition: agreement between the three teams' labels on the same donors.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Differences between labellings with 95% intervals from a paired bootstrap of donors (the same donors drawn for both labellings), 1,000 resamples (B3 `labelling_comparison.tsv`). The pairs share donors; each team ran its own quality control, so they kept different nuclei. Table file: `analyses/report/tables/tab5-3_comp-labelling.tsv`.

]
#strong[Units and power] (Table 5.4). Studies with few control units: GSE138852 (3), GSE243292 (2), GSE284141 (4) and GSE303823 (4). Power to detect an interaction is low everywhere outside GSE263468.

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
    [All, sorted material included], [43/30], [61/46],
  )]
  , caption: [#strong[Table 5.4.] Composition: AD/control units per study in B3's analysis (custom labels).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
A unit is a donor (GSE138852: a library pooling two donors) with at least 200 classed nuclei. The primary analysis excludes sorted libraries: all of GSE327289 and GSE263468's NeuN+ fraction, so GSE327289 is '--' here and enters only the sorted-included contrast. A study with fewer than 3 units of a condition cannot be tested alone. Units can be fewer than the deposited donors of section 1 because of these filters. Table file: `analyses/report/tables/tab5-4_comp-units.tsv`.

]
#strong[Other caveats specific to B3.]

- #strong[Classes merged] for comparability across teams: pericytes, smooth muscle cells and fibroblasts as "mural/fibroblast"\; perivascular macrophages with microglia; NK cells with T cells.
- #strong[propeller] was re-implemented from its source, not run from its package; the review ran the package's own functions and found identical results.
- #strong[Sex] is inferred from expression for two studies (B1's table, as B3 used it); B1 has since also assigned a sex to GSE138852's pooled libraries (section 1).
- #strong[Condition] mixes pathological and clinical criteria across studies (section 1).
- #strong[GSE303823 is prefrontal cortex], not striatal tissue as B3's report says (review finding 5).
- #strong[Units in B3's tables.] B3's `effects.tsv` gives the effects in natural-log units without saying so (ratio to `verdicts.tsv` 1.443); this report uses the log2 values of `verdicts.tsv`, as B3's report does.
- #strong[A rounding in B3's report:] "shrinks the GABAergic effect by two-thirds or more" is 64% to 84% in the tables (ClawBio is the lowest); moot after the review's finding on sorted material.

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
#strong[The main limitation first.] Whether the published claims hold in each half of a flag #strong[cannot be answered with these claims.] None of the 9 claims reproduced in the full data has a half with at least three donors of each group: in the two studies they come from, a sex split leaves female 3/2, male 1/2 and male 3/2 case/control donors (GSE303823) and female 2/2 and male 2/2 (GSE287652), and no other flag varies inside those studies. The interaction tests that could be run detect only very large differences (review). B5 is correcting its analysis after an independent review (`analyses/review/B5_claims_review.md`); this section reads the tables B5 first handed back, which it has since moved to `analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/`, and its corrected tables will replace them. #strong[Not blind:] the authors' own labels and claims are used throughout, by design.

]
#strong[The claims in the full data] (Figure 7.1, Table 7.1). Of the 59 registered claims from the six studies of the excGSE263468 pool, 41 are testable (38 on the authors' own labels, 3 Farrell 2025 claims in adapted form) and 18 are not (Table 7.2). #strong[Under the registry's rule], 9 are reproduced in the full data, all from Chia 2025 (GSE303823) and Rodriguez-Rodriguez 2025 (GSE287652); 32 point in the paper's direction but miss its threshold; 0 go the other way and 0 are contradicted. 6 of the 9 pass only the registry's uncorrected threshold, with BH FDR 0.13 to 0.83 (Chia C01, Chia C02, Chia C04, Chia C05, Chia C06 and Rodriguez-Rodriguez C03); 3 survive correction. The hand-back said five; the tables give 6, because Rodriguez-Rodriguez's RELN claim also passes at an uncorrected threshold only.

#block(fill: rgb("#f3f7fb"), stroke: (left: 2.5pt + rgb("#004488")), inset: 8pt, width: 100%)[
#strong[How much "reproduced" depends on the test] (review of B5). The count is the registry's rule, applied with one donor-level method for all claims. Under a claim-level rule (the claim gene's one-sided p, corrected across the tested claims) the review counts many more claims as passing, and the Rodriguez-Rodriguez paper's own method reproduces all of its claims. Estrella 2026's claims are confounded with a batch: most of its controls carry a summed second library from another sub-study, and no AD donor does. B5 keeps the registry rule as primary and is adding the reviewer's rule, labelled post hoc.

]
#figure(image("../figures/fig7-1_claims-grid.svg", width: 100.0%),
  caption: [
    #strong[Figure 7.1.] The 59 published claims, in the full data and in each half of each flag. First column: the claim's verdict in the full data, within its own study (donor pseudobulk, edgeR quasi-likelihood; paired within donors for state-against-reference claims); hatched 'nom.': reproduced only at the registry's uncorrected threshold, not after Benjamini-Hochberg correction. Other columns: the verdict in each assessable half, with the share of 200 random subsets of the same numbers of case and control donors (drawn from the claim's donors regardless of the flag) in which the claim is reproduced. Pale grey: the half has fewer than 3 donors of a group (case/control donors shown); hatched: the flag is constant within the study, so it cannot split the claim; dotted: not recorded there. Units: donors (GSE138852: pooled libraries). Source: B5 `claims_full_data.tsv`, `claims_by_half.tsv` (per-study prepared objects of the custom team, authors' own labels; 'adapted': authors' clusters named by our Azimuth labels).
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
    [GSE284141 (Farrell 2025)], [5], [2], [3], [0], [0], [3], [0], [0], [3], [0], [PMI, Sex],
    [GSE138852 (Grubman 2019)], [12], [5], [7], [0], [0], [7], [0], [0], [0], [0], [none],
    [GSE243292 (Nguyen 2020)], [11], [11], [0], [0], [0], [0], [0], [0], [0], [0], [none],
    [All six studies], [59], [18], [41], [3], [6], [32], [0], [0], [17], [0], [],
  )]
  , caption: [#strong[Table 7.1.] Claims: summary per study.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Reproduced: claimed direction, p below the claim's threshold and |log2FC| above its minimum (team skill `ad-sc-claim-reproducer`). 'Corrected': the claim's p is BH-adjusted, or its BH FDR also passes; 'uncorrected only': the registry's criterion for that claim is a nominal p and the BH FDR does not pass. Direction only: claimed direction, threshold not met. A half is assessable with at least 3 donors of each compared group. Counts include the three Farrell 2025 claims tested in adapted form (authors' clusters named by our Azimuth labels). Table file: `analyses/report/tables/tab7-1_claims-summary.tsv`.

]
]
#strong[What the halves can say] (Figure 7.2). Halves with at least three donors of each group exist only for GSE284141 and GSE327289: 62 claim-halves of 17 claims, none of them reproduced in the full data. In 61 of those 62 the claimed direction held. Matched random subsets of a half's size reproduce these claims in 0% to 14% of draws, so no half was expected to reproduce them; no half did worse than its matched subsets (smallest p(weaker) 0.08). #strong[Chemistry, region and sort never vary within a study], so they cannot split any claim (0 splits). Of 51 estimable interaction tests, 5 have uncorrected p \< 0.05 (about 2.6 expected by chance), all 5 with fewer than three donors in a cell, and 0 survive correction (smallest BH 0.077). This is not evidence that no claim depends on a flag: these tests could detect only very large differences.

#figure(image("../figures/fig7-2_claims-summary.svg", width: 100.0%),
  caption: [
    #strong[Figure 7.2.] How much of the claims test could be done. (a) The 59 claims by study and full-data verdict; 'uncorrected only': reproduced at the registry's nominal threshold (P \< 0.05) but not after Benjamini-Hochberg correction. (b) For each flag, the tested claims by how many of their two halves hold at least 3 donors of each group: chemistry, region and sort are constant within every study, so they never split a claim. Counts, no intervals. Source: B5 `claims_full_data.tsv`, `claims_by_half.tsv`.
  ]
)
<fig-claims-summary>

#figure(
  align(center)[#table(
    columns: (18.31%, 4.23%, 28.17%, 49.3%),
    align: (auto,auto,auto,auto,),
    table.header([Reason], [Claims], [Which], [Detail (B5)],),
    table.hline(),
    [too few donors with enough nuclei in a group or reference state], [14], [nguyen2020 C01, nguyen2020 C02, nguyen2020 C03, nguyen2020 C04, nguyen2020 C05, nguyen2020 C06, nguyen2020 C07, nguyen2020 C08, nguyen2020 C09, nguyen2020 C10, nguyen2020 C11, grubman2019 C01, grubman2019 C02, grubman2019 C03], [fewer than 3 donors with \>= 10 cells in a group (case 2, control paired) / fewer than 3 donors with \>= 10 cells in a group (case 1, control paired) / fewer than 3 donors with \>= 10 cells in a group (case 1, control 3)],
    [no deposited labels, and no author cluster could be named], [2], [farrell2025 C01, farrell2025 C02], [the authors deposited no cell-type labels; their clusters were named by the majority Azimuth class with a 70% floor fixed in advance, and no cluster reached it for this class (endothelial cluster 7: 61%; pericyte cluster 24: 62%)],
    [subcluster present in essentially one condition], [1], [grubman2019 C11], [a2 is the authors' AD-specific astrocyte subcluster: 213 of its 219 nuclei come from one AD library (AD3\_AD4) and 3 from controls, so AD vs control within a2 cannot be formed. The paper's C3 result is a2 against other astrocytes; that is a different comparison and is not substituted.],
    [subpopulation not mapped in the registry], [1], [grubman2019 C12], [registry leaves the OPC subpopulation unmapped (UNMAPPED); the paper's APOE result is subcluster O1 against the rest of the OPCs, not AD vs control. Not substituted.],
  )]
  , caption: [#strong[Table 7.2.] Claims: the untestable claims and why.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Reasons as B5 recorded them for each claim (`claims_full_data.tsv`, `claim_mapping.tsv`). A donor enters a comparison with at least 10 nuclei in the group; a comparison needs at least 3 donors per group. Subtypes were never inferred from the claimed marker genes. Table file: `analyses/report/tables/tab7-2_claims-untestable.tsv`.

]
#strong[Reported separately, outside every count.] A post hoc rerun of the 11 Nguyen 2020 claims with a lower nucleus floor (3 nuclei per state per donor), decided after seeing the per-donor counts, reproduces 3 of them (nguyen2020 C01, nguyen2020 C10 and nguyen2020 C11); two of those genes were used by the authors to define the state, so they are partly circular. The three adapted Farrell claims are inside the counts above but rest on labels that are not the authors' (the authors' clusters named by our Azimuth labels).

#strong[Other caveats specific to B5.] Sex is inferred from expression for 2 studies (GSE243292 and GSE287652). One method for all claims means no covariates (Chia's paper adjusted for sex) and pseudobulk instead of cell-level tests for Nguyen, Grubman and Estrella; B5's `methods.md` lists where it differs from each paper.

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (9.04%, 16.95%, 10.17%, 3.95%, 22.6%, 22.6%, 14.69%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([Claim], [Gene, cells, comparison], [Full data], [Flag], [Half 1], [Half 2], [Interaction log2FC, half 2 − half 1],),
    table.hline(),
    [rodriguez2025\_C01], [BIN1, Oligodendrocyte, preclinical AD vs control], [reproduced], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [−0.09 (p 0.80; BH 0.95), weak],
    [rodriguez2025\_C03], [RELN, Inhibitory neuron, preclinical AD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [+0.74 (p 0.27; BH 0.94), weak],
    [rodriguez2025\_C09], [AQP4, Astro\_s2, preclinical AD vs control], [reproduced], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [+0.36 (p 0.44; BH 0.95), weak],
    [rodriguez2025\_C11], [FGF1, Inh\_s1, preclinical AD vs control], [reproduced], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [−0.41 (p 0.59; BH 0.95), weak],
    [chia2025\_C01], [MSR1, Microglia, AD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (3/2): not assessable], [male (1/2): not assessable], [+2.20 (p 0.027; BH 0.37), weak],
    [chia2025\_C02], [HSPA1A, Oligodendrocyte, AD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (3/2): not assessable], [male (1/2): not assessable], [−3.57 (p 0.002; BH 0.077), weak],
    [chia2025\_C04], [HSPA1A, Oligodendrocyte, DLB vs control], [reproduced (uncorrected threshold only)], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [−0.82 (p 0.53; BH 0.95), weak],
    [chia2025\_C05], [MSR1, Microglia, PDD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [+1.89 (p 0.037; BH 0.37), weak],
    [chia2025\_C06], [HSPA1A, Oligodendrocyte, PDD vs control], [reproduced (uncorrected threshold only)], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [−2.25 (p 0.14; BH 0.68), weak],
    [farrell2025\_C03 (adapted)], [APOE, Astrocyte, DSAD vs EOAD], [direction only], [PMI], [≥ median (4/3): not reproduced; random 0.00 reproduce, p(weaker) 0.08], [\< median (4/1): not assessable], [+1.64 (p 0.10; BH 0.64), weak],
    [farrell2025\_C03 (adapted)], [APOE, Astrocyte, DSAD vs EOAD], [direction only], [Sex], [female (4/3): direction only; random 0.00 reproduce, p(weaker) 0.36], [male (4/1): not assessable], [+0.19 (p 0.82; BH 0.95), weak],
    [farrell2025\_C04 (adapted)], [APOE, Microglia, DSAD vs EOAD], [direction only], [PMI], [≥ median (4/3): direction only; random 0.00 reproduce, p(weaker) 0.69], [\< median (4/1): not assessable], [+0.39 (p 0.55; BH 0.95), weak],
    [farrell2025\_C04 (adapted)], [APOE, Microglia, DSAD vs EOAD], [direction only], [Sex], [female (4/3): direction only; random 0.00 reproduce, p(weaker) 0.47], [male (4/1): not assessable], [+0.21 (p 0.78; BH 0.95), weak],
    [farrell2025\_C05 (adapted)], [APOE, Astrocyte, DSAD vs control], [direction only], [PMI], [≥ median (4/1): not assessable], [\< median (4/3): direction only; random 0.00 reproduce, p(weaker) 0.63], [−0.55 (p 0.45; BH 0.95), weak],
    [farrell2025\_C05 (adapted)], [APOE, Astrocyte, DSAD vs control], [direction only], [Sex], [female (4/1): not assessable], [male (4/3): direction only; random 0.00 reproduce, p(weaker) 0.91], [+1.70 (p 0.032; BH 0.37), weak],
    [rodriguez2025\_C02], [FBN2, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [−0.06 (p 0.91; BH 0.96), weak],
    [rodriguez2025\_C04], [SPRY4-AS1, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [+0.13 (p 0.87; BH 0.95), weak],
    [rodriguez2025\_C05], [FGF1, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [−1.00 (p 0.073; BH 0.53), weak],
    [rodriguez2025\_C06], [RELN, Excitatory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [+0.43 (p 0.83; BH 0.95), weak],
    [rodriguez2025\_C07], [SNX31, Inhibitory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [−0.19 (p 0.86; BH 0.95), weak],
    [rodriguez2025\_C08], [SNX31, Excitatory neuron, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [−0.17 (p 0.86; BH 0.95), weak],
    [rodriguez2025\_C10], [ENC1, Inh\_s0, preclinical AD vs control], [direction only], [Sex], [female (2/2): not assessable], [male (2/2): not assessable], [−1.00 (p 0.072; BH 0.53), weak],
    [chia2025\_C03], [MSR1, Microglia, DLB vs control], [direction only], [Sex], [female (3/2): not assessable], [male (3/2): not assessable], [−3.08 (p 0.019; BH 0.37), weak],
    [estrella2026\_C01], [HSPA1A, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.01 reproduce, p(weaker) 0.38], [\< median (2/1): not assessable], [+2.83 (p 0.31; BH 0.94), weak],
    [estrella2026\_C01], [HSPA1A, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.09 reproduce, p(weaker) 0.76], [not estimable (no donor in a cell)],
    [estrella2026\_C01], [HSPA1A, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.95], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.21], [−2.12 (p 0.15; BH 0.68)],
    [estrella2026\_C02], [HSPA1B, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.37], [\< median (2/1): not assessable], [+3.03 (p 0.30; BH 0.94), weak],
    [estrella2026\_C02], [HSPA1B, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.05 reproduce, p(weaker) 0.81], [not estimable (no donor in a cell)],
    [estrella2026\_C02], [HSPA1B, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.00 reproduce, p(weaker) 0.99], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.13], [−2.28 (p 0.13; BH 0.68)],
    [estrella2026\_C03], [HSPH1, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.04 reproduce, p(weaker) 0.48], [\< median (2/1): not assessable], [+1.47 (p 0.49; BH 0.95), weak],
    [estrella2026\_C03], [HSPH1, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.14 reproduce, p(weaker) 0.86], [not estimable (no donor in a cell)],
    [estrella2026\_C03], [HSPH1, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.03 reproduce, p(weaker) 0.77], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.48], [−0.55 (p 0.66; BH 0.95)],
    [estrella2026\_C04], [HSP90AA1, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.09 reproduce, p(weaker) 0.31], [\< median (2/1): not assessable], [+1.06 (p 0.52; BH 0.95), weak],
    [estrella2026\_C04], [HSP90AA1, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.14 reproduce, p(weaker) 0.89], [not estimable (no donor in a cell)],
    [estrella2026\_C04], [HSP90AA1, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.03 reproduce, p(weaker) 0.85], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.15], [−1.09 (p 0.28; BH 0.94)],
    [estrella2026\_C05], [RPS11, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.05 reproduce, p(weaker) 0.33], [\< median (2/1): not assessable], [+0.04 (p 0.95; BH 0.97), weak],
    [estrella2026\_C05], [RPS11, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.04 reproduce, p(weaker) 0.42], [not estimable (no donor in a cell)],
    [estrella2026\_C05], [RPS11, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.03 reproduce, p(weaker) 0.40], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.54], [+0.29 (p 0.53; BH 0.95)],
    [estrella2026\_C06], [RPS13, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.34], [\< median (2/1): not assessable], [+0.41 (p 0.64; BH 0.95), weak],
    [estrella2026\_C06], [RPS13, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.01 reproduce, p(weaker) 0.13], [not estimable (no donor in a cell)],
    [estrella2026\_C06], [RPS13, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.41], [male (6/3): direction only; random 0.02 reproduce, p(weaker) 0.53], [+0.25 (p 0.69; BH 0.95)],
    [estrella2026\_C07], [RPS27, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.04 reproduce, p(weaker) 0.21], [\< median (2/1): not assessable], [+0.51 (p 0.61; BH 0.95), weak],
    [estrella2026\_C07], [RPS27, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.06 reproduce, p(weaker) 0.19], [not estimable (no donor in a cell)],
    [estrella2026\_C07], [RPS27, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.69], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.33], [+0.13 (p 0.85; BH 0.95)],
    [estrella2026\_C08], [RPS27A, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.35], [\< median (2/1): not assessable], [+0.34 (p 0.71; BH 0.95), weak],
    [estrella2026\_C08], [RPS27A, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.23], [not estimable (no donor in a cell)],
    [estrella2026\_C08], [RPS27A, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.52], [male (6/3): direction only; random 0.02 reproduce, p(weaker) 0.45], [+0.17 (p 0.78; BH 0.95)],
    [estrella2026\_C09], [RPL3, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.38], [\< median (2/1): not assessable], [+0.22 (p 0.80; BH 0.95), weak],
    [estrella2026\_C09], [RPL3, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.31], [not estimable (no donor in a cell)],
    [estrella2026\_C09], [RPL3, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.00 reproduce, p(weaker) 0.32], [male (6/3): direction only; random 0.01 reproduce, p(weaker) 0.63], [+0.27 (p 0.65; BH 0.95)],
    [estrella2026\_C10], [RPL9, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.02 reproduce, p(weaker) 0.37], [\< median (2/1): not assessable], [+0.23 (p 0.79; BH 0.95), weak],
    [estrella2026\_C10], [RPL9, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.04 reproduce, p(weaker) 0.17], [not estimable (no donor in a cell)],
    [estrella2026\_C10], [RPL9, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.35], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.58], [+0.21 (p 0.73; BH 0.95)],
    [estrella2026\_C11], [RPL23A, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.01 reproduce, p(weaker) 0.34], [\< median (2/1): not assessable], [+0.61 (p 0.49; BH 0.95), weak],
    [estrella2026\_C11], [RPL23A, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.04 reproduce, p(weaker) 0.17], [not estimable (no donor in a cell)],
    [estrella2026\_C11], [RPL23A, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.43], [male (6/3): direction only; random 0.02 reproduce, p(weaker) 0.49], [+0.11 (p 0.86; BH 0.95)],
    [estrella2026\_C12], [RPL41, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.21], [\< median (2/1): not assessable], [+1.34 (p 0.29; BH 0.94), weak],
    [estrella2026\_C12], [RPL41, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.18], [not estimable (no donor in a cell)],
    [estrella2026\_C12], [RPL41, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.70], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.36], [+0.01 (p 0.99; BH 0.99)],
    [estrella2026\_C13], [HLA-B, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.00 reproduce, p(weaker) 0.47], [\< median (2/1): not assessable], [+0.05 (p 0.95; BH 0.97), weak],
    [estrella2026\_C13], [HLA-B, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.26], [not estimable (no donor in a cell)],
    [estrella2026\_C13], [HLA-B, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.00 reproduce, p(weaker) 0.54], [male (6/3): direction only; random 0.00 reproduce, p(weaker) 0.51], [+0.12 (p 0.85; BH 0.95)],
    [estrella2026\_C14], [CLDN5, Capillary EC, AD vs control], [direction only], [Age], [≥ median (14/6): direction only; random 0.01 reproduce, p(weaker) 0.21], [\< median (2/1): not assessable], [+0.82 (p 0.21; BH 0.89), weak],
    [estrella2026\_C14], [CLDN5, Capillary EC, AD vs control], [direction only], [APOE4], [ε4 carrier (7/0): not assessable], [no ε4 (9/7): direction only; random 0.00 reproduce, p(weaker) 0.49], [not estimable (no donor in a cell)],
    [estrella2026\_C14], [CLDN5, Capillary EC, AD vs control], [direction only], [Sex], [female (10/4): direction only; random 0.01 reproduce, p(weaker) 0.73], [male (6/3): direction only; random 0.03 reproduce, p(weaker) 0.25], [−0.31 (p 0.50; BH 0.95)],
  )]
  , caption: [#strong[Table 7.3.] Claims: every tested claim in each flag that splits its study.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Half: case/control donors (state claims: donors), verdict in the half, share of 200 matched random subsets (same case and control numbers, drawn from all the claim's donors) that reproduce the claim, and p(weaker): the share of those subsets whose evidence for the claim is as weak as the half's or weaker (small: the half did worse than losing donors explains). Half order is alphabetical by level (female, male; ε4 carrier, no ε4; ≥ median, \< median). Interaction: difference in log2 fold change between the halves in a model of all the claim's donors (edgeR QL); p nominal, BH over the estimable interaction tests; 'weak': a flag-by-group cell has fewer than 3 donors. Claims reproduced in the full data first. Grubman 2019's tested claims do not appear: no flag split its six pooled libraries in B5's flag table. Table file: `analyses/report/tables/tab7-3_claims-headline.tsv`.

]
]
]
= 8. Synthesis (provisional)
<synthesis-provisional>
With three of five analyses in, the flag-by-finding matrix (Figure 0.1, Table 0.1) reads as follows.

- #strong[Which metadata matters.] For the embedding, donor and library dominate; region and chemistry structure nuclei of the same donor inside GSE263468; on the variance test sex, APOE and age structure no embedding, while the neighbour-mixing test is below its null in 4 cases (sex in ALL custom (q 0.002), AD against control in ALL fable5.1 (q 0.033), APOE in excGSE263468 custom (q 0.023) and age in excGSE263468 custom (q 0.038)); PMI does so in ALL only, on few donors. For composition, no flag meets B3's rule, at a power that detects only a reversal, and the PMI interaction is an unresolved candidate (section 5). For the published claims the question cannot be answered.
- #strong[What is robust so far.] The lower GABAergic share in AD holds with every team's labels, in both pools and under the reviewer's corrected intervals. The higher microglial share has the same direction everywhere but is weaker. No metadata-defined cluster carries AD, sex, APOE or age.
- #strong[Where the teams' pipelines disagree.] Integration strength decides how much donor and disease structure remains in an embedding (section 3); label choice moves composition effects by up to 0.47 log2 but not the verdicts (section 5).
- #strong[What cannot be said yet.] Whether the cell populations themselves (B4) and differential expression (B2) hold; both are running.

= 9. Limitations
<limitations>
- #strong[Not blind, and after quality control.] See the summary. A composition difference that a team's annotation created would pass through every analysis unchanged.
- #strong[Power.] Most studies have few donors of a condition, and most flags vary inside one study at most. Null verdicts are statements about large effects only.
- #strong[Confounding with study.] Chemistry, region and sort are not separable from study in excGSE263468, and are separable in ALL only through GSE263468, where region, chemistry and age are themselves entangled with condition (review of B3, finding 6).
- #strong[The condition definition] mixes pathological and clinical criteria across studies, and "control" includes low-pathology donors without a control diagnosis.
- #strong[Provisional results.] B3 and B5 are correcting their analyses after the independent review; B2 and B4 have not handed back. The review's findings are summarised beside each result they qualify; the reviews themselves are `analyses/review/B3_composition_review.md` and `analyses/review/B5_claims_review.md`.
- #strong[What the design cannot see.] Anything below the broad cell classes for composition; any effect the teams' quality control removed; anything in the ClawBio ALL object, which did not exist.

= Appendix
<appendix>
== A. Build and provenance
<a.-build-and-provenance>
This report was built on 2026-11-13 14:05 UTC by `analyses/report/scripts/build_report.sh`, from the analyses' tables at the versions identified by checksum in the table below. Track B's repository was at commit 0b1b07d on branch `metadata-sensitivity` (2026-11-13 14:04); the report folder may hold changes not yet pushed there. Every number in the text, figures and tables is produced by a script from those tables; none is typed by hand. The log of Track B is `docs/log-track-b.md`, and each analysis keeps an `actions_reasons_log.txt` of every step and job.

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
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B1.tsv`], [35cf1c156bb8], [2026-11-13 14:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B1.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B3.tsv`], [7cb9c6953358], [2026-11-13 14:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B3.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B5.tsv`], [58578e06e660], [2026-11-13 14:05], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B5.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/scripts/review_notes.tsv`], [0ad16e333a77], [2026-11-13 13:44], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/review_notes.tsv`], [],
    [Table 1.1, Figure 1.1, Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5, Figure 3.1, Figure 3.2], [`analyses/metadata_structure/tables/donor_flags.tsv`], [e010fa2815df], [2026-11-13 13:18], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/donor_flags.tsv`], [`…/analyses/metadata_structure/tables/donor_flags.tsv`],
    [Table 1.1], [`analyses/metadata_structure/tables/object_keys.tsv`], [e421bca48dde], [2026-11-13 13:18], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/object_keys.tsv`], [`…/analyses/metadata_structure/tables/object_keys.tsv`],
    [Table 1.1], [`analyses/report/inputs/nemo_object_stat.tsv`], [e65dabe42014], [2026-11-13 13:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/nemo_object_stat.tsv`], [],
    [Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5], [`analyses/metadata_structure/tables/library_flags.tsv`], [455c834f4ce9], [2026-11-13 13:18], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/library_flags.tsv`], [`…/analyses/metadata_structure/tables/library_flags.tsv`],
    [Table 1.2], [`analyses/metadata_structure/tables/metadata_inventory.tsv`], [c88ceb72294c], [2026-11-13 13:18], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/metadata_inventory.tsv`], [`…/analyses/metadata_structure/tables/metadata_inventory.tsv`],
    [Table 1.3], [`analyses/metadata_structure/tables/flag_medians.json`], [58e10a53c192], [2026-11-13 13:18], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_medians.json`], [`…/analyses/metadata_structure/tables/flag_medians.json`],
    [Figure 1.2, Table 1.4], [`analyses/metadata_structure/tables/flag_donor_counts.tsv`], [2c419b4eb178], [2026-11-13 13:18], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_donor_counts.tsv`], [`…/analyses/metadata_structure/tables/flag_donor_counts.tsv`],
    [Table 2.1], [`analyses/report/scripts/analyses.json`], [b0356efaa79a], [2026-11-13 13:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/analyses.json`], [],
    [Figure 3.1, Table 3.1, Figure 3.2], [`analyses/metadata_structure/tables/covariate_ranking.tsv`], [15a68b47ba36], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/covariate_ranking.tsv`], [`…/analyses/metadata_structure/tables/covariate_ranking.tsv`],
    [Figure 3.1, Table 3.1], [`analyses/metadata_structure/tables/covariate_ranking_wide.tsv`], [28410d636e72], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/covariate_ranking_wide.tsv`], [`…/analyses/metadata_structure/tables/covariate_ranking_wide.tsv`],
    [Figure 3.3], [`analyses/metadata_structure/tables/cluster_composition_all.tsv`], [0d308149fec9], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/cluster_composition_all.tsv`], [`…/analyses/metadata_structure/tables/cluster_composition_all.tsv`],
    [Figure 3.3, Table 3.2], [`analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`], [ee2fe0bb77fa], [2026-11-13 13:31], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`], [`…/analyses/metadata_structure/tables/clusters_defined_by_metadata.tsv`],
    [Table 3.3], [`analyses/metadata_structure/tables/cross_team_agreement.tsv`], [61e7b240ed95], [2026-11-13 13:12], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/cross_team_agreement.tsv`], [`…/analyses/metadata_structure/tables/cross_team_agreement.tsv`],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_clawbio.parquet`], [cf7cc0bddc6f], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_clawbio.parquet`], [],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_custom.parquet`], [db3409433fad], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_custom.parquet`], [],
    [Figure 3.4], [`analyses/report/inputs/b1_layouts/EXC_fable.parquet`], [a89ee46d88ba], [2026-11-13 13:21], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b1_layouts/EXC_fable.parquet`], [],
    [Figure 5.1], [`analyses/metadata_sensitivity_composition/superseded/tables/effects.tsv`], [410c49d421e2], [2026-11-13 13:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/effects.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/effects.tsv`],
    [Figure 5.1], [`analyses/metadata_sensitivity_composition/superseded/tables/limma_results.tsv`], [33802a000f28], [2026-11-13 13:01], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/limma_results.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/limma_results.tsv`],
    [Figure 5.1, Figure 5.2, Table 5.1, Figure 5.3, Figure 5.4, Figure 5.5, Table 5.2, Table A.3], [`analyses/metadata_sensitivity_composition/superseded/tables/verdicts.tsv`], [87d2ad94d36a], [2026-11-13 13:07], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/verdicts.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/verdicts.tsv`],
    [Table 5.1], [`analyses/metadata_sensitivity_composition/superseded/tables/flag_design.tsv`], [d0e8b3855156], [2026-11-13 13:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/flag_design.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/flag_design.tsv`],
    [Figure 5.6], [`analyses/metadata_sensitivity_composition/superseded/tables/sort_contrast.tsv`], [f88e5b037415], [2026-11-13 13:08], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/sort_contrast.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/sort_contrast.tsv`],
    [Table 5.3], [`analyses/metadata_sensitivity_composition/superseded/tables/labelling_comparison.tsv`], [a4a52579d0e0], [2026-11-13 13:07], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/labelling_comparison.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/labelling_comparison.tsv`],
    [Table 5.3], [`analyses/metadata_sensitivity_composition/superseded/tables/labelling_summary.tsv`], [5aebd12716a9], [2026-11-13 13:07], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/labelling_summary.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/labelling_summary.tsv`],
    [Table 5.4], [`analyses/metadata_sensitivity_composition/superseded/tables/units_per_analysis.tsv`], [7d9b1c3a856e], [2026-11-13 13:01], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_composition/superseded/tables/units_per_analysis.tsv`], [`…/analyses/metadata_sensitivity_composition/superseded/tables/units_per_analysis.tsv`],
    [Figure 7.1, Table 7.1, Figure 7.2, Table 7.3], [`analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_by_half.tsv`], [d042409de76e], [2026-11-13 13:19], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_by_half.tsv`], [`…/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_by_half.tsv`],
    [Figure 7.1, Table 7.1, Figure 7.2, Table 7.2, Table 7.3], [`analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_full_data.tsv`], [9dd2488555e8], [2026-11-13 13:19], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_full_data.tsv`], [`…/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_full_data.tsv`],
    [Table 7.1], [`analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/summary_by_study.tsv`], [5bf2cb9e178c], [2026-11-13 13:19], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/summary_by_study.tsv`], [`…/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/summary_by_study.tsv`],
    [Table 7.2], [`analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claim_mapping.tsv`], [2c36f6714920], [2026-11-13 13:46], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claim_mapping.tsv`], [`…/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claim_mapping.tsv`],
    [Table 7.3], [`analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_interactions.tsv`], [7c813169f765], [2026-11-13 13:19], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_interactions.tsv`], [`…/analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_interactions.tsv`],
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
    columns: (6.67%, 15.76%, 8.48%, 10.91%, 10.91%, 10.91%, 10.91%, 8.48%, 16.97%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Class], [Full data], [Half 1], [Half 2], [Calibration p (h1; h2)], [Interaction log2, q], [Verdict (custom; fable5.1; ClawBio)],),
    table.hline(),
    [excGSE263468], [Sex (female; male)], [Glutamatergic], [−0.47 \[−0.91, −0.04\]], [−0.63 \[−1.36, +0.12\]], [−1.04 \[−1.40, −0.67\]], [0.88; 0.17], [−0.37, q 0.97], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [GABAergic], [−1.03 \[−1.59, −0.48\]], [−0.37 \[−1.24, +0.53\]], [−1.14 \[−1.55, −0.76\]], [0.12; 0.62], [−0.24, q 0.97], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [Astrocyte], [−0.20 \[−0.69, +0.24\]], [+0.00 \[−0.89, +0.97\]], [+0.08 \[−0.64, +0.76\]], [0.65; 0.44], [+0.24, q 0.97], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [Oligodendrocyte], [+0.27 \[−0.25, +0.82\]], [+1.39 \[+0.12, +2.57\]], [−0.54 \[−0.99, −0.07\]], [0.084; 0.17], [−0.90, q 0.97], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [OPC], [−0.36 \[−0.63, −0.07\]], [+0.01 \[−0.35, +0.38\]], [−0.30 \[−0.68, +0.05\]], [0.43; 0.69], [−0.08, q 0.98], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [Microglia (+PVM)], [+0.96 \[+0.28, +1.63\]], [+1.07 \[+0.68, +1.55\]], [+1.31 \[+0.03, +2.49\]], [0.82; 0.36], [+0.29, q 0.97], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [Endothelial], [+0.54 \[−0.07, +1.14\]], [−0.54 \[−1.41, +0.28\]], [+0.90 \[+0.49, +1.34\]], [0.013; 0.16], [−0.00, q 1.00], [no detectable effect (all three); custom: calibration only],
    [excGSE263468], [Sex (female; male)], [Mural/fibroblast], [+0.13 \[−0.30, +0.53\]], [−0.27 \[−0.61, +0.08\]], [+0.61 \[+0.15, +1.13\]], [0.11; 0.33], [−0.12, q 0.98], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [T cell (+NK)], [+0.21 \[−0.31, +0.72\]], [−0.29 \[−0.89, +0.31\]], [+0.27 \[−0.38, +0.95\]], [0.49; 0.83], [+0.41, q 0.97], [no detectable effect (all three)],
    [excGSE263468], [Sex (female; male)], [Ependymal], [−0.05 \[−0.49, +0.35\]], [−0.38 \[−1.73, +0.94\]], [−0.16 \[−0.49, +0.19\]], [0.62; 0.58], [+0.78, q 0.97], [no detectable effect (all three)],
    [excGSE263468], [Chemistry], [all ten], [], [], [], [], [], [not separable (all three)],
    [excGSE263468], [Region], [all ten], [], [], [], [], [], [not separable (all three)],
    [excGSE263468], [Sort], [all ten], [], [], [], [], [], [not separable (all three)],
    [excGSE263468], [APOE4], [all ten], [], [], [], [], [], [not assessable (all three)],
    [excGSE263468], [Age], [all ten], [], [], [], [], [], [not assessable (all three)],
    [excGSE263468], [PMI], [all ten], [], [], [], [], [], [not assessable (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [Glutamatergic], [−0.47 \[−0.91, −0.04\]], [−0.92 \[−1.40, −0.44\]], [+1.50 \[+0.26, +2.72\]], [\< 0.001 (leave-out half)], [−2.42, q 0.096], [no detectable effect (all three); custom: calibration only],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [GABAergic], [−1.03 \[−1.59, −0.48\]], [−0.98 \[−1.49, −0.49\]], [−1.25 \[−3.95, +0.65\]], [0.65 (leave-out half)], [+0.26, q 0.82], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [Astrocyte], [−0.20 \[−0.69, +0.24\]], [−0.01 \[−0.61, +0.57\]], [−1.04 \[−1.70, −0.38\]], [0.085 (leave-out half)], [+1.03, q 0.43], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [Oligodendrocyte], [+0.27 \[−0.25, +0.82\]], [+0.13 \[−0.45, +0.71\]], [+0.90 \[−0.11, +1.87\]], [0.31 (leave-out half)], [−0.77, q 0.55], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [OPC], [−0.36 \[−0.63, −0.07\]], [−0.24 \[−0.58, +0.09\]], [−0.88 \[−1.56, −0.19\]], [0.16 (leave-out half)], [+0.63, q 0.55], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [Microglia (+PVM)], [+0.96 \[+0.28, +1.63\]], [+1.25 \[+0.43, +2.19\]], [−0.35 \[−0.89, +0.46\]], [0.082 (leave-out half)], [+1.61, q 0.24], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [Endothelial], [+0.54 \[−0.07, +1.14\]], [+0.49 \[−0.06, +1.02\]], [+0.73 \[−1.43, +3.27\]], [0.74 (leave-out half)], [−0.24, q 0.82], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [Mural/fibroblast], [+0.13 \[−0.30, +0.53\]], [+0.36 \[−0.07, +0.76\]], [−0.87 \[−2.34, +0.16\]], [0.051 (leave-out half)], [+1.23, q 0.43], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [T cell (+NK)], [+0.21 \[−0.31, +0.72\]], [+0.06 \[−0.47, +0.56\]], [+0.89 \[−0.75, +2.56\]], [0.22 (leave-out half)], [−0.83, q 0.55], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE138852 (without; alone)], [Ependymal], [−0.05 \[−0.49, +0.35\]], [−0.14 \[−0.67, +0.35\]], [+0.36 \[−0.40, +1.18\]], [0.31 (leave-out half)], [−0.50, q 0.71], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE243292], [all ten], [], [], [], [], [], [not assessable (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [Glutamatergic], [−0.47 \[−0.91, −0.04\]], [−0.20 \[−0.82, +0.39\]], [−0.92 \[−1.47, −0.38\]], [0.28 (leave-out half)], [+0.72, q 0.67], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [GABAergic], [−1.03 \[−1.59, −0.48\]], [−1.22 \[−2.10, −0.45\]], [−0.70 \[−1.32, −0.05\]], [0.48 (leave-out half)], [−0.52, q 0.67], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [Astrocyte], [−0.20 \[−0.69, +0.24\]], [−0.07 \[−0.71, +0.53\]], [−0.44 \[−1.24, +0.28\]], [0.52 (leave-out half)], [+0.37, q 0.69], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [Oligodendrocyte], [+0.27 \[−0.25, +0.82\]], [+0.59 \[−0.13, +1.24\]], [−0.26 \[−1.14, +0.50\]], [0.29 (leave-out half)], [+0.85, q 0.58], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [OPC], [−0.36 \[−0.63, −0.07\]], [−0.03 \[−0.37, +0.32\]], [−0.91 \[−1.40, −0.43\]], [0.037 (leave-out half)], [+0.88, q 0.58], [no detectable effect (all three); custom: calibration only],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [Microglia (+PVM)], [+0.96 \[+0.28, +1.63\]], [+1.05 \[+0.29, +1.83\]], [+0.79 \[−0.40, +2.06\]], [0.71 (leave-out half)], [+0.26, q 0.78], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [Endothelial], [+0.54 \[−0.07, +1.14\]], [+0.32 \[−0.49, +1.21\]], [+0.91 \[+0.12, +1.75\]], [0.41 (leave-out half)], [−0.60, q 0.67], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [Mural/fibroblast], [+0.13 \[−0.30, +0.53\]], [−0.19 \[−0.75, +0.33\]], [+0.68 \[+0.05, +1.32\]], [0.15 (leave-out half)], [−0.87, q 0.58], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [T cell (+NK)], [+0.21 \[−0.31, +0.72\]], [−0.15 \[−0.84, +0.50\]], [+0.84 \[+0.01, +1.80\]], [0.18 (leave-out half)], [−0.99, q 0.58], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE284141 (without; alone)], [Ependymal], [−0.05 \[−0.49, +0.35\]], [−0.08 \[−0.79, +0.53\]], [+0.01 \[−0.35, +0.38\]], [0.86 (leave-out half)], [−0.09, q 0.90], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE287652], [all ten], [], [], [], [], [], [not assessable (all three)],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [Glutamatergic], [−0.47 \[−0.91, −0.04\]], [−0.26 \[−0.68, +0.18\]], [−1.11 \[−2.21, +0.02\]], [0.16 (leave-out half)], [+0.86, q 0.52], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [GABAergic], [−1.03 \[−1.59, −0.48\]], [−1.03 \[−1.75, −0.38\]], [−1.04 \[−2.13, +0.06\]], [0.98 (leave-out half)], [+0.02, q 0.98], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [Astrocyte], [−0.20 \[−0.69, +0.24\]], [−0.34 \[−0.86, +0.15\]], [+0.22 \[−0.87, +1.22\]], [0.30 (leave-out half)], [−0.56, q 0.52], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [Oligodendrocyte], [+0.27 \[−0.25, +0.82\]], [−0.15 \[−0.65, +0.29\]], [+1.57 \[+0.06, +3.13\]], [0.017 (leave-out half)], [−1.72, q 0.14], [no detectable effect (all three); custom: calibration only],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [OPC], [−0.36 \[−0.63, −0.07\]], [−0.67 \[−1.03, −0.33\]], [+0.59 \[+0.08, +1.08\]], [0.004 (leave-out half)], [−1.26, q 0.14], [no detectable effect (all three); custom: calibration only],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [Microglia (+PVM)], [+0.96 \[+0.28, +1.63\]], [+0.69 \[−0.16, +1.60\]], [+1.77 \[+1.02, +2.50\]], [0.19 (leave-out half)], [−1.08, q 0.36], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [Endothelial], [+0.54 \[−0.07, +1.14\]], [+0.71 \[−0.03, +1.47\]], [+0.01 \[−1.27, +1.17\]], [0.32 (leave-out half)], [+0.70, q 0.52], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [Mural/fibroblast], [+0.13 \[−0.30, +0.53\]], [+0.32 \[−0.19, +0.83\]], [−0.46 \[−0.66, −0.21\]], [0.15 (leave-out half)], [+0.78, q 0.52], [no detectable effect (all three)],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [T cell (+NK)], [+0.21 \[−0.31, +0.72\]], [+0.63 \[+0.05, +1.23\]], [−1.06 \[−2.16, +0.14\]], [0.018 (leave-out half)], [+1.70, q 0.16], [no detectable effect (all three); custom: calibration only],
    [excGSE263468], [Study left out: GSE303823 (without; alone)], [Ependymal], [−0.05 \[−0.49, +0.35\]], [+0.10 \[−0.19, +0.40\]], [−0.48 \[−1.92, +0.87\]], [0.24 (leave-out half)], [+0.58, q 0.52], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.71 \[−1.13, −0.30\]], [−0.23 \[−0.50, +0.01\]], [0.11; 0.71], [+0.41, q 0.53], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.56 \[−1.07, −0.00\]], [−0.45 \[−0.72, −0.17\]], [0.79; 0.23], [+0.19, q 0.91], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [−0.06 \[−0.76, +0.68\]], [+0.49 \[+0.02, +0.98\]], [0.58; 0.086], [+0.49, q 0.53], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+1.15 \[−0.21, +2.72\]], [−0.07 \[−0.63, +0.54\]], [0.17; 0.32], [−0.61, q 0.53], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.11 \[−0.62, +0.52\]], [−0.11 \[−0.41, +0.17\]], [0.70; 0.33], [+0.04, q 0.96], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.90 \[+0.04, +1.64\]], [+0.71 \[+0.04, +1.39\]], [0.44; 0.59], [+0.02, q 0.96], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [+0.04 \[−1.09, +0.97\]], [+0.07 \[−0.41, +0.57\]], [0.97; 0.97], [−0.54, q 0.53], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [+0.04 \[−0.90, +1.10\]], [−0.16 \[−0.69, +0.40\]], [0.98; 0.52], [−0.74, q 0.53], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.45 \[−1.55, +0.43\]], [−0.33 \[−0.89, +0.20\]], [0.51; 0.42], [+0.08, q 0.96], [no detectable effect (all three)],
    [ALL], [Sex (female; male)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [−0.23 \[−1.48, +0.97\]], [+0.09 \[−0.38, +0.54\]], [0.48; 0.98], [+0.66, q 0.53], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.68 \[−1.13, −0.20\]], [+0.01 \[−0.43, +0.43\]], [0.071; 0.24], [+0.66, q 0.90], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.75 \[−1.20, −0.25\]], [−0.48 \[−0.93, −0.06\]], [0.45; 0.083], [+0.22, q 0.90], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [+0.20 \[−0.32, +0.74\]], [+0.06 \[−0.45, +0.58\]], [0.56; 0.66], [−0.09, q 0.97], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+0.57 \[−0.09, +1.24\]], [+0.12 \[−0.58, +0.91\]], [0.39; 0.26], [−0.33, q 0.90], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.25 \[−0.55, +0.03\]], [−0.31 \[−0.67, +0.07\]], [0.79; 0.35], [−0.04, q 0.97], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.99 \[+0.30, +1.68\]], [+0.34 \[−0.22, +0.91\]], [0.024; 0.12], [−0.58, q 0.90], [no detectable effect (all three); custom: calibration only],
    [ALL], [Chemistry (10x v3; other)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [+0.26 \[−0.38, +0.81\]], [−0.13 \[−0.85, +0.55\]], [0.59; 0.77], [−0.46, q 0.90], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [−0.03 \[−0.54, +0.44\]], [+0.16 \[−0.45, +0.75\]], [0.71; 0.52], [+0.25, q 0.90], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.36 \[−0.94, +0.19\]], [+0.10 \[−0.49, +0.79\]], [0.42; 0.38], [+0.39, q 0.90], [no detectable effect (all three)],
    [ALL], [Chemistry (10x v3; other)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [+0.05 \[−0.53, +0.56\]], [+0.13 \[−0.48, +0.79\]], [0.82; 0.86], [−0.02, q 0.97], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.52 \[−0.82, −0.23\]], [−0.19 \[−0.77, +0.48\]], [\< 0.001; 0.99], [+0.32, q 0.74], [no detectable effect (all three); custom: calibration only],
    [ALL], [Region (frontal; other)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.60 \[−0.96, −0.31\]], [−0.86 \[−1.50, −0.25\]], [0.59; 0.14], [−0.26, q 0.74], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [+0.20 \[−0.24, +0.61\]], [−0.32 \[−0.78, +0.12\]], [0.59; 0.055], [−0.52, q 0.74], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+0.09 \[−0.54, +0.70\]], [+0.57 \[−0.02, +1.13\]], [0.059; 0.68], [+0.48, q 0.74], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.16 \[−0.41, +0.10\]], [−0.77 \[−1.28, −0.24\]], [0.53; \< 0.001], [−0.61, q 0.54], [no detectable effect (all three); custom: calibration only],
    [ALL], [Region (frontal; other)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.50 \[−0.09, +1.09\]], [+0.36 \[−0.43, +1.22\]], [0.48; 0.65], [−0.14, q 0.79], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [+0.06 \[−0.39, +0.48\]], [+0.43 \[−0.44, +1.32\]], [0.97; 0.49], [+0.36, q 0.74], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [+0.19 \[−0.26, +0.69\]], [+0.33 \[−0.39, +1.05\]], [0.27; 0.45], [+0.15, q 0.79], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.07 \[−0.55, +0.44\]], [+0.35 \[−0.20, +0.91\]], [0.90; 0.41], [+0.42, q 0.74], [no detectable effect (all three)],
    [ALL], [Region (frontal; other)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [+0.31 \[−0.13, +0.77\]], [+0.11 \[−0.42, +0.70\]], [\< 0.001; 0.99], [−0.20, q 0.79], [no detectable effect (all three); custom: calibration only],
    [ALL], [Sort (unsorted; sorted)], [Glutamatergic], [−0.26 \[−0.60, +0.07\]], [−0.30 \[−0.63, +0.03\]], [+0.17 \[−0.12, +0.48\]], [1.00; \< 0.001], [−0.35, q 0.79], [no detectable effect (all three); custom: calibration only],
    [ALL], [Sort (unsorted; sorted)], [GABAergic], [−0.52 \[−0.90, −0.18\]], [−0.63 \[−0.97, −0.29\]], [−0.15 \[−0.56, +0.22\]], [0.97; 0.067], [−0.33, q 0.79], [no detectable effect (all three)],
    [ALL], [Sort (unsorted; sorted)], [Astrocyte], [+0.25 \[−0.16, +0.65\]], [+0.12 \[−0.26, +0.51\]], [+0.19 \[−0.56, +0.86\]], [0.20; 0.93], [−0.00, q 1.00], [no detectable effect (all three)],
    [ALL], [Sort (unsorted; sorted)], [Oligodendrocyte], [+0.57 \[−0.03, +1.12\]], [+0.35 \[−0.20, +0.95\]], [+0.20 \[−0.56, +0.90\]], [0.19; \< 0.001], [+0.14, q 0.95], [no detectable effect (all three); custom: calibration only],
    [ALL], [Sort (unsorted; sorted)], [OPC], [+0.18 \[−0.17, +0.52\]], [−0.22 \[−0.48, +0.04\]], [+0.13 \[−0.24, +0.52\]], [0.020; 1.00], [−0.20, q 0.79], [no detectable effect (all three); custom: calibration only],
    [ALL], [Sort (unsorted; sorted)], [Microglia (+PVM)], [+0.37 \[−0.06, +0.82\]], [+0.59 \[+0.13, +1.07\]], [+0.00 \[−0.57, +0.55\]], [0.97; 0.068], [+0.25, q 0.79], [no detectable effect (all three)],
    [ALL], [Sort (unsorted; sorted)], [Endothelial], [−0.10 \[−0.51, +0.36\]], [+0.06 \[−0.47, +0.53\]], [−0.14 \[−0.68, +0.38\]], [0.11; 1.00], [+0.08, q 0.98], [no detectable effect (all three)],
    [ALL], [Sort (unsorted; sorted)], [Mural/fibroblast], [−0.09 \[−0.48, +0.33\]], [+0.05 \[−0.44, +0.52\]], [−0.25 \[−0.66, +0.18\]], [0.56; 0.39], [+0.27, q 0.79], [no detectable effect (all three)],
    [ALL], [Sort (unsorted; sorted)], [T cell (+NK)], [−0.45 \[−0.96, +0.05\]], [−0.13 \[−0.59, +0.39\]], [−0.36 \[−0.98, +0.25\]], [0.080; 0.89], [+0.18, q 0.95], [no detectable effect (all three)],
    [ALL], [Sort (unsorted; sorted)], [Ependymal], [+0.06 \[−0.36, +0.48\]], [+0.10 \[−0.36, +0.57\]], [+0.21 \[−0.23, +0.68\]], [0.88; 0.38], [−0.04, q 0.98], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [+0.02 \[−0.60, +0.54\]], [+0.07 \[−0.42, +0.55\]], [0.46; 0.16], [+0.25, q 0.93], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.43 \[−1.08, +0.18\]], [−0.14 \[−0.52, +0.23\]], [0.66; 0.030], [+0.52, q 0.75], [no detectable effect (all three); custom: calibration only],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [+0.35 \[−0.58, +1.35\]], [+0.47 \[−0.26, +1.19\]], [0.68; 0.34], [+0.16, q 0.96], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+1.40 \[−0.82, +3.87\]], [+0.36 \[−0.49, +1.23\]], [0.27; 1.00], [−1.00, q 0.75], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [OPC], [−0.22 \[−0.46, +0.03\]], [+0.14 \[−0.57, +0.83\]], [−0.21 \[−0.60, +0.20\]], [0.28; 0.93], [−0.48, q 0.75], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.56 \[−0.53, +1.98\]], [+0.85 \[−0.00, +1.63\]], [0.97; 0.37], [+0.06, q 0.96], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [−0.63 \[−1.63, +0.19\]], [−0.70 \[−1.54, +0.17\]], [0.42; 0.086], [−0.04, q 0.96], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [+0.37 \[−1.29, +1.92\]], [−0.38 \[−1.43, +0.68\]], [0.66; 0.29], [−0.81, q 0.75], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.73 \[−2.26, +0.77\]], [−0.42 \[−1.05, +0.30\]], [0.39; 0.29], [+0.42, q 0.91], [no detectable effect (all three)],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [−1.05 \[−2.56, +0.50\]], [+0.10 \[−0.62, +0.93\]], [0.10; 1.00], [+0.92, q 0.75], [no detectable effect (all three)],
    [ALL], [Age], [all ten], [], [], [], [], [], [not assessable (all three)],
    [ALL], [PMI (≥ median; \< median)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.38 \[−0.82, +0.02\]], [+0.16 \[−0.38, +0.65\]], [0.61; 0.16], [+0.40, q 0.61], [no detectable effect (all three)],
    [ALL], [PMI (≥ median; \< median)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.41 \[−0.96, +0.10\]], [−0.38 \[−0.73, −0.03\]], [0.62; 0.59], [+0.05, q 0.91], [no detectable effect (all three)],
    [ALL], [PMI (≥ median; \< median)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [+0.38 \[−0.20, +0.97\]], [+0.29 \[−0.59, +1.25\]], [0.26; 0.67], [−0.30, q 0.80], [no detectable effect (all three)],
    [ALL], [PMI (≥ median; \< median)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+0.83 \[+0.01, +1.61\]], [−0.78 \[−1.45, −0.08\]], [0.25; 0.046], [−1.76, q 0.14], [no detectable effect (all three); custom: calibration only],
    [ALL], [PMI (≥ median; \< median)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.44 \[−0.85, −0.02\]], [−0.25 \[−0.64, +0.15\]], [0.37; 0.87], [+0.10, q 0.89], [no detectable effect (all three)],
    [ALL], [PMI (≥ median; \< median)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.74 \[−0.07, +1.56\]], [−0.58 \[−1.15, −0.01\]], [0.74; 0.007], [−1.19, q 0.19], [no detectable effect (all three); custom: calibration only],
    [ALL], [PMI (≥ median; \< median)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [+0.11 \[−0.54, +0.78\]], [−0.29 \[−1.38, +0.76\]], [0.87; 0.68], [−0.31, q 0.80], [no detectable effect (all three)],
    [ALL], [PMI (≥ median; \< median)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [−0.07 \[−0.90, +0.82\]], [+0.60 \[−0.42, +1.57\]], [0.76; 0.25], [+0.81, q 0.53], [no detectable effect (all three)],
    [ALL], [PMI (≥ median; \< median)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.52 \[−1.32, +0.25\]], [+0.54 \[−0.24, +1.36\]], [0.18; 0.12], [+1.32, q 0.19], [no detectable effect (all three)],
    [ALL], [PMI (≥ median; \< median)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [−0.23 \[−0.86, +0.43\]], [+0.70 \[−0.06, +1.48\]], [0.22; 0.19], [+0.87, q 0.31], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.38 \[−0.69, −0.08\]], [+0.45 \[−1.34, +2.71\]], [0.17 (leave-out half)], [−0.83, q 0.59], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.58 \[−0.88, −0.27\]], [−1.16 \[−3.51, +0.65\]], [0.30 (leave-out half)], [+0.59, q 0.59], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [+0.22 \[−0.20, +0.65\]], [−0.77 \[−1.29, −0.24\]], [0.16 (leave-out half)], [+0.98, q 0.59], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+0.27 \[−0.34, +0.89\]], [+1.10 \[+0.14, +1.81\]], [0.37 (leave-out half)], [−0.82, q 0.59], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.16 \[−0.43, +0.10\]], [−0.71 \[−1.50, +0.10\]], [0.23 (leave-out half)], [+0.54, q 0.59], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.65 \[+0.09, +1.16\]], [+0.00 \[−0.35, +0.38\]], [0.43 (leave-out half)], [+0.65, q 0.59], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [+0.05 \[−0.44, +0.51\]], [+0.16 \[−2.10, +2.65\]], [0.87 (leave-out half)], [−0.11, q 0.91], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [+0.11 \[−0.39, +0.64\]], [−0.47 \[−1.44, +0.29\]], [0.43 (leave-out half)], [+0.57, q 0.68], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.27 \[−0.77, +0.22\]], [+1.16 \[−0.54, +2.87\]], [0.095 (leave-out half)], [−1.43, q 0.59], [no detectable effect (all three)],
    [ALL], [Study left out: GSE138852 (without; alone)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [+0.09 \[−0.44, +0.55\]], [+0.23 \[−1.09, +2.21\]], [0.86 (leave-out half)], [−0.14, q 0.91], [no detectable effect (all three)],
    [ALL], [Study left out: GSE243292], [all ten], [], [], [], [], [], [not assessable (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.53 \[−1.07, +0.02\]], [−0.03 \[−0.46, +0.37\]], [0.13 (leave-out half)], [−0.50, q 0.84], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.90 \[−1.44, −0.37\]], [−0.32 \[−0.73, +0.08\]], [0.11 (leave-out half)], [−0.58, q 0.84], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [−0.07 \[−0.54, +0.42\]], [+0.34 \[−0.32, +0.95\]], [0.28 (leave-out half)], [−0.40, q 0.84], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+0.23 \[−0.33, +0.74\]], [+0.50 \[−0.52, +1.61\]], [0.60 (leave-out half)], [−0.27, q 0.90], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.22 \[−0.53, +0.13\]], [−0.22 \[−0.60, +0.18\]], [1.00 (leave-out half)], [+0.00, q 1.00], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.76 \[+0.16, +1.39\]], [+0.39 \[−0.39, +1.12\]], [0.45 (leave-out half)], [+0.36, q 0.89], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [+0.53 \[−0.06, +1.17\]], [−0.48 \[−1.21, +0.33\]], [0.037 (leave-out half)], [+1.01, q 0.77], [no detectable effect (all three); custom: calibration only],
    [ALL], [Study left out: GSE263468 (without; alone)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [+0.13 \[−0.22, +0.52\]], [−0.04 \[−1.02, +0.97\]], [0.72 (leave-out half)], [+0.16, q 0.96], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.17 \[−0.71, +0.40\]], [−0.07 \[−0.89, +0.74\]], [0.86 (leave-out half)], [−0.10, q 0.96], [no detectable effect (all three)],
    [ALL], [Study left out: GSE263468 (without; alone)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [+0.25 \[−0.27, +0.78\]], [−0.07 \[−0.88, +0.72\]], [0.46 (leave-out half)], [+0.32, q 0.90], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.21 \[−0.61, +0.18\]], [−0.64 \[−1.21, −0.08\]], [0.38 (leave-out half)], [+0.43, q 0.63], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.69 \[−1.11, −0.30\]], [−0.41 \[−1.03, +0.21\]], [0.63 (leave-out half)], [−0.28, q 0.67], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [+0.20 \[−0.18, +0.63\]], [−0.21 \[−1.03, +0.57\]], [0.44 (leave-out half)], [+0.41, q 0.63], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+0.52 \[−0.17, +1.27\]], [−0.32 \[−1.01, +0.41\]], [0.26 (leave-out half)], [+0.84, q 0.63], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.12 \[−0.41, +0.16\]], [−0.60 \[−1.16, −0.09\]], [0.18 (leave-out half)], [+0.48, q 0.63], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.69 \[+0.15, +1.19\]], [+0.17 \[−0.84, +1.30\]], [0.39 (leave-out half)], [+0.52, q 0.63], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [−0.20 \[−0.74, +0.39\]], [+1.12 \[+0.45, +1.73\]], [0.079 (leave-out half)], [−1.32, q 0.63], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [−0.08 \[−0.65, +0.52\]], [+0.57 \[−0.09, +1.24\]], [0.36 (leave-out half)], [−0.65, q 0.63], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [−0.14 \[−0.67, +0.42\]], [−0.07 \[−1.05, +0.90\]], [0.91 (leave-out half)], [−0.07, q 0.93], [no detectable effect (all three)],
    [ALL], [Study left out: GSE284141 (without; alone)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [+0.02 \[−0.56, +0.56\]], [+0.41 \[−0.04, +0.84\]], [0.52 (leave-out half)], [−0.38, q 0.67], [no detectable effect (all three)],
    [ALL], [Study left out: GSE287652], [all ten], [], [], [], [], [], [not assessable (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [Glutamatergic], [−0.30 \[−0.62, +0.03\]], [−0.18 \[−0.54, +0.17\]], [−1.07 \[−2.16, −0.02\]], [0.091 (leave-out half)], [+0.89, q 0.41], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [GABAergic], [−0.63 \[−1.00, −0.30\]], [−0.58 \[−0.95, −0.24\]], [−1.01 \[−2.13, +0.10\]], [0.42 (leave-out half)], [+0.43, q 0.62], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [Astrocyte], [+0.12 \[−0.28, +0.51\]], [+0.10 \[−0.31, +0.55\]], [+0.24 \[−0.88, +1.24\]], [0.81 (leave-out half)], [−0.14, q 0.85], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [Oligodendrocyte], [+0.35 \[−0.17, +0.90\]], [+0.20 \[−0.38, +0.82\]], [+1.37 \[−0.28, +3.08\]], [0.18 (leave-out half)], [−1.17, q 0.41], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [OPC], [−0.22 \[−0.46, +0.03\]], [−0.34 \[−0.63, −0.07\]], [+0.60 \[+0.13, +1.08\]], [0.022 (leave-out half)], [−0.95, q 0.34], [no detectable effect (all three); custom: calibration only],
    [ALL], [Study left out: GSE303823 (without; alone)], [Microglia (+PVM)], [+0.59 \[+0.15, +1.04\]], [+0.42 \[−0.12, +0.99\]], [+1.68 \[+0.91, +2.44\]], [0.10 (leave-out half)], [−1.26, q 0.34], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [Endothelial], [+0.06 \[−0.41, +0.56\]], [+0.04 \[−0.46, +0.58\]], [+0.20 \[−1.37, +1.37\]], [0.83 (leave-out half)], [−0.16, q 0.85], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [Mural/fibroblast], [+0.05 \[−0.41, +0.52\]], [+0.14 \[−0.38, +0.68\]], [−0.53 \[−0.85, −0.21\]], [0.34 (leave-out half)], [+0.67, q 0.62], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [T cell (+NK)], [−0.13 \[−0.60, +0.38\]], [+0.01 \[−0.51, +0.53\]], [−1.03 \[−2.08, +0.20\]], [0.16 (leave-out half)], [+1.04, q 0.41], [no detectable effect (all three)],
    [ALL], [Study left out: GSE303823 (without; alone)], [Ependymal], [+0.10 \[−0.37, +0.58\]], [+0.18 \[−0.31, +0.68\]], [−0.45 \[−2.16, +0.99\]], [0.34 (leave-out half)], [+0.64, q 0.62], [no detectable effect (all three)],
  )]
  , caption: [#strong[Table A.3.] Composition: every flag and cell class. Effects with the custom labels; verdicts with all three.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Effects: study-adjusted change in the class's centred log-ratio, AD minus control, log2, with 95% intervals from 1,000 bootstrap resamples of units within study and condition. Half 1 and half 2 are named after the flag (for a study, the data without it and the study alone). Calibration p and interaction q as in the composition headline table. Rows of flags that are not separable or not assessable for every class are collapsed. Table file: `analyses/report/tables/tabA-3_comp-full-table.tsv`.

]
]
]
