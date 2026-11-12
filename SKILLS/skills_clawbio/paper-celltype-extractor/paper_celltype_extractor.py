#!/usr/bin/env python3
"""paper-celltype-extractor: audit a study's sources for published cell-type evidence.

The agent reads the paper and writes the cell-type extraction; this script does
the mechanical part that closes gaps and catches errors:

  * inventories every source file (paper text, supplements, deposit, code) and
    records what was and was not read, so "not published" claims name what was checked;
  * opens every sheet of every spreadsheet by cell reference, exports it, and
    detects per-donor/per-sample count tables with their total and subtotal rows;
  * reconciles column sums with printed totals and finds column relations
    (a column that is the sum of others, or a total with an unassigned remainder);
  * cross-checks every count stated in the text against those sums;
  * finds cluster labels that disagree between sources (e.g. In10 and In11 swapped);
  * validates the agent's extraction table (counts, provenance, gap wording).

Usage:
    python paper_celltype_extractor.py --input <sources_dir> --output <dir>
    python paper_celltype_extractor.py --input <sources_dir> --extraction cell_types.tsv --output <dir>
    python paper_celltype_extractor.py --demo --output /tmp/paper_celltype_demo
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import re
import shlex
import statistics
import sys
import zipfile
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

_SKILL_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _SKILL_DIR.parent.parent
for _p in (str(_PROJECT_ROOT), str(_SKILL_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from clawbio.common.report import (  # noqa: E402
    generate_report_footer,
    generate_report_header,
    skill_version,
    write_result_json,
)
from clawbio.common.reproducibility import (  # noqa: E402
    write_checksums,
    write_commands_sh,
    write_environment_yml,
)

SKILL_NAME = "paper-celltype-extractor"
EXAMPLES = _SKILL_DIR / "examples"
MAX_MEMBER_BYTES = 5_000_000

_M = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

KINDS = {
    "spreadsheet": (".xlsx", ".xlsm", ".csv", ".tsv", ".xls"),
    "text": (".md", ".txt", ".tex", ".html", ".htm", ".json", ".yaml", ".yml", ".soft"),
    "pdf": (".pdf",),
    "document": (".docx", ".doc"),
    "deposit_object": (".h5ad", ".h5", ".rds", ".rda", ".rdata", ".loom", ".mtx", ".h5seurat", ".zarr",
                       ".parquet", ".feather"),
    "code": (".py", ".r", ".ipynb", ".sh", ".rmd", ".qmd", ".jl"),
}
ID_LIKE_HEADER = re.compile(
    r"\b(id|donor|sample|subject|patient|case|individual|age|year|pmi|rin|braak|batch|lane|plate)\b", re.I)
TOTAL_LABEL = re.compile(r"^\s*(grand\s+)?(total|sum|all|overall)\b", re.I)
TOTAL_HEADER = re.compile(r"total|sum|\ball\b|nuclei|cells|count|number", re.I)


# --------------------------------------------------------------------------- spreadsheets


def col_to_index(letters: str) -> int:
    n = 0
    for ch in letters.upper():
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def index_to_col(index: int) -> str:
    out = ""
    index += 1
    while index:
        index, rem = divmod(index - 1, 26)
        out = chr(65 + rem) + out
    return out


def split_ref(ref: str) -> tuple[int, int]:
    mm = re.fullmatch(r"([A-Za-z]+)(\d+)", ref)
    if not mm:
        raise ValueError(f"bad cell reference {ref!r}")
    return col_to_index(mm.group(1)), int(mm.group(2)) - 1


def _cell_text(cell: ET.Element, shared: list[str]) -> str:
    kind = cell.get("t", "")
    if kind == "inlineStr":
        node = cell.find(f"{{{_M}}}is")
        return "".join(t.text or "" for t in node.iter(f"{{{_M}}}t")) if node is not None else ""
    v = cell.find(f"{{{_M}}}v")
    if v is None or v.text is None:
        return ""
    if kind == "s":
        return shared[int(v.text)]
    if kind == "b":
        return "TRUE" if v.text == "1" else "FALSE"
    return v.text


def read_xlsx(path: Path) -> dict[str, list[list[str]]]:
    """Every sheet as a dense grid of strings. Cells are placed by their reference."""
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(f"{{{_M}}}si"):
                shared.append("".join(t.text or "" for t in si.iter(f"{{{_M}}}t")))
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        sheets: dict[str, list[list[str]]] = {}
        for s in ET.fromstring(z.read("xl/workbook.xml")).iter(f"{{{_M}}}sheet"):
            target = rels.get(s.get(f"{{{_R}}}id"), "")
            member = target.lstrip("/") if target.startswith("/") else f"xl/{target}"
            if member not in names:
                continue
            cells: dict[tuple[int, int], str] = {}
            next_row = 0
            for row in ET.fromstring(z.read(member)).iter(f"{{{_M}}}row"):
                r = int(row.get("r")) - 1 if row.get("r") else next_row
                next_row = r + 1
                next_col = 0
                for c in row.findall(f"{{{_M}}}c"):
                    col = split_ref(c.get("r"))[0] if c.get("r") else next_col
                    next_col = col + 1
                    text = _cell_text(c, shared)
                    if text != "":
                        cells[(r, col)] = text
            if not cells:
                sheets[s.get("name")] = []
                continue
            height = max(r for r, _ in cells) + 1
            width = max(c for _, c in cells) + 1
            sheets[s.get("name")] = [[cells.get((r, c), "") for c in range(width)] for r in range(height)]
    return sheets


def write_xlsx(path: Path, sheets: dict[str, list[list]], shared_strings: bool = True) -> Path:
    """Minimal standards-conformant XLSX writer (used for fixtures and the bundled demo)."""
    strings: list[str] = []
    index: dict[str, int] = {}

    def cell(ref: str, value) -> str:
        if isinstance(value, bool):
            return f'<c r="{ref}" t="b"><v>{int(value)}</v></c>'
        if isinstance(value, (int, float)):
            return f'<c r="{ref}"><v>{value}</v></c>'
        text = str(value)
        if text == "":
            return ""
        if shared_strings:
            if text not in index:
                index[text] = len(strings)
                strings.append(text)
            return f'<c r="{ref}" t="s"><v>{index[text]}</v></c>'
        return f'<c r="{ref}" t="inlineStr"><is><t xml:space="preserve">{escape(text)}</t></is></c>'

    sheet_xml = []
    for grid in sheets.values():
        rows = []
        for r, row in enumerate(grid):
            body = "".join(cell(f"{index_to_col(c)}{r + 1}", v) for c, v in enumerate(row))
            if body:
                rows.append(f'<row r="{r + 1}">{body}</row>')
        sheet_xml.append(f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<worksheet xmlns="{_M}">'
                         f'<sheetData>{"".join(rows)}</sheetData></worksheet>')
    n = len(sheet_xml)
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        + "".join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" '
                  'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                  for i in range(1, n + 1))
        + ('<Override PartName="/xl/sharedStrings.xml" '
           'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
           if shared_strings else "")
        + "</Types>")
    workbook = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<workbook xmlns="{_M}" '
                f'xmlns:r="{_R}"><sheets>'
                + "".join(f'<sheet name="{escape(name, {chr(34): "&quot;"})}" sheetId="{i}" r:id="rId{i}"/>'
                          for i, name in enumerate(sheets, 1))
                + "</sheets></workbook>")
    rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    wb_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
               '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
               + "".join(f'<Relationship Id="rId{i}" Type="{rel}/worksheet" Target="worksheets/sheet{i}.xml"/>'
                         for i in range(1, n + 1))
               + (f'<Relationship Id="rId{n + 1}" Type="{rel}/sharedStrings" Target="sharedStrings.xml"/>'
                  if shared_strings else "")
               + "</Relationships>")
    root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                 '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                 f'<Relationship Id="rId1" Type="{rel}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", root_rels)
        z.writestr("xl/workbook.xml", workbook)
        z.writestr("xl/_rels/workbook.xml.rels", wb_rels)
        for i, xml in enumerate(sheet_xml, 1):
            z.writestr(f"xl/worksheets/sheet{i}.xml", xml)
        if shared_strings:
            sst = "".join(f'<si><t xml:space="preserve">{escape(s)}</t></si>' for s in strings)
            z.writestr("xl/sharedStrings.xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                                               f'<sst xmlns="{_M}" count="{len(strings)}" '
                                               f'uniqueCount="{len(strings)}">{sst}</sst>')
    return path


def _open_text(path: Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() == ".gz":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", errors="replace")


def read_delimited(path: Path) -> list[list[str]]:
    name = path.name.lower().removesuffix(".gz")
    delim = "\t" if name.endswith(".tsv") else ","
    return [row for row in csv.reader(io.StringIO(_open_text(path)), delimiter=delim)]


def read_docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    paras = []
    for p in root.iter(f"{{{_W}}}p"):
        paras.append("".join(t.text or "" for t in p.iter(f"{{{_W}}}t")))
    return "\n".join(paras)


def classify(path: Path) -> str:
    name = path.name.lower()
    if name.endswith((".tar", ".tar.gz", ".tgz", ".zip")):
        return "archive"
    name = name.removesuffix(".gz")
    suffix = Path(name).suffix
    for kind, exts in KINDS.items():
        if suffix in exts:
            return kind
    return "other"


# --------------------------------------------------------------------------- count tables


def _num(cell: str) -> int | None:
    s = (cell or "").strip().replace(",", "")
    if re.fullmatch(r"\d+(\.0+)?", s):
        return int(float(s))
    return None


@dataclass
class TotalRow:
    row: int
    kind: str  # labelled | subtotal | grand
    block: list[int]


@dataclass
class CountTable:
    sheet: str
    header_row: int
    id_col: int | None
    columns: list[tuple[int, str]]
    data_rows: list[int]
    total_rows: list[TotalRow] = field(default_factory=list)


def _cell(grid: list[list[str]], r: int, c: int) -> str:
    return grid[r][c] if r < len(grid) and c < len(grid[r]) else ""


def detect_count_tables(grid: list[list[str]], sheet: str) -> list[CountTable]:
    """Find a header row followed by >= 2 non-negative integer columns; split data from total rows."""
    width = max((len(r) for r in grid), default=0)
    for h in range(min(15, len(grid))):
        head = [c for c in grid[h] if c.strip()]
        if len(head) < 2 or sum(_num(c) is not None for c in head) > len(head) // 2:
            continue
        body = range(h + 1, len(grid))
        cols = []
        for c in range(width):
            vals = [_cell(grid, r, c).strip() for r in body]
            vals = [v for v in vals if v]
            nums = [v for v in vals if _num(v) is not None]
            name = _cell(grid, h, c).strip() or index_to_col(c)
            if len(nums) >= 2 and len(nums) >= 0.8 * len(vals) and not ID_LIKE_HEADER.search(name):
                cols.append((c, name))
        if len(cols) < 2:
            continue
        count_cols = {c for c, _ in cols}
        id_col = None
        for c in range(width):
            if c in count_cols:
                continue
            filled = [_cell(grid, r, c).strip() for r in body if _cell(grid, r, c).strip()]
            if len(filled) >= 0.5 * len(body):
                id_col = c
                break
        rows = [r for r in body if any(_num(_cell(grid, r, c)) is not None for c in count_cols)]
        ids = [_cell(grid, r, id_col).strip() for r in rows] if id_col is not None else []
        typical = [i for i in ids if i]
        med = statistics.median(len(i) for i in typical) if typical else 0
        spaced = sum(" " in i for i in typical) / len(typical) if typical else 0

        def unlike(idv: str) -> bool:
            if id_col is None or not idv:
                return True
            return (" " in idv and spaced <= 0.5) or (med and len(idv) >= 3 * med)

        table = CountTable(sheet, h, id_col, cols, [])
        block: list[int] = []
        seen: list[int] = []
        for r in rows:
            vals = {c: _num(_cell(grid, r, c)) for c in count_cols if _num(_cell(grid, r, c)) is not None}
            idv = _cell(grid, r, id_col).strip() if id_col is not None else ""

            def equals(rowset: list[int]) -> bool:
                return all(v == sum(_num(_cell(grid, rr, c)) or 0 for rr in rowset) for c, v in vals.items())

            candidate = vals and unlike(idv) and (len(vals) >= 2 or not idv)
            if TOTAL_LABEL.match(idv):
                # A labelled total closes the current block (a group subtotal) or the whole
                # table (grand total); if it equals neither, keep it and let reconcile flag it.
                if len(block) >= 2 and block != seen and equals(block):
                    table.total_rows.append(TotalRow(r, "subtotal", list(block)))
                elif seen and equals(seen):
                    table.total_rows.append(TotalRow(r, "grand", list(seen)))
                else:
                    table.total_rows.append(TotalRow(r, "labelled", list(block or seen)))
                block = []
            elif candidate and len(block) >= 2 and equals(block):
                table.total_rows.append(TotalRow(r, "subtotal", list(block)))
                block = []
            elif candidate and len(seen) >= 2 and equals(seen):
                table.total_rows.append(TotalRow(r, "grand", list(seen)))
                block = []
            else:
                block.append(r)
                seen.append(r)
        table.data_rows = seen
        # Whether a total is a group subtotal is only known once later rows are seen.
        for t in table.total_rows:
            if t.kind != "labelled":
                t.kind = "grand" if set(t.block) == set(seen) else "subtotal"
        return [table]
    return []


def _col_values(table: CountTable, grid, c: int) -> list[int]:
    return [_num(_cell(grid, r, c)) or 0 for r in table.data_rows]


def reconcile(table: CountTable, grid) -> list[dict]:
    """Column sums over data rows against the last total row that covers all data rows."""
    cover = [t for t in table.total_rows if set(t.block) == set(table.data_rows)]
    final = cover[-1] if cover else None
    out = []
    for c, name in table.columns:
        data_sum = sum(_col_values(table, grid, c))
        printed = _num(_cell(grid, final.row, c)) if final else None
        out.append({"sheet": table.sheet, "column": name, "data_sum": data_sum, "printed_total": printed,
                    "match": None if printed is None else printed == data_sum,
                    "data_rows": len(table.data_rows),
                    "subtotal_rows": sum(t.kind == "subtotal" for t in table.total_rows)})
    return out


def column_relations(table: CountTable, grid) -> list[dict]:
    """Columns that equal the sum of a contiguous run of others, or exceed the sum of all leaf columns."""
    cols = table.columns
    values = {c: _col_values(table, grid, c) for c, _ in cols}
    n = len(table.data_rows)
    out: list[dict] = []
    derived: set[int] = set()
    for c, name in cols:
        others = [(cc, nn) for cc, nn in cols if cc != c]
        best = None
        for i in range(len(others)):
            run_sum = [0] * n
            for j in range(i, len(others)):
                vals = values[others[j][0]]
                run_sum = [a + b for a, b in zip(run_sum, vals)]
                if j > i and n >= 2 and run_sum == values[c] and any(values[c]):
                    if best is None or (j - i) < (best[1] - best[0]):
                        best = (i, j)
                    break
        if best:
            derived.add(c)
            out.append({"sheet": table.sheet, "column": name, "relation": "sum_of",
                        "columns": [others[k][1] for k in range(best[0], best[1] + 1)], "difference": 0})
    edge = {cols[0][0], cols[-1][0]}
    ids = [_cell(grid, r, table.id_col).strip() if table.id_col is not None else str(r + 1)
           for r in table.data_rows]
    for c, name in cols:
        named_total = bool(TOTAL_HEADER.search(name))
        if c in derived or not (c in edge or named_total):
            continue
        leaves = [cc for cc, _ in cols if cc != c and cc not in derived]
        if len(leaves) < 2 or n < 2:
            continue
        diffs = [values[c][k] - sum(values[cc][k] for cc in leaves) for k in range(n)]
        if sum(diffs) <= 0:
            continue
        below = [(ids[k], d) for k, d in enumerate(diffs) if d < 0]
        if not below:
            relation = "at_least_sum_of"
        elif named_total and len(below) <= 0.25 * n:
            # A column named as a total that most rows respect: report the rows that break it.
            relation = "total_with_exceptions"
        else:
            continue
        derived.add(c)
        out.append({"sheet": table.sheet, "column": name, "relation": relation,
                    "columns": [nn for cc, nn in cols if cc in leaves], "difference": sum(diffs),
                    "exceptions": "; ".join(f"{i}:{d}" for i, d in below)})
    for rec in out:
        rec.setdefault("exceptions", "")
    return out


def leaf_sum(table: CountTable, grid) -> int:
    derived = {r["column"] for r in column_relations(table, grid)}
    return sum(sum(_col_values(table, grid, c)) for c, name in table.columns if name not in derived)


def _group_sums(table: CountTable, grid) -> list[tuple[str, int]]:
    out: list[tuple[str, int]] = []
    count_cols = {c for c, _ in table.columns}
    width = max((len(r) for r in grid), default=0)
    for g in range(width):
        if g in count_cols or g == table.id_col:
            continue
        values = [_cell(grid, r, g).strip() for r in table.data_rows]
        distinct = sorted({v for v in values if v})
        if not 2 <= len(distinct) <= 20:
            continue
        gname = _cell(grid, table.header_row, g).strip() or index_to_col(g)
        for level in distinct:
            rows = [r for r, v in zip(table.data_rows, values) if v == level]
            for c, name in table.columns:
                out.append((f"{table.sheet}[{gname}={level}] {name}",
                            sum(_num(_cell(grid, r, c)) or 0 for r in rows)))
    return out


# --------------------------------------------------------------------------- text evidence


@dataclass
class StatedCount:
    value: int
    unit: str
    context: str


_NUMBER = r"(\d{1,3}(?:,\d{3})+|\d{2,7})"
_UNITS = (r"(nuclei|nucleus|cells|neurons|barcodes|droplets|astrocytes|microglia|oligodendrocytes|opcs|"
          r"donors|samples|libraries)")
_STATED = re.compile(rf"(?<![\w.,]){_NUMBER}\s+(?:[A-Za-z][\w\-]*\s+){{0,3}}?{_UNITS}\b", re.I)
_N_EQUALS = re.compile(r"\bn\s*=\s*(\d{1,3}(?:,\d{3})+|\d+)", re.I)


def find_stated_counts(text: str) -> list[StatedCount]:
    found: list[StatedCount] = []
    seen: set[tuple[int, str, int]] = set()
    for rx, unit_group in ((_STATED, 2), (_N_EQUALS, None)):
        for mm in rx.finditer(text or ""):
            value = int(mm.group(1).replace(",", ""))
            unit = mm.group(unit_group).lower() if unit_group else "n"
            key = (value, unit, mm.start())
            if key in seen:
                continue
            seen.add(key)
            ctx = " ".join(text[max(0, mm.start() - 70): mm.end() + 70].split())
            found.append(StatedCount(value, unit, ctx))
    return found


def cross_check(stated: list[StatedCount], tables: list[tuple[CountTable, list[list[str]]]]) -> list[dict]:
    index: dict[int, list[str]] = {}

    def add(value: int | None, where: str) -> None:
        if value is not None:
            index.setdefault(value, []).append(where)

    for table, grid in tables:
        for rec in reconcile(table, grid):
            add(rec["data_sum"], f"{table.sheet}: column '{rec['column']}' data sum")
            add(rec["printed_total"], f"{table.sheet}: column '{rec['column']}' printed total")
        add(leaf_sum(table, grid), f"{table.sheet}: sum of leaf (cell-type) columns")
        for where, value in _group_sums(table, grid):
            add(value, where)
    out = []
    for s in stated:
        out.append({"value": s.value, "unit": s.unit, "context": s.context,
                    "matched_in": "; ".join(dict.fromkeys(index.get(s.value, [])))})
    return out


_LABEL = re.compile(
    r"\b((?:Ex|Exc|In|Inh|Ast|Astro|Mic|Micro|Oli|Olig|Oligo|OPC|End|Endo|Peri|VLMC|Cl|Cluster)[_ ]?\d{1,3})"
    r"(?:\s*[:\-]\s*|\s+)[\[|(]?\s*([A-Z0-9][A-Z0-9]*(?:[-/][A-Z0-9]+)+)")
_CODE_LABEL = re.compile(
    r"[\"']([^\"'\n]{0,60}?\b(?:microglia|microglial|astrocytes?|neurons?|interneurons?|oligodendrocytes?|"
    r"OPCs?|endothelial|pericytes?|fibroblasts?|glia)\b[^\"'\n]{0,60}?)[\"']", re.I)


def scan_labels(text: str, source: str) -> list[tuple[str, str, str]]:
    out = []
    for mm in _LABEL.finditer(text or ""):
        key = re.sub(r"[\s_]", "", mm.group(1))
        parts = [p for p in re.split(r"[-/]", mm.group(2).upper()) if p]
        # Layer strings ("L2/3"), Brodmann areas ("BA7-E"), single letters and bare numbers
        # are not marker labels; at least one part must look like a gene symbol.
        if any(p.isdigit() or len(p) == 1 or re.fullmatch(r"(L|BA)\d+[A-Z]?", p) for p in parts):
            continue
        if not any(any(ch.isdigit() for ch in p) or len(p) >= 4 for p in parts):
            continue
        out.append((key, "-".join(parts), source))
    return out


def scan_code_labels(text: str, source: str) -> list[tuple[str, str]]:
    seen: list[tuple[str, str]] = []
    for mm in _CODE_LABEL.finditer(text or ""):
        item = (mm.group(1).strip(), source)
        if item not in seen:
            seen.append(item)
    return seen


def label_conflicts(entries: list[tuple[str, str, str]]) -> list[dict]:
    by_key: dict[str, dict[str, list[str]]] = {}
    by_value: dict[str, set[str]] = {}
    for key, value, source in entries:
        by_key.setdefault(key, {}).setdefault(value, [])
        if source not in by_key[key][value]:
            by_key[key][value].append(source)
        by_value.setdefault(value, set()).add(key)
    out = []
    for key in sorted(by_key):
        values = by_key[key]
        if len(values) < 2:
            continue
        parts = [set(v.split("-")) for v in values]
        nested = all(a <= b or b <= a for i, a in enumerate(parts) for b in parts[i + 1:])
        moved = {v: sorted(by_value[v] - {key}) for v in values if by_value[v] - {key}}
        note = "; ".join(f"{v} also appears as {', '.join(ks)}" for v, ks in moved.items())
        out.append({"key": key, "kind": "variant" if nested and not moved else "conflict",
                    "values": " || ".join(f"{v} [{', '.join(s)}]" for v, s in values.items()), "note": note})
    return out


# --------------------------------------------------------------------------- extraction validation

EXTRACTION_COLUMNS = ("dataset", "study", "cell_type_label", "level", "parent_class", "n_cells", "n_basis",
                      "changes_identified", "source")
BASIS_PREFIXES = ("reported in", "recovered from", "not published")


def _row_value(row: dict, col: str) -> str:
    if col == "dataset":
        return (row.get("dataset") or row.get("gse") or "").strip()
    return (row.get(col) or "").strip()


def validate_extraction(rows: list[dict]) -> list[dict]:
    issues: list[dict] = []
    if not rows:
        return [{"row": 0, "label": "", "message": "extraction table is empty"}]
    present = set(rows[0]) | ({"dataset"} if "gse" in rows[0] else set())
    missing = [c for c in EXTRACTION_COLUMNS if c not in present]
    for c in missing:
        issues.append({"row": 0, "label": "", "message": f"missing column: {c}"})
    seen: dict[tuple, int] = {}
    for i, row in enumerate(rows, start=2):
        label = _row_value(row, "cell_type_label")

        def flag(msg: str) -> None:
            issues.append({"row": i, "label": label, "message": msg})

        for col in ("cell_type_label", "source", "changes_identified"):
            if col not in missing and not _row_value(row, col):
                flag(f"{col} is empty (use 'no change reported' for changes)")
        n = _row_value(row, "n_cells")
        basis = _row_value(row, "n_basis")
        if "n_cells" not in missing:
            numeric = bool(re.fullmatch(r"\d{1,3}(,\d{3})*|\d+", n))
            if not numeric and n != "not reported":
                flag(f"n_cells must be a non-negative integer or 'not reported', got {n!r}")
            if "n_basis" not in missing:
                if not basis.lower().startswith(BASIS_PREFIXES):
                    flag("n_basis must start with 'reported in', 'RECOVERED from' or 'NOT PUBLISHED', "
                         f"got {basis[:40]!r}")
                is_np = basis.lower().startswith("not published")
                if numeric and is_np:
                    flag("n_cells is a number but n_basis says NOT PUBLISHED")
                if n == "not reported" and not is_np:
                    flag("n_cells is 'not reported' but n_basis does not say NOT PUBLISHED")
                if is_np and "checked" not in basis.lower():
                    flag("NOT PUBLISHED must name the sources checked ('NOT PUBLISHED: checked ...')")
        key = (_row_value(row, "dataset"), _row_value(row, "study"), label, _row_value(row, "parent_class"))
        if key in seen:
            flag(f"duplicate of row {seen[key]}")
        else:
            seen[key] = i
    return issues


def _parent_key(text: str) -> str:
    text = re.sub(r"\([^()]*\)", " ", text or "").split(" / ", 1)[0]
    words = text.lower().split()
    if words and words[-1].endswith("s") and len(words[-1]) > 3:
        words[-1] = words[-1][:-1]
    return " ".join(words)


def parent_sums(rows: list[dict]) -> list[dict]:
    """Children's summed counts against their parent's count, where both are published."""
    parents: dict[tuple, tuple[str, int]] = {}
    for row in rows:
        n = _row_value(row, "n_cells").replace(",", "")
        if n.isdigit():
            parents.setdefault((_row_value(row, "dataset"), _row_value(row, "study"),
                                _parent_key(_row_value(row, "cell_type_label"))),
                               (_row_value(row, "cell_type_label"), int(n)))
    groups: dict[tuple, list[int]] = {}
    for row in rows:
        parent = _row_value(row, "parent_class")
        n = _row_value(row, "n_cells").replace(",", "")
        if parent in ("", "-") or not n.isdigit():
            continue
        groups.setdefault((_row_value(row, "dataset"), _row_value(row, "study"), _parent_key(parent)),
                          []).append(int(n))
    out = []
    for key, values in groups.items():
        if key in parents:
            label, pn = parents[key]
            out.append({"dataset": key[0], "study": key[1], "parent_class": label, "parent_n": pn,
                        "children_sum": sum(values), "n_children": len(values),
                        "difference": sum(values) - pn})
    return out


# --------------------------------------------------------------------------- audit


@dataclass
class Source:
    path: str
    kind: str
    size: int
    read: str
    note: str = ""
    sheets: int = 0
    count_tables: int = 0
    stated_counts: int = 0
    labels: int = 0


@dataclass
class Audit:
    sources: list[Source] = field(default_factory=list)
    tables: list[tuple[CountTable, list[list[str]], str]] = field(default_factory=list)
    sheets: list[tuple[str, str, list[list[str]]]] = field(default_factory=list)
    stated: list[tuple[StatedCount, str]] = field(default_factory=list)
    labels: list[tuple[str, str, str]] = field(default_factory=list)
    code_labels: list[tuple[str, str]] = field(default_factory=list)


def _scan_text(audit: Audit, src: Source, text: str, where: str, code: bool = False) -> None:
    counts = find_stated_counts(text)
    audit.stated += [(s, where) for s in counts]
    labels = scan_labels(text, where)
    audit.labels += labels
    src.stated_counts += len(counts)
    src.labels += len(labels)
    if code:
        audit.code_labels += scan_code_labels(text, where)


def _scan_grids(audit: Audit, src: Source, grids: dict[str, list[list[str]]], where: str) -> None:
    for sheet, grid in grids.items():
        name = f"{where}::{sheet}" if len(grids) > 1 or sheet != where else where
        audit.sheets.append((where, sheet, grid))
        src.sheets += 1
        for table in detect_count_tables(grid, name):
            audit.tables.append((table, grid, where))
            src.count_tables += 1
        cells = "\n".join(c for row in grid for c in row if c)
        labels = scan_labels(cells, name)
        audit.labels += labels
        src.labels += len(labels)


def audit_sources(root: Path) -> Audit:
    audit = Audit()
    files = sorted(p for p in root.rglob("*") if p.is_file() and not any(
        part.startswith(".") or part == "__pycache__" for part in p.relative_to(root).parts))
    for path in files:
        rel = str(path.relative_to(root))
        kind = classify(path)
        src = Source(rel, kind, path.stat().st_size, "yes")
        try:
            if kind == "text":
                text = _open_text(path)
                if path.name.lower().removesuffix(".gz").endswith((".html", ".htm")):
                    text = re.sub(r"<[^>]+>", " ", text)
                _scan_text(audit, src, text, rel)
            elif kind == "document" and path.suffix.lower() == ".docx":
                _scan_text(audit, src, read_docx_text(path), rel)
            elif kind == "spreadsheet" and path.suffix.lower() in (".xlsx", ".xlsm"):
                _scan_grids(audit, src, read_xlsx(path), rel)
            elif kind == "spreadsheet" and path.name.lower().removesuffix(".gz").endswith((".csv", ".tsv")):
                _scan_grids(audit, src, {rel: read_delimited(path)}, rel)
            elif kind == "code":
                _scan_text(audit, src, _open_text(path), rel, code=True)
            elif kind == "archive" and path.suffix.lower() == ".zip":
                with zipfile.ZipFile(path) as z:
                    members = [i for i in z.infolist() if not i.is_dir() and i.file_size <= MAX_MEMBER_BYTES
                               and classify(Path(i.filename)) in ("text", "code")]
                    for info in members:
                        text = z.read(info).decode("utf-8", errors="replace")
                        _scan_text(audit, src, text, f"{rel}!{info.filename}",
                                   code=classify(Path(info.filename)) == "code")
                    src.note = f"read {len(members)} text/code members"
            else:
                src.read = "no"
                src.note = {
                    "pdf": "PDF text not read: convert to text/markdown and add it to the input folder",
                    "deposit_object": "not opened: list obs / meta.data columns and label values separately",
                    "archive": "not opened (tar/gz archive): list members and extract supplementary tables",
                    "document": "legacy .doc not read: convert to .docx",
                    "spreadsheet": "legacy .xls not read: convert to .xlsx",
                }.get(kind, "not a recognised source type")
        except (zipfile.BadZipFile, ET.ParseError, KeyError, UnicodeDecodeError, OSError, ValueError) as exc:
            src.read = "error"
            src.note = f"{type(exc).__name__}: {exc}"
        audit.sources.append(src)
    return audit


# --------------------------------------------------------------------------- outputs


def _safe(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", text).strip("_")[:120] or "sheet"


def _write_tsv(path: Path, header: list[str], rows: list[list]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def _md(text) -> str:
    return str(text if text is not None else "").replace("|", "\\|").replace("\n", " ")


def run(input_dir: Path | None, extraction: Path | None, output_dir: Path, command: str) -> int:
    output_dir.mkdir(parents=True, exist_ok=True)
    tables_dir = output_dir / "tables"
    written: list[Path] = []
    audit = audit_sources(input_dir) if input_dir else Audit()

    written.append(_write_tsv(tables_dir / "sources.tsv",
                              ["path", "kind", "bytes", "read", "sheets", "count_tables", "stated_counts",
                               "labels", "note"],
                              [[s.path, s.kind, s.size, s.read, s.sheets, s.count_tables, s.stated_counts,
                                s.labels, s.note] for s in audit.sources]))
    for where, sheet, grid in audit.sheets:
        name = _safe(where) if sheet == where else f"{_safe(where)}__{_safe(sheet)}"
        written.append(_write_tsv(tables_dir / "sheets" / f"{name}.tsv", grid[0] if grid else [], grid[1:]))

    recon_rows, relation_rows, table_rows = [], [], []
    for table, grid, where in audit.tables:
        table_rows.append([where, table.sheet, table.header_row + 1, len(table.data_rows),
                           ";".join(str(t.row + 1) + ":" + t.kind for t in table.total_rows),
                           len(table.columns), leaf_sum(table, grid)])
        for rec in reconcile(table, grid):
            recon_rows.append([where, rec["sheet"], rec["column"], rec["data_sum"], rec["printed_total"],
                               rec["match"], rec["data_rows"], rec["subtotal_rows"]])
        for rel in column_relations(table, grid):
            relation_rows.append([where, rel["sheet"], rel["column"], rel["relation"], ", ".join(rel["columns"]),
                                  rel["difference"], rel["exceptions"]])
    written.append(_write_tsv(tables_dir / "count_tables.tsv",
                              ["file", "sheet", "header_row", "data_rows", "total_rows(row:kind)",
                               "count_columns", "leaf_sum"], table_rows))
    written.append(_write_tsv(tables_dir / "reconciliation.tsv",
                              ["file", "sheet", "column", "data_sum", "printed_total", "match", "data_rows",
                               "subtotal_rows"], recon_rows))
    written.append(_write_tsv(tables_dir / "column_relations.tsv",
                              ["file", "sheet", "column", "relation", "columns", "difference", "exceptions"],
                              relation_rows))

    checks = cross_check([s for s, _ in audit.stated], [(t, g) for t, g, _ in audit.tables])
    stated_rows = [[where, c["value"], c["unit"], c["matched_in"], c["context"]]
                   for (s, where), c in zip(audit.stated, checks)]
    written.append(_write_tsv(tables_dir / "stated_counts.tsv",
                              ["source", "value", "unit", "matched_in", "context"], stated_rows))
    conflicts = label_conflicts(audit.labels)
    written.append(_write_tsv(tables_dir / "label_conflicts.tsv", ["key", "kind", "values", "note"],
                              [[c["key"], c["kind"], c["values"], c["note"]] for c in conflicts]))
    written.append(_write_tsv(tables_dir / "code_labels.tsv", ["string", "source"],
                              [list(x) for x in audit.code_labels]))

    issues: list[dict] = []
    sums: list[dict] = []
    if extraction:
        with extraction.open(newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh, delimiter="\t"))
        issues = validate_extraction(rows)
        sums = parent_sums(rows)
        written.append(_write_tsv(tables_dir / "extraction_validation.tsv", ["row", "label", "message"],
                                  [[i["row"], i["label"], i["message"]] for i in issues]))
        written.append(_write_tsv(tables_dir / "parent_sums.tsv",
                                  ["dataset", "study", "parent_class", "parent_n", "children_sum", "n_children",
                                   "difference"], [list(s.values()) for s in sums]))

    unmatched = [r for r in stated_rows if not r[3]]
    mismatched = [r for r in recon_rows if r[5] is False]
    unread = [s for s in audit.sources if s.read != "yes"]
    report = [generate_report_header(
        "Cell-Type Source Audit", SKILL_NAME, skill_version(__file__),
        input_files=[extraction] if extraction else None,
        extra_metadata={"Sources folder": str(input_dir or "none"), "Sources": str(len(audit.sources)),
                        "Count tables": str(len(audit.tables))})]
    report += ["## Sources", "", "| File | Kind | Read | Sheets | Count tables | Note |", "|---|---|---|---|---|---|"]
    report += [f"| {_md(s.path)} | {s.kind} | {s.read} | {s.sheets} | {s.count_tables} | {_md(s.note)} |"
               for s in audit.sources]
    if unread:
        report += ["", f"**{len(unread)} source(s) were not read.** Convert or inspect them before writing "
                       "'NOT PUBLISHED' for any count."]
    report += ["", "## Count tables and reconciliation", ""]
    if recon_rows:
        report += ["| Sheet | Column | Data sum | Printed total | Match |", "|---|---|---|---|---|"]
        report += [f"| {_md(r[1])} | {_md(r[2])} | {r[3]:,} | "
                   f"{'' if r[4] is None else f'{r[4]:,}'} | {'' if r[5] is None else r[5]} |" for r in recon_rows]
    else:
        report.append("No count tables detected.")
    if relation_rows:
        report += ["", "**Column relations**", ""]
        report += [f"- {_md(r[1])}: `{_md(r[2])}` {r[3].replace('_', ' ')} {_md(r[4])}"
                   + (f" (net remainder {r[5]:,})" if r[5] else "")
                   + (f"; **rows where it is smaller:** {_md(r[6])}" if r[6] else "") for r in relation_rows]
    report += ["", "## Stated counts cross-checked against the tables", "",
               f"{len(stated_rows) - len(unmatched)} of {len(stated_rows)} stated counts equal a table sum.", ""]
    if stated_rows:
        report += ["| Source | Value | Unit | Matched in |", "|---|---|---|---|"]
        report += [f"| {_md(r[0])} | {r[1]:,} | {r[2]} | {_md(r[3]) or '**no match**'} |" for r in stated_rows]
    report += ["", "## Label conflicts between sources", ""]
    if conflicts:
        report += ["| Cluster | Kind | Labels [sources] | Note |", "|---|---|---|---|"]
        report += [f"| {c['key']} | {c['kind']} | {_md(c['values'])} | {_md(c['note'])} |" for c in conflicts]
    else:
        report.append("None found.")
    if audit.code_labels:
        report += ["", "## Cell-type strings in code", ""]
        report += [f"- \"{_md(s)}\" ({_md(src)})" for s, src in audit.code_labels]
    if extraction:
        report += ["", "## Extraction table validation", "", f"Issues: **{len(issues)}**", ""]
        report += [f"- row {i['row']} {_md(i['label'])}: {_md(i['message'])}" for i in issues]
        if sums:
            report += ["", "| Dataset | Parent | Parent n | Children sum | Difference |", "|---|---|---|---|---|"]
            report += [f"| {_md(s['dataset'])} | {_md(s['parent_class'])} | {s['parent_n']:,} | "
                       f"{s['children_sum']:,} | {s['difference']:+,} |" for s in sums]
    report.append(generate_report_footer())
    report_path = output_dir / "report.md"
    report_path.write_text("\n".join(report), encoding="utf-8")
    written.append(report_path)

    summary = {
        "sources": len(audit.sources), "sources_not_read": len(unread), "spreadsheet_sheets": len(audit.sheets),
        "count_tables": len(audit.tables), "total_mismatches": len(mismatched), "stated_counts": len(stated_rows),
        "stated_counts_unmatched": len(unmatched), "label_conflicts": len(conflicts),
        "code_label_strings": len(audit.code_labels), "extraction_issues": len(issues),
    }
    data = {"sources": [vars(s) for s in audit.sources], "reconciliation": recon_rows,
            "column_relations": relation_rows, "stated_counts": stated_rows, "label_conflicts": conflicts,
            "code_labels": audit.code_labels, "extraction_issues": issues, "parent_sums": sums}
    digest = hashlib.sha256()
    for p in sorted(input_dir.rglob("*")) if input_dir else []:
        if p.is_file():
            digest.update(p.read_bytes())
    if extraction:
        digest.update(extraction.read_bytes())
    written.append(write_result_json(output_dir, SKILL_NAME, skill_version(__file__), summary, data,
                                     input_checksum=digest.hexdigest(), status="error" if issues else "ok",
                                     ok=not issues))
    write_commands_sh(output_dir, command)
    write_environment_yml(output_dir, env_name="clawbio-paper-celltype-extractor", pip_deps=[])
    write_checksums(written, output_dir, anchor=output_dir)
    print(f"Audit complete: {summary}")
    return 1 if issues else 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Audit a study's sources for published cell-type evidence.")
    p.add_argument("--input", type=Path, help="Folder of sources: paper text, supplements, deposit files, code")
    p.add_argument("--extraction", type=Path, help="Cell-type extraction TSV to validate")
    p.add_argument("--output", type=Path, required=True, help="Output directory")
    p.add_argument("--demo", action="store_true", help="Run on the bundled synthetic study")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.demo:
        args.input = EXAMPLES / "synthetic_study"
        args.extraction = EXAMPLES / "synthetic_extraction.tsv"
    if not args.input and not args.extraction:
        print("ERROR: give --input and/or --extraction, or --demo", file=sys.stderr)
        return 2
    if args.input and not args.input.is_dir():
        print(f"ERROR: --input must be a folder: {args.input}", file=sys.stderr)
        return 2
    script = "python skills/paper-celltype-extractor/paper_celltype_extractor.py"
    parts = ["--demo"] if args.demo else []
    if not args.demo:
        for flag, val in (("--input", args.input), ("--extraction", args.extraction)):
            if val:
                parts += [flag, str(val)]
    parts += ["--output", str(args.output)]
    command = script + " " + " ".join(shlex.quote(p) for p in parts)
    return run(args.input, args.extraction, args.output, command)


if __name__ == "__main__":
    sys.exit(main())
