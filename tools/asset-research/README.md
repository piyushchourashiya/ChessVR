# asset-research

A small Python tool that validates ChessVR's asset-pick data and renders the asset docs and the asset board from it.

- **Input:** the JSON in [data/asset-research/](../../data/asset-research/), described in [data/README.md](../../data/README.md).
- **Output:** everything in [docs/asset-picks/](../../docs/asset-picks/): the Markdown for the [pieces](../../docs/asset-picks/pieces/README.md) and [world](../../docs/asset-picks/world/README.md) passes, and `board.html`, a single page with a Pieces tab and a World & game tab that you open in a browser.

The output is generated (each file starts with a "Generated" comment), so don't edit it by hand. Change the data, rebuild, and commit both. CI runs `check` and fails when they disagree.

## Setup

Python 3.12 or later. The tool uses the standard library only; the `dev` extra adds the schema check, tests and lint.

```sh
python3 -m venv .venv
.venv/bin/pip install -e "tools/asset-research[dev]"
source .venv/bin/activate
```

## Commands

Run these from anywhere inside the repo:

| Command | Does |
|---|---|
| `python -m asset_research validate` | Checks the data against the JSON Schemas and the cross-file rules, then prints the counts and totals |
| `python -m asset_research build` | Validates, then rewrites any generated file whose contents changed |
| `python -m asset_research build --out DIR` | Writes under `DIR` instead (same relative paths), to preview a change |
| `python -m asset_research check` | Fails with a diff if a committed file differs from what the data renders to. CI runs this |
| `python -m asset_research urls` | Lists every external URL in the data and the docs |
| `python -m asset_research linkcheck` | Requests every URL and rewrites `data/asset-research/linkcheck.csv` |

`chessvr-assets` is the same CLI under a shorter name.

Nothing is written if the data has errors. Every problem is reported with its file and location, for example:

```
error: data/asset-research/pieces/picks.json: britons.king: sfx.items: unknown asset id 'boom-medival'
```

## Changing a pick

1. Edit the JSON. For a new store listing, add it to `pieces/assets.json` or `world/assets.json` under a new lower-case id, then refer to it as `{"id": "...", "use": "..."}` from `pieces/picks.json` or `world/items.json`.
2. Run `python -m asset_research build`.
3. Review the diff of the generated docs and commit the data and the docs together.

Prices are as of each pass's `as_of` date. If you recheck prices, update `as_of` in that pass's `meta.json` too.

## Code

```
src/asset_research/
  cli.py            commands
  model.py          loads the JSON into a typed Dataset (rejects duplicate keys)
  schema.py         JSON Schema check (jsonschema)
  validate.py       rules the schema can't express
  money.py          price formatting and totals
  render/pieces.py  the pieces docs and the board's Pieces tab
  render/world.py   the world & game docs and the board's World & game tab
  render/board.py   inlines the board data into templates/board.html
  outputs.py        the list of generated files; build and check
  links.py          URL collection and the link check
tests/              pytest: money, schema, validation rules, CLI, and a golden test
                    that the committed output matches the data
```

Run the checks CI runs:

```sh
cd tools/asset-research
ruff check . && ruff format --check . && pytest
```

## Research notes

The raw research logs from the two passes (26 and 27 Nov 2026) are in [docs/research/](../../docs/research/).
