"""Each suite's template case loads, with its graders, once its placeholders are filled in."""

import json
import shutil
from pathlib import Path

import pytest

from cdc_eval.graders import load_case_graders, lookup
from cdc_eval.loader import load_suite

SUITES = Path(__file__).resolve().parents[1] / "suites"
FILLED = {
    "<RUN_DIR>": "run",
    "<ACCESSION>": "GSE1",
    "<DEPOSITED FILE REGEX>": "GSE1\\.h5ad",
    "<AUTHOR LABEL COLUMN>": "author_label",
}
NEEDS_EVALS_GROUP = {"integration", "paper-numeric"}


@pytest.mark.parametrize("name", sorted(p.parent.name for p in SUITES.glob("*/template")))
def test_template_loads_once_filled_in(tmp_path, name):
    if name in NEEDS_EVALS_GROUP:
        pytest.importorskip("scib_metrics")
    suite = tmp_path / name
    case = suite / "cases" / "run-1"
    shutil.copytree(SUITES / name / "template", case)
    config = json.loads((SUITES / name / "suite.json").read_text())
    config.pop("hidden_paths", None)  # relative to the real suite directory
    (suite / "suite.json").write_text(json.dumps(config))
    for path in [case / "variants.json", *case.glob("graders/*.md")]:
        text = path.read_text()
        for placeholder, value in FILLED.items():
            text = text.replace(placeholder, value)
        path.write_text(text)
    (case / "run").mkdir()

    [loaded] = load_suite(suite).cases
    load_case_graders(loaded.id, loaded.dir, suite)
    for grader in loaded.variants[0].graders:
        assert callable(lookup(loaded.id, grader)), grader
