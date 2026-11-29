# Aztecs: piece clips (pilot)

Framework: [README](../README.md) · Templates: [civ kit](../civ-kit-template.md), [shot sheet](../clip-template.md)

This is the pilot's **"no horses"** test case. The Knight has to work without cavalry, and the whole civ has to follow the README's content rules (no sacrifice imagery). Capture clips use the historical aim of Aztec warfare, **taking captives**, instead of killing.

## Civ kit: Aztecs

| Field | Value |
|---|---|
| **Period** | c. 1428–1519, from the Triple Alliance to just before Spanish contact. No European material at all |
| **Civ reference** | [Aztecs](../../reference/aoe2-de-civilisations.md#aztecs) · region group: The Americas |
| **Palette** | Turquoise `#1A9E8F`, quetzal green `#2E7D32`, accent cochineal red `#B0182F` with gold. White and black sides differ in feather colours |
| **Materials** | Quilted cotton armour, feathers, obsidian, basalt, painted stucco, reed |
| **Architecture motif** | Causeways and canals of Tenochtitlan. The twin-shrine pyramid appears **only in the distant backdrop** |
| **Board / ambient theme** | The board sits on a chinampa (garden island) on Lake Texcoco. Water lapping, reeds, canoe paddles, the city in the distance |
| **Music motif** | Conch-shell trumpet plus 3 beats on a two-tone slit drum (*teponaztli*) |
| **Heraldry / emblem** | Feathered shield (*chimalli*) designs in an original, codex-inspired style |
| **Shared VFX** | Feather drift, copal smoke, lake-water shimmer, codex-style glyph outlines |
| **Shared SFX** | Feather rustle, shell rattles, bare feet on stone, water |
| **Region reuse** | Feather and cotton materials, drums and glyph VFX can be shared with the Mayans (with changes). The no-horse knight pattern is reused by the Incas, Mayans, Muisca and Tupi |
| **Things to avoid** | Sacrifice, blood, skull racks; horses or steel; mixing in Maya or Inca motifs; the large feather "penacho" as a crown (use the turquoise diadem); generic Native American headdress stereotypes; temples as war pieces |

### Sources to check
- The *xiuhhuitzolli* (turquoise diadem) as the ruler's insignia
- Aztec military ranks gained by taking captives
- Eagle and jaguar warrior orders; the *macuahuitl* and *chimalli*
- War canoes on Lake Texcoco (used against the Spanish brigantines in 1521)

> **Change from the plan draft:** the Rook was going to be a temple platform. It is now a **war canoe**, the "flagship" option in the role mapping. Using a sacred temple as a piece that moves and captures would break the README's sacred-imagery rule. The temple stays in the backdrop.

---

### `aztecs.king`: King, Huey Tlatoani

**Status:** greyboxed in Unity. See `Game/Assets/ChessVR/Runtime/Greybox/AztecKingRecords.cs` and [Game/README.md](../../../Game/README.md). The greybox adds two details the sheet doesn't specify:
- In a capture, the king stops beside the victim (the bases are 5.2 cm across on 8 cm squares) and takes the square after it has gone.
- When castling, the canoe's lane runs 7 cm towards its own edge so it can pass the king.

**Concept:** The ruler of Tenochtitlan in a feathered cloak and the turquoise diadem, walking one stately step.
**Base behaviour:** `king.stride`
**Reference:** [Aztecs: Historical background, Campaigns (Montezuma)](../../reference/aoe2-de-civilisations.md#aztecs)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | A conch blast, the cloak lifts · feather drift · conch | A stately walk · feather drift · shell rattles | The diadem catches the light, a ring of turquoise mosaic flashes briefly · mosaic ring · drum ×3 |
| `capture` | Raises a feathered staff towards the target · feathers · conch | Walks · feather drift · rattles | The victim kneels as a captive before the ruler and fades · mosaic ring · drum, victim defeat beat |
| `special` (castling) | The war canoe raises its paddles · water shimmer · conch (full) | The ruler walks along the causeway while the canoe glides past · water shimmer · paddles and rattles | Both pieces lift their shields and banners · mosaic ring and feathers · drum flourish |

- **Path adaptation:** 1 square. Castling is 2 squares at a slower walk.
- **Quick mode:** Walk plus a drum beat.
- **Defeat beat:** Lowers the staff and sits on a reed mat, then fades into feathers.
- **Assets:** shared: feather VFX · new: tlatoani model, cloak simulation, mosaic-ring VFX, castling choreography.
- **VR comfort:** Feather drift stays sparse and low.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `aztecs.queen`: Queen, Jaguar warrior

**Concept:** A warrior of the jaguar order in a jaguar-pelt suit who crosses the board in powerful pounces.
**Base behaviour:** `queen.surge`
**Reference:** [Aztecs: Unique unit, Focus (infantry)](../../reference/aoe2-de-civilisations.md#aztecs)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | A low crouch · — · growl | 2–4 low bounding pounces · spot-pattern trail · padded landings | Rises with the shield up · dust puff · war cry |
| `capture` | Crouch, *macuahuitl* raised · — · growl | Pounces · spot trail · landings | Pins the victim, who kneels as a captive · dust burst · war cry, victim defeat beat |
| `special` (check) | Crouch · — · growl | Pounces · spot trail · landings | A war cry, and the spot pattern ripples across the board towards the enemy king · ripple · war cry and growl |

- **Path adaptation:** The number of pounces scales with distance (2 for short moves, up to 4 for long ones).
- **Quick mode:** One pounce plus a war cry.
- **Defeat beat:** Lays down the shield, kneels and fades.
- **Assets:** shared: dust · new: jaguar-warrior model, pounce cycle, spot-ripple VFX.
- **VR comfort:** Pounces stay at 25 cm or below.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `aztecs.rook`: Rook, war canoe

**Concept:** A large dugout war canoe (*acalli*) with a wall of feathered shields, gliding on a shimmer of lake water.
**Base behaviour:** `rook.slide`
**Reference:** [Aztecs: Historical background (Tenochtitlan on Lake Texcoco)](../../reference/aoe2-de-civilisations.md#aztecs)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Paddles dip · water shimmer · splash | Glides along a strip of shimmering water · wake trail · paddle strokes | Drifts to a stop and the paddles lift · ripples · drip |
| `capture` | The shield wall raises · — · shout | Glides · wake · paddles | Warriors leap aboard the target square and take the victim captive · splash · shout, victim defeat beat |
| `special` (check) | A conch on the bow · — · conch | Glides · wake · paddles | Conch blast, the wake points towards the enemy king · wake line · long conch |

- **Path adaptation:** The glide speed scales. The water shimmer only appears under the path.
- **Quick mode:** Glide plus a splash.
- **Defeat beat:** The canoe slowly sinks into the shimmer and the ripples fade.
- **Assets:** shared: water-shimmer VFX (reusable for naval rooks in other civs) · new: canoe model, paddler rig, shield wall.
- **VR comfort:** No issues.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `aztecs.bishop`: Bishop, priest with a copal censer

**Concept:** A priest-scholar swinging a long-handled censer (*tlemaitl*) that leaves a copal smoke trail. No sacrifice imagery.
**Base behaviour:** `bishop.glide`
**Reference:** [Aztecs: Focus (monks), Bonuses (Monks gain HP)](../../reference/aoe2-de-civilisations.md#aztecs)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Swings the censer · copal smoke · ember hiss | Glides the diagonal with a smoke trail · smoke trail · soft chant | The smoke forms a codex-style spiral glyph and fades · glyph outline · — |
| `capture` | Swings the censer towards the target · smoke · hiss | Glides · smoke trail · chant | The smoke wreathes the victim, which fades · smoke ring · teponaztli beat, victim defeat beat |
| `special` (check) | Raises a conch shell · — · conch | Glides · smoke trail · chant | The smoke stretches into a glyph line towards the enemy king · glyph line · conch |

- **Path adaptation:** Same as the base glide.
- **Quick mode:** Glide plus a smoke puff.
- **Defeat beat:** Sets down the censer, bows and fades into smoke.
- **Assets:** shared: smoke VFX (from the Mongol shaman), glyph VFX (from the Britons' bishop, with codex glyphs) · new: priest model, censer rig.
- **VR comfort:** Smoke is low-density.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `aztecs.knight`: Knight, Eagle warrior (no horse)

**Concept:** A warrior of the eagle order in an eagle-head helmet who leaps the L with feathered arms spread like wings.
**Base behaviour:** `knight.leap` (on-foot variant: the same arc, with a crouch-jump take-off and a landing roll)
**Reference:** [Aztecs: Note (no cavalry)](../../reference/aoe2-de-civilisations.md#aztecs), plus the eagle warrior order

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Crouches and spreads the arms · feather drift · rustle | Leap-glide along the L · feather trail · wind rush | Lands in a crouch, the eagle helmet tilts · dust ring · eagle cry |
| `capture` | Crouches · — · rustle | Leap-glide · feather trail · rush | Lands on the target square and pins the victim, who kneels as a captive · dust burst · eagle cry, victim defeat beat |
| `special` (check) | Crouches · — · rustle | Leap-glide · feather trail · rush | A sweep of the wing towards the enemy king · feather streak · eagle cry |

- **Path adaptation:** The base L arc. The on-foot variant is reused by every civ without horses.
- **Quick mode:** Leap plus landing.
- **Defeat beat:** Folds the arms, kneels and fades into feathers.
- **Assets:** shared: the on-foot `knight.leap` variant (new, used by 5 civs), feather VFX · new: eagle-warrior model.
- **VR comfort:** The glide peak stays at 40 cm or below.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR

---

### `aztecs.pawn`: Pawn, commoner warrior

**Concept:** A commoner warrior in quilted cotton armour with a *macuahuitl* and a *chimalli* shield. Taking captives is how he rises in rank.
**Base behaviour:** `pawn.step`
**Reference:** [Aztecs: Focus (infantry), Bonuses (military units train faster)](../../reference/aoe2-de-civilisations.md#aztecs)

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | Raises the shield · — · rattle | March · dust · bare feet on stone | Plants the shield · dust puff · thump |
| `capture` | Lowers the *macuahuitl* · — · shout | A diagonal lunge · dust · footsteps | A shield-bash, and the victim kneels as a captive · dust burst · thump, victim defeat beat |
| `special` (promotion) | Reaches the far rank · feather drift · conch | Gets the insignia of an elite warrior, the way ranks were awarded for captives · feathers swirl · rattles | Changes into the chosen piece's model · promotion burst · drum flourish |

- **Path adaptation:** 1 or 2 squares.
- **Quick mode:** March plus a thump.
- **Defeat beat:** Lays down the shield, kneels and fades.
- **Assets:** shared: march cycle, promotion VFX · new: warrior model, shield-bash animation.
- **VR comfort:** No issues.

**Checklist:** ☐ 5.0 s ☐ period ☐ IP ☐ gore ☐ VR
