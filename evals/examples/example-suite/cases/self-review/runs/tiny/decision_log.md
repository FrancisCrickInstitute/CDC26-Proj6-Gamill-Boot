# Decision log

1. QC: min_genes 300 and mitochondrial fraction under 2%, read off the per-donor histograms; 112 of 2,040 nuclei removed.
2. Doublets: none called, because this toy dataset has too few nuclei for scDblFinder to fit.
3. Integration: Harmony on donor, chosen over scVI because two donors do not justify training a model.
4. Clustering: Leiden at resolutions 0.5 and 1.0; 1.0 kept because it separates the two oligodendrocyte groups by marker.
5. Annotation: clusters labelled from tables/markers.csv.
