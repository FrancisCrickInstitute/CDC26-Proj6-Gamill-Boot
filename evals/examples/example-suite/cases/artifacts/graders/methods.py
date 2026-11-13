from cdc_eval.graders import method


@method("jaccard")
def jaccard(observed, reference):
    a, b = set(observed), set(reference)
    return {"jaccard": len(a & b) / len(a | b) if a | b else 0.0, "n_observed": float(len(a))}
