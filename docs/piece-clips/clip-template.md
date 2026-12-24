# Shot-sheet template: one civ × piece

Copy this section once per piece into the civ's file. One sheet covers all three variants of a piece. The rules (timing, variants, VR, IP) are in the [README](README.md).

---

### `<civ>.<piece>`: <role, e.g. "King: Plantagenet king">

**Concept:** <one line: who this piece is and how it moves>
**Base behaviour:** `<pawn.step | knight.leap | bishop.glide | rook.slide | queen.surge | king.stride>`
**Reference:** [civ reference: <section>](../../reference/aoe2-de-civilisations.md#<anchor>), plus any outside history source

| Variant | Wind-up 0–1 s | Travel 1–4 s | Settle 4–5 s |
|---|---|---|---|
| `move` | <action> · VFX · SFX | <action> · VFX · SFX | <action> · VFX · SFX |
| `capture` | … | … | … plus the victim's defeat beat |
| `special` (<trigger>) | … | … | … |

- **Path adaptation:** <how travel stretches over 1–7 squares, or follows the L-shape for the knight>
- **Quick mode:** <which travel animation, VFX and SFX are kept>
- **Defeat beat (when this piece is captured, ≤1 s):** <non-violent: topples, kneels, fades…>
- **Assets:** shared: <from the base behaviour / civ kit> · new: <models, animations, VFX, SFX unique to this piece>
- **VR comfort:** <anything that comes near the height or speed limits>

**Checklist:** ☐ beats add up to 5.0 s ☐ fits the civ's period ☐ IP check passed (original design, not game art) ☐ no gore ☐ meets VR rules
