# Asset research tools

These files are the source for the asset-pick docs. The Markdown in [docs/piece-clips/assets/](../../docs/piece-clips/assets/README.md) and [docs/game-assets/](../../docs/game-assets/README.md) is generated, so change a pick in the data files here and then rebuild. Don't edit the Markdown by hand.

## Files
- `scripts/assets_data.py`: the picks for the 24 pilot pieces (models, animations, SFX, VFX) and the price helpers (`inr`, `usd`, `free`, `unknown`).
- `scripts/game_assets_data.py`: everything else (surroundings, board sets, ambience, music, UI, XR tech, store art), plus the flags, gaps and rejected candidates.
- `scripts/build_game_assets_docs.py`: builds both sets of docs, the board's data and the board page.
- `scripts/build_assets_docs.py`: builds the piece docs on their own. It is also used as a module by the script above.
- `scripts/board_template.html`: the page for the asset board.
- `board/chessvr-asset-board.html`: the built board, a single page you can open in a browser. It has two tabs, Pieces and World & game.
- `notes/`: research logs with source URLs, and the link-check results for both passes (as of 27 Nov 2026).

## Rebuild
Python 3, standard library only. The script also checks the data (8 items per civ, 22 shared items, every pick id exists) and stops if something is wrong.

```sh
python3 tools/asset-research/scripts/build_game_assets_docs.py /tmp/asset-build
cp -R /tmp/asset-build/docs/. docs/
cp /tmp/asset-build/board/chessvr-asset-board.html tools/asset-research/board/
```

Prices are as of the `AS_OF` date in each data file. Fab prices are in INR including 18% GST; other stores are in USD, converted at ₹95 per US$ for totals.
