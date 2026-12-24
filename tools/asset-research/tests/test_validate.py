import dataclasses

import pytest

from asset_research.model import DataError, load
from asset_research.paths import DATA_DIR
from asset_research.validate import _templates, errors, validate


def messages(root):
    return [str(p) for p in errors(validate(load(root)))]


def test_committed_data_has_no_errors(ds):
    assert errors(validate(ds)) == []


def test_unknown_asset_id_in_a_piece_pick(edit):
    root = edit("pieces/picks.json", lambda d: d["pieces"][0]["sfx"]["items"].append({"id": "nope", "use": "x"}))
    assert any("britons.king" in m and "sfx.items: unknown asset id 'nope'" in m for m in messages(root))


def test_piece_picks_cannot_use_world_assets(edit):
    root = edit("pieces/picks.json", lambda d: d["pieces"][0]["vfx"]["items"].append({"id": "yagiz-oak", "use": "x"}))
    assert any("it's a world asset" in m for m in messages(root))


def test_missing_piece(edit):
    root = edit("pieces/picks.json", lambda d: d["pieces"].pop(0))
    assert any("britons.king: expected exactly 1 entry, found 0" in m for m in messages(root))


def test_duplicate_piece(edit):
    root = edit("pieces/picks.json", lambda d: d["pieces"].append(d["pieces"][0]))
    assert any("britons.king: expected exactly 1 entry, found 2" in m for m in messages(root))


def test_empty_block(edit):
    def fn(d):
        d["pieces"][0]["vfx"] = {"items": [], "custom": []}

    assert any("vfx has no pick and no custom entry" in m for m in messages(edit("pieces/picks.json", fn)))


def test_world_item_without_pick_or_route(edit):
    def fn(d):
        d["shared_items"][0].update(top=[], custom=[])

    root = edit("world/items.json", fn)
    assert any("no top pick and no custom route" in m for m in messages(root))


def test_world_item_for_unknown_civ(edit):
    root = edit("world/items.json", lambda d: d["civ_items"][0].update(civ="vikings"))
    msgs = messages(root)
    assert any("unknown civ 'vikings'" in m for m in msgs)
    assert any("britons.near: expected exactly 1 entry, found 0" in m for m in msgs)


def test_duplicate_shared_item(edit):
    root = edit("world/items.json", lambda d: d["shared_items"].append(d["shared_items"][0]))
    assert any("shared item id used 2 times" in m for m in messages(root))


def test_id_in_both_catalogues(edit, scratch_root):
    edit("world/assets.json", lambda d: d["assets"].update(mixamo=d["assets"]["yagiz-oak"]))
    assert any(": mixamo: asset id is in both catalogues" in m for m in messages(scratch_root))


def test_unused_world_asset_is_a_warning_only(edit):
    def fn(d):
        d["assets"]["spare-tree"] = dict(d["assets"]["yagiz-oak"])

    problems = validate(load(edit("world/assets.json", fn)))
    assert errors(problems) == []
    assert any(p.warning and p.where == "spare-tree" for p in problems)


def test_template_asset_must_exist(ds):
    world = dataclasses.replace(ds.world, assets={k: v for k, v in ds.world.assets.items() if k != "copernicus-dem"})
    problems = _templates(dataclasses.replace(ds, world=world))
    assert [p.message for p in problems] == ["refers to asset id 'copernicus-dem', which isn't in either catalogue"]


def test_duplicate_json_key_is_a_load_error(scratch_root):
    path = scratch_root / DATA_DIR / "pricing.json"
    path.write_text('{"usd_to_inr": 95.0, "usd_to_inr": 90.0}', encoding="utf-8")
    with pytest.raises(DataError, match="duplicate key 'usd_to_inr'"):
        load(scratch_root)


def test_bad_json_names_the_file_and_line(scratch_root):
    path = scratch_root / DATA_DIR / "world" / "meta.json"
    path.write_text('{\n  "as_of": "2026-11-27",\n}', encoding="utf-8")
    with pytest.raises(DataError, match=r"world/meta\.json: invalid JSON at line 3"):
        load(scratch_root)


def test_bad_date(edit):
    root = edit("pieces/meta.json", lambda d: d.update(as_of="26 Nov 2026"))
    with pytest.raises(DataError, match="ISO date"):
        load(root)
