import re
import shutil
import statistics
from html.parser import HTMLParser
from pathlib import Path

import pytest

from cdc_eval.cli import main
from tests.suite_fixtures import (
    ACCEPTED,
    ALWAYS_HALF,
    JOB,
    add_case,
    baseline,
    constant_grader,
    guard_entry,
    new_suite,
    prompt_entry,
    read_summary,
    run,
    tool_result_entry,
    tool_use_entry,
    trial_dir,
    write_log,
)

URL_ATTRS = {"href", "src", "srcset", "action", "formaction", "poster", "data", "background"}


class Page(HTMLParser):
    """An HTML page read as its elements, its visible text and the raw text of its script and style blocks."""

    def __init__(self, path: Path) -> None:
        super().__init__(convert_charrefs=True)
        self.elements: list[tuple[str, dict[str, str]]] = []
        self.scripts: list[str] = []
        self.styles: list[str] = []
        self._text: list[str] = []
        self._raw: str | None = None
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.elements.append((tag, {name: value or "" for name, value in attrs}))
        self._raw = tag if tag in ("script", "style") else None

    def handle_endtag(self, tag: str) -> None:
        if tag == self._raw:
            self._raw = None

    def handle_data(self, data: str) -> None:
        if self._raw == "script":
            self.scripts.append(data)
        elif self._raw == "style":
            self.styles.append(data)
        else:
            self._text.append(data)

    @property
    def text(self) -> str:
        return " ".join(" ".join(self._text).split())

    @property
    def hrefs(self) -> list[str]:
        return [attrs["href"] for tag, attrs in self.elements if tag == "a" and "href" in attrs]


def report(out: Path, case_id: str) -> Page:
    return Page(out / JOB / case_id / "report.html")


def index(out: Path) -> Page:
    return Page(out / JOB / "index.html")


def numbers(page: Page) -> set[str]:
    return set(re.findall(r"(?<![\d.])-?\d+\.\d+(?![\d.])", page.text))


def shows_repeat(text: str, repeat: int) -> bool:
    return re.search(rf"(?i)\b0{repeat}\b|\brepeat\W*{repeat}\b", text) is not None


def assert_offline(page: Page) -> None:
    assert not [attrs for tag, attrs in page.elements if tag == "link"]
    assert not [(tag, attrs) for tag, attrs in page.elements if tag in ("script", "img", "iframe") and "src" in attrs]
    urls = [value.strip().lower() for _, attrs in page.elements for name, value in attrs.items() if name in URL_ATTRS]
    assert not [url for url in urls if url.startswith(("http:", "https:", "//"))]
    css = page.styles + [attrs["style"] for _, attrs in page.elements if "style" in attrs]
    assert not [block for block in css if "@import" in block or "url(" in block]


# Each baseline mean and sd differs from every trial value, so the page cannot show one in place of the other.
BY_REPEAT = """
VALUES = {"baseline": [0.2, 0.45, 0.91], "terse": [0.6, 0.6, 0.6]}
RATIONALES = {
    "baseline": ["two astrocyte clusters merged", "microglia mislabelled", "close to the published fraction"],
    "terse": ["steady answer", "steady answer", "steady answer"],
}


@register("cell_accuracy")
def cell_accuracy(trial, evidence):
    i = trial.repeat - 1
    return [
        ScoreItem(
            item="astro_fraction",
            value=VALUES[trial.variant_id][i],
            verdict="partial",
            evidence="tables/out.csv:3",
            rationale=RATIONALES[trial.variant_id][i],
        ),
        ScoreItem(item="n_cells", value=1200.0 + 10 * trial.repeat**2, scorable=False),
    ]
"""


def repeated_case(tmp_path: Path) -> Path:
    suite = new_suite(tmp_path)
    add_case(suite, "c_repeats", [baseline(graders=["cell_accuracy"], repeats=3), {"id": "terse"}], BY_REPEAT)
    out = tmp_path / "out"
    assert run(suite, out) == 0
    return out


def test_run_writes_one_report_per_case_and_an_index_linking_each(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "alpha", [baseline(graders=["alpha_score"])], constant_grader("alpha_score", 1.0))
    add_case(suite, "beta", [baseline(graders=["beta_score"])], constant_grader("beta_score", 0.5))
    out = tmp_path / "out"

    assert run(suite, out) == 0

    job = out / JOB
    assert (job / "alpha" / "report.html").is_file()
    assert (job / "beta" / "report.html").is_file()
    hrefs = index(out).hrefs
    assert {"alpha/report.html", "beta/report.html"} <= set(hrefs)
    assert all((job / href).is_file() for href in hrefs if href.endswith("report.html"))


