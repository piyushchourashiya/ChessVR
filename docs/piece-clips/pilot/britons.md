# Britons: piece clips (pilot)

Framework: [README](../README.md) · Templates: [civ kit](../civ-kit-template.md), [shot sheet](../clip-template.md)

## Civ kit: Britons

| Field | Value |
|---|---|
| **Period** | c. 1270–1420, from Edward I's Welsh and Scottish wars to Agincourt |
| **Civ reference** | [Britons](../../reference/aoe2-de-civilisations.md#britons) · region group: Western & Mediterranean Europe |
| **Palette** | Heraldic red `#A3262A`, gold `#C9A227`, accent oak brown `#6B4A2B`. Black side: darker red with iron trim. White side: brighter red with gold trim |
| **Materials** | Limestone, mail and early plate, wool surcoats, oak, goose-feather fletching |
| **Architecture motif** | Edwardian concentric castle towers (round towers, arrow slits, portcullis) |
| **Board / ambient theme** | Green rolling hills, hedgerows, a distant castle, wind, rooks cawing, a far-off church bell |
| **Music motif** | A rising 3-note herald trumpet call over a tabor drum |
| **Heraldry / emblem** | Three gold lions on red, drawn in an original style |
| **Shared VFX** | Turf dust puff, banner flutter, drifting fletching feathers, gold heraldic glint |
| **Shared SFX** | Mail jingle, boots on turf, bowstring thrum, banner cloth snap |
| **Region reuse** | Hills/castle board, mail/surcoat materials and stone tower parts can be shared with Saxons, Celts and Franks (with period changes) |
| **Things to avoid** | Tudor roses and other post-1485 heraldry, tartan (Celtic), Robin Hood-style costumes, full Gothic plate (too late), copying any game's unit designs |

### Sources to check
- History of the English longbow (Crécy 1346, Agincourt 1415)
- Edward I's castle building in Wales (Caernarfon, Harlech, Beaumaris)
- Royal arms of England (three lions passant guardant)

---

### `britons.king`: King, a Plantagenet king

**Concept:** A crowned king in a lion surcoat who carries the royal banner and walks one stately step.
**Base behaviour:** `king.stride`
**Reference:** [Britons: Campaigns (Edward Longshanks)](../../reference/aoe2-de-civilisations.md#britons)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Lifts the banner staff, the lion banner unfurls · banner flutter · herald call | A measured stride, cloak swaying · turf dust · boots and mail | Plants the staff, the lions catch the light · gold glint · cloth snap |
| `capture` | Draws his sword and points it at the target · steel glint · sword ring | Strides forward, sword held low · turf dust · boots | Lays the flat of the sword on the victim's shoulder, the victim kneels and yields · gold glint · victim defeat beat |
| `special` (castling) | The rook's portcullis rises, fanfare · banner flutter · herald call (full) | The king walks along the tower's face as the tower slides past him · stone dust · grinding stone and boots | Banners rise on both pieces · double gold glint · trumpet flourish |

- **Path adaptation:** It is always 1 square, except castling (2 squares), where the gait slows to fill 3 s.
- **Quick mode:** Stride plus cloth snap, no banner unfurl.
- **Defeat beat (when captured):** Lowers the banner and kneels, then fades to gold dust.
- **Assets:** shared: banner rig, mail SFX, stride cycle · new: king model, banner-plant animation, sword-dub animation, castling choreography (with the rook).
- **VR comfort:** The banner top must stay under 40 cm.

**Checklist:** ☐ beats add up to 5.0 s ☐ fits the period ☐ IP check ☐ no gore ☐ VR rules

---

### `britons.queen`: Queen, longbow company

**Concept:** A longbowman who looses high volleys. The piece runs beneath its own arrow arc.
**Base behaviour:** `queen.surge`
**Reference:** [Britons: Focus (foot archers), Unique unit](../../reference/aoe2-de-civilisations.md#britons), plus longbow history

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Nocks an arrow and draws to the ear · — · creak of the bow | Looses a low arc of arrows along the path and runs under it · fletching trail · arrow whoosh | The arrows land in a ring around the target square and fade · feather motes · soft thuds |
| `capture` | Draws, aiming at the target · — · bow creak | Volley arcs ahead, the piece follows · fletching trail · whoosh | Arrows thud into the victim's shield, the victim topples · feather motes · shield thuds, victim defeat beat |
| `special` (check) | Draws a single white-fletched arrow · faint glow · creak | Runs the path, still drawing · — · footsteps | Looses the arrow, which stops in mid-air pointing at the enemy king, then fades · glow trail · whistle |

- **Path adaptation:** The arrow-arc length matches the path. Its peak height scales with distance, up to 40 cm.
- **Quick mode:** Run plus a single arrow landing.
- **Defeat beat:** Unstrings the bow and drops to one knee, then fades.
- **Assets:** shared: arrow VFX, bowstring SFX · new: longbowman model, draw/loose animations, arrow-ring decal.
- **VR comfort:** Arrows must never fly towards the viewer. Arcs stay parallel to the board.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `britons.rook`: Rook, Edwardian castle tower

**Concept:** A round stone tower with arrow slits and a portcullis that grinds along its file or rank.
**Base behaviour:** `rook.slide`
**Reference:** [Britons: Unique technologies (Warwolf, Yeomen towers)](../../reference/aoe2-de-civilisations.md#britons), plus Edwardian castles

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | The portcullis drops shut, the pennant rises · — · iron clank | A heavy slide · stone dust trail · deep grinding | Lands with a thud, the pennant snaps · dust ring · thud and cloth snap |
| `capture` | Archers appear at the arrow slits · — · shouted order | Slides · stone dust · grinding | The drawbridge drops onto the target square, the victim topples · dust burst · chain rattle and thud, victim defeat beat |
| `special` (check) | A beacon fire lights on the battlements · fire flicker · crackle | Slides with the beacon blazing · embers · grinding | A horn call, the beacon's smoke leans towards the enemy king · smoke trail · horn |

- **Path adaptation:** The slide speed scales with distance. The dust trail density stays the same.
- **Quick mode:** Slide plus thud.
- **Defeat beat:** The battlements crumble a little and the tower sinks into the board.
- **Assets:** shared: stone-dust VFX, grind SFX (shared with the Saxons/Franks rooks) · new: tower model, portcullis/drawbridge rigs, beacon VFX.
- **VR comfort:** The beacon's flame and smoke stay under 40 cm and have soft edges.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `britons.bishop`: Bishop, Benedictine monk

**Concept:** A monk carrying an illuminated manuscript whose golden letters trail along the diagonal.
**Base behaviour:** `bishop.glide`
**Reference:** [Britons: Historical background](../../reference/aoe2-de-civilisations.md#britons), plus English monastic scriptoria

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Opens the book, gold letters lift off the page · gold glyphs · page rustle | Glides the diagonal, letters trailing · glyph trail · soft chant hum | Closes the book, the letters settle like dust · gold dust · book thump |
| `capture` | Opens the book towards the target · glyphs · rustle | Glides · glyph trail · chant hum | The letters circle the victim, who kneels in prayer and fades · glyph ring · single bell tone, victim defeat beat |
| `special` (check) | A church bell tolls once · — · bell | Glides with the book held high · glyph trail · bell echo | A low beam of gold light points along the diagonal towards the enemy king · light beam · chime |

- **Path adaptation:** The glide speed scales. The glyph count stays fixed and spreads along the path.
- **Quick mode:** Glide plus a closing book thump.
- **Defeat beat:** Closes the book, bows, and fades.
- **Assets:** shared: glyph VFX system (reusable for other civs with their own scripts) · new: monk model, book rig.
- **VR comfort:** The beam stays at board height and isn't brighter than the scene.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `britons.knight`: Knight, mounted knight

**Concept:** A knight in a heraldic surcoat on a barded destrier, leaping the L with his lance couched.
**Base behaviour:** `knight.leap`
**Reference:** [Britons: Historical background](../../reference/aoe2-de-civilisations.md#britons)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | The horse rears · turf dust · whinny | Arcs along the L, the pennant streaming · pennant trail · hoofbeats | Lands and walks a few steps on the spot · dust ring · snort |
| `capture` | Lowers the lance · — · whinny | Charging arc · pennant trail · hoofbeats | The lance strikes the victim's shield and the victim topples · banner flash · lance impact, victim defeat beat |
| `special` (check) | Rears · dust · whinny | Arc · pennant trail · hoofbeats | Rears again on landing, the lance points at the enemy king · gold glint · horn blast |

- **Path adaptation:** The L is always the same length. The arc rises on the first leg, peaks at the corner and lands on the second leg.
- **Quick mode:** Arc plus landing dust.
- **Defeat beat:** Dismounts and kneels beside the horse, then fades.
- **Assets:** shared: horse rig (shared by every mounted civ), hoof SFX · new: knight/barding model, lance-strike animation.
- **VR comfort:** The arc peak stays at 40 cm or below.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `britons.pawn`: Pawn, levy billman

**Concept:** A shire levy in a padded jack with a bill (a hooked polearm) who marches forward.
**Base behaviour:** `pawn.step`
**Reference:** [Britons: Region & era](../../reference/aoe2-de-civilisations.md#britons)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Shoulders the bill · — · cloth rustle | A steady march · turf dust · footsteps | Grounds the bill and stands to attention · dust puff · thump |
| `capture` | Lowers the bill · — · grunt | A diagonal lunge · dust · footsteps | Hooks the victim's shield aside and the victim topples · dust burst · clack, victim defeat beat |
| `special` (promotion) | Reaches the far rank and kneels · gold glint · herald call | A ghostly royal sword dubs him on each shoulder · gold light · sword chime | He rises and becomes the chosen piece's model · gold burst · fanfare |

- **Path adaptation:** It covers 1 or 2 squares (the double first step uses a faster march).
- **Quick mode:** March plus a grounding thump.
- **Defeat beat:** Drops the bill and sits down heavily, then fades.
- **Assets:** shared: march cycle (base behaviour) · new: billman model, hook animation, promotion VFX (the gold-burst transform is shared by all civs).
- **VR comfort:** No issues.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR
