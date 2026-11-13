from cdc_eval.graders import register
from cdc_eval.model import ScoreItem


@register("wrote-composition")
def wrote_composition(trial, evidence):
    found = "tables/composition.csv" in evidence.outputs
    return [ScoreItem(item="composition", value=1.0 if found else 0.0, rationale=f"{len(evidence.outputs)} outputs")]
