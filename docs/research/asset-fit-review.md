# Asset fit review (4 Dec 2026)

Every asset pick in [data/asset-research](../../data/README.md) was checked against what it is meant to be: the piece's concept in its shot sheet ([pilot/](../piece-clips/pilot/)) and its civ kit (period, materials, things to avoid). This is a review only. The data and the generated [asset picks](../asset-picks/pieces/README.md) are unchanged until the team agrees the grades below.

**Grades.** *Fits*: use as planned. *Fixable*: the right subject, and the fixes already listed are small. **Bad fit**: the pick doesn't show the described thing, or its defining features or period are wrong, so fixing it is most of the work. Make it instead.

**In short:** 14 picks are bad fits: 9 piece models and 5 world, VFX or audio items. The Aztecs are hit hardest: five of their six pieces have no model that shows the described figure. One sample, the Aztec war canoe, has been built in-house to test the route most fixes need: [tools/procedural-art](../../tools/procedural-art/README.md).

## 1. Bad fits

### Piece models

| # | Piece and what it should show | Current pick (status) | Why it doesn't fit | Make it via |
|---|---|---|---|---|
| 1 | `aztecs.queen`: jaguar warrior in a pelt suit | Aztec Weapon Pack (Gap) | Props only: no body, no suit | Commission A |
| 2 | `aztecs.knight`: eagle warrior, eagle-head helmet, arms spread like wings | Aztec Weapon Pack (Gap) | Props only | Commission A |
| 3 | `aztecs.pawn`: commoner in quilted cotton armour (*ichcahuipilli*) | Aztec Weapon Pack (Gap) | Props only | Commission A |
| 4 | `aztecs.king`: Huey Tlatoani with the turquoise diadem (*xiuhhuitzolli*), feathered cloak and staff | Aztec Priest by CharacterCarl (Kitbash) | None of the three defining features are in the model. It is also the Bishop's body, so King and Bishop would read alike at 2 m. Keep the Priest for the Bishop only | Commission A (regalia) |
| 5 | `aztecs.rook`: dugout war canoe (*acalli*) with a shield wall | Aztec Weapon Pack (Kitbash) | Only the shields exist; there is no hull, crew or paddles to buy | In-house hard-surface. **Sample built** (§3) |
| 6 | `mongols.bishop`: shaman (*böö*) with a frame drum and felt cap | Mongol (set) base body (Gap) | A base body; the drum, cap and costume are all new | Commission B |
| 7 | `japanese.bishop`: *sōhei* with *kesa-zukin* cowl, robes, *naginata*, *geta* | Samurai Warriors base body (Kitbash) | Graded Kitbash, but every defining feature is new work | Commission B |
| 8 | `japanese.king`: daimyo in a *jinbaori*, with a *gunbai* | Medieval Japanese Samurai Rigged, Superhive, $60 (Ready to buy) | Its listing calls it "edo period". Its crescent crest is Date Masamune's, and the kit bans real clan marks. About 4M polygons with no animations, so it needs a full retopology | Use the runner-up, Samurai Warriors high-rank armour (already bought for 4 pieces), plus an in-house *jinbaori* and *gunbai*. Saves $60 |
| 9 | `britons.rook`: Edwardian round tower with arrow slits and a portcullis | Crusader Castle, Fab, Unreal-only (Kitbash) | A Levantine kit with hoardings and desert props. Edwardian drum towers (Harlech, Beaumaris) are simple shapes to build | In-house tower kit |

### World, VFX and audio

| # | Item and what it should show | Current pick | Why it doesn't fit | Make it via |
|---|---|---|---|---|
| 10 | `britons` far backdrop: an Edwardian concentric castle | Crusader Castle towers, "arranged into a concentric plan" | The same Levantine kit as #9; it can't be rearranged into Harlech | The #9 tower kit, rendered into the cubemap |
| 11 | `mongols` near field: dais, rugs and seats beside the player | OCTAGON "Medieval Turco Mongol Yurt Pack" | Turkic and Anatolian styling, the reason Steppe Nomad Camp was rejected, in the spot the player looks at most | In-house felt (*shirdeg*) rugs, low table and dais |
| 12 | `mongols` mid field: feather-grass and wormwood steppe | FreshCan Steppe Environment, Unreal-only | Anatolian plant atlases, poplars, willows and a lake. Once those are deleted, little is left | In-house grass and wormwood alpha cards |
| 13 | Copal, juniper, incense, matchlock and beacon smoke (6 pieces) | Free Stylized Smoke Effects Pack, Free Fire VFX | A stylised look next to photoreal pieces. The world pass rejected Samurai Town for the same mismatch | One in-house soft-smoke flipbook with particle presets |
| 14 | UI sounds for all four civs | User Interface SFX Vol. 1 – Medieval RPG GUI Sounds ($25) | European fantasy flavour on Japanese, Aztec and Mongol menus | In-house neutral wood and stone taps, recorded in the same session as the board foley gap |

