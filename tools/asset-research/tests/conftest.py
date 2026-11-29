import json
import shutil
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from asset_research.model import Dataset, load
from asset_research.paths import DATA_DIR, SCHEMA_DIR, find_repo_root

REPO = find_repo_root(Path(__file__).parent)


@pytest.fixture(scope="session")
def root() -> Path:
    return REPO


@pytest.fixture(scope="session")
def ds(root: Path) -> Dataset:
    return load(root)


@pytest.fixture
def scratch_root(tmp_path: Path) -> Path:
    """A throwaway copy of the data and schemas, safe to break."""
    shutil.copytree(REPO / DATA_DIR, tmp_path / DATA_DIR)
    shutil.copytree(REPO / SCHEMA_DIR, tmp_path / SCHEMA_DIR)
    return tmp_path


@pytest.fixture
def edit(scratch_root: Path) -> Callable[[str, Callable[[dict[str, Any]], None]], Path]:
    """``edit("pieces/picks.json", fn)`` applies ``fn`` to that file's JSON in the scratch copy."""

    def _edit(rel: str, fn: Callable[[dict[str, Any]], None]) -> Path:
        path = scratch_root / DATA_DIR / rel
        doc = json.loads(path.read_text(encoding="utf-8"))
        fn(doc)
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return scratch_root

    return _edit
