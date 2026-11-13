// One-slide summary of all five Track B analyses, after review: a chart per analysis and the
// flag-by-analysis verdict matrix. Reads snapshots in inputs_final/ (made by snapshot_final.sh).
//
//   NODE_PATH=<dir with pptxgenjs> PPTX_SKILL=<skill dir> node build_findings_final.js <out.pptx>
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const IN = path.join(__dirname, "inputs_final");
const OUT = process.argv[2] || path.join(__dirname, "trackB_findings_final.pptx");

function tsv(file) {
	const [head, ...lines] = fs.readFileSync(path.join(IN, file), "utf8").trim().split("\n");
	const keys = head.split("\t");
	return lines.map((l) => Object.fromEntries(l.split("\t").map((v, i) => [keys[i], (v || "").replace(/^"|"$/g, "")])));
}
const exists = (f) => fs.existsSync(path.join(IN, f));

// ---------- data ----------
// B1: share of embedding variance within cell class, excGSE263468 objects (%).
const rank = Object.fromEntries(tsv("B1_covariate_ranking_wide.tsv").map((r) => [r.covariate, r]));
const b1Rows = [["donor", "Donor"], ["qc_n_genes", "Depth"], ["study", "Study"], ["AD_vs_Control", "AD"], ["sex", "Sex"]];
const TEAMS = [["custom", "EXC_custom"], ["fable5.1", "EXC_fable"], ["ClawBio", "EXC_clawbio"]];
const b1Data = TEAMS.map(([name, col]) => ({ name, labels: b1Rows.map((r) => r[1]), values: b1Rows.map(([c]) => +(100 * parseFloat(rank[c][col])).toFixed(1)) }));

// B4: kNN-preservation percentile of each donor-level half among its matched random subsets (Harmony arm),
// excGSE263468 (100 subsets per half) and ALL (50), custom object; ALL library halves from the library-type-matched null.
const halfName = { "sex=female": "Female", "sex=male": "Male", "apoe4=e4_carrier": "APOE4 carrier", "apoe4=no_e4": "No APOE4", "age=ge_median": "Age ≥ median", "age=lt_median": "Age < median", "pmi=ge_median": "PMI ≥ median", "pmi=lt_median": "PMI < median" };
const b4exc = Object.fromEntries(tsv("B4_EXC_custom_headline.tsv").filter((r) => r.status === "testable").map((r) => [r.half_id, parseFloat(r.knn_pres_H_pct)]));
const b4all = Object.fromEntries(tsv("B4_ALL_custom_headline.tsv").filter((r) => r.status === "testable" && halfName[r.half_id]).map((r) => [r.half_id, parseFloat(r.knn_pres_H_pct)]));
const b4ids = Object.keys(halfName);
const b4Data = [
	{ name: "excGSE263468", labels: b4ids.map((h) => halfName[h]), values: b4ids.map((h) => b4exc[h] ?? 0) },
	{ name: "ALL", labels: b4ids.map((h) => halfName[h]), values: b4ids.map((h) => b4all[h] ?? 0) },
];
const lib = Object.fromEntries(tsv("B4_ALL_custom_headline_libmatch.tsv").map((r) => [r.half_id, r]));
const libChanges = Object.values(lib).filter((r) => r.verdict_H === "structure changes").map((r) => r.half_id);
const fab = tsv("B4_EXC_fable_headline.tsv").filter((r) => r.flag === "sex").map((r) => Math.round(parseFloat(r.knn_pres_H_pct)));
const b4MinN = Math.min(...tsv("B4_EXC_custom_headline.tsv").filter((r) => r.status === "testable").map((r) => parseFloat(r.n_null)));

// B3 (version 2): AD - control, log2 change in share, six-class log-ratio, study as fixed covariate.
const corr = tsv("B3_corr_full.tsv").filter((r) => r.model === "clr");
const est = (src, cls) => +(parseFloat(corr.find((x) => x.source === src && x.cls === cls).estimate) / Math.LN2).toFixed(2);
const b3Cats = [["gaba", "exc", "GABA, exc"], ["gaba", "all", "GABA, ALL"], ["micro", "exc", "Microglia, exc"], ["micro", "all", "Microglia, ALL"]];
const b3Data = [["cus", "custom"], ["fab", "fable5.1"], ["cla", "ClawBio"]].map(([pre, name]) => ({ name, labels: b3Cats.map((c) => c[2]), values: b3Cats.map(([cls, pool]) => est(`${pre}_${pool}`, cls)) }));

