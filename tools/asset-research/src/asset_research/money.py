"""Price formatting and totals."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import date

from asset_research.model import Price

_MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def fmt_date(d: date) -> str:
    """``26 Nov 2026``, independent of the locale."""
    return f"{d.day} {_MONTHS[d.month - 1]} {d.year}"


def money(price: Price) -> str:
    """The price on its own: ``₹5,879``, ``$179.99``, ``$60``, or the label for free and unknown prices."""
    a, c = price["amount"], price["currency"]
    if a is None:
        return price.get("label") or "check listing"
    if a == 0:
        return price.get("label") or "Free"
    if c == "INR":
        return f"₹{a:,.0f}"
    return f"${a:,.2f}".replace(".00", "")


def money_full(price: Price) -> str:
    """The price with its label, e.g. ``₹5,879 (sale −70%)``."""
    s = money(price)
    lab = price.get("label")
    if price["amount"] not in (None, 0) and lab:
        s += f" ({lab})"
    return s


@dataclass
class Tally:
    """Sums of a set of prices, by currency, plus the ids that are free or unpriced."""

    raw_inr: float = 0.0
    raw_usd: float = 0.0
    unknown: list[str] = field(default_factory=list)
    free: list[str] = field(default_factory=list)

    @property
    def inr(self) -> float:
        return round(self.raw_inr, 2)

    @property
    def usd(self) -> float:
        return round(self.raw_usd, 2)

    def combined_inr(self, usd_to_inr: float) -> float:
        """Both currencies in ₹, to the nearest rupee (from the unrounded sums)."""
        return round(self.raw_inr + self.raw_usd * usd_to_inr, 0)


def tally(priced: Iterable[tuple[str, Price]]) -> Tally:
    t = Tally()
    for aid, pr in priced:
        if pr["amount"] is None:
            t.unknown.append(aid)
        elif pr["amount"] == 0:
            t.free.append(aid)
        elif pr["currency"] == "INR":
            t.raw_inr += pr["amount"]
        else:
            t.raw_usd += pr["amount"]
    return t


def unique(ids: Iterable[str]) -> list[str]:
    """``ids`` without repeats, in first-seen order."""
    return list(dict.fromkeys(ids))
