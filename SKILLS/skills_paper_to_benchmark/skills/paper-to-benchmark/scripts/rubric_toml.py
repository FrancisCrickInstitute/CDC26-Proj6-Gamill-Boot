#!/usr/bin/env python3
"""Check or normalise a benchmark `rubric.toml`.

Usage:
    rubric_toml.py <rubric.toml ...>          check each file, exit 1 if any has a problem
    rubric_toml.py --fix <rubric.toml ...>    recompute the derived fields, rewrite, then check

The fields are defined in `references/rubric.schema.json`. `branch`, `upstream` and `tags` are
derived from the markers written in the row's cells (`[upstream]`, `[code-only]`, `(branch: ...)`),
so a row is written with its seven text fields and `--fix` adds the rest. `--fix` also writes the
`#:schema` line; when no `rubric.schema.json` is in the rubric's directory or the three above it,
the bundled schema is copied beside the rubric.

Needs Python 3.11 or later (`tomllib`); no third-party packages.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tomllib
from pathlib import Path

SCHEMA = Path(__file__).resolve().parents[1] / "references" / "rubric.schema.json"
TEXT_FIELDS = ["id", "kind", "item", "expected", "tolerance", "weight", "source"]
KINDS = ("Tool", "Param", "Result", "Conclusion")
# `[upstream]`, [code-only], `[paper≠code]`, [needs pathology labels]: lower-case markers, not links.
TAG = re.compile(r"\[([a-z][a-z≠ -]*)\](?!\()")
BRANCH = re.compile(r"\(branch\b")
HEADER = [
    "# Marking rubric, derived from ground_truth.md. `branch`, `upstream` and `tags` are derived",
    "# from the markers in the cells: after an edit, run the paper-to-benchmark skill's",
    "# scripts/rubric_toml.py --fix on this file.",
]


class RubricError(ValueError):
    pass


def derive(row: dict) -> dict:
    """The row with `branch`, `upstream` and `tags` recomputed from its text, in file order."""
    kind = row["kind"] + (" " + row["kind_note"] if row.get("kind_note") else "")
    text = " ".join(str(kind if f == "kind" else row[f]) for f in TEXT_FIELDS)
    tags = list(dict.fromkeys(m.strip() for m in TAG.findall(text)))
    weight = row["weight"]
    if isinstance(weight, float) and weight.is_integer():
        weight = int(weight)
    return {
        **{f: weight if f == "weight" else row[f] for f in TEXT_FIELDS},
        "branch": bool(BRANCH.search(text) or {"branch", "branch-only"} & set(tags)),
        "upstream": "upstream" in tags,
        "tags": tags,
        **({"kind_note": row["kind_note"]} if row.get("kind_note") else {}),
    }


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


def schema_reference(directory: Path) -> str | None:
    """Relative path to the nearest `rubric.schema.json` at or above `directory`, if any."""
    for depth, parent in enumerate([directory, *directory.parents][:4]):
        if (parent / SCHEMA.name).is_file():
            return "../" * depth + SCHEMA.name
    return None


def to_toml(rubric: dict, schema: str, header: list[str] = HEADER) -> str:
    out = [f"#:schema {schema}", *header, ""]
    for key in ("title", "preamble", "notes"):
        out.append(f"{key} = {value(rubric[key])}")
    for row in rubric["rows"]:
        out += ["", "[[rows]]"] + [f"{k} = {value(v)}" for k, v in row.items()]
    return "\n".join(out) + "\n"


def schema_problems(doc, schema: dict, root: dict, where: str = "") -> list[str]:
    """Problems of `doc` against the subset of JSON Schema that `rubric.schema.json` uses."""
    if "$ref" in schema:
        schema = root["$defs"][schema["$ref"].rsplit("/", 1)[1]]
    at = where or "file"
    if "enum" in schema:
        return [] if doc in schema["enum"] else [f"{at}: {doc!r} is not one of {schema['enum']}"]
    types = {"object": dict, "array": list, "string": str, "boolean": bool, "number": (int, float)}
    kind = schema.get("type")
    if kind and (not isinstance(doc, types[kind]) or (kind == "number" and isinstance(doc, bool))):
        return [f"{at}: expected {kind}, found {type(doc).__name__}"]
    problems = []
    if kind == "object":
        properties = schema.get("properties", {})
        problems += [f"{at}: `{k}` is missing" for k in schema.get("required", []) if k not in doc]
        if schema.get("additionalProperties") is False:
            problems += [f"{at}: `{k}` is not a rubric field" for k in doc if k not in properties]
        for key, sub in properties.items():
            if key in doc:
                problems += schema_problems(doc[key], sub, root, f"{where}.{key}".lstrip("."))
    elif kind == "array":
        if len(doc) < schema.get("minItems", 0):
            problems.append(f"{at}: needs at least {schema['minItems']} item(s)")
        if schema.get("uniqueItems") and len(set(map(str, doc))) != len(doc):
            problems.append(f"{at}: items repeat")
        for i, item in enumerate(doc):
            label = f"{where}[{item['id']}]" if isinstance(item, dict) and "id" in item else f"{where}[{i}]"
            problems += schema_problems(item, schema.get("items", {}), root, label)
    elif kind == "string":
        if len(doc) < schema.get("minLength", 0):
            problems.append(f"{at}: is empty")
        if "pattern" in schema and not re.search(schema["pattern"], doc):
            problems.append(f"{at}: {doc!r} does not match {schema['pattern']}")
    elif kind == "number" and "exclusiveMinimum" in schema and not doc > schema["exclusiveMinimum"]:
        problems.append(f"{at}: must be greater than {schema['exclusiveMinimum']}")
    return problems


def problems(doc: dict) -> list[str]:
    schema = json.loads(SCHEMA.read_text())
    found = schema_problems(doc, schema, schema)
    if found:
        return found
    ids = [r["id"] for r in doc["rows"]]
    found += [f"rows[{i}]: id is used more than once" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for row in doc["rows"]:
        derived = derive(row)
        found += [
            f"rows[{row['id']}].{field}: is {row[field]!r}, the cells give {derived[field]!r} (run --fix)"
            for field in ("branch", "upstream", "tags")
            if row[field] != derived[field]
        ]
    return found


def fix(path: Path) -> None:
    doc = tomllib.loads(path.read_text())
    for key in ("title", "preamble", "notes", "rows"):
        if key not in doc:
            raise RubricError(f"`{key}` is missing")
    for row in doc["rows"]:
        missing = [f for f in TEXT_FIELDS if f not in row]
        if missing:
            raise RubricError(f"row {row.get('id', '?')}: missing {', '.join(missing)}")
    doc["rows"] = [derive(row) for row in doc["rows"]]
    reference = schema_reference(path.parent)
    if reference is None:
        shutil.copyfile(SCHEMA, path.parent / SCHEMA.name)
        reference = SCHEMA.name
    old = path.read_text().splitlines()
    comments = [line for line in old[1:4] if line.startswith("#")] if old and old[0].startswith("#:schema") else []
    text = to_toml(doc, reference, comments or HEADER)
    if tomllib.loads(text) != doc:
        raise RubricError("the TOML written does not read back to the same rubric")
    path.write_text(text)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--fix", action="store_true", help="recompute derived fields and rewrite")
    args = parser.parse_args(argv)

    bad = 0
    for path in args.paths:
        try:
            if args.fix:
                fix(path)
            found = problems(tomllib.loads(path.read_text()))
        except (RubricError, tomllib.TOMLDecodeError, OSError) as error:
            found = [str(error)]
        for problem in found:
            print(f"{path}: {problem}", file=sys.stderr)
        bad += bool(found)
    print(f"{len(args.paths) - bad} of {len(args.paths)} rubrics valid")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
