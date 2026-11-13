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
        rgb = page.render(scale=scale).to_pil().convert("RGB")
        img = rgb.convert("L")
        a = np.asarray(img)
        px_per_cm = a.shape[1] / (w / 72 * 2.54)
        strip = a[:, int(a.shape[1] - 1.2 * px_per_cm):]           # outer 1.2 cm of the 2 cm right margin
        if (strip < 200).mean() > 0.0005:
            margin_hits.append(i + 1)
        if i in fig_pages and (a < 235).mean() < 0.02:
            blank_figs.append(i + 1)
        rgb.save(out / f"page-{i + 1:02d}.png")
    res["landscape_pages"] = landscape
    res["pages_with_ink_in_right_margin"] = margin_hits
    res["figure_pages_blank"] = blank_figs
    res["ok"] = bool(not missing and not res["pages_without_number"] and res["toc_present"] and not margin_hits
                     and not blank_figs and res["outline_entries"] > 0)
    return res


def check_plotdata() -> dict:
    """Compare the values each figure plotted (recorded by the section scripts, with the axis label shown at each
    point's row) with the analyses' source tables, read here independently."""
    from rcommon import ANALYSES, read_tsv
    res = {"compared": 0, "mismatches": []}
    pd_dir = REPORT / "build" / "plotdata"
    p5 = pd_dir / "s5.tsv"
    if p5.exists():
        from s5_composition import CLS_SHORT, LOG2, team_of
        from rcommon import tables_of
        t = tables_of("B3")
        cf = read_tsv(t / "corr_full.tsv")
        cf = cf[cf["model"] == "clr"]
        cm = read_tsv(t / "corr_meta.tsv")
        cv = read_tsv(t / "corr_verdicts.tsv")
        d = read_tsv(p5)
        for r in d.itertuples():
            if r.figure == "comp-full":
                src = (cf if r.flag == "fixed" else cm)
                src = src[(src["pool"] == r.pool) & (src["source"].map(team_of) == r.team) & (src["cls"] == r.cls)]
                want = (src["estimate"] if r.flag == "fixed" else src["re_estimate"]).iloc[0] * LOG2 if len(src) else None
            elif r.figure.startswith("comp-int"):
                src = cv[(cv["pool"] == r.pool) & (cv["team"] == r.team) & (cv["flag"] == r.flag) & (cv["cls"] == r.cls)]
                want = src["estimate"].iloc[0] if len(src) else None
            else:
                continue
            res["compared"] += 1
            if len(src) != 1 or abs(float(want) - float(r.value)) > 1e-9:
                res["mismatches"].append(f"{r.figure} {r.pool} {r.team} {r.cls} {r.flag}: plotted {r.value}, "
                                         f"table {want} ({len(src)} source rows)")
            if r.axis_label != CLS_SHORT[r.cls]:
                res["mismatches"].append(f"{r.figure} {r.pool} {r.team} {r.cls}: plotted on the row labelled "
                                         f"'{r.axis_label}'")
    p7 = pd_dir / "s7.tsv"
    if p7.exists():
        from rcommon import tables_of
        t = tables_of("B5")
        f = read_tsv(t / "claims_full_data.tsv").set_index("claim_id")
        if "verdict_full" not in f.columns:
            f["verdict_full"] = f["verdict_registry"]
        h = read_tsv(t / "claims_by_half.tsv")
        norm = {"reproduced": "reproduced", "direction_only": "direction only", "not_reproduced": "not reproduced",
                "contradicted": "contradicted", "untestable": "untestable"}
        d = read_tsv(p7, dtype={"half": str})
        for r in d.itertuples():
            res["compared"] += 1
            gene = str(f.loc[r.claim_id, "gene"])
            if f" {gene} " not in f" {r.row_label} ".replace("·", " "):
                res["mismatches"].append(f"claims-grid {r.claim_id}: row label '{r.row_label}' lacks gene {gene}")
            if r.flag == "full":
                want = norm[f.loc[r.claim_id, "verdict_full"]]
            else:
                x = h[(h["claim_id"] == r.claim_id) & (h["flag"] == r.flag) & (h["half"] == r.half)]
                want = norm.get(x["verdict"].iloc[0], "") if len(x) == 1 else f"{len(x)} rows"
            if want != r.plotted_verdict:
                res["mismatches"].append(f"claims-grid {r.claim_id} {r.flag} {r.half}: plotted {r.plotted_verdict}, "
                                         f"table {want}")
    p6 = pd_dir / "s6.tsv"
    if p6.exists():
        from rcommon import tables_of
        check_s6(p6, tables_of("B2"), res)
    res["ok"] = not res["mismatches"] and res["compared"] > 0
    return res


