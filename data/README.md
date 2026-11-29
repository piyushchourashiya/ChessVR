# Data

Structured data for ChessVR that is not part of the Unity project. Each dataset is JSON and is checked against a JSON Schema in [schema/](schema/). Every data file names its schema in a `"$schema"` key, so editors such as VS Code validate it as you type.

| Path | What it is | Edited by |
|---|---|---|
| [asset-research/](asset-research/) | The asset picks for the 4 pilot civs: store listings, which piece or item uses each one, review notes and link checks | Hand (JSON), plus `linkcheck` |
| [schema/](schema/) | JSON Schemas (draft 2020-12) for every file above | Hand |

## asset-research

This folder is the **single source of truth** for the asset-pick docs in [docs/asset-picks/](../docs/asset-picks/README.md) and the asset board. After you change a file here, rebuild with the tool in [tools/asset-research](../tools/asset-research/README.md) and commit the data and the rebuilt docs together. CI fails if they disagree.

There are two research passes. Each pass has its own catalogue, read on its own date:

- **pieces**: models, animations, SFX and VFX for the 24 pilot pieces (4 civs × 6 pieces).
- **world**: everything else a shippable Quest game needs: surroundings, board sets, ambience, music, UI, XR tech and store art.

| File | Schema | Contents |
|---|---|---|
| `civs.json` | `civs` | The pilot civs in display order (id, name, period, palette) and the 6 piece types |
| `pricing.json` | `pricing` | `usd_to_inr`, the ₹ per US$ rate used only to combine totals |
| `pieces/meta.json` | `meta` | `as_of`: the day the pieces pass was researched |
| `pieces/assets.json` | `assets` | The pieces catalogue: one entry per store listing, keyed by asset id |
| `pieces/picks.json` | `piece-picks` | One entry per civ × piece: model picks, animation, SFX and VFX |
| `pieces/review.json` | `review` | Accuracy flags, gaps and how to fill them, rejected candidates |
| `world/meta.json` | `meta` | `as_of`, plus the inputs for the music commission estimate |
| `world/assets.json` | `assets` | The world catalogue |
| `world/items.json` | `world-items` | Item types, the 8 items for each civ, shared items, store art, online (unsourced), not recommended |
| `world/review.json` | `review` | Flags, gaps and rejects for the world pass |
| `linkcheck.csv` | — | `pass,url,status,checked_at`: the latest HTTP status of every URL. Written by `python -m asset_research linkcheck` |

### Ids and references

- **Asset ids** are lower-case slugs (`tales-medieval`, `kole-tenochtitlan`). They are unique across **both** catalogues.
- A **pick** is `{"id": <asset id>, "use": <what it is used for here>}`. Piece picks may only use ids from `pieces/assets.json`. World items may use either catalogue. An asset reused from the pieces catalogue is shown as "already counted in the piece picks" and is not costed again.
- `top` picks are counted in the cost; `runner` picks are alternatives and are not.
- `custom` lists the work no asset covers, which is made in-house.

### Field values

| Field | Values |
|---|---|
| Asset `check` | `seen` = listing read and preview image viewed · `listing` = listing read only · `unverified` = the store blocks automated reading, so the facts come from search snippets |
| Asset `price` | `{amount, currency, label}`. Priced: `amount > 0`, `currency` `INR` or `USD`. Free: `amount 0`, `currency null`. Unknown: `amount null`, `currency null`. `label` holds notes such as `sale −70%`, or replaces the price for free and unknown ones |
| Piece `model.status` | `pick` (ready to buy) · `kitbash` (bought parts plus small custom pieces) · `gap` (nothing accurate exists; commission) |
| World item `status` | `pick` (ready) · `kitbash` · `make` (make in-house from free inputs) · `gap` |
| World item `tier` | `1` first playable build · `2` needed to ship on the Meta Horizon Store · `3` later (online play) |

### Prices and dates

- Prices are as shown on the pass's `as_of` date. Store sales end, so recheck before buying.
- **Fab** prices are what Fab showed for this account's region: ₹ including 18% GST, often sale prices. Other stores are in US$.
- Totals convert US$ to ₹ at `pricing.json` → `usd_to_inr`.

### Rules beyond the schema

The tool also checks these, because JSON Schema can't express them:

- Every civ in `civs.json` has exactly one entry per piece type in `picks.json`, and exactly one entry per item type in `items.json`.
- Every animation, SFX and VFX block has at least one pick or one custom entry. Every world item has a top pick or a custom entry.
- Every referenced asset id exists, no id is in both catalogues, and no JSON object has a duplicate key.
- Shared-item ids are unique.

World assets that nothing uses are reported as warnings.