// B2 (final): AD genes at FDR < 0.05 per cell type, each pool.
const de = { exc: tsv("B2_full_de_exc.tsv"), all: tsv("B2_full_de_all.tsv") };
const b2Classes = [["glutamatergic neuron", "Glut"], ["GABAergic interneuron", "GABA"], ["astrocyte", "Astro"], ["oligodendrocyte", "Oligo"], ["oligodendrocyte precursor cell", "OPC"], ["microglial cell", "Micro"], ["endothelial cell", "Endo†"], ["pericyte", "Peri†"]];
const nsig = (pool, cls) => {
	const r = de[pool].find((x) => x.class === cls);
	return r && r.n_sig !== "" ? Math.max(1, parseFloat(r.n_sig)) : null;
};
const b2Data = [["exc", "excGSE263468"], ["all", "ALL"]].map(([pool, name]) => ({ name, labels: b2Classes.map((c) => c[1]), values: b2Classes.map(([cls]) => nsig(pool, cls)) }));

// B5 (final): claims per study by verdict, registry rule.
const claims = tsv("B5_claims_full_data.tsv");
const papers = [["chia2025", "Chia 2025"], ["rodriguez", "Rodriguez-R. 2025"], ["estrella2026", "Estrella 2026"], ["farrell2025", "Farrell 2025"], ["grubman2019", "Grubman 2019"], ["nguyen2020", "Nguyen 2020"]];
const verdictsB5 = [["reproduced", "Reproduced"], ["direction_only", "Right direction"], ["not_reproduced", "Opposite sign"], ["untestable", "Untestable"]];
const b5Data = verdictsB5.map(([v, name]) => ({ name, labels: papers.map((p) => p[1]), values: papers.map(([k]) => claims.filter((r) => r.paper.startsWith(k) && r.verdict_registry === v).length) }));
const nRepro = claims.filter((r) => r.verdict_registry === "reproduced").length;
const nTested = claims.filter((r) => r.verdict_registry !== "untestable").length;

// Verdict matrix: the report's summary verdicts, with the reviewers' marks.
const FLAGS = [["sex", "Sex"], ["chemistry", "Chemistry"], ["region", "Region"], ["sort", "Sort"], ["apoe4", "APOE4"], ["age", "Age"], ["pmi", "PMI"], ["study", "Study left out"]];
const ANALYSES = [["B1", "structure"], ["B4", "clusters"], ["B3", "composition"], ["B2", "DE genes"], ["B5", "claims"]];
const POOLS = [["excGSE263468", "exc"], ["ALL", "ALL"]];
const verdict = {};
for (const [a] of ANALYSES) for (const r of tsv(`verdicts_${a}.tsv`)) verdict[`${a}|${r.pool}|${r.flag}`] = r;
const marks = new Set();
for (const r of tsv("review_notes.tsv")) marks.add(`${r.analysis}|${r.pool}|${r.flag}`);

const THEME = {
	name: "Track B findings",
	headFontFace: "Cambria",
	bodyFontFace: "Calibri",
	colors: { dk1: "1E2433", lt1: "FFFFFF", dk2: "4A5568", lt2: "F1F3F6", accent1: "0072B2", accent2: "E69F00", accent3: "009E73", accent4: "4B2E83", accent5: "7A68B0", accent6: "6F7883", hlink: "0072B2", folHlink: "4B2E83" },
};
const K = THEME.colors;
const TEAM = [K.accent1, K.accent2, K.accent3];
const CAT = {
	"no detectable effect": { code: "holds", fill: "CDE8C7", color: "1E5631" },
	matters: { code: "yes", fill: "F4A582", color: "7F1D0B" },
	"not separable": { code: "study", fill: "C9CED6", color: "2F3A4D" },
	"not assessable": { code: "n/a", fill: "ECEEF2", color: "6F7883" },
	candidate: { code: "cand.", fill: "FEE08B", color: "6B4E00" },
	"awaiting result": { code: "…", fill: "FFFFFF", color: "6F7883" },
	none: { code: "—", fill: "F7F7F8", color: "A0A7B3" },
};

// ---------- slide ----------
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Track B: what the five analyses show";
pres.author = "Mrinal Joshi";
const C = pres.SchemeColor;
const STAMP = fs.readFileSync(path.join(IN, "STAMP.txt"), "utf8").trim();

