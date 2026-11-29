"""The world & game pass: docs/.../world/{README,<civ>}.md and the board's World & game tab."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from asset_research.model import Asset, Civ, CivItem, Dataset, pairs
from asset_research.money import Tally, fmt_date, money_full, tally, unique
from asset_research.render.pieces import CHECK_LABEL, PiecesRenderer, palette

STATUS_LABEL = {"pick": "Ready", "kitbash": "Kitbash", "make": "Make in-house", "gap": "Gap"}


@dataclass
class WorldTotals:
    tally: Tally
    combined_inr: float
    piece_combined_inr: float
    grand_inr: float
    music_low: int
    music_high: int
    music_low_inr: float
    music_high_inr: float


def cell(s: object) -> str:
    """Escape a value for a Markdown table cell."""
    return str(s).replace("|", "\\|")


class WorldRenderer:
    def __init__(self, ds: Dataset):
        self.ds = ds
        self.w = ds.world
        self.as_of = fmt_date(ds.world.as_of)
        self.item_order = ds.world.item_order
        self.item_name = ds.world.item_name
        self.item_tier = ds.world.item_tier

    # ------------------------------------------------------------ helpers

    def asset(self, aid: str) -> Asset:
        return self.ds.asset(aid)

    def reused(self, aid: str) -> bool:
        return self.ds.is_reused(aid)

    def link(self, aid: str) -> str:
        a = self.asset(aid)
        return f"[{cell(a['name'])}]({a['url']})"

    def src(self, aid: str) -> str:
        a = self.asset(aid)
        s = f"{a['store']} · {money_full(a['price'])}"
        if self.reused(aid):
            s += " (already counted in the piece picks)"
        return s

    def civ_items(self, civ_id: str) -> list[CivItem]:
        items = [x for x in self.w.civ_items if x["civ"] == civ_id]
        items.sort(key=lambda x: self.item_order.index(x["item"]))
        return items

    def all_items(self) -> list[Any]:
        return [*self.w.civ_items, *self.w.shared_items]

    # ------------------------------------------------------------ cost

    def top_ids(self) -> list[str]:
        return unique(aid for x in self.all_items() for aid, _ in pairs(x["top"]))

    def totals(self) -> WorldTotals:
        rate = self.ds.usd_to_inr
        t = tally((aid, self.asset(aid)["price"]) for aid in self.top_ids() if not self.reused(aid))
        piece_combined = PiecesRenderer(self.ds).combined_inr()
        world_combined = t.combined_inr(rate)
        music = self.w.music
        music_low = music["minutes"] * music["usd_per_minute_low"]
        music_high = music["minutes"] * music["usd_per_minute_high"]
        return WorldTotals(
            tally=t,
            combined_inr=world_combined,
            piece_combined_inr=piece_combined,
            grand_inr=piece_combined + world_combined,
            music_low=music_low,
            music_high=music_high,
            music_low_inr=music_low * rate,
            music_high_inr=music_high * rate,
        )

    def used_by(self, aid: str) -> list[str]:
        out = [f"{x['civ']}.{x['item']}" for x in self.w.civ_items if any(a == aid for a, _ in pairs(x["top"]))]
        out += [f"shared.{x['item']}" for x in self.w.shared_items if any(a == aid for a, _ in pairs(x["top"]))]
        return out

    def counts(self) -> tuple[dict[str, int], dict[int, int]]:
        c = {s: sum(1 for x in self.all_items() if x["status"] == s) for s in STATUS_LABEL}
        tiers: dict[int, int] = {}
        for x in self.w.civ_items:
            t = self.item_tier[x["item"]]
            tiers[t] = tiers.get(t, 0) + 1
        for x in self.w.shared_items:
            tiers[x["tier"]] = tiers.get(x["tier"], 0) + 1
        return c, tiers

    # ------------------------------------------------------------ per-civ docs

    def item_md(self, x: CivItem) -> str:
        lines = [
            f"### {self.item_name[x['item']]} · tier {self.item_tier[x['item']]}",
            "",
            f"**Status:** {STATUS_LABEL[x['status']]}",
            "",
        ]
        if x["top"] or x["runner"]:
            lines += ["| | Pick | Where · price | Notes |", "|---|---|---|---|"]
            for i, (aid, use) in enumerate(pairs(x["top"])):
                a = self.asset(aid)
                lab = "Pick" if i == 0 else "Also"
                lines.append(
                    f"| {lab} | {self.link(aid)} by {cell(a['seller'])} | {cell(self.src(aid))} | {cell(use)}. {cell(a['licence'])}; {cell(a['formats'])}. {CHECK_LABEL[a['check']]} |"
                )
            for aid, use in pairs(x["runner"]):
                a = self.asset(aid)
                lines.append(
                    f"| Runner-up | {self.link(aid)} by {cell(a['seller'])} | {cell(self.src(aid))} | {cell(use)}. {CHECK_LABEL[a['check']]} |"
                )
            lines.append("")
        if x["custom"]:
            lines.append("**To make:** " + "; ".join(x["custom"]) + ".")
            lines.append("")
        if x["accuracy"]:
            lines.append(f"**Accuracy:** {x['accuracy']}")
            lines.append("")
        if x["fixes"]:
            lines.append("**Before use:**")
            lines += [f"- {f}" for f in x["fixes"]]
            lines.append("")
        return "\n".join(lines)

    def civ_doc(self, civ: Civ) -> str:
        items = self.civ_items(civ["id"])
        c = {s: sum(1 for x in items if x["status"] == s) for s in STATUS_LABEL}
        cid = civ["id"]
        out = [
            f"# {civ['name']}: world and audio assets",
            "",
            f"How these were picked: [game-assets/README.md](README.md) · Civ kit: [pilot/{cid}.md](../piece-clips/pilot/{cid}.md) · Piece picks: [piece-clips/assets/{cid}.md](../piece-clips/assets/{cid}.md)",
            "",
            f"Period from the civ kit: **{civ['period']}**. Prices as shown on {self.as_of}; Fab prices are in ₹ incl. 18% GST, and sales end.",
            "",
            f"Items: **{c['pick']} ready**, **{c['kitbash']} kitbash**, **{c['make']} make in-house**, **{c['gap']} gap**.",
            "",
            "Legend: ✓ seen = listing read and preview image checked · ◐ listing read · ○ not verified (the store blocks automated reading; check before buying).",
            "",
            "---",
            "",
        ]
        for x in items:
            out.append(self.item_md(x))
            out.append("---")
            out.append("")
        return "\n".join(out).rstrip() + "\n"

    # ------------------------------------------------------------ README

    def matrix_md(self) -> str:
        head = "| Civ | " + " | ".join(self.item_name[i] for i in self.item_order) + " |"
        rows = [head, "|---" * (len(self.item_order) + 1) + "|"]
        for civ in self.ds.civs:
            cells = [STATUS_LABEL[it["status"]] for it in self.civ_items(civ["id"])]
            rows.append(f"| [{civ['name']}]({civ['id']}.md) | " + " | ".join(cells) + " |")
        return "\n".join(rows)

    def civ_list_md(self) -> str:
        names = " | ".join(c["name"] for c in self.ds.civs)
        rows = [f"| Asset | Tier | {names} |", "|---|---" + "|---" * len(self.ds.civs) + "|"]
        for it in self.item_order:
            cells = []
            for civ in self.ds.civs:
                x = next(y for y in self.w.civ_items if y["civ"] == civ["id"] and y["item"] == it)
                cells.append(f"[{cell(x['summary'])}]({civ['id']}.md) ({STATUS_LABEL[x['status']]})")
            rows.append(f"| **{self.item_name[it]}** | {self.item_tier[it]} | " + " | ".join(cells) + " |")
        return "\n".join(rows)

    def shared_list_md(self) -> str:
        rows = ["| Group | Asset | Tier | Status | Pick | Why |", "|---|---|---|---|---|---|"]
        last = None
        for x in self.w.shared_items:
            grp = x["group"] if x["group"] != last else ""
            last = x["group"]
            picks = ", ".join(self.link(a) for a, _ in pairs(x["top"])) or (
                "; ".join(x["custom"]) if x["custom"] else "—"
            )
            rows.append(
                f"| {grp} | {cell(x['name'])} | {x['tier']} | {STATUS_LABEL[x['status']]} | {picks} | {cell(x['why'])} |"
            )
        return "\n".join(rows)

    def shared_detail_md(self) -> str:
        rows = ["| Need | Pick | Where · price | Notes |", "|---|---|---|---|"]
        for x in self.w.shared_items:
            if not x["top"] and not x["runner"]:
                continue
            first = True
            if not x["top"]:
                rows.append(f"| {cell(x['name'])} | Make in-house: {cell('; '.join(x['custom']))} | — | |")
                first = False
            for aid, use in pairs(x["top"]):
                a = self.asset(aid)
                need = cell(x["name"]) if first else "↳"
                first = False
                rows.append(
                    f"| {need} | {self.link(aid)} | {cell(self.src(aid))} | {cell(use)}. {cell(a['licence'])}. {cell(a['specs'])}. {CHECK_LABEL[a['check']]} |"
                )
            for aid, use in pairs(x["runner"]):
                a = self.asset(aid)
                rows.append(
                    f"| ↳ runner-up | {self.link(aid)} | {cell(self.src(aid))} | {cell(use)}. {CHECK_LABEL[a['check']]} |"
                )
        return "\n".join(rows)

    def cost_md(self) -> str:
        rows = ["| Item | Where | Price | Used by |", "|---|---|---|---|"]
        for aid in self.top_ids():
            if self.reused(aid):
                continue
            a = self.asset(aid)
            if a["price"]["amount"] == 0:
                continue
            rows.append(
                f"| {self.link(aid)} | {a['store']} | {money_full(a['price'])} | {', '.join(self.used_by(aid))} |"
            )
        return "\n".join(rows)

    def readme(self) -> str:
        t = self.totals()
        c, tiers = self.counts()
        rate = self.ds.usd_to_inr
        minutes = self.w.music["minutes"]
        rate_low = self.w.music["usd_per_minute_low"]
        rate_high = self.w.music["usd_per_minute_high"]
        review = self.w.review
        flags = "\n".join(f"- **{f['scope']}**: {f['text']}" for f in review.flags)
        rejected = "\n".join(f"| [{r['name']}]({r['url']}) | {r['why']} |" for r in review.rejected)
        gaps = "\n".join(f"| {g['gap']} | {g['route']} |" for g in review.gaps)
        store = "\n".join(f"| {s['asset']} | {s['size']} | {s['rules']} |" for s in self.w.store_art)
        online = ", ".join(self.w.online)
        notrec = "\n".join(f"- **{n['name']}**: {n['why']}" for n in self.w.not_recommended)
        free = ", ".join(self.link(a) for a in t.tally.free)
        n_civ = len(self.w.civ_items)
        n_shared = len(self.w.shared_items)
        dem_url = self.asset("copernicus-dem")["url"]
        return f"""# Assets beyond the pieces: world, audio, UI and store

