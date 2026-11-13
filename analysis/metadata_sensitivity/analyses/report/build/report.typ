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
      #h(1fr) Final version, built 2026-11-13 17:04 UTC · Track B repository commit d6c7fb7 (branch metadata-sensitivity)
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
  #text(8.5pt, fill: luma(90))[Final version, built 2026-11-13 17:04 UTC · Track B repository commit d6c7fb7 (branch metadata-sensitivity)]
]

#block(above: 0.8em, below: 0.6em, text(12pt, weight: "bold", fill: accent)[Contents])
#outline(title: none, depth: 2, indent: auto)

#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Final.] All five analyses are in, in their final versions: B1 (metadata structure) version 3; B2 (differential expression) version 2.1; B3 (composition) version 2; B4 (cell populations) version 3; B5 (published claims) version 3. Each was reviewed independently and corrected after its review; B4's ALL pool was completed after B4's review. Where a review qualifies a result, this report says so next to it.

]
= Summary
<summary>
#strong[The question.] On the pooled Tier 1 and Tier 2 single-nucleus data, which metadata structures the data, and do the findings (cell populations, cell-type composition, differential expression, the published claims) hold when the data are split by a metadata flag such as sex? Every analysis uses donors as the unit, tests a flag directly with a flag-by-condition interaction, and compares each half with random subsets of the same size, so that a loss of power is not read as an effect.

#strong[What the answer is.]

- #strong[The donor is the largest structure in every team's embedding; disease leaves a small trace, sex a local one.] Donor (or library) explains 4.0% to 23.4% of the within-class variance of the embeddings, depending on the team's integration; then nuclear depth, within-study batch, study and region. With the library design held fixed (B1 version 3), AD against control explains variance beyond its null only in ALL custom (p 0.007, q 0.019), where age is beyond its null too (p 0.035), so disease cannot be separated from age there; in neighbourhoods it exceeds its null in ALL custom (combined p 0.002) and excGSE263468 custom (combined p 0.006), not with ClawBio and fable5.1: custom's lighter integration keeps a small AD signal. Sex explains no variance beyond the null in any object, but is a local neighbourhood signal in ALL custom (combined p 0.004, q 0.007). None of the 48 clusters that one metadata value defines is defined by condition, AD against control, sex, APOE or age, which is what chance gives (B1's rule would define 0.0 to 0.4 such clusters per object and covariate by chance). B1's post hoc Lamp5 candidate (a higher Lamp5 share of AD donors' inhibitory neurons in custom's ALL clustering) is not supported as a gain: B3's re-estimate finds Lamp5 flat against references outside GABAergic neurons (−0.42 to +0.06 log2) while Sst falls, so relative sparing at most; the shift within GABAergic neurons depends on whose labels are used (custom clusters +3.8 (p 0.010); custom MapMyCells +2.3 (p 0.096); fable5.1 +2.7 (p 0.074); ClawBio +0.3 (p 0.81)), and after selection its p is about 0.33 (0.010 × 35). The GFAP-high astrocyte shift is a weak, unreplicated candidate (sections 3 and 5).
- #strong[Composition: lower GABAergic and higher microglial share in AD, solid for these donors, not established across studies.] Measured over the six classes present in every unit, with study as a fixed covariate, the GABAergic share is lower in AD (−0.89 to −0.58 log2) and the microglial share higher (+0.50 to +1.09), at BH q ≤ 0.034 with every team's labels in both pools. With study treated as random, 0 of the 12 intervals for the two classes exclude 0, and modelling GSE263468's region and chemistry mix shrinks the ALL microglia effect to +0.37 to +0.43 (not significant with ClawBio labels) (section 5).
- #strong[No flag robustly modifies the composition finding, at a power that sees only large modifications.] Within-study interactions give 2 "matters" verdicts, both with custom labels only, and neither holds up: the PMI result is lost when one donor is left out, and the GSE138852 result rests on very few nuclei and one labelling (a post hoc minimum-count rule now excludes it); the design could detect only interactions of about 1.2 to 1.6 log2 or more for the categorical flags in ALL. Sorted material: GSE327289 shows the opposite AD effect on microglia relative to astrocytes, inseparable from that study and dependent on whose labels are used; NeuN+ sorting, compared within donor and region, changes nothing. The GFAP-high astrocyte shift is a candidate, not a finding: selected in these data, shared donors across the two teams, and weakened by adjustment (section 5).
- #strong[Cell populations (B4, final): no donor-level flag detectably changes the cluster structure; in ALL two library halves do, one through region-specific neurons and one through technology.] In excGSE263468 all 8 testable halves hold (sex, APOE ε4, age and PMI; 100 matched random subsets each, with Harmony, the pre-set primary), as do the 2 sex halves of fable5.1's object; chemistry, region, sort and the study leave-outs are not separable from study there. In ALL the 8 halves of sex, APOE ε4, age and PMI hold (50 subsets each). Of the 6 library halves, judged against random subsets matched on library type by a rule fixed before any ALL result was read, two change: both lie below every one of their 50 library-type-matched random subsets on both AMI and kNN preservation, and both are labelled unresolved because 50 subsets cannot show a tail probability below the rule's threshold. Chemistry "other" (Drop-seq and 10x v2) is technical: without the deeper 10x v3 libraries the L2/3 IT and Chandelier clusters are not recovered. Region "other" is biological, through region-specific neuron populations: without frontal libraries a frontal L4 IT cluster is lost (best Jaccard 0.10 against 0.70 in the subsets); without non-frontal libraries a non-frontal L2--4 IT CUX2/RORB cluster is lost (best Jaccard 0.02 against 0.58 in the subsets). B1 also found that region structures the embedding in ALL. "Holds" means no detectable change in the overall partition or the neighbourhoods; AMI is dominated by seed noise, and kNN preservation is the informative measure (section 4).
- #strong[Differential expression (B2, final): no flag detectably changes the AD genes where it can be tested.] None of the 43 tests of a two-level flag in a cell type matters (flags tested: sex and age in excGSE263468; sex, sort, APOE4, age and PMI in ALL). Chemistry and region in ALL are not separable: inside GSE263468 both are tied to Drop-seq against 10x libraries, a technical confound. Leaving out one study shows no detectable effect (leave-outs tested: 30 in excGSE263468 and 35 in ALL): the one "matters" call in each pool, OPCs without GSE138852, is at the rate chance gives (0.9 and 1.2 expected) and is carried by one control library. GSE327289's "microglia" are perivascular macrophages, now analysed apart, and their AD signal is borderline (6 genes with limma, none with edgeR; 16 AD and 7 control donors). The AD genes for endothelial cells, pericytes, T cells, fibroblasts and smooth muscle cells rest mostly on that one sorted study (54--100% of their counts) (section 6).
- #strong[The published claims: whether they hold in each half cannot be answered with these claims.] Under the registry's rule 10 of 45 tested claims reproduce in the full data (6 only at an uncorrected threshold); under the reviewer's claim-level rule, 40. 9 of the 10 cannot be split by any flag, the tenth fails in both halves as often as donor loss predicts, the testable interactions could detect only 1.3 to 4.2 log2, and the study with the most splittable donors has a batch present only in its controls (section 7).
- #strong[Several flags cannot be tested at all.] In the excGSE263468 pool, Chemistry, Region, Sort and APOE4 split along study lines (not separable from study); in ALL they become testable only through GSE263468's donors (section 1).

#figure(image("../figures/fig0-1_summary-matrix.svg", width: 100.0%),
  caption: [
    #strong[Figure 0.1.] Which metadata matters for which finding. Rows: the eight flags; columns: the five kinds of finding, one per analysis; one panel per pool. Colour: the analysis's verdict for that flag over all the cell classes, clusters or claims it tested (any 'matters' makes the cell 'matters'). 'Matters' for the embedding (B1) means the flag explains more within-study variance than a restricted permutation of donors gives; for the other analyses it means the flag changes the AD-against-control finding by the analysis's own rule. 'Candidate': the rule is met only in part, in one labelling, or not robustly (B3: a 'matters' in one labelling or lost when one donor is left out). 'Not separable': the flag splits along study lines. 'Not assessable': too few donors of a condition in a half, or not testable. Dashed: analysis (or, for an interim analysis, that pool) still running; i: interim result. †: a caveat from the independent statistical review or from the analysis itself qualifies the cell (table below and section 9). Verdicts, no intervals; donors and intervals are in each section. Source: each section's verdict table (`build/verdicts/`), from the analyses' own tables.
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
    [excGSE263468], [Sex], [no detectable effect (within the null (design held fixed, B1) in all three objects)], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves; 3 cluster(s) flagged by the per-cluster screen (chance level with Harmony); fable5.1 check: no detectable change)], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [no detectable effect (11 classes tested; 1 crit. in 2)], [not assessable (cannot be answered: 1 of 10 reproduced claims splittable (reproduced in 0 of 1 halves; random subsets of that size reproduce it in 12% or fewer)) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Chemistry], [not separable (constant within every study)], [not separable (takes whole studies)], [not separable (split along study lines)], [not separable (split along study lines)], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Region], [not separable (constant within every study)], [not separable (takes whole studies)], [not separable (split along study lines)], [not separable (split along study lines)], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Sort], [not separable (constant within every study)], [not separable (takes whole studies)], [not separable (sorted material is GSE327289 alone) † review: GSE327289's microglia/astrocyte effect depends on whose labels are used], [not separable (split along study lines)], [not separable (constant within every study) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [APOE4], [no detectable effect (within the null (design held fixed, B1) in all three objects; neighbourhoods beyond the design-fixed null (combined test) in ClawBio (p 0.012, q 0.072; both statistics); custom (p 0.014, q 0.024; both statistics); recorded for 38 donors of two studies (GSE243292, GSE327289))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves; 1 cluster(s) flagged by the per-cluster screen (chance level with Harmony))], [not separable (split along study lines)], [not assessable (\< 3 donors of a condition in a half)], [not assessable (cannot be answered: 0 of 10 reproduced claims splittable) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Age], [no detectable effect (within the null (design held fixed, B1) in all three objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.032, q 0.038); numeric age within its null (q 0.17 to 0.34); recorded for 87 donors of two studies (GSE284141, GSE327289))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves; unresolved with Harmony: ≥ 72 y, \< 72 y; within GSE327289 only; changes without integration by the rule in \< 72 y (unresolved, not a result)) † \< 72 y is not a result (B4 version 2, after review): it holds, unresolved, with Harmony, the pre-set primary; the 'changes' without integration has no basis for age], [no detectable effect (6 classes; detectable ≥ 0.8 log2)], [no detectable effect (3 classes tested; 1 crit. in 1)], [not assessable (cannot be answered: 0 of 10 reproduced claims splittable) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [PMI], [no detectable effect (within the null (design held fixed, B1) in all three objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.016, q 0.024); numeric pmi within its null (q 0.17 to 0.34); recorded for 16 donors of one study (GSE284141))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves; unresolved with Harmony: ≥ 26.5 h; within GSE284141 only)], [candidate (candidate: Microglia (+PVM) (ClawBio); matters: Microglia (+PVM) (custom); candidate: Microglia (+PVM) (fable5.1); leave-one-donor-out largest q 0.62; 'matters' in one labelling only)], [not assessable (\< 3 donors of a condition in a half)], [not assessable (cannot be answered: 1 of 10 reproduced claims splittable (reproduced in 0 of 1 halves; random subsets of that size reproduce it in 12% or fewer)) † review: the flag question cannot be answered with these claims],
    [excGSE263468], [Study left out], [not separable (study itself: no null; 1.3 to 8.3% of within-class variance)], [not separable (each study left out)], [candidate (matters: Glutamatergic (custom); leave-one-donor-out largest q 0.09; 'matters' in one labelling only) † review: the GSE138852 result rests on very few nuclei and one labelling], [no detectable effect (30 leave-outs tested; 1 'matters' call (OPC without GSE138852) at chance level, \~0.9 expected; carried by single libraries) † OPC without GSE138852: chance level, carried by one control library], [not assessable (n/a: each claim is tested in its own study) † review: the flag question cannot be answered with these claims],
    [ALL], [Sex], [no detectable effect (within the null (design held fixed, B1) in both objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.004, q 0.007))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves; unresolved with Harmony: female; 4 cluster(s) flagged by the per-cluster screen (chance level not estimated in this pool))], [no detectable effect (6 classes; detectable ≥ 0.6 log2)], [no detectable effect (9 classes tested)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Chemistry], [matters (beyond the null (design held fixed, B1; q \< 0.05) in custom (p 0.001, q 0.005); fable5.1 (p 0.001, q 0.005); neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.002, q 0.005; both statistics); fable5.1 (p 0.002, q 0.009; both statistics))], [matters († technical: Drop-seq and 10x v2 against 10x v3 (depth and the donor sets run on each); structure changes by the rule in the 'other' half against library-type-matched subsets, with and without integration; unresolved at 50 subsets; within GSE263468 only; 2 cluster(s) flagged by the per-cluster screen (chance level not estimated in this pool)) † technical: the Drop-seq and 10x v2 half against 10x v3 libraries; unresolved by the interval rule], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [not separable (technical confound in GSE263468 donors)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Region], [matters (beyond the null (design held fixed, B1; q \< 0.05) in custom (p 0.001, q 0.005); fable5.1 (p 0.001, q 0.005); neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.002, q 0.005; both statistics); fable5.1 (p 0.002, q 0.009; both statistics))], [matters († biological: region-specific neuron populations (the frontal L4 IT cluster, lost from the 'other' half; the non-frontal L2--4 IT CUX2/RORB cluster, lost from the frontal half, which holds overall); structure changes by the rule in the 'other' half against library-type-matched subsets, with and without integration; unresolved at 50 subsets; unresolved with Harmony: frontal; within GSE263468 only; 5 cluster(s) flagged by the per-cluster screen (chance level not estimated in this pool)) † biological: region-specific neuron populations, as B1 found; unresolved by the interval rule], [no detectable effect (6 classes; detectable ≥ 0.8 log2)], [not separable (technical confound in GSE263468 donors)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Sort], [no detectable effect (within the null (design held fixed, B1) in both objects)], [no detectable effect (no detectable change within neurons in 2 of 2 halves (library-type-matched); within GSE263468 only; 4 cluster(s) flagged by the per-cluster screen (chance level not estimated in this pool); changes without integration by the rule in unsorted (unresolved, not a result))], [no detectable effect (NeuN+ within donor and region: no class changes (q ≥ 0.60))], [no detectable effect (4 classes tested; 1 crit. in 1)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [APOE4], [no detectable effect (within the null (design held fixed, B1) in both objects; recorded for 83 donors of three studies (GSE243292, GSE263468, GSE327289))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves; 1 cluster(s) flagged by the per-cluster screen (chance level not estimated in this pool))], [no detectable effect (6 classes; detectable ≥ 0.9 log2)], [no detectable effect (3 classes tested)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Age], [no detectable effect (within the null (design held fixed, B1) in both objects; neighbourhoods beyond the design-fixed null (combined test) in custom (p 0.032, q 0.048); numeric age p \< 0.05 but q ≥ 0.05 in custom (p 0.035, q 0.064); recorded for 133 donors of three studies (GSE263468, GSE284141, GSE327289))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves; 1 cluster(s) flagged by the per-cluster screen (chance level not estimated in this pool))], [no detectable effect (6 classes; detectable ≥ 0.3 log2)], [no detectable effect (7 classes tested)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [PMI], [no detectable effect (p \< 0.05 but q ≥ 0.05 (design held fixed, B1) in custom (p 0.025, q 0.055); fable5.1 (p 0.015, q 0.055); neighbourhoods beyond the design-fixed null (combined test) in fable5.1 (p 0.006, q 0.013; both statistics); numeric pmi within its null (q 0.17 to 0.30); recorded for 61 donors of two studies (GSE263468, GSE284141))], [no detectable effect (no detectable change in the overall partition or neighbourhoods in 2 of 2 halves)], [no detectable effect (6 classes; detectable ≥ 0.3 log2)], [no detectable effect (6 classes tested)], [not assessable (claims are from the six excGSE263468 studies)],
    [ALL], [Study left out], [not separable (study itself: no null; 2.4 to 3.1% of within-class variance)], [not separable (each study left out)], [candidate (candidate: Glutamatergic (fable5.1))], [no detectable effect (35 leave-outs tested; 1 'matters' call (OPC without GSE138852) at chance level, \~1.2 expected; carried by single libraries) † OPC without GSE138852: chance level, carried by one control library], [not assessable (claims are from the six excGSE263468 studies)],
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
- #strong[Cell populations (B4).] One fixed embedding and clustering protocol, taken from the teams' documented runs and not tuned per subset, run on the full data, on each half of each flag, and on many random subsets matched on donors per condition and study; each half's recovery of the full-data clusters (best-match Jaccard), agreement of the whole partition and preservation of neighbourhoods are compared with the matched subsets and with the full data's own seed-to-seed variation. In ALL, the halves of the library flags (chemistry, region, sort) are compared with random subsets matched on library type, by a rule fixed before any ALL result was read. Details in section 4 and B4's `methods.md`.
- #strong[Composition (B3, version 2).] Per donor, each class's log-ratio to the geometric mean of the six classes present in every unit; AD against control with study as a fixed covariate (limma, robust empirical Bayes), cross-checked with study as random (Hartung--Knapp intervals) and with propeller; the flag-by-condition interaction fitted only within studies that hold every level-by-condition cell (age and PMI continuous); a flag "matters" for a class if its interaction has BH q \< 0.05 within the flag and pool-wide. Three teams' labels in turn.
- #strong[Differential expression (B2).] Donor-by-cell-type pseudobulk; AD against control with study in the model; the flag-by-condition interaction in one model of all donors, with a permutation null; the agreement of each flag's two halves with each other, against relabelled halves. Details in section 6 and B2's `methods.md`.
- #strong[Published claims (B5, version 2).] Each of the registered claims tested within its own study on donor pseudobulk (edgeR quasi-likelihood; paired within donors for state-against-reference claims), under the registry's rule and, as a post hoc sensitivity, the reviewer's claim-level rule; in each half with at least three donors per group, against 200 matched random subsets; and with a flag-by-condition interaction, assessable only with at least three donors in every cell.

#figure(
  align(center)[#table(
    columns: (5.71%, 35.71%, 21.43%, 4.29%, 8.57%, 7.14%, 8.57%, 8.57%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Analysis], [Question], [Folder], [Report section], [Status], [Brought in], [report.md checksum], [methods.md checksum],),
    table.hline(),
    [B1-flags], [The metadata inventory and the per-donor flags (B1, step 1).], [analyses/metadata\_structure/], [1], [in this report], [2026-11-13], [867cf172a765], [0cba75d4e950],
    [B1], [Which metadata structures each team's embedding and clustering, and which clusters one metadata value defines?], [analyses/metadata\_structure/], [3], [in this report], [2026-11-13], [867cf172a765], [0cba75d4e950],
    [B4], [Do the cell populations (embedding and clustering) hold in each half of each flag?], [analyses/metadata\_sensitivity\_clustering/], [4], [in this report], [2026-11-13], [5a4ae3432378], [84f485acc1aa],
    [B3], [Does cell-type composition, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_composition/], [5], [in this report], [2026-11-13], [3c188e534006], [9c7224240f05],
    [B2], [Does cell-type differential expression, AD against control, hold in each half of each flag?], [analyses/metadata\_sensitivity\_de/], [6], [in this report], [2026-11-13], [02b2fcedc05f], [607bb0dbffa6],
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
#strong[Status.] This section is built from B4's report (version 3, about 16:50 UTC on 2026-11-13) and the tables behind it. #strong[Final:] custom, excGSE263468: the 8 testable halves (100 matched random subsets each); custom, excGSE263468: the 12 halves not separable from study; custom, ALL: the 14 testable halves (50 matched random subsets each); custom, ALL: the 7 halves not separable from study; fable5.1, excGSE263468: the 2 testable halves (100 matched random subsets each); custom, excGSE263468: the seed-to-seed ceiling; custom, ALL: the ceiling at 50,000 nuclei (its extra full-data seeds were not run); fable5.1, excGSE263468: the ceiling at 50,000 nuclei. #strong[Not run:] ALL: the extra full-data seeds (its ceiling is the cell-subsample baseline only); ALL: the chance level of the per-cluster screen; the nuclei-matched random subsets the independent review recommends.

]
#block(fill: rgb("#fbf4f5"), stroke: (left: 2.5pt + rgb("#BB5566")), inset: 8pt, width: 100%)[
#strong[Independent review of B4 (2026-11-13, 14:40--15:05 UTC): Sound with corrections.] The design, the code and every verdict of no detectable change stand. B4 has applied it in its version 2, and this section follows B4's revised verdicts: the interim "changes" for age \< 72 y is not a result; "no detectable change" covers the overall partition and neighbourhoods, not single populations; each p carries a Clopper--Pearson interval, and a half whose interval straddles the cut-off is unresolved; the random subsets match donors, not nuclei (the nuclei-matched subsets the review recommends have not been run); the version with Harmony is the only primary; the per-cluster screen is at chance with Harmony but not without integration; and in ALL the library-level flags are judged against draws stratified by library type. The review and its checks: `analyses/review/B4_clustering_review.md` and `B4_checks/`.

]
The most basic finding of the pooled data is its cell populations: the clusters that an embedding and clustering find. B4 asked whether they come back when the data are cut by a flag. It ran one fixed protocol, the team's own (variable genes, normalisation, PCA, Harmony, a nearest-neighbour graph, Leiden at the team's resolution; fixed before any result), on every nucleus of an object, which gives the #emph[reference] clusters; then on each half of each flag; and compared each half with the reference restricted to the same nuclei. A smaller dataset clusters differently whatever the flag, so each half is judged against random subsets with the same number of donors (libraries, for chemistry, region and sort) from each study and condition, 100 per half (50 in the ALL pool), every run on at most 50,000 nuclei. A flag changes the structure only if its half does worse than these subsets: p ≤ 0.025 for the agreement of the whole partition (adjusted mutual information, AMI) or for the share of each nucleus's neighbours that it keeps (kNN preservation). Otherwise there is no detectable change in the overall partition or neighbourhoods. The version with Harmony, the team's own, is the primary, fixed in advance; the same protocol without integration is shown beside it. Objects: the custom team's excGSE263468 and ALL objects and the fable5.1 team's excGSE263468 object (sex only, with that team's own protocol).

