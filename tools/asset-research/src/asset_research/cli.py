"""Command line: ``python -m asset_research <command>``."""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from asset_research import links, outputs
from asset_research.model import DataError, Dataset, load
from asset_research.paths import LINKCHECK_CSV, RepoNotFound, find_repo_root
from asset_research.render.pieces import PiecesRenderer
from asset_research.render.world import WorldRenderer
from asset_research.validate import errors, validate


def _err(msg: str) -> None:
    print(msg, file=sys.stderr)


def _load_valid(root: Path, schema: bool) -> Dataset | None:
    """Load and validate the data. Prints every problem; returns None if there are errors."""
    failed = False
    if schema:
        from asset_research.schema import SchemaUnavailable, check_schemas

        try:
            problems = check_schemas(root)
        except SchemaUnavailable as e:
            _err(f"note: schema check skipped: {e}")
            problems = []
        for p in problems:
            _err(f"error: {p}")
        failed = bool(problems)
    try:
        ds = load(root)
    except DataError as e:
        _err(f"error: {e}")
        return None
    problems = validate(ds)
    for p in problems:
        _err(str(p))
    if failed or errors(problems):
        _err("Data has errors; nothing was rendered.")
        return None
    return ds


def _summary(ds: Dataset) -> str:
    p, w = PiecesRenderer(ds), WorldRenderer(ds)
    pt, wt = p.totals(), w.totals()
    rate = ds.usd_to_inr
    return (
        f"pieces: {len(ds.pieces.picks)} picks, {len(ds.pieces.assets)} assets, "
        f"₹{pt.inr:,.0f} + ${pt.usd:,.2f} ≈ ₹{pt.combined_inr(rate):,.0f}\n"
        f"world:  {len(ds.world.civ_items)} civ items, {len(ds.world.shared_items)} shared, "
        f"{len(ds.world.assets)} assets, ≈ ₹{wt.combined_inr:,.0f}; both ≈ ₹{wt.grand_inr:,.0f}"
    )


def cmd_validate(args: argparse.Namespace, root: Path) -> int:
    ds = _load_valid(root, schema=not args.no_schema)
    if ds is None:
        return 1
    print("Data is valid.")
    print(_summary(ds))
    return 0


def cmd_build(args: argparse.Namespace, root: Path) -> int:
    ds = _load_valid(root, schema=not args.no_schema)
    if ds is None:
        return 1
    out_root = Path(args.out).resolve() if args.out else root
    changed = outputs.write_all(outputs.render_all(ds), out_root)
    for rel in changed:
        print(f"wrote {rel}")
    print(f"{len(changed)} file(s) changed under {out_root}" if changed else "Everything is up to date.")
    print(_summary(ds))
    return 0


def cmd_check(args: argparse.Namespace, root: Path) -> int:
    ds = _load_valid(root, schema=not args.no_schema)
    if ds is None:
        return 1
    drift = outputs.check_all(outputs.render_all(ds), root)
    if not drift:
        print("Generated files match the data.")
        return 0
    for d in drift:
        _err(f"out of date: {d.path}" + ("" if d.diff else " (missing)"))
        if d.diff and not args.quiet:
            _err(d.diff)
    _err("Run `python -m asset_research build` and commit the result.")
    return 1


def cmd_urls(args: argparse.Namespace, root: Path) -> int:
    ds = _load_valid(root, schema=False)
    if ds is None:
        return 1
    urls = links.collect(ds, outputs.render_all(ds).values())
    for pass_, us in urls.items():
        if args.pass_ in (None, pass_):
            for u in us:
                print(u if args.pass_ else f"{pass_}\t{u}")
    return 0


def cmd_linkcheck(args: argparse.Namespace, root: Path) -> int:
    ds = _load_valid(root, schema=False)
    if ds is None:
        return 1
    urls = links.collect(ds, outputs.render_all(ds).values())
    total = sum(len(v) for v in urls.values())
    print(f"Checking {total} URLs with {args.workers} workers...")
    results = links.check_all(urls, workers=args.workers, timeout=args.timeout)
    links.write_csv(results, root / LINKCHECK_CSV, date.today())
    bad = [r for r in results if not r.ok]
    for r in sorted(bad, key=lambda r: r.url):
        print(f"{r.status:>6}  {r.pass_:<6}  {r.url}")
    print(f"{total - len(bad)} OK, {len(bad)} not OK. Wrote {LINKCHECK_CSV}.")
    print(
        "Stores often answer 403/404 to scripts (Unity Asset Store, CGTrader); open those in a browser before acting."
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="python -m asset_research", description=__doc__)
    ap.add_argument("--root", help="repo root (default: found from the current folder)")
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser("validate", help="check the data against the schemas and the cross-file rules")
    p.add_argument("--no-schema", action="store_true", help="skip the JSON Schema check")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("build", help="validate, then write the generated docs and board")
    p.add_argument("--out", help="write under this folder instead of the repo (same relative paths)")
    p.add_argument("--no-schema", action="store_true", help="skip the JSON Schema check")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("check", help="fail if the committed docs and board differ from the data (used by CI)")
    p.add_argument("--quiet", action="store_true", help="list the files, not the diffs")
    p.add_argument("--no-schema", action="store_true", help="skip the JSON Schema check")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("urls", help="print every external URL in the data and the docs")
    p.add_argument("--pass", dest="pass_", choices=["pieces", "world", "docs"], help="only this group")
    p.set_defaults(func=cmd_urls)

    p = sub.add_parser("linkcheck", help=f"request every URL and write {LINKCHECK_CSV}")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--timeout", type=float, default=20.0, help="seconds per request")
    p.set_defaults(func=cmd_linkcheck)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        root = Path(args.root).resolve() if args.root else find_repo_root()
    except RepoNotFound as e:
        _err(f"error: {e}")
        return 2
    return args.func(args, root)
