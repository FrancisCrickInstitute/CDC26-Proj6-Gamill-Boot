"""Tests for celltype-concordance.

Run with: pytest skills/celltype-concordance/tests/ -v

No network. The Cell Ontology comes from the verbatim 2026-06-08 subset that
celltype-ontology-mapper ships (provenance in that skill's examples/), and all
cells are synthetic.
"""

from __future__ import annotations

import csv
import gzip
import importlib.util
import json
import math
import random
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPT = SKILL_DIR / "celltype_concordance.py"
EXAMPLES = SKILL_DIR / "examples"
MAPPER_EXAMPLES = SKILL_DIR.parent / "celltype-ontology-mapper" / "examples"
PROVENANCE = json.loads((MAPPER_EXAMPLES / "cl_subset.provenance.json").read_text())
SUBSET = MAPPER_EXAMPLES / PROVENANCE["subset_file"]
TRUTH = json.loads((EXAMPLES / "synthetic_truth.json").read_text())
ANCHORS = EXAMPLES / "synthetic_broad_classes.tsv"

ASTRO, ASTRO_FB, MICRO, OLIGO, OPC = "CL:0000127", "CL:0012000", "CL:0000129", "CL:0000128", "CL:0002453"
GLUT, GABA, CTX_GABA, SST, PVALB, L23 = ("CL:0000679", "CL:0011005", "CL:0010011", "CL:4023017", "CL:4023018",
                                         "CL:4030059")
NEURON, VASC, PERICYTE = "CL:0000540", "CL:4023072", "CL:2000043"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SKILL_DIR / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


c = _load("celltype_concordance")
s = c.load_stats()


@pytest.fixture(scope="module")
def onto():
    return c.load_mapper().load_ontology(SUBSET)


@pytest.fixture(scope="module")
def anchors(onto):
    return c.load_broad_classes(ANCHORS, onto)


def _tsv(path: Path, rows: list[dict]) -> Path:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return path


def _read(path: Path) -> list[dict]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


FAST = ["--n-boot", "40", "--n-perm", "10"]
A_MAP = {"Astrocyte": ASTRO, "Microglia": MICRO, "Oligodendrocyte": OLIGO, "OPC": OPC, "Inhibitory": GABA,
         "Excitatory": GLUT}
B_MAP = {"astro": ASTRO, "mic": MICRO, "oli": OLIGO, "opc": OPC, "sst": SST, "pvalb": PVALB, "l23": L23}


def _study(tmp_path: Path, cells: list[tuple], a_map=A_MAP, b_map=B_MAP, name="s") -> list[str]:
    """Write a small study. cells: (id, donor, author label, our label or None when QC removed it)."""
    d = tmp_path / name
    d.mkdir(parents=True, exist_ok=True)
    author = _tsv(d / "author.tsv", [{"cell_id": i, "donor": dn, "author_label": a} for i, dn, a, _ in cells])
    ours = _tsv(d / "ours.tsv", [{"cell_id": i, "our_label": b} for i, _, _, b in cells if b is not None])
    amap = _tsv(d / "amap.tsv", [{"label": k, "cl_id": v} for k, v in a_map.items()])
    bmap = _tsv(d / "bmap.tsv", [{"label": k, "cl_id": v} for k, v in b_map.items()])
    return ["--input", str(author), "--ours", str(ours), "--author-columns", "author_label", "--our-columns",
            "our_label", "--donor-column", "donor", "--ontology", str(SUBSET), "--broad-classes", str(ANCHORS),
            "--author-mapping", str(amap), "--our-mapping", str(bmap), "--min-match-rate", "0", *FAST]


def _cells(seed: int = 0, donors: int = 5, per_donor: int = 60) -> list[tuple]:
    rng = random.Random(seed)
    pairs = [("Astrocyte", "astro")] * 6 + [("Microglia", "mic")] * 3 + [("Oligodendrocyte", "oli")] * 8 + [
        ("Oligodendrocyte", "opc"), ("OPC", "opc"), ("OPC", "opc"), ("Inhibitory", "sst"), ("Inhibitory", "pvalb"),
        ("Excitatory", "l23"), ("Excitatory", "l23"), ("Astrocyte", "mic"), ("Microglia", None)]
    out = []
    for d in range(donors):
        for i in range(per_donor):
            a, b = rng.choice(pairs)
            out.append((f"c{d}_{i}", f"donor{d}", a, b))
    return out


def _run(args: list[str], out: Path) -> dict:
    code = c.main([*args, "--output", str(out)])
    assert code == 0
    return json.loads((out / "result.json").read_text())


def _classes(out: Path, level="fine", denominator="both_labelled") -> dict:
    return {r["class_id"]: r for r in _read(out / "tables" / "jaccard_per_class.tsv")
            if r["level"] == level and r["denominator"] == denominator}


# --------------------------------------------------------------------------- hierarchy


class TestRelation:
    def test_same_term(self, onto, anchors):
        assert c.relation(MICRO, MICRO, onto, anchors) == "same_term"

    def test_finer_and_coarser_are_named_by_side(self, onto, anchors):
        assert c.relation(SST, GABA, onto, anchors) == "author_finer"
        assert c.relation(GLUT, L23, onto, anchors) == "ours_finer"

    def test_different_terms_under_one_broad_class(self, onto, anchors):
        assert c.relation(SST, PVALB, onto, anchors) == "different_same_broad_class"

    def test_cortex_interneuron_is_not_an_ancestor_of_pvalb(self, onto, anchors):
        # A real trap in CL 2026-06-08: pvalb sits outside 'cerebral cortex GABAergic interneuron'.
        assert not onto.is_descendant_or_self(PVALB, CTX_GABA)
        assert c.relation(PVALB, CTX_GABA, onto, anchors) == "different_same_broad_class"

    def test_different_broad_classes(self, onto, anchors):
        assert c.relation(OLIGO, OPC, onto, anchors) == "different_broad_class"
        assert c.relation(ASTRO, SST, onto, anchors) == "different_broad_class"

    def test_missing_term_is_not_comparable(self, onto, anchors):
        assert c.relation("", MICRO, onto, anchors) == "not_comparable"

    def test_is_a_only_hierarchy_does_not_put_pericytes_under_brain_vascular_cell(self, onto, anchors):
        assert c.relation(PERICYTE, VASC, onto, anchors).startswith("different")


class TestBroadClasses:
    def test_anchor_ids_and_names_are_checked_against_the_release(self, onto, tmp_path):
        good = _tsv(tmp_path / "a.tsv", [{"cl_id": MICRO, "cl_name": "microglial cell"}])
        assert c.load_broad_classes(good, onto) == [(MICRO, "microglial cell")]

    @pytest.mark.parametrize("row, fragment", [
        ({"cl_id": "CL:9999999", "cl_name": "microglial cell"}, "not in"),
        ({"cl_id": MICRO, "cl_name": "astrocyte"}, "name"),
    ])
    def test_bad_anchor_is_refused(self, onto, tmp_path, row, fragment):
        with pytest.raises(ValueError, match=fragment):
            c.load_broad_classes(_tsv(tmp_path / "a.tsv", [row]), onto)

    def test_obsolete_anchor_is_refused(self, tmp_path):
        m = c.load_mapper()
        o = m.parse_obo("format-version: 1.2\ndata-version: t\n\n[Term]\nid: CL:0000001\nname: old\n"
                        "is_obsolete: true\n")
        with pytest.raises(ValueError, match="obsolete"):
            c.load_broad_classes(_tsv(tmp_path / "a.tsv", [{"cl_id": "CL:0000001", "cl_name": "old"}]), o)

    def test_shipped_anchor_list_resolves_in_the_demo_release_where_present(self, onto):
        rows = c.load_mapper().read_tsv(SKILL_DIR / "references" / "broad_classes_cns.tsv")
        assert len(rows) >= 10
        for r in rows:
            if r["cl_id"] in onto.terms:
                assert onto.terms[r["cl_id"]].name == r["cl_name"]
                assert not onto.terms[r["cl_id"]].obsolete

    def test_term_roles(self, onto, anchors):
        assert c.broad_class(SST, onto, anchors) == (GABA, "anchor")
        assert c.broad_class(ASTRO_FB, onto, anchors) == (ASTRO, "anchor")
        assert c.broad_class(NEURON, onto, anchors) == (NEURON, "above_anchor")
        assert c.broad_class(PERICYTE, onto, anchors)[1] == "unanchored"


class TestMembership:
    def test_three_valued_membership(self, onto):
        assert c.membership(SST, GABA, onto) == "in"
        assert c.membership(GABA, GABA, onto) == "in"
        assert c.membership(GABA, SST, onto) == "unresolved"
        assert c.membership(PVALB, SST, onto) == "out"
        assert c.membership("", SST, onto) == "out"

    def test_fine_classes_keep_only_terms_both_sides_can_resolve(self, onto):
        # Authors: astrocyte-of-forebrain, glutamatergic. Ours: astrocyte, L2/3 IT.
        got = c.fine_classes({ASTRO_FB, GLUT}, {ASTRO, L23}, onto)
        assert got["classes"] == [ASTRO, GLUT]
        assert got["coarser_on_other_side"] == {ASTRO_FB: ASTRO, L23: GLUT}

    def test_a_class_one_side_never_uses_stays_and_scores_zero(self, onto):
        got = c.fine_classes({MICRO, OLIGO}, {OLIGO}, onto)
        assert MICRO in got["classes"]


# --------------------------------------------------------------------------- end to end on small studies