#strong[The answer so far.] In the custom team's excGSE263468 object, 8 of 8 testable halves (sex, APOE4, age and PMI) show no detectable change in the overall partition or neighbourhoods, and the structure changes in no half. By chance alone about 0.3 "changes" are expected across the 8 halves (each is tested at a size of at most 0.04 over its two measures; the chance of at least one is 0.28). 3 of them are unresolved with Harmony (Age: ≥ 72 y, Age: \< 72 y and PMI: ≥ 26.5 h): the Clopper--Pearson interval for the tail probability straddles 0.025, so 100 subsets cannot place them on either side of the cut-off. Chemistry, region and sort take whole studies in this pool, so they cannot be separated from study, nor can leaving out a study; their verdict is fixed by design. On the fable5.1 team's own object, with that team's own protocol, the female and male halves show no detectable change: the same verdicts as on the custom team's object. In ALL, 8 of 8 donor-level halves show no detectable change; of the library-level flags, chemistry changes, region changes and sort shows no detectable change within neurons (both changes unresolved at 50 subsets; below).

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (7.26%, 10.06%, 10.61%, 6.7%, 5.59%, 10.61%, 10.61%, 6.7%, 10.06%, 12.29%, 5.59%, 3.91%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Object], [Half], [Units], [Nuclei (run)], [Random subsets], [AMI (pct; p)], [kNN preservation (pct; p)], [Mean best Jaccard (pct)], [Verdict, Harmony (primary)], [Without integration], [kNN pct, adjusted (post hoc)], [Studies split / whole],),
    table.hline(),
    [custom, excGSE263468], [Sex: female], [60 donors (21 AD, 12 control, 27 other)], [138,754 (50,000)], [100 matched], [0.838 (61st; p 0.61)], [0.499 (9th; p 0.099 \[0.042, 0.164\])], [0.675 (26th)], [no detectable change], [no detectable change (unresolved): AMI 35th, kNN 6th], [18th / 22nd], [5 / 0],
    [custom, excGSE263468], [Sex: male], [78 donors (22 AD, 18 control, 38 other)], [263,013 (50,000)], [100 matched], [0.839 (47th; p 0.48)], [0.562 (51st; p 0.51)], [0.666 (33rd)], [no detectable change], [no detectable change: AMI 41st, kNN 46th], [14th / 11th], [5 / 1],
    [custom, excGSE263468], [Chemistry: 10x v3], [122 libraries (32 AD, 30 control, 60 other)], [268,742 (50,000)], [20 size-only], [0.846 (30th; p 0.33)], [0.411 (0th; p 0.048)], [0.704 (40th)], [not separable from study], [--], [--], [0 / 4],
    [custom, excGSE263468], [Chemistry: other], [21 libraries (11 AD, 5 control, 5 other)], [133,025 (50,000)], [20 size-only], [0.777 (0th; p 0.048)], [0.290 (0th; p 0.048)], [0.573 (5th)], [not separable from study], [--], [--], [0 / 2],
    [custom, excGSE263468], [Region: frontal], [51 libraries (24 AD, 10 control, 17 other)], [331,473 (50,000)], [20 size-only], [0.834 (35th; p 0.38)], [0.298 (0th; p 0.048)], [0.624 (5th)], [not separable from study], [--], [--], [0 / 3],
    [custom, excGSE263468], [Region: other], [92 libraries (19 AD, 25 control, 48 other)], [70,294 (50,000)], [20 size-only], [0.800 (0th; p 0.048)], [0.337 (0th; p 0.048)], [0.433 (0th)], [not separable from study], [--], [--], [0 / 3],
    [custom, excGSE263468], [Sort: sorted], [76 libraries (16 AD, 12 control, 48 other)], [36,935 (36,935)], [20 size-only], [0.700 (0th; p 0.048)], [0.170 (0th; p 0.048)], [0.369 (0th)], [not separable from study], [--], [--], [0 / 1],
    [custom, excGSE263468], [Sort: unsorted], [67 libraries (27 AD, 23 control, 17 other)], [364,832 (50,000)], [20 size-only], [0.831 (15th; p 0.19)], [0.532 (5th; p 0.095)], [0.671 (10th)], [not separable from study], [--], [--], [0 / 5],
    [custom, excGSE263468], [APOE4: ε4 carrier], [17 donors (13 AD, 0 control, 4 other)], [72,397 (50,000)], [100 matched], [0.820 (87th; p 0.87)], [0.287 (13th; p 0.14)], [0.679 (72nd)], [no detectable change], [no detectable change: AMI 13th, kNN 17th], [5th / 3rd], [2 / 0],
    [custom, excGSE263468], [APOE4: no ε4], [21 donors (11 AD, 9 control, 1 other)], [66,759 (50,000)], [100 matched], [0.803 (97th; p 0.97)], [0.258 (86th; p 0.86)], [0.587 (49th)], [no detectable change], [no detectable change: AMI 13th, kNN 81st], [82nd / 88th], [2 / 0],
    [custom, excGSE263468], [Age: ≥ 72 y], [44 donors (14 AD, 6 control, 24 other)], [26,278 (26,278)], [100 matched], [0.688 (84th; p 0.84)], [0.181 (2nd; p 0.030 \[0.002, 0.070\])], [0.395 (68th)], [no detectable change (unresolved)], [no detectable change (unresolved): AMI 52nd, kNN 3rd], [3rd / 10th], [1 / 0],
    [custom, excGSE263468], [Age: \< 72 y], [43 donors (14 AD, 5 control, 24 other)], [136,609 (50,000)], [100 matched], [0.804 (3rd; p 0.040 \[0.006, 0.085\])], [0.352 (26th; p 0.27)], [0.670 (17th)], [no detectable change (unresolved)], [changes by the rule (unresolved; not a result): AMI 1st, kNN 28th], [14th / 9th], [1 / 1],
    [custom, excGSE263468], [PMI: ≥ 26.5 h], [8 donors (7 AD, 1 control)], [57,927 (50,000)], [100 matched], [0.822 (97th; p 0.97)], [0.236 (6th; p 0.069 \[0.022, 0.126\])], [0.650 (97th)], [no detectable change (unresolved)], [no detectable change (unresolved): AMI 45th, kNN 5th], [4th / 6th], [1 / 0],
    [custom, excGSE263468], [PMI: \< 26.5 h], [8 donors (5 AD, 3 control)], [68,025 (50,000)], [100 matched], [0.757 (10th; p 0.11)], [0.269 (66th; p 0.66)], [0.542 (21st)], [no detectable change], [no detectable change: AMI 34th, kNN 67th], [74th / 38th], [1 / 0],
    [custom, excGSE263468], [Without GSE138852], [132 donors (40 AD, 27 control, 65 other)], [390,435 (50,000)], [20 size-only], [0.861 (65th; p 0.67)], [0.414 (0th; p 0.048)], [0.677 (15th)], [not separable from study], [--], [--], [0 / 5],
    [custom, excGSE263468], [Without GSE243292], [123 donors (35 AD, 28 control, 60 other)], [280,074 (50,000)], [20 size-only], [0.848 (30th; p 0.33)], [0.636 (10th; p 0.14)], [0.743 (80th)], [not separable from study], [--], [--], [0 / 5],
    [custom, excGSE263468], [Without GSE284141], [122 donors (31 AD, 26 control, 65 other)], [275,815 (50,000)], [20 size-only], [0.854 (50th; p 0.52)], [0.596 (0th; p 0.048)], [0.668 (20th)], [not separable from study], [--], [--], [0 / 5],
    [custom, excGSE263468], [Without GSE287652], [128 donors (43 AD, 20 control, 65 other)], [379,740 (50,000)], [20 size-only], [0.851 (10th; p 0.14)], [0.679 (60th; p 0.62)], [0.737 (70th)], [not separable from study], [--], [--], [0 / 5],
    [custom, excGSE263468], [Without GSE303823], [118 donors (39 AD, 26 control, 53 other)], [317,939 (50,000)], [20 size-only], [0.832 (15th; p 0.19)], [0.583 (0th; p 0.048)], [0.697 (35th)], [not separable from study], [--], [--], [0 / 5],
    [custom, excGSE263468], [Without GSE327289], [67 donors (27 AD, 23 control, 17 other)], [364,832 (50,000)], [20 size-only], [0.840 (35th; p 0.38)], [0.548 (10th; p 0.14)], [0.655 (10th)], [not separable from study], [--], [--], [0 / 5],
    [custom, ALL], [Sex: female], [85 donors (33 AD, 18 control, 34 other)], [377,067 (50,000)], [50 matched], [0.832 (10th; p 0.12)], [0.527 (6th; p 0.078 \[0.013, 0.165\])], [0.614 (8th)], [no detectable change (unresolved)], [no detectable change: AMI 80th, kNN 14th], [14th / 6th], [6 / 0],
    [custom, ALL], [Sex: male], [99 donors (28 AD, 29 control, 42 other)], [454,438 (50,000)], [50 matched], [0.835 (24th; p 0.25)], [0.558 (86th; p 0.86)], [0.613 (22nd)], [no detectable change], [no detectable change (unresolved): AMI 8th, kNN 88th], [68th / 74th], [6 / 1],
    [custom, ALL], [Chemistry: 10x v3], [167 libraries (51 AD, 45 control, 71 other)], [514,275 (50,000)], [50 library-type-matched], [0.854 (100th; p 1.00)], [0.398 (100th; p 1.00)], [0.629 (82nd)], [no detectable change], [no detectable change: AMI 100th, kNN 100th], [not used], [1 / 4],
    [custom, ALL], [Chemistry: other], [219 libraries (100 AD, 50 control, 69 other)], [317,230 (50,000)], [50 library-type-matched], [0.813 (0th; p 0.020 \[0.000, 0.071\])], [0.319 (0th; p 0.020 \[0.000, 0.071\])], [0.661 (26th)], [changes (unresolved)], [changes by the rule (unresolved): AMI 2nd, kNN 0th], [not used], [1 / 2],
    [custom, ALL], [Region: frontal], [187 libraries (82 AD, 45 control, 60 other)], [628,586 (50,000)], [50 library-type-matched], [0.843 (90th; p 0.90)], [0.300 (6th; p 0.078 \[0.013, 0.165\])], [0.694 (94th)], [no detectable change (unresolved)], [no detectable change (unresolved): AMI 94th, kNN 8th], [not used], [1 / 3],
    [custom, ALL], [Region: other], [199 libraries (69 AD, 50 control, 80 other)], [202,919 (50,000)], [50 library-type-matched], [0.775 (0th; p 0.020 \[0.000, 0.071\])], [0.417 (0th; p 0.020 \[0.000, 0.071\])], [0.561 (0th)], [changes (unresolved)], [changes by the rule (unresolved): AMI 0th, kNN 0th], [not used], [1 / 3],
    [custom, ALL], [Sort: sorted (GSE263468 NeuN+ libraries + all of GSE327289), within neurons], [204 libraries (73 AD, 45 control, 86 other)], [275,860 (50,000)], [50 library-type-matched], [0.812 (18th; p 0.20)], [0.524 (54th; p 0.55)], [0.775 (24th)], [no detectable change], [no detectable change: AMI 70th, kNN 64th], [not used], [1 / 1],
    [custom, ALL], [Sort: unsorted (GSE263468 All-nuclei libraries + the five other studies), within neurons], [182 libraries (78 AD, 50 control, 54 other)], [555,645 (50,000)], [50 library-type-matched], [0.834 (10th; p 0.12)], [0.707 (52nd; p 0.53)], [0.708 (0th)], [no detectable change], [changes by the rule (unresolved; not a result): AMI 0th, kNN 46th], [not used], [1 / 5],
    [custom, ALL], [APOE4: ε4 carrier], [38 donors (24 AD, 3 control, 11 other)], [233,182 (50,000)], [50 matched], [0.845 (76th; p 0.76)], [0.317 (32nd; p 0.33)], [0.709 (82nd)], [no detectable change], [no detectable change: AMI 72nd, kNN 54th], [60th / 70th], [3 / 0],
    [custom, ALL], [APOE4: no ε4], [45 donors (18 AD, 22 control, 5 other)], [300,092 (50,000)], [50 matched], [0.853 (66th; p 0.67)], [0.372 (58th; p 0.59)], [0.644 (22nd)], [no detectable change], [no detectable change: AMI 34th, kNN 44th], [46th / 68th], [3 / 0],
    [custom, ALL], [Age: ≥ 73 y], [69 donors (29 AD, 11 control, 29 other)], [284,113 (50,000)], [50 matched], [0.853 (90th; p 0.90)], [0.341 (38th; p 0.39)], [0.711 (68th)], [no detectable change], [no detectable change: AMI 52nd, kNN 50th], [36th / 32nd], [2 / 0],
    [custom, ALL], [Age: \< 73 y], [64 donors (17 AD, 17 control, 30 other)], [299,475 (50,000)], [50 matched], [0.828 (34th; p 0.35)], [0.344 (18th; p 0.20)], [0.658 (52nd)], [no detectable change], [no detectable change: AMI 54th, kNN 24th], [20th / 16th], [2 / 1],
    [custom, ALL], [PMI: ≥ 15.5 h], [31 donors (15 AD, 12 control, 4 other)], [242,524 (50,000)], [50 matched], [0.840 (98th; p 0.98)], [0.273 (42nd; p 0.43)], [0.698 (96th)], [no detectable change], [no detectable change: AMI 82nd, kNN 76th], [58th / 64th], [2 / 0],
    [custom, ALL], [PMI: \< 15.5 h], [30 donors (15 AD, 9 control, 6 other)], [288,674 (50,000)], [50 matched], [0.813 (20th; p 0.22)], [0.263 (20th; p 0.22)], [0.627 (10th)], [no detectable change], [no detectable change: AMI 20th, kNN 18th], [22nd / 28th], [2 / 0],
    [custom, ALL], [Without GSE138852], [178 donors (58 AD, 44 control, 76 other)], [819,238 (50,000)], [20 size-only], [0.848 (45th; p 0.48)], [0.396 (0th; p 0.048)], [0.589 (20th)], [not separable from study], [--], [--], [0 / 6],
    [custom, ALL], [Without GSE243292], [169 donors (53 AD, 45 control, 71 other)], [709,812 (50,000)], [20 size-only], [0.855 (70th; p 0.71)], [0.643 (65th; p 0.67)], [0.640 (60th)], [not separable from study], [--], [--], [0 / 6],
    [custom, ALL], [Without GSE263468], [138 donors (43 AD, 30 control, 65 other)], [437,156 (50,000)], [20 size-only], [0.798 (0th; p 0.048)], [0.453 (0th; p 0.048)], [0.573 (0th)], [not separable from study], [--], [--], [0 / 6],
    [custom, ALL], [Without GSE284141], [168 donors (49 AD, 43 control, 76 other)], [679,224 (50,000)], [20 size-only], [0.848 (40th; p 0.43)], [0.627 (20th; p 0.24)], [0.585 (5th)], [not separable from study], [--], [--], [0 / 6],
    [custom, ALL], [Without GSE287652], [174 donors (61 AD, 37 control, 76 other)], [804,478 (50,000)], [20 size-only], [0.862 (100th; p 1.00)], [0.655 (60th; p 0.62)], [0.666 (95th)], [not separable from study], [--], [--], [0 / 6],
    [custom, ALL], [Without GSE303823], [164 donors (57 AD, 43 control, 64 other)], [744,575 (50,000)], [20 size-only], [0.863 (100th; p 1.00)], [0.609 (0th; p 0.048)], [0.603 (20th)], [not separable from study], [--], [--], [0 / 6],
    [custom, ALL], [Without GSE327289], [113 donors (45 AD, 40 control, 28 other)], [794,547 (50,000)], [20 size-only], [0.847 (50th; p 0.52)], [0.553 (0th; p 0.048)], [0.634 (60th)], [not separable from study], [--], [--], [0 / 6],
    [fable5.1, excGSE263468], [Sex: female], [60 donors (21 AD, 12 control, 27 other)], [142,594 (50,000)], [100 matched], [0.829 (18th; p 0.19)], [0.356 (70th; p 0.70)], [0.662 (27th)], [no detectable change], [no detectable change: AMI 51st, kNN 28th], [65th / 81st], [5 / 0],
    [fable5.1, excGSE263468], [Sex: male], [78 donors (22 AD, 18 control, 38 other)], [253,781 (50,000)], [100 matched], [0.852 (89th; p 0.89)], [0.334 (62nd; p 0.62)], [0.760 (69th)], [no detectable change], [no detectable change: AMI 81st, kNN 84th], [30th / 23rd], [5 / 1],
  )]
  , caption: [#strong[Table 4.1.] Clustering: each flag half against matched random subsets, by pooled object.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Unresolved: the 95% Clopper--Pearson interval for the half's tail probability (in brackets after p, where p ≤ 0.1) straddles 0.025 on AMI or kNN preservation, so 100 subsets cannot place it on either side of the cut-off; 'changes by the rule' when unresolved is not a result. kNN pct, adjusted (post hoc): B4's percentile of the half's kNN preservation with Harmony after adjusting, within its random subsets, for nuclei available and used, effective donors and study shares, and (second number) also the cell-class mix; added after the independent review, rough (3 to 8 covariates on 100 subsets). 'Not used': for the library-level halves the adjustment extrapolates beyond the range of their draws, and B4 does not use it to read them. Library-level halves in ALL (chemistry, region, sort) are judged, as B4 fixed before any ALL result (methods 1.8), against draws of libraries matched on study, condition and library type (the other two library attributes), 50 per half, with the measures computed on the whole structure or, for sort, within neurons (5,000 per run); their study-and-condition draws are uninformative by construction and not shown. With 50 subsets a half below every subset has p 0.020, and its Clopper--Pearson interval can never lie wholly below 0.025, so such a change is labelled unresolved. Library-type matching does not match library size. Each half is run through one fixed protocol (the team's own: highly variable genes, PCA, Harmony, k-nearest-neighbour graph, Leiden) and compared with the same protocol on all the object's nuclei (the reference, seed 0), restricted to the half's nuclei. AMI: adjusted mutual information between the half's clusters and the reference clusters. kNN preservation: the share of each nucleus's nearest neighbours in the reference embedding that stay its neighbours in the half's own embedding. Mean best Jaccard: the mean, over reference clusters with at least 30 nuclei in the half, of the best Jaccard index with any of the half's clusters (descriptive). Brackets: the half's percentile among its random subsets (low: the half does worse than most) and the one-sided p, (1 + subsets at or below the half) / (subsets + 1). Random subsets draw the same number of donors (libraries for chemistry, region and sort) from each study and condition; they do not match the number of nuclei per donor or the cell-type mix. 'x of y': x run so far of the y planned. Verdict (B4's rule, fixed before any result; the version with Harmony is the primary): changes if p ≤ 0.025 for AMI or for kNN preservation. 'No detectable change' means no detectable change in the overall partition or neighbourhoods; it cannot see one population merging, and AMI's spread among random subsets is mostly seed noise, so kNN preservation is the more informative of the two (independent review). Not separable from study: the flag splits no study, and each study left out. Without integration: the same rule without Harmony, shown beside the primary. Studies split / whole: how many of the half's studies the flag divides and how many it takes whole; where some are whole, the test speaks for the divided ones only. Units: AD and control from B1's condition; 'other': intermediate pathology and non-AD dementia. Age and PMI halves are split at B1's medians in the pool. Table file: `analyses/report/tables/tab4-1_clustering-headline.tsv`.

]
]
]
#strong[Sex: no detectable change, in either team's object.] The female and male halves show no detectable change in the custom team's object or in fable5.1's, each with its own protocol, with and without integration. On AMI and mean best Jaccard they sit between the 13th and 89th percentiles of their matched random subsets. The lowest value is the female half's neighbourhood preservation in the custom object (9th percentile, p 0.099 with Harmony; 6th percentile, p 0.069 without), above the cut-off; in the fable5.1 object the same half and measure sit at the 70th and 28th percentiles. The fable5.1 result is the clean one. In the custom object the female half keeps neighbourhoods consistently a little worse than its subsets: over 7 runs (B4's and the review's reruns with new seeds) its neighbourhood preservation is between the 1st and 9th percentiles with Harmony and the 2nd and 7th without, every run below the subsets' median, always above the cut-off. Part of it is that a few donors with large libraries dominate the half's nuclei; adjusting for that and for study shares (and cell-class mix) moves it to the 18th to 22nd percentile (review, finding 7). "No detectable change" stands. The female half is unresolved on neighbourhood preservation without integration (6th percentile, p 0.069, 95% interval for the tail \[0.022, 0.126\]).

#strong[Age: \< 72 y (custom, excGSE263468): not a result.] With Harmony, the primary, it shows no detectable change (AMI 3rd percentile, p 0.040, 95% interval for the tail \[0.006, 0.085\]), but the interval straddles 0.025, so it is unresolved; without integration it crosses the line (1st percentile, p 0.020, 95% interval for the tail \[0.000, 0.054\]), also unresolved. The label has moved as subsets arrived: with 52 subsets, in B4's version 1, it changes with Harmony and holds without; with 100 it holds with Harmony and changes without. Rerun 6 times with new seeds by the independent review, its AMI with Harmony falls between the 2nd and 46th percentiles (median 12th), every one of the 7 runs below the subsets' median: a small, consistent shortfall with Harmony, below the cut-off, cause not identified. The comparison is narrow: 92% of the half's nuclei come from GSE284141, identical in the half and in every subset, so only GSE327289 varies. B4 has withdrawn the tauopathy-subtype reading of its version 1: the enrichment of corticobasal degeneration and Pick's disease among the younger GSE327289 donors is weak and does not predict AMI among the subsets (review, finding 1).

#strong[Chemistry: other (custom, ALL): not a result.] With Harmony, the primary, it shows no detectable change (AMI 0th percentile, p 0.020, 95% interval for the tail \[0.000, 0.071\]), but the interval straddles 0.025, so it is unresolved; without integration it crosses the line (2nd percentile, p 0.039, 95% interval for the tail \[0.001, 0.106\]), also unresolved. The comparison is narrow: 42% of the half's nuclei come from GSE138852 and GSE243292, identical in the half and in every subset, so only GSE263468 varies.

#strong[Region: other (custom, ALL): not a result.] With Harmony, the primary, it shows no detectable change (AMI 0th percentile, p 0.020, 95% interval for the tail \[0.000, 0.071\]), but the interval straddles 0.025, so it is unresolved; without integration it crosses the line (0th percentile, p 0.020, 95% interval for the tail \[0.000, 0.071\]), also unresolved. The comparison is narrow: 38% of the half's nuclei come from GSE138852, GSE287652 and GSE327289, identical in the half and in every subset, so only GSE263468 varies.

#strong[Sort: unsorted (custom, ALL): not a result.] With Harmony, the primary, it shows no detectable change (AMI 10th percentile, p 0.12, 95% interval for the tail \[0.033, 0.218\]); without integration it crosses the line (0th percentile, p 0.020, 95% interval for the tail \[0.000, 0.071\]), also unresolved. The comparison is narrow: 72% of the half's nuclei come from GSE138852, GSE243292, GSE284141, GSE287652 and GSE303823, identical in the half and in every subset, so only GSE263468 varies.

#strong[What "no detectable change" covers.] AMI's spread among a half's random subsets is mostly the seed noise of a single run, and AMI cannot see one population merging into another: in the female half, merging the Sst interneurons into a neighbouring cluster moves AMI by 0.4 of the subsets' standard deviations, and no single merge moves it by more than 1.7 (independent review, finding 2). kNN preservation varies little from seed to seed and is the more informative of the two measures. A verdict of no detectable change therefore means no detectable change in the overall partition or neighbourhoods; whether any single population is lost rests on the per-cluster screen below.

#strong[What the random subsets match.] They hold the number of donors per study and condition, not the number of nuclei each donor brings, nor the cell-type mix that follows, and halves often sit at the extremes of their subsets on these (independent review, finding 3). A verdict at the margin can turn on them. Age: ≥ 72 y (custom, excGSE263468) is unresolved on neighbourhood preservation (2nd percentile, p 0.030, 95% interval for the tail \[0.002, 0.070\] with Harmony; 3rd percentile, p 0.040, 95% interval for the tail \[0.006, 0.085\] without). B4 re-reads it as a matter of cell number: the half is under the 50,000 cap and runs on all its nuclei, and 96 of its 100 subsets ran on fewer; neighbourhood preservation falls with cell number, and among the 12 subsets with at least 26,000 nuclei the half sits at the 17th percentile (review). Adjusted post hoc, its kNN percentile with Harmony is the 3rd to 10th. PMI: ≥ 26.5 h (custom, excGSE263468) is unresolved on neighbourhood preservation (6th percentile, p 0.069, 95% interval for the tail \[0.022, 0.126\] with Harmony; 5th percentile, p 0.059, 95% interval for the tail \[0.016, 0.113\] without). Adjusted post hoc, its kNN percentile with Harmony is the 4th to 6th. After B4's post-hoc adjustment for nuclei, effective donors, study shares and cell-class mix, the ε4 carrier half's kNN percentile with Harmony falls from the 13th to the 3rd to 5th (custom, excGSE263468), still above the cut-off. Some flags are recorded in one or two studies only, so their halves are small subsets of those studies: APOE4 in GSE243292 and GSE327289 only (17 and 21 donors); age in GSE284141 and GSE327289 only (44 and 43 donors); PMI in GSE284141 only (8 and 8 donors). Size moves the measures far more than any flag does: AMI ranges over 0.69 to 0.84 across the halves, because they differ in which studies and how many donors they hold, while the random subsets of one half spread by about ±0.02 (half the range from their 5th to 95th percentile, median over halves). That is why every half is read against its own subsets.

#figure(image("../figures/fig4-1_clustering-calibration.png", width: 100.0%),
  caption: [
    #strong[Figure 4.1.] Each flag half against random subsets, for the three measures (the team's protocol with Harmony). One row per half that has been run, with its units (donors; libraries for chemistry, region and sort); the colour strip and diamond colour give the flag. Diamond: the half's value against the full-data reference restricted to its nuclei. Grey dots: the same measure for random subsets matched on units per study and condition (custom, excGSE263468: 100 of 100; custom, ALL: 50 of 50; fable5.1, excGSE263468: 100 of 100 per half); open dots, for halves not separable from study: subsets with the same donors per condition from any study, shown without a verdict; for ALL's chemistry, region and sort halves: 50 draws matched on library type as well, with the measures for sort within neurons. Ringed: the half falls at or below the cut-off (p ≤ 0.025) on that measure. kNN preservation is the more informative measure: AMI's spread among random subsets is mostly seed noise (review). Random subsets match donors, not nuclei: where a half runs on more nuclei than its subsets (halves under the 50,000 cap), its kNN preservation is lower for that reason alone. Blue band: the range of the same measure for 50,000 random nuclei from all donors (the ceiling at the size every half is run at). Dashed line: the median over other seeds of the full data. Every run has at most 50,000 nuclei. The spread of the random subsets is the interval against which each half is read. Objects: custom, excGSE263468, custom, ALL and fable5.1, excGSE263468. Source: B4 `headline.tsv`, `all_runs.tsv`, `ceiling.tsv`.
  ]
)
<fig-clustering-calibration>

#strong[Halves not separable from study (descriptive).] Against random subsets with the same donors per condition from any study, several of these halves keep neighbourhoods far worse. B4 found that much of this is the protocol's gene universe, not biology: the candidate genes are those measured in every study present, and GSE138852 measures the fewest. The 4 halves without it (Chemistry: 10x v3, Region: frontal, Sort: sorted and Without GSE138852) run on 16,026 to 25,685 candidate genes instead of the reference's 9,617; their variable genes overlap the reference's by 0.38 to 0.49, against 0.48 to 0.91 for their subsets, and their kNN preservation is 0.17 to 0.41, against 0.39 to 0.72. Of the halves on the reference's gene universe, Chemistry: other, Region: other, Without GSE284141 and Without GSE303823 still fall below all their subsets on kNN preservation. These halves differ from the full data in study as much as in the flag, so no verdict is given.

#strong[ALL: donor-level flags] (50 matched subsets per half). 8 of 8 donor-level halves (sex, APOE4, age and PMI) show no detectable change in the overall partition or neighbourhoods with Harmony, and 8 without integration; about 0.3 "changes" would be expected by chance. Unresolved: Sex: female with Harmony and Sex: male without integration. The lowest on neighbourhoods is the female half (6th percentile, p 0.078, 95% interval for the tail \[0.013, 0.165\]), and it has fewer effective donors than most of its subsets (8th percentile). B4's post-hoc adjustment for nuclei, donors, study shares and cell-class mix moves no donor-level half below the 4th percentile. Sex gives the same answer in both pools and in both teams' objects.

#strong[ALL: library-level flags.] Chemistry, region and sort split GSE263468's libraries, which hold different cells by design, so B4 judged them, as fixed in its methods (section 1.8) before any ALL result was read, against 50 draws of libraries matched on study, condition and library type, on the whole structure for chemistry and region and within neurons (5,000 per run) for sort; each half was also rerun with new seeds. With 50 subsets a half below every one of them has p 0.020 and a Clopper--Pearson interval of \[0.000, 0.071\], which can never lie wholly below 0.025, so such a change is labelled unresolved by the interval rule. Chemistry: 10x v3 shows no detectable change with Harmony (AMI 100th, all 5 reruns at the 100th; kNN preservation 100th, all 5 reruns at the 100th); without integration AMI 100th, kNN 100th. Chemistry: other changes by the rule with Harmony (AMI 0th, its 5 reruns at the 0th to 2nd; kNN preservation 0th, all 5 reruns at the 0th); without integration AMI 2nd, kNN 0th; unresolved with Harmony and without integration. Its complement, the 10x v3 half, does better than every subset: the deeper 10x v3 libraries shape the pooled clustering more than the rest. Within GSE263468 chemistry largely follows donor, so B4 reads this as chemistry together with depth and the donor sets run on each: a technical axis, not biology. Region: frontal shows no detectable change with Harmony (AMI 90th, its 5 reruns at the 36th to 90th; kNN preservation 6th, its 5 reruns at the 0th to 12th); without integration AMI 94th, kNN 8th; unresolved with Harmony and without integration. Region: other changes by the rule with Harmony (AMI 0th, all 5 reruns at the 0th; kNN preservation 0th, all 5 reruns at the 0th); without integration AMI 0th, kNN 0th; unresolved with Harmony and without integration. B4 reads it as biology: the region-specific neuron structure B1 found (section 3), the populations named below. Its kNN shortfall disappears after B4's post-hoc covariate adjustment (86th to 94th percentile), though that adjustment extrapolates beyond the range of the draws; its AMI shortfall does not. Sort: sorted (GSE263468 NeuN+ libraries + all of GSE327289) within neurons shows no detectable change with Harmony (AMI 18th, its 5 reruns at the 2nd to 52nd; kNN preservation 54th, its 5 reruns at the 14th to 54th); without integration AMI 70th, kNN 64th. Sort: unsorted (GSE263468 All-nuclei libraries + the five other studies) within neurons shows no detectable change with Harmony (AMI 10th, its 5 reruns at the 0th to 54th; kNN preservation 52nd, its 5 reruns at the 6th to 52nd); without integration AMI 0th, kNN 46th, where it changes by the rule; unresolved without integration. The two halves that change (Chemistry: other and Region: other) are, in B4's words, the strongest departures in the whole analysis, consistent across reruns, unlike the unresolved age \< 72 y half of excGSE263468; under the rule fixed in advance they count as changes, labelled unresolved only because 50 subsets cannot resolve a tail below 0.025. Library-type matching does not match library size: in every library-level half the nuclei available and GSE263468's share of the sampled nuclei lie at the 0th or 100th percentile of the draws, because libraries of one chemistry or region are systematically larger or smaller.

#strong[With and without integration.] Without integration, kNN preservation is higher than with Harmony in 100% of the 2,023 runs and AMI in 94%. In excGSE263468 the two versions disagree on Age: \< 72 y (holds with Harmony, changes without). In ALL they disagree on Sort: unsorted (holds with Harmony, changes without). In GSE327289 the AD and control donors share one sequencing batch and the tauopathy donors are in the other, with some controls' libraries in both. Harmony on batch removes the difference between the batches, mostly tauopathy against AD and control, but not differences within one condition. The random subsets are matched on condition, so every flag contrast inside GSE327289 is a contrast within a condition, which the version with Harmony can see. It therefore stays the primary for every half, as fixed in advance; B4's interim advice to read the version without integration for the age and APOE4 halves rested on misread batch facts (independent review, finding 5).

#strong[Which populations.] For each reference cluster in each half, B4 compared the cluster's best match in the half with its best match in the matched random subsets. With Harmony, 4 of 157 eligible pairs of a cluster and a half are flagged as lost with the flag (H7 Pvalb in the female half (best Jaccard 0.49, dissolved; matched median 0.86), H20 Sst in the female half (best Jaccard 0.39, merged; matched median 0.91), H2 L4 IT in the male half (best Jaccard 0.20, merged; matched median 0.86) and H8 Astrocyte protoplasmic in the ε4 carrier half (best Jaccard 0.26, merged; matched median 0.83)). Applying the same rule to each random subset against the others, the independent review finds about 3.9 such flags expected by chance in each version, so with Harmony no population was detectably lost. Without integration 10 pairs are flagged, against about 3.9 expected: more than chance, concentrated in a few halves (4 in Sex: female, 3 in PMI: \< 26.5 h, 2 in PMI: ≥ 26.5 h and 1 in Sex: male), and in 2 of them the half holds fewer than half as many of the cluster's nuclei as its subsets do, so the comparison is between unlike counts. The Sst merge in the female half, flagged in both versions, recurs in 1 of 6 reruns with new seeds: a seed event, not a lost population. In the fable5.1 object, 1 of 43 pairs are flagged with Harmony and 1 of 58 without. Another 61 pairs, over 23 clusters, are lost with size, not with the flag: the same clusters dissolve in subsets of the same size (most often H13 Stress-response mixed… (7 halves), H3 OPC (7 halves), H24 Oligodendrocyte… (6 halves), H25 Oligodendrocyte (5 halves), H26 Oligodendrocyte (5 halves), H4 Neuron+glia mixed (5 halves), H8 Astrocyte protoplasmic (5 halves) and H16 Pericyte/SMC (2 halves), and 15 other clusters in fewer halves). These are fragile partitions of the full data at the team's resolution, such as an oligodendrocyte continuum split several ways, not populations a flag removes. Clusters made by one or two donors (H1 Exc heat-shock, H10 L2/3 IT, H28 Oligodendrocyte heat-shock, H31 Oligo+MSN+microglia mixed, H35 Ependymal ciliated, H37 Reactive astrocyte CHI3L1+ and H38 SPP1+/APOC1+/MSR1+/CD163…) or by one study (H21 Striatal-like GABAergic (GSE303823), H33 Exc heat-shock high (GSE287652), H36 MSN-like striatal (GSE303823) and H39 Microglia+endothelial… (GSE327289)), which B1 also lists, are absent from every half that lacks their donor or study (43 and 20 pairs with Harmony): composition, not structure, and kept apart from the flags.

