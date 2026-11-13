---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4191
received: 2026-11-13T14:48Z
agent_session: ses_e2adcfccfffevYxGw6u90bB0fv
state: completed
description: RS4: build section 4 from B4 interim
---
<subagent sessionID="ses_e2adcfccfffevYxGw6u90bB0fv" state="completed" description="RS4: build section 4 from B4 interim">
Section 4 now builds from B4's interim results, and `assemble.py` fills it completely. **BR can now set B4 to included in `analyses.json`, with a note such as "interim, 14:40 UTC hand-back"**, and run the script as usual.

## 1. The guard
- **Before B4 is included:** the script checks `included("B4")` before it opens any B4 file. With B4 not included it writes the pending block and reads nothing of B4's.
- **Empty or missing tables:** they count as not there. That is what broke the build: EXC_custom's `ceiling.tsv` is empty.
- **Refreshing:** every run first deletes its own earlier outputs (figures, tables, fragments, the summary verdicts). A part that disappears or changes leaves nothing stale behind.
- **Checking a build early:** `--assume-included` builds the section as if B4 were included. I used it for the checks below. The real build currently holds that interim section, so if BR rebuilds before setting the flag, section 4 goes back to pending.

## 2. Section 4 now (interim)
- **Interim box at the top, built from the tables:**
  - **Final:** the fable5.1 sex check (100 subsets per half), and fable5.1's ceiling at 50,000 nuclei.
  - **Interim:** the 8 testable custom excGSE263468 halves, with 51–61 of 100 subsets per half so far (rest about 15:40 UTC).
  - **Pending:** the 12 halves not separable from study (verdict fixed by design), the custom ceiling (about 15:00 UTC), and ALL (50 subsets per half, about 17:30 UTC).
- **What it shows:**
  - Table 4.1, with the 12 pending halves collapsed into one row per flag.
  - Figures 4.1–4.3. The UMAPs are built from coordinates fetched with `--fetch-umaps`: the full data plus the 8 halves.
  - The ceiling and ALL appear as pending lines. The ceiling line quotes the parts already in: fable5.1's ceiling at 50,000 nuclei (median AMI 0.842), and B4's clustering against each team's own (AMI 0.89 custom, 0.86 fable5.1).
- **Text:** written from B4's interim report and checked against its tables. It covers:
  - Sex holds in both teams' objects, with and without integration.
  - Age < 72 y changes with Harmony only (p 0.019, 52 of 100 subsets). 92% of that half's nuclei come from a study that is whole in every subset. B4 reads it as confounded with tauopathy subtype in GSE327289.
  - Age ≥ 72 y is borderline.
  - The per-cluster losses are at chance level (4 of 156); only the Sst merge in the female half recurs without integration.
- **GSE327289 caveat:** it has its own paragraph and is marked ‡ on the halves it bears on (both APOE4 halves and both age halves), in the table, the figures, the caveats and the summary entry. These halves are picked by a rule on the tables: GSE327289 is among at most two studies the flag divides.
- **Where my numbers differ from B4's text (my text follows the tables):**
  - fable5.1 per-cluster losses are 1 of 43 with Harmony but 1 of 58 without; B4 wrote "1 of 43 in each arm".
  - Without integration, AMI is higher in 88% of runs, not in every run.
  - The sex percentile range is 12th–89th, because I also counted mean best Jaccard without integration.

## 3. For BR
- **Summary matrix:** once B4 is included, the summary reads B4's verdicts. Age in excGSE263468 shows as "matters", following the pre-registered rule. Its detail reads: interim, with Harmony only, read without integration (GSE327289). BR may want to add a review mark (†) there. ALL rows show "awaiting result".
- **No shared files need changing.**

## When B4's final tables land
1. Rerun `--fetch-umaps` to pick up ALL's and any changed halves.
2. Run the script. The interim box shrinks part by part on its own.

The expected finishing times sit in the script (`SCHEDULE`) and show only while a part is unfinished; if B4 slips, they need updating. B4's interpretations appear only while their half still changes or is borderline. I will still revise the text against B4's final `report.md`.
</subagent>