class TestSmallStudy:
    def test_statuses_partition_the_author_cells(self, tmp_path):
        cells = _cells(1)
        res = _run(_study(tmp_path, cells), tmp_path / "out")
        status = res["summary"]["status_counts"]
        assert sum(status.values()) == len(cells) == res["summary"]["n_author_cells"]
        per_cell = _read(tmp_path / "out" / "tables" / "per_cell.tsv.gz")
        assert len(per_cell) == len(cells)
        assert {r["status"] for r in per_cell} <= set(c.STATUSES)
        acc = {r["status"]: int(r["n_cells"]) for r in _read(tmp_path / "out" / "tables" / "cell_accounting.tsv")
               if r["group"] == "status"}
        assert acc == {k: v for k, v in status.items()}

    def test_rename_only_difference_agrees_after_mapping(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 4}", "Astrocyte", "astro") for i in range(40)]
        res = _run(_study(tmp_path, cells), tmp_path / "out")
        assert res["summary"]["headline"]["fine"]["both_labelled"]["agreement"]["estimate"] == 1.0
        assert _classes(tmp_path / "out")[ASTRO]["jaccard"] == "1"

    def test_resolution_only_difference_is_consistent_and_records_the_finer_side(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 4}", "Inhibitory", "sst" if i % 2 else "pvalb") for i in range(40)]
        out = tmp_path / "out"
        res = _run(_study(tmp_path, cells), out)
        assert res["summary"]["headline"]["fine"]["both_labelled"]["agreement"]["estimate"] == 1.0
        assert {r["relation"] for r in _read(out / "tables" / "per_cell.tsv.gz")} == {"ours_finer"}
        fine = _classes(out)
        assert set(fine) == {GABA}, "sst and pvalb are finer than the authors resolve, so they are not classes"
        assert fine[GABA]["jaccard"] == "1"

    def test_identical_labellings_give_one_everywhere(self, tmp_path):
        ident = {"Astrocyte": "Astrocyte", "Microglia": "Microglia", "Oligodendrocyte": "Oligodendrocyte"}
        rng = random.Random(3)
        cells = [(f"c{i}", f"d{i % 5}", lab, ident[lab]) for i in range(150)
                 for lab in [rng.choice(list(ident))]]
        out = tmp_path / "out"
        res = _run(_study(tmp_path, cells, b_map={k: A_MAP[k] for k in ident}), out)
        for level in ("broad", "fine"):
            head = res["summary"]["headline"][level]["both_labelled"]
            for metric in ("agreement", "pooled_jaccard", "macro_jaccard", "kappa", "ari", "ami"):
                assert head[metric]["estimate"] == pytest.approx(1.0), (level, metric)
            scored = [r for r in _classes(out, level).values() if r["jaccard"] != ""]
            assert len(scored) == 3
            for r in scored:
                assert float(r["jaccard"]) == 1.0 and float(r["wilson_hi"]) == 1.0
                assert float(r["wilson_lo"]) < 1.0

    def test_qc_removed_cells_count_against_us_only_on_the_second_denominator(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 4}", "Microglia", None if i < 8 else "mic") for i in range(40)]
        out = tmp_path / "out"
        res = _run(_study(tmp_path, cells), out)
        assert res["summary"]["status_counts"]["removed_by_our_qc"] == 8
        head = res["summary"]["headline"]["fine"]
        assert head["both_labelled"]["agreement"]["estimate"] == 1.0
        assert head["all_author_labelled"]["agreement"]["estimate"] == pytest.approx(32 / 40)
        assert float(_classes(out, denominator="all_author_labelled")[MICRO]["jaccard"]) == pytest.approx(0.8)

    def test_class_empty_on_both_sides_is_missing(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte", "astro") for i in range(30)]
        out = tmp_path / "out"
        _run(_study(tmp_path, cells), out)
        broad = _classes(out, "broad")
        assert broad[MICRO]["jaccard"] == "" and broad[MICRO]["wilson_lo"] == ""
        assert broad[MICRO]["verdict"] == "inconclusive"

    def test_every_bound_is_inside_the_unit_interval(self, tmp_path):
        out = tmp_path / "out"
        _run(_study(tmp_path, _cells(2)), out)
        for r in _read(out / "tables" / "jaccard_per_class.tsv"):
            for k, v in r.items():
                if (k == "jaccard" or k.endswith(("_lo", "_hi"))) and v != "":
                    assert 0.0 <= float(v) <= 1.0, (r["class_id"], k)

    def test_cell_and_donor_order_do_not_matter(self, tmp_path):
        cells = _cells(4)
        shuffled = cells[:]
        random.Random(9).shuffle(shuffled)
        a = _run(_study(tmp_path, cells, name="a"), tmp_path / "oa")
        b = _run(_study(tmp_path, shuffled, name="b"), tmp_path / "ob")
        assert a["summary"]["headline"] == b["summary"]["headline"]
        assert _classes(tmp_path / "oa") == _classes(tmp_path / "ob")

    def test_consistent_renaming_of_labels_does_not_matter(self, tmp_path):
        cells = _cells(5)
        rename_a = {k: f"A::{k[::-1]}" for k in A_MAP}
        rename_b = {k: f"zz {k}" for k in B_MAP}
        renamed = [(i, d, rename_a[a], None if b is None else rename_b[b]) for i, d, a, b in cells]
        a = _run(_study(tmp_path, cells, name="a"), tmp_path / "oa")
        b = _run(_study(tmp_path, renamed, {rename_a[k]: v for k, v in A_MAP.items()},
                        {rename_b[k]: v for k, v in B_MAP.items()}, name="b"), tmp_path / "ob")
        assert a["summary"]["headline"] == b["summary"]["headline"]
        assert _classes(tmp_path / "oa") == _classes(tmp_path / "ob")

    def test_same_seed_gives_identical_tables(self, tmp_path):
        args = _study(tmp_path, _cells(6))
        _run([*args, "--seed", "7"], tmp_path / "o1")
        _run([*args, "--seed", "7"], tmp_path / "o2")
        for name in ("jaccard_per_class.tsv", "summary_metrics.tsv", "permutation_test.tsv",
                     "raw_label_jaccard.tsv", "transitions.tsv"):
            assert (tmp_path / "o1" / "tables" / name).read_text() == (tmp_path / "o2" / "tables" / name).read_text()

    def test_summary_resamples_are_cut_for_large_tables_and_the_number_is_recorded(self, tmp_path, monkeypatch):
        args = _study(tmp_path, _cells(14))
        _run(args, tmp_path / "plain")
        rows = _read(tmp_path / "plain" / "tables" / "summary_metrics.tsv")
        assert {r["n_boot"] for r in rows} == {"40"} and {r["n_naive"] for r in rows} == {"200"}
        monkeypatch.setattr(c, "RESAMPLE_BUDGET", 300)  # cells x labels; this study is 5 donors x 60 cells
        _run([*args, "--n-boot", "400"], tmp_path / "capped")
        rows = _read(tmp_path / "capped" / "tables" / "summary_metrics.tsv")
        assert all(50 <= int(r["n_boot"]) < 400 and 50 <= int(r["n_naive"]) < 200 for r in rows)
        assert all(r["bootstrap_lo"] != "" for r in rows if r["metric"] == "agreement")
        assert "fewer resamples" in (tmp_path / "capped" / "report.md").read_text()

    def test_raw_label_matrix_needs_no_ontology(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 4}", "Astrocyte" if i < 30 else "Microglia", "astro" if i < 27 else "mic")
                 for i in range(50)]
        out = tmp_path / "out"
        _run(_study(tmp_path, cells), out)
        raw = {(r["author_label"], r["our_label"]): r for r in _read(out / "tables" / "raw_label_jaccard.tsv")}
        assert float(raw[("Astrocyte", "astro")]["jaccard"]) == pytest.approx(27 / 30)
        assert float(raw[("Microglia", "mic")]["jaccard"]) == pytest.approx(20 / 23)
        assert raw[("Astrocyte", "astro")]["best_for_author_label"] == "1"

    def test_transitions_record_relation_and_counts(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 4}", "Oligodendrocyte", "opc" if i < 5 else "oli") for i in range(40)]
        out = tmp_path / "out"
        _run(_study(tmp_path, cells), out)
        tr = {(r["author_label"], r["our_label"]): r for r in _read(out / "tables" / "transitions.tsv")}
        assert tr[("Oligodendrocyte", "opc")]["n_cells"] == "5"
        assert tr[("Oligodendrocyte", "opc")]["relation"] == "different_broad_class"
        assert tr[("Oligodendrocyte", "oli")]["relation"] == "same_term"

    def test_a_label_too_coarse_for_any_broad_class_is_counted_and_reported(self, tmp_path):
        # We say only "neuron" for every neuron: an excitatory/inhibitory swap cannot be seen on CL terms.
        cells = ([(f"e{i}", f"d{i % 4}", "Excitatory", "neu") for i in range(40)]
                 + [(f"i{i}", f"d{i % 4}", "Inhibitory", "neu") for i in range(20)]
                 + [(f"a{i}", f"d{i % 4}", "Astrocyte", "astro" if i < 16 else "mic") for i in range(20)])
        out = tmp_path / "out"
        res = _run(_study(tmp_path, cells, b_map={**B_MAP, "neu": NEURON}), out)
        lim = res["summary"]["resolution_limited"]
        assert (lim["n_cells"], lim["n_compared"]) == (60, 80)
        assert lim["share_of_compared"] == pytest.approx(0.75)
        assert lim["broad_agreement_excluding_them"] == pytest.approx(16 / 20)
        assert res["summary"]["headline"]["broad"]["both_labelled"]["agreement"]["estimate"] == pytest.approx(76 / 80)
        report = (out / "report.md").read_text()
        assert "too coarse to place in a broad class" in report and "upper bound" in report
        broad = _classes(out, "broad")
        assert broad[GLUT]["n_too_coarse_to_judge"] == "40" and broad[GLUT]["jaccard"] == ""

    def test_declared_no_call_values_are_missing_labels_not_cell_types(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 4}", "Astrocyte" if i < 36 else "NOT_SET", "astro" if i < 30 else "False")
                 for i in range(40)]
        args = _study(tmp_path, cells, b_map={**B_MAP, "False": "unmapped"})
        out = tmp_path / "out"
        res = _run([*args, "--our-no-call-values", "False,None", "--author-no-label-values", "NOT_SET"], out)
        status = res["summary"]["status_counts"]
        assert status["our_label_missing"] == 6 and status["no_author_label"] == 4 and status["compared"] == 30
        assert res["summary"]["declared_no_call"] == {"author": {"NOT_SET": 4}, "ours": {"False": 10}}
        labels = {(r["side"], r["label"]) for r in _read(out / "tables" / "label_mappings.tsv")}
        assert ("ours", "False") not in labels and ("author", "NOT_SET") not in labels
        per_cell = _read(out / "tables" / "per_cell.tsv.gz")
        assert sum(r["ours__our_label"] == "False" for r in per_cell) == 10, "the raw value stays visible"
        assert "False (10)" in (out / "report.md").read_text()

    def test_no_donor_column_still_runs_but_gives_no_interval(self, tmp_path):
        args = _study(tmp_path, _cells(7))
        i = args.index("--donor-column")
        del args[i:i + 2]
        out = tmp_path / "out"
        res = _run(args, out)
        assert res["summary"]["n_donors"] == 1
        assert all(r["wilson_lo"] == "" for r in _classes(out).values())
        assert "donor" in (out / "report.md").read_text().lower()


