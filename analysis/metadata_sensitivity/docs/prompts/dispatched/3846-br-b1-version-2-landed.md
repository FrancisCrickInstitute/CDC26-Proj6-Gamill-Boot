---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3846
dispatched: 2026-11-13T14:22Z
agent: general
description: BR: B1 version 2 landed
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
B1 version 2 has landed (`metadata_structure/report.md`, §0 lists the changes). Its design-fixed tables are in the format RS3's script reads. RS3 is updating section 3 now and will tell you which summary values change. Points for the summary and section 1, to check against B1's tables:

- **Shared files.** `donor_flags.tsv` and `library_flags.tsv` gained columns, and no existing value changed. Section 1's metadata facts now come from B1's corrected `README.md`:
  - GSE243292 is male by both XIST and chrY;
  - GSE243292 used a v2-generation kit, most likely 3′ v2;
  - in GSE327289, contrast AD with control within the AD batch or with batch in the model.
- **AD vs control in the embedding.** It exceeds the null in ALL custom only, and is not separable from age there.
- **New post hoc AD candidate.** Lamp5 interneurons in ALL custom: +3.9 points of AD donors' inhibitory neurons, p 0.0006, positive in all five studies. It was found among about 340 tests, and could equally be a loss of other inhibitory types. A review follow-up of B1 version 2 is under way.
- **The astrocyte shift.** It is a weak, unreplicated candidate.

Take these, with RS3's section, in the next render. If B2 or B4 is close, wait for them instead of rendering twice.
