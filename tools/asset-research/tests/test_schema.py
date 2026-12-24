from asset_research.schema import check_schemas


def test_committed_data_matches_the_schemas(root):
    assert check_schemas(root) == []


def test_a_price_with_a_currency_but_no_amount_is_rejected(edit):
    def fn(doc):
        doc["assets"]["tales-medieval"]["price"] = {"amount": None, "currency": "INR", "label": None}

    problems = check_schemas(edit("pieces/assets.json", fn))
    assert any("pieces/assets.json: assets.tales-medieval.price" in p for p in problems), problems


def test_unknown_fields_are_rejected(edit):
    problems = check_schemas(edit("world/items.json", lambda d: d["shared_items"][0].update(colour="red")))
    assert any("shared_items.0" in p and "colour" in p for p in problems), problems


def test_bad_asset_id_is_rejected(edit):
    def fn(doc):
        doc["assets"]["Bad Id"] = doc["assets"].pop("mixamo")

    problems = check_schemas(edit("pieces/assets.json", fn))
    assert any("Bad Id" in p for p in problems), problems


def test_bad_status_is_rejected(edit):
    problems = check_schemas(edit("pieces/picks.json", lambda d: d["pieces"][0]["model"].update(status="maybe")))
    assert any("pieces.0.model.status" in p for p in problems), problems
