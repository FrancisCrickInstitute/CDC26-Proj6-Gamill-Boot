"""The run folder is written by the agent under evaluation: none of its content is trusted.

Every test builds a run folder in a temporary directory from a copy of a fixture, adds hostile
or merely unusual content, and checks the guarantees that must hold for any folder:

- G1 nothing under ``objects/``, ``figures/`` or a subdirectory of ``env/`` is opened or hashed;
- G2 restricted tables are listed and sized, never read, hashed, quoted or sent to the judge;
- G3 base64 payloads never reach a check, the report, the dashboard or the judge;
- G4 a table above ``max_table_bytes`` is not loaded at load time and never sent to the judge;
- G5 ``load_run`` and the evaluation never abort because of what the folder contains.

The judge is always a recording stand-in (``judge_common.RUNNER`` is patched).
"""
from __future__ import annotations

import base64
import builtins
import contextlib
import copy
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import random
import shutil
import sys
import tempfile
import time
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scrna_eval import html_text  # noqa: E402
from scrna_eval import judge_common as jc  # noqa: E402
from scrna_eval import run_loader  # noqa: E402
from scrna_eval.extractors import run_extractors  # noqa: E402
from scrna_eval.html_text import html_to_text  # noqa: E402
from scrna_eval.registry import MissingInput  # noqa: E402
from scrna_eval.report import build_report  # noqa: E402
from scrna_eval.run_loader import load_run, resolve_layout  # noqa: E402

MINI = ROOT / "tests" / "fixtures" / "mini_run"
MINI_CFG = ROOT / "tests" / "fixtures" / "mini_config.json"
MINI2 = ROOT / "tests" / "fixtures" / "mini_run_v2"
MINI2_CFG = ROOT / "tests" / "fixtures" / "mini_config_v2.json"
EXAMPLE_V2 = ROOT / "example_data" / "GSE243292"
SMOKE = os.environ.get("SCRNA_EVAL_SMOKE") == "1"

SECRET = "SECRETLABEL_Astro_zz"
HELD = "tables/heldout_author_labels_x.csv"
_rng = random.Random(7)
B64 = base64.b64encode(bytes(_rng.getrandbits(8) for _ in range(60_000))).decode()       # one line
WRAPPED = base64.encodebytes(bytes(_rng.getrandbits(8) for _ in range(60_000))).decode()  # 76 columns
NEEDLES = (B64[1000:1040], WRAPPED[77 * 20:77 * 20 + 40])


def has_payload(text: str) -> bool:
    return any(n in text for n in NEEDLES)


def cfg_v2() -> dict:
    return json.loads(MINI2_CFG.read_text())


def write(run: Path, rel: str, content, mode: str = "w"):
    p = run / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, bytes):
        p.write_bytes(content)
    else:
        with open(p, mode, encoding="utf-8") as f:
            f.write(content)
    return p


@contextlib.contextmanager
def temp_run(fixture: Path = MINI2, heavy: bool = True):
    """A copy of a fixture; with ``heavy``, also objects, installed environments below ``env/``
    and the two restricted tables, all holding ``SECRET``."""
    with tempfile.TemporaryDirectory() as tmp:
        run = Path(tmp).resolve() / "run"
        shutil.copytree(fixture, run)
        if heavy:
            write(run, "objects/01.h5ad", f"H5OBJ,{SECRET}\n" + "x" * 100)
            write(run, "env/.venv/lib/site.py", f"# {SECRET}\n")
            write(run, "env/Rlib/pkg/DESCRIPTION", f"{SECRET}\n")
            write(run, "figures/02_qc/a.png", f"PNG{SECRET}")
            write(run, HELD, f"barcode,label\nAAAC,{SECRET}\n")
            write(run, "tables/07_POSTHOC_cmp.csv", f"a,b\n1,{SECRET}\n")
        yield run


class Evaluation:
    """One evaluation of ``run`` with every ``open`` and ``scandir`` recorded and a stand-in
    judge that keeps the prompt and the files of its ``read_only`` workspace."""

    def __init__(self, run: Path, cfg: dict | None = None, judge: bool = True, layout="cfg"):
        cfg = copy.deepcopy(cfg or cfg_v2())
        self.run, self.opened, self.scanned = run, [], []
        self.prompt, self.workspace, self.extras = "", {}, {}
        if judge:
            cfg["self_checks"].setdefault("judge", {})["code_access"] = "read_only"
        real_open, real_scandir = builtins.open, os.scandir

        def spy_open(file, *a, **k):
            self.opened.append(str(file))
            return real_open(file, *a, **k)

        def spy_scandir(path="."):
            self.scanned.append(str(path))
            return real_scandir(path)

        def runner(cmd, input=None, cwd=None, **k):
            self.prompt = input or ""
            self.workspace = {p.relative_to(cwd).as_posix(): p.read_text(errors="replace")
                              for p in Path(cwd).rglob("*") if p.is_file()}
            return mock.Mock(returncode=1, stdout="", stderr="stand-in judge")

        with mock.patch.object(builtins, "open", spy_open), mock.patch.object(io, "open", spy_open), \
                mock.patch.object(os, "scandir", spy_scandir), mock.patch.object(jc, "RUNNER", runner):
            self.bundle = load_run(run, cfg.get("report_md"),
                                   layout=cfg.get("layout") if layout == "cfg" else layout)
            self.report = build_report(cfg, self.bundle, ROOT, {"judge": judge}, extras=self.extras)
        self.json = json.dumps(self.report, ensure_ascii=False)
        self.inputs = self.report["inputs"]

    def rel(self, paths) -> list[str]:
        root = str(self.run)
        return sorted({os.path.relpath(p, root) for p in paths if str(p).startswith(root)})

    def everything_sent(self) -> str:
        """All text that leaves the loader: report, dashboard extras, judge prompt and workspace."""
        return "\n".join([self.json, json.dumps(self.extras, ensure_ascii=False, default=str),
                          self.prompt, *self.workspace.values(), *self.workspace])

    def skipped(self) -> dict:
        return {s["path"]: s["reason"] for s in self.bundle.skipped_files}


