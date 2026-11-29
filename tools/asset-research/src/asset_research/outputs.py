"""Every generated file, rendered in memory, and the build / check operations on them."""

from __future__ import annotations

import difflib
from dataclasses import dataclass
from pathlib import Path

from asset_research.model import Dataset
from asset_research.paths import BOARD_HTML, PIECES_DOCS, WORLD_DOCS
from asset_research.render.board import board_html
from asset_research.render.pieces import PiecesRenderer
from asset_research.render.world import WorldRenderer


def render_all(ds: Dataset) -> dict[Path, str]:
    """``{repo-relative path: file contents}`` for every generated file."""
    pieces, world = PiecesRenderer(ds), WorldRenderer(ds)
    out: dict[Path, str] = {PIECES_DOCS / "README.md": pieces.readme()}
    for civ in ds.civs:
        out[PIECES_DOCS / f"{civ['id']}.md"] = pieces.civ_doc(civ)
    out[WORLD_DOCS / "README.md"] = world.readme()
    for civ in ds.civs:
        out[WORLD_DOCS / f"{civ['id']}.md"] = world.civ_doc(civ)
    out[BOARD_HTML] = board_html(ds)
    return out


def write_all(files: dict[Path, str], out_root: Path) -> list[Path]:
    """Write the files under ``out_root``. Returns the paths whose contents changed."""
    changed = []
    for rel, text in files.items():
        path = out_root / rel
        if path.is_file() and path.read_text(encoding="utf-8") == text:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        changed.append(rel)
    return changed


@dataclass
class Drift:
    path: Path
    diff: str  # unified diff, empty when the file is missing


def check_all(files: dict[Path, str], root: Path, context: int = 2) -> list[Drift]:
    """Files under ``root`` that differ from what the data renders to."""
    drift = []
    for rel, want in files.items():
        path = root / rel
        if not path.is_file():
            drift.append(Drift(rel, ""))
            continue
        have = path.read_text(encoding="utf-8")
        if have != want:
            diff = difflib.unified_diff(
                have.splitlines(keepends=True),
                want.splitlines(keepends=True),
                fromfile=f"{rel} (committed)",
                tofile=f"{rel} (from data)",
                n=context,
            )
            drift.append(Drift(rel, "".join(diff)))
    return drift
