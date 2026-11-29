"""The pieces pass: docs/.../pieces/{README,<civ>}.md and the board's Pieces tab."""

from __future__ import annotations

from typing import Any

from asset_research.model import Asset, Block, Civ, Dataset, PiecePick, pairs
from asset_research.money import Tally, fmt_date, money_full, tally, unique

STATUS_LABEL = {"pick": "Ready to buy", "kitbash": "Kitbash", "gap": "Gap"}
CHECK_LABEL = {"seen": "✓ seen", "listing": "◐ listing read", "unverified": "○ not verified"}
BLOCKS = ("animation", "sfx", "vfx")


class PiecesRenderer:
    def __init__(self, ds: Dataset):
        self.ds = ds
        self.assets = ds.pieces.assets
        self.picks = ds.pieces.picks
        self.as_of = fmt_date(ds.pieces.as_of)
        self.piece_order = ds.piece_types
        self.piece_name = {p: p.capitalize() for p in ds.piece_types}

    # ------------------------------------------------------------ helpers

    def asset(self, aid: str) -> Asset:
        return self.assets[aid]

    def link(self, aid: str) -> str:
        a = self.asset(aid)
        return f"[{a['name']}]({a['url']})"

    def src(self, aid: str) -> str:
        a = self.asset(aid)
        return f"{a['store']} · {money_full(a['price'])}"

    def items_cell(self, block: Block) -> str:
        parts = [f"{self.link(aid)} ({use})" for aid, use in pairs(block["items"])]
        if block["custom"]:
            parts.append("**Custom:** " + "; ".join(block["custom"]))
        return "<br>".join(parts) if parts else "—"

    def piece(self, civ_id: str, piece: str) -> PiecePick:
        return next(x for x in self.picks if x["civ"] == civ_id and x["piece"] == piece)

    def status_counts(self, picks: list[PiecePick]) -> dict[str, int]:
        return {s: sum(1 for p in picks if p["model"]["status"] == s) for s in STATUS_LABEL}

    # ------------------------------------------------------------ cost

    def top_asset_ids(self) -> list[str]:
        """Top model picks and every animation/SFX/VFX pick, once each, in piece order."""
        ids: list[str] = []
        for p in self.picks:
            ids += [aid for aid, _ in pairs(p["model"]["top"])]
            for blk in BLOCKS:
                ids += [aid for aid, _ in pairs(p[blk]["items"])]
        return unique(ids)

    def totals(self) -> Tally:
        return tally((aid, self.asset(aid)["price"]) for aid in self.top_asset_ids())

    def combined_inr(self) -> float:
        return self.totals().combined_inr(self.ds.usd_to_inr)

    def used_by(self, aid: str) -> list[str]:
        """Pieces that use this asset as a top pick (runner-ups don't count)."""
        out = []
        for p in self.picks:
            uses = any(a == aid for a, _ in pairs(p["model"]["top"]))
            for blk in BLOCKS:
                uses = uses or any(a == aid for a, _ in pairs(p[blk]["items"]))
            if uses:
                out.append(f"{p['civ']}.{p['piece']}")
        return out

    # ------------------------------------------------------------ per-civ docs

    def piece_md(self, p: PiecePick) -> str:
        m = p["model"]
        lines = []
        lines.append(f"### {self.piece_name[p['piece']]}: {p['role']} · `{p['civ']}.{p['piece']}`")
        lines.append("")
        lines.append(f"**Status:** {STATUS_LABEL[m['status']]}")
        lines.append("")
        lines.append("| Asset | Pick | Where · price | Notes |")
        lines.append("|---|---|---|---|")
        for i, (aid, use) in enumerate(pairs(m["top"])):
            a = self.asset(aid)
            label = "Model" if i == 0 else "Model (also)"
            lines.append(
                f"| {label} | {self.link(aid)} by {a['seller']} | {self.src(aid)} | {use}. {a['licence']}; {a['formats']}. {CHECK_LABEL[a['check']]} |"
            )
        for aid, use in pairs(m["runner"]):
            a = self.asset(aid)
            lines.append(
                f"| Runner-up | {self.link(aid)} by {a['seller']} | {self.src(aid)} | {use}. {CHECK_LABEL[a['check']]} |"
            )
        lines.append(f"| Animation | {self.items_cell(p['animation'])} | | |")
        lines.append(f"| SFX | {self.items_cell(p['sfx'])} | | |")
        lines.append(f"| VFX | {self.items_cell(p['vfx'])} | | |")
        lines.append("")
        lines.append(f"**Accuracy:** {m['accuracy']}")
        lines.append("")
        lines.append("**Before use:**")
        for f in m["fixes"]:
            lines.append(f"- {f}")
        lines.append("")
        return "\n".join(lines)

    def civ_doc(self, civ: Civ) -> str:
        pieces = [p for p in self.picks if p["civ"] == civ["id"]]
        pieces.sort(key=lambda p: self.piece_order.index(p["piece"]))
        counts = self.status_counts(pieces)
        # One purchase used by several of this civ's pieces.
        shared: dict[str, set[str]] = {}
        for p in pieces:
            for aid, _ in pairs(p["model"]["top"]):
                shared.setdefault(aid, set()).add(p["piece"])
        shared_rows = [(aid, sorted(v, key=self.piece_order.index)) for aid, v in shared.items() if len(v) > 1]
        sheet = f"../../piece-clips/pilot/{civ['id']}.md"
        out = []
        out.append(f"# {civ['name']}: asset picks")
        out.append("")
        out.append(
            f"How these were picked: [pieces/README.md](README.md) · Shot sheets: [pilot/{civ['id']}.md]({sheet}) · Framework: [piece-clips/README.md](../../piece-clips/README.md)"
        )
        out.append("")
        out.append(
            f"Period from the civ kit: **{civ['period']}**. Prices as shown on {self.as_of}; Fab prices are in ₹ incl. 18% GST, and sales end."
        )
        out.append("")
        out.append(
            f"Models: **{counts['pick']} ready to buy**, **{counts['kitbash']} kitbash**, **{counts['gap']} gap**."
        )
        out.append("")
        if shared_rows:
            out.append("**One purchase, several pieces:**")
            out.append("")
            for aid, ps in shared_rows:
                out.append(f"- {self.link(aid)} ({self.src(aid)}): {', '.join(self.piece_name[x] for x in ps)}")
            out.append("")
        out.append(
            "Legend: ✓ seen = listing read and preview image checked · ◐ listing read · ○ not verified (store blocks automated reading; check screenshots before buying)."
        )
        out.append("")
        out.append("---")
        out.append("")
        for p in pieces:
            out.append(self.piece_md(p))
            out.append("---")
            out.append("")
        return "\n".join(out).rstrip() + "\n"

    # ------------------------------------------------------------ README

    def matrix_md(self) -> str:
        rows = ["| Civ | King | Queen | Rook | Bishop | Knight | Pawn |", "|---|---|---|---|---|---|---|"]
        for civ in self.ds.civs:
            cells = [STATUS_LABEL[self.piece(civ["id"], pc)["model"]["status"]] for pc in self.piece_order]
            rows.append(f"| [{civ['name']}]({civ['id']}.md) | " + " | ".join(cells) + " |")
        return "\n".join(rows)

    def cost_md(self) -> str:
        lines = ["| Item | Where | Price | Used by |", "|---|---|---|---|"]
        for aid in self.top_asset_ids():
            a = self.asset(aid)
            lines.append(
                f"| {self.link(aid)} | {a['store']} | {money_full(a['price'])} | {', '.join(self.used_by(aid))} |"
            )
        return "\n".join(lines)

    def readme(self) -> str:
        t = self.totals()
        link, src = self.link, self.src
        counts = self.status_counts(self.picks)
        rate = self.ds.usd_to_inr
        review = self.ds.pieces.review
        unknown_names = ", ".join(link(a) for a in t.unknown)
        flags = "\n".join(f"- **`{f['scope']}`**: {f['text']}" for f in review.flags)
        rejected = "\n".join(f"| [{r['name']}]({r['url']}) | {r['why']} |" for r in review.rejected)
        gaps = "\n".join(f"| {g['gap']} | {g['route']} |" for g in review.gaps)
        return f"""# Asset picks for the pilot civs

The most advanced, historically accurate assets found for every piece of the 4 pilot civs (24 pieces), covering models, animations, sound effects and VFX. Researched {self.as_of}.

Everything else the game needs (surroundings, board sets, ambience, music, UI, XR tech and store art) is in [world/](../world/README.md).

| File | What it is |
|---|---|
| `README.md` (this file) | How picks were judged, the Quest budget, licences, shared picks, cost, gaps, flags, rejects |
| [britons.md](britons.md) | Britons: 6 pieces |
| [mongols.md](mongols.md) | Mongols: 6 pieces |
| [aztecs.md](aztecs.md) | Aztecs: 6 pieces |
| [japanese.md](japanese.md) | Japanese: 6 pieces |

## 1. At a glance

{self.matrix_md()}

Models: **{counts["pick"]} ready to buy**, **{counts["kitbash"]} kitbash** (bought parts plus small custom pieces), **{counts["gap"]} gap** (nothing accurate exists; commission). Every piece has animation, SFX and VFX picks, plus a short list of custom moves and effects.

- **Strongest civ: Britons.** One pack, The Tales Factory's *Medieval Civilians & Soldiers*, covers the King, Queen, Knight's rider and Pawn. It ships Unity-ready with a Humanoid rig and 6 LODs.
- **Weakest civ: Aztecs.** No accurate rigged jaguar or eagle warrior, commoner in cotton armour, or *acalli* exists. Two good buys anchor the rest: CharacterCarl's *Aztec Priest*, and an accurate *Aztec Weapon Pack* with step-fret *chimalli* and *macuahuitl*.

## 2. How picks were judged

Licence is pass/fail. Candidates that passed were ranked on accuracy, then quality, then Quest effort, then price.

1. **Accurate.** Fits the civ kit's period and the piece's concept, and avoids everything on the kit's "things to avoid" list. ✓ means the listing was read and its preview image checked by eye. ◐ means only the listing was read. ○ means the store blocks automated reading, so the facts come from search results.
2. **Advanced.** PBR textures, clean topology, a humanoid rig that Unity's Humanoid or Mixamo can retarget, and LODs where offered. A dense source is fine when its detail can be baked into normal maps.
3. **Quest fit.** See §3.
4. **Licence and IP.** The licence must allow a commercial Quest game built in Unity. Excluded: CC-BY-NC, editorial, personal-use-only and UE-Only licences, game rips, fan art of other IP, and AI-generated marketplace models (quality and provenance). The [IP rules](../../piece-clips/README.md#7-ip-and-history-rules) also apply: no real clan *mon*, no Rising Sun flag, no Tudor roses.

## 3. Quest budget

Meta's Quest 3 guidance is about 1.5M triangles and 200 draw calls per frame ([Meta: Unity performance](https://developers.meta.com/horizon/documentation/unity/unity-perf/)). The pieces should use well under a third of that:

| Piece | Triangles (after reduction) | Copies per board | Subtotal |
|---|---|---|---|
| Pawn | ≤ 8k | 16 | 128k |
| King, Queen, Bishop | ≤ 15k | 8 | 120k |
| Knight (rider + horse), Rook | ≤ 25k | 8 | 200k |
| **All 32 pieces** | | | **≈ 450k** |

- Use one 2K PBR texture set per piece type, shared by every copy, and instance the copies.
- Most picks are denser than this. Each piece's "Before use" list says how much reduction it needs.
- Effects follow the [VR rules](../../piece-clips/README.md#6-vr-rules): at most 2 particle systems and 1 dynamic light per clip.
- Use the built-in Particle System, not VFX Graph, which has limited mobile support.

## 4. Licences and formats

- **Fab Standard licence** (Personal and Professional tiers have the same rights). Fab's summary says you may "use the assets with any compatible tools (usage is not limited to Unreal Engine)" and ship them inside your game, but not resell them on their own ([fab.com/cla](https://www.fab.com/cla)).
- **Legacy "UE Marketplace License"** (moved from the old Unreal Marketplace). It can be used in other engines unless the listing is marked **UE-Only**. Check each listing before buying.
- **Unreal-only formats.** Many Fab picks ship only as Unreal projects. Export them once through the free Unreal Editor (FBX for meshes and clips), then import into Unity.
- **Fab prices** are what Fab showed for this account on {self.as_of}, in ₹ including 18% GST, often at sale prices. Other stores are in US$.
- **Unity Asset Store:** standard EULA. **Superhive:** royalty-free, no resale of parts. **Mixamo:** free for commercial games. **MoCap Online:** royalty-free commercial.
- **Instrument sample libraries** are licensed mainly for music. Before using single hits as game sounds, confirm the EULA allows it.

## 5. Shared picks across civs

| Need | Pick | Covers |
|---|---|---|
| Small horse (pony build) | {link("bear-viking-horse")} ({src("bear-viking-horse")}): Icelandic build with 49 rider clips | Mongol King, Queen, Knight, Pawn's pony; Japanese Knight |
| Warhorse | {link("bear-knight-horse")} ({src("bear-knight-horse")}): use the cloth caparison, not the plate barding | Britons Knight |
| Mounted archery | {link("necturus-horse-archer")} ({src("necturus-horse-archer")}): retarget its rider clips | Mongol Queen, Japanese Knight |
| Optional riding framework | {link("malbers-hap")} ({src("malbers-hap")}): 132 rider clips, mounted bow and melee | Not needed for scripted clips |
| Base motion | {link("kev-basic")}, {link("mixamo")} (free) | Walks, marches, kneels, bows |
| Weapons | {link("kev-archer")}, {link("mocap-spear")}, {link("rapa-katana")} | Bows, polearms (bill, yari, naginata), katana |
| Leaps | {link("parkour-pack")} | Aztec eagle and jaguar warriors |
| Custom moves | {link("move-one")} | Moves no library has (fan, censer, lasso, drum, tug, *iai* draw) |
| Base SFX | {link("sonniss-2026")} (free), {link("boom-medieval")}, {link("boom-horses")} | Foley, weapons, armour, hooves |
| Defeat fades | {link("urp-dissolve")} | Fade into feathers, ink, smoke or gold dust (all civs) |
| Smoke, dust, fire | {link("stylized-smoke")}, {link("unity-particle-pack")}, {link("vefects-fire")} | All civs |

## 6. Cost of the top picks

Top picks only (runner-ups excluded), each item counted once:

- **Fab subtotal: ₹{t.inr:,.0f}** (incl. GST, sale prices)
- **Other stores: ${t.usd:,.2f}**
- **Combined: about ₹{t.combined_inr(rate):,.0f}** at ₹{rate:.0f}/US$ (approximate; check the rate when buying)
- **Not included:** prices still to confirm for {unknown_names}, and the commissions in §7.

{self.cost_md()}

## 7. Gaps and how to fill them

| Gap | Route |
|---|---|
{gaps}

## 8. Accuracy flags for the shot sheets

Flagged only; the pilot shot sheets are unchanged.

{flags}

## 9. Rejected candidates

| Candidate | Why |
|---|---|
{rejected}

## 10. Next steps

1. Decide the flags in §8, especially the Britons look (1270s great helm vs 1340–1415 bascinet) and the Japanese Knight's weapon.
2. Buy the top picks while the Fab sales last. Check every ○ item's screenshots first.
3. Export the Unreal-only picks to FBX, import them into Unity and retarget them to Humanoid.
4. Reduce each piece to the §3 budget and bake normal maps.
5. Add a row to [Game/CREDITS.md](../../../Game/CREDITS.md) for every imported asset: name, path, source URL, author, licence.
6. Fix the wording of [piece-clips README §7](../../piece-clips/README.md#7-ip-and-history-rules). It says all models are "original"; with bought assets it should say "original or licensed".
7. Brief the commissions in §7 with the civ kits and these docs.
"""

    # ------------------------------------------------------------ board

    def board_data(self) -> dict[str, Any]:
        """Compact data for the board: assets listed once, pieces refer to them by id."""

        def refs(rs):
            return [dict(id=a, use=u) for a, u in pairs(rs)]

        t = self.totals()
        used: set[str] = set()
        civs = []
        for civ in self.ds.civs:
            ps = []
            for pc in self.piece_order:
                p = self.piece(civ["id"], pc)
                m = p["model"]
                used.update(aid for aid, _ in pairs(m["top"] + m["runner"]))
                for blk in BLOCKS:
                    used.update(aid for aid, _ in pairs(p[blk]["items"]))
                ps.append(
                    dict(
                        piece=pc,
                        name=self.piece_name[pc],
                        role=p["role"],
                        status=m["status"],
                        top=refs(m["top"]),
                        runner=refs(m["runner"]),
                        accuracy=m["accuracy"],
                        fixes=m["fixes"],
                        **{blk: dict(items=refs(p[blk]["items"]), custom=p[blk]["custom"]) for blk in BLOCKS},
                    )
                )
            civs.append(dict(id=civ["id"], name=civ["name"], period=civ["period"], palette=palette(civ), pieces=ps))
        assets = {}
        for aid in sorted(used):
            a = self.asset(aid)
            assets[aid] = dict(
                name=a["name"],
                seller=a["seller"],
                store=a["store"],
                url=a["url"],
                price=money_full(a["price"]),
                check=a["check"],
                licence=a["licence"],
                formats=a["formats"],
                specs=a["specs"],
                kind=a["kind"],
                alt=[dict(store=x["store"], url=x["url"], price=money_full(x["price"])) for x in a.get("alt", [])],
            )
        review = self.ds.pieces.review
        return dict(
            asOf=self.as_of,
            civs=civs,
            assets=assets,
            counts=self.status_counts(self.picks),
            totals=dict(
                inr=t.inr,
                usd=t.usd,
                combinedInr=t.combined_inr(self.ds.usd_to_inr),
                rate=self.ds.usd_to_inr,
                unknown=[self.asset(a)["name"] for a in t.unknown],
            ),
            flags=[dict(piece=f["scope"], text=f["text"]) for f in review.flags],
            gaps=[dict(gap=g["gap"], route=g["route"]) for g in review.gaps],
            rejected=[dict(name=r["name"], url=r["url"], why=r["why"]) for r in review.rejected],
        )


def palette(civ: Civ) -> list[list[str]]:
    """The board expects ``[[name, hex], ...]``."""
    return [[s["name"], s["hex"]] for s in civ["palette"]]
