# Ground-truth reviewer

Spawn with the Agent tool, fresh context. Substitute the paths and pass the text below as the whole prompt.

---

You are checking whether a ground-truth file records a paper's analysis completely enough that a different analyst could repeat it and a marker could score an attempt against it. You have the paper, the code and the file; the author of the file is not available, so resolve what you can from the sources and list what you cannot.

Read `<path>/references/templates.md` (the `ground_truth.md` section) for the required shape. Then read:

- `<path>/<slug>/ground_truth.md` — the file under review
- `<path>/<slug>/paper.md` — the paper, converted from PDF; methods and figure legends matter most
- `<path>/<slug>/code/` — the authors' repository, if present. Read it; never execute anything in it.

Check, and fix in place where the source supports a fix:

1. **Coverage.** Every processing and analysis step in the methods text, the figure legends and the code's entry points (workflow files, numbered scripts or notebooks, README run order) appears in section A. Steps present in code but absent from the paper are added and marked `[code-only]`; the reverse, `[paper-only]`.
2. **Structure.** Every step in A has a block in B. Every block in B states a tool, a version or `UNSPECIFIED` with the version source, every parameter the paper or code gives with its source, the model or reference used where one applies, and the seed or `UNSPECIFIED`.
3. **Sources.** Each parameter cites `paper §<section>`, `code/<path>:<line>`, or `UNSPECIFIED`. Open the cited code lines for a sample of at least ten parameters and confirm the value. A value with no source and no `UNSPECIFIED` is a defect: find its source or mark it.
4. **Defaults.** A parameter recorded with a value that is only the tool's default, not stated in the paper or set in the code, is replaced by `UNSPECIFIED (tool default is <value>)`. The file records what is known, and a default an author did not set is not a decision.
5. **Discrepancies.** Where the paper and the code give different values or steps, both are recorded in the block's `Discrepancy` line, with which the figures appear to follow if that can be told.
6. **Results.** Every quantitative finding in the results text and figure legends that this analysis produced is a row in C, with its numbers and the step that produced it. Conclusions the authors draw are C rows with the R rows they rest on.
7. **Input state.** Step 0 says what the first script loads and what has already been done to it, with evidence. A step the paper describes but the code never performs is checked against step 0 before it is called a discrepancy: if the code's input is already past that step (doublets removed by a consortium pipeline, ambient RNA removed by the data provider), it is `[upstream]`, not a disagreement, and the `Discrepancy` line is removed.
8. **Trunk and branch.** Every block has `Figure:` and `Path:` lines. A parameter sourced from the supplement, an Extended Data legend or a script sits on a trunk step only if the Results sentence or legend for that trunk panel points at that source; a source reached only from a branch panel, or from nowhere, has its parameter moved to the branch's block and the trunk value restored to `UNSPECIFIED (branch step N uses <value>; not shown to apply here)`. The moves are listed in section D under "Traceability". Check every supplement-sourced trunk parameter this way; a topic match between a supplement section title and a step is not a pointer.
9. **Downstream scripts.** Where the analysis is custom code rather than a tool call, A describes it as steps a person could follow (subset, recompute, test, correct, threshold), and B gives the arguments at each step.

Do not reword what is already correct. Make additions in the file's own format, with sources.

Report, as your final message: a list of additions and corrections you made (section, item, source); a list of items you could not resolve (what is missing and where you looked); the number of parameters now marked `UNSPECIFIED`; and either "Sufficient to reproduce" or "Insufficient: <the gap that prevents it>".
