# Validation contract, version 2

## Scope and responsibility

The actual validation run is **code only**. Each paper has a distinct script
that contains its own analysis and scoring logic. There is no central analysis
dispatcher. R model source is embedded in the relevant paper script; the script
saves and runs that exact source. Shared modules only check input integrity and
decode H5AD metadata. A person or agent may prepare and
review claims, methods, input mappings and code before the freeze. After the
freeze, the validator must execute the registered code without scientific
judgment, agent calls, language-model calls or interactive decisions.

The approved papers are exactly the six studies in `contract.STUDIES`.
Integrated mode uses only the canonical `TIER1_TIER2_nobig` object. Paper mode
uses a prepared raw-count H5AD containing only the selected paper's study,
with deposited-file checksums and conversion provenance recorded in the lock. Seven-study outputs cannot be made valid by
dropping GSE263468 rows. No alternative object or automatic fallback is allowed.

## Preparation gate

Before creating a production lock, the preparer must:

1. Review all 59 claims, source locations, directions, comparison groups and
   thresholds. Record ambiguities rather than choosing a favorable comparison.
2. Verify raw count storage, gene symbols, clinical fields and explicit value
   mappings. Audit donor pooling, duplicate uploads, disease coding and region.
3. Supply author labels joined by exact cell identity. Record mapping provenance
   and missing coverage. Never derive test labels from the claimed marker genes.
4. Review the model choices and known unavailable contrasts in `papers/*.json`.
   New sensitivity analyses must use separate registered panels.
5. Test the code and prepare dependencies. Record the preparer's identity and
   provenance report in a new lock stored outside the source package.

`freeze.py` checks the study set, schema fields, label membership and uniqueness,
claim count, and label column restrictions. It cannot establish scientific
correctness of a claim or provenance report. The preparer remains responsible
for that review. The current example schema and candidate claims are not evidence
that this gate has passed.

## Frozen execution

The lock fixes `mode` (paper or integrated), `population` (study or pooled),
the paper identifier where applicable, and source provenance. Paper mode cannot
use pooled scope. Integrated study scope selects the target paper's retained
cells. Integrated pooled scope permits all six studies but retains exact
label and region restrictions; donor IDs are namespaced by study. These runs
must use separate output directories and must never be combined into a single
reproduction verdict. Pooled paper-method tests do not establish study-adjusted
replication.

The lock contains SHA-256 hashes of the source object, metadata schema, label
sidecar, executable code, claim table, paper parameters and contract documents.
It also records the seed, Python version, direct Python dependency versions,
R version and direct R package versions. This is a runtime fingerprint, not a
complete container or transitive dependency lock. Archive the compute environment
separately for long-term replay.

The command-line validator verifies the lock before and after computation.
Any mismatch fails the run. It accepts only the fixed paper entry point, lock
path and new output path. It does not accept shell commands or model expressions
from input files. Configuration maps metadata values; it cannot replace code.

During execution there must be no:

- LLM/API calls, internet retrieval or agent-generated code;
- package installation, code editing, threshold tuning or gene selection based
  on observed significance;
- inferred replacement subtypes, silent covariate removal or alternate models
  after a fitting error;
- manual edits to estimates, claim verdicts or completion receipts.

The current code makes no network or LLM calls. These are execution requirements,
not an operating-system sandbox: deploy with restricted network access and
read-only frozen inputs where the compute environment supports it.

## Statistical and output rules

Use each registered paper comparison and all genes passing its declared filter.
Keep paper-method reconstruction separate from donor-aware robustness analyses.
Do not label within-study recovery as independent cross-study replication.

Every registered claim must receive exactly one code-generated status:

- `reproduced`: expected direction and declared significance/effect threshold;
- `direction_only`: expected direction without the full threshold;
- `contradicted`: opposite direction meeting the threshold;
- `not_reproduced`: other finite estimates not meeting those criteria;
- `untestable`: required gene, label, group or identifiable primary method is
  unavailable, with a recorded reason.

An unexpected extraction or model error fails the paper run. It must not become
an `untestable` verdict that hides a software defect. Preserve full DE tables,
model logs, selected metadata and claim-level estimates. Do not hand-score papers.

A successful paper run writes `COMPLETE.json` only after checking frozen inputs
again. Its receipt includes the paper, input and lock hashes, verdict counts and
output hashes. A consumer must verify these hashes before accepting results.
Integrated-mode completion requires six verified receipts covering all 59 unique
claim IDs. A paper-mode run requires only that paper's receipt and claim panel. Report the untestable denominator separately in any reproducibility chart.

## Changes and failures

Keep failed outputs. Fixes, corrected metadata, new labels or altered methods
require a new reviewed code version, new lock and new output directories.
Rerun every affected paper; never patch a completed result in place. Record the
reason for the change and retain the previous version for audit.

A contract file alone is not proof that validation completed. Only verified
run receipts and their underlying outputs support a scientific result.
