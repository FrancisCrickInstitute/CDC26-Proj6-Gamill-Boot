// One-slide summary of Track B's preliminary key findings, for the team.
// Chart values are read from the analyses' own tables; the text numbers were checked against them.
//
//   NODE_PATH=<dir with pptxgenjs> node build_key_findings.js <out.pptx>
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

// Inputs are snapshots copied into inputs/ (see inputs/SOURCES.md), because the analyses are being revised.
const A = path.join(__dirname, "inputs");
const OUT = process.argv[2] || path.join(__dirname, "trackB_key_findings.pptx");

function tsv(file) {
	const [head, ...lines] = fs.readFileSync(path.join(A, file), "utf8").trim().split("\n");
	const keys = head.split("\t");
	return lines.map((l) => Object.fromEntries(l.split("\t").map((v, i) => [keys[i], v])));
}

// B1: share of embedding variance within cell class, excGSE263468 pool, per team (%).
const rank = Object.fromEntries(tsv("B1_covariate_ranking_wide.tsv").map((r) => [r.covariate, r]));
const b1Rows = [["donor", "Donor"], ["qc_n_genes", "Genes per nucleus"], ["study", "Study"], ["AD_vs_Control", "AD vs control"], ["sex", "Sex"]];
const b1Teams = [["EXC_custom", "custom"], ["EXC_fable", "fable5.1"], ["EXC_clawbio", "ClawBio"]];
const b1Data = b1Teams.map(([col, name]) => ({
	name,
	labels: b1Rows.map(([, lab]) => lab),
	values: b1Rows.map(([cov]) => +(100 * parseFloat(rank[cov][col])).toFixed(1)),
}));

// B3: AD - control, change in the class's centred log-ratio, converted from natural log to log2.
// B3 version 2 (after review): log-ratio over the six classes present in every unit, study as fixed covariate.
const corr = tsv("B3v2_corr_full.tsv").filter((r) => r.model === "clr");
const est = (src, cls) => {
	const r = corr.find((x) => x.source === src && x.cls === cls);
	return +(parseFloat(r.estimate) / Math.LN2).toFixed(2);
};
const qOf = (src, cls) => parseFloat(corr.find((x) => x.source === src && x.cls === cls).q_within);
for (const src of ["cus_exc", "fab_exc", "cla_exc", "cus_all", "fab_all", "cla_all"]) {
	for (const cls of ["gaba", "micro"]) if (!(qOf(src, cls) < 0.05)) throw new Error(`B3 v2: ${src} ${cls} q >= 0.05; update the slide text`);
}
const b3Cats = [["gaba", "exc", "GABAergic, exc"], ["gaba", "all", "GABAergic, ALL"], ["micro", "exc", "Microglia, exc"], ["micro", "all", "Microglia, ALL"]];
const b3Data = [["cus", "custom"], ["fab", "fable5.1"], ["cla", "ClawBio"]].map(([pre, name]) => ({
	name,
	labels: b3Cats.map((c) => c[2]),
	values: b3Cats.map(([cls, pool]) => est(`${pre}_${pool}`, cls)),
}));

// B5: claims per study by verdict, under the registry's own threshold.
const claims = tsv("B5v2_claims_full_data.tsv"); // version 2, after review
const papers = [["chia2025", "Chia 2025"], ["rodriguez", "Rodriguez-R. 2025"], ["estrella2026", "Estrella 2026"], ["farrell2025", "Farrell 2025"], ["grubman2019", "Grubman 2019"], ["nguyen2020", "Nguyen 2020"]];
const count = (key, v) => claims.filter((r) => r.paper.startsWith(key) && r.verdict_registry === v).length;
const b5Data = [["reproduced", "Reproduced"], ["direction_only", "Right direction, below threshold"], ["not_reproduced", "Opposite sign, not significant"], ["untestable", "Untestable"]].map(([v, name]) => ({
	name,
	labels: papers.map(([, lab]) => lab),
	values: papers.map(([key]) => count(key, v)),
}));
const total = (v) => claims.filter((r) => r.verdict_registry === v).length;
if (claims.length !== 59 || total("reproduced") !== 10 || total("direction_only") !== 33 || total("not_reproduced") !== 2 || total("untestable") !== 14) {
	throw new Error(`claims table changed: ${claims.length} claims, ${total("reproduced")} reproduced; update the slide text`);
}
if (b5Data.reduce((s, d) => s + d.values.reduce((a, b) => a + b, 0), 0) !== 59) throw new Error("paper keys miss some claims");