### Fixable, and fits

- **Fixable** (keep, and do the listed fixes): `britons.king`, `.queen`, `.knight`, `.pawn` (the Tales Factory pack holds both the great-helm and the bascinet looks, so decide the [Britons look](../asset-picks/pieces/README.md#8-accuracy-flags-for-the-shot-sheets) first), `britons.bishop`, `mongols.king`, `.queen`, `.knight`, `.pawn`, `mongols.rook` (check the Bullock Ox Cattle aren't humped zebu before buying), `japanese.queen`, `.rook`, `.knight`, `.pawn`, `aztecs.bishop`, the Aztec maize, the Japanese pines and castle backdrop, and Stylized Water 3 (test it on Quest).
- **Fits:** the Tenochtitlan backdrop, Poly Haven and ambientCG materials, the fonts, the XR packages, Wooden Chess Sounds, Ink Sword Slash, the dissolve shader, Taiko, Teponaztli and Nagual.
- **Check before buying:** Mongolian Voices – Ancient Phrases ($99.99) is picked for a *sustained* throat-sung drone. If it only holds phrases, the Splice throat-singing pack covers the need.
- **The parkour pack** (Aztec Queen and Knight) gives only the crouch, take-off and landing. The pounce rhythm and the wing-spread glide are custom moves either way.

### Risks that cut across picks

- **Footprint.** Multi-body pieces must sit on a 5.2 cm base in an 8 cm square: the Mongol pawn and its pony (16 of them), the ger cart and two oxen, every rider and horse. Store models at real proportions will need horses and oxen shrunk well below their riders. The pony-per-pawn concept also adds 8 horses per side, far beyond the pawn's 8k-triangle budget.
- **Style.** The pieces come from more than 8 artists plus the commissions. Fix one texel density and one shading reference before buying more.

## 2. How to make them

| Route | Covers | How | Output |
|---|---|---|---|
| In-house hard-surface | #5 canoe, #9–10 tower and castle kit, #11 rugs, dais and table; also the props already listed as custom (crown, bill, lance, censer, *gunbai*, *urga*, *tug*, frame drum, *naginata*, *yumi*, saddles) | One script per asset in [tools/procedural-art](../../tools/procedural-art/README.md), with its textures drawn by the same script | GLB, with the part names the clips animate |
| Commission A: one Mexica body and rig, four costumes | #1–4 | One brief: body, Humanoid rig, jaguar suit, eagle suit with *cuauhtli* helmet, *ichcahuipilli*, tlatoani regalia. References: Codex Mendoza, Florentine Codex. Weapons from the Aztec Weapon Pack | FBX; ≤ 8k triangles (pawn), ≤ 15k (others); 2K PBR |
| Commission B: costumes on bought bodies | #6 shaman, #7 *sōhei*, #8 *jinbaori* | A costume artist on the Mongol (set) and Samurai Warriors bodies. The *gunbai*, *naginata*, *geta* and frame drum come from the hard-surface route | FBX on the existing rigs |
| In-house foliage cards | #12 | Alpha-card atlas of feather grass (*Stipa*) and wormwood, with the wind shader | Atlas and card meshes |
| In-house VFX | #13 | A noise-based 8×8 smoke flipbook, plus Particle System presets inside the budget of 2 systems per clip | Texture and presets |
| In-house audio | #14 | Record or synthesise wood and stone taps, at matched loudness | WAV, 48 kHz |

When an asset is accepted: update its entry in `data/asset-research/` (status, picks, custom list), run `python -m asset_research build`, and add a row to [Game/CREDITS.md](../../Game/CREDITS.md) for any third-party input.

## 3. Sample: the Aztec war canoe

Built by [tools/procedural-art/acalli.py](../../tools/procedural-art/acalli.py) for review. It replaces the greybox's primitive canoe and keeps its part names and pivots (`Hull`, `Crew`, `Shields`, `Paddles`), so the castling clip in `AztecKingRecords` runs on it unchanged. It adds a `Banner`, because the castling settle has both pieces lift "their shields and banners".

- 6,500 triangles (the Rook's budget is 25,000). 7.0 × 5.2 cm on an 8 cm square, 7.6 cm tall to the banner plume.
- One material and one 1024 px atlas: adze-marked wood, three original step-fret *chimalli* with feather fringes and woven-cane backs, quilted cotton, feathers, the banner and the base.
- White and Black differ in feather colours, as the kit says, and in their bases.
- The three paddlers are stand-ins until the Aztec Pawn commission (#3).
- Checks: part names, pivots, footprint and budget pass on every build; the Khronos glTF Validator reports no errors or warnings.

Open questions for the review: the crew's size against the hull, whether to keep the banner, the shield designs, and whether the Black side's contrast is enough at 2 m.
