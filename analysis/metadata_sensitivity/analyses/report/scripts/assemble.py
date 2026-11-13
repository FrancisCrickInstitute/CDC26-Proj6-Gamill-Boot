"""Fill src/report_template.md with the generated values, figures and tables, and write report.md.

Fails, and writes nothing, if a placeholder cannot be filled: no number reaches the report except through a
script. Run after every section script, appendix.py and provenance.py.
"""
from __future__ import annotations

import json
import re
import sys

from rcommon import NUMBERS, REPORT, build_root, included, num, test_mode

TEMPLATE = REPORT / "src" / "report_template.md"
OUT = REPORT / "report.md"
PAT = re.compile(r"\{\{\s*([a-z]+):([^}]+?)\s*\}\}")


def main():
    if test_mode():
        sys.exit("assemble.py does not run in test mode: synthetic tables never reach report.md")
    values = {}
    for f in sorted((build_root() / "values").glob("*.json")):
        sec = f.stem
        for k, v in json.loads(f.read_text()).items():
            values[f"{sec}.{k}"] = v
    text = TEMPLATE.read_text()
    # {{if:KEY}} ... {{endif:KEY}}: kept only when analysis KEY's section was built (not a placeholder)
    status = build_root() / "status"
    for m in list(re.finditer(r"\{\{if:(\w+)\}\}(.*?)\{\{endif:\1\}\}", text, flags=re.S)):
        key = m.group(1)
        keep = included(key) and not (status / f"{key}.pending").exists()
        text = text.replace(m.group(0), m.group(2) if keep else "")
    for m in list(re.finditer(r"\{\{ifnot:(\w+)\}\}(.*?)\{\{endifnot:\1\}\}", text, flags=re.S)):
        key = m.group(1)
        built = included(key) and not (status / f"{key}.pending").exists()
        text = text.replace(m.group(0), "" if built else m.group(2))
    errors = []
    used_frags = set()

    def fill(m, depth=0):
        kind, key = m.group(1), m.group(2).strip()
        if kind == "v":
            if key not in values:
                errors.append(f"value {key}")
                return m.group(0)
            return values[key]
        if kind in ("fig", "tab"):
            if (kind, key) not in NUMBERS:
                errors.append(f"{kind} {key} not in NUMBERING")
                return m.group(0)
            return num(kind, key)
        if kind == "insert":
            sub, ident = key.split(":", 1)
            path = build_root() / "fragments" / f"{sub}__{ident}.md"
            if not path.exists():
                errors.append(f"fragment {sub}:{ident}")
                return m.group(0)
            used_frags.add(path.name)
            body = path.read_text()
            return PAT.sub(fill, body)
        errors.append(f"unknown placeholder {m.group(0)}")
        return m.group(0)

    out = PAT.sub(fill, text)
    left = re.findall(r"\{\{[^}]*\}\}", out)
    if errors or left:
        sys.exit("assemble.py: unresolved placeholders:\n  " + "\n  ".join(errors + left))
    produced = {p.name for p in (build_root() / "fragments").glob("*.md")}
    unused = sorted(n for n in produced - used_frags if n.startswith(("fig__", "tab__")))
    if unused:
        print("assemble.py: generated but not placed in the report: " + ", ".join(unused))
    OUT.write_text(out)
    print(f"wrote {OUT.relative_to(REPORT.parent.parent)} ({len(out.splitlines())} lines)")


if __name__ == "__main__":
    main()
