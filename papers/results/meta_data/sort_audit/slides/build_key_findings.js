// One-slide summary of the fast-track sort audit: eight panels from the final results.
// Panels: slides/make_panels.py (uv run --no-project --with matplotlib --with pandas --with numpy python slides/make_panels.py).
// Build: NODE_PATH=<dir with pptxgenjs>/node_modules PPTX_SKILL=<pptx skill dir> node slides/build_key_findings.js
// Every number is from a result table; sources are in the speaker notes. The earlier one-figure slide is build_key_findings_v1.js.
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const OUT = path.join(__dirname, "sort_audit_key_findings.pptx");
const PANEL = (c) => path.join(__dirname, "panels", `panel_${c}.png`);

const THEME = {
  name: "Sort audit",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1F2A44", lt1: "FFFFFF", dk2: "46536B", lt2: "EEF2F7",
    accent1: "C8384A", accent2: "3B6FB6", accent3: "5A6372",
    accent4: "8FA3BF", accent5: "2E7D6B", accent6: "D9A441",
    hlink: "3B6FB6", folHlink: "6D5BA8",
  },
};

const PANELS = [
  { id: "A", head: "Labels match the papers", red: false,
    sub: "Jaccard vs authors 0.84–0.999. GSE263468: teams 0.995, our blind Azimuth 0.994.",
    alt: "Pooled Jaccard against the authors' classes per study, three teams and Azimuth, with donor jackknife intervals." },
  { id: "B", head: "Cell-by-cell mapping", red: false,
    sub: "GSE263468: authors' class → custom team's class (row %; QC = removed by the team's QC).",
    alt: "Heatmap of the authors' broad classes against the custom team's classes in GSE263468, row percentages." },
  { id: "C", head: "The sorted fraction is clean", red: false,
    sub: "0.70–0.82% of 259,454 sorted nuclei are not neurons (teams); 0.58–0.72% marker-confirmed.",
    alt: "Off-target share of NeuN-sorted nuclei by labelling with 95% intervals; CellTypist fails its control." },
  { id: "D", head: "Glia removed 37–156-fold", red: false,
    sub: "Positive control, 10x pairs (21 donors), MapMyCells labels. Drop-seq: description only.",
    alt: "Fold depletion of four glial classes relative to neurons, sorted against unsorted, with a tenfold pass line." },
  { id: "E", head: "Chandelier captured at 0.34", red: true,
    sub: "vs the median subclass (95% CI 0.26–0.44); every other subclass within twofold.",
    alt: "Relative capture per neuronal subclass with 95% intervals; chandelier is below the twofold line." },
  { id: "F", head: "Label-free check agrees: 0.29", red: true,
    sub: "No labels: 0.29 (0.23–0.38) primary, 0.27–0.47 over 8 variants; grey = shuffled null.",
    alt: "Chandelier relative capture across label-free neighbourhood analyses, beside the shuffled-label null range." },
  { id: "G", head: "NeuN transcript is neuronal", red: false,
    sub: "Glia 17–20× below neurons; chandelier ~7× below, nearer glia than other neurons.",
    alt: "RBFOX3 fold below all neurons per class in unsorted nuclei, with chandelier cells added." },
  { id: "H", head: "Chandelier is the outlier", red: true,
    sub: "RBFOX3 doesn't predict capture across 17 subclasses (ρ 0.35, p = 0.08); Pvalb low but kept.",
    alt: "Scatter of RBFOX3 against relative capture per subclass; chandelier is low on both." },
];

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.author = "Mrinal Joshi";
  pres.title = "Sort audit: key findings (fast track)";
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "TITLE_ONLY",
    background: { color: "FFFFFF" },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.4, y: 0.2, w: 12.53, h: 0.55,
          fontSize: 26, bold: true, color: C.text1, align: "left", valign: "middle", margin: 0 }, text: "" } },
    ],
  });

  pres.addSection({ title: "Key findings" });
  const s = pres.addSlide({ masterName: "TITLE_ONLY", sectionTitle: "Key findings" });
  s.addText("NeuN sort audit: the sort is clean, but misses chandelier interneurons", { placeholder: "title" });
  s.addText(
    "Fast track, 13 Nov 2026  ·  7 AD snRNA-seq studies, 891,195 nuclei  ·  sort tests: GSE263468, NeuN-sorted vs unsorted nuclei of the same donors (26 pairs, 21 donors)",
    { objectName: "Subtitle", isTextBox: true, x: 0.4, y: 0.78, w: 12.53, h: 0.28, margin: 0, fontSize: 12, color: C.text2 });

  const X0 = 0.4, PW = 3.0, GAP = (13.333 - 2 * X0 - 4 * PW) / 3, PH = 2.15;
  const ROWS = [1.12, 4.04];
  PANELS.forEach((p, i) => {
    const x = X0 + (i % 4) * (PW + GAP);
    const y = ROWS[Math.floor(i / 4)];
    s.addText([
      { text: p.id + "  ", options: { color: p.red ? C.accent1 : C.accent2 } },
      { text: p.head, options: { color: C.text1 } },
    ], { objectName: `Panel ${p.id} heading`, isTextBox: true, x, y, w: PW, h: 0.27, margin: 0,
      fontSize: 12.5, bold: true, valign: "bottom" });
    s.addText(p.sub, { objectName: `Panel ${p.id} key numbers`, isTextBox: true, x, y: y + 0.28, w: PW, h: 0.37,
      margin: 0, fontSize: 10, color: C.text2, valign: "top" });
    s.addImage({ objectName: `Panel ${p.id} chart`, path: PANEL(p.id), x, y: y + 0.68, w: PW, h: PH, altText: p.alt });
  });

  s.addText(
    "RBFOX3 is transcript, not NeuN protein; sorted chandelier nuclei carry 2× the RBFOX3 of unsorted ones (14 of 15 donors). The label-free intervals run narrow: read 0.3–0.4 against a null of 0.9–1.1. Full report: report/REPORT.pdf (78 pages, PR #31).",
    { objectName: "Footer", isTextBox: true, x: 0.4, y: 6.95, w: 12.53, h: 0.4, margin: 0,
      fontSize: 10, italic: true, color: C.accent3, valign: "top" });

  s.addNotes([
    "Sources (all under cdc26-sort-audit/; panels drawn by slides/make_panels.py, numbers it printed in slides/panels/numbers.txt):",
    "A: fasttrack/concordance/summary_metrics_vs_authors.tsv (subset all, both_labelled, pooled_jaccard; delete-one-donor jackknife). Curated teams 0.844-0.999; GSE263468 custom 0.9956, fable5.1 0.9953, clawbio 0.9950, Azimuth 0.9942; Azimuth 0.914-0.994 over 4 studies.",
    "B: fasttrack/concordance/transitions_author_label.tsv (GSE263468, custom_curated, class level), row percentages; QC = cells absent from the team's object.",
    "C: fasttrack/negative/tidy/offtarget_share.tsv (GSE263468, denominator all, stratum all; Korn-Graubard 95%). Marker-confirmed 0.58-0.72% from negative/REPORT.md.",
    "D: fasttrack/positive/tables/a13/positive_control_f1_vs_a13.tsv (qc g300; A13 class tables). 10x custom: oligodendrocyte 156, OPC 62, microglia 55, astrocyte 37-fold.",
    "E: fasttrack/positive/headline_paired_subclass.tsv (cus, g300, 10x; t interval). Grey diamonds: report/data/f8/subclass_summary_cap.tsv (E1_k100, depth-capped).",
    "F: report/data/f8/chandelier_verdict.tsv and chandelier_verdict_cap.tsv (cus labels), shuffle_labels*.tsv (5 runs each). Primary E1_k100 0.29 (0.23-0.38). Open markers: verdict weaker than 'agrees, beyond the margin'.",
    "G: fasttrack/profiles/rbfox3_by_class.tsv (custom labelling, six 10x sources, classes with >= 30 nuclei; median and range of fold below all neurons). Chandelier: neuronal CPM / chandelier CPM from rbfox3_by_subtype.tsv over GSE243292, GSE284141, GSE303823 and GSE263468 frontal 10x (4.2-12.5, median 7.3).",
    "H: fasttrack/profiles/rbfox3_by_subtype.tsv (score and range over 4 frontal studies) against panel E's capture; test from profiles/rbfox3_vs_capture.tsv (Spearman 0.35, one-sided permutation p 0.083).",
    "Footer: profiles/rbfox3_sorted_vs_unsorted.tsv (chandelier donor-paired log2 +0.89, 95% 0.43-1.36, 14 of 15 donors); neighbourhood/REPORT.md for the shuffle calibration.",
  ].join("\n"));

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
