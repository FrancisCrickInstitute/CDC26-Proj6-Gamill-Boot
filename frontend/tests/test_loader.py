from data.loader import STUDIES_FILE, background_path, gse_id, load_evaluations, load_studies


def test_evaluations_columns():
    df = load_evaluations()
    assert {"Analysis model", "Skills", "Time of judgement", "Analysis began", "Analysis finished", "Verdict", "Warnings"} <= set(df.columns)
    assert (df["Skills"] != "").all()
    assert (df["Warnings"] >= 0).all()


def test_evaluations_missing_file(tmp_path):
    assert load_evaluations(tmp_path / "nope.csv").empty


def test_gse_id_from_markdown_link():
    assert gse_id("[GSE263468](datasets/GSE263468/background.md)") == "GSE263468"
    assert gse_id("no accession") == ""


def test_only_tier_1_and_2():
    df = load_studies()
    assert len(df) > 0
    assert set(df["Tier"]) <= {1, 2}


def test_columns_and_order():
    df = load_studies()
    assert {"GSE ID", "Tier", "Rank", "Score", "Title", "Known errata"} <= set(df.columns)
    assert "GSE" not in df.columns and "Rank / score" not in df.columns
    assert list(df["Rank"]) == sorted(df["Rank"])
    assert df["GSE ID"].str.fullmatch(r"GSE\d+").all()


def test_background_path_rejects_bad_ids():
    assert background_path("../../etc/passwd") is None
    assert background_path("") is None


def test_every_study_has_background_notes():
    df = load_studies()
    missing = [g for g in df["GSE ID"] if background_path(g) is None]
    assert not missing, f"No background.md for {missing} (looked under {STUDIES_FILE.parent / 'datasets'})"
