"""Render ChessVR's non-piece asset docs and the combined board (pieces + world & game).

Usage: python3 build_game_assets_docs.py <out_dir>
Writes <out_dir>/docs/game-assets/{README,britons,mongols,aztecs,japanese}.md,
<out_dir>/board-data.json (pieces + world) and <out_dir>/board/chessvr-asset-board.html.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assets_data as D  # noqa: E402
import game_assets_data as G  # noqa: E402
import build_assets_docs as B  # noqa: E402

STATUS_LABEL = {"pick": "Ready", "kitbash": "Kitbash", "make": "Make in-house", "gap": "Gap"}
CHECK_LABEL = B.CHECK_LABEL
MUSIC_MINUTES = 25
MUSIC_RATE_LOW, MUSIC_RATE_HIGH = 407, 618  # GameSoundCon 2025, indie median and average per finished minute


def asset(aid):
    if aid in G.ASSETS:
        return G.ASSETS[aid]
    return D.ASSETS[aid]


def reused(aid):
    return aid not in G.ASSETS and aid in D.ASSETS


def cell(s):
    return str(s).replace("|", "\\|")


def link(aid):
    a = asset(aid)
    return f"[{cell(a['name'])}]({a['url']})"


def src(aid):
    a = asset(aid)
    s = f"{a['store']} · {B.money_full(a['price'])}"
    if reused(aid):
        s += " (already counted in the piece picks)"
    return s


def civ_items(civ_id):
    items = [x for x in G.CIV_ITEMS if x["civ"] == civ_id]
    items.sort(key=lambda x: G.ITEM_ORDER.index(x["item"]))
    return items


def top_ids_world():
    ids = []
    for x in G.CIV_ITEMS + G.SHARED_ITEMS:
        for aid, _ in x["top"]:
            ids.append(aid)
    out, seen = [], set()
    for i in ids:
        if i not in seen:
            seen.add(i)
            out.append(i)
    return out


def totals():
    inr = usd = 0.0
    unknown, free = [], []
    for aid in top_ids_world():
        if reused(aid):
            continue
        pr = asset(aid)["price"]
        if pr["amount"] is None:
            unknown.append(aid)
        elif pr["amount"] == 0:
            free.append(aid)
        elif pr["currency"] == "INR":
            inr += pr["amount"]
        else:
            usd += pr["amount"]
    pt = B.totals()
    world_combined = round(inr + usd * B.USD_TO_INR, 0)
    music_low = MUSIC_MINUTES * MUSIC_RATE_LOW
    music_high = MUSIC_MINUTES * MUSIC_RATE_HIGH
    return dict(inr=round(inr, 2), usd=round(usd, 2), unknown=unknown, free=free, combined_inr=world_combined,
                piece_combined_inr=pt["combined_inr"], grand_inr=pt["combined_inr"] + world_combined,
                music_low=music_low, music_high=music_high,
                music_low_inr=music_low * B.USD_TO_INR, music_high_inr=music_high * B.USD_TO_INR)


def used_by(aid):
    out = []
    for x in G.CIV_ITEMS:
        if any(a == aid for a, _ in x["top"]):
            out.append(f"{x['civ']}.{x['item']}")
    for x in G.SHARED_ITEMS:
        if any(a == aid for a, _ in x["top"]):
            out.append(f"shared.{x['item']}")
    return out


def counts():
    allx = G.CIV_ITEMS + G.SHARED_ITEMS
    c = {s: sum(1 for x in allx if x["status"] == s) for s in STATUS_LABEL}
    tiers = {}
    for x in G.CIV_ITEMS:
        t = G.ITEM_TIER[x["item"]]
        tiers[t] = tiers.get(t, 0) + 1
    for x in G.SHARED_ITEMS:
        tiers[x["tier"]] = tiers.get(x["tier"], 0) + 1
    return c, tiers


# ---------------------------------------------------------------- per-civ docs

def item_md(x):
    lines = [f"### {G.ITEM_NAME[x['item']]} · tier {G.ITEM_TIER[x['item']]}", "", f"**Status:** {STATUS_LABEL[x['status']]}", ""]
    if x["top"] or x["runner"]:
        lines += ["| | Pick | Where · price | Notes |", "|---|---|---|---|"]
        for i, (aid, use) in enumerate(x["top"]):
            a = asset(aid)
            lab = "Pick" if i == 0 else "Also"
            lines.append(f"| {lab} | {link(aid)} by {cell(a['seller'])} | {cell(src(aid))} | {cell(use)}. {cell(a['licence'])}; {cell(a['formats'])}. {CHECK_LABEL[a['check']]} |")
        for aid, use in x["runner"]:
            a = asset(aid)
            lines.append(f"| Runner-up | {link(aid)} by {cell(a['seller'])} | {cell(src(aid))} | {cell(use)}. {CHECK_LABEL[a['check']]} |")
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


def civ_doc(civ):
    items = civ_items(civ["id"])
    c = {s: sum(1 for x in items if x["status"] == s) for s in STATUS_LABEL}
    out = [f"# {civ['name']}: world and audio assets", "",
           f"How these were picked: [game-assets/README.md](README.md) · Civ kit: [pilot/{civ['id']}.md](../piece-clips/pilot/{civ['id']}.md) · Piece picks: [piece-clips/assets/{civ['id']}.md](../piece-clips/assets/{civ['id']}.md)", "",
           f"Period from the civ kit: **{civ['period']}**. Prices as shown on {G.AS_OF}; Fab prices are in ₹ incl. 18% GST, and sales end.", "",
           f"Items: **{c['pick']} ready**, **{c['kitbash']} kitbash**, **{c['make']} make in-house**, **{c['gap']} gap**.", "",
           "Legend: ✓ seen = listing read and preview image checked · ◐ listing read · ○ not verified (the store blocks automated reading; check before buying).", "",
           "---", ""]
    for x in items:
        out.append(item_md(x))
        out.append("---")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------- README

def matrix_md():
    head = "| Civ | " + " | ".join(G.ITEM_NAME[i] for i in G.ITEM_ORDER) + " |"
    rows = [head, "|---" * (len(G.ITEM_ORDER) + 1) + "|"]
    for civ in B.CIVS:
        cells = []
        for it in civ_items(civ["id"]):
            cells.append(STATUS_LABEL[it["status"]])
        rows.append(f"| [{civ['name']}]({civ['id']}.md) | " + " | ".join(cells) + " |")
    return "\n".join(rows)


def civ_list_md():
    rows = ["| Asset | Tier | Britons | Mongols | Aztecs | Japanese |", "|---|---|---|---|---|---|"]
    for it in G.ITEM_ORDER:
        cells = []
        for civ in B.CIVS:
            x = next(y for y in G.CIV_ITEMS if y["civ"] == civ["id"] and y["item"] == it)
            cells.append(f"[{cell(x['summary'])}]({civ['id']}.md) ({STATUS_LABEL[x['status']]})")
        rows.append(f"| **{G.ITEM_NAME[it]}** | {G.ITEM_TIER[it]} | " + " | ".join(cells) + " |")
    return "\n".join(rows)


def shared_list_md():
    rows = ["| Group | Asset | Tier | Status | Pick | Why |", "|---|---|---|---|---|---|"]
    last = None
    for x in G.SHARED_ITEMS:
        grp = x["group"] if x["group"] != last else ""
        last = x["group"]
        picks = ", ".join(link(a) for a, _ in x["top"]) or ("; ".join(x["custom"]) if x["custom"] else "—")
        rows.append(f"| {grp} | {cell(x['name'])} | {x['tier']} | {STATUS_LABEL[x['status']]} | {picks} | {cell(x['why'])} |")
    return "\n".join(rows)


def shared_detail_md():
    rows = ["| Need | Pick | Where · price | Notes |", "|---|---|---|---|"]
    for x in G.SHARED_ITEMS:
        if not x["top"] and not x["runner"]:
            continue
        first = True
        if not x["top"]:
            rows.append(f"| {cell(x['name'])} | Make in-house: {cell('; '.join(x['custom']))} | — | |")
            first = False
        for aid, use in x["top"]:
            a = asset(aid)
            need = cell(x["name"]) if first else "↳"
            first = False
            rows.append(f"| {need} | {link(aid)} | {cell(src(aid))} | {cell(use)}. {cell(a['licence'])}. {cell(a['specs'])}. {CHECK_LABEL[a['check']]} |")
        for aid, use in x["runner"]:
            a = asset(aid)
            rows.append(f"| ↳ runner-up | {link(aid)} | {cell(src(aid))} | {cell(use)}. {CHECK_LABEL[a['check']]} |")
    return "\n".join(rows)


def cost_md():
    rows = ["| Item | Where | Price | Used by |", "|---|---|---|---|"]
    for aid in top_ids_world():
        if reused(aid):
            continue
        a = asset(aid)
        if a["price"]["amount"] == 0:
            continue
        rows.append(f"| {link(aid)} | {a['store']} | {B.money_full(a['price'])} | {', '.join(used_by(aid))} |")
    return "\n".join(rows)


def free_md(t):
    return ", ".join(link(a) for a in t["free"])


def readme(t):
    c, tiers = counts()
    flags = "\n".join(f"- **{k}**: {v}" for k, v in G.FLAGS)
    rejected = "\n".join(f"| [{n}]({u}) | {w} |" for n, u, w in G.REJECTED)
    gaps = "\n".join(f"| {g} | {r} |" for g, r in G.GAPS)
    store = "\n".join(f"| {a} | {b} | {n} |" for a, b, n in G.STORE_ART)
    online = ", ".join(G.ONLINE)
    notrec = "\n".join(f"- **{a}**: {b}" for a, b in G.NOT_RECOMMENDED)
    n_civ = len(G.CIV_ITEMS)
    n_shared = len(G.SHARED_ITEMS)
    return f"""# Assets beyond the pieces: world, audio, UI and store

