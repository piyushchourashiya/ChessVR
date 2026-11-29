"""Where the data lives and where the generated files go, relative to the repo root."""

from __future__ import annotations

import os
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = PACKAGE_DIR / "templates"

# Relative to the repo root.
DATA_DIR = Path("data/asset-research")
SCHEMA_DIR = Path("data/schema")
LINKCHECK_CSV = DATA_DIR / "linkcheck.csv"

# Generated outputs, relative to the repo root.
PIECES_DOCS = Path("docs/piece-clips/assets")
WORLD_DOCS = Path("docs/game-assets")
BOARD_HTML = Path("tools/asset-research/board/chessvr-asset-board.html")


class RepoNotFound(RuntimeError):
    pass


def find_repo_root(start: Path | None = None) -> Path:
    """The nearest folder at or above ``start`` that holds ``data/asset-research``.

    ``CHESSVR_ROOT`` overrides the search.
    """
    env = os.environ.get("CHESSVR_ROOT")
    if env:
        return Path(env).resolve()
    here = (start or Path.cwd()).resolve()
    for d in (here, *here.parents):
        if (d / DATA_DIR).is_dir():
            return d
    # Fall back to the checkout this package was installed from (pip install -e).
    for d in PACKAGE_DIR.parents:
        if (d / DATA_DIR).is_dir():
            return d
    raise RepoNotFound(f"Can't find {DATA_DIR} above {here}. Run from inside the ChessVR repo or set CHESSVR_ROOT.")
