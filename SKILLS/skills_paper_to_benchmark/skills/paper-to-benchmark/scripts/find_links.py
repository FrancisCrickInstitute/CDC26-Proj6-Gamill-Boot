#!/usr/bin/env python3
"""List code and data links in a paper's Markdown, with the heading each sits under.

Finds URLs for GitHub, GitLab, Bitbucket, Zenodo, figshare, Dryad, OSF, and
accessions for GEO, SRA, ArrayExpress, ENA, EGA, PRIDE, BioProject and
BioSample. Output is grouped by kind so that the "Code availability" and
"Data availability" entries stand out, but every match is printed because
some papers only link code from a figure legend or a reference.

    python find_links.py paper.md [--json]
"""
import argparse
import json
import re
import sys
from pathlib import Path

PATTERNS = {
    "code": re.compile(r"https?://(?:www\.)?(?:github|gitlab|bitbucket)\.(?:com|org)/[\w.\-]+/[\w.\-]+(?:/[^\s)\]>\"']*)?", re.I),
    "archive": re.compile(r"https?://(?:doi\.org/10\.5281/zenodo\.\d+|zenodo\.org/records?/\d+|(?:doi\.org/)?10\.6084/m9\.figshare\.\d+|figshare\.com/\S+|datadryad\.org/\S+|osf\.io/\w+)", re.I),
    "geo": re.compile(r"\bGS[EM]\d{4,}\b"),
    "sra": re.compile(r"\b(?:SRP|SRR|SRX|SRS|PRJNA|PRJEB|PRJDB|SAMN|SAMEA)\d{4,}\b"),
    "arrayexpress": re.compile(r"\bE-(?:MTAB|GEOD|MEXP)-\d+\b"),
    "ena_ega": re.compile(r"\b(?:ERP|ERR|ERX|ERS|EGA[SD])\d{5,}\b"),
    "pride": re.compile(r"\bPXD\d{6}\b"),
    "other_url": re.compile(r"https?://[^\s)\]>\"']+", re.I),
}
AVAILABILITY = re.compile(r"(code|data|software|resource).{0,30}availab|key resources", re.I)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("markdown", type=Path)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    heading = "(before first heading)"
    seen = set()
    hits = []
    for lineno, line in enumerate(args.markdown.read_text(errors="replace").splitlines(), 1):
        if line.startswith("#"):
            heading = line.lstrip("# ").strip()
            continue
        for kind, pat in PATTERNS.items():
            for m in pat.finditer(line):
                val = m.group(0).rstrip(".,;")
                if kind == "other_url" and any(p.search(val) for k, p in PATTERNS.items() if k not in ("other_url",)):
                    continue
                key = (kind, val)
                if key in seen:
                    continue
                seen.add(key)
                hits.append({"kind": kind, "value": val, "heading": heading, "line": lineno,
                             "in_availability_section": bool(AVAILABILITY.search(heading))})

    if args.json:
        json.dump(hits, sys.stdout, indent=1)
        return
    if not hits:
        print("No links or accessions found.")
        return
    order = ["code", "archive", "geo", "sra", "arrayexpress", "ena_ega", "pride", "other_url"]
    for kind in order:
        rows = [h for h in hits if h["kind"] == kind]
        if not rows:
            continue
        print(f"\n== {kind} ==")
        for h in rows:
            flag = " *" if h["in_availability_section"] else ""
            print(f"  L{h['line']:>5}  {h['value']}\n         under: {h['heading']}{flag}")
    print("\n* = under an availability / key-resources heading")


if __name__ == "__main__":
    main()
