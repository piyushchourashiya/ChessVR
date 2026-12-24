# Japanese: piece clips (pilot)

Framework: [README](../README.md) · Templates: [civ kit](../civ-kit-template.md), [shot sheet](../clip-template.md)

## Civ kit: Japanese

| Field | Value |
|---|---|
| **Period** | Sengoku era, c. 1467–1600. Matchlocks are allowed from 1543 and castle keeps (*tenshu*) from the 1570s |
| **Civ reference** | [Japanese](../../reference/aoe2-de-civilisations.md#japanese) · region group: Central & East Asia |
| **Palette** | Lacquer black `#1C1C1C`, vermilion `#D23B26`, accent gold `#C9A227`. White side: white-laced armour. Black side: dark-blue-laced armour |
| **Materials** | Lacquered iron and leather plates, silk lacing, cedar, white plaster, clay roof tiles, paper |
| **Architecture motif** | Castle keep on a sloped stone base (*ishigaki*) |
| **Board / ambient theme** | A castle courtyard with pines and raked gravel. Wind in the pines, a distant temple bell |
| **Music motif** | Conch trumpet (*horagai*) plus a taiko strike. Shakuhachi only in the settle beat |
| **Heraldry / emblem** | **Original, invented** family crests (*mon*) on *nobori* banners and *sashimono* back-flags |
| **Shared VFX** | Ink-brush stroke trails (*sumi-e* style), gravel dust, banner snap |
| **Shared SFX** | Armour-plate rattle, sandal steps on gravel, taiko, bowstring |
| **Region reuse** | Lacquer and armour materials, plus the ink VFX, can be reused carefully for the Koreans and Chinese. They need their own architecture |
| **Things to avoid** | The Rising Sun flag, the imperial chrysanthemum, real clan crests (e.g. Tokugawa), ninja clichés, too many cherry blossoms, geisha or other stereotypes, Edo-period-only details |

### Sources to check
- Gunbai war fans and their use by commanders
- *Kabura-ya* (whistling arrows) as battle-opening signals
- The arrival of matchlocks (*tanegashima*, 1543)
- *Sōhei* (warrior monks) until Mount Hiei was destroyed in 1571
- Ashigaru rising to samurai rank in the Sengoku period

---

### `japanese.king`: King, Daimyo

**Concept:** A warlord in a *jinbaori* surcoat over armour, commanding with a war fan (*gunbai*).
**Base behaviour:** `king.stride`
**Reference:** [Japanese: Historical background](../../reference/aoe2-de-civilisations.md#japanese)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Snaps open the *gunbai* · ink stroke · fan snap | A measured stride, the surcoat swaying · gravel dust · sandals on gravel | Points the fan forward · ink stroke · *horagai* blast |
| `capture` | Points the *gunbai* at the target · ink stroke · fan snap | Strides · gravel dust · steps | The victim bows deeply and fades · ink wash · taiko, victim defeat beat |
| `special` (castling) | The keep's gate opens · — · *horagai* (full) | The daimyo walks past as the keep slides · dust · grinding and steps | *Nobori* banners rise on both pieces · banner snap · taiko flourish |

- **Path adaptation:** 1 square. Castling is 2 squares at a slower stride.
- **Quick mode:** Stride plus a fan snap.
- **Defeat beat:** Closes the fan, kneels formally (*seiza*) and fades into ink.
- **Assets:** shared: ink VFX · new: daimyo model, fan rig, castling choreography.
- **VR comfort:** No issues.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `japanese.queen`: Queen, Samurai

**Concept:** A samurai on foot who crosses the board in one fast, low dash, then draws and resheathes.
**Base behaviour:** `queen.surge`
**Reference:** [Japanese: Unique unit, Focus (infantry), Bonuses (infantry attack faster)](../../reference/aoe2-de-civilisations.md#japanese)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Takes a stance, hand on the hilt · — · armour rattle | A fast, low dash · ink-brush trail · rush of feet | Straightens up and settles the sword in its scabbard · ink fade · scabbard click |
| `capture` | Stance · — · rattle | Dash · ink trail · rush | A draw-cut as he passes. An ink stroke splits the air, the victim staggers and topples (no blood) · ink stroke · blade ring and click, victim defeat beat |
| `special` (check) | A slow draw · — · blade slide | Dash with the blade drawn · ink trail · rush | The blade points at the enemy king, and an ink stroke runs towards it · ink line · taiko |

- **Path adaptation:** The dash covers the whole path in a single motion that time-scales. The ink trail length matches the path.
- **Quick mode:** Dash plus a click.
- **Defeat beat:** Lays the sword in front of him, kneels and fades into ink.
- **Assets:** shared: ink VFX · new: samurai model, iai draw/sheathe animations.
- **VR comfort:** The blade stays low and never sweeps towards the viewer.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `japanese.rook`: Rook, castle keep

**Concept:** A multi-roofed castle keep (*tenshu*) on a sloped stone base, with gilded roof ornaments.
**Base behaviour:** `rook.slide`
**Reference:** [Japanese: Unique technologies (Yasama towers), Bonuses](../../reference/aoe2-de-civilisations.md#japanese)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | The gate shutters close · — · wood clack | A heavy slide, the roof tiles ripple · gravel dust · grinding stone | The gilded roof ornaments glint · gold glint · tile settle |
| `capture` | Matchlock barrels appear at the loopholes · — · shout | Slides · dust · grinding | A volley of smoke puffs from the loopholes, and the victim topples · smoke puffs · matchlock crackle, victim defeat beat |
| `special` (check) | The drum in the keep begins · — · taiko | Slides with the drum beating · dust · taiko and grinding | Three taiko strikes, a *nobori* banner leans towards the enemy king · banner snap · taiko ×3 |

- **Path adaptation:** The slide speed scales.
- **Quick mode:** Slide plus a glint.
- **Defeat beat:** The roofs fold down and the keep sinks into its stone base.
- **Assets:** shared: gravel dust · new: keep model, shutter rig, matchlock smoke VFX.
- **VR comfort:** The keep's height stays under 40 cm.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `japanese.bishop`: Bishop, warrior monk (*sōhei*)

**Concept:** A Buddhist warrior monk in a head cowl, carrying a *naginata* (polearm) and prayer beads.
**Base behaviour:** `bishop.glide`
**Reference:** [Japanese: Historical background](../../reference/aoe2-de-civilisations.md#japanese), plus temple communities in the Sengoku

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | The prayer beads click · — · bead click | Glides, robes flowing · faint incense · soft sutra hum | Grounds the *naginata*, a single deep bell tone · sound ripple · temple bell |
| `capture` | Lowers the *naginata* · — · beads | Glides · incense · hum | A wide sweep of the haft, and the victim topples · ink arc · haft swish and thud, victim defeat beat |
| `special` (check) | Beads · — · click | Glides · incense · hum | The temple bell tolls, a visible sound ripple runs along the diagonal towards the enemy king · ripple · long bell |

- **Path adaptation:** Same as the base glide.
- **Quick mode:** Glide plus a bead click.
- **Defeat beat:** Puts his palms together, bows and fades.
- **Assets:** shared: ink VFX · new: monk model, *naginata* rig, sound-ripple VFX.
- **VR comfort:** The ripple is low-contrast.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `japanese.knight`: Knight, mounted archer

**Concept:** A mounted samurai archer in the tradition of shooting at the gallop, with a *sashimono* flag on his back.
**Base behaviour:** `knight.leap`
**Reference:** [Japanese: Historical background (warrior clans)](../../reference/aoe2-de-civilisations.md#japanese)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | The horse paws, the archer readies his bow · gravel dust · whinny | Leaps the L, the *sashimono* flag snapping · banner trail · hoofbeats | Lands and wheels round · dust ring · snort |
| `capture` | Draws · — · bow creak | Leap · banner trail · hoofbeats | Looses an arrow at the peak, and the victim topples on landing · arrow streak · bow snap, victim defeat beat |
| `special` (check) | Nocks a whistling arrow (*kabura-ya*) · — · creak | Leap · banner trail · hoofbeats | Looses it, and it whistles low towards the enemy king · whistle trail · rising whistle |

- **Path adaptation:** The base L arc.
- **Quick mode:** Leap plus landing.
- **Defeat beat:** Dismounts, kneels and fades.
- **Assets:** shared: horse rig, arrow and whistle VFX (from the Mongols) · new: archer model, flag rig.
- **VR comfort:** The arc peak stays at 40 cm or below. Arrows travel parallel to the board.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `japanese.pawn`: Pawn, ashigaru

**Concept:** A foot soldier in simple lacquered armour, carrying a long *yari* (spear) and a *sashimono* flag.
**Base behaviour:** `pawn.step`
**Reference:** [Japanese: Bonuses (infantry)](../../reference/aoe2-de-civilisations.md#japanese)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Raises the *yari* upright · — · rattle | March · gravel dust · steps | Grounds the spear · dust puff · thump |
| `capture` | Lowers the *yari* · — · shout | A diagonal lunge · dust · steps | Sweeps the victim's feet with the shaft, and the victim topples · dust burst · clack, victim defeat beat |
| `special` (promotion) | Reaches the far rank and kneels · ink stroke · *horagai* | Is handed a helmet (*kabuto*), rising in rank as some ashigaru did in the Sengoku · ink swirl · taiko | Changes into the chosen piece's model · promotion burst · taiko flourish |

- **Path adaptation:** 1 or 2 squares.
- **Quick mode:** March plus a thump.
- **Defeat beat:** Lays down the spear, kneels and fades.
- **Assets:** shared: march cycle, promotion VFX · new: ashigaru model, *yari* sweep animation.
- **VR comfort:** The *yari* stays under 40 cm and never points towards the viewer.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR
