for (p in c("edgeR","limma","MAST","DESeq2","hdf5r","optparse","jsonlite")) cat(p,requireNamespace(p,quietly=TRUE),"\n")