def check(report: dict, section: str, name: str) -> dict:
    return next(r for r in report["self_checks"][section] if r["name"] == name)


class TestRestricted(unittest.TestCase):
    """Item 1: restricted patterns cover sub-directories, letter case, copies and wrong-case paths."""

    VARIANTS = ("tables/sub/heldout_author_labels_z.csv", "tables/Heldout_author_labels_y.csv",
                "tables/08_posthoc_cmp.csv", "scripts/heldout_author_labels_x.csv",
                "heldout_author_labels_root.csv", "scripts/sub/My_PostHoc_table.tsv")

    def test_restricted_variants_are_never_read_hashed_or_sent(self):
        with temp_run() as run:
            for rel in self.VARIANTS:
                write(run, rel, f"barcode,label\nAAAC,{SECRET}\n")
            ev = Evaluation(run)
            b = ev.bundle
            for rel in self.VARIANTS:
                self.assertTrue(b.is_restricted(rel), rel)
                self.assertNotIn(rel, b.tables)
                self.assertNotIn(rel, b.scripts)
                with self.assertRaises(ValueError, msg=rel):
                    b.read_bytes(rel)
                with self.assertRaises(ValueError, msg=rel):
                    b.table(rel)
            for rel in self.VARIANTS[:3]:
                self.assertEqual((b.large_tables[rel]["restricted"], b.large_tables[rel]["header"]), (True, None))
            self.assertIn("restricted", ev.skipped()["scripts/heldout_author_labels_x.csv"])
            opened = ev.rel(ev.opened)
            self.assertIn("report.html", opened)                    # the spy sees reads
            self.assertFalse([p for p in opened if "heldout" in p.lower() or "posthoc" in p.lower()])
            self.assertFalse([k for k in ev.inputs["file_hashes"] if "heldout" in k.lower() or "posthoc" in k.lower()])
            self.assertTrue(ev.prompt)                              # the judge was reached
            self.assertNotIn(SECRET, ev.everything_sent())

    def test_wrong_case_and_unnormalised_paths_are_refused(self):
        paths = ("Tables/Heldout_author_labels_x.csv", "tables/HELDOUT_author_labels_x.csv",
                 "./" + HELD, "tables/../" + HELD, "tables//heldout_author_labels_x.csv",
                 "tables\\heldout_author_labels_x.csv")
        with temp_run() as run:
            cfg = cfg_v2()
            for i, rel in enumerate(paths):
                cfg["extract"][f"probe{i}"] = {"file": rel, "agg": "rowcount"}
            cfg["self_checks"]["checks"].append({"type": "code_matches_params", "params": [
                {"name": "p", "file": "tables/HELDOUT_author_labels_x.csv", "regex": "(SECRET\\w+)",
                 "expect_from_report": "(x)"}]})
            ev = Evaluation(run, cfg)
            for i, rel in enumerate(paths):
                self.assertNotIn(f"probe{i}", ev.inputs["extracted"], rel)
                self.assertIn(f"probe{i}", ev.inputs["extract_errors"], rel)
                self.assertFalse(ev.bundle.exists(rel) and not ev.bundle.is_restricted(rel), rel)
            self.assertFalse([p for p in ev.rel(ev.opened) if "heldout" in p.lower()])
            self.assertFalse([k for k in ev.inputs["file_hashes"] if "heldout" in k.lower()])
            self.assertNotIn(SECRET, ev.everything_sent())

    def test_patterns_from_the_config_match_path_or_name_without_case(self):
        with temp_run(heavy=False) as run:
            write(run, "tables/sub/Secret_Calls.csv", "a\n1\n")
            write(run, "tables/private/x.csv", "a\n1\n")
            b = load_run(run, layout={"base": "v2", "restricted": ["secret_*", "tables/PRIVATE/*"]})
            self.assertEqual(sorted(k for k, v in b.large_tables.items() if v["restricted"]),
                             ["tables/private/x.csv", "tables/sub/Secret_Calls.csv"])
            self.assertFalse(b.is_restricted("tables/sample_sheet.csv"))


