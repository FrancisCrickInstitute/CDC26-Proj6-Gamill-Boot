import pytest

from data.uos import dx_columns, filter_uos, load_uos, nuclei_composition, pmi_max, pmi_value, share_column, sort_category


@pytest.fixture(scope="module")
def uos():
    return load_uos()


def _all(df, **overrides):
    args = dict(
        sources=list(df["GSE"].unique()),
        diagnoses=dx_columns(df),
        areas=list(df["Brain area"].unique()),
        donors=(int(df["Donors"].min()), int(df["Donors"].max())),
        sorting="All",
        tissue="All",
        pmi=(0, pmi_max(df)),
    )
    args.update(overrides)
    return filter_uos(df, **args)


@pytest.mark.parametrize(
    "text, expected",
    [
        ("1–44 (median 14)", 14),
        ("8–53.5 (median 27.75)", 27.75),
        ("16.8 ± 6.8 (group mean ± s.d.)", 16.8),
        ("4–84", 44),
        ("12", 12),
        ("Not reported", None),
    ],
)
def test_pmi_value(text, expected):
    assert pmi_value(text) == expected


def test_sort_category():
    assert sort_category("Sorted (FANS)") == "Sorted"
    assert sort_category("Unsorted") == "Unsorted"
    assert sort_category("Mixed: C1–C3 sorted, C4 unsorted") == "Mixed"


def test_defaults_keep_every_row(uos):
    assert len(_all(uos)) == len(uos)


def test_single_diagnosis(uos):
    picks = _all(uos, diagnoses=["Dx: Pick's disease"])
    assert len(picks) > 0 and picks["Dx: Pick's disease"].all()


def test_empty_selection_shows_nothing(uos):
    assert len(_all(uos, sources=[])) == 0
    assert len(_all(uos, diagnoses=[])) == 0


def test_cell_class_filter(uos):
    shown = _all(uos, cell_classes=["Microglia"])
    assert len(shown) > 0 and set(shown["Cell class (harmonised)"]) == {"Microglia"}
    assert len(_all(uos, cell_classes=[])) == 0


def test_assay_filter(uos):
    shown = _all(uos, assays=["DropSeq"])
    assert len(shown) > 0 and set(shown["Assay"]) == {"DropSeq"}
    assert len(_all(uos, assays=[])) == 0


def test_sorting_includes_mixed(uos):
    shown = _all(uos, sorting="Unsorted")
    assert set(shown["Sort category"]) <= {"Unsorted", "Mixed"}


def test_dx_shares_sum_to_one(uos):
    shares = uos[[share_column(c) for c in dx_columns(uos)]].sum(axis=1)
    assert shares.round(9).eq(1).all()


def test_most_specific_dx_wins(uos):
    picks = uos[uos["Dx: Pick's disease"]]
    assert (picks[share_column("Dx: Pick's disease")] == 1).all()
    assert (picks[share_column("Dx: Primary tauopathy")] == 0).all()


def test_composition_bars_match_total(uos):
    shown = _all(uos, sources=["GSE327289", "GSE284141"])
    total = int(shown["Nuclei (Post Processing)"].sum())
    comp = nuclei_composition(shown)
    assert list(comp) == ["Source", "Disease state", "Area", "Cell type"]
    for items in comp.values():
        assert abs(sum(n for _, n in items) - total) <= len(items)  # rounding only


def test_pmi_unknown_toggle(uos):
    assert _all(uos)["PMI value"].isna().any()
    assert _all(uos, include_unknown_pmi=False)["PMI value"].notna().all()


def test_pmi_range(uos):
    shown = _all(uos, pmi=(20, pmi_max(uos)), include_unknown_pmi=False)
    assert len(shown) > 0 and (shown["PMI value"] >= 20).all()