const THEME = {
	name: "Track B findings",
	headFontFace: "Cambria",
	bodyFontFace: "Calibri",
	colors: {
		dk1: "1E2433", lt1: "FFFFFF", dk2: "4A5568", lt2: "F1F3F6",
		accent1: "0072B2", accent2: "E69F00", accent3: "009E73",
		accent4: "4B2E83", accent5: "7A68B0", accent6: "6F7883",
		hlink: "0072B2", folHlink: "4B2E83",
	},
};
const K = THEME.colors;
const TEAM = [K.accent1, K.accent2, K.accent3];
const VERDICT = [K.accent4, K.accent5, "B5523B", K.accent6];

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Track B: preliminary key findings";
pres.author = "Mrinal Joshi";
const C = pres.SchemeColor;

pres.defineSlideMaster({
	title: "FINDINGS",
	background: { color: "FFFFFF" },
	objects: [
		{ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.28, w: 12.33, h: 0.6, fontSize: 28, bold: true, color: C.text1, valign: "middle", margin: 0 }, text: "" } },
		{ placeholder: { options: { name: "body", type: "body", x: 0.5, y: 0.88, w: 12.33, h: 0.42, fontSize: 15, color: C.text2, valign: "top", margin: 0 }, text: "" } },
		{
			text: {
				text: "Preliminary, 13 Nov 2026. Not blind: the teams' own post-QC objects, labels, clusters and embeddings. Donors are the replicates; flags confounded with study are reported as not separable. Pools: TIER1+TIER2 excGSE263468 (6 studies) and ALL (7 studies). Track B, branch metadata-sensitivity.",
				options: { x: 0.5, y: 6.93, w: 12.33, h: 0.4, fontSize: 10, italic: true, color: C.text2, margin: 0, valign: "top" },
			},
		},
	],
});

pres.addSection({ title: "Key findings" });
const s = pres.addSlide({ masterName: "FINDINGS", sectionTitle: "Key findings" });
s.addText("Metadata sensitivity (Track B): first key findings", { placeholder: "title" });
s.addText("Donor and study shape the pooled data far more than disease does. No flag overturned a finding, but the design can detect only large effects.", { placeholder: "body" });