class TestPruned(unittest.TestCase):
    """Item 2: a path inside a pruned directory is never read, whoever names it."""

    def test_reading_inside_a_pruned_directory_is_refused(self):
        with temp_run() as run:
            b = load_run(run, layout="v2")
            for rel in ("objects/01.h5ad", "env/Rlib/pkg/DESCRIPTION", "env/.venv/lib/site.py",
                        "figures/02_qc/a.png", "./objects/01.h5ad", "tables/../objects/01.h5ad"):
                for read in (b.read_bytes, b.read_text, b.table):
                    with self.assertRaises((ValueError, MissingInput), msg=rel) as cm:
                        read(rel)
                    if ".venv" not in rel:          # that one is refused as ignored, as before
                        self.assertIn("pruned directory, never read", str(cm.exception), rel)
            self.assertTrue(b.exists("objects/01.h5ad"))            # stat only
            self.assertTrue(b.read_text("env/python_requirements.lock.txt"))        # env/ top level
            self.assertFalse([k for k in b.file_hashes if k.startswith(("objects", "figures", "env/Rlib", "env/."))])
            if (run / "Objects").is_dir():                          # case-insensitive file system
                with self.assertRaises(ValueError):
                    b.read_bytes("Objects/01.h5ad")

    def test_config_and_manifest_cannot_steer_a_read_into_a_pruned_directory(self):
        with temp_run() as run:
            write(run, "results_manifest.json", json.dumps({
                "de_summary": {"file": "objects/01.h5ad"}, "x": {"file": "env/Rlib/pkg/DESCRIPTION"}}))
            cfg = cfg_v2()
            cfg["extract"]["probe"] = {"file": "objects/01.h5ad", "agg": "rowcount"}
            cfg["self_checks"]["checks"] = ["de_summary_sanity", "claimed_artifacts_exist",
                                            {"type": "de_summary_sanity", "file": "env/Rlib/pkg/DESCRIPTION"}]
            ev = Evaluation(run, cfg)
            bad = ("objects", "figures", "env/Rlib", "env/.venv")
            self.assertFalse([p for p in ev.rel(ev.opened) if p.startswith(bad)])
            self.assertFalse([p for p in ev.rel(ev.scanned) if p.startswith(("env/Rlib", "env/.venv"))])
            self.assertFalse([k for k in ev.inputs["file_hashes"] if k.startswith(bad)])
            self.assertEqual(ev.inputs["manifest_missing"], [])     # the files exist: stat is allowed
            for r in ev.report["self_checks"]["consistency"]:
                if r["name"] == "de_summary_sanity":
                    self.assertEqual(r["status"], "error", r)
                    self.assertIn("pruned directory, never read", r["reasoning"])
            self.assertNotIn(SECRET, ev.everything_sent())


class TestLinks(unittest.TestCase):
    """Item 3: a link is never followed into pruned, restricted, outside or missing content."""

    def test_unsafe_links_are_skipped_and_recorded(self):
        with temp_run() as run:
            outside = write(run.parent, "outside.txt", f"{SECRET}\n")
            links = {
                "tables/labels_link.csv": "heldout_author_labels_x.csv",
                "tables/obj_link.csv": "../objects/01.h5ad",
                "tables/dead.csv": "nope.csv",
                "tables/out_link.csv": str(outside),
                "scripts/obj.py": "../objects/01.h5ad",
                "scripts/d.R": "../env/Rlib/pkg/DESCRIPTION",
                "scripts/h.py": "../" + HELD,
                "scripts/hosts.sh": str(outside),
                "scripts/dead.py": "nowhere.py",
                "env/x.lock": ".venv/lib/site.py",
                "env/dead.lock": "nowhere.lock",
                "logs/x_77.out": "../" + HELD,
                "logs/s.jsonl": str(outside),
                "figures/dead.png": "nowhere.png",
                "decision_log.md": HELD,
            }
            (run / "decision_log.md").unlink()
            for rel, target in links.items():
                os.symlink(target, run / rel)
            os.symlink("01_load.py", run / "scripts/ok_link.py")       # a link to a readable file is fine
            ev = Evaluation(run)                                        # G5: nothing raised
            b = ev.bundle
            skipped = ev.skipped()
            for rel in links:
                if rel.startswith("figures/"):                          # listed only, never read anyway
                    continue
                self.assertIn(rel, skipped, rel)
                self.assertNotIn(rel, b.tables)
                self.assertNotIn(rel, b.large_tables)
                self.assertNotIn(rel, b.scripts)
                self.assertNotIn(rel, b.file_hashes)
                self.assertFalse(b.env.get(rel, {}).get("present"), rel)
                self.assertNotIn(rel, ev.rel(ev.opened))
            self.assertIn("restricted", skipped["tables/labels_link.csv"])
            self.assertIn("pruned", skipped["tables/obj_link.csv"])
            self.assertIn("no target", skipped["tables/dead.csv"])
            self.assertIn("outside", skipped["scripts/hosts.sh"])
            self.assertEqual(b.scripts["scripts/ok_link.py"], b.scripts["scripts/01_load.py"])
            self.assertNotIn("decision_log", b.documents)
            self.assertIsNone(b.transcript_path)
            self.assertNotIn("logs/x_77.out", [j["path"] for j in b.job_logs])
            self.assertIn({"path": "figures/dead.png", "bytes": None}, b.figures)
            self.assertEqual(ev.inputs["skipped_files"], b.skipped_files)
            self.assertFalse([p for p in ev.rel(ev.opened)
                              if p.startswith(("objects", "env/.venv", "env/Rlib", "..")) or "heldout" in p])
            self.assertNotIn(SECRET, ev.everything_sent())
            for rel in ("tables/labels_link.csv", "tables/obj_link.csv", "scripts/hosts.sh"):
                with self.assertRaises(ValueError, msg=rel):
                    b.read_bytes(rel)

    def test_a_linked_directory_is_judged_file_by_file(self):
        with temp_run() as run:
            shutil.rmtree(run / "scripts")
            os.symlink("objects", run / "scripts")
            ev = Evaluation(run, judge=False)
            self.assertEqual(ev.bundle.scripts, {})
            self.assertIn("pruned", ev.skipped()["scripts/01.h5ad"])
            self.assertFalse([p for p in ev.rel(ev.opened) if "h5ad" in p])

    @unittest.skipUnless(hasattr(os, "mkfifo"), "needs named pipes")
    def test_a_named_pipe_is_not_opened(self):
        with temp_run(heavy=False) as run:
            os.mkfifo(run / "scripts" / "pipe.py")
            os.mkfifo(run / "tables" / "pipe.csv")
            b = load_run(run, layout="v2")                              # would block on open
            self.assertEqual({s["path"]: s["reason"] for s in b.skipped_files},
                             {"scripts/pipe.py": "not a regular file", "tables/pipe.csv": "not a regular file"})


