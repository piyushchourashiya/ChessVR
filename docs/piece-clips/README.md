# Civilisation piece clips

In ChessVR, each player picks a civilisation from the [civilisations reference](../reference/aoe2-de-civilisations.md). Each time one of that player's pieces moves, it plays a **5-second, real-time 3D clip** in the style of that civilisation.

This folder holds the plan for those clips:

| File | What it is |
|---|---|
| `README.md` (this file) | The framework: timing, settings, variants, role mapping, asset structure, VR and IP rules |
| [clip-template.md](clip-template.md) | The shot-sheet template for one civ × piece |
| [civ-kit-template.md](civ-kit-template.md) | The visual and audio kit template for one civ |
| [pilot/](pilot/) | Full plans for the 4 pilot civs: Britons, Mongols, Aztecs, Japanese |
| [asset-picks/pieces/](../asset-picks/pieces/README.md) | Asset picks for every pilot piece: models, animations, SFX and VFX, with licences, prices, gaps and accuracy flags |

Once the pilot has been playtested, an `all-civs-matrix.csv` with a one-line concept for every civ and piece (56 × 6) will be added to [data/](../../data/README.md), with a schema.

---

## 1. Timing: the clip *is* the move

A clip plays on every move, so it can't be a 5-second wait on top of the move. An 80-ply game would gain about 7 minutes of watching. The clip is built around the piece's own travel instead.

| Beat | Time | What happens |
|---|---|---|
| **Wind-up** | 0.0–1.0 s | A civ gesture on the start square, plus an audio stinger. |
| **Travel** | 1.0–4.0 s | The piece travels to the target square in civ style. |
| **Settle** | 4.0–5.0 s | It arrives with a flourish, then holds an idle pose. |

Rules:

- **The move is committed on input.** The board state, clocks and turn change hand over as soon as the move is made. The clip is only presentation.
- **Never blocking.** The opponent can select and move a piece at any point. If a new move is input while a clip is still playing, the playing clip jumps to its final pose within 0.2 s and the new clip starts.
- **Travel doesn't depend on distance.** The travel beat is always 3.0 s, whether the move is 1 square or 7. Animations use a loop-able gait or a single arc that stretches with the path. The knight's L follows its own path (see its base behaviour).
- **Clocks.** In timed games the clock never waits for a clip.
- **AI opponent.** The AI's move follows the same rules. Its search starts as soon as the human's move commits, and its move is held back until the human's clip is done. See [Stockfish integration §7](../engine/stockfish-integration.md#7-ai-opponent).

## 2. Settings

There are two layers. The game-level flag always takes priority.

| Layer | Values | Set by | Scope |
|---|---|---|---|
| **Game flag `clipsEnabled`** | `on` / `off` | Match setup (host / game mode) | Both players, for the whole match |
| **Player setting `clipMode`** | `Full` / `Quick` / `Off` | Each player, in comfort/settings | That player's own view only |

The effective mode is worked out as follows:

```
if clipsEnabled == off        -> Neutral (for everyone)
else if clipMode == Off       -> Neutral (for this player)
else if clipMode == Quick     -> Quick
else                          -> Full
```

| Mode | Behaviour |
|---|---|
| **Full** | The full 5 s clip (wind-up, travel, settle). |
| **Quick** | About 1.5 s. Skips the wind-up, compresses travel to 1.0 s and the settle to 0.5 s, and keeps the civ model, a short VFX and one SFX. |
| **Neutral** | No civ clip. The piece does a plain lift-slide-drop in about 0.4 s, with a generic board sound. Civ *models* can still be shown. Only the clip is turned off. |

Suggested defaults: casual games have `clipsEnabled = on` and `Full`. Timed/rated games have `clipsEnabled = off`.

## 3. Variants

Each civ × piece has three variants, so a single clip doesn't repeat endlessly.

| Variant | Plays when | Notes |
|---|---|---|
| `move` | Normal move | The default. Needs to stay pleasant across many repeats. |
| `capture` | The move captures a piece | The attacker strikes during travel or the settle. The captured piece plays a short **defeat beat** (≤1 s, in its own civ's style) at the start of the settle. |
| `special` | See below, by piece | The rarest variant, so it can be the most showy. |

`special` triggers by piece:

| Piece | `special` triggers on |
|---|---|
| King | Castling. One joint clip with the rook, still 5 s. The King's sheet owns it. |
| Rook | Giving check. When castling, it plays the rook's part of the King's castling clip. |
| Queen, Bishop, Knight | Giving check |
| Pawn | Promotion. In the settle beat it changes into the chosen piece's civ model. En passant uses `capture`, with the defeat beat played on the side square. |

Priority when more than one applies: `special` > `capture` > `move`. For example, a capture that also gives check plays `special`. The capture's defeat beat still plays.

Checkmate and the end of the game are out of scope here and will be planned separately.

## 4. Piece → role mapping

Every civ fills the same six roles. The civ reference fields to draw from are shown.

| Piece | Role | Where to look in the civ reference |
|---|---|---|
| King | The civ's ruler or campaign hero | *Campaigns*, *Historical background* |
| Queen | The signature elite troop, or a famous queen/regent (the strongest piece) | *Unique unit*, *Focus* |
| Rook | A fortification, siege engine, or flagship for naval civs | *Unique technologies / buildings*, *Focus* |
| Bishop | A religious or scholarly figure (monk, priest, shaman) | *Historical background*, Monastery/monk bonuses |
| Knight | Signature cavalry. **Civs without horses** (Aztecs, Incas, Mayans, Muisca, Tupi) use an elite leaping warrior instead | *Focus*, *Unique unit* |
| Pawn | A levy or common soldier of the era | *Region & era* |

Pick **one historical period per civ**, recorded in its kit, and keep all six pieces consistent with it. A civ's date range can span 800 years, and mixing early and late material looks wrong.

## 5. Asset structure: build kits, not 336 clips

There are 336 civ-piece combinations, each with 3 variants, so hand-making every clip won't scale. Each clip is put together from three layers:

1. **Base behaviour** (6, shared by all civs). One per piece type. It holds the motion grammar, timing curves, path-following, interrupt handling and Quick/Neutral fallbacks.
   - `pawn.step`: a forward march (a diagonal lunge on capture)
   - `knight.leap`: one arc along the L. Rises on the first leg, peaks at the corner, lands on the second leg
   - `bishop.glide`: a smooth diagonal glide
   - `rook.slide`: heavy, grounded straight-line motion
   - `queen.surge`: fast, can travel any line
   - `king.stride`: slow and stately, one square
2. **Civ kit** (one per civ, see [civ-kit-template.md](civ-kit-template.md)). Models/skins for the six pieces, one **signature animation** per piece, a VFX palette, an audio set, and a board/ambient theme.
3. **Clip record** (one per civ × piece × variant). A data asset (e.g. a ScriptableObject in Unity or a DataAsset in Unreal) that combines the layers:

```yaml
id: britons.knight.capture
civ: britons
piece: knight
variant: capture
baseBehaviour: knight.leap
model: britons/knight
beats:
  windup:  { anim: britons/knight/rear,        vfx: [dust_small],     sfx: horse_whinny }
  travel:  { anim: britons/knight/lance_leap,  vfx: [pennant_trail],  sfx: hoofbeats_loop }
  settle:  { anim: britons/knight/lance_strike, vfx: [banner_flash],  sfx: lance_impact }
quick:     { travelAnim: britons/knight/lance_leap, settleSfx: lance_impact }
victimDefeatBeat: true
```

When a civ is added, the work is to make its kit and fill in its records. The engine code stays the same.

**Reuse within a region.** The civ reference groups civs into 8 regions. Civs in the same region (for example the Britons and Saxons, or the Shu, Wei and Wu) can share architecture, landscape and some VFX/SFX. Only the signature pieces need to be different.

## 6. VR rules

- **The player's head is the camera.** No cuts, no camera moves, no changes of field of view.
- **Stay near the board.** Action stays within about 1 square of the piece's path and below about 40 cm above the board. Nothing flies towards the player's face.
- **Readable at 0.5–2 m.** Use clear silhouettes and keep each beat to one dominant motion.
- **Comfort.** No strobing or flashes brighter than the scene, no fast full-view motion, and no screen shake.
- **Audio.** Spatialised at the piece, with one stinger per beat at most. Each civ's audio is mixed at a set loudness so no civ is louder than the others.
- **Performance budget per clip on standalone headsets.** At most 2 particle systems running at once and at most 1 dynamic light. No new shader variants beyond what the civ kit already has.
- **Content.** No blood or gore. Defeat beats are non-violent: the piece topples, kneels, yields or fades into its civ's colours.

## 7. IP and history rules

- The civilisations reference is used for **historical** inspiration only: rulers, regions, eras, troop types and architecture.
- All models, animation, art style, music, sound effects and voice are **original**. Don't copy Age of Empires unit designs, icons, sound effects or voice lines, and don't present the clips as Age of Empires content.
- Every concept cites the civ-reference section it draws on. Facts are checked against standard history references, because the civ reference covers the game, not scholarship.
- No anachronisms within the civ's chosen period. For example, no horses for pre-contact American civs, and no gunpowder before the civ had it.
- Depict cultures respectfully. Avoid stereotypes, and avoid sacred imagery used as spectacle. Each civ kit has a "things to avoid" list.

## 8. Workflow

1. Write the civ kit, then the 6 shot sheets (each with 3 variants), using the templates.
2. Review: every beat adds up to 5.0 s, there are no anachronisms, the IP check passes, and the VR rules are met.
3. Greybox the clips in the engine, then playtest a full game in Full, Quick and Neutral modes.
4. Final art.

Pilot status: civ kits and shot sheets are written for the 4 pilot civs ([pilot/](pilot/)). The **Aztec King**'s three clips are greyboxed in Unity ([Game/](../../Game/README.md)), together with the clip system (records, base behaviours, Full/Quick/Neutral, the `clipsEnabled` flag, interrupts). Next: playtest that greybox, then greybox the remaining pieces and time a full game.