Everything else the 4 pilot civs need to become a playable, shippable Quest game, beyond the 24 pieces in [piece-clips/assets](../piece-clips/assets/README.md). Researched {G.AS_OF}.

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

{matrix_md()}

{n_civ} civ items and {n_shared} shared items: **{c['pick']} ready**, **{c['kitbash']} kitbash**, **{c['make']} make in-house**, **{c['gap']} gap** ({tiers.get(1, 0)} tier 1, {tiers.get(2, 0)} tier 2).

- **Biggest cost: music.** No library is both period-accurate and original, so the plan is a commission: about ${t['music_low']:,}–{t['music_high']:,} for 25 minutes.
- **Best find: the Aztec backdrop.** Thomas Kole's *A Portrait of Tenochtitlan*, built with Aztec specialists, is a free CC BY 4.0 Blender file.
- **Weakest area: ambience.** No library covers any civ cleanly. Each bed is assembled from free beds, reused SFX and a few recordings.
- **Free tech** covers hands, haptics, spatial audio and passthrough.
- **Everything bought costs about ₹{t['combined_inr']:,.0f}** on top of the piece picks (₹{t['piece_combined_inr']:,.0f}), so about **₹{t['grand_inr']:,.0f}** for both, before commissions.

## 2. What else the game needs

