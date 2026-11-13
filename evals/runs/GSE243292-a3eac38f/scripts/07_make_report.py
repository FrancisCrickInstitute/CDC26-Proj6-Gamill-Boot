"""Build report.html: one self-contained HTML file (figures embedded as base64) from the saved tables/figures/logs."""
import base64, html, datetime
from pathlib import Path
import pandas as pd

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
T, F = OUT / "tables", OUT / "figures"

def img(rel, cap, w=100):
    p = F / rel
    if not p.exists():
        return "<p class=miss>[missing figure " + html.escape(rel) + "]</p>"
    b = base64.b64encode(p.read_bytes()).decode()
    return ("<figure><img style=\"max-width:" + str(w) + "%\" src=\"data:image/png;base64," + b + "\"><figcaption>" + cap +
            " <span class=src>[figures/" + html.escape(rel) + "]</span></figcaption></figure>")

def tab(name, cap, index=True, round_=3, maxrows=60):
    p = T / name
    if not p.exists():
        return "<p class=miss>[missing table " + html.escape(name) + "]</p>"
    df = pd.read_csv(p, index_col=0 if index else None)
    df = df.round(round_) if round_ is not None else df
    return ("<div class=tw><p class=cap>" + cap + " <span class=src>[tables/" + html.escape(name) + "]</span></p>" +
            df.head(maxrows).to_html(classes="t", border=0, na_rep="") + "</div>")

def versions():
    want = ["scanpy", "anndata", "numpy", "scipy", "pandas", "scikit-learn", "harmonypy", "celltypist", "scib-metrics", "leidenalg",
            "igraph", "umap-learn", "scikit-misc", "scikit-image", "numba", "jax", "matplotlib", "seaborn"]
    rows = []
    for line in (OUT / "env/python_requirements.lock.txt").read_text().splitlines():
        if "==" in line:
            k, v = line.split("==", 1)
            if k.lower() in want: rows.append(("Python", k, v))
    r = pd.read_csv(OUT / "env/R_packages.lock.tsv", sep="\t")
    for k in ["scDblFinder", "SingleCellExperiment", "scran", "scuttle", "rhdf5", "BiocParallel", "anndataR"]:
        v = r.loc[r.Package == k, "Version"]
        if len(v): rows.append(("R (Bioc 3.23, R 4.6.0)", k, v.iloc[0]))
    return pd.DataFrame(rows, columns=["language", "package", "version"]).to_html(classes="t", border=0, index=False)

flow = pd.read_csv(T / "06_nuclei_flow_per_sample.csv", index_col=0)
ct = pd.read_csv(T / "06_nuclei_per_sample_by_cell_type.csv", index_col=0)
tot = ct.sum().astype(int)
prop = (ct.div(ct.sum(1), axis=0) * 100).round(1)
ss = pd.read_csv(T / "sample_sheet.csv", index_col=0)
prop.insert(0, "condition", ss["condition"])
prop_cond = prop.groupby("condition").median().round(1)
scib = pd.read_csv(T / "04_scib_metrics_unscaled_pass2.csv", index_col=0)
N_FINAL = int(flow["final_annotated"].sum()); N_LOAD = int(flow["loaded"].sum())
NOW = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
BC_U, BC_H = float(scib.loc["X_pca", "Batch correction"]), float(scib.loc["X_pca_harmony", "Batch correction"])
BIO_U, BIO_H = float(scib.loc["X_pca", "Bio conservation"]), float(scib.loc["X_pca_harmony", "Bio conservation"])
OLI_MIN, OLI_MAX = prop["Oli"].min(), prop["Oli"].max()
MAXFRAC = 100 * pd.read_csv(T / "04_cluster_sample_dominance_harmony_pass2.csv", index_col=0)["max_sample_frac"].max()

