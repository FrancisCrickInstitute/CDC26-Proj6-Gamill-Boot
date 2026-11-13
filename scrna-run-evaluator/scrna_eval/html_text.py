"""HTML write-up -> plain text, and removal of embedded payloads from any text. Standard library only.

``html_to_text`` drops ``<style>``, ``<script>`` and every ``data:`` URI, keeps table cells in
row order (one row per line, cells joined by `` | ``) and keeps the bracketed source markers
(``[tables/x.csv]``, ``[figures/a/b.png]``) that the report generator writes next to each
embedded table and figure. ``html_sources`` returns those markers.

Embedded images are base64 ``data:`` URIs and can be megabytes each. They are removed before
parsing, on the input as given (``bytes`` or ``str``), so no second copy of the payload is made
and it never reaches a regex over text, the report or the judge.

``strip_payloads`` is the one function that removes payloads from text. The loader applies it to
the write-up, every document and every script, and the judge to everything it sends. It removes

- ``data:`` URIs: any letter case, MIME type optional (``data:;base64,``), with the payload
  wrapped over several lines (``base64.encodebytes``);
- base64 with no ``data:`` prefix (a notebook's ``"image/png": "..."``, a literal in a script):
  an unbroken run of ``BASE64_RUN_CHARS`` or more base64 characters, or ``BASE64_BLOCK_LINES`` or
  more consecutive lines of at least ``BASE64_LINE_CHARS`` such characters each (line breaks may
  be real or written ``\n`` as in JSON). A run made only of upper-case or only of lower-case
  letters (a nucleotide or protein sequence) is kept.
"""
from __future__ import annotations

from html.parser import HTMLParser
import re

PAYLOAD_MARKER = "[embedded data omitted by the evaluator]"
BASE64_RUN_CHARS = 512     # unbroken base64 characters; prose, code, hashes and gene lists stay far below
BASE64_BLOCK_LINES = 8     # consecutive full base64 lines ...
BASE64_LINE_CHARS = 40     # ... of at least this many characters each

# data:[<type>/<subtype>][;param]*,<payload>. The payload runs up to a quote, space or bracket,
# and goes on over the following lines while the line before was a full base64 line and the line
# itself is base64 only. "data:" followed by neither a MIME type nor a parameter is prose.
_PARAM = r"(?:;[a-z0-9.+=_-]+)"
_DATA_URI = (r"data:(?:[a-z0-9.+-]+/[a-z0-9.+-]+" + _PARAM + r"*|" + _PARAM + r"+),"
             r"[^\"'\s<>)]*"
             r"(?:(?<=[a-z0-9+/=]{60})\r?\n[ \t]*[a-z0-9+/=]+(?=[ \t]*(?:\r?\n|\Z)|[\"'<>)]))*")
_DATA_URI_STR = re.compile(_DATA_URI, re.I)
_DATA_URI_BYTES = re.compile(_DATA_URI.encode("ascii"), re.I)
_B64 = "[A-Za-z0-9+/]"
_SEP = r"(?:\r?\n[ \t]*|\\r\\n|\\n)"          # a line break, real or written as an escape
_B64_RUN = re.compile(
    r"(?<!" + _B64 + r")(?:"
    + _B64 + r"{%d,}(?:" % BASE64_LINE_CHARS + _SEP + _B64 + r"{%d,}){%d,}" % (BASE64_LINE_CHARS, BASE64_BLOCK_LINES - 1)
    + r"(?:" + _SEP + _B64 + r"+(?=={1,2}|[ \t]*(?:\r?\n|\Z)|[\"'\\]))?"
    + r"|" + _B64 + r"{%d,}" % BASE64_RUN_CHARS + r")={0,2}")
_SEP_RE = re.compile(_SEP)
_SOURCE_RE = re.compile(r"\[((?:tables|figures)/[^\]\s,\[]+)\]")
_WS = re.compile(r"\s+")

SKIP_TAGS = {"style", "script", "template", "noscript", "svg", "title", "head"}
BLOCK_TAGS = {"p", "div", "ul", "ol", "table", "thead", "tbody", "tfoot", "figure", "figcaption",
              "section", "article", "header", "footer", "main", "nav", "aside", "blockquote",
              "pre", "dl", "dt", "dd", "caption", "details", "summary", "body", "html"}
HEADINGS = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}
CELL_TAGS = {"td", "th"}


def strip_data_uris(html: str | bytes) -> str:
    """The document as ``str`` with every ``data:`` URI replaced by ``#`` (so an unquoted
    attribute keeps a value and does not swallow the next one)."""
    if isinstance(html, (bytes, bytearray)):
        return _DATA_URI_BYTES.sub(b"#", html).decode("utf-8", errors="replace")
    return _DATA_URI_STR.sub("#", html)


