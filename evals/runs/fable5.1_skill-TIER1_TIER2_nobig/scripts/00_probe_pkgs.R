pk <- c("Seurat","SeuratObject","scDblFinder","scuttle","scran","SingleCellExperiment","zellkonverter","anndataR","harmony","celda","edgeR","DropletUtils","Matrix","BPCells","SoupX","clustree","bluster","SingleR","celldex","glmGamPoi","presto","hdf5r","rhdf5","HDF5Array")
ip <- installed.packages()
for (p in pk) cat(sprintf("%-22s %s\n", p, if (p %in% rownames(ip)) ip[p, "Version"] else "MISSING"))
cat("libPaths:", .libPaths(), "\n")
