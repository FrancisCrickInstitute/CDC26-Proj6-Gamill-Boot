"""Tests for paper-celltype-extractor.

Run with: pytest skills/paper-celltype-extractor/tests/ -v

No network. Spreadsheet fixtures are written by the skill's own stdlib XLSX
writer, so the reader is tested against files whose content is known exactly.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPT = SKILL_DIR / "paper_celltype_extractor.py"
DEMO_DIR = SKILL_DIR / "examples" / "synthetic_study"
DEMO_EXTRACTION = SKILL_DIR / "examples" / "synthetic_extraction.tsv"


def _load():
    spec = importlib.util.spec_from_file_location("paper_celltype_extractor", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["paper_celltype_extractor"] = mod
    spec.loader.exec_module(mod)
    return mod


m = _load()


# --------------------------------------------------------------------------- spreadsheet I/O


@given(st.integers(min_value=0, max_value=18277))
def test_property_column_letters_round_trip(index):
    assert m.col_to_index(m.index_to_col(index)) == index


@pytest.mark.parametrize("ref, expected", [("A1", (0, 0)), ("D7", (3, 6)), ("AA10", (26, 9)), ("AQ77", (42, 76))])
def test_split_ref(ref, expected):
    assert m.split_ref(ref) == expected


_cell = st.one_of(st.just(""), st.text(alphabet="abcXYZ -:[]0123", min_size=1, max_size=8).map(str.strip),
                  st.integers(min_value=0, max_value=10**6).map(str))


@settings(deadline=None, max_examples=40)
@given(st.lists(st.lists(_cell, min_size=1, max_size=6), min_size=1, max_size=8), st.booleans())
def test_property_xlsx_round_trip_keeps_sparse_cells_in_place(grid, shared):
    import tempfile
    width = max(len(r) for r in grid)
    grid = [r + [""] * (width - len(r)) for r in grid]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "t.xlsx"
        m.write_xlsx(path, {"S": grid}, shared_strings=shared)
        got = m.read_xlsx(path)["S"]
    trimmed = [r for r in grid]
    while trimmed and not any(trimmed[-1]):
        trimmed.pop()
    got = [r + [""] * (width - len(r)) for r in got][:len(trimmed)]
    assert [[c for c in r][:width] for r in got] == trimmed


def test_reader_places_cells_by_reference_not_position(tmp_path):
    # A row holding only A1 and D1 must not collapse to two adjacent cells.
    path = tmp_path / "sparse.xlsx"
    m.write_xlsx(path, {"S": [["a", "", "", "d"], ["", "b", "", ""]]})
    assert m.read_xlsx(path)["S"] == [["a", "", "", "d"], ["", "b", "", ""]]


def test_docx_text(tmp_path):
    path = tmp_path / "t.docx"
    body = ('<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'
            '<w:p><w:r><w:t>Table S2. 1,240 nuclei</w:t></w:r></w:p><w:p><w:r><w:t>Astrocytes</w:t></w:r></w:p>'
            '</w:body></w:document>')
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("word/document.xml", body)
    assert m.read_docx_text(path).splitlines() == ["Table S2. 1,240 nuclei", "Astrocytes"]


# --------------------------------------------------------------------------- inventory


@pytest.mark.parametrize("name, kind", [
    ("paper.md", "text"), ("s1.pdf", "pdf"), ("t.xlsx", "spreadsheet"), ("t.csv.gz", "spreadsheet"),
    ("x.h5ad.gz", "deposit_object"), ("o.rds", "deposit_object"), ("a.R", "code"), ("c.zip", "archive"),
    ("d.docx", "document"), ("RAW.tar", "archive"), ("readme.txt", "text"),
])
def test_classify(name, kind):
    assert m.classify(Path(name)) == kind


# --------------------------------------------------------------------------- count tables


GRID = [
    ["Donor", "Group", "Total", "Astro", "Micro", "Neuron"],
    ["D1", "ctrl", "60", "10", "20", "30"],
    ["D2", "ctrl", "65", "11", "21", "31"],
    ["D3", "AD", "70", "12", "22", "33"],
    ["", "", "195", "33", "63", "94"],
]


def test_count_table_and_total_row_are_detected():
    (table,) = m.detect_count_tables(GRID, "S")
    assert [c for _, c in table.columns] == ["Total", "Astro", "Micro", "Neuron"]
    assert table.data_rows == [1, 2, 3]
    assert [t.row for t in table.total_rows] == [4]


def test_reconciliation_and_column_relations():
    # GRID's Total column holds 5 nuclei more than its cell-type columns (60/65/70 vs 60/63/67).
    (table,) = m.detect_count_tables(GRID, "S")
    rec = {r["column"]: r for r in m.reconcile(table, GRID)}
    assert rec["Astro"]["data_sum"] == 33 and rec["Astro"]["printed_total"] == 33 and rec["Astro"]["match"]
    (rel,) = m.column_relations(table, GRID)
    assert (rel["column"], rel["relation"], rel["difference"]) == ("Total", "at_least_sum_of", 5)
    assert m.leaf_sum(table, GRID) == 190


def test_column_that_is_an_exact_sum_of_a_run():
    grid = [["Donor", "Neurons", "Ex", "In", "Astro"], ["d1", "9", "6", "3", "4"], ["d2", "12", "7", "5", "2"]]
    (table,) = m.detect_count_tables(grid, "S")
    (rel,) = m.column_relations(table, grid)
    assert (rel["column"], rel["relation"], rel["columns"]) == ("Neurons", "sum_of", ["Ex", "In"])
    assert m.leaf_sum(table, grid) == 6 + 7 + 3 + 5 + 4 + 2


def test_subtotal_rows_with_text_in_the_id_column():
    grid = [["Sample", "A", "B"], ["s1", "1", "2"], ["s2", "3", "4"], ["group note text", "4", "6"],
            ["s3", "5", "6"], ["s4", "7", "8"], ["another note", "12", "14"]]
    (table,) = m.detect_count_tables(grid, "S")
    assert [t.row for t in table.total_rows] == [3, 6]
    assert {r["column"]: r["data_sum"] for r in m.reconcile(table, grid)} == {"A": 16, "B": 20}


def test_partial_total_row_with_blank_id():
    grid = [["Donor", "N", "A", "B"], ["d1", "5", "2", "3"], ["d2", "9", "4", "5"], ["", "14", "", ""]]
    (table,) = m.detect_count_tables(grid, "S")
    assert [t.row for t in table.total_rows] == [3]


def test_total_like_column_with_unassigned_remainder():
    grid = [["Sample", "Nuclei", "A", "B"], ["s1", "12", "5", "5"], ["s2", "20", "9", "10"], ["s3", "7", "3", "3"]]
    (table,) = m.detect_count_tables(grid, "S")
    rel = [r for r in m.column_relations(table, grid) if r["column"] == "Nuclei"]
    assert rel and rel[0]["relation"] == "at_least_sum_of" and rel[0]["difference"] == 4
    assert m.leaf_sum(table, grid) == 35


def test_labelled_group_subtotals_are_not_grand_totals():
    # Real layout (Genome Med 2025 Table S1): each diagnosis group ends in a labelled per-group total.
    grid = [["Samples", "All", "A", "B"], ["n1", "5", "2", "3"], ["n2", "7", "3", "4"],
            ["Total number of cells", "12", "5", "7"], ["d1", "9", "4", "4"], ["d2", "6", "3", "3"],
            ["Total number of cells", "15", "7", "7"]]
    (table,) = m.detect_count_tables(grid, "S")
    assert [t.kind for t in table.total_rows] == ["subtotal", "subtotal"]
    assert all(r["match"] is None for r in m.reconcile(table, grid))


def test_total_column_with_row_exceptions_is_reported_not_dropped():
    # Real case: two donors' cell-type columns sum to MORE than their 'All cell types' total.
    grid = [["Samples", "All cell types", "A", "B"], ["s1", "12", "5", "5"], ["s2", "20", "9", "10"],
            ["s3", "7", "3", "3"], ["s4", "9", "6", "6"]]
    (table,) = m.detect_count_tables(grid, "S")
    (rel,) = m.column_relations(table, grid)
    assert rel["relation"] == "total_with_exceptions"
    assert rel["difference"] == 48 - 47
    assert rel["exceptions"] == "s4:-3"
    assert m.leaf_sum(table, grid) == 47


@settings(deadline=None, max_examples=60)
@given(st.lists(st.lists(st.integers(min_value=1, max_value=500), min_size=2, max_size=4), min_size=2, max_size=8)
       .filter(lambda rows: len({len(r) for r in rows}) == 1))
def test_property_appended_sum_row_is_a_total_and_sums_reconcile(rows):
    width = len(rows[0])
    header = ["id"] + [f"c{i}" for i in range(width)]
    body = [[f"r{i}"] + [str(v) for v in r] for i, r in enumerate(rows)]
    total = [""] + [str(sum(r[i] for r in rows)) for i in range(width)]
    grid = [header] + body + [total]
    tables = m.detect_count_tables(grid, "S")
    assert tables
    table = tables[0]
    assert len(rows) + 1 in [t.row for t in table.total_rows]
    for rec in m.reconcile(table, grid):
        assert rec["match"] is True


def test_labelled_total_that_disagrees_is_reported_as_mismatch():
    grid = [["Donor", "A", "B"], ["d1", "1", "2"], ["d2", "3", "4"], ["Total", "5", "6"]]
    (table,) = m.detect_count_tables(grid, "S")
    rec = {r["column"]: r for r in m.reconcile(table, grid)}
    assert rec["A"]["match"] is False and rec["A"]["printed_total"] == 5 and rec["A"]["data_sum"] == 4
    assert rec["B"]["match"] is True


# --------------------------------------------------------------------------- stated counts


def test_stated_counts_are_found_with_units():
    text = ("we retained 87,470 high-quality nuclei and 424,528 nuclei (362,224 neurons, after QC); "
            "astrocytes (n = 160) were rare. Published in 2023.")
    found = {(s.value, s.unit) for s in m.find_stated_counts(text)}
    assert {(87470, "nuclei"), (424528, "nuclei"), (362224, "neurons"), (160, "n")} <= found
    assert not any(s.value == 2023 for s in m.find_stated_counts(text))


def test_stated_counts_are_cross_checked_against_tables():
    (table,) = m.detect_count_tables(GRID, "S")
    stated = m.find_stated_counts("In total 195 nuclei, 190 assigned cells, and 999 cells elsewhere.")
    checks = {c["value"]: c for c in m.cross_check(stated, [(table, GRID)])}
    assert checks[195]["matched_in"] and checks[190]["matched_in"]
    assert checks[999]["matched_in"] == ""


# --------------------------------------------------------------------------- labels


def test_label_conflicts_catch_swapped_and_variant_labels():
    entries = (m.scan_labels("Fig 1j: In10 : ADARB2-LAMP5-KIT; In11 : LHX6-ADARB2-LAMP5-HCRTR2; "
                             "In16 : ADARB2-VIP-TAC3-NRP1", "paper.md")
               + m.scan_labels("In10:[LHX6-ADARB2-LAMP5-HCRTR2] In11:[ADARB2-LAMP5-KIT] Ex14:|FEZF2-HTR2C] "
                               "In16:[ADARB2-VIP-TAC3]", "S4.xlsx:Absolute"))
    conflicts = {c["key"]: c for c in m.label_conflicts(entries)}
    assert conflicts["In10"]["kind"] == "conflict"
    assert conflicts["In11"]["kind"] == "conflict"
    assert conflicts["In16"]["kind"] == "variant"
    assert "Ex14" not in conflicts


def test_layer_strings_are_not_marker_labels():
    # Prose such as "Ex1 L2/3 IT" must not be read as a marker label "L2-3".
    assert m.scan_labels("Ex1 L2/3 IT neurons; Ex9 L5 IT; In3 L1-2 interneurons", "paper.md") == []


def test_region_and_dataset_names_are_not_marker_labels():
    # Real prose: "Ex5 in BA7-E…", "Ex6 maps to SEA-AD…".
    assert m.scan_labels("Ex5 BA7-E nuclei; Ex6 SEA-AD supertype; Ex7 BA17-E", "paper.md") == []
    assert m.scan_labels("Ex6 : RORB-MME", "s") == [("Ex6", "RORB-MME", "s")]


def test_code_label_strings_are_collected():
    code = 'df$type[df$cluster == 9] <- "Myelin-enriched microglia"\nx <- "not a label"\n'
    assert m.scan_code_labels(code, "analysis.R") == [("Myelin-enriched microglia", "analysis.R")]


# --------------------------------------------------------------------------- extraction validation


HEADER = ["dataset", "study", "cell_type_label", "level", "parent_class", "n_cells", "n_basis",
          "changes_identified", "source"]


def _row(**kw):
    base = dict(zip(HEADER, ["GSE1", "s", "Astrocyte", "major", "-", "100", "reported in paper",
                             "no change reported", "Fig 1"]))
    base.update(kw)
    return base


def test_valid_rows_pass():
    assert m.validate_extraction([_row(), _row(cell_type_label="Microglia", n_cells="not reported",
                                                n_basis="NOT PUBLISHED: checked Tables S1-S4")]) == []


def test_gse_alias_is_accepted():
    row = _row()
    row["gse"] = row.pop("dataset")
    assert m.validate_extraction([row]) == []


@pytest.mark.parametrize("change, fragment", [
    ({"n_cells": "12.5"}, "n_cells"),
    ({"n_cells": "-3"}, "n_cells"),
    ({"n_basis": "from the paper"}, "n_basis"),
    ({"n_cells": "100", "n_basis": "NOT PUBLISHED: checked S1"}, "NOT PUBLISHED"),
    ({"n_cells": "not reported", "n_basis": "reported in paper"}, "not reported"),
    ({"n_cells": "not reported", "n_basis": "NOT PUBLISHED"}, "checked"),
    ({"source": ""}, "source"),
    ({"changes_identified": ""}, "changes_identified"),
])
def test_invalid_rows_are_flagged(change, fragment):
    issues = m.validate_extraction([_row(**change)])
    assert issues and any(fragment in i["message"] for i in issues)


def test_missing_column_and_duplicates_are_flagged():
    row = _row()
    del row["source"]
    assert any("missing column" in i["message"] for i in m.validate_extraction([row]))
    assert any("duplicate" in i["message"] for i in m.validate_extraction([_row(), _row()]))


def test_parent_sums_are_reported_not_failed():
    rows = [_row(cell_type_label="Microglia", n_cells="10"),
            _row(cell_type_label="ARM", level="subtype", parent_class="Microglia", n_cells="6"),
            _row(cell_type_label="Homeostatic", level="subtype", parent_class="Microglia", n_cells="3")]
    assert m.validate_extraction(rows) == []
    (s,) = m.parent_sums(rows)
    assert (s["parent_class"], s["parent_n"], s["children_sum"], s["difference"]) == ("Microglia", 10, 9, -1)


# --------------------------------------------------------------------------- end to end


def _parse_output_contract(skill_md: Path) -> list[str]:
    mm = re.search(r"##\s*Output Structure\s*\n+```[^\n]*\n(.*?)\n```", skill_md.read_text(), re.S)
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


class TestDemo:
    def test_demo_finds_the_planted_problems(self, tmp_path):
        before = sorted(str(p) for p in SKILL_DIR.rglob("*") if "__pycache__" not in p.parts)
        proc = subprocess.run([sys.executable, str(SCRIPT), "--demo", "--output", str(tmp_path)],
                              capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr
        summary = json.loads((tmp_path / "result.json").read_text())["summary"]
        # One count sheet; the DEG and marker sheets must not be mistaken for counts.
        assert summary["count_tables"] == 1
        assert summary["label_conflicts"] == 2  # In1 and In2 swapped between paper and supplement
        assert summary["stated_counts_unmatched"] == 1  # the pre-QC 1,300
        assert summary["extraction_issues"] == 0
        with (tmp_path / "tables" / "column_relations.tsv").open() as fh:
            (rel,) = list(csv.DictReader(fh, delimiter="\t"))
        assert (rel["column"], rel["relation"], rel["difference"]) == ("Nuclei", "at_least_sum_of", "52")
        with (tmp_path / "tables" / "count_tables.tsv").open() as fh:
            (tab,) = list(csv.DictReader(fh, delimiter="\t"))
        assert tab["total_rows(row:kind)"].count("subtotal") == 2
        with (tmp_path / "tables" / "stated_counts.tsv").open() as fh:
            matched = {r["value"]: r["matched_in"] for r in csv.DictReader(fh, delimiter="\t")}
        assert matched["1240"] and matched["1188"]
        assert "not a medical device" in (tmp_path / "report.md").read_text()
        after = sorted(str(p) for p in SKILL_DIR.rglob("*") if "__pycache__" not in p.parts)
        assert before == after, "demo wrote into the skill folder"

    def test_invalid_extraction_fails_loudly(self, tmp_path):
        bad = tmp_path / "bad.tsv"
        bad.write_text("\t".join(HEADER) + "\n" + "\t".join(["G", "s", "X", "major", "-", "5",
                                                              "NOT PUBLISHED: checked S1", "none", "Fig"]) + "\n")
        proc = subprocess.run([sys.executable, str(SCRIPT), "--extraction", str(bad), "--output",
                               str(tmp_path / "out")], capture_output=True, text=True)
        assert proc.returncode == 1
        assert "NOT PUBLISHED" in (tmp_path / "out" / "report.md").read_text()


class TestOutputContract:
    """Every artifact promised in SKILL.md '## Output Structure' must be produced."""

    def test_documented_outputs_are_produced(self, tmp_path):
        promised = _parse_output_contract(SKILL_DIR / "SKILL.md")
        assert promised, "no parseable Output Structure"
        proc = subprocess.run([sys.executable, str(SCRIPT), "--demo", "--output", str(tmp_path)],
                              capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr
        missing = [p for p in promised if not (tmp_path / p).exists()]
        assert not missing, "promised but not produced: " + ", ".join(missing)
