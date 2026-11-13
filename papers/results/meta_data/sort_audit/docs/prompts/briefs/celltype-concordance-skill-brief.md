# Brief: build and validate the `celltype-concordance` skill

For this session you are the computational biologist and statistician on a Francis Crick Institute data-challenge team. The work needs real depth in single-cell and single-nucleus RNA-seq of human brain, in cell-type annotation, and in agreement statistics for clustered data. I want you to bring that judgement to it. If something in this brief is wrong, or you see a better design, go with the better design and tell me what you changed and why.

Your task has two parts. First, build one new agent skill. Second, validate it on the Crick's NEMO cluster: the full test suite, the demo, a coverage simulation for the confidence intervals, and one smoke test on real labels. The full comparison of our cell typing against the four papers is not part of this session. I will run that afterwards with the skill you hand back.

## What the skill is for

Our project (Crick Data Challenge 2026, Project 6) asks which cell-type-specific transcriptional changes in the Alzheimer's brain reproduce across public sc/snRNA-seq datasets, and how far agent-run analyses can be trusted to find out. Cell typing sits underneath every downstream result, so we need to measure, cell by cell, how our own cell typing compares with what each paper's authors published.

For one study, the skill takes every cell the authors labelled, finds the label our pipeline gave the same cell, puts both labels on a shared vocabulary, and answers two questions.

- For any single cell: what did the authors call it, what did we call it, and if those differ, how? The difference may be a different name for the same thing, a finer or coarser version of it, a different cell type, or a cell we discarded.
- For the study as a whole: how much do the two labellings overlap, per cell type and overall, measured with the Jaccard index, and how confident can we be in that number?

The only check of this kind in the project today is a few lines at the end of one team's script (`results/clawbio_skill/GSE243292/scripts/04b_final_annotation.py` on the project share). It computes ARI, NMI and an "exact agreement" through a hand-typed dictionary of seven label pairs (`"OPC": "Opc"` and so on). Any label outside the dictionary counts as a disagreement, cells removed by QC leave the denominator unreported, and there is no uncertainty estimate. The skill replaces that with something we can defend.

## What already exists

- **ClawBio**, the public skill library this skill belongs to: `/Users/mj/Documents/ClawBio` (github.com/ClawBio/ClawBio). Its `AGENTS.md` and `templates/SKILL-TEMPLATE.md` are the rules for building a skill. Read both in full before designing anything.
- **`paper-celltype-extractor`** at `/Users/mj/Documents/ClawBio-worktrees/paper-celltype-extractor/skills/paper-celltype-extractor/`. It records which cell types a study's authors published, with counts and their sources. Its real output for our four studies is `papers/results/meta_data/cell_types/cell_types_top4.tsv` in the private project repo `FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot` (read it with `gh`). The `n_cells`, `level` and `parent_class` columns matter to you.
- **`celltype-ontology-mapper`** (v0.2.1) at `/Users/mj/Documents/ClawBio-worktrees/celltype-ontology-mapper/skills/celltype-ontology-mapper/`. It maps labels to Cell Ontology (CL) terms and writes an SSSOM mapping set, with a review queue and a curations file for adjudicated decisions. It lives only on the local branch `feat/celltype-ontology-mapper`, and another session may still be committing to it.
- **The authors' labels, already mapped to CL.** Branch `cell-type-ontology-mapping` of the project repo (open PR #8) holds `papers/results/meta_data/cell_types/ontology/`: all 141 published labels mapped against CL release 2026-06-08, with `cell_types_top4.cl.sssom.tsv`, `curations.tsv`, `tissue_context.tsv` and `cell_types_top4_with_cl.tsv` (which adds a `harmonised_class` column). Reuse these decisions and that CL release. Do not redo them.
- **Our cell typing: the custom skill.** `scrnaseq-analysis-custom`, on branch `skill_custom` of the project repo under `SKILLS/skills_custom/skills/scrnaseq-analysis-custom/` (I saved `SKILL.md`, `scripts/07_annotate.py` and `references/07_annotation.md` to `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/skill_custom/`). Its primary cell typing is Allen MapMyCells against the SEA-AD MTG taxonomy, per cell and hierarchical. It writes `obs["mmc_class"]`, `obs["mmc_subclass"]`, `obs["mmc_supertype"]`, each with a `_prob` bootstrap probability, then a cluster-majority `obs["cell_type_auto"]` and curated `obs["cell_class"]`, `obs["cell_type"]`, `obs["cell_state"]`, in `checkpoints/07_annotated.h5ad`. A teammate is running it now in `results/skills_custom/TIER1` on all four studies merged (813,010 nuclei loaded, 761,715 kept after QC). It had reached normalisation when I looked, so the annotated object does not exist yet.
- **Per-cell author labels, already extracted.** `results/skills_custom/TIER1/data_prep/<GSE>/author_labels_sidecar.csv.gz`, held out of that analysis. Cell IDs are prefixed with the study (`GSE243292:AAACCTGAGAGCTTCT-1-I2`). `prepare_summary.json` and `sample_metadata_harmonised.csv` sit beside each one.
- **The data**, on NEMO at `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot`, mounted on this Mac at `/Volumes/proj-data-challenge/2026/proj6-gamill-boot` (`data/<GSE>/`, `env/`, `results/`). Each `data/<GSE>/background.md` documents that deposit.

