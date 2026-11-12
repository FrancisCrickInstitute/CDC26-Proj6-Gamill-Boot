"""Load the study table from ../docs/datasets_studies.csv.

The CSV in docs/ is the single source of truth (it also feeds docs/index.html),
so the app reads it directly rather than keeping its own copy. Set ADSCAPE_DOCS_DIR
to point at a different docs folder (e.g. inside the Docker image).
"""

import os
import re
from pathlib import Path

import pandas as pd

DOCS_DIR = Path(os.environ.get("ADSCAPE_DOCS_DIR", Path(__file__).resolve().parents[2] / "docs"))
STUDIES_FILE = DOCS_DIR / "datasets_studies.csv"
DATASETS_DIR = DOCS_DIR / "datasets"
JUDGE_PROMPT_FILE = DOCS_DIR / "judge_prompt.md"
EVALUATIONS_FILE = DOCS_DIR / "evaluations.csv"  # built by docs/build_evaluations.py

# Only the usable datasets are shown in the app.
TIERS = (1, 2)
TIER_LABELS = {1: "Load-and-go", 2: "Usable, limited", 3: "Raw counts only", 4: "Weak fit", 5: "Not appropriate"}

_GSE_RE = re.compile(r"GSE\d+")


def gse_id(value: str) -> str:
    """Pull the bare accession out of a cell like "[GSE263468](datasets/GSE263468/background.md)"."""
    match = _GSE_RE.search(str(value))
    return match.group(0) if match else ""


def _split_rank_score(value: str) -> tuple[int | None, int | None]:
    """"3 / 4" -> (3, 4)."""
    parts = [p.strip() for p in str(value).split("/")]
    nums = [int(p) if p.isdigit() else None for p in parts]
    return (nums + [None, None])[0], (nums + [None, None])[1]


def load_studies(path: Path = STUDIES_FILE, tiers: tuple[int, ...] = TIERS) -> pd.DataFrame:
    """Return the studies in `tiers`, ordered by rank, with grid-friendly columns."""
    df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    df["Tier"] = pd.to_numeric(df["Tier"], errors="coerce").astype("Int64")
    df = df[df["Tier"].isin(tiers)].copy()

    df.insert(0, "GSE ID", df["GSE"].map(gse_id))
    rank_score = df["Rank / score"].map(_split_rank_score)
    df["Rank"] = rank_score.map(lambda rs: rs[0])
    df["Score"] = rank_score.map(lambda rs: rs[1])
    df["Tier label"] = df["Tier"].map(TIER_LABELS)
    df["Tier"] = df["Tier"].astype(int)

    return df.drop(columns=["GSE", "Rank / score"]).sort_values("Rank", na_position="last").reset_index(drop=True)


def load_evaluations(path: Path = EVALUATIONS_FILE) -> pd.DataFrame:
    """Return one row per evaluation run, or an empty frame if the CSV has not been built yet."""
    if not path.is_file():
        return pd.DataFrame(columns=["Analysis model", "Skills", "Time of judgement", "Analysis began", "Analysis finished", "Verdict", "Warnings"])
    df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    df["Warnings"] = pd.to_numeric(df["Warnings"], errors="coerce").fillna(0).astype(int)
    # Older CSVs have no Skills column; a blank means the run had no skills.
    skills = df["Skills"] if "Skills" in df else pd.Series("", index=df.index)
    df["Skills"] = skills.str.strip().replace("", "None")
    return df


def background_path(gse: str) -> Path | None:
    """Path of a dataset's background notes, or None if the accession is invalid or has none."""
    if not re.fullmatch(r"GSE\d+", gse or ""):
        return None
    path = DATASETS_DIR / gse / "background.md"
    return path if path.is_file() else None
