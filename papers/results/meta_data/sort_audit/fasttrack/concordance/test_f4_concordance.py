"""Tests for f4_concordance.py on the synthetic table of make_synthetic.py.

Every count-table result is checked against a brute-force computation from the cells themselves
(including the leave-one-donor-out values), and kappa, ARI and AMI against scikit-learn.

    pytest -q test_f4_concordance.py        (or: python test_f4_concordance.py, without pytest)
"""

from __future__ import annotations

import math
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_mutual_info_score, adjusted_rand_score, cohen_kappa_score

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import f4_cell_mapping as fm  # noqa: E402
import f4_concordance as f4  # noqa: E402
import f4_trajectories as ft  # noqa: E402
import make_synthetic as syn  # noqa: E402

_CACHE: dict = {}


def build_and_run(df: pd.DataFrame, f2: pd.DataFrame | None, tmp: Path, tag: str, extra=()) -> Path:
    """F1-format table -> cell mapping -> statistics, as the real run does."""
    df.to_csv(tmp / f"{tag}_cells.tsv.gz", sep="\t", index=False)
    f2dir = None
    if f2 is not None:
        f2dir = tmp / f"{tag}_f2"
        f2dir.mkdir(exist_ok=True)
        f2.to_csv(f2dir / "labels.tsv.gz", sep="\t", index=False)
        (f2dir / "READY").write_text("ok")
    args = ["--cells", str(tmp / f"{tag}_cells.tsv.gz"), "--out", str(tmp / tag)]
    if f2dir:
        args += ["--f2-dir", str(f2dir)]
    assert fm.main(args) == 0
    assert f4.main(["--mapping", str(tmp / tag / "cell_mapping.tsv.gz"), "--out", str(tmp / tag), *extra]) == 0
    return tmp / tag