def check_s6(p6: Path, tdir: Path, res: dict):
    """Section 6 (B2): plotted values against B2's verdicts_<pool>.tsv (r_A, r_B, int_nsig, int_pi1_ref) and
    full_de_<pool>.tsv (n_sig); row and column labels against the class and flag they belong to."""
    import math
    from rcommon import read_tsv
    from s6_de import flag_label, short
    d = read_tsv(p6, dtype={"level": str, "flag": str})
    v, f = {}, {}
    for pool in ("exc", "all"):
        if (tdir / f"verdicts_{pool}.tsv").exists():
            x = read_tsv(tdir / f"verdicts_{pool}.tsv")
            x["fid"] = [f"study:{str(c).replace('leave out ', '').strip()}" if fl == "study" else fl
                        for fl, c in zip(x["flag"], x["contrast"])]
            v[pool] = x
        if (tdir / f"full_de_{pool}.tsv").exists():
            f[pool] = read_tsv(tdir / f"full_de_{pool}.tsv")

    def same(a, b):
        try:
            a, b = float(a), float(b)
        except (TypeError, ValueError):
            return str(a) == str(b)
        return (math.isnan(a) and math.isnan(b)) or abs(a - b) <= 1e-9 * max(1, abs(b))

    for r in d.itertuples():
        cls = d.loc[r.Index, "class"]
        tag = f"{r.figure} {r.pool} {cls} {r.flag}"
        if r.figure == "de-full":
            src = f[r.pool][f[r.pool]["class"] == cls]
            want = src["n_sig"].iloc[0] if len(src) == 1 else f"{len(src)} rows"
            if r.axis_label != short(cls):
                res["mismatches"].append(f"{tag}: plotted on the row labelled '{r.axis_label}'")
        else:
            src = v[r.pool][(v[r.pool]["class"] == cls) & (v[r.pool]["fid"] == r.flag)]
            if len(src) != 1:
                res["mismatches"].append(f"{tag}: {len(src)} source rows")
                continue
            s = src.iloc[0]
            if r.figure == "de-verdicts":
                want = str(s["verdict"])
                ok_label = r.axis_label == flag_label(r.flag) and r.x_label == short(cls)
                if not ok_label:
                    res["mismatches"].append(f"{tag}: labels '{r.axis_label}' / '{r.x_label}'")
                res["compared"] += 1
                from rstyle import VERDICT_SYNONYMS
                if not str(r.value).startswith(VERDICT_SYNONYMS.get(want, want)):
                    res["mismatches"].append(f"{tag}: plotted {r.value}, table {want}")
                continue
            if r.figure == "de-replication":
                if r.x_label and r.x_label != short(cls):
                    res["mismatches"].append(f"{tag}: panel labelled '{r.x_label}'")
                lev = str(r.level)
                contrast = str(s["contrast"])
                levels = [x.strip() for x in contrast.split(" vs ")] if " vs " in contrast else []
                if levels and lev == levels[0]:
                    want = s["r_A"]
                elif len(levels) > 1 and lev == levels[1]:
                    want = s["r_B"]
                else:  # a study left out: the one half that is fitted
                    want = s["r_A"] if same(r.value, s["r_A"]) else s["r_B"]
            elif r.figure == "de-interaction":
                want = s[r.quantity]
            else:
                continue
        res["compared"] += 1
        if not same(r.value, want):
            res["mismatches"].append(f"{tag} {r.quantity}: plotted {r.value}, table {want}")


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
    res = {"plotted_values": check_plotdata(), "html": check_html(md), "pdf": check_pdf(md)}
    (REPORT / "build" / "checks.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
    if not (res["html"]["ok"] and res["pdf"]["ok"] and res["plotted_values"]["ok"]):
        sys.exit("check_outputs.py: a check failed (see above)")
    print("checks passed")


if __name__ == "__main__":
    main()