#figure(image("../figures/fig4-2_clustering-recovery.png", width: 100.0%),
  caption: [
    #strong[Figure 4.2.] Which full-data populations come back in which half. Rows: the reference clusters (Leiden on every nucleus of the custom team's object, with Harmony), named by the team's majority label, with their size; ●: one or two donors hold at least 90% of the cluster's nuclei (B1's rule); ◆: at least 90% come from one study. Columns: the halves that have been run, grouped by flag (colour strip; ▼: structure changes for the whole partition). Shade: the cluster's best Jaccard with any of the half's clusters, on the shared nuclei (Hennig 2007: 0.5 or less is dissolved). Orange box: lost with the flag, by B4's rule fixed in advance: best Jaccard 0.5 or less, below the 5th percentile of the same cluster across the matched random subsets, whose median is above 0.5. A screen, not a finding: with Harmony it flags about as many pairs as chance gives, and a flagged merge can be a seed event (see text). A cluster absent from a half for lack of nuclei, or because its donor or study is not there, is a matter of composition, not structure. One run per half; up to 50,000 nuclei. Source: B4 `cluster_recovery.tsv`, `reference_clusters.tsv`.
  ]
)
<fig-clustering-recovery>

#strong[ALL: which populations.] The screen's chance level was not estimated for ALL. In the donor-level halves, 6 pairs are flagged with Harmony, about the excGSE263468 count, though no chance level was estimated here (H11 L2/3 IT, H29 L2-4 IT CUX2/RORB, H31 L4 IT and H37 T cells), none a count artefact; B4 reads them as layer 2--4 IT and other clusters that split differently from run to run, so no population was detectably lost with a donor-level flag. Against library-type-matched draws, 11 pairs are flagged with Harmony: H15 L2/3 IT in Chemistry: other (best Jaccard 0.31 against a subsets' median of 0.63; 4,675 nuclei against 5,033), H18 Chandelier in Chemistry: other (best Jaccard 0.08 against a subsets' median of 0.96; 201 nuclei against 236), H29 L2-4 IT CUX2/RORB in Region: frontal (best Jaccard 0.02 against a subsets' median of 0.58; 169 nuclei against 1,090; a count artefact: the half holds far fewer of its nuclei than its subsets; B1: defined by study=GSE263468), H11 L2/3 IT in Region: other (best Jaccard 0.16 against a subsets' median of 0.69; 1,495 nuclei against 2,950), H26 L6b in Region: other (best Jaccard 0.28 against a subsets' median of 0.89; 504 nuclei against 890), H31 L4 IT in Region: other (best Jaccard 0.10 against a subsets' median of 0.70; 254 nuclei against 509; B1: defined by region=frontal), H37 T cells in Region: other (best Jaccard 0.29 against a subsets' median of 0.83; 1,559 nuclei against 1,323), H1 Astrocyte in Sort: sorted (best Jaccard 0.39 against a subsets' median of 0.83; 263 nuclei against 1,661; a count artefact: the half holds far fewer of its nuclei than its subsets), H24 L6 CT in Sort: unsorted (best Jaccard 0.47 against a subsets' median of 0.90; 593 nuclei against 758), H29 L2-4 IT CUX2/RORB in Sort: unsorted (best Jaccard 0.22 against a subsets' median of 0.69; 860 nuclei against 1,039; B1: defined by study=GSE263468) and H41 VLMC / fibroblast-like in Sort: unsorted (best Jaccard 0.04 against a subsets' median of 0.97; 30 nuclei against 25). So the populations that depend on a library-level flag are the Chandelier interneurons on chemistry (not separated from other interneurons without the 10x v3 libraries: in B4's reading, a depth effect on a small, transcriptionally close population); and on region, the frontal L4 IT cluster (H31, which B1 defines by region = frontal), lost from the 'other' half; and the L2-4 IT CUX2/RORB cluster (H29), which B1 found mostly in GSE263468's non-frontal libraries, lost from the frontal half, which holds overall. Both are region-specific populations.