def run_once():
    """Synthetic inputs and one full run, shared by the tests."""
    if "out" in _CACHE:
        return _CACHE
    tmp = Path(tempfile.mkdtemp(prefix="f4test_"))
    df, f2, truth = syn.make(seed=7, scale=0.6)
    out = build_and_run(df, f2, tmp, "main")
    assert ft.main(["--mapping", str(out / "cell_mapping.tsv.gz"), "--out", str(out)]) == 0
    m = pd.read_csv(out / "cell_mapping.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
    calls = m[f4.META].copy()
    for n in f4.SOURCE_ORDER:
        if f"{n}_class" in m.columns:
            calls[f"{n}_state"] = np.array(f4.STATES, dtype=object)[f4.states_from_mapping(m, n)]
    calls["authors_label"] = m["authors_label"]
    _CACHE.update(tmp=tmp, out=out, df=df, f2=f2, mapping=m, calls=calls,
                  per_class=pd.read_csv(out / "per_class_jaccard.tsv", sep="\t"),
                  summary=pd.read_csv(out / "summary_metrics.tsv", sep="\t"),
                  accounting=pd.read_csv(out / "cell_accounting.tsv", sep="\t"),
                  transitions=pd.read_csv(out / "transitions.tsv", sep="\t"),
                  contrasts=pd.read_csv(out / "contrasts_vs_authors.tsv", sep="\t"),
                  fwd=pd.read_csv(out / "trajectories_authors_to_source.tsv.gz", sep="\t", dtype={"author_label": str},
                                  keep_default_na=False))
    return _CACHE


def subset_cells(calls: pd.DataFrame, study: str, subset: str) -> pd.DataFrame:
    c = calls[calls["study"] == study]
    if subset == "all":
        return c
    for part in subset.split("&"):
        k, v = part.split("=")
        c = c[c["fraction" if k == "fraction" else "chemistry_family"] == v]
    return c


def shared_set(calls, study, a, b):
    c = calls[calls["study"] == study]
    ea = set(c[f"{a}_state"]) & set(f4.CLASSES)
    eb = set(c[f"{b}_state"]) & set(f4.CLASSES)
    return ea & eb


def brute_jaccard(c, a, b, k, shared, den):
    sa, sb = c[f"{a}_state"], c[f"{b}_state"]
    if den == "both_labelled":
        keep = sa.isin(shared) & sb.isin(shared)
        sa, sb = sa[keep], sb[keep]
    inter = ((sa == k) & (sb == k)).sum()
    union = ((sa == k) | (sb == k)).sum()
    return inter, union


PAIRS = [("SYN263468", "all", "authors", "azimuth"), ("SYN263468", "fraction=neun_sorted", "authors", "f2_mmc"),
         ("SYN263468", "fraction=unsorted&chemistry=dropseq", "custom_mmc", "fable"),
         ("SYN243292", "all", "authors", "custom_curated"), ("SYN138852", "all", "authors", "fable")]


def test_statuses_partition_every_subset():
    r = run_once()
    acc = r["accounting"]
    for (study, subset, a, b), g in acc.groupby(["study", "subset", "source_a", "source_b"]):
        n = len(subset_cells(r["calls"], study, subset))
        assert g["n_cells"].sum() == n == g["n_subset_cells"].iloc[0], (study, subset, a, b)
        assert abs(g["share"].sum() - 1) < 1e-9


def test_statuses_match_cells():
    r = run_once()
    for study, subset, a, b in PAIRS:
        c = subset_cells(r["calls"], study, subset)
        shared = shared_set(r["calls"], study, a, b)
        sa, sb = c[f"{a}_state"], c[f"{b}_state"]
        compared = int((sa.isin(shared) & sb.isin(shared)).sum())
        absent_a = int(((sa == "absent") & (sb != "absent")).sum())
        acc = r["accounting"].query("study == @study and subset == @subset and source_a == @a and source_b == @b")
        got = dict(zip(acc["status"], acc["n_cells"]))
        assert got.get("compared", 0) == compared
        assert got.get(f"absent_from_{a}", 0) == absent_a


def test_cells_outside_the_authors_object_are_absent_not_unlabelled():
    r = run_once()
    df = r["df"]
    out_obj = df["author_in_object"] == "false"
    assert out_obj.any()
    calls = r["calls"].set_index("cell_key")
    assert (calls.loc[df.loc[out_obj, "cell_key"], "authors_state"] == "absent").all()
    empty_in_obj = (df["author_class"] == "") & ~out_obj
    assert empty_in_obj.any()
    assert (calls.loc[df.loc[empty_in_obj, "cell_key"], "authors_state"] == "no_label").all()
    acc = r["accounting"].query("study == 'SYN243292' and subset == 'all' and source_a == 'authors' "
                                "and source_b == 'azimuth'")
    got = dict(zip(acc["status"], acc["n_cells"]))
    assert got["absent_from_authors"] == int((out_obj & (df["study"] == "SYN243292")).sum())


def test_transitions_are_the_crosstab():
    r = run_once()
    for study, subset, a, b in PAIRS:
        c = subset_cells(r["calls"], study, subset)
        ct = c.groupby([f"{a}_state", f"{b}_state"]).size()
        tr = r["transitions"].query("study == @study and subset == @subset and source_a == @a and source_b == @b")
        got = tr.set_index(["state_a", "state_b"])["n_cells"]
        assert got.sort_index().to_dict() == {k: int(v) for k, v in ct.sort_index().items()}
        rows = tr.groupby("state_a")["share_of_a"].sum()
        assert np.allclose(rows.to_numpy(), 1)


def test_per_class_jaccard_and_jackknife_match_cells():
    r = run_once()
    pc = r["per_class"]
    for study, subset, a, b in PAIRS:
        c = subset_cells(r["calls"], study, subset)
        shared = shared_set(r["calls"], study, a, b)
        for den in ("both_labelled", "all_cells"):
            rows = pc.query("study == @study and subset == @subset and source_a == @a and source_b == @b "
                            "and denominator == @den and in_shared_set")
            assert set(rows["class"]) == shared
            for _, row in rows.iterrows():
                k = row["class"]
                inter, union = brute_jaccard(c, a, b, k, shared, den)
                assert row["n_intersection"] == inter and row["n_union"] == union
                if union < 30:
                    assert row["suppressed"] and math.isnan(row["jaccard"])
                    continue
                assert abs(row["jaccard"] - inter / union) < 1e-9
                # leave each donor out, recomputed from the cells
                loo = []
                for d in c["donor"].unique():
                    i2, u2 = brute_jaccard(c[c["donor"] != d], a, b, k, shared, den)
                    _, u_d = brute_jaccard(c[c["donor"] == d], a, b, k, shared, den)
                    if u_d > 0 and u2 > 0:
                        loo.append(i2 / u2)
                loo = np.array(loo)
                if len(loo) >= 2:
                    assert abs(row["loo_min"] - loo.min()) < 1e-9 and abs(row["loo_max"] - loo.max()) < 1e-9
                    kk = len(loo)
                    pseudo = kk * inter / union - (kk - 1) * loo
                    if pseudo.std(ddof=1) > 1e-12:
                        from scipy import stats
                        half = stats.t.ppf(0.975, kk - 1) * pseudo.std(ddof=1) / math.sqrt(kk)
                        assert abs(row["jk_dm1_lo"] - max(0, pseudo.mean() - half)) < 1e-9
                        assert abs(row["jk_dm1_hi"] - min(1, pseudo.mean() + half)) < 1e-9
                assert 0 <= row["wilson_lo"] <= row["jaccard"] <= row["wilson_hi"] <= 1


def test_summary_matches_sklearn_and_cells():
    r = run_once()
    sm = r["summary"]
    for study, subset, a, b in PAIRS:
        c = subset_cells(r["calls"], study, subset)
        shared = shared_set(r["calls"], study, a, b)
        keep = c[f"{a}_state"].isin(shared) & c[f"{b}_state"].isin(shared)
        x, y = c.loc[keep, f"{a}_state"], c.loc[keep, f"{b}_state"]
        got = sm.query("study == @study and subset == @subset and source_a == @a and source_b == @b "
                       "and denominator == 'both_labelled'").set_index("metric")["estimate"]
        assert abs(got["kappa"] - cohen_kappa_score(x, y)) < 1e-9
        assert abs(got["ari"] - adjusted_rand_score(x, y)) < 1e-9
        assert abs(got["ami"] - adjusted_mutual_info_score(x, y)) < 1e-6
        agree = (x == y).mean()
        assert abs(got["agreement"] - agree) < 1e-9
        assert abs(got["pooled_jaccard"] - agree / (2 - agree)) < 1e-9
        # all-cells agreement: same class of S on both sides, over every cell of the subset
        allc = sm.query("study == @study and subset == @subset and source_a == @a and source_b == @b "
                        "and denominator == 'all_cells'").set_index("metric")["estimate"]
        same = (c[f"{a}_state"] == c[f"{b}_state"]) & c[f"{a}_state"].isin(shared)
        assert abs(allc["agreement"] - same.mean()) < 1e-9
        inter = sum(brute_jaccard(c, a, b, k, shared, "all_cells")[0] for k in shared)
        union = sum(brute_jaccard(c, a, b, k, shared, "all_cells")[1] for k in shared)
        assert abs(allc["pooled_jaccard"] - inter / union) < 1e-9
        assert math.isnan(allc["ari"]) and math.isnan(allc["ami"])


def test_summary_jackknife_matches_cells():
    r = run_once()
    study, subset, a, b = PAIRS[0]
    c = subset_cells(r["calls"], study, subset)
    shared = shared_set(r["calls"], study, a, b)
    keep = c[f"{a}_state"].isin(shared) & c[f"{b}_state"].isin(shared)
    cc = c[keep]
    loo = np.array([cohen_kappa_score(cc.loc[cc.donor != d, f"{a}_state"], cc.loc[cc.donor != d, f"{b}_state"])
                    for d in cc["donor"].unique()])
    row = r["summary"].query("study == @study and subset == @subset and source_a == @a and source_b == @b "
                             "and denominator == 'both_labelled' and metric == 'kappa'").iloc[0]
    assert abs(row["loo_min"] - loo.min()) < 1e-9 and abs(row["loo_max"] - loo.max()) < 1e-9
    k = len(loo)
    pseudo = k * row["estimate"] - (k - 1) * loo
    assert abs(row["jk_estimate"] - pseudo.mean()) < 1e-9
    assert row["n_donors"] == k


def test_identical_labellings_agree_perfectly():
    r = run_once()
    df = r["df"].copy()
    df["fab_class"], df["fab_in_final"] = df["author_class"], "true"
    df["fab_fine"] = df["author_label"]
    build_and_run(df, None, r["tmp"], "ident")
    tmp = r["tmp"]
    pc = pd.read_csv(tmp / "ident" / "per_class_jaccard.tsv", sep="\t")
    sel = pc.query("source_a == 'authors' and source_b == 'fable' and in_shared_set and not suppressed")
    assert len(sel) and (sel["jaccard"] == 1).all()
    assert (sel["wilson_lo"] < 1).all() and (sel["wilson_hi"] == 1).all()  # never a zero-width interval
    sm = pd.read_csv(tmp / "ident" / "summary_metrics.tsv", sep="\t")
    sel = sm.query("source_a == 'authors' and source_b == 'fable' and denominator == 'both_labelled' "
                   "and metric in ['kappa', 'ari', 'ami', 'pooled_jaccard', 'macro_jaccard']")
    assert np.allclose(sel["estimate"], 1)


def test_not_comparable_and_suppressed():
    r = run_once()
    pc = r["per_class"]
    nc = pc.query("study == 'SYN243292' and subset == 'all' and source_a == 'authors' and source_b == 'azimuth'"
                  " and not in_shared_set")
    assert set(nc["class"]) >= {"mural", "fibroblast", "other_myeloid", "lymphoid"}
    assert nc["jaccard"].isna().all() and (nc["verdict"] == "not_comparable").all()
    assert nc["note"].str.contains("authors never uses").all()
    small = pc[(pc["n_union"] < 30) & pc["in_shared_set"]]
    assert len(small) and small["jaccard"].isna().all() and small["suppressed"].all()


def test_invariant_to_row_and_donor_order():
    r = run_once()
    df = r["df"].sample(frac=1, random_state=3).reset_index(drop=True)
    names = {d: f"zz{i:03d}" for i, d in enumerate(sorted(df["donor"].unique(), reverse=True))}
    df["donor"] = df["donor"].map(names)
    tmp = r["tmp"]
    build_and_run(df, r["f2"], tmp, "shuffled")
    for name in ("per_class_jaccard", "summary_metrics"):
        a = pd.read_csv(r["out"] / f"{name}.tsv", sep="\t")
        b = pd.read_csv(tmp / "shuffled" / f"{name}.tsv", sep="\t")
        keys = [c for c in ("study", "subset", "source_a", "source_b", "denominator", "class", "metric")
                if c in a.columns]
        a, b = a.sort_values(keys).reset_index(drop=True), b.sort_values(keys).reset_index(drop=True)
        num = a.select_dtypes("number").columns
        assert np.allclose(a[num].to_numpy(float), b[num].to_numpy(float), equal_nan=True, atol=1e-9)


def test_contrasts_are_paired_differences():
    r = run_once()
    cr = r["contrasts"]
    row = cr.query("study == 'SYN263468' and subset == 'all' and source_x == 'fable' and source_y == 'azimuth' "
                   "and denominator == 'common_cells' and metric == 'pooled_jaccard'").iloc[0]
    c = r["calls"][r["calls"]["study"] == "SYN263468"]
    s3 = shared_set(r["calls"], "SYN263468", "authors", "azimuth") & shared_set(r["calls"], "SYN263468",
                                                                                 "authors", "fable")
    keep = c["authors_state"].isin(s3) & c["azimuth_state"].isin(s3) & c["fable_state"].isin(s3)
    cc = c[keep]
    ax = (cc["authors_state"] == cc["fable_state"]).mean()
    ay = (cc["authors_state"] == cc["azimuth_state"]).mean()
    assert abs(row["x_estimate"] - ax / (2 - ax)) < 1e-9 and abs(row["y_estimate"] - ay / (2 - ay)) < 1e-9
    assert abs(row["difference"] - (row["x_estimate"] - row["y_estimate"])) < 1e-9
    assert row["n_cells"] == len(cc)
    # planted: Azimuth swaps ~5% of cells, fable ~2%, so fable agrees better with the authors
    assert row["difference"] > 0


def test_planted_rates_recovered():
    r = run_once()
    sm = r["summary"].query("study == 'SYN263468' and subset == 'all' and source_a == 'authors' "
                            "and denominator == 'both_labelled' and metric == 'agreement'").set_index("source_b")
    # authors carry the true class; swap rates were 5% (azimuth), 4% (f2_mmc), 2% (fable), 2.5% (clawbio)
    assert sm.loc["fable", "estimate"] > sm.loc["azimuth", "estimate"]
    for src, err in (("azimuth", 0.05), ("f2_mmc", 0.04), ("fable", 0.02), ("clawbio", 0.025)):
        assert abs((1 - sm.loc[src, "estimate"]) - err) < 0.02, (src, sm.loc[src, "estimate"])


def test_relation_rules():
    rel = fm.relation
    assert rel("Ast", "astrocyte", "class", "", "Astrocytes", "astrocyte", "class", "") == ("same", "both_class_level")
    assert rel("Astrocyte", "astrocyte", "class", "", "Astrocytes", "astrocyte", "class", "") == ("same", "")
    assert rel("Ex", "excitatory_neuron", "class", "", "L2/3 IT", "excitatory_neuron", "subtype", "") == ("finer", "")
    assert rel("Ex1:[CUX2]", "excitatory_neuron", "subtype", "", "Excitatory", "excitatory_neuron", "class", "") \
        == ("coarser", "")
    r2 = rel("Ex1:[CUX2]", "excitatory_neuron", "subtype", "", "L2/3 IT", "excitatory_neuron", "subtype", "")
    assert r2[0] == "not_comparable" and "no_crosswalk" in r2[1]
    assert rel("Ast", "astrocyte", "class", "", "Oligo", "oligodendrocyte", "class", "")[0] == "different"
    assert rel("Ast", "astrocyte", "class", "", "", "", "", "dropped_by_qc") == ("missing", "dropped_by_qc")
    assert rel("7", "", "", "no_class", "Astro", "astrocyte", "class", "") == ("not_comparable", "authors_no_class")
    lv = fm.levels(pd.Series(["Astrocyte", "Fibrous astro", "Protoplasmic astro", "VLMC", "Oligo_unresolved",
                              "Oli A", "Oli B"]),
                   pd.Series(["astrocyte"] * 3 + ["fibroblast", "oligodendrocyte", "oligodendrocyte",
                                                  "oligodendrocyte"]), pd.Series(["x"] * 7))
    assert list(lv) == ["class", "subtype", "subtype", "class", "class", "subtype", "subtype"]


def test_mapping_has_every_cell_and_valid_relations():
    r = run_once()
    m, df = r["mapping"], r["df"]
    assert len(m) == len(df) and (m["cell_key"].to_numpy() == df["cell_key"].to_numpy()).all()
    for s in ("custom_curated", "custom_mmc", "fable", "clawbio", "azimuth", "f2_mmc", "mapped"):
        assert set(m[f"{s}_relation"]) <= set(fm.RELATIONS), s
        miss = m[f"{s}_relation"] == "missing"
        assert (m.loc[miss, f"{s}_class"] == "").all() and (m.loc[~miss, f"{s}_class"] != "").all()
        assert (m.loc[miss, f"{s}_reason"] != "").all()
    # clawbio did not load SYN138852 at all: not_in_object, not dropped_by_qc
    c = m[m["study"] == "SYN138852"]
    assert (c["clawbio_reason"] == "not_in_object").all()
    # Azimuth is not run on the Tier-2-like study
    assert (c["azimuth_reason"] == "not_in_object").all()


def test_mapped_source_precedence_and_team_agreement():
    r = run_once()
    m = r["mapping"]
    order = fm.MAPPED_ORDER
    for _, row in m.sample(400, random_state=1).iterrows():
        first = next((s for s in order if row.get(f"{s}_class", "") != ""), "")
        assert row["mapped_source"] == first
        if first:
            assert row["mapped_class"] == row[f"{first}_class"] and row["mapped_label"] == row[f"{first}_label"]
        teams = [row[f"{t}_class"] for t in fm.TEAMS if row[f"{t}_class"] != ""]
        want = "no_team" if not teams else "one_team" if len(teams) == 1 else \
            "all_agree" if len(set(teams)) == 1 else "disagree"
        assert row["teams_agree"] == want
    # every cell any source labels gets a mapped label
    any_cls = np.zeros(len(m), bool)
    for s in order:
        any_cls |= (m[f"{s}_class"] != "").to_numpy()
    assert ((m["mapped_source"] != "").to_numpy() == any_cls).all()


def test_trajectories_match_the_mapping():
    r = run_once()
    fwd, m = r["fwd"], r["mapping"]
    sums = fwd.groupby(["study", "author_label", "source", "source_level"])["share"].sum()
    assert np.allclose(sums.to_numpy(), 1, atol=1e-5)
    g = fwd[(fwd["study"] == "SYN263468") & (fwd["source"] == "fable") & (fwd["source_level"] == "class")]
    mm = m[m["study"] == "SYN263468"]
    want = mm[mm["fable_class"] != ""].groupby(["authors_label", "fable_class"]).size()
    got = g[~g["value"].str.startswith("[")].set_index(["author_label", "value"])["n_cells"]
    assert {k: int(v) for k, v in want.items()} == {k: int(v) for k, v in got.items()}


def test_c8_reader():
    lut = {("level_3", "Leaf-other-organ"): "outside_vocabulary", ("level_2", "Endo"): "endothelial",
           ("level_1", "Vascular"): "outside_vocabulary", ("level_3", "Micro-PVM_1"): "other_myeloid",
           ("level_2", "Microglia-PVM"): "outside_vocabulary"}
    # a deep outside label is not a veto: the parent decides
    assert fm.c8_read([("level_3", "Leaf-other-organ"), ("level_2", "Endo"), ("level_1", "Vascular")], lut) \
        == ("endothelial", 0)
    # the supertype decides even though its subclass spans classes
    assert fm.c8_read([("level_3", "Micro-PVM_1"), ("level_2", "Microglia-PVM")], lut) == ("other_myeloid", 0)
    # nothing maps: outside; nothing given: empty; unknown values are counted
    assert fm.c8_read([("level_2", "Microglia-PVM"), ("level_1", "Vascular")], lut) == ("outside_vocabulary", 0)
    assert fm.c8_read([("level_2", ""), ("level_1", "")], lut) == ("", 0)
    assert fm.c8_read([("level_3", "nope"), ("level_2", "Endo")], lut) == ("endothelial", 1)


def test_a13_mode_end_to_end():
    r = run_once()
    df, tmp = r["df"].copy(), r["tmp"]
    d = tmp / "decisions"
    for sub in ("label_to_class/panhuman_azimuth", "label_to_class/seaad_mtg", "label_to_class/team_labels",
                "author_labels"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    cls = syn.CLASSES
    az = pd.DataFrame({"classifier": "panhuman_azimuth", "level": "level_1", "label": [f"AZ_{c}" for c in cls],
                       "broad_class": cls})
    az.to_csv(d / "label_to_class/panhuman_azimuth/label_to_class.tsv", sep="\t", index=False)
    rows = []
    for c in cls:  # supertype 'microglia' becomes other_myeloid; subclass spans classes for microglia
        rows += [("level_3", c, "other_myeloid" if c == "microglia" else c), ("level_2", c,
                 "outside_vocabulary" if c == "microglia" else c), ("level_1", c, c)]
    pd.DataFrame(rows, columns=["level", "label", "broad_class"]).assign(classifier="mapmycells_seaad_mtg") \
        .to_csv(d / "label_to_class/seaad_mtg/label_to_class.tsv", sep="\t", index=False)
    rows = []
    for c in cls:  # fable: fine and type 'microglia' map outside, coarse decides (no change)
        rows += [("team_fable5.1", "level_3", c, "outside_vocabulary" if c == "microglia" else c),
                 ("team_fable5.1", "level_2", c, "outside_vocabulary" if c == "microglia" else c),
                 ("team_fable5.1", "level_1", c, c),
                 ("team_custom", "level_2", c, c), ("team_custom", "level_1", c, c)]
    pd.DataFrame(rows, columns=["classifier", "level", "label", "broad_class"]) \
        .to_csv(d / "label_to_class/team_labels/label_to_class.tsv", sep="\t", index=False)
    pd.DataFrame(columns=["accession", "author_label", "broad_class", "column"]) \
        .to_csv(d / "author_labels/author_labels.tsv", sep="\t", index=False)
    df.to_csv(tmp / "a13_cells.tsv.gz", sep="\t", index=False)
    assert fm.main(["--cells", str(tmp / "a13_cells.tsv.gz"), "--out", str(tmp / "a13"), "--classes", "a13",
                    "--decisions", str(d)]) == 0
    m = pd.read_csv(tmp / "a13" / "cell_mapping.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
    mic = m["custom_mmc_label"] == "microglia"
    assert mic.any() and (m.loc[mic, "custom_mmc_class"] == "other_myeloid").all()
    assert (m.loc[mic, "custom_mmc_state_f1"] == "microglia").all()
    fmic = m["fable_label"] == "microglia"
    assert (m.loc[fmic, "fable_class"] == "microglia").all()
    same = ~mic & (m["custom_mmc_class"] != "")
    assert (m.loc[same, "custom_mmc_class"] == m.loc[same, "custom_mmc_state_f1"]).all()


if __name__ == "__main__":
    failed = 0
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    for t in tests:
        try:
            t()
            print("PASS", t.__name__)
        except Exception as e:  # noqa: BLE001
            failed += 1
            print("FAIL", t.__name__, repr(e))
    shutil.rmtree(_CACHE.get("tmp", ""), ignore_errors=True)
    print(f"{len(tests) - failed} passed, {failed} failed")
    sys.exit(1 if failed else 0)
