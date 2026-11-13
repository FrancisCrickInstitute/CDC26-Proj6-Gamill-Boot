"""Check both renders after every build. Exits non-zero if a check fails.

HTML: every src is a data: URI; no stylesheet, script, font or image is linked; no http(s) reference at all
(apart from XML namespace names); then the file is copied ALONE to an empty temporary folder and opened in a
headless Chromium with every network request blocked: every image must load and the counts of figures and tables
must match report.md.
PDF: page count, outline, every figure and table caption present, page numbers on every page, each figure page
not blank, and nothing printed into the right margin (a cut-off table or figure would be). Pages are rendered to
build/check_pages/ for a look.
"""
from __future__ import annotations

import glob
import json
import re
import shutil
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

import numpy as np
import pypdfium2 as pdfium
from pypdf import PdfReader

from rcommon import REPORT

CHROME = sorted(glob.glob(str(Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-*/"
                                            "chrome-headless-shell-*/chrome-headless-shell")))


class Refs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.bad = []
        self.n_img = 0
        self.n_table = 0
        self.n_figure = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            self.n_img += 1
        if tag == "table":
            self.n_table += 1
        if tag == "figure":
            self.n_figure += 1
        for k in ("src", "srcset", "poster", "data"):
            if k in a and a[k] and not a[k].startswith("data:"):
                self.bad.append(f"<{tag} {k}={a[k][:80]}>")
        if tag == "link" and a.get("href"):
            self.bad.append(f"<link href={a['href'][:80]}>")
        if tag == "script" and a.get("src"):
            self.bad.append(f"<script src={a['src'][:80]}>")


def check_html(md_text: str) -> dict:
    html_path = REPORT / "report.html"
    html = html_path.read_text()
    p = Refs()
    p.feed(html)
    res = {"bytes": html_path.stat().st_size}
    urls = [u for u in re.findall(r"https?://[^\s\"'<>)]+", html) if "www.w3.org" not in u]
    css_urls = [u for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", html) if not u.startswith("data:")]
    imports = re.findall(r"@import", html)
    res["external_refs"] = p.bad + urls + css_urls + imports
    n_fig_md = len(re.findall(r"^!\[", md_text, flags=re.M))
    n_tab_md = len(re.findall(r"^: \*\*Table ", md_text, flags=re.M))
    res.update(n_img=p.n_img, n_figure=p.n_figure, n_table=p.n_table, n_fig_md=n_fig_md, n_tab_md=n_tab_md)
    # open it alone, offline
    from playwright.sync_api import sync_playwright
    tmp = Path(tempfile.mkdtemp(prefix="report_html_alone_", dir="/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode"))
    alone = tmp / "report.html"
    shutil.copy(html_path, alone)
    assert sorted(x.name for x in tmp.iterdir()) == ["report.html"]
    requested = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME[-1])
        ctx = b.new_context(offline=True)
        page = ctx.new_page()

        def route(r):
            u = r.request.url
            if u.startswith("data:") or u == alone.as_uri():
                r.continue_()
            else:
                requested.append(u)
                r.abort()
        page.route("**/*", route)
        page.goto(alone.as_uri(), wait_until="load")
        page.wait_for_timeout(500)
        imgs = page.evaluate("Array.from(document.images).map(i => [i.complete, i.naturalWidth, i.naturalHeight])")
        res["images_loaded"] = sum(1 for c, w, h in imgs if c and w > 0 and h > 0)
        res["images_total"] = len(imgs)
        res["toc_entries"] = page.evaluate("document.querySelectorAll('nav#TOC a').length")
        page.screenshot(path=str(REPORT / "build" / "check_pages" / "html_top.png"), full_page=False)
        b.close()
    res["requests_blocked"] = requested
    res["opened_from"] = str(alone)
    shutil.rmtree(tmp)
    ok = (not res["external_refs"] and not requested and res["images_loaded"] == res["images_total"] == n_fig_md
          and res["n_table"] >= n_tab_md and res["toc_entries"] > 0)
    res["ok"] = bool(ok)
    return res


def check_pdf(md_text: str) -> dict:
    pdf_path = REPORT / "report.pdf"
    r = PdfReader(str(pdf_path))
    n = len(r.pages)
    res = {"pages": n, "bytes": pdf_path.stat().st_size, "outline_entries": len(_flatten(r.outline))}
    texts = [pg.extract_text() or "" for pg in r.pages]
    norm = [re.sub(r"\s+", " ", t) for t in texts]
    captions = re.findall(r"\*\*((?:Figure|Table) [0-9A]+\.[0-9]+)\.\*\*", md_text)
    missing, where = [], {}
    for c in captions:
        hit = [i for i, t in enumerate(norm) if c + "." in t]
        if not hit:
            missing.append(c)
        else:
            where[c] = hit[0]
    res["captions_expected"] = len(captions)
    res["captions_missing"] = missing
    res["pages_without_number"] = [i + 1 for i, t in enumerate(norm) if f"Page {i + 1} of {n}" not in t]
    res["toc_present"] = "Contents" in norm[0]
    # render every page; check figure pages are not blank and nothing reaches into the right margin
    out = REPORT / "build" / "check_pages"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("page-*.png"):
        f.unlink()
    doc = pdfium.PdfDocument(str(pdf_path))
    margin_hits, blank_figs, landscape = [], [], []
    fig_pages = {v for k, v in where.items() if k.startswith("Figure")}
    for i in range(n):
        page = doc[i]
        w, h = page.get_size()
        if w > h:
            landscape.append(i + 1)
        scale = 72 / 72 * 1.4
        img = page.render(scale=scale).to_pil().convert("L")
        a = np.asarray(img)
        px_per_cm = a.shape[1] / (w / 72 * 2.54)
        strip = a[:, int(a.shape[1] - 1.2 * px_per_cm):]           # outer 1.2 cm of the 2 cm right margin
        if (strip < 200).mean() > 0.0005:
            margin_hits.append(i + 1)
        if i in fig_pages and (a < 235).mean() < 0.02:
            blank_figs.append(i + 1)
        img.save(out / f"page-{i + 1:02d}.png")
    res["landscape_pages"] = landscape
    res["pages_with_ink_in_right_margin"] = margin_hits
    res["figure_pages_blank"] = blank_figs
    res["ok"] = bool(not missing and not res["pages_without_number"] and res["toc_present"] and not margin_hits
                     and not blank_figs and res["outline_entries"] > 0)
    return res


def _flatten(o):
    out = []
    for x in o:
        if isinstance(x, list):
            out += _flatten(x)
        else:
            out.append(x)
    return out


def main():
    (REPORT / "build" / "check_pages").mkdir(parents=True, exist_ok=True)
    md = (REPORT / "report.md").read_text()
    res = {"html": check_html(md), "pdf": check_pdf(md)}
    (REPORT / "build" / "checks.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
    if not (res["html"]["ok"] and res["pdf"]["ok"]):
        sys.exit("check_outputs.py: a check failed (see above)")
    print("checks passed")


if __name__ == "__main__":
    main()