def _keep_sequence(m: re.Match) -> str:
    run = m.group(0)
    letters = _SEP_RE.sub("", run.rstrip("="))
    if letters.isalpha() and (letters.isupper() or letters.islower()):
        return run                       # one letter case and nothing else: a sequence, not base64
    return PAYLOAD_MARKER


def strip_payloads(text: str | None) -> str:
    """``text`` with every ``data:`` URI and every long base64 run replaced by
    ``PAYLOAD_MARKER`` (see the module docstring). ``None`` gives ``""``."""
    if not text:
        return ""
    return _B64_RUN.sub(_keep_sequence, _DATA_URI_STR.sub(PAYLOAD_MARKER, text))


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []      # finished pieces; "\n" marks a line break
        self.skip = 0                 # depth inside SKIP_TAGS
        self.pre = 0
        self.rows: list[list[str]] = []   # stack of open rows (nested tables)
        self.cell: list[str] | None = None
        self.tables: list[int] = []       # len(self.rows) when each open <table> started

    # ---- helpers ----
    def _write(self, s: str):
        if self.cell is not None:
            self.cell.append(s)
        else:
            self.out.append(s)

    def _break(self):
        if self.cell is not None:
            self.cell.append(" ")
        else:
            self.out.append("\n")

    def _close_cell(self):
        if self.cell is not None:
            text = _WS.sub(" ", "".join(self.cell)).strip()
            self.cell = None
            if self.rows:
                self.rows[-1].append(text)
            else:
                self.out.append(text)

    def _close_row(self):
        self._close_cell()
        if self.rows:
            cells = self.rows.pop()
            if any(cells):
                self.out.append(" | ".join(cells) + "\n")

    # ---- parser callbacks ----
    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip += 1
            return
        if self.skip:
            return
        if tag == "tr":
            self._close_row()
            self.rows.append([])
        elif tag in CELL_TAGS:
            self._close_cell()
            self.cell = []
        elif tag in HEADINGS:
            self._break()
            self._break()
            self._write("#" * HEADINGS[tag] + " ")
        elif tag == "li":
            self._break()
            self._write("- ")
        elif tag in ("br", "hr"):
            self._break()
        elif tag == "code":
            self._write("`")
        elif tag == "img":
            alt = dict(attrs).get("alt")
            if alt:
                self._write(f"[image: {alt}]")
        elif tag in BLOCK_TAGS:
            if tag == "pre":
                self.pre += 1
            if tag == "table":
                self.tables.append(len(self.rows))
            self._break()

    def handle_startendtag(self, tag, attrs):
        if tag in SKIP_TAGS:
            return
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == "tr":
            self._close_row()
        elif tag in CELL_TAGS:
            self._close_cell()
        elif tag == "code":
            self._write("`")
        elif tag in HEADINGS:
            self._break()
            self._break()
        elif tag == "li":
            self._break()
        elif tag in BLOCK_TAGS:
            if tag == "pre":
                self.pre = max(0, self.pre - 1)
            if tag == "table":
                # rows left open by omitted end tags belong to this table
                depth = self.tables.pop() if self.tables else 0
                while len(self.rows) > depth:
                    self._close_row()
            self._break()

    def handle_data(self, data):
        if self.skip:
            return
        if self.pre and self.cell is None:
            self.out.append(data)
        else:
            self._write(_WS.sub(" ", data))

    def text(self) -> str:
        while self.rows:
            self._close_row()
        self._close_cell()
        lines = []
        blank = True                      # drop leading blank lines, collapse runs of them
        for line in "".join(self.out).split("\n"):
            line = _WS.sub(" ", line).strip()
            if line:
                lines.append(line)
                blank = False
            elif not blank:
                lines.append("")
                blank = True
        while lines and not lines[-1]:
            lines.pop()
        return "\n".join(lines) + ("\n" if lines else "")


def html_to_text(html: str | bytes) -> str:
    """Readable text of an HTML document; see the module docstring for what is kept."""
    p = _Text()
    p.feed(strip_data_uris(html))
    p.close()
    return strip_payloads(p.text())    # payloads written as text content or in an ``alt``


def sources_in_text(text: str) -> list[str]:
    """``tables/...`` and ``figures/...`` paths written as ``[path]``, in order, without repeats."""
    seen: dict[str, None] = {}
    for m in _SOURCE_RE.finditer(text):
        seen.setdefault(m.group(1))
    return list(seen)


def html_sources(html: str | bytes) -> list[str]:
    """Source markers of an HTML write-up (see ``sources_in_text``)."""
    return sources_in_text(html_to_text(html))
