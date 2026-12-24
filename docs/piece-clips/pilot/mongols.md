# Mongols: piece clips (pilot)

Framework: [README](../README.md) · Templates: [civ kit](../civ-kit-template.md), [shot sheet](../clip-template.md)

## Civ kit: Mongols

| Field | Value |
|---|---|
| **Period** | c. 1206–1260, from Genghis Khan's proclamation to the division of the empire |
| **Civ reference** | [Mongols](../../reference/aoe2-de-civilisations.md#mongols) · region group: Central & East Asia |
| **Palette** | Sky blue `#3A7CA5`, felt white `#EDE6D6`, accent saddle red `#B23A2E`. White and black sides differ in felt colour and leather tone |
| **Materials** | Felt, lacquered leather lamellar, horsehair, birch wood, silk undershirts |
| **Architecture motif** | Ger (felt tent) and ger cart |
| **Board / ambient theme** | Open steppe under a huge sky, wind through long grass, distant horse herd |
| **Music motif** | A low throat-sung drone with 3 frame-drum strikes |
| **Heraldry / emblem** | Horsetail standard (*tug*) on a trident-shaped finial |
| **Shared VFX** | Steppe dust, grass ripple ring, horsehair streamers |
| **Shared SFX** | Hoofbeats, bowstring snap, felt flap, wind |
| **Region reuse** | Steppe board, horse rig and dust can be shared with Tatars, Cumans, Huns, Khitans (with period changes) |
| **Things to avoid** | "Barbarian" fur-and-horns clichés, Timurid/Islamic architecture (that's the Tatars), Chinese imperial dragons, gunpowder weapons, making the shaman exotic or a spectacle |

### Sources to check
- Mongol military tactics (the feigned retreat, remounts, signal arrows)
- William of Rubruck's description of gers carried on ox carts
- The *tug* / *sülde* standard

---

### `mongols.king`: King, the Khan

**Concept:** A khan in a fur-trimmed robe on a steppe pony, with the horsetail standard beside him.
**Base behaviour:** `king.stride` (mounted walk)
**Reference:** [Mongols: Historical background, Campaigns](../../reference/aoe2-de-civilisations.md#mongols)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Raises the *tug*, the horsehair streams in the wind · horsehair streamers · wind gust | A calm walk · grass ripple · slow hoofbeats | Plants the *tug*, a ring of grass ripples out · grass ring · drone |
| `capture` | Points the *tug* at the target · streamers · drum strike | Walks forward · grass ripple · hoofbeats | The victim bows low before the khan and fades · grass ring · drone, victim defeat beat |
| `special` (castling) | The ger cart's oxen low · — · drum ×3 | The khan rides alongside as the cart rolls past · dust · hoofbeats and creaking wheels | The khan halts in the cart's lee and the *tug* is raised · streamers · throat-sung swell |

- **Path adaptation:** 1 square. Castling is 2 squares at a slower walk.
- **Quick mode:** Walk plus a gust of wind.
- **Defeat beat:** Dismounts and lowers the *tug*, then fades into the grass.
- **Assets:** shared: horse rig (from the Britons), dust · new: khan model, *tug* rig, castling choreography.
- **VR comfort:** The *tug* stays under 40 cm.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `mongols.queen`: Queen, guard horse archer

**Concept:** An elite horse archer who gallops any line, turning in the saddle to shoot.
**Base behaviour:** `queen.surge`
**Reference:** [Mongols: Focus (cavalry archers), Unique unit](../../reference/aoe2-de-civilisations.md#mongols)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Spins the pony on the spot · dust · whinny | Gallops the line, turning to loose an arrow backwards · dust trail · hoofbeats, bow snap | Reins in, the pony snorts · dust ring · snort |
| `capture` (feigned retreat) | Turns *away* from the target · dust · whinny | A gallop that swerves away, then curves back · dust trail · hoofbeats | Wheels round and looses at the victim, which topples · arrow streak · bow snap, victim defeat beat |
| `special` (check) | Draws a whistling signal arrow · — · bow creak | Gallops · dust · hoofbeats | Looses the arrow, which whistles low towards the enemy king · whistle trail · rising whistle |

- **Path adaptation:** Gallop speed scales with distance. The feigned-retreat swerve stays within 1 square of the line.
- **Quick mode:** Gallop plus a single bow snap.
- **Defeat beat:** Slides off the pony and kneels, the pony trots off, both fade.
- **Assets:** shared: horse rig, arrow VFX · new: archer model, saddle-turn shot animation, whistling-arrow VFX.
- **VR comfort:** Arrows travel parallel to the board and never towards the viewer.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `mongols.rook`: Rook, ger cart

**Concept:** A large felt ger mounted on a wooden cart and pulled by oxen, a mobile home and fortress.
**Base behaviour:** `rook.slide`
**Reference:** [Mongols: Unique technologies (Nomads)](../../reference/aoe2-de-civilisations.md#mongols), plus Rubruck's account

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | The oxen lower their heads, smoke rises from the roof crown · smoke wisp · lowing | Rolls along, wheels creaking · dust trail · creak and plod | Halts, the felt door flap swings open · dust puff · felt flap |
| `capture` | Archers appear at the door flap · — · shout | Rolls · dust · creak | Archers loose from the doorway and the victim topples · arrow streaks · bow snaps, victim defeat beat |
| `special` (check) | A signal drum on the roof beats · — · drum | Rolls with the drum beating · dust · drum and creak | Three hard drumbeats, the smoke leans towards the enemy king · smoke trail · drum ×3 |

- **Path adaptation:** The roll speed scales with distance. The oxen walk cycle is time-warped to match.
- **Quick mode:** Roll plus the door flap.
- **Defeat beat:** The felt cover slumps and the cart sinks into the grass.
- **Assets:** shared: dust · new: ger cart and oxen model, door-flap rig, roof drum.
- **VR comfort:** The roof smoke stays under 40 cm and is soft.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `mongols.bishop`: Bishop, shaman

**Concept:** A shaman (*böö*) with a frame drum who moves inside a spiral of juniper smoke. The figure is shown with dignity and isn't made exotic.
**Base behaviour:** `bishop.glide`
**Reference:** [Mongols: Historical background](../../reference/aoe2-de-civilisations.md#mongols), plus Tengrism and court shamans

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | One drumbeat · smoke wisp · drum | Glides the diagonal inside a slow spiral of smoke · smoke spiral · soft drone | The drum falls silent and the smoke drifts away · fading smoke · — |
| `capture` | Two drumbeats · smoke · drum ×2 | Glides · smoke spiral · drone | Smoke wraps round the victim, which fades · smoke ring · drum, victim defeat beat |
| `special` (check) | Three drumbeats · smoke · drum ×3 | Glides · smoke spiral · drone | The smoke stretches into a low line towards the enemy king · smoke trail · drum roll |

- **Path adaptation:** The glide speed scales. The spiral's tightness stays the same.
- **Quick mode:** Glide plus one drumbeat.
- **Defeat beat:** Lowers the drum and bows, then fades into smoke.
- **Assets:** shared: smoke VFX (shared with the Aztec priest) · new: shaman model, frame-drum rig.
- **VR comfort:** The smoke is low-density and doesn't cover the player's view.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `mongols.knight`: Knight, steppe lancer

**Concept:** A light lancer on a sturdy steppe pony who clears the L in a single bound. His lance has a hook.
**Base behaviour:** `knight.leap`
**Reference:** [Mongols: Focus, Bonuses (Light Cavalry)](../../reference/aoe2-de-civilisations.md#mongols)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | The pony paws the ground · dust · whinny | One bound along the L · horsehair streamers · hoofbeats | Lands, dust ring · dust ring · snort |
| `capture` | Levels the hooked lance · — · whinny | Bound · streamers · hoofbeats | Hooks the victim off balance and the victim topples · dust burst · clatter, victim defeat beat |
| `special` (check) | The pony paws · dust · whinny | Bound · streamers · hoofbeats | Stands in the stirrups and blows a horn towards the enemy king · — · horn |

- **Path adaptation:** Same as the base L arc.
- **Quick mode:** Bound plus landing dust.
- **Defeat beat:** Dismounts, kneels and fades.
- **Assets:** shared: horse rig, dust · new: lancer model, lance-hook animation.
- **VR comfort:** The arc peak stays at 40 cm or below.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `mongols.pawn`: Pawn, warrior of the *arban* (unit of ten)

**Concept:** A warrior on foot leading his spare pony. Mongol riders kept several remounts each.
**Base behaviour:** `pawn.step`
**Reference:** [Mongols: Historical background](../../reference/aoe2-de-civilisations.md#mongols), plus decimal army organisation

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Tugs the reins · — · pony snort | Walks forward leading the pony · dust · footsteps and hooves | Stops and pats the pony · dust puff · snort |
| `capture` | Uncoils a lasso pole (*urga*) · — · whoosh | A diagonal lunge · dust · footsteps | Lassoes the victim, which topples · dust burst · rope snap, victim defeat beat |
| `special` (promotion) | Reaches the far rank · grass ring · drum | Swings up onto the pony · dust · hoofbeat | Changes into the chosen piece's model · promotion burst · throat-sung swell |

- **Path adaptation:** 1 or 2 squares.
- **Quick mode:** Walk plus a snort.
- **Defeat beat:** Lets the reins go, the pony wanders off, the warrior sits, both fade.
- **Assets:** shared: pony (horse rig, scaled), promotion VFX · new: warrior model, *urga* rig.
- **VR comfort:** No issues.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR
