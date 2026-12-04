"""Write provenance.json for one decision record folder (spec 9.4, contract C16).

Usage: python3 write_provenance.py <record folder> <json file with extra fields>
Hashes every file under request/ and response/, decision.tsv, label_to_class.tsv (if present)
and DECISION.md, and records the brief the decision was made from.
"""

import datetime
import hashlib
import json
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parents[2]
BRIEF = PKG / "docs/prompts/dispatched/1957-a13-label-to-class-tables.md"


def h(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    folder = Path(sys.argv[1]).resolve()
    extra = json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv) > 2 else {}
    files = {}
    for sub in ("request", "response"):
        for p in sorted((folder / sub).rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                files[str(p.relative_to(folder))] = h(p)
    for name in ("decision.tsv", "label_to_class.tsv", "DECISION.md"):
        if (folder / name).exists():
            files[name] = h(folder / name)
    prov = {
        "status": "proposed",
        "record": str(folder.relative_to(PKG)),
        "made_by": {
            "agent": "A13 (label-to-class tables)",
            "model": "Claude Opus 5.5 (anthropic/claude-opus-5-5)",
            "harness": "OpenCode",
            "orchestrating_session": "ses_e2fcd48cbffePcRb3ZwQo0Jd83",
        },
        "made_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "accepted_by": None,
        "accepted_at": None,
        "brief": {"path": str(BRIEF.relative_to(PKG)), "sha256": h(BRIEF)},
        "cell_ontology": {
            "release": "cl/releases/2026-06-08",
            "file": "cl-basic.obo",
            "url": "http://purl.obolibrary.org/obo/cl/releases/2026-06-08/cl-basic.obo",
            "sha256": "73996c6349283e7a8cbd8183367a1cb810d0077e9c291ae0c72bd31e869f8c1c",
            "parser": "celltype-ontology-mapper 0.2.2 (worktree commit 09e2c611), load_ontology, imported read-only",
        },
        "files_sha256": files,
    }
    old = folder / "provenance.json"
    if old.exists():
        prev = json.loads(old.read_text())
        prov["made_at"] = prev.get("made_at", prov["made_at"])
        prov["updated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    prov.update(extra)
    (folder / "provenance.json").write_text(json.dumps(prov, indent=2) + "\n")
    print(f"wrote {folder / 'provenance.json'} ({len(files)} files hashed)")


if __name__ == "__main__":
    main()