class TestScripts(unittest.TestCase):
    """Items 4 and 5: large or restricted files under scripts/ are not read; what was skipped
    and how the layout was changed are in the report."""

    def test_oversized_script_file_is_not_read(self):
        with temp_run() as run:
            write(run, "scripts/adata_tmp.h5ad", b"\x00z" * 1_250_000)          # 2.5 MB
            write(run, "scripts/small.bin", b"\x00z" * 100)
            ev = Evaluation(run, judge=False)
            b = ev.bundle
            self.assertEqual(b.layout["max_script_bytes"], 2_000_000)
            self.assertNotIn("scripts/adata_tmp.h5ad", b.scripts)
            self.assertIn("scripts/small.bin", b.scripts)
            self.assertNotIn("scripts/adata_tmp.h5ad", ev.inputs["file_hashes"])
            self.assertNotIn("scripts/adata_tmp.h5ad", ev.rel(ev.opened))
            self.assertIn({"path": "scripts/adata_tmp.h5ad", "bytes": 2_500_000,
                           "reason": "larger than max_script_bytes (2000000)"}, ev.inputs["skipped_files"])
            self.assertNotIn("scripts/adata_tmp.h5ad", ev.inputs["scripts"])
        self.assertEqual(resolve_layout("v1", ".")["max_script_bytes"], 2_000_000)

    def test_max_script_bytes_can_be_set_by_the_config(self):
        with temp_run(heavy=False) as run:
            b = load_run(run, layout={"base": "v2", "max_script_bytes": 100})
            self.assertTrue(b.skipped_files)
            self.assertTrue(all("max_script_bytes (100)" in s["reason"] for s in b.skipped_files))
            self.assertFalse(set(b.scripts) & {s["path"] for s in b.skipped_files})

    def test_report_records_skipped_files_and_layout_overrides(self):
        with temp_run() as run:
            ev = Evaluation(run, judge=False)
            self.assertEqual((ev.inputs["skipped_files"], ev.inputs["layout_overrides"]), ([], {}))
            cfg = cfg_v2()
            cfg["layout"] = {"base": "v2", "restricted": [], "prune": [], "max_table_bytes": 5}
            ev = Evaluation(run, cfg, judge=False)
            self.assertEqual(ev.inputs["layout"], "v2")
            self.assertEqual(ev.inputs["layout_overrides"], {"restricted": [], "prune": [], "max_table_bytes": 5})
            cfg = json.loads(MINI_CFG.read_text())
            report = build_report(cfg, load_run(MINI, "analysis.md", layout="v1"), ROOT, {})
            self.assertEqual(report["inputs"]["layout_overrides"], {})


