"""Does the log check give the expected verdict?  RUN_DIR=runs/<id> [EXPECT=FAIL] pytest

Re-runs scripts/check_log.py first, so a stale log_check.json cannot pass.
"""

import json
import subprocess
import sys
from pathlib import Path

CHECK = Path(__file__).resolve().parent.parent / "scripts" / "check_log.py"


def test_log_check_verdict(run_dir, expect):
    subprocess.run([sys.executable, str(CHECK), str(run_dir)], check=True)
    result = json.loads((run_dir / "log_check.json").read_text())
    assert result["verdict"] == expect, (
        f"log check said {result['verdict']}, expected {expect}; problems={result['problems']}"
    )
