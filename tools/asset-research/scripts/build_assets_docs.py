"""Render the ChessVR asset-pick docs and the board data from assets_data.py.

Usage: python3 build_assets_docs.py <out_dir>
Writes <out_dir>/docs/piece-clips/assets/{README,britons,mongols,aztecs,japanese}.md
and <out_dir>/board-data.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assets_data as D  # noqa: E402

USD_TO_INR = 95.0  # approximate mid-2026 rate, only for the combined estimate

CIVS = [
    dict(id="britons", name="Britons", period="c. 1270–1420", sheet="../pilot/britons.md",
         palette=[("Heraldic red", "#A3262A"), ("Gold", "#C9A227"), ("Oak", "#6B4A2B")]),
    dict(id="mongols", name="Mongols", period="c. 1206–1260", sheet="../pilot/mongols.md",
         palette=[("Sky blue", "#3A7CA5"), ("Felt white", "#EDE6D6"), ("Saddle red", "#B23A2E")]),
    dict(id="aztecs", name="Aztecs", period="c. 1428–1519", sheet="../pilot/aztecs.md",
         palette=[("Turquoise", "#1A9E8F"), ("Quetzal green", "#2E7D32"), ("Cochineal red", "#B0182F")]),
    dict(id="japanese", name="Japanese", period="Sengoku, c. 1467–1600", sheet="../pilot/japanese.md",
         palette=[("Lacquer black", "#1C1C1C"), ("Vermilion", "#D23B26"), ("Gold", "#C9A227")]),
]
PIECE_ORDER = ["king", "queen", "rook", "bishop", "knight", "pawn"]
PIECE_NAME = {p: p.capitalize() for p in PIECE_ORDER}
STATUS_LABEL = {"pick": "Ready to buy", "kitbash": "Kitbash", "gap": "Gap"}
CHECK_LABEL = {"seen": "✓ seen", "listing": "◐ listing read", "unverified": "○ not verified"}


def money(price):
    a, c = price["amount"], price["currency"]
    if a is None:
        return price.get("label") or "check listing"
    if a == 0:
        return price.get("label") or "Free"
    if c == "INR":
        s = f"₹{a:,.0f}"
    else:
        s = f"${a:,.2f}".replace(".00", "")
    return s


def money_full(price):
    s = money(price)
    lab = price.get("label")
    if price["amount"] not in (None, 0) and lab:
        s += f" ({lab})"
    return s


def asset(aid):
    a = D.ASSETS[aid]
    return a


def link(aid):
    a = asset(aid)
    return f"[{a['name']}]({a['url']})"


def src(aid):
    a = asset(aid)
    return f"{a['store']} · {money_full(a['price'])}"


def items_cell(block):
    parts = [f"{link(aid)} ({use})" for aid, use in block["items"]]
    if block["custom"]:
        parts.append("**Custom:** " + "; ".join(block["custom"]))
    return "<br>".join(parts) if parts else "—"


def piece_md(p):
    m = p["model"]
    lines = []
    lines.append(f"### {PIECE_NAME[p['piece']]}: {p['role']} · `{p['civ']}.{p['piece']}`")
    lines.append("")
    lines.append(f"**Status:** {STATUS_LABEL[m['status']]}")
    lines.append("")
    lines.append("| Asset | Pick | Where · price | Notes |")
    lines.append("|---|---|---|---|")
    for i, (aid, use) in enumerate(m["top"]):
        a = asset(aid)
        label = "Model" if i == 0 else "Model (also)"
        lines.append(f"| {label} | {link(aid)} by {a['seller']} | {src(aid)} | {use}. {a['licence']}; {a['formats']}. {CHECK_LABEL[a['check']]} |")
    for aid, use in m["runner"]:
        a = asset(aid)
        lines.append(f"| Runner-up | {link(aid)} by {a['seller']} | {src(aid)} | {use}. {CHECK_LABEL[a['check']]} |")
    lines.append(f"| Animation | {items_cell(p['animation'])} | | |")
    lines.append(f"| SFX | {items_cell(p['sfx'])} | | |")
    lines.append(f"| VFX | {items_cell(p['vfx'])} | | |")
    lines.append("")
    lines.append(f"**Accuracy:** {m['accuracy']}")
    lines.append("")
    lines.append("**Before use:**")
    for f in m["fixes"]:
        lines.append(f"- {f}")
    lines.append("")
    return "\n".join(lines)


def top_asset_ids():
    ids = []
    for p in D.PIECES:
        for aid, _ in p["model"]["top"]:
            ids.append(aid)
        for blk in ("animation", "sfx", "vfx"):
            for aid, _ in p[blk]["items"]:
                ids.append(aid)
    seen, out = set(), []
    for i in ids:
        if i not in seen:
            seen.add(i)
            out.append(i)
    return out


def totals():
    inr = usd = 0.0
    unknown, free = [], []
    for aid in top_asset_ids():
        pr = asset(aid)["price"]
        if pr["amount"] is None:
            unknown.append(aid)
        elif pr["amount"] == 0:
            free.append(aid)
        elif pr["currency"] == "INR":
            inr += pr["amount"]
        else:
            usd += pr["amount"]
    return dict(inr=round(inr, 2), usd=round(usd, 2), unknown=unknown, free=free,
                combined_inr=round(inr + usd * USD_TO_INR, 0))


def used_by(aid):
    """Pieces that use this asset as a top pick (runner-ups don't count)."""
    out = []
    for p in D.PIECES:
        uses = any(a == aid for a, _ in p["model"]["top"])
        for blk in ("animation", "sfx", "vfx"):
            uses = uses or any(a == aid for a, _ in p[blk]["items"])
        if uses:
            out.append(f"{p['civ']}.{p['piece']}")
    return out


def civ_doc(civ):
    pieces = [p for p in D.PIECES if p["civ"] == civ["id"]]
    pieces.sort(key=lambda p: PIECE_ORDER.index(p["piece"]))
    counts = {s: sum(1 for p in pieces if p["model"]["status"] == s) for s in STATUS_LABEL}
    # shared purchases within this civ
    shared = {}
    for p in pieces:
        for aid, _ in p["model"]["top"]:
            shared.setdefault(aid, set()).add(p["piece"])
    shared_rows = [(aid, sorted(v, key=PIECE_ORDER.index)) for aid, v in shared.items() if len(v) > 1]
    out = []
    out.append(f"# {civ['name']}: asset picks")
    out.append("")
    out.append(f"How these were picked: [assets/README.md](README.md) · Shot sheets: [pilot/{civ['id']}.md]({civ['sheet']}) · Framework: [piece-clips/README.md](../README.md)")
    out.append("")
    out.append(f"Period from the civ kit: **{civ['period']}**. Prices as shown on {D.AS_OF}; Fab prices are in ₹ incl. 18% GST, and sales end.")
    out.append("")
    out.append(f"Models: **{counts['pick']} ready to buy**, **{counts['kitbash']} kitbash**, **{counts['gap']} gap**.")
    out.append("")
    if shared_rows:
        out.append("**One purchase, several pieces:**")
        out.append("")
        for aid, ps in shared_rows:
            out.append(f"- {link(aid)} ({src(aid)}): {', '.join(PIECE_NAME[x] for x in ps)}")
        out.append("")
    out.append("Legend: ✓ seen = listing read and preview image checked · ◐ listing read · ○ not verified (store blocks automated reading; check screenshots before buying).")
    out.append("")
    out.append("---")
    out.append("")
    for p in pieces:
        out.append(piece_md(p))
        out.append("---")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def matrix_md():
    rows = ["| Civ | King | Queen | Rook | Bishop | Knight | Pawn |", "|---|---|---|---|---|---|---|"]
    for civ in CIVS:
        cells = []
        for pc in PIECE_ORDER:
            p = next(x for x in D.PIECES if x["civ"] == civ["id"] and x["piece"] == pc)
            cells.append(STATUS_LABEL[p["model"]["status"]])
        rows.append(f"| [{civ['name']}]({civ['id']}.md) | " + " | ".join(cells) + " |")
    return "\n".join(rows)


def cost_md(t):
    lines = ["| Item | Where | Price | Used by |", "|---|---|---|---|"]
    for aid in top_asset_ids():
        a = asset(aid)
        lines.append(f"| {link(aid)} | {a['store']} | {money_full(a['price'])} | {', '.join(used_by(aid))} |")
    return "\n".join(lines)


def readme(t):
    pieces_total = len(D.PIECES)
    counts = {s: sum(1 for p in D.PIECES if p["model"]["status"] == s) for s in STATUS_LABEL}
    unknown_names = ", ".join(link(a) for a in t["unknown"])
    flags = "\n".join(f"- **`{k}`**: {v}" for k, v in D.FLAGS)
    rejected = "\n".join(f"| [{n}]({u}) | {why} |" for n, u, why in D.REJECTED)
    gaps = "\n".join(f"| {g} | {r} |" for g, r in D.GAPS)
    return f"""# Asset picks for the pilot civs

The most advanced, historically accurate assets found for every piece of the 4 pilot civs (24 pieces), covering models, animations, sound effects and VFX. Researched {D.AS_OF}.

Everything else the game needs (surroundings, board sets, ambience, music, UI, XR tech and store art) is in [docs/game-assets/](../../game-assets/README.md).

| File | What it is |
|---|---|
| `README.md` (this file) | How picks were judged, the Quest budget, licences, shared picks, cost, gaps, flags, rejects |
| [britons.md](britons.md) | Britons: 6 pieces |
| [mongols.md](mongols.md) | Mongols: 6 pieces |
| [aztecs.md](aztecs.md) | Aztecs: 6 pieces |
| [japanese.md](japanese.md) | Japanese: 6 pieces |

## 1. At a glance

{matrix_md()}

Models: **{counts['pick']} ready to buy**, **{counts['kitbash']} kitbash** (bought parts plus small custom pieces), **{counts['gap']} gap** (nothing accurate exists; commission). Every piece has animation, SFX and VFX picks, plus a short list of custom moves and effects.

- **Strongest civ: Britons.** One pack, The Tales Factory's *Medieval Civilians & Soldiers*, covers the King, Queen, Knight's rider and Pawn. It ships Unity-ready with a Humanoid rig and 6 LODs.
- **Weakest civ: Aztecs.** No accurate rigged jaguar or eagle warrior, commoner in cotton armour, or *acalli* exists. Two good buys anchor the rest: CharacterCarl's *Aztec Priest*, and an accurate *Aztec Weapon Pack* with step-fret *chimalli* and *macuahuitl*.

## 2. How picks were judged

Licence is pass/fail. Candidates that passed were ranked on accuracy, then quality, then Quest effort, then price.

1. **Accurate.** Fits the civ kit's period and the piece's concept, and avoids everything on the kit's "things to avoid" list. ✓ means the listing was read and its preview image checked by eye. ◐ means only the listing was read. ○ means the store blocks automated reading, so the facts come from search results.
2. **Advanced.** PBR textures, clean topology, a humanoid rig that Unity's Humanoid or Mixamo can retarget, and LODs where offered. A dense source is fine when its detail can be baked into normal maps.
3. **Quest fit.** See §3.
4. **Licence and IP.** The licence must allow a commercial Quest game built in Unity. Excluded: CC-BY-NC, editorial, personal-use-only and UE-Only licences, game rips, fan art of other IP, and AI-generated marketplace models (quality and provenance). The [IP rules](../README.md#7-ip-and-history-rules) also apply: no real clan *mon*, no Rising Sun flag, no Tudor roses.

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
- Effects follow the [VR rules](../README.md#6-vr-rules): at most 2 particle systems and 1 dynamic light per clip.
- Use the built-in Particle System, not VFX Graph, which has limited mobile support.

## 4. Licences and formats

- **Fab Standard licence** (Personal and Professional tiers have the same rights). Fab's summary says you may "use the assets with any compatible tools (usage is not limited to Unreal Engine)" and ship them inside your game, but not resell them on their own ([fab.com/cla](https://www.fab.com/cla)).
- **Legacy "UE Marketplace License"** (moved from the old Unreal Marketplace). It can be used in other engines unless the listing is marked **UE-Only**. Check each listing before buying.
- **Unreal-only formats.** Many Fab picks ship only as Unreal projects. Export them once through the free Unreal Editor (FBX for meshes and clips), then import into Unity.
- **Fab prices** are what Fab showed for this account on {D.AS_OF}, in ₹ including 18% GST, often at sale prices. Other stores are in US$.
- **Unity Asset Store:** standard EULA. **Superhive:** royalty-free, no resale of parts. **Mixamo:** free for commercial games. **MoCap Online:** royalty-free commercial.
- **Instrument sample libraries** are licensed mainly for music. Before using single hits as game sounds, confirm the EULA allows it.

## 5. Shared picks across civs

| Need | Pick | Covers |
|---|---|---|
| Small horse (pony build) | {link('bear-viking-horse')} ({src('bear-viking-horse')}): Icelandic build with 49 rider clips | Mongol King, Queen, Knight, Pawn's pony; Japanese Knight |
| Warhorse | {link('bear-knight-horse')} ({src('bear-knight-horse')}): use the cloth caparison, not the plate barding | Britons Knight |
| Mounted archery | {link('necturus-horse-archer')} ({src('necturus-horse-archer')}): retarget its rider clips | Mongol Queen, Japanese Knight |
| Optional riding framework | {link('malbers-hap')} ({src('malbers-hap')}): 132 rider clips, mounted bow and melee | Not needed for scripted clips |
| Base motion | {link('kev-basic')}, {link('mixamo')} (free) | Walks, marches, kneels, bows |
| Weapons | {link('kev-archer')}, {link('mocap-spear')}, {link('rapa-katana')} | Bows, polearms (bill, yari, naginata), katana |
| Leaps | {link('parkour-pack')} | Aztec eagle and jaguar warriors |
| Custom moves | {link('move-one')} | Moves no library has (fan, censer, lasso, drum, tug, *iai* draw) |
| Base SFX | {link('sonniss-2026')} (free), {link('boom-medieval')}, {link('boom-horses')} | Foley, weapons, armour, hooves |
| Defeat fades | {link('urp-dissolve')} | Fade into feathers, ink, smoke or gold dust (all civs) |
| Smoke, dust, fire | {link('stylized-smoke')}, {link('unity-particle-pack')}, {link('vefects-fire')} | All civs |

## 6. Cost of the top picks

Top picks only (runner-ups excluded), each item counted once:

- **Fab subtotal: ₹{t['inr']:,.0f}** (incl. GST, sale prices)
- **Other stores: ${t['usd']:,.2f}**
- **Combined: about ₹{t['combined_inr']:,.0f}** at ₹{USD_TO_INR:.0f}/US$ (approximate; check the rate when buying)
- **Not included:** prices still to confirm for {unknown_names}, and the commissions in §7.

{cost_md(t)}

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
6. Fix the wording of [README §7](../README.md#7-ip-and-history-rules). It says all models are "original"; with bought assets it should say "original or licensed".
7. Brief the commissions in §7 with the civ kits and these docs.
"""


def board_data(t):
    """Compact data for the board: assets listed once, pieces refer to them by id."""
    def ref(aid, use):
        return dict(id=aid, use=use)
    used = set()
    civs = []
    for civ in CIVS:
        ps = []
        for pc in PIECE_ORDER:
            p = next(x for x in D.PIECES if x["civ"] == civ["id"] and x["piece"] == pc)
            m = p["model"]
            for aid, _ in m["top"] + m["runner"]:
                used.add(aid)
            for blk in ("animation", "sfx", "vfx"):
                for aid, _ in p[blk]["items"]:
                    used.add(aid)
            ps.append(dict(
                piece=pc, name=PIECE_NAME[pc], role=p["role"], status=m["status"],
                top=[ref(a, u) for a, u in m["top"]], runner=[ref(a, u) for a, u in m["runner"]],
                accuracy=m["accuracy"], fixes=m["fixes"],
                animation=dict(items=[ref(a, u) for a, u in p["animation"]["items"]], custom=p["animation"]["custom"]),
                sfx=dict(items=[ref(a, u) for a, u in p["sfx"]["items"]], custom=p["sfx"]["custom"]),
                vfx=dict(items=[ref(a, u) for a, u in p["vfx"]["items"]], custom=p["vfx"]["custom"]),
            ))
        civs.append(dict(id=civ["id"], name=civ["name"], period=civ["period"], palette=civ["palette"], pieces=ps))
    assets = {}
    for aid in sorted(used):
        a = asset(aid)
        assets[aid] = dict(name=a["name"], seller=a["seller"], store=a["store"], url=a["url"],
                           price=money_full(a["price"]), check=a["check"], licence=a["licence"],
                           formats=a["formats"], specs=a["specs"], kind=a["kind"],
                           alt=[dict(store=x["store"], url=x["url"], price=money_full(x["price"])) for x in a.get("alt", [])])
    counts = {s: sum(1 for p in D.PIECES if p["model"]["status"] == s) for s in STATUS_LABEL}
    return dict(asOf=D.AS_OF, civs=civs, assets=assets, counts=counts,
                totals=dict(inr=t["inr"], usd=t["usd"], combinedInr=t["combined_inr"], rate=USD_TO_INR,
                            unknown=[asset(a)["name"] for a in t["unknown"]]),
                flags=[dict(piece=k, text=v) for k, v in D.FLAGS],
                gaps=[dict(gap=g, route=r) for g, r in D.GAPS],
                rejected=[dict(name=n, url=u, why=w) for n, u, w in D.REJECTED])


def main():
    out = sys.argv[1]
    d = os.path.join(out, "docs", "piece-clips", "assets")
    os.makedirs(d, exist_ok=True)
    t = totals()
    with open(os.path.join(d, "README.md"), "w") as f:
        f.write(readme(t))
    for civ in CIVS:
        with open(os.path.join(d, f"{civ['id']}.md"), "w") as f:
            f.write(civ_doc(civ))
    bd = board_data(t)
    with open(os.path.join(out, "board-data.json"), "w") as f:
        json.dump(bd, f, ensure_ascii=False, indent=1)
    # The board now has a second (world & game) view, so build_game_assets_docs.py renders it.
    tpl = os.path.join(os.path.dirname(os.path.abspath(__file__)), "board_template.html")
    if os.path.exists(tpl) and "--board" in sys.argv:
        payload = json.dumps(bd, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        html = open(tpl).read().replace("__BOARD_DATA__", payload)
        os.makedirs(os.path.join(out, "board"), exist_ok=True)
        with open(os.path.join(out, "board", "chessvr-asset-board.html"), "w") as f:
            f.write(html)
        print("board html bytes:", len(html.encode("utf-8")))
    # sanity checks
    assert len(D.PIECES) == 24, len(D.PIECES)
    for civ in CIVS:
        got = sorted(p["piece"] for p in D.PIECES if p["civ"] == civ["id"])
        assert got == sorted(PIECE_ORDER), (civ["id"], got)
    for p in D.PIECES:
        for blk in ("animation", "sfx", "vfx"):
            assert p[blk]["items"] or p[blk]["custom"], (p["civ"], p["piece"], blk)
        for aid, _ in p["model"]["top"] + p["model"]["runner"]:
            assert aid in D.ASSETS, aid
        for blk in ("animation", "sfx", "vfx"):
            for aid, _ in p[blk]["items"]:
                assert aid in D.ASSETS, aid
    print("pieces:", len(D.PIECES), "assets:", len(D.ASSETS))
    print("totals:", json.dumps({k: v for k, v in t.items() if k not in ('unknown', 'free')}))
    print("unknown-price top picks:", [D.ASSETS[a]["name"] for a in t["unknown"]])
    print("free top picks:", [D.ASSETS[a]["name"] for a in t["free"]])
    print("status counts:", {s: sum(1 for p in D.PIECES if p['model']['status'] == s) for s in STATUS_LABEL})


if __name__ == "__main__":
    main()