CSS = """
body{font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;max-width:1150px;margin:0 auto;padding:16px 24px;color:#1d1d1f;background:#fff;line-height:1.5}
h1{font-size:1.7em;border-bottom:3px solid #2c5f8a;padding-bottom:6px} h2{color:#2c5f8a;margin-top:2em;border-bottom:1px solid #ccd;padding-bottom:3px}
h3{color:#333;margin-top:1.4em} .t{border-collapse:collapse;font-size:12px;margin:6px 0 14px} .t th,.t td{border:1px solid #ddd;padding:3px 6px;text-align:right}
.t th{background:#eef3f8} .tw{overflow-x:auto} figure{margin:14px 0;text-align:center} figure img{border:1px solid #eee}
figcaption,.cap{font-size:12.5px;color:#444;text-align:left} .src{color:#888;font-size:11px} .box{background:#f5f8fb;border-left:4px solid #2c5f8a;padding:8px 14px;margin:10px 0}
.warn{background:#fff7e6;border-left:4px solid #e0a020;padding:8px 14px;margin:10px 0} .posthoc{background:#fbeff2;border-left:4px solid #b03060;padding:8px 14px;margin:10px 0}
.miss{color:#b00} td.l,th.l{text-align:left} ul li{margin:2px 0} code{background:#f2f2f2;padding:1px 4px;border-radius:3px;font-size:90%}
"""
S = []
S.append("<!doctype html><html><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\"><title>GSE243292 snRNA-seq re-analysis</title><style>" + CSS + "</style></head><body>")
S.append("<h1>GSE243292: snRNA-seq re-analysis of human DLPFC across amyloid/tau pathology</h1>")
S.append("<p><b>Scope:</b> raw counts to QC, normalisation, integration, clustering and cell-type annotation (stops before biological questions / DE). "
         "<b>Workflow:</b> scrnaseq-best-practices skill (skills_fable5.1), references 00-06. <b>Generated:</b> " + NOW +
         ". <b>Output root:</b> <code>" + str(OUT) + "</code>. Full step-by-step record: <code>actions_reasons_log.txt</code>.</p>")

# 1 Summary
S.append("<h2>1. Summary</h2><div class=box><ul>"
 "<li>15 donors (A-T- n=2, A+T- n=5, A+T+ n=8), single-nucleus RNA-seq of dorsolateral prefrontal cortex, 10x 3prime, one library per donor. "
 "Input was the authors <i>post-QC</i> count matrix (" + f"{N_LOAD:,}" + " nuclei x 26,423 genes); author cell-type labels were held out.</li>"
 "<li>QC: per-capture doublet detection (scDblFinder, corroborated by Scrublet) and per-sample MAD outlier flags; artefact clusters removed after inspection. "
 "<b>" + f"{N_FINAL:,}" + " nuclei</b> retained (" + f"{100*N_FINAL/N_LOAD:.1f}" + "%).</li>"
 "<li>A clear donor effect in the unintegrated embedding (one cluster 92% from one donor; neighbourhood sample diversity 4.2 of 15) was corrected with Harmony "
 "(batch = sample). scib-metrics: batch-correction score " + f"{BC_U:.3f}" + " to " + f"{BC_H:.3f}" +
 " with biological conservation unchanged (" + f"{BIO_U:.3f}" + " vs " + f"{BIO_H:.3f}" + ").</li>"
 "<li>Leiden (res 1.0) on the Harmony graph gave 24 clusters, annotated by manual curation of canonical markers plus two independent CellTypist references "
 "(human DLPFC, Ma et al. 2022; human MTG, Allen). Final labels: <b>8 major cell types and 23 subtypes</b>: " +
 ", ".join(k + " " + f"{v:,}" for k, v in tot.items()) + ".</li>"
 "<li>Labels are robust to Leiden seed (88-96% subtype-label agreement) and nest cleanly across resolutions (purity &gt;99.5%). "
 "A post-hoc check against the held-out author labels (done only after labels were frozen) shows 99.6% agreement on shared major types.</li>"
 "<li>Main caveats: no raw droplets (no cell calling / ambient correction possible), very low depth (median ~1.1k UMIs), only 2 control donors, genotype partly confounded "
 "with pathology, no sex/age/PMI metadata, and large between-donor differences in grey/white-matter composition (oligodendrocyte fraction " + f"{OLI_MIN:.0f}-{OLI_MAX:.0f}" + "% of nuclei per donor).</li></ul></div>")