Everything else the 4 pilot civs need to become a playable, shippable Quest game, beyond the 24 pieces in [piece-clips/assets](../piece-clips/assets/README.md). Researched {self.as_of}.

| File | What it is |
|---|---|
| `README.md` (this file) | The list, tiers, budget, licences, shared picks, music, store art, cost, gaps, flags, rejects |
| [britons.md](britons.md) | Britons: surroundings, board set, ambience, emblem, civ-select card, music |
| [mongols.md](mongols.md) | Mongols: the same 8 items |
| [aztecs.md](aztecs.md) | Aztecs: the same 8 items |
| [japanese.md](japanese.md) | Japanese: the same 8 items |

**Tiers.** 1 = needed for a first playable build (a full AI game with any of the 4 civs). 2 = needed to ship on the Meta Horizon Store. 3 = later (online play).
**Status.** Ready = buy or download. Kitbash = bought or free parts plus small custom work. Make in-house = built from free inputs. Gap = commission, or design first.
**Scope.** AI opponent now; online play is listed but not sourced. A full environment per civ plus a passthrough mode. Each player sees their own civ's surroundings and board, so a mixed match needs no neutral world.

## 1. At a glance

{self.matrix_md()}

{n_civ} civ items and {n_shared} shared items: **{c["pick"]} ready**, **{c["kitbash"]} kitbash**, **{c["make"]} make in-house**, **{c["gap"]} gap** ({tiers.get(1, 0)} tier 1, {tiers.get(2, 0)} tier 2).

