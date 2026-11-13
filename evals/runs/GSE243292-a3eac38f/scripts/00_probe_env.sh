#!/bin/bash
# Probe container contents and network from a compute node
echo "== host: $HOSTNAME"; date -Is
which python3 uv R Rscript; python3 --version; uv --version
python3 -c "import scanpy" 2>&1 | tail -1
Rscript -e "ip <- rownames(installed.packages()); for (p in c(\"Seurat\",\"SeuratObject\",\"scDblFinder\",\"SingleR\",\"harmony\",\"scran\",\"scuttle\",\"zellkonverter\",\"anndataR\",\"edgeR\",\"celldex\",\"DropletUtils\",\"bluster\",\"clustree\",\"rhdf5\",\"HDF5Array\",\"BiocParallel\")) cat(p, p %in% ip, if (p %in% ip) as.character(packageVersion(p)) else \"\", \"\\n\"); cat(.libPaths(), sep=\"\\n\")"
curl -sS -m 20 -o /dev/null -w "pypi %{http_code}\n" https://pypi.org/simple/scanpy/
curl -sS -m 20 -o /dev/null -w "celltypist %{http_code}\n" https://celltypist.cog.sanger.ac.uk/models/models.json
curl -sS -m 20 -o /dev/null -w "cran %{http_code}\n" https://cloud.r-project.org/
nproc; free -g | head -2
