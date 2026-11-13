"""Render report.md to report.html (one self-contained file) and report.pdf (A4, via Typst).

HTML: pandoc --embed-resources inlines every figure (base64 data URIs), the stylesheet and nothing else; the
table of contents is pandoc's. PDF: pandoc writes Typst with the template in assets/ and the filter in filters/
(vector SVG figures, landscape pages for wide tables), and typst-py compiles it. No network is used.
"""
from __future__ import annotations

import subprocess
import sys

import pypandoc
import typst

from rcommon import REPORT, SCRIPTS, test_mode

PANDOC = pypandoc.get_pandoc_path()


def run(args):
    r = subprocess.run([PANDOC, *args], cwd=REPORT, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"pandoc failed:\n{r.stderr}")
    if r.stderr.strip():
        print(r.stderr.strip())


def main():
    if test_mode():
        sys.exit("render.py does not run in test mode")
    md = "report.md"
    run([md, "-f", "markdown+smart", "-t", "html5", "-s", "--embed-resources", "--toc", "--toc-depth=2",
         "--css", str(SCRIPTS / "assets" / "report.css"), "--resource-path", str(REPORT),
         "--metadata", "lang=en-GB", "-o", "report.html"])
    print("wrote report.html")
    (REPORT / "build").mkdir(exist_ok=True)
    run([md, "-f", "markdown+smart", "-t", "typst", "--template", str(SCRIPTS / "assets" / "report.typ"),
         "-L", str(SCRIPTS / "filters" / "typst.lua"), "--wrap=none", "-o", "build/report.typ"])
    typst.compile(str(REPORT / "build" / "report.typ"), output=str(REPORT / "report.pdf"), root=str(REPORT))
    print("wrote report.pdf")


if __name__ == "__main__":
    main()
