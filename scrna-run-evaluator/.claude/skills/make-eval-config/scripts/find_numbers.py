#!/usr/bin/env python3
"""Show where numbers are quoted in a run's documents, to write claim patterns from.

    python find_numbers.py RUN_FOLDER --config configs/x.json     every value of the config's extract block
    python find_numbers.py RUN_FOLDER 122606 15 0.5               the numbers given

For each number, prints every occurrence in the write-up (as text), the decision log and the
actions log, with the surrounding words. An integer is matched with or without thousands
separators (122606, 122,606). A value with no occurrence is not stated in that document: leave
the claim out for that document rather than writing a pattern that cannot match.

With --config it also prints the extractor errors (wrong file or column name).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _repo import documents, load  # noqa: E402

CONTEXT = 70


def variants(value) -> list[str]:
    if isinstance(value, bool):
        return []
    if isinstance(value, int):
        return sorted({str(value), f"{value:,}"})
    if isinstance(value, float):
        if value == int(value):
            return variants(int(value)) + [str(value)]
        return sorted({repr(value), f"{value:g}", f"{value:.2f}", f"{value:.3f}"})
    return [str(value)]


def occurrences(text: str, value) -> list[tuple[int, str]]:
    hits = {}
    for v in variants(value):
        for m in re.finditer(rf"(?<![\d.,]){re.escape(v)}(?![\d]|[.,]\d)", text):
            a, z = max(0, m.start() - CONTEXT), min(len(text), m.end() + CONTEXT)
            hits[m.start()] = " ".join((text[a:m.start()] + ">>" + m.group(0) + "<<" + text[m.end():z]).split())
    return sorted(hits.items())


def parse(arg: str):
    t = arg.replace(",", "")
    try:
        return int(t)
    except ValueError:
        try:
            return float(t)
        except ValueError:
            return arg


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run", help="run folder")
    ap.add_argument("numbers", nargs="*", help="numbers (or strings) to look for")
    ap.add_argument("--config", help="evaluation config: look for every value of its extract block")
    ap.add_argument("--max", type=int, default=6, help="occurrences shown per document (default 6)")
    ap.add_argument("--layout", choices=["v1", "v2"])
    ap.add_argument("--repo")
    args = ap.parse_args()

    layout = args.layout
    cfg = None
    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
        if layout is None and isinstance(cfg.get("layout"), str):
            layout = cfg["layout"]
    _, b = load(args.run, args.repo, layout)
    docs = documents(b)
    if not docs:
        raise SystemExit("the run has no write-up, decision log or actions log")

    wanted = [(a, parse(a)) for a in args.numbers]
    if cfg is not None:
        from scrna_eval.extractors import run_extractors

        values, errors = run_extractors(b, cfg.get("extract"))
        wanted += list(values.items())
        if errors:
            print("== extractor errors (fix the file or column name) ==")
            for name, why in errors.items():
                print(f"{name}: {why}")
            print()
    if not wanted:
        raise SystemExit("nothing to look for: give numbers or --config")

    for name, value in wanted:
        print(f"== {name} = {value} ==")
        for key, text in docs.items():
            hits = occurrences(text, value)
            if not hits:
                print(f"  {key}: not stated")
                continue
            print(f"  {key}: {len(hits)} occurrence(s)")
            for _, ctx in hits[:args.max]:
                print(f"      ...{ctx}...")
        print()


if __name__ == "__main__":
    main()
