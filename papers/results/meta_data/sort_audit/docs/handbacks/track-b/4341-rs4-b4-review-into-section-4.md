---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4341
received: 2026-11-13T15:10Z
agent_session: ses_e2adcfccfffevYxGw6u90bB0fv
state: completed
description: RS4: B4 review into section 4
---
<subagent sessionID="ses_e2adcfccfffevYxGw6u90bB0fv" state="completed" description="RS4: B4 review into section 4">
Section 4 now carries the independent review of B4, and `assemble.py` fills it cleanly: no placeholder is left anywhere in the report. I checked that with `assemble.py` writing to a temporary file, so `report.md` itself is untouched. **BR can set B4 to included in `analyses.json`, flagged interim, and rebuild.**

Every number quoted from the review is read from its check outputs in `analyses/review/B4_checks/out/`, and those files are listed as sources.

## What changed in section 4

- **Review box** at the top, under the interim box: the verdict "Sound with corrections", what is carried into the section until B4's corrected tables arrive, and where the review is.
- **1. Age < 72 y:**
  - It now shows as no detectable change, with a small AMI shortfall in the Harmony version, cause not identified. It is marked § ("from the review") in the table, the figures and the text.
  - The text gives:
    - B4's label at 52 subsets: changes with Harmony, holds without integration.
    - The review's at 85: the labels swap.
    - The 95% intervals for the half's tail probability, which straddle the 0.025 cut-off.
    - Six reruns with new seeds: 2nd–46th percentile, all seven runs below the subsets' median.
  - The tauopathy reading is described as not supported.
  - The § override applies only while B4's own table still says "changes"; once B4's corrected table says "holds", the mark disappears.
- **2. Wording:** "holds" is now "no detectable change in the overall partition or neighbourhoods", in the table, the text and the summary verdicts. A paragraph explains why:
  - AMI's spread among the random subsets is mostly seed noise.
  - Merging the Sst interneurons moves AMI by 0.4 of the subsets' standard deviations, and no single merge by more than 1.7.
  - kNN preservation is the informative measure.
- **3. What the subsets match:** the random subsets match donors, not nuclei. The age ≥ 72 y kNN borderline is now explained as a cell-number effect: 95 of its 99 subsets ran on fewer nuclei, and among the 12 comparable ones the half sits at the 17th percentile.
- **4. Primary version:** Harmony stays the primary for every half.
  - The ‡ marks and the advice to read the version without integration are gone.
  - The GSE327289 paragraph is restated: AD and control share a batch, and Harmony on batch does not remove differences within one condition.
  - The "12 controls" and "part of AD from control" claims are dropped.
- **5. Per-cluster screen:**
  - About 3.9 flags are expected by chance in each version.
  - With Harmony, 4 are flagged, so no population was detectably lost.
  - Without integration, 10 are flagged: above chance, concentrated in a few halves, and in 2 of them the half holds fewer than half as many of the cluster's nuclei as its subsets.
  - The Sst merge recurs in 1 of 6 reruns: a seed event.
- **6. ALL:**
  - The chemistry, region and sort halves are shown as pending, with the expectation stated: they will "change" by construction, and the sorted half also holds GSE327289.
  - This holds even after ALL's tables arrive, until B4 compares them with draws stratified by library type. The switch for that is `ALL_LIBRARY_PENDING` in the script.
- **Also from the review:**
  - The female half's neighbourhoods are consistently a little low in the custom object (1st–9th percentile over 7 runs), and the fable5.1 result is called the clean one.
  - The fable5.1 ceiling sentence is corrected: that baseline keeps every donor, so it is not the comparison for a half.
  - Table 4.1 gains a "Review's recount" column showing the review's later snapshot (85–99 subsets per half). It disappears once B4's own tables have as many subsets.

The summary verdicts for the matrix now give age in excGSE263468 as "no detectable effect", with a note that the interim "changes" came from the review's correction. The ALL chemistry, region and sort rows show "awaiting result", with the same expectation.

## When B4's corrected tables arrive

- **Override list:** if B4's corrected table says "holds", the § mark drops by itself. If B4 deliberately keeps "changes", the review override would contradict it, so I would then empty the override list (`REVIEW_OVERRIDES` in the script).
- **ALL:** rerun `--fetch-umaps`. The library-flag switch stays on until B4 reruns those halves against stratified draws.

No shared files need changing.
</subagent>
