"""Build report.html: ONE self-contained file (figures embedded as base64 PNG, tables inline, CSS inlined).
Narrative comes from report/report_sections.json: {"header": html, "sections": [{"id","title","html","figures":[[path,caption]],"tables":[[path,caption,max_rows]]}]}
Usage: python 07_build_report.py -> report/report.html, copied to the output root as report.html
"""
import base64, html, json, shutil
from pathlib import Path
import pandas as pd

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
spec = json.loads((OUT / "report/report_sections.json").read_text())
css = (OUT / "report/assets/report.css").read_text()
SRC_OPEN = "<span class=muted>" + "("
SRC_CLOSE = ")" + "</span>"

def fig_html(path, cap):
    p = OUT / path
    if not p.exists():
        return "<p class=muted>[missing figure: " + html.escape(path) + "]</p>"
    b = base64.b64encode(p.read_bytes()).decode()
    mime = "image/svg+xml" if p.suffix == ".svg" else "image/png"
    return ("<figure><img alt=\"" + html.escape(cap) + "\" src=\"data:" + mime + ";base64," + b + "\"><figcaption>"
            + html.escape(cap) + " " + SRC_OPEN + html.escape(path) + SRC_CLOSE + "</figcaption></figure>")

def tbl_html(path, cap, max_rows=60):
    p = OUT / path
    if not p.exists():
        return "<p class=muted>[missing table: " + html.escape(path) + "]</p>"
    df = pd.read_csv(p)
    more = " (first %d of %d rows; full table in file)" % (max_rows, len(df)) if len(df) > max_rows else ""
    body = df.head(max_rows).to_html(index=False, border=0, na_rep="", float_format=lambda x: "%.3g" % x)
    return "<div class=tbl><div class=cap>" + html.escape(cap) + more + " " + SRC_OPEN + html.escape(path) + SRC_CLOSE + "</div>" + body + "</div>"

parts = ["<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">",
         "<title>AD snRNA-seq reanalysis</title><style>" + css + "</style></head><body><main>", spec["header"], "<nav>"]
for s in spec["sections"]:
    parts.append("<a href=\"#" + s["id"] + "\">" + html.escape(s["title"]) + "</a>")
parts.append("</nav>")
for s in spec["sections"]:
    parts.append("<h2 id=\"" + s["id"] + "\">" + html.escape(s["title"]) + "</h2>")
    parts.append(s.get("html", ""))
    for t in s.get("tables", []):
        parts.append(tbl_html(t[0], t[1], t[2] if len(t) > 2 else 60))
    for f in s.get("figures", []):
        parts.append(fig_html(f[0], f[1]))
parts.append("</main></body></html>")
(OUT / "report/report.html").write_text("\n".join(parts))
shutil.copyfile(OUT / "report/report.html", OUT / "report.html")
print("wrote", OUT / "report.html", round((OUT / "report.html").stat().st_size / 1e6, 1), "MB")