# 2 Data and design
S.append("<h2>2. Data and design</h2><p>Source: <code>data/GSE243292/GSE243292_ADsnRNAseq_GEO.h5ad.gz</code> (integer UMI counts; Cell Ranger 3.0.2 with intronic reads, GRCh38). "
         "Only the full object was used; the microglia and astrocyte sub-objects and the authors <code>final_celltype</code> column were not used for any decision "
         "(labels stored separately in <code>tables/heldout_author_labels_DO_NOT_USE_for_analysis.csv</code>).</p>")
S.append(tab("sample_sheet.csv", "Sample sheet (one library per donor; capture = sample = donor)."))
S.append(tab("design_condition_by_apoe_trem2.csv", "Design: AT pathology group by APOE / TREM2 genotype (number of donors)."))
S.append("<div class=warn><b>Design caveats.</b> A-T- has only 2 donors (both APOE E3/E3, TREM2 WT); every TREM2 R47H and APOE E4/E4 donor is in an amyloid-positive group, "
         "so genotype and pathology are partly confounded. No sex, age, PMI, RIN or processing-batch metadata are available, so these cannot be checked or adjusted. "
         "Library (barcode suffix) codes (C, I, T, A) may indicate processing groups; they coincide with donors and cannot be separated from them.</div>")

# 3 QC
S.append("<h2>3. Quality control</h2><p>The deposited matrix was already filtered by the authors (200-4000 genes, &lt;5% mito; visible as a hard cap at 3,999 genes). "
         "Re-applying QC therefore removes only what remains. Order followed the skill: per-capture doublet scoring before outlier filtering; flag, inspect, then remove.</p>")
S.append(img("01_load/qc_violins_per_sample_loaded.png", "QC metrics per donor at load (coloured by AT group)."))
S.append(img("01_load/qc_scatter_counts_genes_mito.png", "Total counts vs genes (log-log) coloured by % mito; histogram of genes per nucleus shows the authors 4,000-gene cap.", 85))
S.append("<h3>Doublets</h3><p>scDblFinder 1.26.9 per capture, <code>dbr.per1k = 0.008</code> (10x standard chemistry), cluster-based artificial doublets, seed 0. "
         "Scrublet (scanpy, per capture, expected rate 0.008 x n/1000) as a second opinion: 90% of Scrublet calls are also scDblFinder calls; Scrublet auto-threshold failed "
         "to separate modes in 3 donors (S02, S04, S12). scDblFinder doublets (12,635; 5.6-12.7% per donor) were removed.</p>")
S.append(img("02_qc/doublet_score_distributions.png", "Doublet score distributions (scDblFinder, Scrublet) and library size by scDblFinder class."))
S.append("<h3>Outlier flags (per sample, MAD)</h3><p>5 MADs (both sides) on log1p total counts, log1p genes and top-20-gene fraction; mito flagged if &gt;3 MADs above the sample median and &gt;1% (nuclei floor).</p>")
S.append(img("02_qc/qc_violins_with_mad_thresholds.png", "Per-sample distributions with MAD thresholds (red)."))
S.append(tab("02b_qc_mad_thresholds_per_sample.csv", "Per-sample thresholds and number of nuclei flagged per metric.", index=False))
S.append("<div class=box><b>Decision: mito-only flags were kept, not removed.</b> Sample medians of mito % are 0.5-2.2%, so the 3-MAD rule gave cut-offs of 1.2-4.7% "
         "and would have removed 11,515 nuclei (9.4%) that were all below the authors 5% cap. After clustering, flagged nuclei were 10-25% of each neuronal cluster but 2-9% of glial clusters: "
         "the flag tracks cell type (neurons carry more mitochondrial reads), so removing them would bias composition. Flag retained in <code>obs[&quot;qcflag_pct_counts_mt&quot;]</code>. "
         "Nuclei flagged on counts, genes or top-20 fraction were removed.</div>")