const axisText = { catAxisLabelColor: K.dk1, valAxisLabelColor: K.dk2, catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt" };

const cardW = 3.91, gap = 0.3, cardY = 1.42, cardH = 4.13;
const cards = [
	{
		title: "Donor, not disease, structures the data",
		caption: "% of embedding variance within cell class, excGSE263468",
		bullets: [
			"Donor explains 4–23% (by team); AD vs control 0.1–1.3%; sex at most 1.5%.",
			"48 clusters are defined by a single donor, study or design value. None by AD, sex, APOE4 or age (rare by chance anyway).",
		],
		chart: (x, y, w, h) =>
			s.addChart(pres.charts.BAR, b1Data, {
				x, y, w, h, objectName: "B1 variance chart",
				barDir: "bar", barGrouping: "clustered", barGapWidthPct: 50, chartColors: TEAM,
				catAxisOrientation: "maxMin", valAxisMinVal: 0, valAxisMaxVal: 25, valAxisMajorUnit: 5, valAxisLabelFormatCode: "0",
				catAxisLabelFontSize: 10, valAxisLabelFontSize: 10, showLegend: true, legendPos: "t", legendFontSize: 10,
				valGridLine: { color: "D5D9E0", size: 0.5 }, catGridLine: { style: "none" }, ...axisText,
			}),
	},
	{
		title: "AD donors: fewer GABAergic neurons, more microglia",
		caption: "AD − control, log2 change in share, study as fixed effect",
		bullets: [
			"Both at q\u00A0<\u00A00.05 with every team's labels in both pools. With study as random (4–5 studies), neither interval excludes 0.",
			"No flag robustly changes either, but only changes of 1.2 to 3 log2 were detectable; the effects are 0.5 to 1.1.",
		],
		chart: (x, y, w, h) =>
			s.addChart(pres.charts.BAR, b3Data, {
				x, y, w, h, objectName: "B3 composition chart",
				barDir: "bar", barGrouping: "clustered", barGapWidthPct: 50, chartColors: TEAM,
				catAxisOrientation: "maxMin", catAxisLabelPos: "low", valAxisMinVal: -1.2, valAxisMaxVal: 1.2, valAxisMajorUnit: 0.6, valAxisLabelFormatCode: "0.0",
				catAxisLabelFontSize: 10, valAxisLabelFontSize: 10, showLegend: true, legendPos: "t", legendFontSize: 10,
				valGridLine: { color: "D5D9E0", size: 0.5 }, catGridLine: { style: "none" }, ...axisText,
			}),
	},
	{
		title: "Published claims: too few donors to split by a flag",
		caption: "59 claims by study, on the registry's own threshold",
		bullets: [
			"45 testable: 10 reproduced (6 only at uncorrected p), 33 right direction, 2 opposite sign near zero. A claim-level test: 40 (post hoc).",
			"9 of the 10 have about 4 donors per group, too few to split. The tenth fails in both halves, as random subsets of that size do.",
		],
		chart: (x, y, w, h) => {
			s.addText(
				b5Data.flatMap((d, k) => [
					{ text: "\u25A0 ", options: { color: VERDICT[k], fontSize: 10 } },
					{ text: d.name, options: { color: K.dk1, fontSize: 10, breakLine: k === 1 } },
					...(k === 0 || k === 2 ? [{ text: "    ", options: { fontSize: 10 } }] : []),
				]),
				{ x: x + 0.1, y, w: w - 0.1, h: 0.4, isTextBox: true, margin: 0, valign: "top", objectName: "B5 claims legend" },
			);
			s.addChart(pres.charts.BAR, b5Data, {
				x, y: y + 0.42, w, h: h - 0.42, objectName: "B5 claims chart",
				barDir: "bar", barGrouping: "stacked", barGapWidthPct: 40, chartColors: VERDICT,
				catAxisOrientation: "maxMin", valAxisHidden: true, valAxisMaxVal: 14, valGridLine: { style: "none" }, catGridLine: { style: "none" },
				showValue: true, dataLabelPosition: "ctr", dataLabelFormatCode: "0;;;", dataLabelColor: "FFFFFF", dataLabelFontSize: 10, dataLabelFontBold: true,
				catAxisLabelFontSize: 10, showLegend: false, ...axisText,
			});
		},
	},
];

cards.forEach((c, i) => {
	const x = 0.5 + i * (cardW + gap);
	s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: cardY, w: cardW, h: cardH, rectRadius: 0.08, fill: { color: C.background2 }, line: { type: "none" }, objectName: `Card ${i + 1}` });
	s.addShape(pres.shapes.OVAL, { x: x + 0.2, y: cardY + 0.2, w: 0.42, h: 0.42, fill: { color: C.accent4 }, line: { type: "none" }, objectName: `Card ${i + 1} number` });
	s.addText(String(i + 1), { x: x + 0.2, y: cardY + 0.2, w: 0.42, h: 0.42, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 16, bold: true, color: C.background1, fontFace: THEME.headFontFace });
	s.addText(c.title, { x: x + 0.75, y: cardY + 0.12, w: cardW - 0.92, h: 0.6, isTextBox: true, margin: 0, valign: "middle", fontSize: 15, bold: true, color: C.text1, fontFace: THEME.headFontFace });
	s.addText(c.caption, { x: x + 0.2, y: cardY + 0.76, w: cardW - 0.3, h: 0.22, isTextBox: true, margin: 0, valign: "top", fontSize: 10, italic: true, color: C.text2 });
	c.chart(x + 0.1, cardY + 0.98, cardW - 0.2, 1.66);
	s.addText(
		c.bullets.map((b, j) => ({ text: b, options: { bullet: { indent: 12 }, breakLine: j < c.bullets.length - 1, paraSpaceAfter: 4 } })),
		{ x: x + 0.2, y: cardY + 2.72, w: cardW - 0.35, h: cardH - 2.8, isTextBox: true, margin: 0, valign: "top", fontSize: 12, color: C.text1 },
	);
});