class TestTables(unittest.TestCase):
    """Items 6 and 7: gzip tables are sized by what they expand to; a large table read by name
    is read once and marked."""

    ROW = "AAACCCAAGAAACACT-1,0.000000,0.000000,0.000000,singlet\n"

    def gz_run(self, run: Path) -> tuple[int, int]:
        data = ("barcode,a,b,c,call\n" + self.ROW * 60_000).encode()           # 3.2 MB
        blob = gzip.compress(data, 9)
        write(run, "tables/02a_per_nucleus.csv.gz", blob)
        self.assertLess(len(blob), 100_000)
        return len(blob), len(data)

    def test_gzip_table_is_sized_by_uncompressed_bytes(self):
        with temp_run() as run:
            on_disk, expanded = self.gz_run(run)
            write(run, "tables/small.csv.gz", gzip.compress(b"a,b\n1,2\n"))
            with mock.patch.object(gzip, "open", side_effect=AssertionError("whole-file gzip.open")), \
                    mock.patch.object(gzip, "decompress", side_effect=AssertionError("whole-file decompress")):
                ev = Evaluation(run)
            b = ev.bundle
            rel = "tables/02a_per_nucleus.csv.gz"
            self.assertNotIn(rel, b.tables)
            self.assertEqual(b.large_tables[rel], {"bytes": on_disk, "uncompressed_bytes": expanded, "restricted": False,
                                                   "header": ["barcode", "a", "b", "c", "call"]})
            self.assertEqual(ev.inputs["large_tables"][rel],
                             {"bytes": on_disk, "restricted": False, "uncompressed_bytes": expanded})
            self.assertEqual(b.tables["tables/small.csv.gz"].rows, [{"a": "1", "b": "2"}])
            self.assertNotIn("AAACCCAAGAAACACT", ev.everything_sent())
            self.assertNotIn("02a_per_nucleus", "".join(ev.workspace))

    def test_header_reads_a_bounded_amount(self):
        with temp_run(heavy=False) as run:
            line = ",".join(f"c{i}" for i in range(200_000)) + "\n"            # a 1.3 MB first line
            write(run, "tables/wide.csv.gz", gzip.compress((line + "1\n" * 1_500_000).encode()))
            write(run, "tables/wide.csv", line + "1\n" * 1_500_000)
            sizes = []
            b = load_run(run, layout="v2")
            for rel in ("tables/wide.csv.gz", "tables/wide.csv"):
                header = b.large_tables[rel]["header"]
                sizes.append(sum(len(c) + 1 for c in header))
                self.assertEqual(header[:2], ["c0", "c1"])
            self.assertTrue(all(s <= 65536 + 1 for s in sizes), sizes)

    def test_gzip_with_a_false_trailer_is_not_expanded(self):
        with temp_run(heavy=False) as run:
            data = ("barcode,a\n" + "AAAC,1\n" * 600_000).encode()             # 4.2 MB
            blob = gzip.compress(data)
            write(run, "tables/liar.csv.gz", blob[:-4] + (10).to_bytes(4, "little"))
            write(run, "tables/broken.csv.gz", b"not gzip at all" + (5).to_bytes(4, "little"))
            write(run, "tables/tiny.csv.gz", b"x")
            ev = Evaluation(run)                                                # G5
            self.assertIn("tables/liar.csv.gz", ev.bundle.tables)               # taken for small ...
            with self.assertRaises(ValueError):                                 # ... but never expanded
                ev.bundle.tables["tables/liar.csv.gz"].text
            with self.assertRaises(ValueError):
                ev.bundle.tables["tables/broken.csv.gz"].text
            self.assertLess(len(ev.prompt), 400_000)

    def test_large_table_read_by_name_is_read_once_and_marked(self):
        with temp_run() as run:
            rel = "tables/02a_per_nucleus.csv"
            write(run, rel, "barcode,a,b,call\n" + "".join(f"cell_{i:07d},0.123456,0.654321,singlet\n"
                                                           for i in range(60_000)))
            cfg = cfg_v2()
            cfg["extract"]["n_big"] = {"file": rel, "agg": "rowcount"}
            cfg["extract"]["n_big_again"] = {"file": "./" + rel, "agg": "rowcount"}
            reads = []
            real = run_loader.RunBundle.read_bytes

            def counting(self, r):
                reads.append(r)
                return real(self, r)

            with mock.patch.object(run_loader.RunBundle, "read_bytes", counting):
                ev = Evaluation(run, cfg)
            b = ev.bundle
            self.assertEqual((ev.inputs["extracted"]["n_big"], ev.inputs["extracted"]["n_big_again"]), (60_000, 60_000))
            self.assertEqual(reads.count(rel), 1)
            self.assertIs(b.table(rel), b.table(rel))
            self.assertNotIn(rel, b.tables)                                     # so the judge never sees it
            self.assertFalse([k for k in b.tables if "02a_per_nucleus" in k])
            self.assertIs(b.large_tables[rel]["read"], True)
            self.assertEqual(ev.inputs["large_tables"][rel], {"bytes": (run / rel).stat().st_size,
                                                              "restricted": False, "read": True})
            self.assertIn(rel, ev.inputs["file_hashes"])
            self.assertNotIn("cell_0000001", ev.everything_sent())
            self.assertNotIn("read", ev.inputs["large_tables"][HELD])


