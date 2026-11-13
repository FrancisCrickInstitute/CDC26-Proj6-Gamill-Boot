# Does the project container already hold R and crumblr? Installs nothing.
cat("R:", R.version.string, "\n")
cat("libPaths:\n"); print(.libPaths())
for (p in c("crumblr", "variancePartition", "lme4", "limma", "edgeR", "remaCor")) {
  ok <- requireNamespace(p, quietly = TRUE)
  v <- if (ok) as.character(packageVersion(p)) else NA
  cat(sprintf("%-18s available=%s version=%s\n", p, ok, v))
}
