"""The asset board: one self-contained HTML page with the board data inlined."""

from __future__ import annotations

import json
from typing import Any

from asset_research.model import Dataset
from asset_research.paths import TEMPLATES_DIR
from asset_research.render.pieces import PiecesRenderer
from asset_research.render.world import WorldRenderer

PLACEHOLDER = "__BOARD_DATA__"


def board_data(ds: Dataset) -> dict[str, Any]:
    data = PiecesRenderer(ds).board_data()
    data["world"] = WorldRenderer(ds).board_data()
    return data


def board_html(ds: Dataset) -> str:
    template = (TEMPLATES_DIR / "board.html").read_text(encoding="utf-8")
    if template.count(PLACEHOLDER) != 1:
        raise ValueError(f"templates/board.html must contain {PLACEHOLDER} exactly once")
    # "</" is escaped so text in the data can't close the <script> element.
    payload = json.dumps(board_data(ds), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return template.replace(PLACEHOLDER, payload)
