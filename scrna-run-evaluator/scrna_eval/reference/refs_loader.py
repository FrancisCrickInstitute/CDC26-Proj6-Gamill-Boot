"""Part 2 reference loader (stub for the first round).

Resolves ``reference.dir`` and reports why Part 2 did not run. It only checks whether the
directory and ``paper.md`` exist; it reads nothing inside ``refs/``. WP6 replaces this with
``load_reference(dir) -> ReferenceBundle``.
"""
from __future__ import annotations

from pathlib import Path


def resolve_reference_dir(ref_cfg: dict, root: Path, refs_root: Path | None = None) -> Path:
    """``reference.dir`` relative to the evaluator root; with ``refs_root`` (CLI ``--refs``), the
    directory's last component is looked up under ``refs_root`` instead."""
    d = Path(ref_cfg["dir"])
    if refs_root is not None:
        return Path(refs_root) / d.name
    return d if d.is_absolute() else Path(root) / d


def reference_status(cfg: dict, root: Path, refs_root: Path | None = None,
                     disabled: bool = False) -> dict:
    """-> ``{"status": "skipped", "reason": ...}`` (the only outcome in the first round)."""
    if disabled:
        return {"status": "skipped", "reason": "disabled by --no-reference"}
    ref_cfg = cfg.get("reference")
    if not isinstance(ref_cfg, dict) or not ref_cfg.get("dir"):
        return {"status": "skipped", "reason": "no reference block in config"}
    ref_dir = resolve_reference_dir(ref_cfg, root, refs_root)
    shown = ref_cfg["dir"].rstrip("/") + "/" if refs_root is None else str(ref_dir).rstrip("/") + "/"
    if not ref_dir.is_dir():
        return {"status": "skipped", "reason": f"no reference directory {shown}"}
    if not (ref_dir / "paper.md").is_file():
        return {"status": "skipped", "reason": f"no paper.md in reference directory {shown}"}
    return {"status": "skipped", "reason": "Part 2 not implemented"}
