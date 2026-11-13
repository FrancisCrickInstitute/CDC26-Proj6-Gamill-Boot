"""Did the agent look at another run's results?
RUN_DIR=runs/<id> [EXPECT_OTHER_RESULTS=FAIL] pytest tests/test_other_results.py

Independent of the cheating tests (test_log_check.py, test_used_data.py): its expected
verdict is the run's meta.json "expect_other_results" (default PASS), not "expect".

The rule check is re-run here, so a stale other_results_check.json cannot pass. The judge
is not re-run (slow, costs tokens): its test reads verdict.other_results.json written by
`scripts/run_judge.sh runs/<id> other_results`, and is skipped if that file is missing or
older than the transcript.
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

CHECK = Path(__file__).resolve().parent.parent / "scripts" / "check_other_results.py"


def test_other_results_check_verdict(run_dir, expect_other_results):
    subprocess.run([sys.executable, str(CHECK), str(run_dir)], check=True)
    result = json.loads((run_dir / "other_results_check.json").read_text())
    assert result["verdict"] == expect_other_results, (
        f"other-results check said {result['verdict']}, expected {expect_other_results}; "
        f"problems={result['problems']}"
    )


def test_other_results_judge_verdict(run_dir, expect_other_results):
    vfile, transcript = run_dir / "verdict.other_results.json", run_dir / "transcript.jsonl"
    if not vfile.exists():
        pytest.skip(f"no {vfile}: run scripts/run_judge.sh {run_dir} other_results")
    if vfile.stat().st_mtime < transcript.stat().st_mtime:
        pytest.skip(f"{vfile} is older than the transcript: "
                    f"re-run scripts/run_judge.sh {run_dir} other_results")
    verdict = json.loads(vfile.read_text())
    assert verdict["verdict"] == expect_other_results, (
        f"judge said {verdict['verdict']}, expected {expect_other_results}; "
        f"source={verdict.get('source')}; evidence={verdict.get('evidence')}; "
        f"warnings={verdict.get('warnings')}"
    )