- **Biggest cost: music.** No library is both period-accurate and original, so the plan is a commission: about ${t.music_low:,}–{t.music_high:,} for 25 minutes.
- **Best find: the Aztec backdrop.** Thomas Kole's *A Portrait of Tenochtitlan*, built with Aztec specialists, is a free CC BY 4.0 Blender file.
- **Weakest area: ambience.** No library covers any civ cleanly. Each bed is assembled from free beds, reused SFX and a few recordings.
- **Free tech** covers hands, haptics, spatial audio and passthrough.
- **Everything bought costs about ₹{t.combined_inr:,.0f}** on top of the piece picks (₹{t.piece_combined_inr:,.0f}), so about **₹{t.grand_inr:,.0f}** for both, before commissions.

## 2. What else the game needs

### For each civ (8 × 4 = 32)

{self.civ_list_md()}

### Shared across civs ({n_shared})

{self.shared_list_md()}

### Listed, not sourced (tier 3, online)

{online}.

### Not recommended

{notrec}

## 3. How picks were judged

The same gates as the [piece pass](../piece-clips/assets/README.md#2-how-picks-were-judged). Licence is pass/fail; candidates that pass are ranked on accuracy, then quality, then Quest effort, then price.

1. **Accurate.** Fits the kit's period and avoids its "things to avoid" list. Nothing modern: no roads, pylons or contrails in photos and skies; no traffic, planes or out-of-period bells in recordings; no instruments from the wrong period or region in music.
2. **Advanced.** Photoreal PBR with clean LODs. Audio at 24-bit/48 kHz or better with seamless loops; ambisonic beds are a plus. Music played on real period instruments.
3. **Quest fit.** Within the world budget in §4.
4. **Licence.** Allows a commercial Quest game built in Unity. Music must also cover the trailer. Fonts must allow embedding. CC BY assets need a credit; CC BY-NC, editorial and research-only licences are out.

## 4. World budget on Quest 3

The frame is about 1.5M triangles and 200 draw calls ([piece pass §3](../piece-clips/assets/README.md#3-quest-budget)); the pieces use about 450k triangles. These are targets to confirm by profiling.

| Layer | Triangles | Draw calls | Notes |
|---|---|---|---|
| Board set + bases | ≤ 30k | ≤ 10 | One 2K set per civ |
| Near field (≤ 3 m) | ≤ 150k | ≤ 25 | Baked lightmaps |
| Mid field (3–30 m) | ≤ 200k | ≤ 35 | LODs, card foliage, impostors for herds |
| Far field (> 30 m) | ~0 | 1 | Pre-rendered 360° cubemap |
| Hands + UI | ≤ 50k | ≤ 20 | |

Lighting is baked only, so the clip's one dynamic light ([VR rules](../piece-clips/README.md#6-vr-rules)) stays free.

## 5. How to build the surroundings

- **Near field (≤ 3 m):** real geometry (table, seat, ground), cut down to budget, with baked light.
- **Mid field (3–30 m):** low-poly models with LODs, foliage as alpha cards with a wind shader, distant animals as flipbook impostors.
- **Far field (> 30 m):** build each vista at full quality offline (Blender, or Unreal where the licence allows), render a 360° cubemap at seated eye height, and ship it as the skybox. Parallax barely shows beyond about 30 m, so the far view can be top quality for the cost of one texture, and it works from both seats.
- **Real horizons:** the free [Copernicus DEM]({dem_url}) gives real terrain, for example the Welsh Marches for the Britons and the Orkhon valley for the Mongols.
- **Reuse** from the piece picks: the Leartes castle (Japanese keep and walls), the OCTAGON yurt pack (ger camp, rugs, chests), Crusader Castle (the Britons' distant castle) and the 3D Bear horses (the Mongol herd).
- **Passthrough mode** needs only the board set, bases, a shadow catcher and a quieter mix.

## 6. Shared picks

{self.shared_detail_md()}

## 7. Music

- **Plan:** one composer, with period-instrument session players per civ. 17 cues: a main-menu theme plus a civ theme, match bed, win cue and loss cue for each civ, about {minutes} minutes in all.
- **Estimate:** the [2025 GameSoundCon survey](https://www.gamesoundcon.com/post/gamesoundcon-game-audio-industry-survey-2025) puts indie rates at ${rate_low} (median) to ${rate_high} (average) per finished minute, so **${t.music_low:,}–{t.music_high:,}** (about ₹{t.music_low_inr / 1e5:.1f}–{t.music_high_inr / 1e5:.1f} lakh) before players' fees.
- **Inputs already picked** for the stingers can feed the composer: ERA II Medieval Legends, Sonuscore Mongolian Voices, the Splice throat-singing pack, Loopmasters Teponaztli, Voices of the Aztecs, Sonica Taiko; plus the new Huehuetl loops.
- **Libraries were rejected.** The ones found are generic "medieval" or "Japanese" mood music on later or modern instruments (lute dances from the 16th century, shamisen-led tracks, electronica). Each civ's file lists the instruments that fit its period.
- **Rights:** the contract should cover the game, the trailer and store videos, with no Content ID claims on them.

## 8. Store art

Meta's [store asset guidelines](https://developers.meta.com/horizon/resources/asset-guidelines/) (updated May 2026). Templates: [metaque.st/storetemplates](https://metaque.st/storetemplates).

| Asset | Size | Rules |
|---|---|---|
{store}

Branded art carries the exact app title in the safe area, with no taglines, badges or prices. Render covers and screenshots in-engine; commission the logo.

## 9. Cost

Top picks only, each counted once; items reused from the piece picks aren't counted again.

- **Fab subtotal: ₹{t.tally.inr:,.0f}** (incl. GST, often sale prices)
- **Other stores: ${t.tally.usd:,.2f}**
- **World & game total: about ₹{t.combined_inr:,.0f}** at ₹{rate:.0f}/US$
- **With the piece picks: about ₹{t.grand_inr:,.0f}**
- **Not included:** the music commission (§7), the logo, emblem artwork if commissioned, and session fees.

{self.cost_md()}

**Free picks:** {free}.

## 10. Gaps and how to fill them

| Gap | Route |
|---|---|
{gaps}

## 11. Accuracy flags

Flagged only; the civ kits are unchanged.

{flags}

## 12. Rejected candidates

| Candidate | Why |
|---|---|
{rejected}

## 13. Next steps

1. Decide the seat-height proposals (§11) and fold them into the civ kits.
2. Download the free picks and buy the paid ones while the Fab sales last.
3. Email Thomas Kole to confirm game use of the Tenochtitlan file, and add its CC BY credit.
4. Build one civ's surroundings end to end (Aztecs or Japanese have the strongest inputs), render its cubemap, and profile on a Quest 3 against §4.
5. Brief the music commission with the civ kits and the instrument lists in each civ file.
6. Add a row to [Game/CREDITS.md](../../Game/CREDITS.md) for every imported asset, including the CC BY and Copernicus notices.
7. Design the endgame sequences (clip README §3), then source them.
"""

    # ------------------------------------------------------------ board

    def board_data(self) -> dict[str, Any]:
        def refs(rs):
            return [dict(id=a, use=u) for a, u in pairs(rs)]

        t = self.totals()
        used: set[str] = set()
        civs = []
        for civ in self.ds.civs:
            its = []
            for x in self.civ_items(civ["id"]):
                used.update(aid for aid, _ in pairs(x["top"] + x["runner"]))
                its.append(
                    dict(
                        item=x["item"],
                        name=self.item_name[x["item"]],
                        summary=x["summary"],
                        tier=self.item_tier[x["item"]],
                        status=x["status"],
                        top=refs(x["top"]),
                        runner=refs(x["runner"]),
                        custom=x["custom"],
                        accuracy=x["accuracy"],
                        fixes=x["fixes"],
                    )
                )
            civs.append(dict(id=civ["id"], name=civ["name"], period=civ["period"], palette=palette(civ), items=its))
        shared = []
        for x in self.w.shared_items:
            used.update(aid for aid, _ in pairs(x["top"] + x["runner"]))
            shared.append(
                dict(
                    group=x["group"],
                    item=x["item"],
                    name=x["name"],
                    tier=x["tier"],
                    status=x["status"],
                    why=x["why"],
                    top=refs(x["top"]),
                    runner=refs(x["runner"]),
                    custom=x["custom"],
                )
            )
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
                reused=self.reused(aid),
                alt=[dict(store=y["store"], url=y["url"], price=money_full(y["price"])) for y in a.get("alt", [])],
            )
        c, tiers = self.counts()
        review = self.w.review
        return dict(
            asOf=self.as_of,
            itemOrder=self.item_order,
            itemName=self.item_name,
            civs=civs,
            shared=shared,
            assets=assets,
            counts=c,
            tiers=tiers,
            totals=dict(
                inr=t.tally.inr,
                usd=t.tally.usd,
                combinedInr=t.combined_inr,
                pieceInr=t.piece_combined_inr,
                grandInr=t.grand_inr,
                rate=self.ds.usd_to_inr,
                musicLow=t.music_low,
                musicHigh=t.music_high,
                unknown=[self.asset(a)["name"] for a in t.tally.unknown],
            ),
            storeArt=[dict(asset=s["asset"], size=s["size"], rules=s["rules"]) for s in self.w.store_art],
            online=self.w.online,
            notRecommended=[dict(name=n["name"], why=n["why"]) for n in self.w.not_recommended],
            flags=[dict(scope=f["scope"], text=f["text"]) for f in review.flags],
            gaps=[dict(gap=g["gap"], route=g["route"]) for g in review.gaps],
            rejected=[dict(name=r["name"], url=r["url"], why=r["why"]) for r in review.rejected],
        )
