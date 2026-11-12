# GSE299277 — ABCA7 variants impact phosphatidylcholine and mitochondria in neurons

## Publication
- **DOI:** [10.1038/s41586-025-09520-y](https://doi.org/10.1038/s41586-025-09520-y). von Maydell D et al., *Nature* (2025). "ABCA7 variants impact phosphatidylcholine and mitochondria in neurons" (PMID 40931065)
- Note: the paper's post-mortem prefrontal-cortex snRNA-seq atlas (36 donors, 12 ABCA7 LoF carriers) is **not** in this series. This series holds only the iPSC-neuron bulk RNA-seq. The snRNA-seq data would be deposited elsewhere (e.g. Synapse / another GEO series); this was not verified.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE299277

## Study overview
- **Organism / tissue:** Human **iPSC-derived induced neurons** (isogenic lines), Day 28. **NOT post-mortem tissue and NOT single-cell.**
- **Technology:** **Bulk** RNA-seq. Full-length SMART-seq v4 plus Nextera XT on total RNA from wells of neurons, sequenced on Element AVITI (75+75 bp PE). Quantified with featureCounts (GRCh38.p14, GENCODE 47).
- **Design:** 17 samples:
  - parental control + H2O: n=2
  - ABCA7 p.Tyr622* homozygous: n=10 (5 H2O + 5 CDP-choline, last 14 days)
  - ABCA7 p.Glu50fs*3 homozygous + H2O: n=5
- The paper links ABCA7 LoF to altered phosphatidylcholine and mitochondrial function in neurons. This dataset shows that the iPSC neurons recapitulate the post-mortem transcriptional changes, and tests CDP-choline rescue.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE299277_counts.txt.gz | 8.3 MB | featureCounts TSV | 78,932 genes x 17 samples. Columns: Geneid, Chr, Start, End, Strand, Length, gene_name, gene_type, then 17 sample columns `D24-185xx` |

## Dimensions
- **Cells/nuclei:** N/A. These are 17 **bulk** samples (one count column per library), not per-cell and not pseudobulk.
- **Genes/features:** 78,932 (versioned Ensembl IDs plus gene_name and gene_type, GENCODE 47)

## Expression data
- **Raw counts:** yes (integer featureCounts gene counts)
- **Normalised data:** no
- Other: none

## Metadata
- **Cell-level metadata:** no (not single-cell)
- **Cell-type annotations:** no
- **Sample-level metadata (GEO characteristics):** cell line/genotype (control, p.Tyr622*, p.Glu50fs*3), treatment (H2O vs CDP-choline), batch (Day 28). The column names in counts.txt (D24-185xx) map to GSMs through `!Sample_description`.
- **Link to samples:** count columns → GSM via the GEO "Column name in counts.txt" field
- **Embeddings:** none

## Usability assessment
- **Usability score: 1/5**
- Strengths:
  - Clean integer bulk counts with a simple design; useful as an ABCA7 LoF in-vitro validation signature.
- Caveats:
  - Not scRNA/snRNA-seq and not human tissue (bulk RNA-seq of iPSC neurons). Not usable for an AD-cortex single-cell atlas.
  - Small control group (n=2).
  - The post-mortem PFC snRNA-seq from the same paper must be obtained from its own repository.
- **How to load:**
```r
x <- read.delim("GSE299277_counts.txt.gz", check.names = FALSE)
cnt <- as.matrix(x[, 9:25]); rownames(cnt) <- x$Geneid
```