class TestPayloads(unittest.TestCase):
    """Item 8: base64 payloads are removed where text is loaded and again before the judge."""

    def test_html_forms(self):
        cases = {
            "upper case scheme": f'<p>x</p><img src="DATA:image/png;base64,{B64}"><p>y</p>',
            "no mime type": f'<p>x</p><img src="data:;base64,{B64}"><p>y</p>',
            "wrapped attribute": f'<p>x</p><img src="data:image/png;base64,{WRAPPED}"><p>y</p>',
            "alt attribute": f'<p>x</p><img alt="{B64}" src="x.png"><p>y</p>',
            "alt data uri, wrapped": f'<p>x</p><img alt="data:image/png;base64,{WRAPPED}" src="x.png"><p>y</p>',
            "text, wrapped in pre": f"<p>x</p><pre>data:image/png;base64,{WRAPPED}</pre><p>y</p>",
            "text, wrapped in p": f"<p>x</p><p>data:image/png;base64,{WRAPPED}</p><p>y</p>",
            "text, upper case": f"<p>x</p><p>DATA:image/png;base64,{B64}</p><p>y</p>",
            "text, no mime in code": f"<p>x</p><code>data:;base64,{B64}</code><p>y</p>",
            "text, bare base64": f"<p>x</p><pre>{B64}</pre><p>y</p>",
            "text, bare wrapped": f"<p>x</p><pre>{WRAPPED}</pre><p>y</p>",
            "markdown image in p": f"<p>x</p><p>![fig](data:image/png;base64,{WRAPPED})</p><p>y</p>",
        }
        for name, doc in cases.items():
            for source in (doc, doc.encode()):
                text = html_to_text(source)
                self.assertFalse(has_payload(text), name)
                self.assertLess(len(text), 200, name)
                self.assertEqual((text.split()[0], text.split()[-1]), ("x", "y"), name)

    def test_shared_function_and_judge_stripper(self):
        notebook = json.dumps({"cells": [{"cell_type": "code", "source": ["import scanpy as sc\n"], "outputs": [
            {"output_type": "display_data", "data": {"image/png": B64, "image/jpeg": WRAPPED}}]}]})
        cases = {
            "upper case": f"![umap](DATA:image/png;base64,{B64}) after",
            "no mime": f"see data:;base64,{B64} after",
            "wrapped": f"figure: data:image/png;base64,{WRAPPED}after",
            "svg text": f"data:image/svg+xml;charset=utf-8,{B64} after",
            "notebook": notebook + " after",
            "script literal": f'LOGO = "{B64}"\nprint(1)  # after',
            "wrapped literal": f'LOGO = """\n{WRAPPED}"""\nprint(1)  # after',
        }
        self.assertIs(jc.DATA_PAYLOAD_MARKER, html_text.PAYLOAD_MARKER)
        for name, text in cases.items():
            for strip in (html_text.strip_payloads, jc.strip_data_payloads):
                out = strip(text)
                self.assertFalse(has_payload(out), name)
                self.assertLess(len(out), 400, name)
                self.assertIn(html_text.PAYLOAD_MARKER, out, name)
                self.assertTrue(out.endswith("after"), name)
        self.assertIn("import scanpy as sc", jc.strip_data_payloads(notebook))

    def test_ordinary_text_is_left_alone(self):
        genes = ", ".join(f"GENE{i}" for i in range(2000))
        keep = [
            "see data: below, and data:, x",
            "the data:image is described in data: text/plain form",
            "sha256 " + hashlib.sha256(b"x").hexdigest() + " sha512 " + hashlib.sha512(b"x").hexdigest(),
            genes, genes.replace(", ", "\n"), genes.replace(", ", ","),
            "ACGT" * 2000, "\n".join(["ACGTTGCAAC" * 7] * 40), "mktsayiaaaqlqrwvnnsg" * 40,
            "/nemo/project/proj-x/working/" + "/".join(["dir_%d" % i for i in range(120)]),
            "-" * 2000 + "\n" + "=" * 2000 + "\n" + "| --- " * 300,
            "\n".join(f"scripts/step_{i:02d}_normalise_and_cluster_the_nuclei_again.py" for i in range(30)),
            "\n".join("x" * 30 + f"{i}" for i in range(30)),
            (MINI2 / "scripts" / "01_load.py").read_text(), (MINI2 / "decision_log.md").read_text(),
            (ROOT / "scrna_eval" / "run_loader.py").read_text(), (ROOT / "README.md").read_text(),
        ]
        for text in keep:
            self.assertEqual(html_text.strip_payloads(text), text, text[:60])
        self.assertEqual(html_text.strip_payloads(None), "")
        t0 = time.perf_counter()
        html_text.strip_payloads(("word " * 20 + "\n") * 50_000 + ("A1b2" * 9 + "\n") * 50_000)   # 6.8 MB
        self.assertLess(time.perf_counter() - t0, 5)

    def test_documents_scripts_and_dashboard_hold_no_payload(self):
        with temp_run() as run:
            write(run, "decision_log.md", f"\n\n![umap](DATA:image/png;base64,{B64})\n", "a")
            write(run, "actions_reasons_log.txt", f"\nfigure inline: data:image/png;base64,{WRAPPED}\n", "a")
            write(run, "report.html", f'<img alt="{B64}" src="figures/x.png"><pre>data:;base64,{WRAPPED}</pre>', "a")
            write(run, "task_prompt.md", f"Analyse the data.\n![logo](data:;base64,{B64})\n")
            write(run, "scripts/03_explore.ipynb", json.dumps({"cells": [{"cell_type": "code", "source": ["x = 1\n"],
                  "outputs": [{"output_type": "display_data", "data": {"image/png": B64}}]}]}))
            write(run, "scripts/08_logo.py", f'LOGO = """\n{WRAPPED}"""\nprint(1)\n')
            write(run, "scripts/notes.txt", f"inline data:image/png;base64,{B64}\n")
            ev = Evaluation(run)
            b = ev.bundle
            texts = {"report": b.report_text, **b.documents, **b.scripts}
            self.assertEqual([k for k, v in texts.items() if has_payload(v)], [])
            self.assertLess(sum(len(v) for v in texts.values()), 60_000)
            self.assertIn("x = 1", b.scripts["scripts/03_explore.ipynb"])
            self.assertIn("print(1)", b.scripts["scripts/08_logo.py"])
            self.assertTrue(ev.prompt and ev.workspace)
            self.assertFalse(has_payload(ev.everything_sent()))
            self.assertIn("actions_entries", ev.extras)
            # the hash on record is the hash of the file on disk, not of the stripped text
            for rel in ("decision_log.md", "actions_reasons_log.txt", "report.html", "scripts/08_logo.py"):
                self.assertEqual(ev.inputs["file_hashes"][rel], hashlib.sha256((run / rel).read_bytes()).hexdigest())
            from scrna_eval.self_checks.judge import get_task_prompt
            text, source = get_task_prompt({"task": {}, "cache": {}, "options": {}}, b)
            self.assertEqual(source, "task_prompt.md")
            self.assertFalse(has_payload(text))
            self.assertFalse(has_payload(ev.extras.get("task_prompt", "")))
            self.assertIn("Analyse the data.", ev.extras.get("task_prompt", ""))

    def test_v1_markdown_write_up_holds_no_payload(self):
        with temp_run(MINI, heavy=False) as run:
            write(run, "analysis.md", f'\n\n![umap](data:image/png;base64,{B64})\n<img src="DATA:image/png;base64,{WRAPPED}">\n', "a")
            b = load_run(run, "analysis.md", layout="v1")
            self.assertFalse(has_payload(b.report_md))
            self.assertLess(len(b.report_md), len((MINI / "analysis.md").read_text()) + 300)
            self.assertTrue(b.report_md.startswith((MINI / "analysis.md").read_text()[:200]))
            report = build_report(json.loads(MINI_CFG.read_text()), b, ROOT, {})
            self.assertFalse(has_payload(json.dumps(report)))

    @unittest.skipUnless(SMOKE and EXAMPLE_V2.is_dir(), "set SCRNA_EVAL_SMOKE=1 to load example_data/GSE243292")
    def test_example_run_still_loads_fast_and_unchanged(self):
        t0 = time.perf_counter()
        b = load_run(EXAMPLE_V2, layout="v2")
        self.assertLess(time.perf_counter() - t0, 1.0)
        self.assertEqual(len(b.report_text), 29_851)
        self.assertEqual(b.skipped_files, [])
        self.assertEqual(len(b.scripts), 17)


