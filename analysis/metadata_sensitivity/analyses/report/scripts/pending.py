"""Write the placeholder of a section whose script is missing or whose analysis is still running.
Usage: python pending.py <analysis key, e.g. B4>"""
import sys

from rcommon import ANALYSES_META, Values, frag, pending_block

key = sys.argv[1]
sec = ANALYSES_META[key]["section"]
frag(f"s{sec}_body", pending_block(key))
Values(f"s{sec}").write()
from rcommon import build_root  # noqa: E402
(build_root() / "status").mkdir(parents=True, exist_ok=True)
(build_root() / "status" / f"{key}.pending").write_text("pending\n")
