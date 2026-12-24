"""Collect every external URL, and check that each one still answers."""

from __future__ import annotations

import csv
import re
import urllib.error
import urllib.request
from collections.abc import Iterable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from asset_research.model import Asset, Dataset

URL_RE = re.compile(r"https?://[^\s)<>\"'|\]]+")
USER_AGENT = "Mozilla/5.0 (compatible; chessvr-asset-research linkcheck)"
FIELDS = ["pass", "url", "status", "checked_at"]


def _catalogue_urls(assets: dict[str, Asset]) -> list[str]:
    out = []
    for a in assets.values():
        out.append(a["url"])
        out += [x["url"] for x in a.get("alt", [])]
    return out


def collect(ds: Dataset, rendered: Iterable[str] = ()) -> dict[str, list[str]]:
    """``{pass: sorted urls}``. URLs that appear only in the doc templates are listed under ``docs``."""
    pieces = set(_catalogue_urls(ds.pieces.assets)) | {r["url"] for r in ds.pieces.review.rejected}
    world = set(_catalogue_urls(ds.world.assets)) | {r["url"] for r in ds.world.review.rejected}
    docs = {u.rstrip(".,;:") for text in rendered for u in URL_RE.findall(text)}
    docs -= pieces | world
    return {"pieces": sorted(pieces), "world": sorted(world - pieces), "docs": sorted(docs)}


@dataclass(frozen=True)
class Result:
    pass_: str
    url: str
    status: str  # an HTTP status code, or "error: ..."

    @property
    def ok(self) -> bool:
        return self.status.isdigit() and 200 <= int(self.status) < 400


def check_url(url: str, timeout: float = 20.0) -> str:
    """The HTTP status for ``url``, trying HEAD first and falling back to GET."""
    last = "error: no response"
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return str(resp.status)
        except urllib.error.HTTPError as e:
            last = str(e.code)
            if e.code not in (403, 405, 501):  # some servers refuse HEAD; retry those with GET
                return last
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last = f"error: {getattr(e, 'reason', e)}"
    return last


def check_all(urls: dict[str, list[str]], workers: int = 8, timeout: float = 20.0) -> list[Result]:
    jobs = [(p, u) for p, us in urls.items() for u in us]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        statuses = list(pool.map(lambda job: check_url(job[1], timeout), jobs))
    return [Result(p, u, s) for (p, u), s in zip(jobs, statuses, strict=True)]


def write_csv(results: list[Result], path: Path, checked_at: date) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        for r in sorted(results, key=lambda r: (r.pass_, r.url)):
            w.writerow({"pass": r.pass_, "url": r.url, "status": r.status, "checked_at": checked_at.isoformat()})