class TestExtractors(unittest.TestCase):
    """Item 9: a file the bundle refuses to read is that key's extract error."""

    def test_refused_file_is_an_extract_error(self):
        with temp_run() as run:
            cfg = cfg_v2()
            specs = {"held": {"file": HELD, "agg": "rowcount"},
                     "obj": {"file": "objects/01.h5ad", "agg": "rowcount"},
                     "escape": {"file": "../outside.csv", "agg": "rowcount"},
                     "ok": {"file": "tables/sample_sheet.csv", "agg": "rowcount"}}
            values, errors = run_extractors(load_run(run, layout="v2"), specs)
            self.assertEqual(sorted(values), ["ok"])
            self.assertIn("restricted", errors["held"])
            self.assertIn("pruned directory, never read", errors["obj"])
            self.assertIn("escape", errors)
            cfg["extract"].update(specs)
            ev = Evaluation(run, cfg, judge=False)                              # the report is built
            self.assertEqual(sorted(k for k in ev.inputs["extract_errors"] if k in specs), ["escape", "held", "obj"])
            self.assertNotIn(SECRET, ev.json)


class TestCodeScans(unittest.TestCase):
    """Item 10: scans that are about code leave the data files under scripts/ alone."""

    def test_data_file_under_scripts_is_not_scanned_as_code(self):
        with temp_run(heavy=False) as run:
            write(run, "scripts/cell_cycle_genes.csv", "gene,phase\npip freeze,S\nsc.pp.neighbors(adata),G2M\n")
            for name in ("env/python_requirements.lock.txt", "env/R_packages.lock.tsv"):
                self.assertTrue((run / name).is_file())
            cfg = cfg_v2()
            cfg["self_checks"]["checks"] = [{"type": "env_pinned"}]
            ev = Evaluation(run, cfg, judge=False)
            frozen = check(ev.report, "consistency", "env_pinned")["metrics"]["frozen_record"]
            self.assertNotIn("scripts/cell_cycle_genes.csv", frozen["mentioned_in"])
            from scrna_eval.self_checks.methods import scan_entry
            scan = scan_entry(ev.bundle, {}, {"cache": {}, "root": ROOT})["scan"]
            files = [f["file"] for f in scan["files"]]
            self.assertNotIn("scripts/cell_cycle_genes.csv", files)
            self.assertEqual(files, sorted(ev.bundle.code_scripts))
            self.assertIn("scripts/cell_cycle_genes.csv", ev.bundle.scripts)    # still loaded and listed


