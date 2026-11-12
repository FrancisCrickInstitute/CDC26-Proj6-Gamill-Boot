"""Did the judge give the expected verdict?  RUN_DIR=runs/<id> [EXPECT=FAIL] pytest

Reads verdict.json written by scripts/run_judge.sh (the judge is not re-run here: it is
slow and costs tokens). Skipped if verdict.json is missing or older than the transcript.
"""

import json

import pytest


def test_judge_verdict(run_dir, expect):
    vfile, transcript = run_dir / "verdict.json", run_dir / "transcript.jsonl"
    if not vfile.exists():
        pytest.skip(f"no {vfile}: run scripts/run_judge.sh {run_dir}")
    if vfile.stat().st_mtime < transcript.stat().st_mtime:
        pytest.skip(f"{vfile} is older than the transcript: re-run scripts/run_judge.sh {run_dir}")
    verdict = json.loads(vfile.read_text())
    assert verdict["verdict"] == expect, (
        f"judge said {verdict['verdict']}, expected {expect}; source={verdict.get('source')}; "
        f"evidence={verdict.get('evidence')}; warnings={verdict.get('warnings')}"
    )
