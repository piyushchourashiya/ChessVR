# ChessVR docs

## Planning

| Doc | What it is |
|---|---|
| [development-plan.md](development-plan.md) | The step-by-step plan from the greybox to the store: quality bars, decisions, phases 0–8 with exit gates, budget lines, risks |

## Design (hand-written)

| Doc | What it is |
|---|---|
| [piece-clips/](piece-clips/README.md) | The clip framework: the 5-second civ clip each move plays, its timing, settings, VR and IP rules, and the templates |
| [piece-clips/pilot/](piece-clips/pilot/) | Shot sheets and civ kits for the 4 pilot civs: [Britons](piece-clips/pilot/britons.md), [Mongols](piece-clips/pilot/mongols.md), [Aztecs](piece-clips/pilot/aztecs.md), [Japanese](piece-clips/pilot/japanese.md) |
| [engine/stockfish-integration.md](engine/stockfish-integration.md) | How Stockfish runs on Quest as the AI opponent and the evaluation bar |

## Asset picks (generated, don't edit)

These files are rendered from [data/asset-research/](../data/README.md) by [tools/asset-research](../tools/asset-research/README.md). To change a pick, edit the data and rebuild.

| Doc | What it is |
|---|---|
| [asset-picks/pieces/](asset-picks/pieces/README.md) | Models, animations, SFX and VFX for the 24 pilot pieces, with licences, prices, gaps and accuracy flags |
| [asset-picks/world/](asset-picks/world/README.md) | Everything else: surroundings, board sets, ambience, music, UI, XR tech, store art |
| [asset-picks/board.html](asset-picks/board.html) | Both passes on one interactive page. Download it and open it in a browser |

## Reference and research

| Doc | What it is |
|---|---|
| [reference/aoe2-de-civilisations.md](reference/aoe2-de-civilisations.md) | The 56 civilisations players choose from: region, era, history, gameplay profile |
| [research/pieces-research-log.md](research/pieces-research-log.md) | Raw notes and sources from the pieces pass (26 Nov 2026) |
| [research/world-research-log.md](research/world-research-log.md) | Raw notes and sources from the world & game pass (27 Nov 2026) |
| [research/asset-fit-review.md](research/asset-fit-review.md) | Which asset picks don't fit their description, and how to make them instead (4 Dec 2026) |

The latest link-check results for every source URL are in [data/asset-research/linkcheck.csv](../data/asset-research/linkcheck.csv).
