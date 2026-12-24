"""Load the JSON in data/asset-research into one typed :class:`Dataset`.

Records stay plain dicts (typed with ``TypedDict``) so they match the JSON one to one.
Structural rules are in data/schema; cross-file rules are in :mod:`asset_research.validate`.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, NotRequired, TypedDict

from asset_research.paths import DATA_DIR

# ---------------------------------------------------------------- records


class Price(TypedDict):
    amount: float | None
    currency: str | None  # "INR", "USD" or None (free / unknown)
    label: str | None


class AltListing(TypedDict):
    store: str
    url: str
    price: Price


class Asset(TypedDict):
    kind: str
    name: str
    seller: str
    store: str
    url: str
    price: Price
    alt: NotRequired[list[AltListing]]
    licence: str
    formats: str
    specs: str
    check: str  # "seen" | "listing" | "unverified"


class Ref(TypedDict):
    id: str
    use: str


class Swatch(TypedDict):
    name: str
    hex: str


class Civ(TypedDict):
    id: str
    name: str
    period: str
    palette: list[Swatch]


class ModelPick(TypedDict):
    status: str  # "pick" | "kitbash" | "gap"
    top: list[Ref]
    runner: list[Ref]
    accuracy: str
    fixes: list[str]


class Block(TypedDict):
    items: list[Ref]
    custom: list[str]


class PiecePick(TypedDict):
    civ: str
    piece: str
    role: str
    model: ModelPick
    animation: Block
    sfx: Block
    vfx: Block


class ItemType(TypedDict):
    id: str
    name: str
    tier: int


class CivItem(TypedDict):
    civ: str
    item: str
    summary: str
    status: str  # "pick" | "kitbash" | "make" | "gap"
    top: list[Ref]
    runner: list[Ref]
    custom: list[str]
    accuracy: str
    fixes: list[str]


class SharedItem(TypedDict):
    group: str
    item: str
    name: str
    tier: int
    status: str
    why: str
    top: list[Ref]
    runner: list[Ref]
    custom: list[str]


class Flag(TypedDict):
    scope: str
    text: str


class Gap(TypedDict):
    gap: str
    route: str


class Rejected(TypedDict):
    name: str
    url: str
    why: str


class NotRecommended(TypedDict):
    name: str
    why: str


class StoreArt(TypedDict):
    asset: str
    size: str
    rules: str


class MusicCommission(TypedDict):
    minutes: int
    usd_per_minute_low: int
    usd_per_minute_high: int
    source: NotRequired[str]


# ---------------------------------------------------------------- dataset


@dataclass(frozen=True)
class Review:
    flags: list[Flag]
    gaps: list[Gap]
    rejected: list[Rejected]


@dataclass(frozen=True)
class PiecesPass:
    as_of: date
    assets: dict[str, Asset]
    picks: list[PiecePick]
    review: Review


@dataclass(frozen=True)
class WorldPass:
    as_of: date
    music: MusicCommission
    assets: dict[str, Asset]
    item_types: list[ItemType]
    civ_items: list[CivItem]
    shared_items: list[SharedItem]
    online: list[str]
    not_recommended: list[NotRecommended]
    store_art: list[StoreArt]
    review: Review

    @property
    def item_order(self) -> list[str]:
        return [t["id"] for t in self.item_types]

    @property
    def item_name(self) -> dict[str, str]:
        return {t["id"]: t["name"] for t in self.item_types}

    @property
    def item_tier(self) -> dict[str, int]:
        return {t["id"]: t["tier"] for t in self.item_types}


@dataclass(frozen=True)
class Dataset:
    civs: list[Civ]
    piece_types: list[str]
    usd_to_inr: float
    pieces: PiecesPass
    world: WorldPass

    def asset(self, aid: str) -> Asset:
        """Look an asset up in the world catalogue, then the pieces catalogue."""
        if aid in self.world.assets:
            return self.world.assets[aid]
        return self.pieces.assets[aid]

    def is_reused(self, aid: str) -> bool:
        """True for a pieces-catalogue asset that a world item reuses."""
        return aid not in self.world.assets and aid in self.pieces.assets


# ---------------------------------------------------------------- loading


class DataError(ValueError):
    """A data file can't be read: bad JSON, a duplicate key, or a missing field."""

    def __init__(self, path: Path, message: str):
        super().__init__(f"{path}: {message}")
        self.path = path


def _no_duplicate_keys(path: Path):
    def hook(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for k, v in pairs:
            if k in out:
                raise DataError(path, f"duplicate key {k!r}")
            out[k] = v
        return out

    return hook


def read_json(path: Path) -> dict[str, Any]:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError as e:
        raise DataError(path, "file not found") from e
    try:
        doc = json.loads(text, object_pairs_hook=_no_duplicate_keys(path))
    except json.JSONDecodeError as e:
        raise DataError(path, f"invalid JSON at line {e.lineno} column {e.colno}: {e.msg}") from e
    doc.pop("$schema", None)
    return doc


def data_files(root: Path) -> Iterator[Path]:
    """Every JSON data file, in a stable order."""
    yield from sorted((root / DATA_DIR).rglob("*.json"))


def _get(doc: dict[str, Any], key: str, path: Path) -> Any:
    try:
        return doc[key]
    except KeyError as e:
        raise DataError(path, f"missing key {key!r}") from e


def _review(path: Path) -> Review:
    doc = read_json(path)
    return Review(flags=_get(doc, "flags", path), gaps=_get(doc, "gaps", path), rejected=_get(doc, "rejected", path))


def _date(value: str, path: Path) -> date:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError) as e:
        raise DataError(path, f"as_of must be an ISO date (YYYY-MM-DD), got {value!r}") from e


def load(root: Path) -> Dataset:
    d = root / DATA_DIR

    civs_path = d / "civs.json"
    civs_doc = read_json(civs_path)
    pricing_path = d / "pricing.json"
    pricing = read_json(pricing_path)

    p = d / "pieces"
    p_meta = read_json(p / "meta.json")
    pieces = PiecesPass(
        as_of=_date(_get(p_meta, "as_of", p / "meta.json"), p / "meta.json"),
        assets=_get(read_json(p / "assets.json"), "assets", p / "assets.json"),
        picks=_get(read_json(p / "picks.json"), "pieces", p / "picks.json"),
        review=_review(p / "review.json"),
    )

    w = d / "world"
    w_meta = read_json(w / "meta.json")
    items_path = w / "items.json"
    items = read_json(items_path)
    world = WorldPass(
        as_of=_date(_get(w_meta, "as_of", w / "meta.json"), w / "meta.json"),
        music=_get(w_meta, "music_commission", w / "meta.json"),
        assets=_get(read_json(w / "assets.json"), "assets", w / "assets.json"),
        item_types=_get(items, "item_types", items_path),
        civ_items=_get(items, "civ_items", items_path),
        shared_items=_get(items, "shared_items", items_path),
        online=_get(items, "online", items_path),
        not_recommended=_get(items, "not_recommended", items_path),
        store_art=_get(items, "store_art", items_path),
        review=_review(w / "review.json"),
    )

    return Dataset(
        civs=_get(civs_doc, "civs", civs_path),
        piece_types=_get(civs_doc, "pieces", civs_path),
        usd_to_inr=float(_get(pricing, "usd_to_inr", pricing_path)),
        pieces=pieces,
        world=world,
    )


def pairs(refs: list[Ref]) -> list[tuple[str, str]]:
    """``[(id, use), ...]`` for a list of picks."""
    return [(r["id"], r["use"]) for r in refs]