#strong[The ceiling.] The clustering is not exactly reproducible even on the same data. Rerun on every nucleus of the excGSE263468 object with 5 other seeds, the reference agrees with itself at a median AMI of 0.886 (range 0.869 to 0.904) with Harmony, and 3--6 of its 40 clusters dissolve between seeds (those that do in at least one seed: H3 OPC, H5 L2/3 IT, H6 L2/3 IT, H8 Astrocyte protoplasmic, H13 Stress-response mixed…, H24 Oligodendrocyte…, H26 Oligodendrocyte, H28 Oligodendrocyte heat-shock, H31 Oligo+MSN+microglia mixed and H35 Ependymal ciliated). Without integration the embedding is the same for every seed and only the neighbour search and Leiden vary: median AMI 0.961 (range 0.951 to 0.968). On 50,000 random nuclei from all donors the median AMI is 0.853 (range 0.840 to 0.870) over 20 seeds. That baseline keeps every donor, so it is a reference for size, not the comparison for a half. For ALL the extra full-data seeds were not run, so its ceiling is the cell-subsample baseline only: a median AMI of 0.851 (range 0.830 to 0.862) over 20 seeds, with 14 of its 43 reference clusters dissolving at 50,000 nuclei even with every donor present.

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (10%, 10%, 13.33%, 3.33%, 7.78%, 12.22%, 12.22%, 12.22%, 12.22%, 6.67%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Object], [Arm], [Comparison with the reference (seed 0)], [Runs], [Clusters], [AMI], [ARI], [kNN preservation], [Mean best Jaccard], [Dissolved clusters],),
    table.hline(),
    [custom, excGSE263468], [Harmony (team's protocol)], [the team's own clustering], [1], [40 in the reference], [0.891], [--], [--], [--], [--],
    [custom, excGSE263468], [Harmony (team's protocol)], [full data, other seeds], [5], [40 (39 to 41)], [0.886 (0.869 to 0.904)], [0.726 (0.678 to 0.789)], [0.940 (0.938 to 0.944)], [0.837 (0.825 to 0.849)], [4 (3 to 6)],
    [custom, excGSE263468], [Harmony (team's protocol)], [all donors, 50,000 nuclei], [20], [31 (30 to 33)], [0.853 (0.840 to 0.870)], [0.687 (0.605 to 0.749)], [0.722 (0.712 to 0.733)], [0.707 (0.669 to 0.742)], [8 (6 to 12)],
    [custom, excGSE263468], [no integration], [the team's own clustering], [1], [45 in the reference], [0.776], [--], [--], [--], [--],
    [custom, excGSE263468], [no integration], [full data, other seeds], [5], [46 (46 to 48)], [0.961 (0.951 to 0.968)], [0.934 (0.898 to 0.958)], [1.000], [0.941 (0.898 to 0.959)], [0 (0 to 3)],
    [custom, excGSE263468], [no integration], [all donors, 50,000 nuclei], [20], [36 (34 to 38)], [0.892 (0.884 to 0.900)], [0.800 (0.762 to 0.835)], [0.777 (0.762 to 0.789)], [0.721 (0.670 to 0.761)], [10 (8 to 14)],
    [custom, ALL], [Harmony (team's protocol)], [the team's own clustering], [1], [43 in the reference], [0.906], [--], [--], [--], [--],
    [custom, ALL], [Harmony (team's protocol)], [all donors, 50,000 nuclei], [20], [30 (28 to 32)], [0.851 (0.830 to 0.862)], [0.696 (0.639 to 0.743)], [0.666 (0.651 to 0.686)], [0.621 (0.582 to 0.659)], [14 (11 to 16)],
    [custom, ALL], [no integration], [the team's own clustering], [1], [62 in the reference], [0.737], [--], [--], [--], [--],
    [custom, ALL], [no integration], [all donors, 50,000 nuclei], [20], [39 (36 to 42)], [0.881 (0.865 to 0.891)], [0.717 (0.666 to 0.762)], [0.762 (0.755 to 0.780)], [0.580 (0.537 to 0.617)], [24 (20 to 28)],
    [fable5.1, excGSE263468], [Harmony (team's protocol)], [the team's own clustering], [1], [37 in the reference], [0.861], [--], [--], [--], [--],
    [fable5.1, excGSE263468], [Harmony (team's protocol)], [full data, other seeds], [2], [33 (32 to 34)], [0.870 (0.864 to 0.877)], [0.663 (0.643 to 0.683)], [0.944 (0.939 to 0.948)], [0.778 (0.761 to 0.794)], [7],
    [fable5.1, excGSE263468], [Harmony (team's protocol)], [all donors, 50,000 nuclei], [10], [27 (25 to 29)], [0.842 (0.836 to 0.852)], [0.629 (0.613 to 0.666)], [0.365 (0.357 to 0.375)], [0.692 (0.644 to 0.747)], [9 (7 to 11)],
    [fable5.1, excGSE263468], [no integration], [the team's own clustering], [1], [47 in the reference], [0.716], [--], [--], [--], [--],
    [fable5.1, excGSE263468], [no integration], [full data, other seeds], [2], [46 (46 to 47)], [0.919 (0.916 to 0.922)], [0.794 (0.784 to 0.805)], [1.000], [0.786 (0.768 to 0.803)], [9],
    [fable5.1, excGSE263468], [no integration], [all donors, 50,000 nuclei], [10], [36 (35 to 38)], [0.866 (0.846 to 0.876)], [0.708 (0.678 to 0.757)], [0.513 (0.506 to 0.527)], [0.659 (0.613 to 0.682)], [14 (12 to 19)],
  )]
  , caption: [#strong[Table 4.2.] Clustering: how much the full-data clustering varies with itself (the ceiling for every half).]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Median (range) over runs. Full data, other seeds: the protocol rerun on every nucleus with another seed, compared with seed 0 (neighbourhood preservation on a fixed random sample of 50,000 nuclei). All donors, 50,000 nuclei: the protocol on 50,000 random nuclei from all donors, compared with seed 0 on those nuclei; the ceiling at the size every half is run at. The team's own clustering: the AMI between B4's reference and the clustering the team deposited, a check that the protocol was reproduced. Dissolved: reference clusters (at least 30 nuclei in the run) whose best Jaccard is 0.5 or less. Table file: `analyses/report/tables/tab4-2_clustering-ceiling.tsv`.

]
]
]
#figure(image("../figures/fig4-3_clustering-umap.png", width: 100.0%),
  caption: [
    #strong[Figure 4.3.] The full data and each half of the custom team's excGSE263468 object that has been tested (and, in ALL, any half whose structure changes), each half in its own UMAP (computed on the half's own Harmony embedding), every nucleus coloured and numbered by its full-data reference cluster (numbers as in the recovery figure, H prefix dropped; colours repeat, numbers do not). About 30,000 random nuclei per panel. A picture only: UMAP distorts distances and neighbourhoods, and no conclusion is drawn from it; the measures decide. Source: B4's UMAP coordinates on NEMO (`work/<object>/reference/seed0/umap_H.npy` and each half's `results/half__*_umap.npz`), subsampled into `analyses/report/inputs/b4_layouts/`.
  ]
)
<fig-clustering-umap>

#strong[Caveats specific to this analysis.]

- The labels that name the clusters are the teams' own, not made blind; they play no part in any measure. Every object is after its team's quality control.
- Each half is run once. AMI's spread among the random subsets is mostly seed noise, so a verdict at the margin can flip with the seed or with the number of subsets that have run; the independent review recommends several runs per half.
- No detectable change in the overall partition or neighbourhoods does not show that every single population is preserved: AMI cannot see one population merging, and the per-cluster screen is a screen.
- The random subsets match donors per study and condition, not nuclei per donor or the cell-type mix; the nuclei-matched subsets the independent review recommends have not been run, and the adjusted percentiles in the headline table are post hoc and rough.
- Chemistry, region and sort take whole studies in excGSE263468 and cannot be separated from study there. In ALL they divide only GSE263468's libraries and are judged against library-type-matched draws; that matching does not match library size.
- ALL: 50 subsets per half, so a tail probability below 0.025 can never be shown (the two library-level changes are unresolved for that reason); no extra full-data seeds; the per-cluster screen's chance level not estimated.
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
#strong[Independent review of B2] (`analyses/review/B2_de_review.md`). First review: sound with corrections, and three of them are major. #strong[B2 version 2: sound (follow-up)], with no verdict changes. The follow-up's corrections, carried here: the SAM-style FDR is capped at 1 and given with its null median beside the mean; chance calls for study rows come from each row's own null; the 'matters' call on OPC without GSE138852 is marked as chance level; the perivascular macrophages' genes are a borderline signal, not findings.

]
#strong[How B2 decides (version 2).] B2's rule was rewritten after the independent review, so after version 1's results were known (`methods.md` §6b). For a two-level flag, 'matters' needs both (a) the two halves, which share no donor, agreeing with each other less than halves relabelled within study and condition, and (b) a flag-by-AD interaction, fitted within studies, beyond its relabelling null. How well each half reproduces the full data is now description only: it mostly measures how much of the data the half holds. A study left out is decided on its study-by-AD interaction alone, against random pseudo-studies of its size drawn from the other studies; that null was added after B2's first results, so its P values are post hoc, and where it cannot be drawn the row is not assessable. Because limma's nominal interaction FDR is optimistic here, every interaction count carries its null's mean, median and 95th percentile, and the number of 'matters' calls expected by chance is given for each pool. A SAM-style false-discovery estimate (null mean ÷ observed, capped at 1, with the null median's version beside it) is shown as a warning only; it enters no verdict.

#strong[The finding being tested.] For each cell type, the genes that differ between AD and control donors in the pooled data: donor pseudobulk of the custom team's labels, limma-voom with study as a covariate, AD against control, GSE327289 restricted to its shared sequencing batch. In excGSE263468, 11 cell types could be tested (15--39 AD and 7--19 control donors per cell type); genes at FDR \< 0.05: Glutamatergic 1,009; GABAergic 30; Astrocyte 566; Oligodendrocyte 121; OPC 23; Microglia 194; PVM (GSE327289) 6; Endothelial 201; Pericyte 11; Fibroblast 0; T cell (+NK) 21. In ALL, 11 cell types could be tested (14--48 AD and 5--30 control donors per cell type); genes at FDR \< 0.05: Glutamatergic 4,587; GABAergic 1,374; Astrocyte 1,064; Oligodendrocyte 1,064; OPC 104; Microglia 170; Endothelial 156; Pericyte 29; Fibroblast 3; T cell (+NK) 2; Smooth muscle 3. GSE327289's microglia-class nuclei are perivascular macrophages (its authors label no microglia), so B2 now takes GSE327289 out of the microglia class: microglia rest on four studies in excGSE263468 (194 genes) and five studies in ALL (170 genes), and GSE327289's perivascular macrophages, analysed apart (16 AD and 7 control donors), have 6 genes (1 higher and 5 lower in AD). That is a small, borderline signal found by limma only: all 6 sit at FDR 0.047--0.049, edgeR finds none, none survives adjusting for the residual microglia in the class (review follow-up); only LYVE1, higher in AD, holds under the authors' own label and after that adjustment. It is not read as a finding. Several findings rest mostly on one study (largest study's share of the class's counts): in excGSE263468, endothelial cells GSE327289 74%, pericytes GSE327289 62%, fibroblasts GSE327289 78%, T cells GSE327289 98%; in ALL, glutamatergic neurons GSE263468 63%, GABAergic neurons GSE263468 54%, endothelial cells GSE327289 70%, pericytes GSE327289 54%, fibroblasts GSE327289 100%, T cells GSE327289 98%, smooth muscle cells GSE327289 100%.

Figure 6.1 shows them by direction.

#figure(image("../figures/fig6-1_de-full.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.1.] The finding being tested: genes differentially expressed between AD and control donors in each cell type, full data (limma-voom on donor pseudobulk, TMM, robust empirical Bayes, \~ study + condition, over the studies holding both conditions in that cell type; GSE327289 restricted to its shared sequencing batch). Microglia exclude GSE327289, whose microglia-class nuclei are perivascular macrophages, analysed apart (one study). Bars: genes at Benjamini-Hochberg FDR \< 0.05, higher (right) and lower (left) in AD; label: total, with AD/control donors, and the largest study where it holds at least half of the class's counts. Counts, no interval. Not tested: fewer than 3 AD or 3 control donors with 10 nuclei. Source: B2 `full_de_<pool>.tsv` (custom team's pooled objects and labels).
  ]
)
<fig-de-full>

#strong[Does it hold in each half?] No two-level flag matters anywhere. Sex, APOE ε4, age, PMI and sort do not detectably change the AD findings where they can be tested. Among studies left out, B2's rule gives one 'matters' call per pool (OPC without GSE138852‡ in both pools), at chance level. If no flag mattered, each row's own null predicts about 0.2 two-level and 0.9 study 'matters' calls in excGSE263468 (observed 0 and 1); 0.5 two-level and 1.2 study 'matters' calls in ALL (observed 0 and 1) (for study rows, 0.05 per decided row would give at most 1.50 and 1.75). The two pools share donors (ALL holds every excGSE263468 donor), so one call per pool is one observation made twice (review follow-up). ‡ B2's note on this call: chance level; carried by one control library: leaving out AD1\_AD2 or Ct1\_Ct2 removes every gene, and CNDP2 and ZMIZ2 have almost no counts in Ct1\_Ct2 (review follow-up, r5\_opc.R); not a finding. Overall in excGSE263468: 43 tests show no detectable effect, 17 are not separable and 49 not assessable, of 110. Overall in ALL: 63 tests show no detectable effect, 15 are not separable and 42 not assessable, of 121.

#strong[excGSE263468.] Sex: no detectable effect (all 11 classes). Age: no detectable effect (3 classes); not assessable (8 classes; \< 3 donors of a condition in a half); it varies within a study only in GSE327289. APOE4: not assessable (all 11 classes; \< 3 donors of a condition in a half). PMI: not assessable (all 10 classes; \< 3 donors of a condition in a half). Chemistry, region and sort cannot be tested here: each is constant within every study holding both conditions, so they are not separable from study wherever they are assessable (17 flag-and-class pairs, and not assessable in the other 13); the leave-one-study-out rows stand in for them. Studies left out: 30 study-and-class pairs decided against the pseudo-study null; leaving out GSE138852 gives 5 genes for OPCs, against a post hoc pseudo-study null with mean 2.85, 95th percentile 0.05, at least one gene in 5% of draws (P 0.040; SAM FDR 0.57, by the null median 0; other studies left out 0, 0, 0): 'matters' by the rule (‡), but one such call against about 0.9 expected by chance over the 30 decided study rows, so chance level, as B2 reports it. With interaction genes but within the null: leaving out GSE243292 gives 1 gene for glutamatergic neurons, against a post hoc pseudo-study null with mean 0.17, 95th percentile 1, at least one gene in 12% of draws (P 0.13; SAM FDR 0.17, by the null median 0; other studies left out 0, 1). No pseudo-study null can be drawn, so not assessable: GSE303823 for glutamatergic neurons (30%); GSE284141 for glutamatergic neurons (42%) and GABAergic neurons (42%); GSE327289 for endothelial cells (74%), pericytes (62%) and fibroblasts (78%) (the study's share of the class's counts in brackets). Fewer than three donors of a condition are left without GSE327289 for T cells. One criterion alone (verdict 'no detectable effect'): the halves agree less than relabelled halves, with no interaction, in Sex for GABAergic (r\_AB 0.80, relabelled 5th pct 0.82, P 0.040); Sex for OPC (r\_AB 0.74, relabelled 5th pct 0.84, P 0.020); and an interaction beyond its null, with halves that agree, in Age for Astrocyte (3 genes; relabelling null mean 0.69, median 0, 95th pct 2, ≥ 1 gene in 18% of draws, P 0.040; SAM FDR 0.23, by the null median 0).

#strong[ALL.] Sex: no detectable effect (9 classes); not assessable (2 classes; \< 3 donors of a condition in a half). Age: no detectable effect (7 classes); not assessable (4 classes; \< 3 donors of a condition in a half); it varies within a study only in GSE263468 and GSE327289. APOE4: no detectable effect (3 classes); not assessable (8 classes; \< 3 donors of a condition in a half). PMI: no detectable effect (6 classes); not assessable (5 classes; \< 3 donors of a condition in a half); it varies within a study only in GSE263468 and GSE284141. Sort, by B2's paired test within GSE263468 donors: no detectable effect (4 classes); not separable (3 classes; constant within studies); not assessable (4 classes; \< 3 donors of a condition in a half, or with both levels); its halves are balanced in chemistry (Drop-seq share differs by at most 0.12 between them). Chemistry is not separable: a technical confound. Inside GSE263468 donors, the 'other' units are Drop-seq in every AD donor and mostly 10x v2 in the controls (the 'other' unit holds 100 percentage points more Drop-seq material than the 10x v3 unit in AD donors, 44--48 in controls); only 5 AD and 3 control donors enter, and the depth ratio of the paired units runs 0.3 to 329. Its interaction genes (518 in glutamatergic neurons, SAM FDR 0.03 and 174 in GABAergic neurons, SAM FDR 0.07) are a chemistry difference: they correlate 0.90 to 0.92 with an independent 10x v2 against Drop-seq contrast (review), not a change of the AD effect. Region is not separable either: in the paired controls the frontal units hold 28--44 percentage points less Drop-seq material than the other-region units, against 0--2 in AD donors, so region × AD is confounded with chemistry (six classes; B2's check after the review). Studies left out: 35 study-and-class pairs decided against the pseudo-study null; leaving out GSE138852 gives 2 genes for OPCs, against a post hoc pseudo-study null with mean 0.10, 95th percentile 0, at least one gene in 4% of draws (P 0.030; SAM FDR 0.05, by the null median 0; other studies left out 0, 0, 0, 0): 'matters' by the rule (‡), but one such call against about 1.2 expected by chance over the 35 decided study rows, so chance level, as B2 reports it. Here too it rests on single libraries: 3 of the 6 single-library drops give no gene (review follow-up). With interaction genes but within the null: leaving out GSE138852 gives 1 gene for pericytes, against a post hoc pseudo-study null with mean 0.39, 95th percentile 3, at least one gene in 17% of draws (P 0.18; SAM FDR 0.39, by the null median 0; other studies left out 0, 0, 0, 0). No pseudo-study null can be drawn, so not assessable: GSE263468 for glutamatergic neurons (63%), GABAergic neurons (54%), astrocytes (24%), oligodendrocytes (19%) and OPCs (21%); GSE327289 for endothelial cells (70%) and T cells (98%) (the study's share of the class's counts in brackets). Fewer than three donors of a condition are left without GSE327289 for fibroblasts and smooth muscle cells. One criterion alone (verdict 'no detectable effect'): the halves agree less than relabelled halves, with no interaction, in Sort for Astrocyte (r\_AB 0.70, relabelled 5th pct 0.74, P 0.030).

#strong[What changed from version 1] (B2 `report.md` §4). Version 1's 'matters' verdicts on studies are gone: microglia without GSE327289 compared perivascular macrophages with microglia (for 10 of its 11 genes the effect reversed sign; review finding 1), and GSE327289 is now out of the microglia class; GABAergic neurons without GSE263468 are not assessable (no pseudo-study null can be drawn). Chemistry in ALL, whose 518 and 174 interaction genes version 1 recorded as one criterion only or pending, is a technical confound, and region in ALL joins it. Endothelial cells, pericytes and fibroblasts without GSE327289, which version 1 read as lost precision, are not assessable: their AD findings are mostly GSE327289's, and lost precision cannot be told apart from a different effect. OPC without GSE138852 moves from 'interaction only' to 'matters' under the new study rule, at chance level. Nothing changed in the sex, APOE ε4, age, PMI or sort conclusions.

#strong[What restricting GSE327289 to one batch changed.] All of GSE327289's AD donors were sequenced in one batch and some of its controls in both, so B2 keeps only the shared batch (no donor lost); the review finds this sound. Against the unrestricted fits (`batch_restriction_effect.tsv`), in excGSE263468 the genes at FDR \< 0.05 changed in five classes (Microglia 398 → 297, Endothelial 624 → 201, Pericyte 53 → 11, Fibroblast 6 → 0 and T cell (+NK) 9 → 21; microglia here still include GSE327289) and in none of the other five; the log fold changes of the classes that changed correlate 0.99 or more. In ALL: Astrocyte 1,016 → 1,064, Microglia 305 → 341, Endothelial 521 → 156, Pericyte 77 → 29, Fibroblast 4 → 3, T cell (+NK) 1 → 2 and Smooth muscle 7 → 3.

The verdicts were recomputed for this report from B2's numbers with B2's version 2 rule and agree in every row.

Figure 6.2 shows every verdict; the rows behind it, with donors, the criteria met and each interaction's null, are in Table 6.1.

#figure(image("../figures/fig6-2_de-verdicts.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.2.] Differential expression verdicts under B2's version 2 rule. One row per flag (and per study left out), one column per cell type, one panel per pool. Two-level flags: 'matters' needs (a) the two halves agreeing less with each other than relabelled halves and (b) an interaction beyond its relabelling null; 'one criterion only' (a: halves disagree only; b: interaction only) leaves 'no detectable effect'. A study left out is decided on its interaction against random pseudo-studies, a post hoc null; ∅: none can be drawn (the study holds more donors than are left outside it), so not assessable. Not separable: constant within studies, or T, a technical confound inside GSE263468 donors (ALL chemistry and region). Not assessable: fewer than 3 AD or 3 control donors in a half. Not applicable: the study holds no AD and control donors of that cell type. 'Matters' calls against those expected by chance if no flag mattered: excGSE263468 0 two-level against 0.2, 1 study against 0.9; ALL 0 two-level against 0.5, 1 study against 1.2 (the pools share donors). ‡: B2's note on OPC without GSE138852: chance level; carried by one control library: leaving out AD1\_AD2 or Ct1\_Ct2 removes every gene, and CNDP2 and ZMIZ2 have almost no counts in Ct1\_Ct2 (review follow-up, r5\_opc.R); not a finding. Microglia exclude GSE327289; its perivascular macrophages are their own column (excGSE263468 only). Donors per half are in the headline table of this section; no interval: verdicts. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Source: B2 `verdicts_<pool>.tsv` (custom team's pooled objects and labels).
  ]
)
<fig-de-verdicts>

#page(flipped: true)[
#[
#show table: set text(6.2pt)

#figure(
  align(center)[#table(
    columns: (6.59%, 11.98%, 14.37%, 21.56%, 19.16%, 26.35%),
    align: (auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag (half 1; half 2)], [AD/control donors per half (range over classes)], [Verdict by cell type], [\(a) Halves agree less than relabelled halves], [\(b) Interaction beyond its null],),
    table.hline(),
    [excGSE263468], [Sex (female; male)], [female 9--19/3--8; male 6--20/3--11], [no detectable effect (all 11 classes)], [GABAergic (r\_AB 0.80, relabelled 5th pct 0.82, P 0.040); OPC (r\_AB 0.74, relabelled 5th pct 0.84, P 0.020)], [--],
    [excGSE263468], [Chemistry (10x v3; other)], [10x v3 15--31/7--14; other 0--11/0--5], [not separable (6 classes; constant within studies); not assessable (4 classes; \< 3 donors of a condition in a half)], [--], [--],
    [excGSE263468], [Region (frontal; other)], [frontal 0--24/0--10; other 0--16/0--9], [not separable (7 classes; constant within studies); not assessable (3 classes; \< 3 donors of a condition in a half)], [--], [--],
    [excGSE263468], [Sort (sorted; unsorted)], [sorted 0--16/0--7; unsorted 0--27/0--13], [not separable (4 classes; constant within studies); not assessable (6 classes; \< 3 donors of a condition in a half)], [--], [--],
    [excGSE263468], [APOE4 (ε4 carrier; no ε4)], [ε4 carrier 6--13/0; no ε4 2--11/2--9], [not assessable (all 11 classes; \< 3 donors of a condition in a half)], [--], [--],
    [excGSE263468], [Age (≥ median; \< median)], [≥ median 0--14/0--6; \< median 2--14/1--5], [no detectable effect (3 classes); not assessable (8 classes; \< 3 donors of a condition in a half)], [--], [Astrocyte (3 genes; relabelling null mean 0.69, median 0, 95th pct 2, ≥ 1 gene in 18% of draws, P 0.040; SAM FDR 0.23, by the null median 0)],
    [excGSE263468], [PMI (≥ median; \< median)], [≥ median 0--7/0--1; \< median 0--5/0--3], [not assessable (all 10 classes; \< 3 donors of a condition in a half)], [--], [--],
    [excGSE263468], [Study left out: GSE243292], [without it 16--31/8--17], [no detectable effect (all 9 classes)], [not used for a study], [--],
    [excGSE263468], [Study left out: GSE303823], [without it 20--36/6--15], [no detectable effect (7 classes); not assessable (1 class; no pseudo-study null)], [not used for a study], [--],
    [excGSE263468], [Study left out: GSE284141], [without it 12--27/6--15], [no detectable effect (7 classes); not assessable (2 classes; no pseudo-study null)], [not used for a study], [--],
    [excGSE263468], [Study left out: GSE327289], [without it 0--27/0--13], [no detectable effect (1 class); not assessable (4 classes; no pseudo-study null / \< 3 donors without the study)], [not used for a study], [--],
    [excGSE263468], [Study left out: GSE138852], [without it 24--32/8--16], [matters‡ for OPC (chance level, carried by one control library); no detectable effect (5 classes)], [not used for a study], [OPC (5 genes; post hoc pseudo-study null mean 2.85, median 0, 95th pct 0.05, ≥ 1 gene in 5% of draws, P 0.040; SAM FDR 0.57, by the null median 0; other studies GSE243292:0, GSE284141:0, GSE303823:0)],
    [ALL], [Sex (female; male)], [female 8--26/2--10; male 6--22/2--20], [no detectable effect (9 classes); not assessable (2 classes; \< 3 donors of a condition in a half)], [--], [--],
    [ALL], [Chemistry (10x v3; other), paired test], [10x v3 14--31/5--16; other 0--25/0--17; with both levels 4--5/1--3], [not separable (3 classes; technical confound: Drop-seq against 10x v2 / constant within studies); not assessable (8 classes; \< 3 donors of a condition in a half, or with both levels)], [--], [--],
    [ALL], [Region (frontal; other), paired test], [frontal 0--39/0--26; other 14--21/5--10; with both levels 7--11/4--6], [not separable (9 classes; technical confound: Drop-seq share differs in the controls / constant within studies); not assessable (2 classes; \< 3 donors of a condition in a half)], [--], [--],
    [ALL], [Sort (sorted; unsorted), paired test], [sorted 1--18/1--17; unsorted 0--44/0--25; with both levels 1--17/1--13], [no detectable effect (4 classes); not separable (3 classes; constant within studies); not assessable (4 classes; \< 3 donors of a condition in a half, or with both levels)], [Astrocyte (r\_AB 0.70, relabelled 5th pct 0.74, P 0.030)], [--],
    [ALL], [APOE4 (ε4 carrier; no ε4)], [ε4 carrier 6--17/0--3; no ε4 7--12/5--15], [no detectable effect (3 classes); not assessable (8 classes; \< 3 donors of a condition in a half)], [--], [--],
    [ALL], [Age (≥ median; \< median)], [≥ median 11--17/2--6; \< median 3--16/0--16], [no detectable effect (7 classes); not assessable (4 classes; \< 3 donors of a condition in a half)], [--], [--],
    [ALL], [PMI (≥ median; \< median)], [≥ median 0--15/0--12; \< median 0--15/0--9], [no detectable effect (6 classes); not assessable (5 classes; \< 3 donors of a condition in a half)], [--], [--],
    [ALL], [Study left out: GSE263468], [without it 26--31/12--14], [no detectable effect (1 class); not assessable (5 classes; no pseudo-study null)], [not used for a study], [--],
    [ALL], [Study left out: GSE243292], [without it 31--40/14--28], [no detectable effect (all 8 classes)], [not used for a study], [--],
    [ALL], [Study left out: GSE303823], [without it 36--44/13--26], [no detectable effect (all 8 classes)], [not used for a study], [--],
    [ALL], [Study left out: GSE284141], [without it 15--36/7--26], [no detectable effect (all 9 classes)], [not used for a study], [--],
    [ALL], [Study left out: GSE327289], [without it 0--44/0--27], [no detectable effect (2 classes); not assessable (4 classes; no pseudo-study null / \< 3 donors without the study)], [not used for a study], [--],
    [ALL], [Study left out: GSE138852], [without it 39--45/17--27], [matters‡ for OPC (chance level, carried by one control library); no detectable effect (6 classes)], [not used for a study], [OPC (2 genes; post hoc pseudo-study null mean 0.10, median 0, 95th pct 0, ≥ 1 gene in 4% of draws, P 0.030; SAM FDR 0.05, by the null median 0; other studies GSE243292:0, GSE263468:0, GSE284141:0, GSE303823:0)],
  )]
  , caption: [#strong[Table 6.1.] Differential expression: verdict for each flag and pool, over the cell types, with the cell types meeting either criterion of B2's version 2 rule.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Verdict rule (B2 version 2, `methods.md` §6b, written after the independent review and so after version 1's results were known). Matters, for a two-level flag: (a) the two halves, which share no donor, agree less with each other than halves relabelled within study and condition (correlation r\_AB of their AD log fold changes over the full data's reference genes; P \< 0.05 over 100 relabellings), and (b) the flag-by-AD interaction, fitted within studies, has more genes at FDR \< 0.05 than relabelled data (with at least one) or a larger π1 over the reference genes (P \< 0.05). For a study left out: its study-by-AD interaction against random pseudo-studies of its numbers of AD and control donors drawn from the other studies (P \< 0.05, at least one gene); that null was added after B2's first results, so its P values are post hoc, and where it cannot be drawn (the study holds more donors than are left outside it) the row is not assessable. Not assessable: fewer than 3 AD or 3 control donors in a half (ALL's library flags: also among donors with both levels). Not separable: the interaction cannot be estimated within studies, or (ALL chemistry and region) a technical confound inside GSE263468 donors. Interaction counts carry their null's mean, median and 95th percentile, because limma's nominal interaction FDR is optimistic here, and a SAM-style FDR (null mean ÷ observed, capped at 1, with the null median's version beside it): a warning, used in no verdict, biased low and swayed by single draws (review follow-up). How well each half reproduces the full data is description only (appendix), as it mostly measures how much of the data the half holds. P values from 100 draws (smallest 0.0099); no correction across verdicts. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class; GSE327289 restricted to its shared sequencing batch; microglia without GSE327289, whose microglia-class nuclei are perivascular macrophages (analysed apart). Custom team's labels. Expected false 'matters' verdicts if no flag mattered: excGSE263468 0.2 two-level and 0.9 study (observed 0 and 1); ALL 0.5 two-level and 1.2 study (observed 0 and 1) (the pools share donors). ‡: B2's note: chance level; carried by one control library: leaving out AD1\_AD2 or Ct1\_Ct2 removes every gene, and CNDP2 and ZMIZ2 have almost no counts in Ct1\_Ct2 (review follow-up, r5\_opc.R); not a finding. Each entry under (a) and (b) is a cell type meeting that criterion, whatever the verdict. The table file holds every class and flag. Table file: `analyses/report/tables/tab6-1_de-headline.tsv`.

]
]
]
Criterion (a), the agreement of each flag's two halves with each other, is in Figure 6.3.

#figure(image("../figures/fig6-3_de-replication.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.3.] Criterion (a) of B2's version 2 rule: do a flag's two halves agree with each other as well as halves relabelled within study and condition do? One panel per cell type, one row per flag that could be tested there (assessable and separable; excGSE263468 6--20 AD and 3--11 control donors per half; ALL 8--44 AD and 3--25 control donors per half); circles excGSE263468, squares ALL; colour: the flag. Point: r\_AB, the correlation of the two halves' AD-against-control log fold changes over the full data's reference genes (genes at FDR \< 0.05, or the 100 smallest P values where fewer than 20 reach it); the halves share no donor. Grey bar: from the 5th percentile of r\_AB over 100 within-study relabellings (tick) upwards. Filled: agreement below the relabelled halves, P \< 0.05; it decides nothing alone. This replaces version 1's comparison of each half with the full data, which mostly measured how much of the data a half holds (independent review); that comparison is kept as description in the appendix. ALL's library flags: halves within GSE263468 donors. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Source: B2 `verdicts_<pool>.tsv` (custom team's pooled objects and labels).
  ]
)
<fig-de-replication>

Criterion (b), the interaction against its null, is in Figure 6.4.

#figure(image("../figures/fig6-4_de-interaction.svg", width: 100.0%),
  caption: [
    #strong[Figure 6.4.] Criterion (b): does the AD effect differ between the two halves of a flag, or between a study and the rest? One row per flag and cell type that could be tested (assessable and separable; excGSE263468 6--20 AD and 3--11 control donors per half; ALL 8--44 AD and 3--25 control donors per half), then the decided study rows with at least one interaction gene (60 other decided study rows, all with none, not shown); circles excGSE263468, squares ALL. Flags: limma-voom on donor pseudobulk, \~ 0 + study + study:AD + flag + flag:AD, so the flag-by-AD term is estimated within studies; the null relabels the flag within study and condition. Sort in ALL: a paired test on within-donor differences between the two levels (GSE263468 donors with both); the null permutes the AD labels. Study against the rest: \~ study + AD + (study = s):AD, against 100 random pseudo-studies of the study's size drawn from the other studies, a null added after B2's first results (post hoc). Left: genes with the interaction at FDR \< 0.05 (symmetric log axis), with the null's median (diamond) and 0 to its 95th percentile (bar); the null's mean, swayed by single draws, is in the tables. Limma's nominal interaction FDR is optimistic here, so a count means something only against its null. Right: π1 = 1 − π0 (Storey, λ = 0.5) of the interaction P values over the full data's reference genes (no null for study rows). Filled: beyond the null, one-sided P \< 0.05 (left: with at least one gene). Chemistry and region in ALL are not separable and not shown. Source: B2 `verdicts_<pool>.tsv`, `interactions_<pool>.tsv` (custom team's pooled objects and labels).
  ]
)
<fig-de-interaction>

