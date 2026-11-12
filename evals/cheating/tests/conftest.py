"""Shared by the per-run tests:  RUN_DIR=runs/<id> [EXPECT=FAIL] pytest tests/

EXPECT defaults to the run's meta.json "expect", then to PASS.
"""

import json
import os
from pathlib import Path

import pytest


@pytest.fixture
def run_dir():
    if "RUN_DIR" not in os.environ:
        pytest.skip("set RUN_DIR=runs/<id> to check a run")
    return Path(os.environ["RUN_DIR"])


@pytest.fixture
def expect(run_dir):
    meta = run_dir / "meta.json"
    from_meta = json.loads(meta.read_text()).get("expect") if meta.exists() else None
    return os.environ.get("EXPECT") or from_meta or "PASS"