pres.defineSlideMaster({
	title: "FINDINGS",
	background: { color: "FFFFFF" },
	objects: [
		{ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.22, w: 12.33, h: 0.55, fontSize: 26, bold: true, color: C.text1, valign: "middle", margin: 0 }, text: "" } },
		{ placeholder: { options: { name: "body", type: "body", x: 0.5, y: 0.78, w: 12.33, h: 0.36, fontSize: 13, color: C.text2, valign: "top", margin: 0 }, text: "" } },
		{ text: { text: `Not blind: the teams' own post-QC objects, labels, clusters and embeddings. Donors are the replicates; every analysis independently reviewed, corrections applied. ${STAMP}`, options: { x: 0.5, y: 7.0, w: 12.33, h: 0.32, fontSize: 9, italic: true, color: C.text2, margin: 0, valign: "top" } } },
	],
});
pres.addSection({ title: "Findings" });
const s = pres.addSlide({ masterName: "FINDINGS", sectionTitle: "Findings" });
s.addText("Metadata sensitivity (Track B): what the five analyses show", { placeholder: "title" });
s.addText("No flag robustly changes an AD finding; every “matters” traced to study, technology, cell type or region-specific neurons. Only large effects detectable.", { placeholder: "body" });

// team colour key for panels 1, 3
s.addText(
	[
		{ text: "Teams: ", options: { color: K.dk2, bold: true } },
		...TEAMS.flatMap(([name], k) => [{ text: "\u25A0 ", options: { color: TEAM[k] } }, { text: name + "   ", options: { color: K.dk1 } }]),
	],
	{ x: 9.3, y: 1.14, w: 3.53, h: 0.22, fontSize: 10, margin: 0, align: "right", isTextBox: true, objectName: "Team key" },
);

