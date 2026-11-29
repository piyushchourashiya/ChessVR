"""Cross-file rules that JSON Schema can't express. See data/README.md, "Rules beyond the schema"."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from asset_research.model import Dataset, pairs
from asset_research.paths import DATA_DIR
from asset_research.render.pieces import BLOCKS
from asset_research.render.pieces import STATUS_LABEL as PIECE_STATUS
from asset_research.render.world import STATUS_LABEL as WORLD_STATUS

PICKS = (DATA_DIR / "pieces/picks.json").as_posix()
ITEMS = (DATA_DIR / "world/items.json").as_posix()
CATALOGUES = f"{(DATA_DIR / 'pieces/assets.json').as_posix()} + {(DATA_DIR / 'world/assets.json').as_posix()}"
CHECKS = {"seen", "listing", "unverified"}


@dataclass(frozen=True)
class Problem:
    file: str
    where: str
    message: str
    warning: bool = False

    def __str__(self) -> str:
        kind = "warning" if self.warning else "error"
        return f"{kind}: {self.file}: {self.where}: {self.message}"


def validate(ds: Dataset) -> list[Problem]:
    """Every problem found, errors first. An empty list means the data is good."""
    out: list[Problem] = []
    out += _catalogues(ds)
    out += _pieces(ds)
    out += _world(ds)
    if not errors(out):
        out += _templates(ds)
    return sorted(out, key=lambda p: p.warning)


def _templates(ds: Dataset) -> list[Problem]:
    """The doc templates name some assets directly (e.g. the shared-picks table). Those must exist."""
    from asset_research.outputs import render_all

    try:
        render_all(ds)
    except KeyError as e:
        return [
            Problem(
                "tools/asset-research/src/asset_research/render",
                "doc template",
                f"refers to asset id {e.args[0]!r}, which isn't in either catalogue",
            )
        ]
    return []


def errors(problems: list[Problem]) -> list[Problem]:
    return [p for p in problems if not p.warning]


def _catalogues(ds: Dataset) -> list[Problem]:
    out = []
    for aid in sorted(set(ds.pieces.assets) & set(ds.world.assets)):
        out.append(Problem(CATALOGUES, aid, "asset id is in both catalogues; ids must be unique across them"))
    for name, cat in (("pieces", ds.pieces.assets), ("world", ds.world.assets)):
        f = (DATA_DIR / name / "assets.json").as_posix()
        for aid, a in cat.items():
            if a.get("check") not in CHECKS:
                out.append(Problem(f, aid, f"check must be one of {sorted(CHECKS)}, got {a.get('check')!r}"))
    return out


def _pieces(ds: Dataset) -> list[Problem]:
    out = []
    civ_ids = [c["id"] for c in ds.civs]
    for p in ds.pieces.picks:
        where = f"{p['civ']}.{p['piece']}"
        if p["civ"] not in civ_ids:
            out.append(Problem(PICKS, where, f"unknown civ {p['civ']!r} (not in civs.json)"))
        if p["piece"] not in ds.piece_types:
            out.append(Problem(PICKS, where, f"unknown piece {p['piece']!r} (not in civs.json)"))
        if p["model"]["status"] not in PIECE_STATUS:
            out.append(Problem(PICKS, where, f"model.status must be one of {list(PIECE_STATUS)}"))
        for blk in BLOCKS:
            if not p[blk]["items"] and not p[blk]["custom"]:
                out.append(Problem(PICKS, where, f"{blk} has no pick and no custom entry"))
        refs = [("model.top", p["model"]["top"]), ("model.runner", p["model"]["runner"])]
        refs += [(f"{blk}.items", p[blk]["items"]) for blk in BLOCKS]
        for field, rs in refs:
            for aid, _ in pairs(rs):
                if aid not in ds.pieces.assets:
                    hint = (
                        " (it's a world asset; piece picks must use pieces/assets.json)"
                        if aid in ds.world.assets
                        else ""
                    )
                    out.append(Problem(PICKS, where, f"{field}: unknown asset id {aid!r}{hint}"))
    have = Counter((p["civ"], p["piece"]) for p in ds.pieces.picks)
    for civ in civ_ids:
        for piece in ds.piece_types:
            n = have[(civ, piece)]
            if n != 1:
                out.append(Problem(PICKS, f"{civ}.{piece}", f"expected exactly 1 entry, found {n}"))
    return out


def _world(ds: Dataset) -> list[Problem]:
    out = []
    w = ds.world
    civ_ids = [c["id"] for c in ds.civs]
    item_ids = w.item_order
    for i, n in Counter(item_ids).items():
        if n > 1:
            out.append(Problem(ITEMS, f"item_types.{i}", f"item type listed {n} times"))
    for x in w.civ_items:
        where = f"{x['civ']}.{x['item']}"
        if x["civ"] not in civ_ids:
            out.append(Problem(ITEMS, where, f"unknown civ {x['civ']!r} (not in civs.json)"))
        if x["item"] not in item_ids:
            out.append(Problem(ITEMS, where, f"unknown item type {x['item']!r} (not in item_types)"))
    have = Counter((x["civ"], x["item"]) for x in w.civ_items)
    for civ in civ_ids:
        for item in item_ids:
            n = have[(civ, item)]
            if n != 1:
                out.append(Problem(ITEMS, f"{civ}.{item}", f"expected exactly 1 entry, found {n}"))
    for i, n in Counter(x["item"] for x in w.shared_items).items():
        if n > 1:
            out.append(Problem(ITEMS, f"shared.{i}", f"shared item id used {n} times"))

    everything = [(f"{x['civ']}.{x['item']}", x) for x in w.civ_items]
    everything += [(f"shared.{x['item']}", x) for x in w.shared_items]
    used: set[str] = set()
    for where, x in everything:
        if x["status"] not in WORLD_STATUS:
            out.append(Problem(ITEMS, where, f"status must be one of {list(WORLD_STATUS)}"))
        if not x["top"] and not x["custom"]:
            out.append(Problem(ITEMS, where, "no top pick and no custom route"))
        for field in ("top", "runner"):
            for aid, _ in pairs(x[field]):
                used.add(aid)
                if aid not in w.assets and aid not in ds.pieces.assets:
                    out.append(Problem(ITEMS, where, f"{field}: unknown asset id {aid!r}"))
    world_assets = (DATA_DIR / "world/assets.json").as_posix()
    for aid in w.assets:
        if aid not in used:
            out.append(Problem(world_assets, aid, "not used by any item", warning=True))
    return out
