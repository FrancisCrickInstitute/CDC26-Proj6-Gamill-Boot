#!/usr/bin/env python3
"""Flag lines in background.md that may reveal analysis methods or results.

Heuristic. Every flagged line needs a judgement: an instrument name or a cell
count is fine, an aligner name or a clustering resolution is not. Exit code is
1 when anything is flagged so that the check can gate a workflow.

    python check_leaks.py <slug>/background.md
"""
import argparse
import re
import sys
from pathlib import Path

TOOLS = [
    # alignment / quantification
    "cell ?ranger", "cellranger", "star(solo)?", "kallisto", "bustools", "salmon", "alevin",
    "hisat2?", "bowtie2?", "bwa(-mem2?)?", "minimap2", "subread", "featurecounts", "htseq",
    "rsem", "stringtie", "cufflinks", "tophat",
    # frameworks
    "seurat", "scanpy", "anndata", "scvi(-tools)?", "scanvi", "totalvi", "muon", "squidpy",
    "monocle ?3?", "bioconductor", "singlecellexperiment", "scran", "scater", "scuttle",
    # qc / doublets / ambient
    "scrublet", "doubletfinder", "scds", "scdblfinder", "cellbender", "soupx", "decontx",
    "fastqc", "multiqc", "fastp", "trimmomatic", "cutadapt", "trim galore",
    # normalisation / integration
    "sctransform", "harmony", "bbknn", "scanorama", "liger", "fastmnn", "mnn", "combat",
    "limma", "cca", "rpca",
    # clustering / embedding
    "leiden", "louvain", "umap", "t-?sne", "phate", "diffusion map", "paga", "pca",
    # de / stats
    "deseq2?", "edger", "mast", "wilcoxon", "mann.whitney", "glmgampoi", "nebula", "dreamlet",
    "muscat", "pseudobulk", "benjamini", "bonferroni", "fdr", "gsea", "fgsea", "enrichr",
    "clusterprofiler", "gprofiler", "aucell", "decoupler", "progeny", "dorothea",
    # trajectory / velocity
    "slingshot", "scvelo", "velocyto", "cellrank", "palantir", "diffusion pseudotime", "dpt",
    "monocle", "tradeseq",
    # annotation
    "celltypist", "singler", "azimuth", "scmap", "garnett", "sctype", "symphony", "scarches",
    "popv", "cellassign",
    # cnv / other modalities
    "infercnv", "copykat", "numbat", "archr", "signac", "cicero", "macs2?", "chromvar",
    "cellphonedb", "cellchat", "nichenet", "liana", "scenic", "pyscenic",
    # pipelines
    "nf-core", "nextflow", "snakemake", "cwl", "galaxy",
]
TOOL_RE = re.compile(r"\b(" + "|".join(TOOLS) + r")\b", re.I)
VERSION_RE = re.compile(r"\b(?:v|version\s*)\d+(?:\.\d+){1,3}\b", re.I)
PRESUPPOSE_RE = re.compile(
    r"\b(after (?:integration|batch correction|normali[sz]ation|filtering|qc|clustering|annotation)|"
    r"the clusters?\b|clustered|subcluster|cells passing qc|in umap space|embedding|"
    r"pseudobulk|differentially expressed|log.?fold.?change|adjusted p|p\s*[<=]|padj|"
    r"resolution\s*(?:of|=)?\s*\d|k\s*=\s*\d+|n_?neighbou?rs|highly variable genes|hvgs?\b|"
    r"principal components?|\d+\s*pcs?\b|were (?:removed|excluded|filtered|discarded)|"
    r"was (?:removed|excluded|filtered)|cut-?off|threshold|we (?:found|identified|observed|show)|"
    r"significantly|enriched for|upregulated|downregulated|increased with|decreased with)\b", re.I)
THRESHOLD_RE = re.compile(
    r"(?:[<>≤≥]\s*\d+(?:\.\d+)?\s*%?)|(?:\b(?:min(?:imum)?|max(?:imum)?|at least|fewer than|more than|greater than|less than)\s+\d)", re.I)

SAFE_CONTEXT = re.compile(r"(novaseq|hiseq|nextseq|miseq|chromium|10x|illumina|bgi|mgi|loaded|reads per cell|bp\b|cycles|cells per|viability|nuclei)", re.I)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("background", type=Path)
    args = ap.parse_args()

    flagged = 0
    for lineno, line in enumerate(args.background.read_text(errors="replace").splitlines(), 1):
        reasons = []
        for m in TOOL_RE.finditer(line):
            reasons.append(f"tool: {m.group(0)}")
        for m in VERSION_RE.finditer(line):
            if not SAFE_CONTEXT.search(line):
                reasons.append(f"version: {m.group(0)}")
        for m in PRESUPPOSE_RE.finditer(line):
            reasons.append(f"method/result phrase: {m.group(0)}")
        for m in THRESHOLD_RE.finditer(line):
            if not SAFE_CONTEXT.search(line):
                reasons.append(f"threshold: {m.group(0)}")
        if reasons:
            flagged += 1
            print(f"L{lineno}: {line.strip()[:160]}")
            for r in dict.fromkeys(reasons):
                print(f"      - {r}")
    print(f"\n{flagged} line(s) flagged. Each needs a judgement; instrument names and wet-lab numbers are fine.",
          file=sys.stderr)
    sys.exit(1 if flagged else 0)


if __name__ == "__main__":
    main()