@settings(deadline=None, max_examples=12)
@given(st.integers(0, 10_000))
def test_property_statuses_partition_and_bounds_hold(tmp_path_factory, seed):
    tmp = tmp_path_factory.mktemp("prop")
    cells = _cells(seed, donors=4, per_donor=25)
    res = _run(_study(tmp, cells), tmp / "out")
    assert sum(res["summary"]["status_counts"].values()) == len(cells)
    for level in res["summary"]["headline"].values():
        for den in level.values():
            for name, m in den.items():
                lo = -1.0 if name in ("kappa", "ari", "ami") else 0.0
                for k in ("estimate", "primary_lo", "primary_hi"):
                    assert m[k] is None or lo <= m[k] <= 1.0, (name, k)


# --------------------------------------------------------------------------- matching cells


class TestMatching:
    def test_stops_below_the_stated_match_rate(self, tmp_path):
        cells = [(f"c{i}", "d1", "Astrocyte", "astro") for i in range(20)]
        args = _study(tmp_path, cells)
        ours = Path(args[args.index("--ours") + 1])
        ours.write_text(ours.read_text().replace("\nc", "\nx"))
        args[args.index("--min-match-rate") + 1] = "0.8"
        assert c.main([*args, "--output", str(tmp_path / "out")]) == 2
        assert not (tmp_path / "out" / "report.md").exists()

    def test_named_reversible_normalisation_is_applied_and_recorded(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte", "astro") for i in range(30)]
        args = _study(tmp_path, cells)
        ours = Path(args[args.index("--ours") + 1])
        ours.write_text(ours.read_text().replace("\nc", "\nSTUDY:c"))
        args[args.index("--min-match-rate") + 1] = "0.8"
        res = _run([*args, "--dataset", "STUDY"], tmp_path / "out")
        assert res["summary"]["matching"]["normalisation"] == "strip_dataset_prefix"
        assert res["summary"]["matching"]["match_rate"] == 1.0

    def test_never_fuzzy_matches(self, tmp_path):
        cells = [(f"AAAC{i:04d}-1", "d1", "Astrocyte", "astro") for i in range(20)]
        args = _study(tmp_path, cells)
        ours = Path(args[args.index("--ours") + 1])
        ours.write_text(ours.read_text().replace("-1\t", "-2\t"))
        args[args.index("--min-match-rate") + 1] = "0.5"
        assert c.main([*args, "--output", str(tmp_path / "out")]) == 2

    def test_duplicate_ids_need_a_sample(self, tmp_path):
        cells = [("c1", "d1", "Astrocyte", "astro"), ("c1", "d2", "Astrocyte", "astro")]
        assert c.main([*_study(tmp_path, cells), "--output", str(tmp_path / "out")]) == 2

    def test_our_input_list_separates_qc_removal_from_never_seen(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte", None if i < 6 else "astro") for i in range(30)]
        ids = tmp_path / "ids.txt"
        ids.write_text("\n".join(f"c{i}" for i in range(3, 30)) + "\n")
        res = _run([*_study(tmp_path, cells), "--our-input-ids", str(ids)], tmp_path / "out")
        assert res["summary"]["status_counts"]["removed_by_our_qc"] == 3
        assert res["summary"]["status_counts"]["not_in_our_input"] == 3
        assert res["summary"]["matching"]["qc_removal_verified"] is True


# --------------------------------------------------------------------------- mappings


class TestMappings:
    def test_supplied_ids_are_checked_against_the_release(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte", "astro") for i in range(30)]
        args = _study(tmp_path, cells, b_map={"astro": "CL:9999999"})
        out = tmp_path / "out"
        assert c.main([*args, "--output", str(out)]) == 1
        assert "CL:9999999" in (out / "report.md").read_text()
        assert json.loads((out / "result.json").read_text())["summary"]["status_counts"]["no_cl_term_ours"] == 30

    def test_supplied_mapping_source_is_recorded(self, tmp_path):
        out = tmp_path / "out"
        _run(_study(tmp_path, _cells(8)), out)
        rows = _read(out / "tables" / "label_mappings.tsv")
        assert {r["status"] for r in rows} == {"supplied"}
        assert all(r["source"].startswith("supplied:") for r in rows)
        assert "supplied" in (out / "report.md").read_text()

    def test_per_cell_cl_column_is_a_supplied_mapping(self, tmp_path):
        d = tmp_path / "s"
        d.mkdir()
        author = _tsv(d / "a.tsv", [{"cell_id": f"c{i}", "donor": f"d{i % 3}", "lab": "Astrocytes"}
                                    for i in range(30)])
        ours = _tsv(d / "b.tsv", [{"cell_id": f"c{i}", "lab": "Astro", "lab_CL_ID": ASTRO} for i in range(30)])
        out = tmp_path / "out"
        res = _run(["--input", str(author), "--ours", str(ours), "--author-columns", "lab", "--our-columns", "lab",
                    "--our-cl-columns", "lab=lab_CL_ID", "--donor-column", "donor", "--ontology", str(SUBSET),
                    "--broad-classes", str(ANCHORS), "--tissue", "forebrain", "--species", "human", *FAST], out)
        by_side = {(r["side"], r["label"]): r for r in _read(out / "tables" / "label_mappings.tsv")}
        assert by_side[("ours", "Astro")]["status"] == "supplied"
        assert by_side[("author", "Astrocytes")]["status"] == "auto"
        assert by_side[("author", "Astrocytes")]["source"].startswith("celltype-ontology-mapper")
        assert "1 accepted automatically" in res["summary"]["mapping_sources"]["author"]
        assert res["summary"]["headline"]["fine"]["both_labelled"]["agreement"]["estimate"] == 1.0

    def test_label_the_supplied_mapping_leaves_unmapped_goes_to_the_mapper_and_is_flagged(self, tmp_path):
        d = tmp_path / "s"
        d.mkdir()
        author = _tsv(d / "a.tsv", [{"cell_id": f"c{i}", "donor": f"d{i % 3}", "lab": "Astrocytes"}
                                    for i in range(30)])
        ours = _tsv(d / "b.tsv", [{"cell_id": f"c{i}", "lab": "Astro" if i < 20 else "Astrocytes",
                                   "lab_CL_ID": ASTRO if i < 20 else "unmapped"} for i in range(30)])
        out = tmp_path / "out"
        res = _run(["--input", str(author), "--ours", str(ours), "--author-columns", "lab", "--our-columns", "lab",
                    "--our-cl-columns", "lab=lab_CL_ID", "--donor-column", "donor", "--ontology", str(SUBSET),
                    "--broad-classes", str(ANCHORS), "--tissue", "forebrain", "--species", "human", *FAST], out)
        row = {(r["side"], r["label"]): r for r in _read(out / "tables" / "label_mappings.tsv")}[("ours", "Astrocytes")]
        assert row["cl_id"] == ASTRO_FB and row["status"] == "auto"
        assert "supplied mapping has no CL term" in row["source"]
        assert res["summary"]["status_counts"]["compared"] == 30
        assert "no CL term in the supplied mapping" in (out / "report.md").read_text()

    def test_one_label_with_two_supplied_ids_is_refused(self, tmp_path):
        d = tmp_path / "s"
        d.mkdir()
        author = _tsv(d / "a.tsv", [{"cell_id": f"c{i}", "donor": "d", "lab": "Astrocytes"} for i in range(4)])
        ours = _tsv(d / "b.tsv", [{"cell_id": f"c{i}", "lab": "Astro", "cl": ASTRO if i else MICRO}
                                  for i in range(4)])
        assert c.main(["--input", str(author), "--ours", str(ours), "--author-columns", "lab", "--our-columns",
                       "lab", "--our-cl-columns", "lab=cl", "--ontology", str(SUBSET), "--broad-classes",
                       str(ANCHORS), "--output", str(tmp_path / "out"), *FAST]) == 2

    def test_unreviewed_mapping_is_announced_and_can_be_made_fatal(self, tmp_path):
        d = tmp_path / "s"
        d.mkdir()
        author = _tsv(d / "a.tsv", [{"cell_id": f"c{i}", "donor": f"d{i % 3}", "lab": "Excitatory neurons"}
                                    for i in range(30)])
        ours = _tsv(d / "b.tsv", [{"cell_id": f"c{i}", "lab": "glutamatergic neuron"} for i in range(30)])
        args = ["--input", str(author), "--ours", str(ours), "--author-columns", "lab", "--our-columns", "lab",
                "--donor-column", "donor", "--ontology", str(SUBSET), "--broad-classes", str(ANCHORS),
                "--tissue", "forebrain", "--species", "human", *FAST]
        out = tmp_path / "out"
        res = _run(args, out)
        assert res["summary"]["mapping_review_complete"] is False
        assert res["status"] == "provisional"
        assert "not been reviewed" in (out / "report.md").read_text()
        queue = _read(out / "tables" / "mapping_review_queue.tsv")
        assert [r["label"] for r in queue] == ["Excitatory neurons"]
        assert c.main([*args, "--strict-review", "--output", str(tmp_path / "strict")]) == 1

    def test_prior_decision_is_reused_through_a_named_normalisation(self, tmp_path):
        d = tmp_path / "s"
        d.mkdir()
        author = _tsv(d / "a.tsv", [{"cell_id": f"c{i}", "donor": f"d{i % 3}", "lab": "Ex1:[CUX2-LAMP5]"}
                                    for i in range(30)])
        ours = _tsv(d / "b.tsv", [{"cell_id": f"c{i}", "lab": "glutamatergic neuron"} for i in range(30)])
        prior = _tsv(d / "prior.tsv", [{
            "subject_id": "GSEX:paper-ex1-cux2-lamp5", "subject_label": "Ex1 : CUX2-LAMP5", "object_id": L23,
            "predicate_id": "skos:broadMatch", "confidence": "0.90", "status": "curated"}])
        out = tmp_path / "out"
        res = _run(["--input", str(author), "--ours", str(ours), "--author-columns", "lab", "--our-columns", "lab",
                    "--donor-column", "donor", "--ontology", str(SUBSET), "--broad-classes", str(ANCHORS),
                    "--dataset", "GSEX", "--prior-mappings", str(prior), "--tissue", "forebrain", *FAST], out)
        row = next(r for r in _read(out / "tables" / "label_mappings.tsv") if r["side"] == "author")
        assert (row["cl_id"], row["status"]) == (L23, "reused")
        assert "alnum_casefold" in row["source"] and "GSEX:paper-ex1-cux2-lamp5" in row["source"]
        assert res["summary"]["mapping_review_complete"] is True

    def test_cluster_numbers_take_their_names_from_a_table(self, tmp_path):
        d = tmp_path / "s"
        d.mkdir()
        author = _tsv(d / "a.tsv", [{"cell_id": f"c{i}", "donor": f"d{i % 3}", "seurat_clusters": str(i % 2)}
                                    for i in range(30)])
        ours = _tsv(d / "b.tsv", [{"cell_id": f"c{i}", "lab": "astro" if i % 2 else "mic"} for i in range(30)])
        names = _tsv(d / "names.tsv", [{"column": "seurat_clusters", "cluster": "0", "label": "Microglia"},
                                       {"column": "seurat_clusters", "cluster": "1", "label": "Astrocyte"}])
        amap = _tsv(d / "amap.tsv", [{"label": k, "cl_id": v} for k, v in A_MAP.items()])
        bmap = _tsv(d / "bmap.tsv", [{"label": k, "cl_id": v} for k, v in B_MAP.items()])
        base = ["--input", str(author), "--ours", str(ours), "--author-columns", "seurat_clusters", "--our-columns",
                "lab", "--donor-column", "donor", "--ontology", str(SUBSET), "--broad-classes", str(ANCHORS),
                "--author-mapping", str(amap), "--our-mapping", str(bmap), *FAST]
        res = _run([*base, "--author-cluster-names", str(names)], tmp_path / "out")
        assert res["summary"]["headline"]["fine"]["both_labelled"]["agreement"]["estimate"] == 1.0
        names.write_text(names.read_text().replace("seurat_clusters\t1\tAstrocyte\n", ""))
        assert c.main([*base, "--author-cluster-names", str(names), "--output", str(tmp_path / "bad")]) == 2

    def test_author_totals_are_checked_against_the_extraction_table(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte" if i < 20 else "Microglia", "astro") for i in range(30)]
        expected = _tsv(tmp_path / "exp.tsv", [{"cell_type_label": "Astrocyte", "n_cells": "20"},
                                               {"cell_type_label": "Microglia", "n_cells": "12"},
                                               {"cell_type_label": "Pericytes", "n_cells": "3"}])
        out = tmp_path / "out"
        res = _run([*_study(tmp_path, cells), "--expected-counts", str(expected)], out)
        check = {r["label"]: r for r in _read(out / "tables" / "label_count_check.tsv")}
        assert check["Astrocyte"]["difference"] == "0"
        assert check["Microglia"]["difference"] == "-2"
        assert check["Pericytes"]["difference"] == "" and "no such label" in check["Pericytes"]["note"]
        assert res["summary"]["label_count_mismatches"] == 1


# --------------------------------------------------------------------------- blindness


class TestBlindness:
    def _object(self, path: Path, obs: pd.DataFrame) -> Path:
        import anndata as ad
        ad.AnnData(X=np.zeros((len(obs), 2), dtype=np.float32), obs=obs).write_h5ad(path)
        return path

    def test_author_column_in_our_input_object_is_flagged(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte" if i % 2 else "Microglia", "astro") for i in range(30)]
        obs = pd.DataFrame({"author_label": [a for _, _, a, _ in cells]}, index=[i for i, *_ in cells])
        res = _run([*_study(tmp_path, cells), "--our-object", str(self._object(tmp_path / "o.h5ad", obs))],
                   tmp_path / "out")
        blind = res["summary"]["blindness"]
        assert blind["verdict"] == "leak_suspected"
        assert any("author_label" in f for f in blind["findings"])

    def test_renamed_copy_of_the_author_labels_is_flagged(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte" if i % 2 else "Microglia", "astro") for i in range(30)]
        obs = pd.DataFrame({"cluster": ["k1" if a == "Astrocyte" else "k2" for _, _, a, _ in cells],
                            "n_genes": [str(100 + i) for i in range(30)]}, index=[i for i, *_ in cells])
        res = _run([*_study(tmp_path, cells), "--our-object", str(self._object(tmp_path / "o.h5ad", obs))],
                   tmp_path / "out")
        assert res["summary"]["blindness"]["verdict"] == "leak_suspected"
        assert any("cluster" in f for f in res["summary"]["blindness"]["findings"])

    def test_clean_object_passes_and_reference_overlap_is_flagged(self, tmp_path):
        cells = [(f"c{i}", f"d{i % 3}", "Astrocyte" if i % 2 else "Microglia", "astro") for i in range(30)]
        obs = pd.DataFrame({"batch": ["b1"] * 30}, index=[i for i, *_ in cells])
        args = [*_study(tmp_path, cells), "--our-object", str(self._object(tmp_path / "o.h5ad", obs)),
                "--dataset", "GSE1"]
        assert _run([*args, "--reference-name", "atlas", "--reference-studies", "GSE9"],
                    tmp_path / "ok")["summary"]["blindness"]["verdict"] == "no_leak_found"
        res = _run([*args, "--reference-name", "atlas", "--reference-studies", "GSE9,GSE1"], tmp_path / "bad")
        assert res["summary"]["blindness"]["verdict"] == "reference_includes_study"
        assert "inflated" in (tmp_path / "bad" / "report.md").read_text()

    def test_without_evidence_the_report_says_what_was_not_verified(self, tmp_path):
        out = tmp_path / "out"
        res = _run(_study(tmp_path, _cells(9)), out)
        assert res["summary"]["blindness"]["verdict"] == "not_verified"
        assert "could not be verified" in (out / "report.md").read_text()


# --------------------------------------------------------------------------- inputs


class TestInputs:
    def test_reads_obs_from_h5ad_without_the_matrix(self, tmp_path):
        import anndata as ad
        obs = pd.DataFrame({"lab": ["astro"] * 6, "donor": ["d1", "d2"] * 3}, index=[f"c{i}" for i in range(6)])
        path = tmp_path / "x.h5ad"
        ad.AnnData(X=np.ones((6, 3), dtype=np.float32), obs=obs).write_h5ad(path)
        got = c.read_cell_table(path)
        assert list(got.index) == [f"c{i}" for i in range(6)]
        assert list(got["lab"]) == ["astro"] * 6

    @pytest.mark.parametrize("name, fragment", [("x.h5ad.gz", "decompress"), ("x.rds", "meta.data")])
    def test_formats_that_need_preparation_are_refused_with_the_fix(self, tmp_path, name, fragment):
        path = tmp_path / name
        path.write_bytes(b"x")
        with pytest.raises(SystemExit) as exc:
            c.read_cell_table(path)
        assert fragment in str(exc.value)

    def test_gzipped_csv_with_unnamed_index_column(self, tmp_path):
        path = tmp_path / "side.csv.gz"
        with gzip.open(path, "wt") as fh:
            fh.write(",final_celltype\nGSE1:AAAC-1,Ex\nGSE1:AAAG-1,\n")
        got = c.read_cell_table(path)
        assert list(got.index) == ["GSE1:AAAC-1", "GSE1:AAAG-1"]
        assert list(got["final_celltype"]) == ["Ex", ""]

    def test_sample_from_cell_id_and_donor_from_sample_table(self, tmp_path):
        cells = [(f"S:AAA{i}-L{i % 4}", "", "Astrocyte", "astro") for i in range(40)]
        args = _study(tmp_path, cells)
        i = args.index("--donor-column")
        del args[i:i + 2]
        table = _tsv(tmp_path / "samples.tsv", [{"sample_id": f"S_L{k}", "donor_id": f"donor{k // 2}"}
                                               for k in range(4)])
        res = _run([*args, r"--sample-regex=-(L\d)$", "--sample-format", "S_{0}", "--sample-table",
                    str(table)], tmp_path / "out")
        assert res["summary"]["n_donors"] == 2 and res["summary"]["n_samples"] == 4


    def test_donor_and_sample_from_the_obs_of_an_h5ad(self, tmp_path):
        import anndata as ad
        cells = [(f"S:c{i}", "", "Astrocyte", "astro") for i in range(40)]
        args = _study(tmp_path, cells)
        i = args.index("--donor-column")
        del args[i:i + 2]
        obs = pd.DataFrame({"donor_id": [f"donor{i % 5}" for i in range(50)], "sample_id": [f"s{i % 10}" for i in range(50)]},
                           index=[f"S:c{i}" for i in range(50)])
        meta = tmp_path / "prepared.h5ad"
        ad.AnnData(X=np.zeros((50, 2), dtype=np.float32), obs=obs).write_h5ad(meta)
        res = _run([*args, "--cell-meta", str(meta), "--donor-column", "donor_id", "--sample-column", "sample_id",
                    "--our-object", str(meta)], tmp_path / "out")
        assert (res["summary"]["n_donors"], res["summary"]["n_samples"]) == (5, 10)
        assert res["summary"]["n_cells_unknown_donor"] == 0
        assert res["summary"]["blindness"]["verdict"] == "no_leak_found"

    def test_a_named_donor_column_that_is_nowhere_is_an_error_not_a_silent_fallback(self, tmp_path, capsys):
        args = _study(tmp_path, _cells(13))
        args[args.index("--donor-column") + 1] = "donor_identifier"
        assert c.main([*args, "--output", str(tmp_path / "out")]) == 2
        assert "donor_identifier" in capsys.readouterr().err

    def test_cells_without_a_donor_are_announced_not_hidden(self, tmp_path, capsys):
        # Two ID formats in one deposit; the pattern only fits the first.
        cells = [(f"S:AAA{i}-{'L' if i % 2 else 'D'}{i % 4}", "", "Astrocyte", "astro") for i in range(40)]
        args = _study(tmp_path, cells)
        i = args.index("--donor-column")
        del args[i:i + 2]
        out = tmp_path / "out"
        res = _run([*args, r"--sample-regex=-(L\d)$"], out)
        assert res["summary"]["n_cells_unknown_donor"] == 20
        assert "20 cells have no donor" in (out / "report.md").read_text()
        assert "no donor" in capsys.readouterr().err


# --------------------------------------------------------------------------- Slurm script


class TestSlurm:
    def test_unset_partition_and_account_are_commented_out_never_guessed(self, tmp_path):
        out = tmp_path / "out"
        _run(_study(tmp_path, _cells(10)), out)
        text = (out / "slurm" / "celltype_concordance.sbatch").read_text()
        assert "# #SBATCH --partition=" in text and "# #SBATCH --account=" in text
        assert not re.search(r"^#SBATCH --(partition|account)=", text, re.M)
        assert "sbatch" not in text.split("set -euo pipefail")[1], "the script must not submit anything"

    def test_site_values_come_from_the_profile(self, tmp_path):
        profile = tmp_path / "site.yaml"
        profile.write_text("partition: cpu\naccount: lab_x\ncpus: 4\nmem: 16G\ntime: '00:30:00'\n"
                           "setup:\n  - module load Python\npython: uv run python\n"
                           "launcher: /opt/site/launch\nlauncher_env:\n  SITE_CMD: bash\n")
        out = tmp_path / "out"
        _run([*_study(tmp_path, _cells(11)), "--slurm-profile", str(profile)], out)
        text = (out / "slurm" / "celltype_concordance.sbatch").read_text()
        assert "#SBATCH --partition=cpu" in text and "#SBATCH --account=lab_x" in text
        assert "#SBATCH --cpus-per-task=4" in text and "module load Python" in text
        assert "SITE_CMD=bash sbatch --partition=cpu --account=lab_x" in text
        assert "/opt/site/launch" in text

    def test_slurm_only_writes_the_script_and_nothing_else(self, tmp_path):
        out = tmp_path / "out"
        assert c.main([*_study(tmp_path, _cells(12)), "--slurm-only", "--output", str(out)]) == 0
        assert (out / "slurm" / "celltype_concordance.sbatch").exists()
        assert not (out / "report.md").exists()
        text = (out / "slurm" / "celltype_concordance.sbatch").read_text()
        assert "--slurm-only" not in text and "celltype_concordance.py" in text


# --------------------------------------------------------------------------- demo


@pytest.fixture(scope="module")
def demo(tmp_path_factory):
    out = tmp_path_factory.mktemp("demo")
    proc = subprocess.run([sys.executable, str(SCRIPT), "--demo", "--output", str(out)], capture_output=True,
                          text=True)
    assert proc.returncode == 0, proc.stderr
    return out


class TestDemo:
    def test_demo_inputs_say_they_are_synthetic(self):
        for name in ("synthetic_author_labels.tsv", "synthetic_our_labels.tsv"):
            assert (EXAMPLES / name).read_text().startswith("# SYNTHETIC")

    def test_generator_reproduces_the_committed_demo_tables(self, tmp_path, monkeypatch):
        gen = _load_example("make_synthetic_demo")
        monkeypatch.setattr(gen, "HERE", tmp_path)
        gen.main()
        for name in ("synthetic_author_labels.tsv", "synthetic_our_labels.tsv", "synthetic_our_input_cells.txt",
                     "synthetic_truth.json"):
            assert (tmp_path / name).read_text() == (EXAMPLES / name).read_text(), name

    def test_every_cell_is_accounted_for(self, demo):
        res = json.loads((demo / "result.json").read_text())["summary"]
        assert res["n_author_cells"] == TRUTH["author_cells"]
        got = {k: v for k, v in res["status_counts"].items() if v}
        assert got == TRUTH["status"]
        assert res["matching"]["qc_removal_verified"] is True
        assert res["matching"]["our_cells_not_in_author"] == TRUTH["our_cells_not_in_author"]

    @pytest.mark.parametrize("level, denominator, key", [
        ("fine", "both_labelled", "fine_both_labelled"),
        ("fine", "all_author_labelled", "fine_all_author_labelled"),
        ("broad", "both_labelled", "broad_both_labelled"),
    ])
    def test_per_class_jaccard_matches_the_planted_truth(self, demo, level, denominator, key):
        got = _classes(demo, level, denominator)
        assert set(got) == set(TRUTH[key])
        for cid, (inter, union) in TRUTH[key].items():
            assert (int(got[cid]["n_intersection"]), int(got[cid]["n_union"])) == (inter, union), cid
            assert float(got[cid]["jaccard"]) == pytest.approx(inter / union)

    def test_swap_rate_is_recovered(self, demo):
        tr = {(r["author_label"], r["our_label"]): int(r["n_cells"])
              for r in _read(demo / "tables" / "transitions.tsv")}
        swap = TRUTH["swap"]
        assert tr[(swap["author"], swap["ours"])] == swap["cells"]
        assert tr[(swap["author"], swap["ours"])] / (tr[(swap["author"], "Oligo")] + swap["cells"]) == 0.1

    def test_headline_numbers_on_both_denominators(self, demo):
        head = json.loads((demo / "result.json").read_text())["summary"]["headline"]["fine"]
        for den, key in (("both_labelled", "agreement_both_labelled"),
                         ("all_author_labelled", "agreement_all_author_labelled")):
            agree, n = TRUTH[key]
            a = agree / n
            assert head[den]["agreement"]["estimate"] == pytest.approx(a)
            assert head[den]["pooled_jaccard"]["estimate"] == pytest.approx(a / (2 - a))
        fine = TRUTH["fine_both_labelled"]
        assert head["both_labelled"]["macro_jaccard"]["estimate"] == pytest.approx(
            sum(i / u for i, u in fine.values()) / len(fine))

    def test_interval_for_the_swapped_class_is_the_donor_level_one(self, demo):
        per = TRUTH["oligodendrocyte_per_donor"]
        want = s.clustered_proportion(np.array(per["agree"]), np.array(per["union"]))
        got = _classes(demo)[OLIGO]
        assert int(got["n_donors"]) == 6
        for k in ("wilson_lo", "wilson_hi", "clopper_pearson_lo", "clopper_pearson_hi", "n_eff"):
            assert float(got[k]) == pytest.approx(want[k], rel=1e-6), k
        assert float(got["naive_hi"]) - float(got["naive_lo"]) < float(got["wilson_hi"]) - float(got["wilson_lo"])

    def test_relations_cover_rename_resolution_and_swap(self, demo):
        from collections import Counter
        rel = Counter(r["relation"] for r in _read(demo / "tables" / "per_cell.tsv.gz") if r["status"] == "compared")
        assert rel == {"same_term": 71 + 288 + 80 + 48 + 32, "author_finer": 156, "ours_finer": 228,
                       "different_broad_class": 32}

    def test_unreviewed_mapping_is_listed_and_sensitivity_is_reported(self, demo):
        res = json.loads((demo / "result.json").read_text())
        assert res["status"] == "provisional"
        queue = {r["label"] for r in _read(demo / "tables" / "mapping_review_queue.tsv")}
        assert queue == {"In_PVALB : LHX6-PVALB", "Cluster_17"}
        sens = {r["scenario"]: r for r in _read(demo / "tables" / "sensitivity.tsv")
                if r["level"] == "fine" and r["denominator"] == "both_labelled"}
        agree, n = TRUTH["agreement_accepted_mappings_only"]
        assert float(sens["accepted_mappings_only"]["agreement"]) == pytest.approx(agree / n)
        assert int(sens["accepted_mappings_only"]["n_cells"]) == n
        assert float(sens["all_mappings"]["agreement"]) == pytest.approx(903 / 935)

    def test_mapping_sources_are_recorded_per_side(self, demo):
        rows = {(r["side"], r["column"], r["label"]): r for r in _read(demo / "tables" / "label_mappings.tsv")}
        assert rows[("author", "author_subtype", "Astrocytes")]["status"] == "auto"
        assert rows[("author", "author_subtype", "Excitatory neurons")]["status"] == "reused"
        assert rows[("author", "author_subtype", "In_SST : LHX6-SST")]["status"] == "curated"
        assert rows[("author", "author_subtype", "In_PVALB : LHX6-PVALB")]["status"] == "needs-review"
        assert rows[("author", "author_subtype", "Unassigned")]["status"] == "not-a-cell-type"
        assert rows[("ours", "our_subclass", "Sst")]["status"] == "supplied"
        assert rows[("ours", "our_class", "Exc")]["status"] == "curated"

    def test_author_totals_check_finds_the_planted_mismatch(self, demo):
        check = {r["label"]: r for r in _read(demo / "tables" / "label_count_check.tsv")}
        assert check["Microglia"]["difference"] == "-2"
        assert check["Oligodendrocytes"]["difference"] == "0"

    def test_level_pairs_cover_every_column_combination(self, demo):
        pairs = {(r["author_column"], r["our_column"]) for r in _read(demo / "tables" / "level_pairs.tsv")}
        assert pairs == {(a, b) for a in ("author_major", "author_subtype") for b in ("our_class", "our_subclass")}

    def test_report_carries_threshold_source_disclaimer_and_caveats(self, demo):
        report = (demo / "report.md").read_text()
        assert "not a medical device" in report
        assert "0.75" in report and "Hennig" in report
        assert "PROVISIONAL" in report
        assert "sampling variation" in report

    def test_demo_writes_nothing_into_the_skill_folder(self, tmp_path):
        before = sorted(p.name for p in SKILL_DIR.rglob("*") if "__pycache__" not in p.parts)
        proc = subprocess.run([sys.executable, str(SCRIPT), "--demo", "--output", str(tmp_path)],
                              capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr
        after = sorted(p.name for p in SKILL_DIR.rglob("*") if "__pycache__" not in p.parts)
        assert before == after

    def test_checksums_verify_from_the_output_directory(self, demo):
        lines = (demo / "reproducibility" / "checksums.sha256").read_text().splitlines()
        assert len(lines) >= 12
        import hashlib
        for line in lines:
            digest, rel = line.split("  ", 1)
            assert hashlib.sha256((demo / rel).read_bytes()).hexdigest() == digest, rel


def _load_example(name: str):
    spec = importlib.util.spec_from_file_location(name, EXAMPLES / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _parse_output_contract(skill_md: Path) -> list[str]:
    text = skill_md.read_text()
    mm = re.search(r"##\s*Output Structure\s*\n+```[^\n]*\n(.*?)\n```", text, re.S)
    if not mm:
        return []
    files, parents = [], {}
    for raw in mm.group(1).splitlines():
        if not raw.strip():
            continue
        parts = re.split(r"\s+#", raw, maxsplit=1)
        entry, comment = parts[0], (parts[1] if len(parts) > 1 else "")
        pm = re.match(r"^([\s│├└─]*)(.*)$", entry)
        prefix, name = pm.group(1), pm.group(2).strip()
        depth = len(prefix) // 4
        if not name or depth == 0:
            continue
        if name.endswith("/"):
            parents[depth] = name.rstrip("/")
            for d in [k for k in parents if k > depth]:
                del parents[d]
            continue
        if "optional" in comment.lower():
            continue
        rel = "/".join(parents[d] for d in sorted(parents) if d < depth)
        files.append(f"{rel}/{name}" if rel else name)
    return files


class TestOutputContract:
    """Every artifact promised in SKILL.md '## Output Structure' must be produced."""

    def test_documented_outputs_are_produced(self, demo):
        promised = _parse_output_contract(SKILL_DIR / "SKILL.md")
        assert len(promised) >= 15, "no parseable Output Structure"
        missing = [p for p in promised if not (demo / p).exists()]
        assert not missing, "promised but not produced: " + ", ".join(missing)

    def test_figures_are_real_images(self, demo):
        for name in ("confusion_heatmap.png", "jaccard_intervals.png", "cell_flow.png"):
            data = (demo / "figures" / name).read_bytes()
            assert data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) > 5000, name


def test_no_site_specific_strings_in_the_public_skill():
    banned = ("nemo", "crick", "proj-datachallenge", "gamill", "u_datachallenge", "babs")
    for path in SKILL_DIR.rglob("*"):
        if path.is_file() and path.suffix in (".py", ".md", ".tsv", ".yaml", ".json", ".txt") \
                and "__pycache__" not in path.parts and path.name != Path(__file__).name:
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
            for word in banned:
                assert word not in text, f"{word!r} in {path.relative_to(SKILL_DIR)}"


def test_report_numbers_do_not_round_a_near_miss_to_exactly_one():
    assert c._num(0.999569) == "0.999569" and c._num(1.0) == "1.000" and c._num(0.9321) == "0.932"
    assert c._num(0.0004) == "0.000400" and c._num(0.0) == "0.000" and c._num(float("nan")) == "–"
    assert c._ci(0.999405, 0.999688) == "0.999405 to 0.999688" and c._ci(0.61, 1.0) == "0.610 to 1.000"
    assert c._ci(0.9993, 0.9994) == "0.999 to 0.999" and c._ci(0.0, 0.2987) == "0.000 to 0.299"


def test_math_isnan_guard():
    assert math.isnan(s.jaccard(0, 0))