S.append(img("02_qc/flagged_pct_per_sample.png", "Percent of nuclei flagged per donor.", 85))
S.append(tab("06_nuclei_flow_per_sample.csv", "Nuclei per donor at each step (loaded; scDblFinder doublets; after doublet + non-mito QC removal; after removing the pass-1 artefact cluster; final after removing the pass-2 artefact cluster)."))
S.append("<p><b>Not possible with these inputs:</b> re-calling cells (EmptyDrops) and droplet-based ambient-RNA correction (CellBender/SoupX) need the raw barcode matrices, which were not deposited. "
         "Nuclei data typically carry substantial ambient RNA, so marker-level and DE results should check for ambient-prone genes (e.g. neuronal transcripts in glia).</p>")

# 4 Processing
S.append("<h2>4. Normalisation, features, PCA</h2><ul>"
 "<li>Genes detected in &ge;20 nuclei kept (24,271 of 26,423). Raw counts kept in <code>layers[&quot;counts&quot;]</code> throughout.</li>"
 "<li>2,000 HVGs: <code>seurat_v3</code> on raw counts with <code>batch_key=&quot;sample&quot;</code>; MT-, ribosomal, haemoglobin genes and MALAT1 excluded from the HVG set only "
 "(7 MT genes, MALAT1, HBA1/HBA2/HBB were among the candidates).</li>"
 "<li>Shifted log: <code>normalize_total(target_sum=None)</code> (median depth 1,129) + <code>log1p</code> in <code>layers[&quot;lognorm&quot;]</code>. No covariate regression.</li>"
 "<li>Cell-cycle scored (Tirosh 2016 lists) as a diagnostic only: in post-mitotic tissue at ~1k UMIs the phase calls are noise; not regressed.</li>"
 "<li>HVGs z-scored with clipping at 10; PCA 50 components (arpack, seed 0); 30 used for the graph (k=15). UMAP (min_dist 0.5) for display only.</li></ul>")
S.append(img("03_unintegrated_pass2/pca_variance_ratio.png", "PCA variance ratio (30 PCs used).", 55))
S.append(img("03_unintegrated_pass2/pc_covariate_correlation.png", "Leading PCs vs technical covariates and donor (R2_sample). PC1 correlates with depth (r = 0.71) because it separates neurons (median 2-4k UMIs per nucleus) from glia (~0.8k); depth is confounded with cell class here, so it was not regressed (skill ref 03). Among PCs 1-20, mito correlates at most |r| = 0.28 and donor explains at most 27% of a PC (both PC18; PC1 13%), consistent with the donor effect handled by Harmony.", 70))

# 5 Integration
S.append("<h2>5. Integration</h2><p>Unintegrated data were examined first (skill ref 05). Cluster x donor tables and a kNN donor-diversity score "
         "(inverse Simpson of donor labels among 30 nearest neighbours; 1 = one donor, 15 = perfect mixing) showed a donor effect: median 4.2; one cluster was 92% from donor S03. "
         "Design is simple (one lab, one chemistry, one library per donor) so Harmony on PCA with <code>sample</code> as batch key was used (harmonypy 2.1.0; theta 2, sigma 0.1, seed 0). "
         "AT group was never used as batch. scVI was not run (not needed for this design).</p>")
