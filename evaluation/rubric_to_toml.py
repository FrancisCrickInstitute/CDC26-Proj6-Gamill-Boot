"""Convert benchmark rubrics from `rubric.md` to `rubric.toml` in the same directory.

Usage:
    rubric_to_toml.py [rubric.md ...] [--check]

With no paths, every `papers/results/*/*/rubric.md` is converted. `--check` writes nothing and
exits 1 if any `rubric.toml` is missing or differs from what its `rubric.md` produces.

`rubric.md` stays the file people edit; `rubric.toml` is generated from it. The fields are defined
in `papers/results/rubric.schema.json`. Cell text is copied verbatim, inline markers included, and
the markers are also given as fields (`branch`, `upstream`, `tags`).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RESULTS = REPO / "papers" / "results"
SCHEMA = RESULTS / "rubric.schema.json"
COLUMNS = ["id", "kind", "item", "expected", "tolerance", "weight", "source"]
KINDS = ("Tool", "Param", "Result", "Conclusion")
ROW = re.compile(r"^\|\s*[A-Z]+\d+\s*\|")
# A separator pipe has whitespace (or the line end) on both sides; `|log2FC|` and `(1|donor)` do not.
SEPARATOR = re.compile(r"(?<=\s)(?<!\\)\|(?=\s|$)")
# `[upstream]`, [code-only], `[paper≠code]`, [needs pathology labels]: lower-case markers, not links.
TAG = re.compile(r"\[([a-z][a-z≠ -]*)\](?!\()")
BRANCH = re.compile(r"\(branch\b")


class RubricError(ValueError):
    pass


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
    text = " ".join(cells)
    tags = list(dict.fromkeys(m.strip() for m in TAG.findall(text)))
    try:
        weight = float(row["weight"])
    except ValueError as error:
        raise RubricError(f"{row['id']}: weight {row['weight']!r} is not a number") from error
    return {
        "id": row["id"],
        "kind": kind_word,
        "item": row["item"],
        "expected": row["expected"],
        "tolerance": row["tolerance"],
        "weight": int(weight) if weight.is_integer() else weight,
        "source": row["source"],
        "branch": bool(BRANCH.search(text) or {"branch", "branch-only"} & set(tags)),
        "upstream": "upstream" in tags,
        "tags": tags,
        **({"kind_note": kind_rest.strip()} if kind_rest.strip() else {}),
    }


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


def string(value: str) -> str:
    # JSON string escapes are a subset of TOML basic-string escapes.
    return json.dumps(value, ensure_ascii=False)


def value(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        return string(v)
    if isinstance(v, list):
        if not v:
            return "[]"
        if all(len(x) < 40 for x in v):
            return "[" + ", ".join(string(x) for x in v) + "]"
        return "[\n" + "".join(f"  {string(x)},\n" for x in v) + "]"
    raise TypeError(type(v))


def to_toml(rubric: dict, md_path: Path) -> str:
    if md_path.parent.is_relative_to(RESULTS):
        schema = Path("../" * len(md_path.parent.relative_to(RESULTS).parts)) / SCHEMA.name
    else:
        schema = SCHEMA
    out = [
        f"#:schema {schema.as_posix()}",
        "# Generated from rubric.md by evaluation/rubric_to_toml.py. Edit rubric.md and re-run;",
        "# changes made here are overwritten.",
        "",
    ]
    for key in ("title", "preamble", "notes"):
        out.append(f"{key} = {value(rubric[key])}")
    for row in rubric["rows"]:
        out += ["", "[[rows]]"] + [f"{k} = {value(v)}" for k, v in row.items()]
    return "\n".join(out) + "\n"


def convert(md_path: Path) -> str:
    rubric = parse_markdown(md_path.read_text())
    text = to_toml(rubric, md_path)
    if tomllib.loads(text) != rubric:
        raise RubricError("the TOML written does not read back to the parsed rubric")
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="*", type=Path)
    parser.add_argument("--check", action="store_true", help="report stale files, write nothing")
    args = parser.parse_args(argv)
    paths = [p.resolve() for p in args.paths] or sorted(RESULTS.glob("*/*/rubric.md"))

    failed = stale = 0
    for md_path in paths:
        label = md_path.relative_to(REPO) if md_path.is_relative_to(REPO) else md_path
        try:
            text = convert(md_path)
        except RubricError as error:
            print(f"{label}: {error}", file=sys.stderr)
            failed += 1
            continue
        toml_path = md_path.with_suffix(".toml")
        if args.check:
            if not toml_path.exists() or toml_path.read_text() != text:
                print(f"{label}: rubric.toml is missing or out of date", file=sys.stderr)
                stale += 1
        else:
            toml_path.write_text(text)
    done = len(paths) - failed
    print(f"{done} of {len(paths)} rubrics {'checked' if args.check else 'converted'}"
          + (f", {stale} out of date" if stale else ""))
    return 1 if failed or stale else 0


if __name__ == "__main__":
    sys.exit(main())
