"""Build provenance: date, commits, software versions; the status table of the five analyses (section 2).

Writes build/values/build.json and the appendix table of software versions.
"""
from __future__ import annotations

import json
import platform
import subprocess
from datetime import datetime, timezone

import matplotlib
import numpy as np
import pandas as pd

from rcommon import (ANALYSES_META, REPORT, SCRIPTS, Values, analysis_dir, frag, included, interim,
                     source_record, table_block)

TRACKB_CLONE = "/Users/mj/Documents/CDC26-Proj6-Gamill-Boot-trackB"


def git(args, cwd):
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:  # noqa: BLE001
        return ""


def tool_version(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return (out.stdout or out.stderr).strip().splitlines()[0]
    except Exception:  # noqa: BLE001
        return "not found"


def ver(pkg):
    from importlib.metadata import version
    try:
        return version(pkg)
    except Exception:  # noqa: BLE001
        return "unknown"


def main():
    V = Values("build")
    now = datetime.now(timezone.utc)
    V["date_utc"] = now.strftime("%Y-%m-%d %H:%M")
    V["date"] = now.strftime("%d %B %Y").lstrip("0")
    commit = git(["rev-parse", "--short", "HEAD"], TRACKB_CLONE) or "unknown"
    branch = git(["rev-parse", "--abbrev-ref", "HEAD"], TRACKB_CLONE) or "unknown"
    when = git(["log", "-1", "--format=%cd", "--date=format-local:%Y-%m-%d %H:%M"], TRACKB_CLONE)
    V["trackb_commit"] = commit
    V["trackb_branch"] = branch
    V["trackb_commit_time"] = when or "unknown"
    # status of the analyses
    rows = []
    for key, m in ANALYSES_META.items():
        rep = analysis_dir(m["folder"]) / "report.md"
        meth = analysis_dir(m["folder"]) / "methods.md"
        st = ("in this report, interim" if interim(key) else "in this report") if included(key) else "awaiting result"
        rows.append({"Analysis": key, "Question": m["question"], "Folder": f"analyses/{m['folder']}/",
                     "Report section": m["section"], "Status": st,
                     "Brought in": m["included_utc"] if included(key) else "",
                     "report.md checksum": source_record(rep)["sha256"] if (included(key) and rep.exists()) else "",
                     "methods.md checksum": source_record(meth)["sha256"] if (included(key) and meth.exists())
                     else ""})
    t = pd.DataFrame(rows)
    table_block("analyses", t, "The analyses behind this report and their status at this build.",
                [SCRIPTS / "analyses.json"],
                notes="An analysis is brought in only when its author has handed back its report, methods and "
                      "tables; partial outputs are never used. Checksums (SHA-256, first 12 characters) identify "
                      "the version of each analysis's own report and methods read for this build.",
                widths=[8, 50, 30, 6, 12, 10, 12, 12])
    n_in = sum(1 for k in ANALYSES_META if included(k) and k != "B1-flags")
    V["n_included"] = str(n_in)
    V["n_analyses"] = str(sum(1 for k in ANALYSES_META if k != "B1-flags"))
    V["included_list"] = ", ".join(k + (" (interim)" if interim(k) else "") for k in ANALYSES_META
                                   if included(k) and k != "B1-flags") or "none"
    V["awaiting_list"] = ", ".join(k for k in ANALYSES_META if not included(k)) or "none"
    # software
    import pypandoc
    import typst
    sw = [
        ("Python", platform.python_version(), "report scripts"),
        ("pandas", pd.__version__, "tables"),
        ("NumPy", np.__version__, "tables"),
        ("matplotlib", matplotlib.__version__, "figures"),
        ("pandoc", pypandoc.get_pandoc_version(), "Markdown to HTML and to Typst (pypandoc_binary)"),
        ("typst-py", ver("typst"), "Typst to PDF"),
        ("pypdf", ver("pypdf"), "PDF checks"),
        ("pypdfium2", ver("pypdfium2"), "PDF page rendering for checks"),
        ("Playwright", ver("playwright"),
         "HTML check in a headless browser with the network blocked"),
        ("Platform", platform.platform(), "where the report was built"),
    ]
    st = pd.DataFrame(sw, columns=["Software", "Version", "Used for"])
    table_block("software", st, "Software used to build this report. The analyses' own software is listed in "
                "each analysis's `methods.md`.", [SCRIPTS / "requirements.txt"],
                widths=[12, 30, 50])
    V.write()
    frag("build_status", "")


if __name__ == "__main__":
    main()