S.append(tab("04_scib_metrics_unscaled_pass2.csv", "scib-metrics 0.6.2 (unscaled), 40,000-nucleus random subsample, labels = CellTypist PFC per-nucleus labels, batch = sample."))
S.append(tab("04_knn_inverse_simpson_pass2.csv", "kNN inverse-Simpson diversity of donor labels (higher = better mixing) and of CellTypist labels (should stay low)."))
S.append(img("04_integration_pass2/X_umap_unint_unint_meta_labels.png", "Unintegrated UMAP by donor, AT group, CellTypist PFC and MTG labels."))
S.append(img("04_integration_pass2/X_umap_harmony_harmony_meta_labels.png", "Harmony UMAP by donor, AT group, CellTypist PFC and MTG labels."))
S.append(img("04_integration_pass2/cluster_sample_composition_unint.png", "Donor composition of unintegrated Leiden r1.0 clusters.", 85))
S.append(img("04_integration_pass2/cluster_sample_composition_harmony.png", "Donor composition of Harmony Leiden r1.0 clusters (max single-donor fraction " + f"{MAXFRAC:.0f}" + "%).", 85))
S.append("<p>Over-correction check: every Harmony cluster contains nuclei from all three AT groups and label diversity in neighbourhoods is unchanged; biological conservation score is unchanged. "
         "Harmony is used only for the graph, clustering and UMAP; all expression values remain uncorrected.</p>")

# 6 Clustering and annotation
S.append("<h2>6. Clustering and annotation</h2><p>Leiden (igraph, n_iterations 2) at resolutions 0.2/0.5/1.0/2.0 on the Harmony kNN graph. Resolution 1.0 (24 clusters) was chosen: "
         "it separates the canonical cortical subclasses (layer-specific excitatory groups; PVALB, Chandelier, SST, VIP/ADARB2, LAMP5 interneurons), whereas 0.2/0.5 merge them "
         "and 2.0 splits oligodendrocytes and excitatory neurons without new canonical markers.</p>"
         "<p>Annotation evidence per cluster: (i) canonical markers <b>[prior knowledge]</b> as dot plots and module scores; (ii) CellTypist 1.7.1 per-nucleus predictions with two independent "
         "external references <b>[prior knowledge / external]</b>: Adult_Human_PrefrontalCortex (Ma et al. 2022) and Adult_Human_MTG (Allen Institute), summarised as majority labels per cluster; "
         "(iii) Wilcoxon-ranked genes per cluster (ranking only; p-values not used as evidence due to double dipping); (iv) QC overlays (doublet score, depth, mito flag, donor spread).</p>")
S.append("<div class=box><b>Artefact clusters removed.</b> Pass 1: a 92-nucleus cluster (one donor; mixed endothelial/oligodendrocyte/neuronal labels; CellTypist confidence 0.08; highest doublet score) "
         "was removed and HVG selection, PCA, Harmony and clustering re-run (pass 2). Pass 2: a 53-nucleus cluster (mixed oligodendrocyte/astrocyte labels; highest doublet score; 13% Scrublet calls; 2 donors) "
         "was removed at annotation without a further re-run (0.05% of nuclei; recorded as a shortcut).</div>")
S.append(img("05_annotation_pass2_r1.0/dotplot__canonical_markers.png", "Canonical marker dot plot by Harmony Leiden r1.0 cluster (pass 2), scaled per gene."))
S.append(img("05_annotation_pass2_r1.0/cluster_module_scores.png", "Mean canonical module scores per cluster (z across clusters).", 70))
S.append(tab("06_cluster_to_label_map_final.csv", "Final cluster to label map with Cell Ontology terms, evidence and top-ranked genes (ranking only).", maxrows=40))
S.append(img("06_final_annotation/umap_cell_type.png", "Final major cell types (Harmony UMAP; display only).", 70))
S.append(img("06_final_annotation/umap_cell_subtype.png", "Final subtypes (Harmony UMAP; display only).", 80))
S.append(img("06_final_annotation/dotplot__canonical_markers_by_subtype.png", "Canonical markers by final subtype."))
S.append(img("06_final_annotation/dotplot__top3_ranked_genes_by_subtype.png", "Top 3 data-ranked genes per subtype (ranking only)."))
S.append("<h3>Robustness</h3>")
S.append(tab("06_cluster_stability_seeds.csv", "Leiden r1.0 re-run with seeds 1-3 vs seed 0: cluster ARI and agreement of the subtype label implied by the new clusters.", index=False))
S.append(tab("06_resolution_purity_vs_cell_type.csv", "Purity of clusters at other resolutions with respect to final major cell types.", index=False))
S.append(img("06_final_annotation/umap_qc.png", "QC overlays on the final embedding (depth, mito %, doublet score, mito flag).", 80))
S.append("<h3>Composition per donor (descriptive)</h3>")
S.append(tab("06_nuclei_per_sample_by_cell_type.csv", "Nuclei per donor per major cell type.", round_=None))
S.append("<div class=tw><p class=cap>Median percentage of nuclei per major cell type by AT group (descriptive only; not a differential-abundance test).</p>" + prop_cond.to_html(classes="t", border=0) + "</div>")
S.append(img("06_final_annotation/composition_per_sample_cell_type.png", "Cell-type composition per donor.", 85))
S.append("<div class=warn><b>Composition is dominated by dissection, not pathology.</b> Oligodendrocyte fraction ranges from " + f"{OLI_MIN:.0f}% to {OLI_MAX:.0f}%" + " between donors (S03-S05 are grey-matter rich), "
         "so any composition or pseudobulk comparison must account for grey/white-matter content (e.g. compositional methods, per-cell-type pseudobulk, and sensitivity analyses). "
         "Microglia numbers are low in some donors (S02: 23 nuclei), which limits microglia-level inference for that donor.</div>")

