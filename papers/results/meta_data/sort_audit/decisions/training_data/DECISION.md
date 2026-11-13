---
status: proposed
decision: training_data / both classifiers × seven studies
table: decision.tsv (training_data.tsv identical): classifier, accession, in_training_data (no, possible, yes), evidence, verified, inferred, sources
made_by: A13 agent (Claude Opus 5.5, OpenCode), 2026-11-13
accepted_by:
---

# Were the studies under test in the classifiers' training data?

## Answer

| | GSE263468 | GSE243292 | GSE303823 | GSE284141 | GSE327289 | GSE138852 | GSE287652 |
|---|---|---|---|---|---|---|---|
| Pan-human Azimuth | no (inferred) | no (inferred) | no (inferred) | no (inferred) | no (inferred) | **possible** | no (inferred) |
| SEA-AD reference (MapMyCells) | no | no | no | no | no | no | no |

**Pan-human Azimuth.** Its corpus is CELLxGENE Census 2023-05-15 (123 datasets) plus DISCO's tissue atlases (brain: `disco_brain_v01`, 2022-08) and other sources without brain. Six studies were deposited after both dates (GEO submission 2023-09 to 2026-04; GSE327289's sister series GSE268599 in 2024-05), and none appears in the training repository. **GSE138852 (Grubman 2019) is the exception**: public since 2019-10, so it could have been taken. It cannot have come from Census (no CELLxGENE collection carries its DOI today) and the repository never names it, but whether DISCO's brain atlas includes it was not established. Its 13,214 nuclei are a pool study, not a sorted one, so this matters for the comparison with the authors' labels and for calibration, not for the negative test of GSE263468 or GSE327289.

**SEA-AD.** The reference is SEA-AD's own middle temporal gyrus nuclei from Adult Changes in Thought and UW ADRC donors. Each study's paper names another tissue source (UCLA, NIH NeuroBioBank, Stanford; Penn CNDR; Parkinson's UK; Newcastle, Bristol, UC Irvine; Massachusetts ADRC; Victorian Brain Bank; Bellvitge and Netherlands Brain Bank), so none is in it. The file's cell list was not opened.

## Verified, and inferred

- **Verified by A13**: GEO dates of GSE138852, GSE287652, GSE327289, GSE268599; GSE138852's absence from CELLxGENE's 406 public collections; zero hits for the three new accessions, GSE268599, PRJNA577618 and "Grubman" in the training repository; each study's tissue source from its paper.
- **Taken from the earlier agent** (handback 1357): the four Tier 1 studies against the repository and the Census 2023-05-15 dataset table.
- **Inferred**: every "no" for Pan-human Azimuth rests on dates, because the repository lists neither the 123 Census datasets nor DISCO's brain projects. GSE138852 stays "possible" until DISCO's brain project list is checked.

## Related facts that inflate agreement without being training data

1. **The two classifiers are not independent.** Census's brain pool, from which Pan-human Azimuth's 123 datasets were drawn, contains SEA-AD's middle temporal gyrus cells (the repository's download notebook lists that tissue); whether they were retained is not stated. Its brain labels were transferred from the Human Brain Cell Atlas (Siletti et al.). Second-classifier agreement (spec 6.7 rule 4) is therefore weaker evidence than two independent methods.
2. **GSE263468's authors aligned their clusters with SEA-AD** (scANVI against SEA-AD DLPFC; BICCN subclass per cluster), so their labels and MapMyCells' SEA-AD labels may agree more than independent labellings would.
3. **Both teams' curated labels are built on Allen MTG references** (MapMyCells on SEA-AD for custom; CellTypist Adult_Human_MTG for fable5.1's neuron subclasses), so comparing them with our SEA-AD labels is not an independent check.
4. **GSE129308**, a sorted dataset of a later run, is in Census 2023-05-15 (earlier agent); if that run happens, its Pan-human Azimuth row must be "possible".
5. The SEA-AD reference was built mostly from NeuN-sorted nuclei (spec section 8), so it is not an independent safeguard against a type a neuronal gate loses.
