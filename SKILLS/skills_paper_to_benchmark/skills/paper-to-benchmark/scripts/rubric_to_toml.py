#!/usr/bin/env python3
"""Convert a benchmark written before `rubric.toml` from `rubric.md` to `rubric.toml`.

Usage:
    rubric_to_toml.py <rubric.md ...> [--check]

The TOML is written beside each `rubric.md`. `--check` writes nothing and exits 1 if any
`rubric.toml` is missing or differs from what its `rubric.md` produces.

New benchmarks are written as `rubric.toml` directly and checked with `rubric_toml.py`; this
script is for a benchmark that still has a Markdown rubric table. Cell text is copied verbatim,
inline markers included, and the markers are also given as fields (`branch`, `upstream`, `tags`).
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import tomllib
from pathlib import Path

from rubric_toml import KINDS, SCHEMA, RubricError, derive, problems, schema_reference, to_toml

COLUMNS = ["id", "kind", "item", "expected", "tolerance", "weight", "source"]
ROW = re.compile(r"^\|\s*[A-Z]+\d+\s*\|")
# A separator pipe has whitespace (or the line end) on both sides; `|log2FC|` and `(1|donor)` do not.
SEPARATOR = re.compile(r"(?<=\s)(?<!\\)\|(?=\s|$)")
HEADER = [
    "# Generated from rubric.md by evaluation/rubric_to_toml.py. Edit rubric.md and re-run;",
    "# changes made here are overwritten.",
]


def split_row(line: str) -> list[str]:
    body = line.strip()
    if not (body.startswith("|") and body.endswith("|")):
        raise RubricError(f"row does not start and end with |: {line[:80]}")
    cells = [c.strip().replace("\\|", "|") for c in SEPARATOR.split(" " + body[1:-1] + " ")]
    if len(cells) != len(COLUMNS):
        raise RubricError(f"row has {len(cells)} cells, expected {len(COLUMNS)}: {line[:80]}")
    return cells


def convert_row(cells: list[str]) -> dict:
    row = dict(zip(COLUMNS, cells))
    kind_word, _, kind_rest = row["kind"].partition(" ")
    if kind_word not in KINDS:
        raise RubricError(f"{row['id']}: kind {row['kind']!r} is not one of {', '.join(KINDS)}")
    try:
        weight = float(row["weight"])
    except ValueError as error:
        raise RubricError(f"{row['id']}: weight {row['weight']!r} is not a number") from error
    return derive({**row, "kind": kind_word, "weight": weight, "kind_note": kind_rest.strip()})


def parse_markdown(text: str) -> dict:
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# Rubric:"):
        raise RubricError("first line is not '# Rubric: <title>'")
    table = [i for i, line in enumerate(lines) if line.startswith("|")]
    if not table:
        raise RubricError("no table found")
    first, last = table[0], table[-1]
    if table != list(range(first, last + 1)):
        raise RubricError("the table is interrupted by non-table lines")
    header = [c.strip() for c in lines[first].strip().strip("|").split("|")]
    if [h.lower() for h in header] != COLUMNS:
        raise RubricError(f"table header is {header}, expected {COLUMNS}")

    rows = []
    for line in lines[first + 2 : last + 1]:
        if not ROW.match(line):
            raise RubricError(f"table line is not a rubric row: {line[:80]}")
        rows.append(convert_row(split_row(line)))
    ids = [r["id"] for r in rows]
    if len(set(ids)) != len(ids):
        raise RubricError(f"duplicate row ids: {sorted({i for i in ids if ids.count(i) > 1})}")

    return {
        "title": lines[0].removeprefix("# Rubric:").strip(),
        "preamble": paragraphs(lines[1:first]),
        "notes": notes(lines[last + 1 :]),
        "rows": rows,
    }


def paragraphs(lines: list[str]) -> list[str]:
    out, current = [], []
    for line in lines + [""]:
        if line.strip():
            current.append(line.strip())
        elif current:
            out.append(" ".join(current))
            current = []
    return out


def notes(lines: list[str]) -> list[str]:
    out: list[str] = []
    for line in lines:
        if not line.strip() or (not out and line.strip() == "Notes:"):
            continue
        if line.startswith("- "):
            out.append(line[2:].rstrip())
        elif out:
            # A continuation or sub-bullet keeps its own line and indentation.
            out[-1] += "\n" + line.rstrip()
        else:
            raise RubricError(f"text after the table that is not a note: {line[:80]}")
    return out


def convert(md_path: Path) -> str:
    rubric = parse_markdown(md_path.read_text())
    text = to_toml(rubric, schema_reference(md_path.parent) or SCHEMA.name, HEADER)
    if tomllib.loads(text) != rubric:
        raise RubricError("the TOML written does not read back to the parsed rubric")
    found = problems(rubric)
    if found:
        raise RubricError("; ".join(found))
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--check", action="store_true", help="report stale files, write nothing")
    args = parser.parse_args(argv)

    failed = stale = 0
    for md_path in args.paths:
        try:
            text = convert(md_path)
        except (RubricError, OSError) as error:
            print(f"{md_path}: {error}", file=sys.stderr)
            failed += 1
            continue
        toml_path = md_path.with_suffix(".toml")
        if args.check:
            if not toml_path.exists() or toml_path.read_text() != text:
                print(f"{md_path}: rubric.toml is missing or out of date", file=sys.stderr)
                stale += 1
        else:
            if schema_reference(md_path.parent) is None:
                shutil.copyfile(SCHEMA, md_path.parent / SCHEMA.name)
            toml_path.write_text(text)
    done = len(args.paths) - failed
    print(f"{done} of {len(args.paths)} rubrics {'checked' if args.check else 'converted'}"
          + (f", {stale} out of date" if stale else ""))
    return 1 if failed or stale else 0


if __name__ == "__main__":
    sys.exit(main())