# 7 Post-hoc
S.append("<h2>7. Post-hoc concordance with held-out author labels</h2><div class=posthoc>This comparison was run only <b>after</b> the curated labels were frozen and was not used "
         "for any QC, clustering or annotation decision. Author labels are a published derived result.</div>")
S.append(tab("07_POSTHOC_concordance_vs_author_labels.csv", "Counts: this analysis (rows) vs authors final_celltype (columns).", round_=None))
S.append("<p>Agreement on the shared major types is 99.6% (ARI 0.983). The one systematic difference: the 452 nuclei annotated here as <b>Pericyte/VLMC</b> (PDGFRB, DCN, LAMA2, ATP1A2; "
         "CellTypist PC/VLMC) are labelled oligodendrocytes in the author labels.</p>")

# 8 Decisions
dec = [("Input", "Authors post-QC matrix; author labels held out", "Only object with counts; user constraint on derived results"),
       ("Cell calling / ambient", "Not performed", "No raw droplet matrices deposited"),
       ("Doublets", "scDblFinder per capture, dbr.per1k 0.008, removed; Scrublet second opinion", "Skill default; 90% Scrublet overlap"),
       ("Outlier QC", "5 MAD on counts/genes/top-20 per sample: removed", "Skill default, per-sample thresholds"),
       ("Mito", "3 MAD &amp; &gt;1% flag kept, not removed", "Flag tracks neurons; would remove 9.4% below authors cap"),
       ("Normalisation", "Shifted log, median depth", "Ahlmann-Eltze and Huber 2023"),
       ("HVGs", "2000 seurat_v3 per sample on counts; technical genes excluded from HVG set", "Skill ref 03"),
       ("PCs / k", "50 computed, 30 used; k=15", "Skill ref 04"),
       ("Integration", "Harmony on sample", "Donor effect present; simple design; scib improved without bio loss"),
       ("Resolution", "Leiden 1.0 on Harmony graph", "Resolves canonical subclasses; stable to seeds"),
       ("Annotation", "Manual curation: canonical markers + CellTypist PFC + MTG", "Skill ref 06"),
       ("Artefact clusters", "92 nuclei (re-run) and 53 nuclei (no re-run) removed", "Mixed lineages, high doublet scores, few donors")]
S.append("<h2>8. Key decisions</h2>" + pd.DataFrame(dec, columns=["step", "decision", "reason"]).to_html(classes="t", border=0, index=False, escape=False))
S.append("<p>Failures and reruns (all in <code>actions_reasons_log.txt</code>): library-ID parsing fix (stage 1); HDF5 index-name fix (scDblFinder); scikit-image added for Scrublet; "
         "umap-learn pinned to 0.5.12 (0.6.0 incompatible with scanpy 1.12.5); scanpy dot-plot error in an evidence plot; submit-wrapper fix. Shortcuts: scib-metrics on a 40k subsample; "
         "second artefact cluster removed without re-run.</p>")

