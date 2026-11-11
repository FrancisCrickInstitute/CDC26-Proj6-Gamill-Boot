# References

Primary sources for this skill
- Cardoso Rodriguez F. PhD thesis (UCL). Source: github.com/fercrcode/FerranCardoso_ThesisPhD
  (chapters 01intro, 02methods "scRNA-seq Data Analysis", 04seq; appendix `CellCycle_geneSet.txt`).
- Qin X*, Cardoso Rodriguez F*, Sufi J, Vlckova P, Claus J, Tape CJ. An oncogenic phenoscape of
  colonic stem cell polarization. Cell 2023;186(25):5554-5568. doi:10.1016/j.cell.2023.11.004
  (preprint: bioRxiv 10.1101/2023.02.15.528008). Code: github.com/TAPE-Lab/Qin-CardosoRodriguez-et-al

Best-practice overviews
- Heumos L, et al. Best practices for single-cell analysis across modalities. Nat Rev Genet 2023.
  doi:10.1038/s41576-023-00586-w; book: sc-best-practices.org
- Luecken MD, Theis FJ. Current best practices in single-cell RNA-seq analysis: a tutorial.
  Mol Syst Biol 2019. doi:10.15252/msb.20188746

QC, ambient RNA, doublets
- Hippen AA, et al. miQC. PLoS Comput Biol 2021. doi:10.1371/journal.pcbi.1009290
- Fleming SJ, et al. CellBender remove-background. Nat Methods 2023. doi:10.1038/s41592-023-01943-7
- Young MD, Behjati S. SoupX. GigaScience 2020. doi:10.1093/gigascience/giaa151
- Wolock SL, et al. Scrublet. Cell Syst 2019. doi:10.1016/j.cels.2018.11.005
- Germain PL, et al. scDblFinder. F1000Res 2022. doi:10.12688/f1000research.73600.2

Normalisation and features
- Ahlmann-Eltze C, Huber W. Comparison of transformations for single-cell RNA-seq data.
  Nat Methods 2023. doi:10.1038/s41592-023-01814-1
- Lause J, Berens P, Kobak D. Analytic Pearson residuals. Genome Biol 2021. doi:10.1186/s13059-021-02451-7
- Hafemeister C, Satija R. sctransform. Genome Biol 2019. doi:10.1186/s13059-019-1874-1
- Tirosh I, et al. Cell-cycle gene sets. Science 2016. doi:10.1126/science.aad0501

Embedding, graph, clustering
- Moon KR, et al. PHATE. Nat Biotechnol 2019. doi:10.1038/s41587-019-0336-3
- Traag VA, Waltman L, van Eck NJ. Leiden. Sci Rep 2019. doi:10.1038/s41598-019-41695-z
- Zappia L, Oshlack A. clustree. GigaScience 2018. doi:10.1093/gigascience/giy083
- Kuehl M, et al. pyclustree (2024). github.com/complextissue/pyclustree
- Wolf FA, et al. Scanpy. Genome Biol 2018. doi:10.1186/s13059-017-1382-0

Integration
- Korsunsky I, et al. Harmony. Nat Methods 2019. doi:10.1038/s41592-019-0619-0
- Lopez R, et al. scVI. Nat Methods 2018. doi:10.1038/s41592-018-0229-2
- Xu C, et al. scANVI. Mol Syst Biol 2021. doi:10.15252/msb.20209620
- Lotfollahi M, et al. scArches. Nat Biotechnol 2022. doi:10.1038/s41587-021-01001-7
- Luecken MD, et al. scIB benchmark. Nat Methods 2022. doi:10.1038/s41592-021-01336-8
- Gayoso A, et al. scvi-tools. Nat Biotechnol 2022. doi:10.1038/s41587-021-01206-w
- Stuart T, et al. Seurat v3 anchors/RPCA. Cell 2019. doi:10.1016/j.cell.2019.05.031

Annotation and brain references
- Domínguez Conde C, et al. CellTypist. Science 2022. doi:10.1126/science.abl5197
- Gabitto MI, Travaglini KJ, et al. SEA-AD integrated multimodal cell atlas of Alzheimer's disease.
  Nat Neurosci 2024. doi:10.1038/s41593-024-01774-5
- Hawrylycz M, et al. SEA-AD resource. Nat Aging 2024. doi:10.1038/s43587-024-00719-8
- Hodge RD, et al. Human MTG taxonomy. Nature 2019. doi:10.1038/s41586-019-1506-7
- Jorstad NL, et al. Human cortical cell types across areas. Science 2023. doi:10.1126/science.adf6812
- Mathys H, et al. Single-cell transcriptomic analysis of Alzheimer's disease. Nature 2019. doi:10.1038/s41586-019-1195-2
- Mathys H, et al. Single-cell atlas of AD-related PFC (ROSMAP, 427 individuals). Cell 2023. doi:10.1016/j.cell.2023.08.039
- Mathys H, et al. Multiregion AD dissection. Nature 2024. doi:10.1038/s41586-024-07606-7
- Green GS, et al. Cellular communities in AD. Nature 2024. doi:10.1038/s41586-024-07871-6
- Franjic D, et al. Adult/aged human hippocampus. Neuron 2022. doi:10.1016/j.neuron.2021.10.036
- "Expanding canonical cortical cell type markers in the era of single-cell transcriptomics",
  Sci Rep 2026 (PMC12407838): marker fidelity across regions.

Differential expression and abundance
- Squair JW, et al. Confronting false discoveries in single-cell differential expression.
  Nat Commun 2021. doi:10.1038/s41467-021-25960-2
- Zimmerman KD, et al. Pseudoreplication in single-cell DE. Nat Commun 2021. doi:10.1038/s41467-021-21038-1
- Crowell HL, et al. muscat. Nat Commun 2020. doi:10.1038/s41467-020-19894-4
- Chen AR, et al. Avoiding false discoveries by revisiting the first AD snRNA-seq dataset.
  eLife 2023. doi:10.7554/eLife.90214
- Love MI, Huber W, Anders S. DESeq2. Genome Biol 2014. doi:10.1186/s13059-014-0550-8
- Muzellec B, et al. PyDESeq2. Bioinformatics 2023. doi:10.1093/bioinformatics/btad547
- Badia-i-Mompel P, et al. decoupler. Bioinform Adv 2022. doi:10.1093/bioadv/vbac016
- Dann E, et al. Milo. Nat Biotechnol 2022. doi:10.1038/s41587-021-01033-z
- Büttner M, et al. scCODA. Nat Commun 2021. doi:10.1038/s41467-021-27150-6
- Heumos L, et al. pertpy. Nat Methods 2025.
- Andreatta M, Carmona SJ. UCell. Comput Struct Biotechnol J 2021. doi:10.1016/j.csbj.2021.06.043
