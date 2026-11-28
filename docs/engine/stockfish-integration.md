# Stockfish integration

ChessVR uses [Stockfish](https://github.com/official-stockfish/Stockfish) for two jobs: an **AI opponent** and a live **evaluation bar**. This doc covers how the integration works on the target setup: **Unity** on **Meta Quest standalone**, where the engine runs on the headset.

| Section | What it covers |
|---|---|
| [1. How it works](#1-how-it-works) | The overall design: a separate engine process that talks UCI |
| [2. UCI cheat-sheet](#2-uci-cheat-sheet) | The commands and replies ChessVR uses |
| [3. Building for Quest](#3-building-stockfish-for-quest) | Cross-compiling for Android ARM64 |
| [4. Packaging and launching](#4-packaging-and-launching-on-quest) | How the app ships and starts an executable on Android |
| [5. Unity architecture](#5-unity-architecture) | Classes, threading, lifecycle |
| [6. Two processes](#6-two-roles-two-processes) | Why the opponent and the eval bar each get their own engine |
| [7. AI opponent](#7-ai-opponent) | Difficulty levels, timing with the piece clips, resigning |
| [8. Evaluation bar](#8-evaluation-bar) | Score → bar, smoothing, placement in VR |
| [9. Performance](#9-performance-on-quest) | CPU, memory, thermals |
| [10. Licensing](#10-licensing-gplv3) | GPLv3 obligations |
| [11. Test plan](#11-test-plan) | How to check that it works |

Facts in this doc were checked against **Stockfish 19** (tag `sf_19`). When the pinned version changes, re-check §2, §3 and §6.

---

## 1. How it works

Stockfish is a **command-line program with no user interface**. It reads text commands on standard input and writes replies on standard output, using the **UCI** (Universal Chess Interface) protocol. Every chess GUI uses it this way, and ChessVR does the same.

```
 ┌──────────────── ChessVR (Unity, C#) ────────────────┐
 │                                                     │
 │  Game rules model  ──►  IChessEngine                │
 │  (board, moves, FEN)        │                       │
 │  ◄── moves, scores ─────────┤                       │
 │                         UciEngine                   │
 │                    (writes commands, parses replies)│
 │                             │                       │
 │                      IEngineTransport               │
 │          ┌──────────────────┴──────────────┐        │
 │  AndroidProcessTransport        DesktopProcessTransport
 │  (Java ProcessBuilder)          (System.Diagnostics.Process)
 └──────────┼──────────────────────────────────┼───────┘
            │ stdin / stdout (UCI text)        │
     ┌──────▼──────┐                    ┌──────▼──────┐
     │ stockfish   │  on Quest          │ stockfish   │  in the Editor
     │ (ARM64)     │                    │ (macOS/Win) │
     └─────────────┘                    └─────────────┘
```

Rules:

- **ChessVR's rules model owns the game.** It decides what is legal and keeps the board, the move list and the clocks. The engine only receives a position and sends back a move or a score. It never holds game state that ChessVR depends on.
- **The engine is a separate process, not a linked library.** This keeps the GPL boundary clean (see §10). It also means an engine crash can't take the app down.
- **Each move is sent as a whole position.** Before every search ChessVR sends the starting position plus the full move list. If the engine restarts, nothing is lost.

## 2. UCI cheat-sheet

`→` is ChessVR writing to the engine. `←` is the engine replying.

| Step | Lines | Notes |
|---|---|---|
| Handshake | `→ uci` / `← id name Stockfish 19` … `← uciok` | Wait for `uciok` before sending anything else. |
| Configure | `→ setoption name Threads value 1`<br>`→ setoption name Hash value 16` | Only send this between searches. |
| Sync | `→ isready` / `← readyok` | Send after `setoption` and `ucinewgame`, and wait for the reply. |
| New game | `→ ucinewgame` | Clears the engine's memory of the previous game. |
| Position | `→ position startpos moves e2e4 e7e5 g1f3` | Moves are in long algebraic form. A promotion adds the piece letter, e.g. `e7e8q`. Castling is the king's move, e.g. `e1g1`. |
| Search | `→ go movetime 1000` or `→ go depth 18` | Searches for a fixed time (ms) or to a fixed depth. |
| Progress | `← info depth 14 … score cp 34 wdl 412 503 85 … pv e2e4 e7e5` | Sent repeatedly during a search. `wdl` appears only with `UCI_ShowWDL` on. |
| Result | `← bestmove g1f3 ponder b8c6` | Ends the search. Ignore `ponder`, since ChessVR doesn't use pondering. |
| No legal move | `← bestmove (none)` | Checkmate or stalemate. ChessVR's rules model should catch these first, but the parser must handle it. |
| Interrupt | `→ stop` | The engine replies with `bestmove` right away. |
| Shut down | `→ quit` | The process exits. |

**Options ChessVR uses** (Stockfish 19 values):

| Option | Type | Default | Range | Used for |
|---|---|---|---|---|
| `Threads` | spin | 1 | 1–1024 | CPU threads per process (§9) |
| `Hash` | spin | 16 | MB | Memory for the search table |
| `Skill Level` | spin | 20 | 0–20 | The lowest difficulty levels |
| `UCI_LimitStrength` | check | false | — | Turns on `UCI_Elo` |
| `UCI_Elo` | spin | 1320 | 1320–3190 | Playing strength by rating, anchored to CCRL 40/4 |
| `UCI_ShowWDL` | check | false | — | Win/draw/loss numbers for the eval bar |
| `MultiPV` | spin | 1 | 1+ | Keep at 1 |

**Things that catch people out with scores:**

- `score` is from the **side to move's point of view**. `cp 50` with Black to move means Black is better. Flip the sign to get White's view.
- `score mate 3` means mate in 3 moves for the side to move, and `mate -3` means it gets mated in 3.
- Stockfish **normalises** centipawns, so `cp 100` means about a 50% chance of a *win*, not a 50% expected score. Don't use centipawns as a probability. Use `wdl` instead (§8).

## 3. Building Stockfish for Quest

Pin one release tag (currently `sf_19`) and record it in the build script.

| Step | Command |
|---|---|
| Put the Android NDK compilers on `PATH` | `export PATH="<ndk>/toolchains/llvm/prebuilt/darwin-x86_64/bin:$PATH"` |
| Get the network (it's embedded in the binary) | `make net` |
| Build | `make -j build ARCH=armv8-dotprod COMP=ndk` |
| Strip debug symbols | `make strip ARCH=armv8-dotprod COMP=ndk` |

Notes:

- `armv8-dotprod` is the fastest ARM64 build. Quest 2 and Quest 3 CPUs support it. Also build plain `armv8` as a fallback, and check on device that the dotprod build starts.
- Use NDK r27c or later. The Stockfish Makefile asks for r27c. `COMP=ndk` builds a statically linked, position-independent executable, so the binary has no extra dependencies.
- The NNUE network (`nn-1a298aa575a0.nnue`, about 98.5 MB) is **embedded in the binary** by default. There's no separate file to ship, but the binary is about 100 MB.
- Keep the build script in the repo (for example `tools/build-stockfish-android.sh`). The GPL source offer (§10) has to point at exactly what was shipped.

## 4. Packaging and launching on Quest

The tricky part is Android itself. Since Android 10, an app can't run executables from its own data folders. The only place an app is allowed to run its own binaries from is its **native library folder** (`nativeLibraryDir`).

| Step | What to do |
|---|---|
| Name it like a library | Rename the binary to `libstockfish.so`. Android only extracts files named `lib*.so`. It is still an executable, not a library. |
| Put it in the plugin folder | `Assets/Plugins/Android/libs/arm64-v8a/libstockfish.so`. In the import settings, set the platform to Android and the CPU to ARM64. |
| Make Android extract it | Set `android:extractNativeLibs="true"` on `<application>` in a custom `AndroidManifest.xml`, or set `useLegacyPackaging true` in the Gradle template. Without this, the file stays inside the APK and can't be run. |
| Start it | A small Java plugin, `Assets/Plugins/Android/StockfishProcess.java`, runs `new ProcessBuilder(nativeLibraryDir + "/libstockfish.so").start()` and exposes write-line, read-line and destroy. |
| Call it from C# | `AndroidProcessTransport` uses `AndroidJavaObject` to call the plugin. |

Rules:

- **Never `System.loadLibrary` it.** Loading it would link Stockfish into the app (see §10), and it isn't built to be loaded that way anyway.
- **Don't use `System.Diagnostics.Process` on Android.** It is unreliable under IL2CPP. Only `DesktopProcessTransport` uses it.
- **In the Editor**, `DesktopProcessTransport` runs a macOS or Windows Stockfish binary from `StreamingAssets/` (Editor only). Most engine work can be tested without the headset.

## 5. Unity architecture

| Type | Job |
|---|---|
| `IChessEngine` | What the game talks to: `NewGame()`, `SetPosition(startFen, moves)`, `RequestMove(settings) → Task<Move>`, `Analyse(position)`, `event OnEval`. |
| `UciEngine : IChessEngine` | Formats commands and parses replies. Does the `uci`/`isready` handshake, applies options, and times out stalled searches. |
| `IEngineTransport` | `Start()`, `WriteLine(string)`, `event LineReceived`, `Stop()`. |
| `AndroidProcessTransport` | Quest: uses the Java plugin from §4. |
| `DesktopProcessTransport` | Editor and desktop: uses `System.Diagnostics.Process`. |
| `EngineReply` types | `InfoLine` (depth, score cp or mate, WDL, PV) and `BestMove` (move or none). |

**Threading.** A background thread reads the engine's output line by line. Parsed replies go into a thread-safe queue, and a `MonoBehaviour` drains the queue in `Update()`. Unity objects are only ever touched on the main thread.

**Lifecycle.**

| Event | Action |
|---|---|
| Match starts with AI or the eval bar on | Start the needed processes (§6), run the handshake, set options, then `ucinewgame` + `isready`. |
| `OnApplicationPause(true)` (headset taken off) | `stop` every search. Keep the processes running. |
| `OnApplicationPause(false)` | Resend the current `position` and restart whatever search was running. |
| Match ends | `ucinewgame`. Keep the processes running for a rematch. |
| App quits | `quit`, wait about 500 ms, then destroy the process. |
| Process dies or a search times out | Log it, restart the process, resend the position, and retry once. If it fails again, show "Engine unavailable" and offer to continue without the AI or the bar. |

## 6. Two roles, two processes

| Process | Purpose | Settings |
|---|---|---|
| **Opponent** | Plays the AI's moves | `UCI_LimitStrength` + `UCI_Elo`, or `Skill Level` (§7). `Threads` 1–2, `Hash` 16–32. |
| **Analyst** | Feeds the eval bar | Full strength, `UCI_ShowWDL true`, `Threads` 1, `Hash` 16. Each position is searched for a capped time or depth, and then the process sits idle. |

Why two:

- A weakened opponent produces weakened scores. The bar has to show the real evaluation, even when the AI is set to beginner.
- One process can run only one search at a time. The bar needs to update while the AI is thinking.

What it costs: each process loads its own copy of the roughly 98.5 MB network, so expect about 250 MB of RAM for the pair. Quest 2 (6 GB) and Quest 3 (8 GB) can afford that, but measure it (§9). The APK only grows by one binary, because both processes run the same file.

A process is only started when its role is in use. A human-vs-human game with the bar off starts no engine at all.

## 7. AI opponent

**Difficulty ladder.** Levels 1–2 are below Stockfish's lowest rated strength (1320), so they use `Skill Level`. Higher levels use `UCI_Elo`. The values are starting points to tune in playtests.

| Level | Name | Setting | `go` |
|---|---|---|---|
| 1 | Beginner | `Skill Level 0` | `movetime 100` |
| 2 | Novice | `Skill Level 3` | `movetime 200` |
| 3 | Casual | `UCI_Elo 1400` | `movetime 1000` |
| 4 | Club | `UCI_Elo 1700` | `movetime 1000` |
| 5 | Expert | `UCI_Elo 2000` | `movetime 1000` |
| 6 | Master | `UCI_Elo 2400` | `movetime 1500` |
| 7 | Maximum | no limit | `movetime 2000` |

`UCI_Elo` is calibrated at a 120 s + 1 s time control. Very short move times make a level play below its rating.

**Timing with the piece clips.** This follows the [piece-clips rules](../piece-clips/README.md#1-timing-the-clip-is-the-move): a move is committed on input, and the clip is only presentation.

1. The human's move commits, and the opponent's search **starts at once**, in parallel with the human's clip.
2. The engine's move is applied when **both** `bestmove` has arrived **and** a minimum think delay has passed.
3. The minimum think delay depends on the player's effective clip mode:

| Clip mode | Minimum delay before the AI's move | Why |
|---|---|---|
| Full | Until the human's clip ends (5.0 s) | Otherwise the AI's move would trigger the snap-to-final-pose rule and cut off the clip on every turn |
| Quick | 1.5 s | The length of a Quick clip |
| Neutral | 0.6 s | So the AI never looks instant |

In timed games the AI's clock runs from step 1. The delay is only presentation, so the engine is never charged for it.

**Resigning and offering draws** (optional, off at levels 1–3). These use the analyst's score, not the opponent's. The AI resigns if its expected score stays below 2% for 3 of its moves in a row. It accepts a draw offer if its expected score is between 40% and 60% after move 40.

## 8. Evaluation bar

**Score to bar.**

1. Take the latest `info` line from the analyst that has `wdl W D L` (each in per-mille).
2. Expected score for the side to move = `(W + D/2) / 1000`. Flip it (`1 − x`) when Black is to move, to get White's share.
3. That value sets the White portion of the bar, from 0 to 1.
4. If the line has `score mate N`, fill the bar fully for the winning side and label it `M|N|`, e.g. "M3".
5. Label: `+1.2`-style pawns from `cp / 100` in White's view, or the mate label.

WDL is used instead of a curve over centipawns, because Stockfish's centipawns are normalised to win chance (§2) and a hand-made curve would misread them.

**Avoiding flicker.**

- Only update from `info` lines at depth 10 or more. Shallow lines swing a lot.
- Ease the bar towards the new value over about 0.3 s.
- When a move is made, keep showing the old value until the new search reaches depth 10.

**Placement and settings.**

- A world-space bar along one board edge, beside the players. Light and dark halves, readable from either side of the table. It has no depth effects and doesn't move suddenly, which keeps it comfortable.
- A per-player setting `evalBar = On / Off`, like `clipMode`.
- A game-level flag `evalBarAllowed`, like `clipsEnabled`. Default: **off in rated or timed human-vs-human games** (the bar is an assist), **on in casual and AI games**. The game flag always wins.

## 9. Performance on Quest

The engine uses CPU cores that the app also needs to hold its frame rate.

| Limit | Value | Why |
|---|---|---|
| Total engine threads | ≤ 3 (opponent 2 + analyst 1) | Leaves cores for Unity's main and render threads |
| Analyst search | `go movetime 1500` per position, or `go depth 18`, whichever comes first | Never `go infinite`. A search that never stops drains the battery and heats the headset. |
| Analyst when idle | Doesn't run until the position changes | |
| Pondering | Off | Thinking on the opponent's time doubles the CPU load |

Check on device with the **OVR Metrics Tool**:

- The frame rate holds at 72 or 90 Hz while both processes search.
- The total RAM of both processes (expected about 250 MB).
- A 30-minute AI game at level 7 with the bar on, looking for thermal throttling and battery drain.

If the frame rate drops, cut the opponent to 1 thread first, then shorten the analyst's search time.

## 10. Licensing (GPLv3)

Stockfish is licensed under **GPLv3** (license file `Copying.txt` in the Stockfish repo). The copyright holders are listed in its `AUTHORS` file.

- **A separate process talking over pipes** (§4) is generally accepted as *not* making ChessVR a derivative work, so ChessVR's own code can stay proprietary.
- **Linking Stockfish into the app** (`System.loadLibrary`, a native plugin, compiled-in source) would make ChessVR a GPLv3 work. Don't do it.

What ChessVR must do when it ships:

| Requirement | How |
|---|---|
| Include the license | Ship `Copying.txt`, viewable in the app |
| Credit it | An About/Credits screen: "Stockfish 19, GPLv3, © the Stockfish developers", with a link to the project |
| Offer the source | Link to the exact tag (`sf_19`), plus the build script from §3 and any patches |
| Don't hide changes | If Stockfish is ever patched, publish the patch under GPLv3 |

Get a legal review before submitting to the Meta Horizon Store.

## 11. Test plan

| Level | What | How |
|---|---|---|
| Parser unit tests | `info` lines with `cp`, `mate`, negative mate, `wdl`, a missing `wdl`, `bestmove (none)`, `bestmove` with and without `ponder` | Recorded transcripts in Edit Mode tests |
| Protocol in the Editor | Handshake, options, a full game vs the AI at every level, `stop` in the middle of a search | `DesktopProcessTransport` with the macOS binary |
| Score view | The bar is right with Black to move (sign flip) and with mate for each side | Set up known positions from FEN |
| On device: launch | The process starts from `nativeLibraryDir`, and the dotprod build runs, otherwise the fallback | `adb logcat` with engine traffic logged at debug level |
| On device: lifecycle | Headset off and on in the middle of a search, killing the engine process with `adb shell kill`, quitting the app | Check that it recovers as described in §5 |
| On device: clips | The AI's move waits for the human's clip in Full, Quick and Neutral modes | Play a game in each mode |
| On device: performance | The checks from §9 | OVR Metrics Tool |