# 9 Limitations
S.append("<h2>9. Limitations</h2><ul>"
 "<li>Starting point is the authors filtered matrix: their thresholds (200-4000 genes, &lt;5% mito) are baked in, including the 4,000-gene cap that may remove large neurons and some doublets.</li>"
 "<li>No empty-droplet or ambient-RNA correction possible; nuclei data usually contain ambient transcripts, so marker and DE work must flag ambient-prone genes.</li>"
 "<li>Low sequencing depth (median ~1.1k UMIs, ~800 genes per nucleus) limits subtype resolution and the detection of lowly expressed genes.</li>"
 "<li>Small cohort: 2 A-T- donors only; genotype (APOE, TREM2) partly confounded with AT group; no sex/age/PMI covariates; donor = library = capture so technical and biological donor effects cannot be separated.</li>"
 "<li>Large dissection differences in white-matter content across donors.</li>"
 "<li>Subtype names are descriptive (marker-based); the two astrocyte and two oligodendrocyte groups may be states or gradients rather than distinct types. Rare populations "
 "(e.g. perivascular macrophages, T cells, SMCs) are within larger clusters and were not resolved at this depth.</li>"
 "<li>Cluster validity was assessed by stability and marker consistency, not by formal significance (scSHC) or count splitting.</li></ul>")

# 10 Conclusions
S.append("<h2>10. Conclusions and next steps</h2><p>The dataset yields a clean, well-mixed atlas of " + f"{N_FINAL:,}" + " nuclei from 15 donors with all major cortical cell classes and 23 subtypes, "
         "consistent across two independent references and robust to clustering seed. It is ready for biological questions. Recommended next steps (out of scope here): "
         "pseudobulk DE per cell type (sum counts per donor x cell type, edgeR QL / DESeq2; with only 2 A-T- donors, A+T+ vs A+T- or a pathology trend is better powered), "
         "with ambient, sex and stress-gene sanity checks; compositional analysis that accounts for white-matter content; and sub-clustering of microglia and astrocytes for disease-associated states.</p>")

# 11 Reproducibility
S.append("<h2>11. Reproducibility</h2><p>Container: <code>ghcr.io/franciscrickinstitute/babs-environments/bioconductor_docker:3.23-R-4.6.0-v1.14.0</code> via <code>env/R-4.6.0</code> launcher (Singularity), "
         "all jobs on SLURM (partition ncpu) through <code>scripts/submit.sh</code>. Python venv <code>env/.venv</code> (lock: <code>env/python_requirements.lock.txt</code>); R library "
         "<code>env/Rlib</code> (lock: <code>env/R_packages.lock.tsv</code>). Seed 0 everywhere (PCA, Harmony, Leiden, UMAP, Scrublet, scDblFinder RNG).</p>" + versions())
S.append("<p><b>Final object:</b> <code>objects/GSE243292_final_annotated.h5ad</code> (" + f"{N_FINAL:,}" + " x 24,271): <code>layers[&quot;counts&quot;]</code> raw UMIs, <code>layers[&quot;lognorm&quot;]</code> and <code>X</code> log-normalised; "
         "<code>obsm</code>: X_pca, X_pca_harmony, X_umap (Harmony); <code>obs</code>: sample, condition, apoe, trem2, QC metrics and flags, doublet scores, CellTypist labels/confidence, "
         "Leiden clusters, cell_class, cell_type, cell_subtype, cell_ontology. Scripts in <code>scripts/</code> (numbered by stage); logs in <code>logs/</code>.</p>")
S.append("</body></html>")
(OUT / "report.html").write_text("\n".join(S), encoding="utf-8")
print("WROTE report.html", round((OUT / "report.html").stat().st_size / 1e6, 2), "MB")