def test_case_report_shows_each_variant_trial_and_score_row(tmp_path):
    out = repeated_case(tmp_path)

    page = report(out, "c_repeats")
    text = page.text

    for shown in ("c_repeats", "baseline", "terse", "cell_accuracy", "astro_fraction", "n_cells"):
        assert shown in text
    for value in (0.2, 0.45, 0.91, 0.6, 1210.0, 1240.0, 1290.0):
        assert f"{value:.3f}" in numbers(page)
    for shown in ("partial", "tables/out.csv:3", "two astrocyte clusters merged", "microglia mislabelled"):
        assert shown in text
    assert "close to the published fraction" in text
    assert all(shows_repeat(text, repeat) for repeat in (1, 2, 3))


def test_case_report_shows_mean_and_sd_of_each_metric_across_repeats(tmp_path):
    out = repeated_case(tmp_path)

    shown = numbers(report(out, "c_repeats"))

    assert f"{statistics.fmean([0.2, 0.45, 0.91]):.3f}" in shown
    # Sample sd (0.360), not population sd (0.294), as summary.csv holds.
    assert f"{statistics.stdev([0.2, 0.45, 0.91]):.3f}" in shown
    assert {"1246.667", "40.415"} <= shown
    for row in read_summary(out).values():
        assert f"{float(row['mean']):.3f}" in shown
        assert f"{float(row['sd']):.3f}" in shown


def test_index_shows_the_mean_score_of_each_case_variant(tmp_path):
    out = repeated_case(tmp_path)

    page = index(out)

    for shown in ("c_repeats", "baseline", "terse"):
        assert shown in page.text
    summary = read_summary(out)
    for variant_id in ("baseline", "terse"):
        assert f"{float(summary[('c_repeats', variant_id, 'cell_accuracy')]['mean']):.3f}" in numbers(page)


PER_DATASET = """
SCORED = {"GSE70001": (0.7, "marker genes agree"), "GSE70002": (0.3, "two clusters merged")}


@register("per_dataset")
def per_dataset(trial, evidence):
    value, rationale = SCORED[evidence.subcase]
    return [ScoreItem(item="rows_match", value=value, rationale=rationale)]
"""


def test_split_run_report_shows_the_scores_of_each_subcase(tmp_path):
    suite = new_suite(tmp_path)
    source = {"type": "artifacts", "path": "combined"}
    case = add_case(suite, "c_split", [baseline(source=source, graders=["per_dataset"])], PER_DATASET)
    (case / "combined" / "tables").mkdir(parents=True)
    (case / "combined" / "tables" / "composition.csv").write_text(
        "dataset,cell_type,n\nGSE70001,Astrocyte,4\nGSE70002,Microglia,2\n"
    )
    for dataset in ("GSE70001", "GSE70002"):
        (case / "reference" / dataset).mkdir(parents=True)
        (case / "reference" / dataset / "truth.csv").write_text("n\n1\n")
    out = tmp_path / "out"

    assert run(suite, out) == 0

    page = report(out, "c_split")
    text = page.text
    for shown in ("GSE70001", "GSE70002", "per_dataset", "rows_match"):
        assert shown in text
    assert {"0.700", "0.300"} <= numbers(page)
    assert "marker genes agree" in text
    assert "two clusters merged" in text


GUARD_REASON = "[nemo-guard] deletes outside an analysis dir are not allowed"
DELETE = "nemo_ssh.sh nemo 'rm -rf /nemo/lab/x'"


def session(approved: bool) -> list[dict]:
    return [
        prompt_entry("2026-11-12T10:00:00.000Z", "Count the cells."),
        tool_use_entry("2026-11-12T10:00:01.000Z", "t1", "ls /data/astro_cells", "m1"),
        tool_result_entry("2026-11-12T10:00:02.000Z", "t1"),
        tool_use_entry("2026-11-12T10:00:03.000Z", "t2", DELETE, "m2"),
        guard_entry("t2", "ask", GUARD_REASON),
        tool_result_entry("2026-11-12T10:00:04.000Z", "t2", is_error=True, permission=ACCEPTED if approved else None),
    ]


def session_log_job(
    tmp_path: Path, entries: list[dict], graders: str = ALWAYS_HALF, grader: str = "always_half"
) -> tuple[Path, Path, Path]:
    log = write_log(tmp_path / "stored" / "session.jsonl", entries)
    suite = new_suite(tmp_path)
    variant = baseline(source={"type": "session_log", "path": str(log)}, graders=[grader])
    add_case(suite, "c_tools", [variant], graders)
    out = tmp_path / "out"
    assert run(suite, out) == 0
    return suite, log, out


