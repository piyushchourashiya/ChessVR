# Credits and third-party assets

## Current state

The greybox has **no third-party assets**:

- The pieces, board and effects are built at runtime from Unity's primitive shapes.
- All sounds (conch, slit drum, shell rattles, rustle, paddle splash, board thunk) are generated in code by `Assets/ChessVR/Runtime/Greybox/PlaceholderAudio.cs`.
- Text uses Unity's built-in `LegacyRuntime.ttf` font.

## Adding a third-party asset

Before adding any asset that ChessVR didn't make:

1. Check the licence. CC0 is preferred. If the licence asks for attribution, add it below.
2. Follow the [IP rules](../docs/piece-clips/README.md#7-ip-and-history-rules). Don't use anything taken from Age of Empires or another game.
3. Add a row to the table:

| Asset | Path in project | Source (URL) | Author | Licence | Notes |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Other components with their own licence obligations, such as Stockfish (GPLv3), are covered in [docs/engine/stockfish-integration.md §10](../docs/engine/stockfish-integration.md#10-licensing-gplv3).
