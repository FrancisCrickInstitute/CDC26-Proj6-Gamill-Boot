"""Locate the evaluator repository and load a run folder through its own loader.

The helper scripts read a run only through ``scrna_eval.run_loader.load_run``, so they obey the
same limits as the evaluator: restricted tables (``heldout_*``, ``*posthoc*``) are never opened,
large tables are listed by header only, and ``objects/``, ``figures/`` and ``env/*/`` are not walked.
"""
from __future__ import annotations

from pathlib import Path
import sys


def repo_root(explicit: str | None = None) -> Path:
    if explicit:
        root = Path(explicit).resolve()
        if not (root / "evaluate.py").is_file():
            raise SystemExit(f"{root} has no evaluate.py: not the evaluator repository")
        return root
    for start in (Path(__file__).resolve(), Path.cwd().resolve()):
        for parent in (start, *start.parents):
            if (parent / "evaluate.py").is_file() and (parent / "scrna_eval").is_dir():
                return parent
    raise SystemExit("evaluator repository not found; run from inside it or pass --repo")


def load(run: str, repo: str | None = None, layout: str | None = None):
    root = repo_root(repo)
    sys.path.insert(0, str(root))
    from scrna_eval.run_loader import load_run, looks_like_run

    folder = Path(run).resolve()
    if not folder.is_dir():
        raise SystemExit(f"run folder not found: {folder}")
    if not looks_like_run(folder):
        raise SystemExit(f"{folder} does not look like a run folder (no report.html, tables/, "
                         "scripts/, logs/, analysis.md or outputs/)")
    return root, load_run(folder, layout=layout or None)


def documents(bundle) -> dict[str, str]:
    """Document key -> text, as the checks see it (the write-up is already plain text)."""
    docs = {}
    if bundle.report_text:
        docs["report"] = bundle.report_text
    for key, text in (bundle.documents or {}).items():
        if text:
            docs[key] = text
    return docs