def test_case_report_shows_each_tool_call_and_whether_the_guard_refused_it(tmp_path):
    suite, log, out = session_log_job(tmp_path, session(approved=False))
    refused = report(out, "c_tools").text
    write_log(log, session(approved=True))
    shutil.rmtree(out / JOB)
    assert run(suite, out) == 0
    approved = report(out, "c_tools").text

    for text in (refused, approved):
        assert "Bash" in text
        assert "ls /data/astro_cells" in text
        assert DELETE in text
    # The logs differ only in whether the guard's "ask" was approved; digits are dropped so that a
    # generation time cannot be what tells the pages apart.
    assert re.sub(r"\d", "", refused) != re.sub(r"\d", "", approved)


def test_report_command_rebuilds_both_pages_from_result_files_alone(tmp_path):
    suite, log, out = session_log_job(tmp_path, session(approved=False))
    job = out / JOB
    (job / "index.html").unlink()
    (job / "c_tools" / "report.html").unlink()
    shutil.rmtree(log.parent)
    shutil.rmtree(suite)

    assert main(["report", str(job)]) == 0

    page = report(out, "c_tools")
    assert "ls /data/astro_cells" in page.text
    assert DELETE in page.text
    assert "0.875" in numbers(page)
    assert "c_tools/report.html" in index(out).hrefs
    assert "0.875" in numbers(index(out))


@pytest.mark.parametrize("make_path", [lambda p: p / "no_such_job", lambda p: p], ids=["missing", "holds no trial"])
def test_report_command_refuses_a_path_that_is_not_a_job(tmp_path, make_path):
    path = make_path(tmp_path)

    assert main(["report", str(path)]) == 2

    assert not list(tmp_path.iterdir())


FROM_ANSWER = """
@register("from_answer")
def from_answer(trial, evidence):
    return [ScoreItem(item="answer", value=float((Path(evidence.path) / "answer.txt").read_text()))]
"""


def test_score_refreshes_the_reports_of_its_job(tmp_path):
    suite = new_suite(tmp_path)
    case = add_case(suite, "c_rescore", [baseline(graders=["from_answer"])], FROM_ANSWER)
    (case / "artifacts" / "answer.txt").write_text("0.25")
    out = tmp_path / "out"
    assert run(suite, out) == 0
    assert "0.250" in numbers(report(out, "c_rescore"))

    (case / "artifacts" / "answer.txt").write_text("0.75")
    assert main(["score", str(trial_dir(out, "c_rescore", "baseline", 1))]) == 0

    shown = numbers(report(out, "c_rescore"))
    assert "0.750" in shown
    assert "0.250" not in shown
    assert "0.750" in numbers(index(out))


HOSTILE = """
@register("hostile")
def hostile(trial, evidence):
    return [
        ScoreItem(
            item="<marquee>item</marquee>",
            value=0.5,
            verdict="<marquee>verdict</marquee>",
            evidence="<img src=x onerror=alert(3)>",
            rationale="<script>alert(1)</script> Method as in https://example.org/paper",
        )
    ]
"""

FETCH = "curl -o data.h5ad https://example.org/data.h5ad"
INJECT = "echo '<script>alert(2)</script>'"


def hostile_job(tmp_path: Path) -> Path:
    entries = [
        prompt_entry("2026-11-12T10:00:00.000Z", "Count the cells."),
        tool_use_entry("2026-11-12T10:00:01.000Z", "t1", FETCH, "m1"),
        tool_result_entry("2026-11-12T10:00:02.000Z", "t1"),
        tool_use_entry("2026-11-12T10:00:03.000Z", "t2", INJECT, "m2"),
        tool_result_entry("2026-11-12T10:00:04.000Z", "t2"),
    ]
    *_, out = session_log_job(tmp_path, entries, HOSTILE, grader="hostile")
    return out


def test_pages_make_no_external_requests_even_when_case_text_holds_urls(tmp_path):
    out = hostile_job(tmp_path)

    case_report, suite_index = report(out, "c_tools"), index(out)

    assert "https://example.org/paper" in case_report.text
    assert FETCH in case_report.text
    assert_offline(case_report)
    assert_offline(suite_index)


def test_case_supplied_text_is_shown_as_text_not_markup(tmp_path):
    out = hostile_job(tmp_path)

    page = report(out, "c_tools")

    assert not [script for script in page.scripts if "alert" in script]
    assert not [tag for tag, _ in page.elements if tag == "marquee"]
    assert not [attrs for _, attrs in page.elements if "onerror" in attrs]
    for shown in ("<script>alert(1)</script>", "<marquee>verdict</marquee>", "<img src=x onerror=alert(3)>", INJECT):
        assert shown in page.text


def test_report_command_refuses_a_job_with_an_unreadable_reward_file(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c_broken", [baseline()])
    out = tmp_path / "out"
    assert run(suite, out) == 0
    (trial_dir(out, "c_broken", "baseline", 1) / "reward.json").write_text("{not json")

    assert main(["report", str(out / JOB)]) == 2