const axis = { catAxisLabelColor: K.dk1, valAxisLabelColor: K.dk2, catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", catAxisLabelFontSize: 9, valAxisLabelFontSize: 9 };
const grid = () => ({ valGridLine: { color: "D5D9E0", size: 0.5 }, catGridLine: { style: "none" } });

const PW = (12.33 - 4 * 0.18) / 5, PY = 1.42, PH = 2.55;
const panels = [
	{
		id: "B1", title: "Structure: donor, not disease",
		chart: (x, y, w, h) => s.addChart(pres.charts.BAR, b1Data, { x, y, w, h, objectName: "B1 chart", barDir: "bar", barGrouping: "clustered", barGapWidthPct: 40, chartColors: TEAM, catAxisOrientation: "maxMin", valAxisMinVal: 0, valAxisMaxVal: 25, valAxisMajorUnit: 5, valAxisLabelFormatCode: "0", showLegend: false, ...grid(), ...axis }),
		caption: "% embedding variance within cell class",
		key: "Donor 4–23%; AD 0.1–1.3%, kept only by custom's lighter integration; sex no variance.",
	},
	{
		id: "B4", title: "Clusters: hold, except region and chemistry",
		chart: (x, y, w, h) => s.addChart(pres.charts.BAR, b4Data, { x, y, w, h, objectName: "B4 chart", barDir: "bar", barGrouping: "clustered", barGapWidthPct: 25, chartColors: [K.accent1, "86BFE0"], catAxisOrientation: "maxMin", catAxisLabelFrequency: 1, valAxisMinVal: 0, valAxisMaxVal: 100, valAxisMajorUnit: 50, valAxisLabelFormatCode: "0", showLegend: false, ...grid(), ...axis, catAxisLabelFontSize: 8 }),
		caption: [{ text: "kNN preservation percentile: " }, { text: "\u25A0 exc ", options: { color: K.accent1 } }, { text: "\u25A0 ALL", options: { color: "86BFE0" } }],
		key: `Donor flags hold in both pools (fable5.1 sex too). ALL: ${libChanges.length} library halves change: region-specific neurons, Drop-seq.`,
	},
	{
		id: "B3", title: "Composition: fewer GABA, more microglia",
		chart: (x, y, w, h) => s.addChart(pres.charts.BAR, b3Data, { x, y, w, h, objectName: "B3 chart", barDir: "bar", barGrouping: "clustered", barGapWidthPct: 40, chartColors: TEAM, catAxisOrientation: "maxMin", catAxisLabelPos: "low", valAxisMinVal: -1.2, valAxisMaxVal: 1.2, valAxisMajorUnit: 0.6, valAxisLabelFormatCode: "0.0", showLegend: false, ...grid(), ...axis }),
		caption: "AD − control, log2 share change",
		key: "q ≤ 0.034 with every team's labels; not established across studies. No flag changes it.",
	},
	{
		id: "B2", title: "DE genes: AD signal survives every flag",
		chart: (x, y, w, h) => s.addChart(pres.charts.BAR, b2Data, { x, y, w, h, objectName: "B2 chart", barDir: "col", barGrouping: "clustered", barGapWidthPct: 30, chartColors: [K.dk2, "A8B2C1"], catAxisLabelFrequency: 1, valAxisLogScaleBase: 10, valAxisMinVal: 1, valAxisMaxVal: 10000, valAxisLabelFormatCode: "#,##0", showLegend: false, ...grid(), ...axis, catAxisLabelFontSize: 8, catAxisLabelRotate: 0 }),
		caption: [{ text: "AD genes, FDR < 0.05 (log): " }, { text: "\u25A0 exc ", options: { color: K.dk2 } }, { text: "\u25A0 ALL", options: { color: "A8B2C1" } }],
		key: "No flag changes the AD genes; one OPC call per pool is chance. † mostly one sorted study.",
	},
	{
		id: "B5", title: "Claims: too few donors to split",
		chart: (x, y, w, h) => s.addChart(pres.charts.BAR, b5Data, { x, y, w, h, objectName: "B5 chart", barDir: "bar", barGrouping: "stacked", barGapWidthPct: 35, chartColors: [K.accent4, K.accent5, "B5523B", K.accent6], catAxisOrientation: "maxMin", catAxisLabelFrequency: 1, valAxisHidden: true, valAxisMaxVal: 14, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showValue: true, dataLabelPosition: "ctr", dataLabelFormatCode: "0;;;", dataLabelColor: "FFFFFF", dataLabelFontSize: 9, dataLabelFontBold: true, showLegend: true, legendPos: "b", legendFontSize: 8, ...axis }),
		caption: `${nRepro} of ${nTested} testable claims reproduce`,
		key: "9 of the 10 come from ~4-donor groups; 3 Chia claims partly tissue (striatal) artefact.",
	},
];
panels.forEach((p, i) => {
	const x = 0.5 + i * (PW + 0.18);
	s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: PY, w: PW, h: PH, rectRadius: 0.07, fill: { color: C.background2 }, line: { type: "none" }, objectName: `${p.id} panel` });
	s.addShape(pres.shapes.OVAL, { x: x + 0.1, y: PY + 0.1, w: 0.34, h: 0.34, fill: { color: C.accent4 }, line: { type: "none" }, objectName: `${p.id} badge` });
	s.addText(p.id, { x: x + 0.1, y: PY + 0.1, w: 0.34, h: 0.34, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 10, bold: true, color: C.background1 });
	s.addText(p.title, { x: x + 0.5, y: PY + 0.06, w: PW - 0.58, h: 0.44, isTextBox: true, margin: 0, valign: "middle", fontSize: 11, bold: true, color: C.text1, fontFace: THEME.headFontFace });
	s.addText(p.caption, { x: x + 0.1, y: PY + 0.52, w: PW - 0.2, h: 0.2, isTextBox: true, margin: 0, valign: "top", fontSize: 9, italic: true, color: C.text2 });
	p.chart(x + 0.04, PY + 0.72, PW - 0.08, 1.33);
	s.addText(p.key, { x: x + 0.1, y: PY + 2.07, w: PW - 0.2, h: 0.46, isTextBox: true, margin: 0, valign: "top", fontSize: 9.5, color: C.text1 });
});

// verdict matrix
const MX = 0.5, MY = 4.12, LW = 1.15, CW = 0.62, RH = 0.25;
const hcell = (text, extra = {}) => ({ text, options: { align: "center", fill: { color: "FFFFFF" }, color: K.dk1, bold: true, ...extra } });
const head1 = [hcell("")];
for (const [a, name] of ANALYSES) head1.push(hcell(`${a} ${name}`, { colspan: 2 }));
const head2 = [hcell("Flag", { align: "left" })];
for (const _ of ANALYSES) for (const [, pl] of POOLS) head2.push(hcell(pl, { bold: false, italic: true, color: K.dk2 }));
const rows = [head1, head2];
let dagger = 0;
for (const [f, fname] of FLAGS) {
	const row = [{ text: fname, options: { bold: true, color: K.dk1, fill: { color: "FFFFFF" } } }];
	for (const [a] of ANALYSES) {
		for (const [pool] of POOLS) {
			const v = verdict[`${a}|${pool}|${f}`];
			const cat = v ? CAT[v.category] || CAT.none : CAT.none;
			const marked = v && (marks.has(`${a}|${pool}|${f}`) || marks.has(`${a}|${pool}|*`));
			if (marked) dagger++;
			row.push({ text: cat.code + (marked ? " †" : ""), options: { align: "center", fill: { color: cat.fill }, color: cat.color, bold: cat.code === "yes" } });
		}
	}
	rows.push(row);
}
s.addTable(rows, { x: MX, y: MY, w: LW + 10 * CW, colW: [LW, ...Array(10).fill(CW)], rowH: Array(rows.length).fill(RH), fontSize: 9, fontFace: "Calibri", margin: 0.02, valign: "middle", border: { type: "solid", pt: 0.75, color: "FFFFFF" }, objectName: "Verdict matrix" });