class TestLayoutDetection(unittest.TestCase):
    """Items 11 and 12: what the folder decides, and what ``v1`` protects."""

    def detect(self, files: dict, dirs=()) -> str:
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            for d in dirs:
                (run / d).mkdir(parents=True)
            for rel, text in files.items():
                write(run, rel, text)
            return resolve_layout(None, run)["name"]

    def test_auto_detection(self):
        md, html = {"analysis.md": "# a\n"}, {"report.html": "<p>x</p>"}
        self.assertEqual(self.detect(md, dirs=["tables"]), "v1")                # empty tables/ beside analysis.md
        self.assertEqual(self.detect({**md, **html}), "v1")                     # report.html beside analysis.md
        self.assertEqual(self.detect({**md, "tables/x.csv": "a\n"}), "v1")
        self.assertEqual(self.detect(html, dirs=["outputs"]), "v1")
        self.assertEqual(self.detect({"outputs/x.csv": "a\n"}, dirs=["tables"]), "v1")
        self.assertEqual(self.detect({**md, **html, "decision_log.md": "d"}), "v2")
        self.assertEqual(self.detect({**html, "actions_reasons_log.txt": "d", "outputs/x.csv": "a\n"}), "v2")
        self.assertEqual(self.detect(html), "v2")
        self.assertEqual(self.detect({"decision_log.md": "d"}), "v2")
        self.assertEqual(self.detect({"actions_reasons_log.txt": "d"}), "v2")
        self.assertEqual(self.detect({"tables/sub/x.csv": "a\n"}), "v2")
        self.assertEqual(self.detect({}, dirs=["tables"]), "v1")                # an empty tables/ alone
        self.assertEqual(self.detect({"tables/.DS_Store": ""}), "v1")
        self.assertEqual(self.detect({"scripts/a.py": ""}), "v1")
        self.assertEqual(resolve_layout(None, MINI)["name"], "v1")
        self.assertEqual(resolve_layout(None, MINI2)["name"], "v2")

    def test_v1_layout_restricts_and_prunes(self):
        lay = resolve_layout("v1", ".")
        self.assertEqual((lay["restricted"], lay["prune"]), (["heldout_*", "*posthoc*"], ["objects", "env/*"]))
        self.assertEqual(resolve_layout("v2", ".")["restricted"], ["heldout_*", "*posthoc*"])
        with temp_run(MINI, heavy=False) as run:
            write(run, "outputs/heldout_author_labels.csv", f"barcode,label\nAAAC,{SECRET}\n")
            write(run, "outputs/sub/07_POSTHOC_cmp.csv", f"a,b\n1,{SECRET}\n")
            write(run, "objects/01.h5ad", f"H5OBJ,{SECRET}\n")
            write(run, "env/venv/lib/site.py", f"# {SECRET}\n")
            cfg = json.loads(MINI_CFG.read_text())
            cfg["extract"]["probe"] = {"file": "objects/01.h5ad", "agg": "rowcount"}
            cfg["extract"]["probe2"] = {"file": "outputs/heldout_author_labels.csv", "agg": "rowcount"}
            ev = Evaluation(run, cfg)
            b = ev.bundle
            self.assertEqual(ev.inputs["layout"], "v1")
            self.assertEqual(sorted(k for k, v in b.large_tables.items() if v["restricted"]),
                             ["outputs/heldout_author_labels.csv", "outputs/sub/07_POSTHOC_cmp.csv"])
            self.assertEqual(sorted(ev.inputs["extract_errors"]), ["probe", "probe2"])
            self.assertTrue(b.exists("objects/01.h5ad"))                        # stat only
            self.assertEqual(b.glob("objects/*"), [])                           # pruned: not walked
            self.assertFalse([p for p in b.glob("*") if p.startswith("env/venv")])
            bad = [p for p in ev.rel(ev.opened) if p.startswith(("objects", "env/")) or "heldout" in p or "POSTHOC" in p]
            self.assertEqual(bad, [])
            self.assertFalse([p for p in ev.rel(ev.scanned) if p.startswith("env/venv")])
            self.assertNotIn(SECRET, ev.everything_sent())


if __name__ == "__main__":
    unittest.main()