### For each civ (8 × 4 = 32)

{civ_list_md()}

### Shared across civs ({n_shared})

{shared_list_md()}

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
- **Real horizons:** the free [Copernicus DEM]({G.ASSETS['copernicus-dem']['url']}) gives real terrain, for example the Welsh Marches for the Britons and the Orkhon valley for the Mongols.
- **Reuse** from the piece picks: the Leartes castle (Japanese keep and walls), the OCTAGON yurt pack (ger camp, rugs, chests), Crusader Castle (the Britons' distant castle) and the 3D Bear horses (the Mongol herd).
- **Passthrough mode** needs only the board set, bases, a shadow catcher and a quieter mix.

## 6. Shared picks

{shared_detail_md()}

## 7. Music

- **Plan:** one composer, with period-instrument session players per civ. 17 cues: a main-menu theme plus a civ theme, match bed, win cue and loss cue for each civ, about {MUSIC_MINUTES} minutes in all.
- **Estimate:** the [2025 GameSoundCon survey](https://www.gamesoundcon.com/post/gamesoundcon-game-audio-industry-survey-2025) puts indie rates at ${MUSIC_RATE_LOW} (median) to ${MUSIC_RATE_HIGH} (average) per finished minute, so **${t['music_low']:,}–{t['music_high']:,}** (about ₹{t['music_low_inr'] / 1e5:.1f}–{t['music_high_inr'] / 1e5:.1f} lakh) before players' fees.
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

- **Fab subtotal: ₹{t['inr']:,.0f}** (incl. GST, often sale prices)
- **Other stores: ${t['usd']:,.2f}**
- **World & game total: about ₹{t['combined_inr']:,.0f}** at ₹{B.USD_TO_INR:.0f}/US$
- **With the piece picks: about ₹{t['grand_inr']:,.0f}**
- **Not included:** the music commission (§7), the logo, emblem artwork if commissioned, and session fees.

{cost_md()}

**Free picks:** {free_md(t)}.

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


# ---------------------------------------------------------------- board data

def world_board_data(t):
    def ref(aid, use):
        return dict(id=aid, use=use)
    used = set()
    civs = []
    for civ in B.CIVS:
        its = []
        for x in civ_items(civ["id"]):
            for aid, _ in x["top"] + x["runner"]:
                used.add(aid)
            its.append(dict(item=x["item"], name=G.ITEM_NAME[x["item"]], summary=x["summary"], tier=G.ITEM_TIER[x["item"]], status=x["status"],
                            top=[ref(a, u) for a, u in x["top"]], runner=[ref(a, u) for a, u in x["runner"]],
                            custom=x["custom"], accuracy=x["accuracy"], fixes=x["fixes"]))
        civs.append(dict(id=civ["id"], name=civ["name"], period=civ["period"], palette=civ["palette"], items=its))
    shared = []
    for x in G.SHARED_ITEMS:
        for aid, _ in x["top"] + x["runner"]:
            used.add(aid)
        shared.append(dict(group=x["group"], item=x["item"], name=x["name"], tier=x["tier"], status=x["status"], why=x["why"],
                           top=[ref(a, u) for a, u in x["top"]], runner=[ref(a, u) for a, u in x["runner"]], custom=x["custom"]))
    assets = {}
    for aid in sorted(used):
        a = asset(aid)
        assets[aid] = dict(name=a["name"], seller=a["seller"], store=a["store"], url=a["url"],
                           price=B.money_full(a["price"]), check=a["check"], licence=a["licence"],
                           formats=a["formats"], specs=a["specs"], reused=reused(aid),
                           alt=[dict(store=y["store"], url=y["url"], price=B.money_full(y["price"])) for y in a.get("alt", [])])
    c, tiers = counts()
    return dict(asOf=G.AS_OF, itemOrder=G.ITEM_ORDER, itemName=G.ITEM_NAME, civs=civs, shared=shared, assets=assets,
                counts=c, tiers=tiers,
                totals=dict(inr=t["inr"], usd=t["usd"], combinedInr=t["combined_inr"], pieceInr=t["piece_combined_inr"],
                            grandInr=t["grand_inr"], rate=B.USD_TO_INR, musicLow=t["music_low"], musicHigh=t["music_high"],
                            unknown=[asset(a)["name"] for a in t["unknown"]]),
                storeArt=[dict(asset=a, size=b, rules=n) for a, b, n in G.STORE_ART],
                online=G.ONLINE, notRecommended=[dict(name=a, why=b) for a, b in G.NOT_RECOMMENDED],
                flags=[dict(scope=k, text=v) for k, v in G.FLAGS],
                gaps=[dict(gap=g, route=r) for g, r in G.GAPS],
                rejected=[dict(name=n, url=u, why=w) for n, u, w in G.REJECTED])


def main():
    out = sys.argv[1]
    d = os.path.join(out, "docs", "game-assets")
    os.makedirs(d, exist_ok=True)
    t = totals()
    # Piece docs too, so one command rebuilds everything.
    pd = os.path.join(out, "docs", "piece-clips", "assets")
    os.makedirs(pd, exist_ok=True)
    with open(os.path.join(pd, "README.md"), "w") as f:
        f.write(B.readme(B.totals()))
    for civ in B.CIVS:
        with open(os.path.join(pd, f"{civ['id']}.md"), "w") as f:
            f.write(B.civ_doc(civ))
    with open(os.path.join(d, "README.md"), "w") as f:
        f.write(readme(t))
    for civ in B.CIVS:
        with open(os.path.join(d, f"{civ['id']}.md"), "w") as f:
            f.write(civ_doc(civ))
    bd = B.board_data(B.totals())
    bd["world"] = world_board_data(t)
    with open(os.path.join(out, "board-data.json"), "w") as f:
        json.dump(bd, f, ensure_ascii=False, indent=1)
    tpl = os.path.join(os.path.dirname(os.path.abspath(__file__)), "board_template.html")
    payload = json.dumps(bd, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = open(tpl).read().replace("__BOARD_DATA__", payload)
    os.makedirs(os.path.join(out, "board"), exist_ok=True)
    with open(os.path.join(out, "board", "chessvr-asset-board.html"), "w") as f:
        f.write(html)
    print("board html bytes:", len(html.encode("utf-8")))

    # sanity checks
    for civ in B.CIVS:
        got = sorted(x["item"] for x in G.CIV_ITEMS if x["civ"] == civ["id"])
        assert got == sorted(G.ITEM_ORDER), (civ["id"], got)
    assert len(G.SHARED_ITEMS) == 22, len(G.SHARED_ITEMS)
    for x in G.CIV_ITEMS + G.SHARED_ITEMS:
        assert x["status"] in STATUS_LABEL, x
        assert x["top"] or x["custom"], ("no pick and no route", x.get("civ"), x["item"])
        for aid, _ in x["top"] + x["runner"]:
            assert aid in G.ASSETS or aid in D.ASSETS, aid
    unused = [k for k in G.ASSETS if not any(k == a for x in G.CIV_ITEMS + G.SHARED_ITEMS for a, _ in x["top"] + x["runner"])]
    c, tiers = counts()
    print("civ items:", len(G.CIV_ITEMS), "shared:", len(G.SHARED_ITEMS), "world assets:", len(G.ASSETS), "unused:", unused)
    print("status:", c, "tiers:", tiers)
    print("totals:", json.dumps({k: v for k, v in t.items() if k not in ("unknown", "free")}))
    print("unknown-price top picks:", [asset(a)["name"] for a in t["unknown"]])


if __name__ == "__main__":
    main()
