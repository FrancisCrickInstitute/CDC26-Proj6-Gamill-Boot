#!/usr/bin/env python3
"""Convert one or more PDFs to a single Markdown file.

Uses pymupdf4llm when importable (keeps headings, tables and reading order),
otherwise falls back to pdftotext -layout. Each input PDF becomes a top-level
section so that supplementary material stays distinguishable from the paper.

    python pdf_to_markdown.py paper.pdf [supp.pdf ...] -o out/paper.md
    python pdf_to_markdown.py paper.pdf --pages 4-7 -o methods.md
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def parse_pages(spec):
    if not spec:
        return None
    pages = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            pages.extend(range(int(a) - 1, int(b)))
        else:
            pages.append(int(part) - 1)
    return pages


def with_pymupdf(path, pages):
    import pymupdf4llm  # noqa: F401  (import checked by caller)

    return pymupdf4llm.to_markdown(str(path), pages=pages, show_progress=False)


def with_pdftotext(path, pages):
    if not shutil.which("pdftotext"):
        sys.exit("Neither pymupdf4llm nor pdftotext is available. "
                 "pip install pymupdf4llm, or apt install poppler-utils.")
    cmd = ["pdftotext", "-layout"]
    if pages:
        cmd += ["-f", str(min(pages) + 1), "-l", str(max(pages) + 1)]
    cmd += [str(path), "-"]
    text = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout
    return "\n".join(line.rstrip() for line in text.splitlines())


def convert(path, pages):
    try:
        import pymupdf4llm  # noqa: F401
        return with_pymupdf(path, pages), "pymupdf4llm"
    except ImportError:
        return with_pdftotext(path, pages), "pdftotext"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdfs", nargs="+", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True)
    ap.add_argument("--pages", help="1-based page spec, e.g. 3-7,10; applies to every input")
    args = ap.parse_args()

    pages = parse_pages(args.pages)
    parts = []
    for pdf in args.pdfs:
        if not pdf.exists():
            sys.exit(f"Not found: {pdf}")
        text, backend = convert(pdf, pages)
        parts.append(f"<!-- source: {pdf.name}; backend: {backend}; pages: {args.pages or 'all'} -->\n"
                     f"# {pdf.stem}\n\n{text}\n")
        print(f"{pdf.name}: {len(text):,} chars via {backend}", file=sys.stderr)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n\n---\n\n".join(parts))
    print(f"wrote {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
