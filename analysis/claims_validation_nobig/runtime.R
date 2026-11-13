pkgs<-c('Matrix','edgeR','DESeq2','jsonlite')
x<-list(R=R.version.string,packages=as.list(setNames(vapply(pkgs,function(p)as.character(packageVersion(p)),''),pkgs)))
cat(jsonlite::toJSON(x,auto_unbox=TRUE))
