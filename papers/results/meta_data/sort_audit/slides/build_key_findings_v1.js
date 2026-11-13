// One-slide summary of the fast-track sort audit for the team.
// Build: NODE_PATH=<dir with pptxgenjs>/node_modules node build_key_findings.js
// Every number is from a result table; sources are in the speaker notes.
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const ROOT = path.resolve(__dirname, "..");
const OUT = path.join(__dirname, "sort_audit_key_findings_v1.pptx");
// A pinned copy of the report's 13:22 RBFOX3-against-capture figure, so report rebuilds cannot change the slide.
const FIG = path.join(__dirname, "fig_rbfox3_vs_capture.png");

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
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 12.33, h: 0.65,
          fontSize: 28, bold: true, color: C.text1, align: "left", valign: "middle", margin: 0 }, text: "" } },
    ],
  });

  pres.addSection({ title: "Key findings" });
  const s = pres.addSlide({ masterName: "TITLE_ONLY", sectionTitle: "Key findings" });
  s.addText("The NeuN sort is clean, but misses chandelier interneurons", { placeholder: "title" });

  s.addText(
    "Fast track, 13 Nov 2026  ·  7 AD snRNA-seq studies, 891,195 nuclei  ·  sort tests on GSE263468: NeuN-sorted vs unsorted nuclei of the same donors",
    { objectName: "Subtitle", isTextBox: true, x: 0.5, y: 0.98, w: 12.33, h: 0.35, margin: 0,
      fontSize: 13, color: C.text2 });

  const cards = [
    { big: "0.995", bigColor: C.accent2, head: "Teams' labels match the papers",
      body: "Pooled Jaccard vs the authors' classes, GSE263468: 0.995–0.996 for all 3 teams (0.84–0.999 across 6 studies). Our blind Azimuth: 0.994." },
    { big: "0.7–0.8%", bigColor: C.accent2, head: "The sorted fraction is clean",
      body: "of 259,454 NeuN-sorted nuclei are not neurons (3 teams; 95% CI 0.47–1.16%). Glia pass at about 1/60 of their unsorted rate; marker-confirmed ones are RBFOX3-negative." },
    { big: "0.34", bigColor: C.accent1, head: "Chandelier cells are missed by the sort",
      body: "Captured at 0.34 of the median subclass (95% CI 0.26–0.44); a label-free check agrees (0.29). Excitatory 0.98–1.13; Sncg, Pax6, Vip, Sst 0.68–0.75 (within twofold)." },
    { big: "5.5×", bigColor: C.accent1, head: "…and are lowest in NeuN transcript",
      body: "RBFOX3 5.5-fold below the average neuronal subclass, towards glia (17–20-fold below). Sorted chandelier nuclei carry 2× more (14 of 15 donors)." },
  ];
  const X0 = 0.5, W = 5.75, Y0 = 1.55, H = 1.18, GAP = 0.14, NUMW = 1.8;
  cards.forEach((c, i) => {
    const y = Y0 + i * (H + GAP);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { objectName: `Card ${i + 1}`, x: X0, y, w: W, h: H,
      fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.08 });
    s.addText(c.big, { objectName: `Card ${i + 1} number`, isTextBox: true, x: X0 + 0.15, y, w: NUMW, h: H,
      margin: 0, fontSize: 26, bold: true, color: c.bigColor, valign: "middle", fit: "none" });
    s.addText([
      { text: c.head, options: { fontSize: 14, bold: true, color: C.text1, breakLine: true } },
      { text: c.body, options: { fontSize: 11, color: C.text2 } },
    ], { objectName: `Card ${i + 1} text`, isTextBox: true, x: X0 + 0.15 + NUMW + 0.1, y: y + 0.08,
      w: W - NUMW - 0.4, h: H - 0.16, margin: 0, valign: "middle", paraSpaceAfter: 3 });
  });

  const FW = 6.0, FH = FW * 1161 / 1514, FX = 6.69, FY = 1.5;
  s.addImage({ objectName: "Figure: RBFOX3 vs capture", path: FIG, x: FX, y: FY, w: FW, h: FH,
    altText: "Scatter of neuronal subclasses: RBFOX3 in unsorted nuclei against relative capture by the NeuN sort; chandelier cells are the low outlier on both axes." });
  s.addText(
    "Each point is a neuronal subclass (GSE263468, paired 10x: 26 units, 21 donors). Vertical bars: 95% intervals; horizontal: range over 4 studies. Across all 17, RBFOX3 does not significantly predict capture (Spearman 0.35, one-sided p = 0.08): chandelier cells drive it, and Pvalb is low but captured.",
    { objectName: "Figure caption", isTextBox: true, x: FX, y: FY + FH + 0.08, w: FW, h: 0.55, margin: 0,
      fontSize: 10.5, color: C.text2, valign: "top" });

  s.addText(
    "Label-free check (embedding neighbourhoods, no cell labels): chandelier capture about 0.3–0.4 against a shuffled null of 0.9–1.1, and no hidden loss in other subclasses once library depth is removed. RBFOX3 is transcript, not NeuN protein. Fast-track numbers; full report: report/REPORT.pdf (PR #31).",
    { objectName: "Footer", isTextBox: true, x: 0.5, y: 6.9, w: 12.33, h: 0.4, margin: 0,
      fontSize: 10, italic: true, color: C.accent3, valign: "top" });

  s.addNotes([
    "Sources (all under cdc26-sort-audit/fasttrack/):",
    "Mapping: concordance/summary_metrics_vs_authors.tsv, subset all, both_labelled, pooled_jaccard. GSE263468: custom 0.9956, fable5.1 0.9953, clawbio 0.9950, Azimuth 0.9942. Curated range over 6 studies 0.8436 (fable5.1, GSE303823) to 0.9994 (clawbio, GSE327289). Rerun on A13's class tables (job 63973402).",
    "Negative test: negative/tidy/offtarget_share.tsv, GSE263468, denominator all, stratum all. custom 2,140 (0.82%, KG 0.57-1.16), fable5.1 1,822 (0.70%, 0.47-1.01), clawbio 1,844 (0.71%, 0.47-1.03). Within-donor sorted/unsorted ratio 0.016-0.018 (41 donors). Marker evidence (negative/REPORT.md): 0.58-0.72% of sorted nuclei are confirmed non-neuronal single nuclei; 4.4% (3.1-6.1) of these have any RBFOX3 count, against 73% of sorted neurons. Donor D91's sort was weak (8-9% non-neuronal). Two sensitivity analyses (job 63973544) were still running.",
    "Positive test: positive/headline_paired_subclass.tsv, cus, g300, 10x. Chandelier rc 0.337, 95% t interval 0.26-0.44, depleted. Positive control: glia depleted 37- to 156-fold (positive/REPORT.md). Label-free check (neighbourhood/REPORT.md, F8): primary relative capture 0.29 (0.23-0.38), four other analyses 0.31-0.39; shuffled-label null 0.90-1.12; its intervals run narrow (8 of 30 shuffle intervals excluded 1). Spec 7.11's condition for 'missed by the sort' is met.",
    "RBFOX3: profiles/rbfox3_by_subtype.tsv (chandelier -2.45 log2 vs neuronal mean), rbfox3_by_class.tsv (glia median 17-20-fold below neurons), rbfox3_sorted_vs_unsorted.tsv (chandelier sorted vs unsorted log2 +0.89, 95% 0.43-1.36, 14 of 15 donors), rbfox3_vs_capture.tsv (Spearman 0.35, one-sided permutation p 0.083).",
    "Figure: slides/fig_rbfox3_vs_capture.png (the report's RBFOX3-against-capture figure as of 13:22).",
  ].join("\n"));

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