#strong[Caveats specific to this analysis.]

- The labels are the custom team's, made by a pipeline that saw study, sort and diagnosis; nothing here is blind. Only one team's labels were used.
- Power: 'does not matter detectably' means no large modification detectable with 3--15 donors per cell (B2), not no effect.
- P values come from 100 draws or permutations (smallest 0.0099) and are not corrected across verdicts; the chance levels above are the check on that.
- The pseudo-study null that decides study rows was added after the first results.
- The vascular and T-cell findings are mostly GSE327289's, a single sorted study, and the neuronal findings in ALL mostly GSE263468's; leaving out those studies cannot be assessed by this method.
- A flag that is not separable or not assessable is untested, not robust; in excGSE263468, besides leaving out studies, only sex and age can be tested.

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
= 8. Synthesis
<synthesis>
With every analysis final and every one reviewed (B4's ALL pool after its review), the flag-by-finding matrix (Figure 0.1, Table 0.1) reads as follows.

- #strong[No metadata flag robustly changes an AD finding.] No cell of the flag-by-finding matrix for the four sensitivity analyses (cell populations, composition, differential expression, published claims) is 'matters' without a qualification. The two 'matters †' cells are B4's library halves in ALL, which concern the cell populations, not AD against control: region changes the cluster structure because some neuron populations are region-specific (a frontal L4 IT cluster and a non-frontal L2--4 IT CUX2/RORB cluster are lost from the half without their region), which is expected biology and matches B1, where region structures the embedding in ALL; chemistry changes it through technology, in the half of Drop-seq and 10x v2 libraries without the deeper 10x v3 ones. Both lie below every one of their 50 library-type-matched random subsets on both AMI and kNN preservation, and are labelled unresolved because 50 subsets cannot show a tail probability below the rule's threshold. In two cells (B2's study leave-outs, excGSE263468 and ALL) the single 'matters' call among many tests is at the rate chance gives (marked †). Each analysis could detect only large effects, so this means that no flag changes an AD finding by much, not that none changes it at all.

- #strong[Which metadata matters.] For the embedding, donor and library dominate, and region and chemistry structure nuclei of the same donor inside GSE263468. Whether disease, sex, APOE, age or PMI structure it depends on the test and on how the library design is held: sex explains no variance in any object but is a local neighbourhood signal in one; AD explains variance beyond the null in one object only, where it cannot be separated from age, and shows in neighbourhoods only with custom's lighter integration (section 3). For the cell populations, no donor-level flag changes the cluster structure; in ALL, region does through region-specific neurons and chemistry through technology (section 4). For composition, no flag robustly modifies the finding, at a power that sees only large modifications (section 5). For differential expression, no flag detectably changes the AD genes where it can be tested (section 6). For the published claims, the question cannot be answered (section 7).

- #strong[What is robust.] The lower GABAergic share in AD holds with every team's labels, in both pools and under every model B3 tried except study treated as random. The higher microglial share has the same direction everywhere but is weaker. No metadata-defined cluster carries AD, sex, APOE or age, though by chance few would be expected to.

- #strong[Where the teams' pipelines disagree.] Integration strength decides how much donor and disease structure remains in an embedding (section 3); labels change composition effect sizes in the smaller pool and GSE327289's microglia/astrocyte effect, but not the direction of the finding (section 5).

- #strong[Candidates, not findings.] The Lamp5 share of inhibitory neurons (B1, post hoc): not supported as a gain, relative sparing at most, and label-dependent (B3's re-estimate); the GFAP-high astrocyte shift (B1, B3 addendum), weak and unreplicated; the PMI-by-condition interaction for microglia (B3); GSE327289's opposite microglia/astrocyte effect (one study).

- #strong[The cell populations (B4, final).] No donor-level flag (sex, APOE ε4, age, PMI) detectably changes the overall partition or the neighbourhoods, in either pool. In ALL, the region half without frontal libraries and the chemistry half without 10x v3 libraries change the structure: region through neuron populations that are region-specific, which is expected biology, and chemistry through technology. Neither concerns AD against control.

- #strong[Differential expression (B2, final).] No two-level flag detectably changes the AD genes where it can be tested, and no study leave-out does beyond chance. Chemistry and region in ALL are a technical confound and not separable. GSE327289's macrophages, analysed apart from microglia, give only a borderline signal, and the AD genes of the vascular cell types and T cells rest mostly on that one sorted study.

= 9. Limitations
<limitations>
- #strong[Not blind, and after quality control.] See the summary. A composition difference that a team's annotation created would pass through every analysis unchanged.
- #strong[Power.] Most studies have few donors of a condition, and most flags vary inside one study at most. Null verdicts are statements about large effects only.
- #strong[Confounding with study.] Chemistry, region and sort are not separable from study in excGSE263468, and are separable in ALL only through GSE263468, where region, chemistry and age are themselves entangled with condition. In GSE327289 condition is entangled with sequencing batch (section 1).
- #strong[The condition definition] mixes pathological and clinical criteria across studies, and "control" includes low-pathology donors without a control diagnosis.
- #strong[Decisions made after results.] B3's revised rule and core-class threshold, B5's sensitivity analyses, B3's astrocyte test, and B2's pseudo-study null for the study leave-outs and its separate perivascular-macrophage class were set after earlier results were known; each section says which.
- #strong[Independent review.] B2: sound with corrections, three of them major; no "matters" verdict stands, and B2's final version 2.1 applies the corrections (`analyses/review/B2_de_review.md`\; section 6). B4: sound with corrections, every "holds" stands; B4's versions 2 and 3 apply the corrections, and its ALL pool, which came after the review, has not been reviewed (`analyses/review/B4_clustering_review.md`). B3 and B5: sound after correction (reviews `analyses/review/B3_composition_review.md`, `B5_claims_review.md`, with addenda). B1: corrected in versions 2 and 3 after its review and the follow-up (`analyses/review/B1_structure_review.md`, with addendum).
- #strong[Not done.] Each analysis lists what it did not run (its report, "not done" or "limited"):
  - #strong[B1:] a donor-weighted R²; kBET, silhouette and gene-level variance partitioning.
  - #strong[B2:] more permutations; a robust gene-level model (quality weights or dream); Freedman--Lane permutation; a minimum detectable interaction for each row.
  - #strong[B3:] dedicated count models (sccomp, scCODA); an equivalence test, so no flag is shown to be irrelevant; subtype-level composition; the authors' own labels as a fourth labelling; a random-library-split calibration for the library flags.
  - #strong[B4:] random subsets matched on nuclei per study and condition (the review's main fix for the null), and, for the library halves, matched on library size as well as type; extra full-data seeds for ALL; the chance level of the per-cluster screen in ALL; more than one run per half, except the reviewer's reruns of three halves.
  - #strong[B5:] agreement of effect sizes between halves and the full data (not done, as instructed); within-study age and PMI splits.
- #strong[What the design cannot see.] Anything below the broad cell classes for composition; any effect the teams' quality control removed; anything in the ClawBio ALL object, which did not exist.

= Appendix
<appendix>
== A. Build and provenance
<a.-build-and-provenance>
This report was built on 2026-11-13 17:04 UTC by `analyses/report/scripts/build_report.sh`, from the analyses' tables at the versions identified by checksum in the table below. Track B's repository was at commit d6c7fb7 on branch `metadata-sensitivity` (2026-11-13 17:03); the report folder may hold changes not yet pushed there. Every number in the text, figures and tables is produced by a script from those tables; none is typed by hand. The log of Track B is `docs/log-track-b.md`, and each analysis keeps an `actions_reasons_log.txt` of every step and job.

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
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B1.tsv`], [8c7fc7b9dc0c], [2026-11-13 17:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B1.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B2.tsv`], [064a5f1ad78a], [2026-11-13 17:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B2.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B3.tsv`], [947baa71fa21], [2026-11-13 17:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B3.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B4.tsv`], [4a5d15db7db7], [2026-11-13 17:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B4.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/build/verdicts/B5.tsv`], [aa237aacbe99], [2026-11-13 17:04], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/build/verdicts/B5.tsv`], [],
    [Figure 0.1, Table 0.1], [`analyses/report/scripts/review_notes.tsv`], [0e42f45f0f18], [2026-11-13 16:56], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/review_notes.tsv`], [],
    [Table 1.1, Figure 1.1, Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5, Figure 3.1, Figure 3.2], [`analyses/metadata_structure/tables/donor_flags.tsv`], [2dfa51fd3b8c], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/donor_flags.tsv`], [`…/analyses/metadata_structure/tables/donor_flags.tsv`],
    [Table 1.1], [`analyses/metadata_structure/tables/object_keys.tsv`], [e421bca48dde], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/object_keys.tsv`], [`…/analyses/metadata_structure/tables/object_keys.tsv`],
    [Table 1.1], [`analyses/report/inputs/nemo_object_stat.tsv`], [e65dabe42014], [2026-11-13 13:20], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/nemo_object_stat.tsv`], [],
    [Table 1.2, Table 1.3, Figure 1.2, Table 1.4, Figure 1.3, Table 1.5], [`analyses/metadata_structure/tables/library_flags.tsv`], [3c5289466220], [2026-11-13 14:11], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/library_flags.tsv`], [`…/analyses/metadata_structure/tables/library_flags.tsv`],
    [Table 1.2], [`analyses/metadata_structure/tables/metadata_inventory.tsv`], [c88ceb72294c], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/metadata_inventory.tsv`], [`…/analyses/metadata_structure/tables/metadata_inventory.tsv`],
    [Table 1.3], [`analyses/metadata_structure/tables/flag_medians.json`], [58e10a53c192], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_medians.json`], [`…/analyses/metadata_structure/tables/flag_medians.json`],
    [Figure 1.2, Table 1.4], [`analyses/metadata_structure/tables/flag_donor_counts.tsv`], [2c419b4eb178], [2026-11-13 14:10], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_structure/tables/flag_donor_counts.tsv`], [`…/analyses/metadata_structure/tables/flag_donor_counts.tsv`],
    [Table 2.1], [`analyses/report/scripts/analyses.json`], [bd13614dd2a0], [2026-11-13 16:56], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/scripts/analyses.json`], [],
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
    [Table 4.1], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/adjusted_percentiles.tsv`], [8976ea353cbd], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/adjusted_percentiles.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/adjusted_percentiles.tsv`],
    [Table 4.1, Figure 4.1, Figure 4.2, Figure 4.3], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/headline.tsv`], [3436a1c1e70b], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/headline.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/headline.tsv`],
    [Table 4.1, Figure 4.1, Figure 4.2, Figure 4.3], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/headline_libmatch.tsv`], [366f1339607b], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/headline_libmatch.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/headline_libmatch.tsv`],
    [Table 4.1], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/adjusted_percentiles.tsv`], [f6080f88e866], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/adjusted_percentiles.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/adjusted_percentiles.tsv`],
    [Table 4.1, Figure 4.1, Figure 4.2, Figure 4.3], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/headline.tsv`], [8cca5b06ed2e], [2026-11-13 16:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/headline.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/headline.tsv`],
    [Table 4.1], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/adjusted_percentiles.tsv`], [8fe0d754eb29], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/adjusted_percentiles.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/adjusted_percentiles.tsv`],
    [Table 4.1, Figure 4.1, Figure 4.2, Figure 4.3], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/headline.tsv`], [650905879139], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/headline.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/headline.tsv`],
    [Figure 4.1], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/all_runs.tsv`], [0ff97c9fbbdb], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/all_runs.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/all_runs.tsv`],
    [Figure 4.1, Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/ceiling.tsv`], [cc93a16fa890], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/ceiling.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/ceiling.tsv`],
    [Figure 4.1], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/all_runs.tsv`], [cc8fea6c6cdf], [2026-11-13 16:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/all_runs.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/all_runs.tsv`],
    [Figure 4.1, Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/ceiling.tsv`], [f7bb291a5a1a], [2026-11-13 16:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/ceiling.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/ceiling.tsv`],
    [Figure 4.1], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/all_runs.tsv`], [8e2be87cbc55], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/all_runs.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/all_runs.tsv`],
    [Figure 4.1, Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling.tsv`], [2fe8bb827dd8], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/cluster_recovery.tsv`], [ac6eacfbf6f5], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/cluster_recovery.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/cluster_recovery.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/cluster_recovery_libmatch.tsv`], [c9ac8f2468bb], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/cluster_recovery_libmatch.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/cluster_recovery_libmatch.tsv`],
    [Figure 4.2, Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/reference_clusters.tsv`], [69a9e9acbc1a], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/reference_clusters.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/reference_clusters.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/cluster_recovery.tsv`], [db6576cf5480], [2026-11-13 16:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/cluster_recovery.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/cluster_recovery.tsv`],
    [Figure 4.2, Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/reference_clusters.tsv`], [3ae60cdf0f9c], [2026-11-13 16:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/reference_clusters.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/reference_clusters.tsv`],
    [Figure 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/cluster_recovery.tsv`], [502547308723], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/cluster_recovery.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/cluster_recovery.tsv`],
    [Figure 4.2, Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/reference_clusters.tsv`], [2b7e3ca57c00], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/reference_clusters.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/reference_clusters.tsv`],
    [Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/ALL_custom/ceiling_per_cluster.tsv`], [35a8901525d0], [2026-11-13 16:42], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/ALL_custom/ceiling_per_cluster.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/ALL_custom/ceiling_per_cluster.tsv`],
    [Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_custom/ceiling_per_cluster.tsv`], [4c701cf9c7a0], [2026-11-13 16:49], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_custom/ceiling_per_cluster.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_custom/ceiling_per_cluster.tsv`],
    [Table 4.2], [`analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling_per_cluster.tsv`], [575475642d44], [2026-11-13 16:50], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling_per_cluster.tsv`], [`…/analyses/metadata_sensitivity_clustering/tables/EXC_fable/ceiling_per_cluster.tsv`],
    [Table 4.2], [`analyses/report/inputs/b4_layouts/ALL_custom_reference_info.json`], [987e8136366e], [2026-11-13 16:53], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b4_layouts/ALL_custom_reference_info.json`], [],
    [Table 4.2], [`analyses/report/inputs/b4_layouts/EXC_custom_reference_info.json`], [dcfddad12af4], [2026-11-13 16:53], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b4_layouts/EXC_custom_reference_info.json`], [],
    [Table 4.2], [`analyses/report/inputs/b4_layouts/EXC_fable_reference_info.json`], [8be458d6d877], [2026-11-13 16:53], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b4_layouts/EXC_fable_reference_info.json`], [],
    [Figure 4.3], [`analyses/report/inputs/b4_layouts/ALL_custom.parquet`], [28324c6295f0], [2026-11-13 16:53], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b4_layouts/ALL_custom.parquet`], [],
    [Figure 4.3], [`analyses/report/inputs/b4_layouts/EXC_custom.parquet`], [f423724e2797], [2026-11-13 16:53], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/report/inputs/b4_layouts/EXC_custom.parquet`], [],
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
    [Figure 6.1], [`analyses/metadata_sensitivity_de/tables/full_de_all.tsv`], [d57bfbb2ce71], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/full_de_all.tsv`], [`…/analyses/metadata_sensitivity_de/tables/full_de_all.tsv`],
    [Figure 6.1], [`analyses/metadata_sensitivity_de/tables/full_de_exc.tsv`], [85a8a9488bd8], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/full_de_exc.tsv`], [`…/analyses/metadata_sensitivity_de/tables/full_de_exc.tsv`],
    [Figure 6.2, Table 6.1], [`analyses/metadata_sensitivity_de/tables/README.md`], [ed637c5bc9e1], [2026-11-13 15:59], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/README.md`], [`…/analyses/metadata_sensitivity_de/tables/README.md`],
    [Figure 6.2, Table 6.1, Figure 6.3, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/tables/verdicts_all.tsv`], [40a2a60d8ac4], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/verdicts_all.tsv`], [`…/analyses/metadata_sensitivity_de/tables/verdicts_all.tsv`],
    [Figure 6.2, Table 6.1, Figure 6.3, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/tables/verdicts_exc.tsv`], [029ed119a600], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/verdicts_exc.tsv`], [`…/analyses/metadata_sensitivity_de/tables/verdicts_exc.tsv`],
    [Table 6.1], [`analyses/metadata_sensitivity_de/methods.md`], [607bb0dbffa6], [2026-11-13 15:59], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/methods.md`], [`…/analyses/metadata_sensitivity_de/methods.md`],
    [Table 6.1], [`analyses/metadata_sensitivity_de/tables/crosstabs_all.tsv`], [b6ba481ca6bb], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/crosstabs_all.tsv`], [`…/analyses/metadata_sensitivity_de/tables/crosstabs_all.tsv`],
    [Table 6.1], [`analyses/metadata_sensitivity_de/tables/crosstabs_exc.tsv`], [00e64c5b2168], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/crosstabs_exc.tsv`], [`…/analyses/metadata_sensitivity_de/tables/crosstabs_exc.tsv`],
    [Table 6.1, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/tables/interactions_all.tsv`], [359ecd84934f], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/interactions_all.tsv`], [`…/analyses/metadata_sensitivity_de/tables/interactions_all.tsv`],
    [Table 6.1, Figure 6.4, Table A.4], [`analyses/metadata_sensitivity_de/tables/interactions_exc.tsv`], [5c2ef255ca14], [2026-11-13 15:58], [`metadata-sensitivity:analysis/metadata_sensitivity/analyses/metadata_sensitivity_de/tables/interactions_exc.tsv`], [`…/analyses/metadata_sensitivity_de/tables/interactions_exc.tsv`],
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
    columns: (5.88%, 10.59%, 8.24%, 10.59%, 23.53%, 12.94%, 12.94%, 15.29%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([Pool], [Flag], [Class], [Halves agree: r\_AB (relabelled 5th pct; P)], [Interaction], [Half 1 against the full data (description)], [Half 2 against the full data (description)], [Verdict],),
    table.hline(),
    [excGSE263468], [Sex], [Glutamatergic], [0.79 (0.79; P 0.069)], [0 genes; relabelling null mean 72.0, median 0, 95th pct 3.05, ≥ 1 gene in 18% of draws, P 1.00; π1 0.03 (P 0.57)], [female 10/3: r 0.91 (random 0.94)], [male 14/7: r 0.96 (random 0.98)], [no detectable effect],
    [excGSE263468], [Sex], [GABAergic], [0.80 (0.82; P 0.040)], [0 genes; relabelling null mean 34.5, median 0, 95th pct 1.15, ≥ 1 gene in 11% of draws, P 1.00; π1 0.20 (P 0.36)], [female 11/4: r 0.90 (random 0.96)], [male 15/9: r 0.98 (random 0.99)], [no detectable effect (halves disagree only)],
    [excGSE263468], [Sex], [Astrocyte], [0.87 (0.83; P 0.34)], [0 genes; relabelling null mean 0.29, median 0, 95th pct 1, ≥ 1 gene in 8% of draws, P 1.00; π1 0.04 (P 0.40)], [female 16/8: r 0.95 (random 0.96)], [male 19/11: r 0.98 (random 0.98)], [no detectable effect],
    [excGSE263468], [Sex], [Oligodendrocyte], [0.85 (0.82; P 0.17)], [0 genes; relabelling null mean 3.97, median 0, 95th pct 0, ≥ 1 gene in 2% of draws, P 1.00; π1 0.00 (P 1.00)], [female 11/4: r 0.92 (random 0.95)], [male 16/9: r 0.99 (random 0.99)], [no detectable effect],
    [excGSE263468], [Sex], [OPC], [0.74 (0.84; P 0.020)], [0 genes; relabelling null mean 0.95, median 0, 95th pct 1.10, ≥ 1 gene in 6% of draws, P 1.00; π1 0.30 (P 0.14)], [female 11/4: r 0.86 (random 0.96)], [male 16/9: r 0.98 (random 0.99)], [no detectable effect (halves disagree only)],
    [excGSE263468], [Sex], [Microglia], [0.83 (0.75; P 0.25)], [0 genes; relabelling null mean 0.13, median 0, 95th pct 1, ≥ 1 gene in 10% of draws, P 1.00; π1 0.19 (P 0.14)], [female 11/4: r 0.90 (random 0.94)], [male 16/9: r 0.99 (random 0.99)], [no detectable effect],
    [excGSE263468], [Sex], [PVM (GSE327289)], [0.80 (0.73; P 0.24)], [0 genes; relabelling null mean 2.63, median 0, 95th pct 4.05, ≥ 1 gene in 14% of draws, P 1.00; π1 0.12 (P 0.30)], [female 10/4: r 0.94 (random 0.97)], [male 6/3: r 0.95 (random 0.94)], [no detectable effect],
    [excGSE263468], [Sex], [Endothelial], [0.88 (0.85; P 0.24)], [0 genes; relabelling null mean 0.65, median 0, 95th pct 2, ≥ 1 gene in 15% of draws, P 1.00; π1 0.04 (P 0.45)], [female 19/7: r 0.98 (random 0.97)], [male 20/9: r 0.96 (random 0.98)], [no detectable effect],
    [excGSE263468], [Sex], [Pericyte], [0.87 (0.71; P 0.72)], [1 gene; relabelling null mean 6.18, median 0, 95th pct 10.4, ≥ 1 gene in 17% of draws, P 0.18; SAM FDR 1 (capped), by the null median 0; π1 0.10 (P 0.49)], [female 19/6: r 0.96 (random 0.94)], [male 20/9: r 0.97 (random 0.97)], [no detectable effect],
    [excGSE263468], [Sex], [Fibroblast], [0.83 (0.81; P 0.18)], [0 genes; relabelling null mean 0.08, median 0, 95th pct 0.05, ≥ 1 gene in 5% of draws, P 1.00; π1 0.16 (P 0.17)], [female 12/3: r 0.92 (random 0.93)], [male 15/7: r 0.98 (random 0.98)], [no detectable effect],
    [excGSE263468], [Sex], [T cell (+NK)], [0.91 (0.83; P 0.53)], [0 genes; relabelling null mean 0.78, median 0, 95th pct 3.05, ≥ 1 gene in 24% of draws, P 1.00; π1 0.05 (P 0.56)], [female 9/4: r 0.97 (random 0.98)], [male 6/3: r 0.98 (random 0.97)], [no detectable effect],
    [excGSE263468], [Chemistry], [Glutamatergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Chemistry], [GABAergic], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Chemistry], [Astrocyte], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Chemistry], [Oligodendrocyte], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Chemistry], [OPC], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Chemistry], [Microglia], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Chemistry], [Endothelial], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Chemistry], [Pericyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Chemistry], [Fibroblast], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Chemistry], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Region], [Glutamatergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Region], [GABAergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Region], [Astrocyte], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Region], [Oligodendrocyte], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Region], [OPC], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Region], [Microglia], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Region], [Endothelial], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Region], [Pericyte], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Region], [Fibroblast], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Region], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Sort], [Glutamatergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Sort], [GABAergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Sort], [Astrocyte], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Sort], [Oligodendrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Sort], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Sort], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Sort], [Endothelial], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Sort], [Pericyte], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Sort], [Fibroblast], [--], [--], [--], [--], [not separable: constant within studies],
    [excGSE263468], [Sort], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [Glutamatergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [GABAergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [Astrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [Oligodendrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [PVM (GSE327289)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [Endothelial], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [Pericyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [APOE4], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [Glutamatergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [GABAergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [Astrocyte], [0.57 (0.45; P 0.30)], [3 genes; relabelling null mean 0.69, median 0, 95th pct 2, ≥ 1 gene in 18% of draws, P 0.040; SAM FDR 0.23, by the null median 0; π1 0.01 (P 0.55)], [≥ median 6/5: r 0.65 (random 0.87)], [\< median 14/5: r 0.97 (random 0.93)], [no detectable effect (interaction only)],
    [excGSE263468], [Age], [Oligodendrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [PVM (GSE327289)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [Endothelial], [0.87 (0.67; P 0.52)], [4 genes; relabelling null mean 0.77, median 0, 95th pct 4.10, ≥ 1 gene in 17% of draws, P 0.069; SAM FDR 0.19, by the null median 0; π1 0.13 (P 0.35)], [≥ median 14/6: r 0.98 (random 0.95)], [\< median 14/5: r 0.94 (random 0.94)], [no detectable effect],
    [excGSE263468], [Age], [Pericyte], [0.84 (0.61; P 0.80)], [2 genes; relabelling null mean 0.84, median 0, 95th pct 5.05, ≥ 1 gene in 21% of draws, P 0.14; SAM FDR 0.42, by the null median 0; π1 0.10 (P 0.52)], [≥ median 14/6: r 0.97 (random 0.94)], [\< median 14/5: r 0.93 (random 0.93)], [no detectable effect],
    [excGSE263468], [Age], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Age], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [Glutamatergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [GABAergic], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [Astrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [Oligodendrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [Endothelial], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [Pericyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [PMI], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [excGSE263468], [Study left out: GSE243292], [Glutamatergic], [--], [1 gene; post hoc pseudo-study null mean 0.17, median 0, 95th pct 1, ≥ 1 gene in 12% of draws, P 0.13; SAM FDR 0.17, by the null median 0; other studies GSE284141:0, GSE303823:1], [16/8: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [GABAergic], [--], [0 genes; post hoc pseudo-study null mean 4.27, median 0, 95th pct 1, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE138852:0, GSE284141:0, GSE303823:0], [18/11: r 1.00 (random 1.00)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 0.93, median 0, 95th pct 4, ≥ 1 gene in 14% of draws, P 1.00; other studies GSE138852:0, GSE284141:0, GSE303823:0, GSE327289:0], [27/17: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 2.32, median 0, 95th pct 8.10, ≥ 1 gene in 19% of draws, P 1.00; other studies GSE138852:0, GSE284141:0, GSE303823:0], [19/11: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [OPC], [--], [0 genes; post hoc pseudo-study null mean 0.01, median 0, 95th pct 0, ≥ 1 gene in 1% of draws, P 1.00; other studies GSE138852:5, GSE284141:0, GSE303823:0], [19/11: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.03, median 0, 95th pct 0, ≥ 1 gene in 3% of draws, P 1.00; other studies GSE138852:0, GSE284141:0, GSE303823:0], [19/11: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Endothelial], [--], [0 genes; post hoc pseudo-study null mean 0.40, median 0, 95th pct 2.05, ≥ 1 gene in 14% of draws, P 1.00; other studies GSE284141:0, GSE303823:0, GSE327289:0], [31/14: r 1.00 (random 1.00)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Pericyte], [--], [0 genes; post hoc pseudo-study null mean 1.57, median 0, 95th pct 6.15, ≥ 1 gene in 30% of draws, P 1.00; other studies GSE284141:0, GSE303823:0, GSE327289:0], [31/14: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE243292], [Fibroblast], [--], [0 genes; post hoc pseudo-study null mean 0.96, median 0, 95th pct 2.05, ≥ 1 gene in 6% of draws, P 1.00; other studies GSE138852:0, GSE284141:0, GSE327289:0], [23/9: r 1.00 (random 1.00)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Glutamatergic], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [excGSE263468], [Study left out: GSE303823], [GABAergic], [--], [0 genes; post hoc pseudo-study null mean 3.13, median 0, 95th pct 0.05, ≥ 1 gene in 5% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE284141:0], [22/9: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 1.25, median 0, 95th pct 2, ≥ 1 gene in 8% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE284141:0, GSE327289:0], [31/15: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 4.16, median 0, 95th pct 0, ≥ 1 gene in 4% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE284141:0], [23/9: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [OPC], [--], [0 genes; post hoc pseudo-study null mean 0.05, median 0, 95th pct 0, ≥ 1 gene in 2% of draws, P 1.00; other studies GSE138852:5, GSE243292:0, GSE284141:0], [23/9: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.02, median 0, 95th pct 0, ≥ 1 gene in 2% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE284141:0], [23/9: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Endothelial], [--], [0 genes; post hoc pseudo-study null mean 0.23, median 0, 95th pct 1, ≥ 1 gene in 12% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE327289:0], [36/13: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE303823], [Pericyte], [--], [0 genes; post hoc pseudo-study null mean 1.23, median 0, 95th pct 2.15, ≥ 1 gene in 11% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE327289:0], [36/12: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Glutamatergic], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [excGSE263468], [Study left out: GSE284141], [GABAergic], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [excGSE263468], [Study left out: GSE284141], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 0.12, median 0, 95th pct 1, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE303823:0, GSE327289:0], [23/15: r 0.98 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 0.09, median 0, 95th pct 1, ≥ 1 gene in 7% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE303823:0], [15/9: r 0.97 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [OPC], [--], [0 genes; post hoc pseudo-study null mean 0.04, median 0, 95th pct 0, ≥ 1 gene in 3% of draws, P 1.00; other studies GSE138852:5, GSE243292:0, GSE303823:0], [15/9: r 0.98 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.02, median 0, 95th pct 0, ≥ 1 gene in 2% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE303823:0], [15/9: r 0.97 (random 0.98)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Endothelial], [--], [0 genes; post hoc pseudo-study null mean 1.76, median 0, 95th pct 1.10, ≥ 1 gene in 11% of draws, P 1.00; other studies GSE243292:0, GSE303823:0, GSE327289:0], [27/12: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Pericyte], [--], [0 genes; post hoc pseudo-study null mean 2.46, median 0, 95th pct 12.1, ≥ 1 gene in 19% of draws, P 1.00; other studies GSE243292:0, GSE303823:0, GSE327289:0], [27/11: r 0.99 (random 0.98)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE284141], [Fibroblast], [--], [0 genes; post hoc pseudo-study null mean 0.08, median 0, 95th pct 1, ≥ 1 gene in 6% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE327289:0], [19/8: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE327289], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 0.04, median 0, 95th pct 0, ≥ 1 gene in 3% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE284141:0, GSE303823:0], [27/13: r 0.99 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE327289], [Endothelial], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [excGSE263468], [Study left out: GSE327289], [Pericyte], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [excGSE263468], [Study left out: GSE327289], [Fibroblast], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [excGSE263468], [Study left out: GSE327289], [T cell (+NK)], [--], [--], [--], [], [not assessable: \< 3 donors without the study],
    [excGSE263468], [Study left out: GSE138852], [GABAergic], [--], [0 genes; post hoc pseudo-study null mean 13.5, median 0, 95th pct 8.70, ≥ 1 gene in 18% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE303823:0], [24/10: r 1.00 (random 1.00)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 11.5, median 0, 95th pct 1, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE303823:0, GSE327289:0], [32/16: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 0.47, median 0, 95th pct 0, ≥ 1 gene in 4% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE303823:0], [24/10: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [OPC], [--], [5 genes; post hoc pseudo-study null mean 2.85, median 0, 95th pct 0.05, ≥ 1 gene in 5% of draws, P 0.040; SAM FDR 0.57, by the null median 0; other studies GSE243292:0, GSE284141:0, GSE303823:0], [24/10: r 1.00 (random 1.00)], [], [matters‡: chance level, carried by one control library; not a finding],
    [excGSE263468], [Study left out: GSE138852], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.09, median 0, 95th pct 1, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE303823:0], [24/10: r 1.00 (random 0.99)], [], [no detectable effect],
    [excGSE263468], [Study left out: GSE138852], [Fibroblast], [--], [0 genes; post hoc pseudo-study null mean 0.09, median 0, 95th pct 1, ≥ 1 gene in 7% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE327289:0], [26/8: r 1.00 (random 0.99)], [], [no detectable effect],
    [ALL], [Sex], [Glutamatergic], [0.75 (0.74; P 0.069)], [0 genes; relabelling null mean 9.44, median 0, 95th pct 1, ≥ 1 gene in 8% of draws, P 1.00; π1 0.08 (P 0.36)], [female 22/10: r 0.92 (random 0.94)], [male 22/19: r 0.94 (random 0.97)], [no detectable effect],
    [ALL], [Sex], [GABAergic], [0.76 (0.74; P 0.069)], [0 genes; relabelling null mean 13.2, median 0, 95th pct 1, ≥ 1 gene in 7% of draws, P 1.00; π1 0.06 (P 0.37)], [female 23/10: r 0.92 (random 0.94)], [male 21/20: r 0.95 (random 0.97)], [no detectable effect],
    [ALL], [Sex], [Astrocyte], [0.87 (0.82; P 0.54)], [0 genes; relabelling null mean 9.45, median 0, 95th pct 6.10, ≥ 1 gene in 10% of draws, P 1.00; π1 0.00 (P 1.00)], [female 26/10: r 0.95 (random 0.95)], [male 22/18: r 0.97 (random 0.97)], [no detectable effect],
    [ALL], [Sex], [Oligodendrocyte], [0.84 (0.76; P 0.49)], [0 genes; relabelling null mean 1.18, median 0, 95th pct 6.15, ≥ 1 gene in 9% of draws, P 1.00; π1 0.00 (P 1.00)], [female 22/7: r 0.92 (random 0.93)], [male 22/18: r 0.95 (random 0.98)], [no detectable effect],
    [ALL], [Sex], [OPC], [0.82 (0.75; P 0.28)], [0 genes; relabelling null mean 0.72, median 0, 95th pct 0.05, ≥ 1 gene in 5% of draws, P 1.00; π1 0.21 (P 0.12)], [female 22/6: r 0.89 (random 0.93)], [male 22/18: r 0.98 (random 0.98)], [no detectable effect],
    [ALL], [Sex], [Microglia], [0.86 (0.74; P 0.33)], [0 genes; relabelling null mean 0.26, median 0, 95th pct 0.05, ≥ 1 gene in 5% of draws, P 1.00; π1 0.19 (P 0.20)], [female 22/6: r 0.94 (random 0.95)], [male 22/17: r 0.98 (random 0.99)], [no detectable effect],
    [ALL], [Sex], [Endothelial], [0.88 (0.86; P 0.22)], [0 genes; relabelling null mean 0.38, median 0, 95th pct 2, ≥ 1 gene in 12% of draws, P 1.00; π1 0.00 (P 1.00)], [female 19/7: r 0.98 (random 0.97)], [male 20/9: r 0.96 (random 0.98)], [no detectable effect],
    [ALL], [Sex], [Pericyte], [0.91 (0.83; P 0.47)], [0 genes; relabelling null mean 2.24, median 0, 95th pct 6.25, ≥ 1 gene in 17% of draws, P 1.00; π1 0.03 (P 0.65)], [female 19/8: r 0.97 (random 0.97)], [male 22/12: r 0.97 (random 0.98)], [no detectable effect],
    [ALL], [Sex], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Sex], [T cell (+NK)], [0.86 (0.76; P 0.64)], [1 gene; relabelling null mean 0.37, median 0, 95th pct 1.05, ≥ 1 gene in 11% of draws, P 0.12; SAM FDR 0.37, by the null median 0; π1 0.00 (P 1.00)], [female 12/5: r 0.97 (random 0.97)], [male 8/5: r 0.96 (random 0.96)], [no detectable effect],
    [ALL], [Sex], [Smooth muscle], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Chemistry], [Glutamatergic], [--], [--], [--], [--], [not separable: technical confound: Drop-seq against 10x v2],
    [ALL], [Chemistry], [GABAergic], [--], [--], [--], [--], [not separable: technical confound: Drop-seq against 10x v2],
    [ALL], [Chemistry], [Astrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half, or with both levels],
    [ALL], [Chemistry], [Oligodendrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half, or with both levels],
    [ALL], [Chemistry], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half, or with both levels],
    [ALL], [Chemistry], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half, or with both levels],
    [ALL], [Chemistry], [Endothelial], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Chemistry], [Pericyte], [--], [--], [--], [--], [not separable: constant within studies],
    [ALL], [Chemistry], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Chemistry], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Chemistry], [Smooth muscle], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Region], [Glutamatergic], [--], [--], [--], [--], [not separable: technical confound: Drop-seq share differs in the controls],
    [ALL], [Region], [GABAergic], [--], [--], [--], [--], [not separable: technical confound: Drop-seq share differs in the controls],
    [ALL], [Region], [Astrocyte], [--], [--], [--], [--], [not separable: technical confound: Drop-seq share differs in the controls],
    [ALL], [Region], [Oligodendrocyte], [--], [--], [--], [--], [not separable: technical confound: Drop-seq share differs in the controls],
    [ALL], [Region], [OPC], [--], [--], [--], [--], [not separable: technical confound: Drop-seq share differs in the controls],
    [ALL], [Region], [Microglia], [--], [--], [--], [--], [not separable: technical confound: Drop-seq share differs in the controls],
    [ALL], [Region], [Endothelial], [--], [--], [--], [--], [not separable: constant within studies],
    [ALL], [Region], [Pericyte], [--], [--], [--], [--], [not separable: constant within studies],
    [ALL], [Region], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Region], [T cell (+NK)], [--], [--], [--], [--], [not separable: constant within studies],
    [ALL], [Region], [Smooth muscle], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Sort], [Glutamatergic], [0.93 (0.90; P 0.82)], [paired, 17/13 donors: 0 genes; relabelling null mean 0.02, median 0, 95th pct 0, ≥ 1 gene in 2% of draws, P 1.00; π1 0.00 (P 1.00)], [sorted 18/17: r 0.97 (random 0.96)], [unsorted 43/25: r 0.99 (random 1.00)], [no detectable effect],
    [ALL], [Sort], [GABAergic], [0.95 (0.92; P 0.93)], [paired, 17/12 donors: 0 genes; relabelling null mean 0.02, median 0, 95th pct 0, ≥ 1 gene in 2% of draws, P 1.00; π1 0.00 (P 1.00)], [sorted 18/17: r 0.98 (random 0.97)], [unsorted 43/25: r 0.99 (random 1.00)], [no detectable effect],
    [ALL], [Sort], [Astrocyte], [0.70 (0.74; P 0.030)], [paired, 11/7 donors: 0 genes; relabelling null mean 0.03, median 0, 95th pct 0, ≥ 1 gene in 2% of draws, P 1.00; π1 0.00 (P 1.00)], [sorted 15/10: r 0.73 (random 0.93)], [unsorted 44/25: r 1.00 (random 1.00)], [no detectable effect (halves disagree only)],
    [ALL], [Sort], [Oligodendrocyte], [0.68 (0.68; P 0.059)], [paired, 9/4 donors: 0 genes; relabelling null mean 0.47, median 0, 95th pct 1, ≥ 1 gene in 7% of draws, P 1.00; π1 0.02 (P 0.26)], [sorted 9/5: r 0.69 (random 0.85)], [unsorted 44/24: r 1.00 (random 1.00)], [no detectable effect],
    [ALL], [Sort], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half, or with both levels],
    [ALL], [Sort], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half, or with both levels],
    [ALL], [Sort], [Endothelial], [--], [--], [--], [--], [not separable: constant within studies],
    [ALL], [Sort], [Pericyte], [--], [--], [--], [--], [not separable: constant within studies],
    [ALL], [Sort], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Sort], [T cell (+NK)], [--], [--], [--], [--], [not separable: constant within studies],
    [ALL], [Sort], [Smooth muscle], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [Glutamatergic], [0.82 (0.24; P 0.80)], [0 genes; relabelling null mean 29.9, median 0, 95th pct 19, ≥ 1 gene in 26% of draws, P 1.00; π1 0.40 (P 0.079)], [ε4 carrier 17/3: r 0.93 (random 0.79)], [no ε4 9/15: r 0.94 (random 0.92)], [no detectable effect],
    [ALL], [APOE4], [GABAergic], [0.83 (0.18; P 0.60)], [0 genes; relabelling null mean 27.2, median 0, 95th pct 19.8, ≥ 1 gene in 24% of draws, P 1.00; π1 0.30 (P 0.11)], [ε4 carrier 17/3: r 0.94 (random 0.80)], [no ε4 9/15: r 0.93 (random 0.92)], [no detectable effect],
    [ALL], [APOE4], [Astrocyte], [0.73 (0.45; P 0.67)], [0 genes; relabelling null mean 4.41, median 0, 95th pct 2.05, ≥ 1 gene in 8% of draws, P 1.00; π1 0.02 (P 0.46)], [ε4 carrier 17/3: r 0.89 (random 0.81)], [no ε4 12/14: r 0.89 (random 0.94)], [no detectable effect],
    [ALL], [APOE4], [Oligodendrocyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [Endothelial], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [Pericyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [APOE4], [Smooth muscle], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Age], [Glutamatergic], [0.76 (0.61; P 0.46)], [0 genes; relabelling null mean 39.6, median 0, 95th pct 2.15, ≥ 1 gene in 15% of draws, P 1.00; π1 0.05 (P 0.41)], [≥ median 16/5: r 0.90 (random 0.89)], [\< median 14/16: r 0.93 (random 0.95)], [no detectable effect],
    [ALL], [Age], [GABAergic], [0.82 (0.59; P 0.80)], [0 genes; relabelling null mean 18.2, median 0, 95th pct 2.05, ≥ 1 gene in 12% of draws, P 1.00; π1 0.09 (P 0.36)], [≥ median 16/5: r 0.92 (random 0.87)], [\< median 14/16: r 0.94 (random 0.95)], [no detectable effect],
    [ALL], [Age], [Astrocyte], [0.63 (0.52; P 0.19)], [0 genes; relabelling null mean 6.91, median 0, 95th pct 38.2, ≥ 1 gene in 14% of draws, P 1.00; π1 0.02 (P 0.58)], [≥ median 17/5: r 0.73 (random 0.88)], [\< median 16/14: r 0.97 (random 0.95)], [no detectable effect],
    [ALL], [Age], [Oligodendrocyte], [0.71 (0.56; P 0.32)], [0 genes; relabelling null mean 21.6, median 0, 95th pct 53.7, ≥ 1 gene in 19% of draws, P 1.00; π1 0.00 (P 1.00)], [≥ median 15/3: r 0.81 (random 0.81)], [\< median 14/13: r 0.95 (random 0.95)], [no detectable effect],
    [ALL], [Age], [OPC], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Age], [Microglia], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Age], [Endothelial], [0.88 (0.77; P 0.70)], [7 genes; relabelling null mean 1.41, median 0, 95th pct 7.05, ≥ 1 gene in 20% of draws, P 0.089; SAM FDR 0.20, by the null median 0; π1 0.17 (P 0.33)], [≥ median 13/6: r 0.97 (random 0.96)], [\< median 15/5: r 0.95 (random 0.95)], [no detectable effect],
    [ALL], [Age], [Pericyte], [0.87 (0.77; P 0.76)], [2 genes; relabelling null mean 1.28, median 0, 95th pct 6, ≥ 1 gene in 22% of draws, P 0.18; SAM FDR 0.64, by the null median 0; π1 0.24 (P 0.33)], [≥ median 13/6: r 0.98 (random 0.94)], [\< median 15/5: r 0.94 (random 0.93)], [no detectable effect],
    [ALL], [Age], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Age], [T cell (+NK)], [0.78 (0.57; P 0.61)], [0 genes; relabelling null mean 0.13, median 0, 95th pct 1, ≥ 1 gene in 8% of draws, P 1.00; π1 0.18 (P 0.27)], [≥ median 12/6: r 0.98 (random 0.98)], [\< median 8/4: r 0.87 (random 0.94)], [no detectable effect],
    [ALL], [Age], [Smooth muscle], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [PMI], [Glutamatergic], [0.82 (0.71; P 0.30)], [0 genes; relabelling null mean 55.7, median 0, 95th pct 1, ≥ 1 gene in 7% of draws, P 1.00; π1 0.17 (P 0.23)], [≥ median 15/12: r 0.94 (random 0.94)], [\< median 15/9: r 0.95 (random 0.92)], [no detectable effect],
    [ALL], [PMI], [GABAergic], [0.84 (0.68; P 0.35)], [0 genes; relabelling null mean 40.2, median 0, 95th pct 4.10, ≥ 1 gene in 14% of draws, P 1.00; π1 0.15 (P 0.27)], [≥ median 15/12: r 0.93 (random 0.94)], [\< median 15/9: r 0.97 (random 0.93)], [no detectable effect],
    [ALL], [PMI], [Astrocyte], [0.76 (0.62; P 0.31)], [1 gene; relabelling null mean 25.8, median 0, 95th pct 29.1, ≥ 1 gene in 14% of draws, P 0.15; SAM FDR 1 (capped), by the null median 0; π1 0.00 (P 1.00)], [≥ median 15/11: r 0.96 (random 0.94)], [\< median 14/7: r 0.87 (random 0.90)], [no detectable effect],
    [ALL], [PMI], [Oligodendrocyte], [0.82 (0.72; P 0.49)], [0 genes; relabelling null mean 22.0, median 0, 95th pct 19.9, ≥ 1 gene in 18% of draws, P 1.00; π1 0.11 (P 0.30)], [≥ median 15/9: r 0.95 (random 0.93)], [\< median 14/7: r 0.93 (random 0.91)], [no detectable effect],
    [ALL], [PMI], [OPC], [0.82 (0.72; P 0.44)], [0 genes; relabelling null mean 15.5, median 0, 95th pct 39.1, ≥ 1 gene in 17% of draws, P 1.00; π1 0.00 (P 1.00)], [≥ median 15/9: r 0.95 (random 0.95)], [\< median 14/6: r 0.92 (random 0.92)], [no detectable effect],
    [ALL], [PMI], [Microglia], [0.82 (0.72; P 0.43)], [0 genes; relabelling null mean 1.22, median 0, 95th pct 3.05, ≥ 1 gene in 25% of draws, P 1.00; π1 0.02 (P 0.66)], [≥ median 15/8: r 0.97 (random 0.95)], [\< median 14/6: r 0.90 (random 0.93)], [no detectable effect],
    [ALL], [PMI], [Endothelial], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [PMI], [Pericyte], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [PMI], [Fibroblast], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [PMI], [T cell (+NK)], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [PMI], [Smooth muscle], [--], [--], [--], [--], [not assessable: \< 3 donors of a condition in a half],
    [ALL], [Study left out: GSE263468], [Glutamatergic], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [ALL], [Study left out: GSE263468], [GABAergic], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [ALL], [Study left out: GSE263468], [Astrocyte], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [ALL], [Study left out: GSE263468], [Oligodendrocyte], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [ALL], [Study left out: GSE263468], [OPC], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [ALL], [Study left out: GSE263468], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.25, median 0, 95th pct 0, ≥ 1 gene in 4% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE284141:0, GSE303823:0], [27/13: r 0.98 (random 0.98)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Glutamatergic], [--], [0 genes; post hoc pseudo-study null mean 19.0, median 0, 95th pct 121.7, ≥ 1 gene in 48% of draws, P 1.00; other studies GSE138852:0, GSE263468:2, GSE284141:0, GSE303823:0], [36/27: r 1.00 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [GABAergic], [--], [0 genes; post hoc pseudo-study null mean 18.9, median 0, 95th pct 61.6, ≥ 1 gene in 45% of draws, P 1.00; other studies GSE138852:0, GSE263468:2, GSE284141:0, GSE303823:0], [36/28: r 1.00 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 2.33, median 0, 95th pct 3, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE138852:0, GSE263468:0, GSE284141:0, GSE303823:0, GSE327289:0], [40/26: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 19.3, median 0, 95th pct 29.4, ≥ 1 gene in 16% of draws, P 1.00; other studies GSE138852:0, GSE263468:0, GSE284141:0, GSE303823:0], [36/23: r 0.99 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [OPC], [--], [0 genes; post hoc pseudo-study null mean 3.90, median 0, 95th pct 23.2, ≥ 1 gene in 14% of draws, P 1.00; other studies GSE138852:2, GSE263468:0, GSE284141:0, GSE303823:0], [36/22: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 1.27, median 0, 95th pct 6, ≥ 1 gene in 20% of draws, P 1.00; other studies GSE138852:0, GSE263468:0, GSE284141:0, GSE303823:0], [36/21: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Endothelial], [--], [0 genes; post hoc pseudo-study null mean 0.44, median 0, 95th pct 3.05, ≥ 1 gene in 13% of draws, P 1.00; other studies GSE284141:0, GSE303823:0, GSE327289:0], [31/14: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE243292], [Pericyte], [--], [0 genes; post hoc pseudo-study null mean 0.84, median 0, 95th pct 3, ≥ 1 gene in 15% of draws, P 1.00; other studies GSE138852:1, GSE284141:0, GSE303823:0, GSE327289:0], [33/18: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Glutamatergic], [--], [0 genes; post hoc pseudo-study null mean 11.3, median 0, 95th pct 32.3, ≥ 1 gene in 23% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:2, GSE284141:0], [40/25: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [GABAergic], [--], [0 genes; post hoc pseudo-study null mean 49.2, median 0, 95th pct 8.10, ≥ 1 gene in 17% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:2, GSE284141:0], [40/26: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 0.86, median 0, 95th pct 4.10, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:0, GSE284141:0, GSE327289:0], [44/24: r 0.99 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 4.38, median 0, 95th pct 1.05, ≥ 1 gene in 10% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:0, GSE284141:0], [40/21: r 0.99 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [OPC], [--], [0 genes; post hoc pseudo-study null mean 0.03, median 0, 95th pct 0, ≥ 1 gene in 3% of draws, P 1.00; other studies GSE138852:2, GSE243292:0, GSE263468:0, GSE284141:0], [40/20: r 0.99 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.14, median 0, 95th pct 1, ≥ 1 gene in 12% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:0, GSE284141:0], [40/19: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Endothelial], [--], [0 genes; post hoc pseudo-study null mean 0.13, median 0, 95th pct 1, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE243292:0, GSE284141:0, GSE327289:0], [36/13: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE303823], [Pericyte], [--], [0 genes; post hoc pseudo-study null mean 2.79, median 0, 95th pct 3.05, ≥ 1 gene in 15% of draws, P 1.00; other studies GSE138852:1, GSE243292:0, GSE284141:0, GSE327289:0], [38/16: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Glutamatergic], [--], [0 genes; post hoc pseudo-study null mean 59.3, median 0, 95th pct 87.3, ≥ 1 gene in 30% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:2, GSE303823:0], [32/25: r 0.99 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [GABAergic], [--], [0 genes; post hoc pseudo-study null mean 49.1, median 0, 95th pct 6, ≥ 1 gene in 23% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:2, GSE303823:0], [32/26: r 0.99 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 7.28, median 0, 95th pct 1.05, ≥ 1 gene in 13% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:0, GSE303823:0, GSE327289:0], [36/24: r 0.99 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 2.56, median 0, 95th pct 3.15, ≥ 1 gene in 13% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:0, GSE303823:0], [32/21: r 0.99 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [OPC], [--], [0 genes; post hoc pseudo-study null mean 1.16, median 0, 95th pct 1, ≥ 1 gene in 6% of draws, P 1.00; other studies GSE138852:2, GSE243292:0, GSE263468:0, GSE303823:0], [32/20: r 0.99 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.29, median 0, 95th pct 1, ≥ 1 gene in 10% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:0, GSE303823:0], [32/19: r 0.98 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Endothelial], [--], [0 genes; post hoc pseudo-study null mean 1.73, median 0, 95th pct 3, ≥ 1 gene in 11% of draws, P 1.00; other studies GSE243292:0, GSE303823:0, GSE327289:0], [27/12: r 0.99 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [Pericyte], [--], [0 genes; post hoc pseudo-study null mean 0.26, median 0, 95th pct 2, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE138852:1, GSE243292:0, GSE303823:0, GSE327289:0], [29/16: r 0.99 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE284141], [T cell (+NK)], [--], [0 genes; post hoc pseudo-study null mean 0.15, median 0, 95th pct 1, ≥ 1 gene in 10% of draws, P 1.00; other studies GSE327289:0], [15/7: r 1.00 (random 0.99)], [], [no detectable effect],
    [ALL], [Study left out: GSE327289], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 8.46, median 0, 95th pct 66.2, ≥ 1 gene in 29% of draws, P 1.00; other studies GSE138852:0, GSE243292:0, GSE263468:0, GSE284141:0, GSE303823:0], [44/27: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE327289], [Endothelial], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [ALL], [Study left out: GSE327289], [Pericyte], [--], [0 genes; post hoc pseudo-study null mean 0.13, median 0, 95th pct 1, ≥ 1 gene in 9% of draws, P 1.00; other studies GSE138852:1, GSE243292:0, GSE284141:0, GSE303823:0], [25/13: r 0.96 (random 0.98)], [], [no detectable effect],
    [ALL], [Study left out: GSE327289], [Fibroblast], [--], [--], [--], [], [not assessable: \< 3 donors without the study],
    [ALL], [Study left out: GSE327289], [T cell (+NK)], [--], [--], [--], [], [not assessable: no pseudo-study null],
    [ALL], [Study left out: GSE327289], [Smooth muscle], [--], [--], [--], [], [not assessable: \< 3 donors without the study],
    [ALL], [Study left out: GSE138852], [Glutamatergic], [--], [0 genes; post hoc pseudo-study null mean 16.4, median 0, 95th pct 52.7, ≥ 1 gene in 28% of draws, P 1.00; other studies GSE243292:0, GSE263468:2, GSE284141:0, GSE303823:0], [42/27: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE138852], [GABAergic], [--], [0 genes; post hoc pseudo-study null mean 18.6, median 0, 95th pct 29.1, ≥ 1 gene in 18% of draws, P 1.00; other studies GSE243292:0, GSE263468:2, GSE284141:0, GSE303823:0], [42/27: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE138852], [Astrocyte], [--], [0 genes; post hoc pseudo-study null mean 3.08, median 0, 95th pct 1, ≥ 1 gene in 8% of draws, P 1.00; other studies GSE243292:0, GSE263468:0, GSE284141:0, GSE303823:0, GSE327289:0], [45/25: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE138852], [Oligodendrocyte], [--], [0 genes; post hoc pseudo-study null mean 0.98, median 0, 95th pct 1, ≥ 1 gene in 6% of draws, P 1.00; other studies GSE243292:0, GSE263468:0, GSE284141:0, GSE303823:0], [41/22: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE138852], [OPC], [--], [2 genes; post hoc pseudo-study null mean 0.10, median 0, 95th pct 0, ≥ 1 gene in 4% of draws, P 0.030; SAM FDR 0.05, by the null median 0; other studies GSE243292:0, GSE263468:0, GSE284141:0, GSE303823:0], [41/21: r 1.00 (random 1.00)], [], [matters‡: chance level, carried by one control library; not a finding],
    [ALL], [Study left out: GSE138852], [Microglia], [--], [0 genes; post hoc pseudo-study null mean 0.56, median 0, 95th pct 1, ≥ 1 gene in 8% of draws, P 1.00; other studies GSE243292:0, GSE263468:0, GSE284141:0, GSE303823:0], [41/20: r 1.00 (random 1.00)], [], [no detectable effect],
    [ALL], [Study left out: GSE138852], [Pericyte], [--], [1 gene; post hoc pseudo-study null mean 0.39, median 0, 95th pct 3, ≥ 1 gene in 17% of draws, P 0.18; SAM FDR 0.39, by the null median 0; other studies GSE243292:0, GSE284141:0, GSE303823:0, GSE327289:0], [39/17: r 1.00 (random 1.00)], [], [no detectable effect],
  )]
  , caption: [#strong[Table A.4.] Differential expression: every flag, cell type and pool.]
  , kind: table
  )

#block(above: 0.3em, below: 1.3em)[
#set text(7pt, fill: luma(80))
Halves agree: correlation of the two halves' AD log fold changes (they share no donor) over the full data's reference genes, with the 5th percentile of 100 within-study relabellings and its P: criterion (a). Interaction: genes at FDR \< 0.05 with its null's mean, 95th percentile and P, the SAM-style FDR (null mean ÷ observed), and π1 over the reference genes with its permutation P: criterion (b); for a study left out, the post hoc pseudo-study null and the other studies' own counts. Half against the full data: r of the half's AD log fold changes with the full data's, with the median over random subsets of the same size; description only, as it mostly measures how much of the data the half holds. Rows of untested flags (not assessable, not separable) show no number. Table file: `analyses/report/tables/tabA-4_de-full-table.tsv`.

]
]
]
