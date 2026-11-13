---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2604
received: 2026-11-13T13:24Z
agent_session: ses_e2b373f7cffecM5ZPvEq0IbbAi
state: completed
description: Restart B5 after stall
---
<subagent sessionID="ses_e2b373f7cffecM5ZPvEq0IbbAi" state="completed" description="Restart B5 after stall">
I've finished B5. All 59 claims are mapped and every testable one was run, but the core question gets a thin answer. The 9 claims reproduced in the full data have no flag half large enough to test them in, so I can't show any of them holding in every half. No claim depends on a flag beyond what losing donors explains.

**What I ran** (on NEMO, all jobs finished; every claim tested inside its own study)
- One fixed method per claim type, chosen before any half was tested: donors' counts summed per cell type, compared with edgeR (a negative-binomial model). Claims comparing a subtype with a reference state were compared within each donor.
- Inclusion rules: a donor needs at least 10 nuclei of the cell type, and a comparison needs at least 3 donors per group, in the full data and in any half.
- For each half with enough donors: the half's verdict, 200 random donor subsets of the same size, and a flag-by-condition interaction for the claim's gene using all donors.

**Results**
- **Reproduced in the full data: 9 of the 41 testable claims.** The other 32 point the way the paper says but miss its significance threshold. None is contradicted.
  - Chia 2025: C01, C02, C04, C05, C06 (MSR1 in microglia, HSPA1A in oligodendrocytes). These pass only the registry's uncorrected P < 0.05 threshold; none survives correction for testing many genes.
  - Rodriguez-Rodriguez 2025: C01 (BIN1, oligodendrocytes), C03 (RELN, inhibitory neurons, uncorrected P), C09 (AQP4, Astro_s2), C11 (FGF1, Inh_s1).
- **Holding in every half: none can be shown.** A sex split leaves only 2 controls per half in Chia and 2 donors per group in Rodriguez-Rodriguez, below the 3-donor rule. No other flag varies inside those two studies.
- **Depending on a flag beyond donor loss: none.**
  - Only Estrella 2026 (14 claims) and the 3 adapted Farrell claims have halves large enough to test. Those claims are not reproduced in the full data either, and random subsets of the same size reproduce them in only 0–14% of draws.
  - The claimed direction held in 61 of those 62 claim-halves. The one exception (Farrell C03, PMI ≥ 26.5 h) is within what random subsets give.
  - 5 of 51 interaction tests reached uncorrected p < 0.05 (Chia C01, C02, C03, C05 and Farrell C05, all by sex), about what chance predicts (2.6). All rest on cells with fewer than 3 donors, and none survives correction (lowest corrected value 0.077).
- **Flags that cannot split any study:** chemistry, region and sort never vary inside a study, so filtering on them keeps or drops whole studies. The study flag doesn't apply because every claim is tested within its own study.

**Untestable (18 claims) and why**
- **Nguyen C01–C11:** the homeostatic reference state has 229 nuclei, 173 of them from one donor. At most 2 donors have 10 or more nuclei in both states.
- **Grubman C01–C03 (endothelial):** only 1 AD library reaches 10 endothelial nuclei.
- **Grubman C11:** a2 is an AD-only subcluster (213 of its 219 nuclei come from one AD library), so AD against control within a2 can't be formed.
- **Grubman C12:** the registry leaves the OPC subpopulation unmapped. Where the paper's comparisons differed from the registered one, I did not substitute them.
- **Farrell C01, C02:** the authors deposited no cell-type labels, and no cluster reached the 70% majority I set in advance for naming it endothelial or pericyte.

**Provisional or separate**
- Farrell C03–C05 were tested only as an adaptation: the authors' clusters named by our Pan-human Azimuth labels, at broad-class level. The paper's claims are about subtypes. They are reported separately and are not among the 9.
- I added a post hoc Nguyen run with a 3-nucleus floor, outside all counts. CD163 in ARM microglia and FTL/FTH1 in dystrophic microglia are reproduced there; the APOE4 split shows nothing beyond donor loss.
- Sex is inferred from gene expression for GSE243292 (all men) and GSE287652. I did not use B2's pseudobulk because its `PSEUDOBULK_README.md` was absent at 13:01; I built my own from the per-study objects.
- Nothing was pushed to GitHub, and I wrote in no other agent's folder.

Everything is in `analyses/metadata_sensitivity_claims/` and on NEMO in `results/sort_audit/analyses/metadata_sensitivity_claims/`:
- `report.md` (leads with the claim-by-half table)
- `methods.md`
- `tables/claim_mapping.tsv` (the claim-to-data mapping with reasons)
- `actions_reasons_log.txt`
- `scripts/`
</subagent>
