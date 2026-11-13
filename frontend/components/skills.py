"""Skill Comparison tab: selected sections of the three-arm skills comparison report.

The "Best practices" arm is shown as Fable-5-1 (see rename_arm).

The report is docs/skills_comparison/skills_comparison_report.md, copied from the SKILLS branch
(SKILLS/comparison/skills_comparison_report.md). This module shows five of its sections, in order:
Summary, Approach and framework side by side, Topic coverage in the instruction text,
Technical blindspots (one accordion item per skill set) and Recommendations.
To update the tab, copy a newer report over the file; the sections are found by their headings.
"""

import re

import dash_bootstrap_components as dbc
from dash import dcc, html

from data.loader import DOCS_DIR

REPORT_FILE = DOCS_DIR / "skills_comparison" / "skills_comparison_report.md"

# The report calls the skill set "Best practices"; the runs use it as Fable-5-1.
ARM_NAME = "Fable-5-1"


def rename_arm(text: str) -> str:
    """Rename the "Best practices" arm to ARM_NAME in prose only.

    Text inside `backticks` (plugin, branch and path names such as `scrnaseq-best-practices`) is left as is.
    """
    parts = text.split("`")
    for i in range(0, len(parts), 2):  # even parts are outside backticks
        part = re.sub(r"\b[Bb]est[- ]practices'(?=\s)", f"{ARM_NAME}'s", parts[i])
        parts[i] = re.sub(r"(?<![-\w])[Bb]est[- ]practices\b", ARM_NAME, part)
    return "`".join(parts)


def _split(text: str, level: str) -> list[tuple[str, str]]:
    """[(heading, body)] for each heading of the given level ("##" or "###"); text before the first is ("", body)."""
    parts = re.split(rf"^{level} +(.+)$", text, flags=re.M)
    out = [("", parts[0])]
    out += [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
    return out


def _clean(body: str) -> str:
    """Drop the horizontal rules that separate sections in the report."""
    return re.sub(r"^\s*---\s*$", "", body, flags=re.M).strip()


def _strip_number(heading: str) -> str:
    """ "2. Approach and framework side by side" -> "Approach and framework side by side"."""
    return re.sub(r"^\d+(\.\d+)*\.?\s+", "", heading)


def load_sections(path=REPORT_FILE) -> dict | None:
    """The report's title line and the five sections the tab shows, or None if the file is missing."""
    if not path.is_file():
        return None
    text = rename_arm(path.read_text(encoding="utf-8"))
    title = re.search(r"^# +(.+)$", text, flags=re.M)
    byline = re.search(r"^\*(.+)\*\s*$", text, flags=re.M)
    sections = {_strip_number(h): b for h, b in _split(text, "##") if h}

    approach_all = sections.get("Approach and framework side by side", "")
    approach, _, topics = approach_all.partition("### Topic coverage in the instruction text")
    blind = _split(sections.get("Technical blindspots", ""), "###")
    return {
        "title": title.group(1).strip() if title else "Skills comparison",
        "byline": byline.group(1).strip() if byline else "",
        "summary": _clean(sections.get("Summary", "")),
        "approach": _clean(approach),
        "topics": _clean(topics),
        "blindspots_intro": _clean(blind[0][1]),
        "blindspots": [(_strip_number(h), _clean(b)) for h, b in blind[1:]],
        "recommendations": _clean(sections.get("Recommendations", "")),
    }


def _md(text: str) -> dcc.Markdown:
    return dcc.Markdown(text, className="background-md skills-md", link_target="_blank")


def _section(title: str, *body) -> html.Div:
    return html.Div([html.H3(title, className="skills-title"), *body], className="intro-card skills-card")


def build_layout() -> html.Div:
    s = load_sections()
    if s is None:
        return html.Div(f"No skills comparison report found at {REPORT_FILE}.", className="tab-placeholder")
    blindspots = dbc.Accordion(
        [dbc.AccordionItem(_md(body), title=name, item_id=f"blind-{i}") for i, (name, body) in enumerate(s["blindspots"])],
        start_collapsed=True,
        always_open=True,
        className="skills-accordion",
    )
    return html.Div(
        [
            html.Div(
                [html.H2(s["title"], className="section-title"), html.P(s["byline"], className="section-citation") if s["byline"] else None],
                className="intro-card skills-card",
            ),
            _section("Summary", _md(s["summary"])),
            _section("Approach and framework side by side", _md(s["approach"])),
            _section("Topic coverage in the instruction text", _md(s["topics"])),
            _section("Technical blindspots", _md(s["blindspots_intro"]), blindspots),
            _section("Recommendations", _md(s["recommendations"])),
        ],
        className="skills-page",
    )


layout = build_layout()
