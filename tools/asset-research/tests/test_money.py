from datetime import date

import pytest

from asset_research.money import fmt_date, money, money_full, tally, unique


@pytest.mark.parametrize(
    ("price", "want"),
    [
        ({"amount": 5879.13, "currency": "INR", "label": None}, "₹5,879"),
        ({"amount": 179.99, "currency": "USD", "label": None}, "$179.99"),
        ({"amount": 60.0, "currency": "USD", "label": None}, "$60"),
        ({"amount": 1200.0, "currency": "USD", "label": None}, "$1,200"),
        ({"amount": 0.0, "currency": None, "label": None}, "Free"),
        ({"amount": 0.0, "currency": None, "label": "Free (CC BY 4.0)"}, "Free (CC BY 4.0)"),
        ({"amount": None, "currency": None, "label": None}, "check listing"),
        ({"amount": None, "currency": None, "label": "Price: check listing"}, "Price: check listing"),
    ],
)
def test_money(price, want):
    assert money(price) == want


def test_money_full_adds_the_label_to_real_prices_only():
    assert money_full({"amount": 5879.13, "currency": "INR", "label": "sale −70%"}) == "₹5,879 (sale −70%)"
    assert money_full({"amount": 0.0, "currency": None, "label": "Free"}) == "Free"
    assert money_full({"amount": None, "currency": None, "label": "ask"}) == "ask"


def test_tally_sums_by_currency_and_lists_free_and_unknown():
    t = tally(
        [
            ("a", {"amount": 100.5, "currency": "INR", "label": None}),
            ("b", {"amount": 200.25, "currency": "INR", "label": None}),
            ("c", {"amount": 10.0, "currency": "USD", "label": None}),
            ("d", {"amount": 0.0, "currency": None, "label": None}),
            ("e", {"amount": None, "currency": None, "label": None}),
        ]
    )
    assert (t.inr, t.usd, t.free, t.unknown) == (300.75, 10.0, ["d"], ["e"])
    assert t.combined_inr(95.0) == 1251.0


def test_combined_inr_rounds_the_unrounded_sums():
    t = tally([("a", {"amount": 0.004, "currency": "INR", "label": None})] * 200)
    assert t.inr == 0.8
    assert t.combined_inr(95.0) == 1.0


def test_fmt_date_is_locale_independent():
    assert fmt_date(date(2026, 11, 26)) == "26 Nov 2026"
    assert fmt_date(date(2026, 5, 1)) == "1 May 2026"


def test_unique_keeps_first_seen_order():
    assert unique(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]
