def harmonised_sample_id(tag, study, sample):  # copied from B1 scripts/common.py
    s = str(sample)
    if tag == "EXC_custom":
        s = s.split(":", 1)[1]
        if study == "GSE243292":
            s = "S" + s.replace("sample", "")
        elif study == "GSE284141":
            s = "S%02d" % int(s.lstrip("S"))
        return f"{study}_{s}"
    if tag == "EXC_clawbio":
        return f"{study}_{s}"
    rest = s.split("_", 1)[1]
    if study == "GSE243292" and not rest.startswith("S"):
        rest = "S" + rest
    if study == "GSE284141" and not rest.startswith("S"):
        rest = "S%02d" % int(rest)
    return f"{study}_{rest}"