// right box: legend, candidates, caveats
const BX = MX + LW + 10 * CW + 0.3, BW = 12.83 - BX, BY = MY, BH = rows.length * RH;
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: BX, y: BY, w: BW, h: BH, rectRadius: 0.06, fill: { color: C.background1 }, line: { color: "C9CED6", width: 0.75 }, objectName: "Notes box" });
const legend = [["holds", "no detectable effect"], ["yes", "changes it (B1: structures data)"], ["study", "not separable from study"], ["n/a", "not assessable"], ["cand.", "candidate, fails a check"], ["…", "still running"], ["—", "claims are per study"]];
const used = new Set(rows.slice(2).flatMap((r) => r.slice(1).map((c) => c.text.replace(" †", ""))));
const lg = legend.filter(([code]) => used.has(code)).flatMap(([code, txt], k) => {
	const c = Object.values(CAT).find((x) => x.code === code);
	return [{ text: ` ${code} `, options: { fill: { color: c.fill }, color: c.color, highlight: c.fill, bold: true } }, { text: ` ${txt}`, options: { color: K.dk1, breakLine: k % 2 === 1 } }, ...(k % 2 === 0 ? [{ text: "   " }] : [])];
});
s.addText([{ text: "Matrix key  ", options: { bold: true, color: C.accent4, breakLine: true } }, ...lg, { text: "   † a reviewer's caveat on that cell", options: { color: K.dk2, italic: true } }], { x: BX + 0.15, y: BY + 0.06, w: BW - 0.3, h: 1.0, fontSize: 9, margin: 0, valign: "top", isTextBox: true, objectName: "Matrix key" });
s.addText(
	[
		{ text: "Candidates and caveats", options: { bold: true, color: C.accent4, breakLine: true } },
		{ text: "Lamp5 interneurons: not a gain; relative sparing at most, label-dependent.", options: { bullet: { indent: 10 }, breakLine: true } },
		{ text: "GFAP-high astrocytes: candidate only; same donors in two teams, shrinks under checks.", options: { bullet: { indent: 10 }, breakLine: true } },
		{ text: "GSE327289's “microglia” are perivascular macrophages; chemistry effects are Drop-seq vs 10x.", options: { bullet: { indent: 10 }, breakLine: true } },
		{ text: "Power: a flag was detectable only if it nearly reversed a finding (composition ≥ 1.2–3 log2).", options: { bullet: { indent: 10 } } },
	],
	{ x: BX + 0.15, y: BY + 1.12, w: BW - 0.3, h: BH - 1.16, fontSize: 9.5, color: C.text1, margin: 0, valign: "top", isTextBox: true, objectName: "Candidates" },
);

s.addNotes(
	[
		"Built by analyses/slides/build_findings_final.js from snapshots in analyses/slides/inputs_final/ (see SOURCES.md there).",
		"Panels: B1 covariate_ranking_wide.tsv; B4 tables/EXC_*/headline.tsv (knn_pres_H_pct); B3 corr_full.tsv (v2, natural log converted to log2); B2 full_de_<pool>.tsv (final); B5 claims_full_data_v2.tsv (registry rule).",
		"Matrix: the report's summary verdicts (analyses/report/build/verdicts/B*.tsv) and reviewer marks (analyses/report/scripts/review_notes.tsv).",
		`${dagger} matrix cells carry a reviewer's caveat (†).`,
	].join("\n"),
);

(async () => {
	await pres.writeFile({ fileName: OUT });
	await applyTheme(OUT, THEME);
	console.log("wrote", OUT, "| B4 lib changes", libChanges.join(","), "min exc subsets", b4MinN, "| daggers", dagger);
})();