| Study | Nuclei in the sidecar | Donors | Author label columns in the sidecar |
|---|---|---|---|
| GSE263468 | 424,528 | 46 (243 samples across 3 regions, 3 chemistries) | `Major_celltypes`, `author_annotation` (e.g. `Astrocyte-GFAP-OSMR`) |
| GSE243292 | 122,606 | 15 | `final_celltype` (Ex, In, Ast, Oli, Opc, Mic, ...; some empty) |
| GSE303823 | 87,470 | 20 (4 AD, 4 control, 12 DLB/PDD) | `cell.type`, plus three cluster columns |
| GSE284141 | 178,406 (pre-QC matrix; 89,649 in the authors' object) | 16 | `seurat_clusters` only. The 38 cluster names are in a supplementary table |

So the skill must take more than one label column per side (levels of a hierarchy), take a cluster-to-label table where a deposit carries only cluster numbers, and contain nothing specific to one annotator. The other two teams' outputs use different columns again.

## Where the difficulty is

**Harmonise the names before comparing anything.** The authors write "Opc", MapMyCells writes "OPC" or "L2/3 IT", CellTypist writes "Astro AQP4 SLC1A2". A comparison on raw strings measures spelling. Put both vocabularies through `celltype-ontology-mapper`, with tissue and species taken from the study, and compare on CL terms. Do not reimplement label-to-CL mapping or OBO parsing. Call the mapper for the mapping, and use its `Ontology` class (`ancestors()`, `is_descendant_or_self()`) for hierarchy questions, loaded the way `AGENTS.md` prescribes for sibling modules. The label strings in a deposit often differ from the strings in the paper that PR #8 mapped, so the skill needs a clean way to reuse existing curations and to show which strings still lack one. It should refuse to treat an unreviewed mapping as settled without saying so.

**Granularity will differ, and that is not disagreement.** Authors may publish 51 subtypes where we call a couple of dozen subclasses, or the reverse. For each cell, classify the pair of CL terms: the same term; one an `is_a` ancestor of the other (consistent, differing only in resolution, and record which side is finer); different terms under the same broad class; different broad classes; or not comparable. Compute the overlap at a broad-class level at minimum, and at the finest level both sides resolve. Define broad classes by anchor CL terms whose IDs you take from the loaded ontology release and validate. Do not type them from memory. CL has no terms for microglial or astrocyte states, so the mapper sends every such state to its parent class. Comparing states therefore needs a route that does not depend on names: the full Jaccard matrix between raw author labels and raw our labels, with the best match per label. That matrix is also an independent check on the ontology step. If label-free agreement is high and mapped agreement is low, suspect the mapping first.

**Jaccard, stated exactly.** On a shared vocabulary, with A_k the cells the authors called k and B_k the cells we called k, J_k = |A_k ∩ B_k| / |A_k ∪ B_k|. Report J_k for every class, the unweighted mean over classes, the cell-weighted mean, and the pooled value. A few abundant classes dominate brain data and flatter raw agreement, so report chance-corrected and label-free measures beside it (Cohen's kappa, ARI, AMI). A class that is empty on both sides has no Jaccard value. It must come out as missing, never as 0 or 1.

**Match cells exactly and account for every one.** Join on the exact cell ID, with the sample where barcodes repeat across libraries. Report the match rate. If it is incomplete, apply only named, reversible normalisations that give a one-to-one match, and record which. Stop below a stated match rate. Never fuzzy-match. Every cell in the authors' set ends in exactly one status (compared, no author label, removed by our QC, called doublet or low quality by us, author label is not a cell type, no CL term on one side) and the statuses sum to the deposit's total. Our QC removes about 6% of nuclei in the custom run, and they would otherwise vanish silently. Give every headline number on two denominators: cells labelled on both sides, and all author-labelled cells with our missing calls counted against us. Check the authors' per-label totals against `n_cells` in the extraction table and report mismatches. Some are real: GSE303823's per-sample totals sum to 90,733 nuclei against 87,470 with a cell type.

**Check blindness where you can.** The comparison only means something if our labels were made without sight of the authors'. The skill cannot enforce how annotation was run, but it can check what is checkable (for instance that the author label column was absent from the object our annotator read), record the reference used, and state what it could not verify. If a reference was built from the study under test, the agreement is inflated. Flag it.

## The confidence interval

I have read the literature on this and want the following design. Verify each source yourself before citing it (ClawBio forbids hand-typed identifiers), and tell me if a source does not say what I claim.

**The unit is the donor, not the cell.** Nuclei from one donor share a batch and labels are assigned to whole clusters, so the effective sample size is far below the cell count. A cell-level interval on 100,000 nuclei is a fraction of a percent wide and means nothing. Sources: Metrics Reloaded (Maier-Hein et al. 2024, Nat Methods, doi:10.1038/s41592-023-02151-z), which treats IoU, the same quantity as Jaccard, and says to respect the hierarchical data structure when test cases are not independent; Field & Welsh 2007 (JRSS B, doi:10.1111/j.1467-9868.2007.00593.x), which shows that resampling whole clusters is consistent and that also resampling within clusters is inferior. Where one donor contributes several regions or libraries, the donor is still the unit.

**Per-class Jaccard is a clustered proportion, so use the interval the survey literature recommends for one.** Among the cells in A_k ∪ B_k, J_k is the proportion that are in both, summed over donors: a ratio estimator with donors as the sampling units. Published head-to-head comparisons of intervals for a proportion under clustering (Dean & Pagano 2015, J Surv Stat Methodol, doi:10.1093/jssam/smv024; Franco, Little, Louis & Slud 2019, same journal, doi:10.1093/jssam/smy019) recommend against Wald and arcsine intervals, find the degrees-of-freedom adjustment necessary, and both place the Wilson score interval on the effective sample size among the best performers (Franco et al. recommend it outright). Franco et al. also find that how well the design effect is estimated matters more than which interval is used, and that a model-based estimate of it beats the simple design-based one, so look at their estimator. The primary interval for each J_k is:

- variance of the ratio estimator from the donor-level residuals (linearisation), giving the effective sample size n_eff = J(1 − J)/var;
- n_eff deflated for the design degrees of freedom (donors minus one) as Dean & Pagano define it, and truncated at the actual count;
- the Wilson interval on that adjusted n_eff.

It stays inside [0, 1] and does not collapse to zero width when a class agrees perfectly in the sample, which every resampling interval does. Dean & Pagano also report that when the proportion is above 0.90 and the intracluster correlation is high, Clopper-Pearson and Agresti-Coull cover best. Many of our classes will sit above 0.90, so report the Clopper-Pearson interval on the same adjusted n_eff (Korn & Graubard 1998) beside the Wilson one as the conservative bound. Decide explicitly, and document, what happens when the variance estimate is zero and how donors with no cells of a class enter the degrees of freedom.

**Summary measures need resampling, and the bootstrap is the wrong default here.** The pooled Jaccard is a monotone function of overall agreement, which is itself a clustered proportion, so transform that interval. The mean Jaccard over classes, kappa, ARI and AMI have no such form. For those, use the delete-one-donor jackknife with a t quantile on donors minus one. The one published evaluation of interval methods for the Jaccard coefficient between two classifications (Severiano et al. 2011, PLoS ONE, doi:10.1371/journal.pone.0019539) found jackknife pseudo-value intervals covered better than percentile or BCa bootstrap intervals, though it studied the pair-counting form of the coefficient. Separately, cluster bootstrap intervals are documented to under-cover with few clusters (Ukoumunne et al. 2003, Stat Med, doi:10.1002/sim.1643, studying the intraclass correlation: markedly low at 10 clusters, near nominal only at 50). We have 15, 16, 20 and 46 donors. Report the donor-level percentile bootstrap as a cross-check, labelled as such, and the naive cell-level interval only to show how misleading it is.

**Confirm the choice by simulation before any real number is looked at.** No paper studies exactly our case (a handful of donors, thousands of cells each, proportions near 1). Simulate it: donor counts of 8, 15, 20 and 46, unequal donor sizes, true Jaccard from 0.6 to 0.99, and between-donor heterogeneity at several intracluster correlations. Report the coverage and width of every interval above. Keep the Wilson interval as primary if its coverage in the regimes that match our data falls within Bradley's liberal range for a 95% interval (0.925 to 0.975; verify the source). If it does not, switch to the best-covering alternative and say so. Every metric here is a function of the donor × author-label × our-label count table, so the simulation and the jackknife both work on that table and are cheap.

**Be honest about what "the same mapping" can mean.** Identity cannot be proven. What can be stated, per class, is whether the interval's lower bound clears a threshold fixed in advance (concordant), its upper bound falls below it (discordant), or it straddles (inconclusive). The threshold is the user's parameter. If you propose a default it needs a verified source and must be printed in the report. Hennig's guideline for bootstrap Jaccard in cluster stability is one candidate to check. A permutation test (shuffle our labels within donor) gives the chance floor. At these cell counts it will almost always reject, so present it as a sanity check and not as evidence of equivalence. The donor interval covers sampling variation only. Uncertainty from the ontology mapping and from the choice of level is separate: show it as a sensitivity analysis (for example, accepted mappings only versus all mappings) and report the spread.

## Running on NEMO

`ssh nemo '<command>'` works from this machine (VPN is up; a first connection can take two minutes). You are user `ext-joshim`, account `u_datachallenge`, with partitions `ncpu` (the default), `nhmem` and `nint`. The cluster is busy and teammates have large jobs queued on the same account.

Nothing may run on the login nodes beyond listing files and submitting jobs. Jobs go through the project's container launcher (`env/R-4.6.0`, Singularity, driven by `BABS_DOTENV`, `BABS_PROJECT_ROOT`, `BABS_CMD`). Read `env/README.md` on the share, and `results/clawbio_skill/GSE243292/scripts/` (`00_setup_env.sh`, `common_env.sh`, `run_step.sh`) plus that folder's `actions_reasons_log.txt` for a working pattern, including how to get `uv` and a Python environment inside the container. Two traps are already logged there: the launcher runs Singularity with `--cleanenv`, so `SLURM_CPUS_PER_TASK` is invisible inside the container, and `SBATCH_DEPENDENCY` set in the environment is not honoured, so pass `--dependency` explicitly.

What I want run on NEMO, as Slurm jobs, with their logs kept:

1. The skill's full test suite and its `--demo`, in the container. This is the validation of record. Running the fast synthetic unit tests locally while you develop is fine, because a Slurm round trip per red/green cycle would be absurd.
2. The coverage simulation.
3. One smoke test on real labels that needs none of our annotations: GSE263468's own two label columns against each other (`author_annotation` as one side, `Major_celltypes` as the other, 424,528 nuclei). Every subtype should roll up into its major class, so broad-level agreement should be complete, and any cell where it is not points at a mapping or hierarchy fault. It also exercises the real cell IDs, the PR #8 mappings and the scale.

Work only under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/celltype_concordance/`, which you create. Copy there only what the tests need (the mapper is not on GitHub, so `rsync` the code from your worktree). Keep an `actions_reasons_log.txt` in the style of the other teams' logs. Stay small: at most 8 CPUs, 32 GB and one hour per job, and no more than four jobs queued or running at once. If something needs more, stop and tell me.

The comparison needs per-cell metadata and no expression values. Read `obs` without loading the matrix, since one object is 28.7 GB. A whole-file-gzipped `.h5ad.gz` has to be decompressed to scratch first. A Seurat `.rds` needs R, which the container has, to write out `meta.data`; one deposit is double-gzipped and needs `readRDS(gzcon(gzfile(f, "rb")))`.

The skill itself should write a Slurm job script and not submit it. Follow the convention in `clawbio/common/download_script.py` (`SlurmOptions`): a partition or account that was not supplied is emitted commented out, never guessed. Site values come from a profile file passed in. ClawBio is a public repository, so keep Crick paths and project names out of the skill and its examples. Put the filled-in NEMO profile in the NEMO working folder.

## How to build it

`AGENTS.md` is binding: the template with every section, red/green TDD, a Hypothesis property test for the maths, synthetic demo data, `--input`, `--output` and `--demo`, the reproducibility bundle through `clawbio.common.reproducibility`, registration in `clawbio/cli.py`, catalog regeneration, the conformance checklist, and every command through `uv run`. The two sibling skills show the house style, including how Gotchas and the Agent Boundary are written. Use `author: Mrinal Joshi`.

Work in a new worktree at `/Users/mj/Documents/ClawBio-worktrees/celltype-concordance` on branch `feat/celltype-concordance`. The mapper is not on `main`, so base the branch on `feat/celltype-ontology-mapper` and record the mapper commit you built against. numpy, pandas, scipy, scikit-learn, matplotlib and anndata are already core dependencies. Try not to add any.

Build the demo so that the right answer is known in closed form: several synthetic donors, a rename-only difference that must agree after mapping, a resolution-only difference, a real swap at a known rate, cells removed by QC, a doublet cluster and an unlabelled cell. The tests should assert the numbers. Properties worth testing: every Jaccard value and every interval bound lies in [0, 1]; identical labellings give 1 everywhere; results do not depend on cell order, donor order or a consistent renaming of labels; the statuses partition the cells; the same seed gives identical output.

Outputs I expect: a per-cell table (one row per author cell, both raw labels, both CL terms, the relation between them, the status, donor and sample), sized for about half a million cells per study; the author-to-ours transition table; per-class Jaccard with its intervals; the raw-label Jaccard matrix; the cell accounting; the mappings used with their review status; a confusion heatmap, a per-class interval plot and a flow diagram; `report.md` and `result.json`.

## Boundaries

- Read the two sibling worktrees and do not modify them.
- On NEMO and on the mounted share, write only inside `results/celltype_concordance/`. Everything else is read-only: other teams are running pipelines there. Never delete, move or overwrite anything outside your folder, and never cancel a job that is not yours. Read only small text files from other folders. Do not read `env/.env` or `env/.env.local`.
- Do not run the custom skill's annotation or MapMyCells, and do not start the four-study comparison. That is the next step and I will decide how to run it.
- Do not push branches, open pull requests, write to the project repo, or install the skill into `~/.claude/skills`. Commit locally on your branch.

## What to send back

- The worktree path and commit hashes, and the NEMO folder.
- The test commands you ran with their actual pass and fail counts, locally and on NEMO (with job IDs), and the conformance result.
- The demo's key numbers beside the planted truth.
- The simulation's coverage table, and which interval you kept as primary and why.
- The smoke test's result, including every cell that did not roll up and why.
- Each source in the interval design marked as verified by reading it or not, with anything that contradicts this brief.
- What does not work yet or could not be tested.
- The exact commands for the real run: per-cell author labels from the sidecars against the custom skill's `mmc_*` and `cell_type` columns, for each of the four studies.
- Questions for me.