const bandY = 5.7, bandH = 1.13, bandW = (12.33 - gap) / 2;
const band = [
	{
		head: "Also found",
		bullets: [
			"Candidate only: more GFAP-high astrocytes in AD donors (+15 to +29 points). Same donors in both teams, not robust to dropping a study, absent in GSE263468's donors.",
			"Metadata fixes: GSE243292 is male-only, v2-generation 10x; GSE327289's AD donors share one batch; condition fields differ by object.",
		],
	},
	{
		head: "Still running",
		bullets: [
			"B2: does cell-type differential expression hold in each flag half? B4: do clusters and neighbourhoods hold?",
			"Reviews of B1, B3 and B5 done: B3 and B5 corrected (rechecks under way), B1 being corrected. Full report (HTML + PDF) being updated.",
		],
	},
];
band.forEach((b, i) => {
	const x = 0.5 + i * (bandW + gap);
	s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: bandY, w: bandW, h: bandH, rectRadius: 0.06, fill: { color: C.background1 }, line: { color: "C9CED6", width: 0.75 }, objectName: b.head });
	s.addText(
		[
			{ text: b.head, options: { bold: true, fontSize: 12, color: C.accent4, breakLine: true } },
			...b.bullets.map((t, j) => ({ text: t, options: { bullet: { indent: 12 }, fontSize: 11, color: C.text1, breakLine: j < b.bullets.length - 1, paraSpaceAfter: 2 } })),
		],
		{ x: x + 0.18, y: bandY + 0.08, w: bandW - 0.36, h: bandH - 0.14, isTextBox: true, margin: 0, valign: "top" },
	);
});

s.addNotes(
	[
		"Sources (Track B, cdc26-sort-audit/analyses/):",
		"1: metadata_structure/tables/covariate_ranking_wide.tsv, clusters_defined_by_metadata.tsv, cluster_donor_level_tests_all.tsv.",
		"2: metadata_sensitivity_composition/tables/corr_full.tsv, version 2 after review (CLR over the six classes present in every unit, limma, study as fixed covariate, sorted material excluded; estimates converted to log2). Random-effects (Hartung-Knapp) and power: corr_meta.tsv, md_power.md. Astrocytes: astro_full.md.",
		"3: metadata_sensitivity_claims/tables/claims_full_data_v2.tsv, version 2 after review (registry rule primary; claim-level rule: the gene's one-sided p, BH across the 45 tested claims, chosen after results were seen; sensitivity counts in counts_side_by_side_v2.tsv).",
		"Caveats: B3 v2 revised its verdict rule and its six-class threshold after v1 results were known; the reviewers are rechecking both corrected analyses.",
	].join("\n"),
);

(async () => {
	await pres.writeFile({ fileName: OUT });
	await applyTheme(OUT, THEME);
	console.log("wrote", OUT);
	console.log(JSON.stringify({ b1: b1Data.map((d) => d.values), b3: b3Data.map((d) => d.values), b5: b5Data.map((d) => d.values) }));
})();
