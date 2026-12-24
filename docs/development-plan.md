# ChessVR development plan

*Written 25 December 2026. Update it at every gate (see [§8](#8-keeping-this-plan-current)).*

This is the step-by-step plan for taking ChessVR from its current state, a design and a three-clip greybox, to a game on the Meta Horizon Store.

**Goal:** ChessVR is a professionally made game. Its gameplay, asset quality and graphics are on par with the work of top studios.

| Section | What it covers |
|---|---|
| [1. Quality bars](#1-quality-bars) | What "on par with top studios" means, as things that can be measured |
| [2. Where the project stands](#2-where-the-project-stands) | What exists today and what doesn't |
| [3. Decisions](#3-decisions) | The decisions made, and the open ones with the phase that settles each |
| [4. Who does what](#4-who-does-what) | Owner, Dev and Contractor |
| [5. Phases](#5-phases) | Phases 0 to 8: steps, owners and an exit gate for each |
| [6. Budget lines](#6-budget-lines) | Known figures, and the lines that need quotes |
| [7. Risks](#7-risks) | What could stop the plan, and how each risk is handled |
| [8. Keeping this plan current](#8-keeping-this-plan-current) | How the plan is updated |

---

## 1. Quality bars

"On par with top studios" is only useful if it can be checked. Every phase gate in [§5](#5-phases) refers to these bars.

| Area | Bar | Measured by |
|---|---|---|
| **Rules** | Complete chess rules: castling, en passant, promotion, check, checkmate, stalemate, threefold repetition, the fifty-move rule, insufficient material | Move counts from test positions match the published [perft results](https://www.chessprogramming.org/Perft_Results); unit tests |
| **Play feel** | A new player makes a first move without help. Pieces rarely land on the wrong square | Playtests. The targets are set from the first playtest in Phase 1 |
| **AI** | 7 difficulty levels and the evaluation bar, as designed | [Stockfish integration §7](engine/stockfish-integration.md#7-ai-opponent), [§8](engine/stockfish-integration.md#8-evaluation-bar), [§11](engine/stockfish-integration.md#11-test-plan) |
| **Performance** | 90 Hz target and a 72 Hz floor on Quest 3 and Quest 3S, while both engine processes search. No throttling in a 30-minute game at level 7 with the eval bar on | [OVR Metrics Tool](https://developers.meta.com/vr/documentation/native/android/ts-ovrmetricstool/) on the headset, with the checks in [Stockfish integration §9](engine/stockfish-integration.md#9-performance-on-quest) |
| **Art** | Every asset follows one art bible (the written style guide). The game holds up next to 3 benchmark Quest titles, viewed side by side in the headset | Art-director sign-off on each asset |
| **Animation** | Clips last exactly 5.0 s (Full), 1.5 s (Quick) and 0.4 s (Neutral). A professional animator has polished every clip | PlayMode tests for timing; animation review |
| **Audio** | Original music. All civs are equally loud. Sound comes from the piece's position | Mix review with a loudness meter |
| **Comfort** | The [VR rules](piece-clips/README.md#6-vr-rules) hold in every clip. Seated and standing play, and left-handed play, all work | Review against the rules; playtests |
| **Stability and store** | Meta's store requirements, the [Virtual Reality Checks (VRCs)](https://developers.meta.com/vr/resources/publish-quest-req/), pass. No crash in a 2-hour soak test | QA pass on both headsets |

Three things follow from these bars:

- **Store packs and script-built models are starting points, not final art.** The [asset-fit review](research/asset-fit-review.md#1-bad-fits) grades 14 picks as bad fits, and the picked pieces come from more than 8 sellers with no shared style. Hero characters need a professional art and animation pass to reach the art bar.
- **Detail goes where a seated player sees it.** A piece stands a few centimetres tall on a 5.2 cm base and is seen from 0.5–2 m, but players lean in. Silhouette, materials, lighting and animation matter more than fine surface detail.
- **Scope stays narrow.** One person with contractors can match a large studio's quality only on a small game. The plan keeps v1 to 4 civs against the AI, and has two go/no-go gates before the large spending starts.

## 2. Where the project stands

As of 25 December 2026:

| Area | Exists | Missing |
|---|---|---|
| **Design** | The [clip framework](piece-clips/README.md); 4 civ kits with 24 shot sheets (72 clips); the [Stockfish design](engine/stockfish-integration.md) | Checkmate, draw and resign sequences; UI design; art direction |
| **Game** | The clip system, and a greybox of the Aztec King's 3 clips, with tests ([Game/README.md](../Game/README.md)) | Chess rules, piece grabbing, the engine build, UI, final art |
| **Unity project** | Code, assembly definitions, package list | It is unverified: no `.meta` files or `ProjectSettings/` are committed, the Unity CI job is skipped, and the Clips/Greybox assembly split has never been compiled |
| **Art** | Asset picks for 24 pieces and the world ([asset-picks/](asset-picks/pieces/README.md)); the [asset-fit review](research/asset-fit-review.md); one script-built sample, the Aztec war canoe ([tools/procedural-art](../tools/procedural-art/README.md)) | An art bible; any final asset |
| **Repo** | Data with schemas, the asset tool, CI for data and docs. The restructure, the asset-fit review, the canoe sample and this plan are all on `main` (pull request #2 is merged) | The asset-fit review and the canoe sample still await review (step 0.2) |

## 3. Decisions

### Made on 25 December 2026

| Decision | Choice | Effect on the plan |
|---|---|---|
| Who builds it | The owner, working solo with contractors | Each outside package is quoted before it starts. Hiring is by package, not by head |
| What v1 includes | The 4 pilot civs (Britons, Mongols, Aztecs, Japanese) against the AI | Online play is Phase 8 |
| Devices | Quest 3 and Quest 3S | One performance budget. Both use the same chipset; the 3S has the lower-resolution display, so text and small pieces are also checked on it |
| First civ at ship quality | Britons | 5 of 6 pieces are graded "fixable", 4 of them from one store pack, so the slice doesn't wait for a commission |

### Open

| Decision | Settled in | Notes |
|---|---|---|
| Where licensed art is stored | Phase 0 | This repo is public, and store packs can't be committed |
| The game's name | Phase 0 | Clear the name before the logo and store page are made |
| Art style and the 3 benchmark titles | Phase 2 | Candidates: *Demeo* (tabletop play), *Moss: Book II* (small animated characters), *Red Matter 2* (standalone graphics). The art director confirms them |
| Which assets may be script-built | Phase 2 | The art director reviews the canoe sample |
| The Britons look: 1270s great helm or 1340–1415 bascinet | Phase 2 | The [accuracy flags](asset-picks/pieces/README.md#8-accuracy-flags-for-the-shot-sheets) suggest 1340–1415 |
| The Japanese Knight's weapon: bow or spear | Phase 2 | Same flags |
| Scale of multi-body pieces (pawn with pony, ger cart with oxen) | Phase 2 | They must fit a 5.2 cm base and the triangle budget |
| Render settings | Phase 2 | Decided by measuring on the headset |
| Budget and dates | End of Phase 2 | Set once quotes are in. This plan has no dates until then |
| Languages at launch | Phase 5 | |
| Price | Phase 7 | |

## 4. Who does what

| Role | Who | Does |
|---|---|---|
| **Owner** | The project owner | Unity editor and headset work, accounts, purchases, hiring, playtests, and the approval at every gate |
| **Dev** | The owner working with Claude Code in this repo | C# code and tests, tools, data, docs, CI, contractor briefs |
| **Contractor** | Hired per package | Art direction, character art, animation, environment art, music, sound, illustration, history review, QA, legal advice |

Claude Code can't run Unity or a headset. Until CI produces builds, every step that needs the editor or the device is the Owner's.

## 5. Phases

| Phase | Purpose | Exit gate, in short |
|---|---|---|
| [0. Foundation](#phase-0-foundation) | Make the project real: merge, open in Unity, switch to URP, run on a headset | Unity CI is green and the greybox runs on a Quest 3 |
| [1. Playable chess in greybox](#phase-1-playable-chess-in-greybox) | Prove the game is correct and fun before paying for art | A full game against every AI level on the headset; playtest targets met |
| [2. Art direction and production plan](#phase-2-art-direction-and-production-plan) | Lock the look, the render settings and the contractors | Art bible approved; frame rate proven at full budget; quotes in; **go/no-go** |
| [3. Vertical slice: Britons](#phase-3-vertical-slice-britons) | One civ and the whole game loop at ship quality | Every quality bar passes; **go/no-go** for production |
| [4. Content production](#phase-4-content-production) | Japanese, Mongols and Aztecs to the same standard | All 24 pieces and 4 environments signed off |
| [5. Feature completion](#phase-5-feature-completion) | Everything a shipped game needs around the match | Alpha: feature complete |
| [6. Beta](#phase-6-beta) | Optimise, polish, test | Release candidate |
| [7. Launch](#phase-7-launch) | Store page, review, release | Live on the Meta Horizon Store |
| [8. After launch](#phase-8-after-launch) | Patches, then online play and more civs | Ongoing |

```
Phase 0 ──► Phase 1 ──┐
        └─► Phase 2 ──┴─► Phase 3 ──► Phase 4 ──┐
                                  └─► Phase 5 ──┴─► Phase 6 ──► Phase 7 ──► Phase 8
```

Phases 1 and 2 run side by side, as do Phases 4 and 5. A phase ends only when every item in its gate is ticked.

### Phase 0: Foundation

**Needs:** nothing.

| Step | What | Owner |
|---|---|---|
| 0.1 | Merge pull request #2 into `main`. It holds the restructure, the asset-fit review, the canoe sample and this plan. **Done on 25 December 2026** | Owner |
| 0.2 | Review the asset-fit review and the canoe sample, and record the outcome in each. The canoe is in the repo as a sample only. Whether script-built art meets the art bar is decided in step 2.4 | Owner, Dev |
| 0.3 | Choose the Unity 6 LTS patch version first. The project is pinned to 6000.0.23f1, and the [world research log](research/world-research-log.md) notes that Meta's Interaction SDK needs 6000.0.66f2 or later. Install that version with Android Build Support, open `Game/` and follow the [first-time setup](../Game/README.md#first-time-setup). Commit the `.meta` files and `ProjectSettings/` | Owner |
| 0.4 | Run the EditMode and PlayMode tests in the editor. This is the first compile of the Clips/Greybox split. Fix what fails | Owner, Dev |
| 0.5 | Add the Unity licence secrets to the GitHub repo so the Unity tests run in CI. Install Git LFS | Owner |
| 0.6 | Switch the project to URP (Unity's Universal Render Pipeline) now, while no materials exist. Re-run the tests, and check by eye that the greybox still looks right in the editor and on the headset: the tests measure timing, not appearance. Update the note in the [known limits](../Game/README.md#known-limits-of-the-greybox) | Dev, Owner |
| 0.7 | Get a Quest 3 and a Quest 3S, a Meta developer account and organisation, developer mode on both headsets, and the OVR Metrics Tool | Owner |
| 0.8 | Build the greybox to the Quest 3. Record the baseline: frame rate, CPU and GPU load | Owner |
| 0.9 | Shorten the loop between an edit and a test on the headset. Quest Link needs Windows. Try the [Meta XR Simulator](https://developers.meta.com/vr/documentation/unity/xrsim-getting-started/), which runs on Apple-silicon Macs. It needs Meta's XR Core SDK, which the project doesn't use yet | Owner, Dev |
| 0.10 | Decide where licensed art lives: make the repo private, or keep a private submodule for art. Check first: GitHub Actions minutes and LFS quota on private repos, and whether contractors need their own store-licence seats | Owner |
| 0.11 | Book a legal review now, not at submission. Topics: the Stockfish set-up as a separate GPL process ([§10](engine/stockfish-integration.md#10-licensing-gplv3)); the use of the Age of Empires II–derived civ roster and [reference doc](reference/aoe2-de-civilisations.md); clearing the game's name | Owner |

**Exit gate**

- [x] Pull request #2 is merged, and nothing is left uncommitted (25 December 2026)
- [ ] The Unity tests (EditMode and PlayMode) pass in CI
- [ ] The greybox runs on a Quest 3 under URP at 72 Hz or better and looks as it did before the switch, with the numbers recorded
- [ ] The art storage decision is made
- [ ] The legal review is booked, with its three topics

### Phase 1: Playable chess in greybox

**Needs:** Phase 0. All pieces stay as primitive shapes. The aim is a correct, comfortable, complete game of chess before any money goes into art.

| Step | What | Owner |
|---|---|---|
| 1.1 | `ChessVR.Chess`: the rules, as a plain C# assembly with no Unity references. Legal moves, check, checkmate, stalemate, the three draw rules, and FEN, PGN and UCI text. Tested with perft: counting every legal move sequence to a fixed depth and comparing with published counts | Dev |
| 1.2 | `ChessVR.Game`: match state, turns, clocks and settings (`clipsEnabled`, `clipMode`, `evalBar`). It commits a move on input and picks the clip variant by the rule in the [clip framework §3](piece-clips/README.md#3-variants): `special`, then `capture`, then `move` | Dev |
| 1.3 | Stockfish, as designed: the Android build ([§3](engine/stockfish-integration.md#3-building-stockfish-for-quest)), packaging and launch ([§4](engine/stockfish-integration.md#4-packaging-and-launching-on-quest)), the engine classes ([§5](engine/stockfish-integration.md#5-unity-architecture)), the 7 levels ([§7](engine/stockfish-integration.md#7-ai-opponent)) and the eval bar ([§8](engine/stockfish-integration.md#8-evaluation-bar)) | Dev; Owner for the on-device checks |
| 1.4 | Piece handling in VR, with controllers and with hand tracking (XR Interaction Toolkit 3 and XR Hands, already picked). Grab and place, hover outline, legal-move dots, snap to the square, return on an illegal move, the promotion picker, haptics, seated and standing play, table height | Dev, Owner |
| 1.5 | The 4 missing base behaviours: `pawn.step`, `knight.leap`, `bishop.glide`, `queen.surge`. The King's stride, the Rook's slide and the Neutral glide exist | Dev |
| 1.6 | Clip records as data assets with an editor, instead of C# code. Then all 18 Britons clips and 6 defeat beats in greybox | Dev |
| 1.7 | A minimal menu: start a match, pick a side, a level and a clock; resign; see the result | Dev |
| 1.8 | Design the checkmate, stalemate, draw and resign sequences, which the clip framework left for later. Write them up beside the clip framework | Dev, Owner |
| 1.9 | CI builds the Android app on every merge, so any commit can be put on a headset | Dev |
| 1.10 | Playtest with at least 5 people, each playing full games in Full, Quick and Neutral modes. Record: the length of a game in each mode; which mode players choose after 10 moves; misplaced pieces per game; time to a new player's first move; any discomfort. Set the play-feel targets from the results | Owner |

**Exit gate**

- [ ] A full legal game against each of the 7 AI levels on the headset, with clocks and the eval bar
- [ ] Perft counts match the published values for the standard test positions
- [ ] The frame rate holds while both engine processes search ([Stockfish integration §9](engine/stockfish-integration.md#9-performance-on-quest))
- [ ] Play-feel targets are written down and met
- [ ] The clip default is confirmed. If most players turn Full clips off, change the clip design before paying for 72 clips
- [ ] The endgame sequences are designed

### Phase 2: Art direction and production plan

**Needs:** Phase 0. Runs beside Phase 1. Its gate needs the Stockfish build from step 1.3. Nothing more is bought or commissioned until the art bible is approved.

| Step | What | Owner |
|---|---|---|
| 2.1 | Hire an art director on contract. The brief: the goal, the piece scale, the VR rules, the civ kits and the budgets | Owner; Dev writes the brief |
| 2.2 | The art bible: the style target and the 3 benchmark titles; painted targets for the 6 Britons pieces, the board and the surroundings; texture detail for a player who leans in; one shading model; lighting; scale rules for multi-body pieces; level-of-detail rules; VFX, UI and audio direction | Contractor |
| 2.3 | Fix the render settings by measurement. Build a proxy scene: 32 stand-in pieces at the full [piece budget](asset-picks/pieces/README.md#3-quest-budget), surroundings at the full [world budget](asset-picks/world/README.md#4-world-budget-on-quest-3), 2 particle systems and 1 dynamic light. Run it on both headsets with both engine processes searching. Choose anti-aliasing, foveation, shadows, lighting and texture format from the results | Dev, Owner |
| 2.4 | The art director reviews the canoe sample and decides which assets may be script-built | Contractor |
| 2.5 | The asset pipeline: names, folders, import presets, and a validator for triangle budgets, part names, footprint and texture detail (reuse the checks in [tools/procedural-art](../tools/procedural-art/README.md)). Add a production tracker under [data/](../data/README.md), with a schema: one row per piece and stage | Dev |
| 2.6 | Settle the open flags in [§3](#3-decisions). Apply the asset-fit review to `data/asset-research` and rebuild the asset docs | Owner, Dev |
| 2.7 | A history review of the Britons kit by someone who knows the period, before its final art starts. The [IP and history rules](piece-clips/README.md#7-ip-and-history-rules) require the fact checks | Contractor |
| 2.8 | Write the contractor briefs: Britons character polish, the pilot commission (step 3.7), animation, surroundings, audio. Get at least 3 quotes for each. Contracts assign the IP, deliver source files, and require any AI-generated material to be declared | Owner; Dev writes the briefs |
| 2.9 | Write the budget and add dates to this plan. Quotes and contracts stay out of this public repo | Owner |

**Exit gate**

- [ ] The art bible is approved
- [ ] The proxy scene holds 72 Hz, with 90 Hz as the target, on Quest 3 and Quest 3S while both engine processes search
- [ ] Quotes are in for the Phase 3 work, and the budget is written
- [ ] Dates are added to this plan
- [ ] **Go/no-go** on the spending for the vertical slice

### Phase 3: Vertical slice: Britons

**Needs:** Phases 1 and 2. A vertical slice is a small part of the game finished to ship quality. Here it is one civ, one set of surroundings, and the whole loop from the menu to the result. The match is Britons against Britons, using the White and Black variants.

| Step | What | Owner |
|---|---|---|
| 3.1 | The 6 [Britons pieces](piece-clips/pilot/britons.md) to final quality: the art pass on the store models, the round tower, props, rigs, levels of detail, White and Black variants | Contractor; Dev for integration |
| 3.2 | Animation: 18 clips, 6 defeat beats and their Quick versions, polished by a professional animator | Contractor |
| 3.3 | VFX and sound effects to the art bible | Contractor, Dev |
| 3.4 | Surroundings: near field, mid field and the far backdrop; the board set; the ambient bed; baked lighting. The method is in the [world picks §5](asset-picks/world/README.md#5-how-to-build-the-surroundings) | Contractor, Dev |
| 3.5 | Music: the Britons' theme, match bed, win cue and loss cue, as the first part of the [music commission](asset-picks/world/README.md#7-music) | Contractor |
| 3.6 | Final UI for the slice's path, from the menu through match setup and the game to the result | Dev, Contractor |
| 3.7 | Pilot commission: the Mexica body and rig with one costume, the Aztec Pawn. 7 pieces in the other civs depend on commissioned characters, so one is made now to learn their cost, lead time and quality | Contractor |
| 3.8 | A review on the headset every week, side by side with the benchmark titles. Keep a fix list | Owner, Contractor |
| 3.9 | An outside playtest with people who haven't seen the game, both chess players and people new to VR | Owner |
| 3.10 | Record what one civ really cost and how long it took: per piece, per clip, for the surroundings and for the commissioned character. Re-forecast Phases 4 to 7 | Owner |

**Exit gate**

- [ ] The slice passes every bar in [§1](#1-quality-bars), on both headsets
- [ ] The art director has signed off every asset
- [ ] The side-by-side review against the benchmark titles passes
- [ ] The pilot commission is delivered and reviewed
- [ ] Actual cost and time are recorded, and the forecast is updated
- [ ] **Go/no-go** for production. On a no-go, the choices are: raise the budget, ship fewer civs, or change the art route

### Phase 4: Content production

**Needs:** the Phase 3 go. Runs beside Phase 5.

| Step | What | Owner |
|---|---|---|
| 4.1 | Send the rest of the Aztec character commission first, because it has the longest lead time | Owner |
| 4.2 | A history and cultural review of each civ kit before its final art starts | Contractor |
| 4.3 | Japanese: 6 pieces (the *sōhei* and the daimyo's *jinbaori* are commissioned costumes), surroundings, audio, music | Contractor, Dev |
| 4.4 | Mongols: 6 pieces (the shaman is a commissioned costume), surroundings, audio, music | Contractor, Dev |
| 4.5 | Aztecs: 6 pieces (4 commissioned characters and the canoe), surroundings, audio, music. Confirm game use of the Tenochtitlan backdrop with its author first ([world picks §13](asset-picks/world/README.md#13-next-steps)) | Contractor, Dev |
| 4.6 | Mixed matches: all 16 civ pairings, each civ's defeat beat against each attacker, loudness matched across civs, and a style review of all 4 civs together | Owner, Dev, Contractor |

Each civ passes the same checklist as the slice before the next one starts its final pass.

**Exit gate**

- [ ] All 24 pieces, their 72 clips and 24 defeat beats are signed off
- [ ] All 4 sets of surroundings, board sets and ambient beds are signed off
- [ ] Every civ pairing plays through without errors

### Phase 5: Feature completion

**Needs:** the Phase 3 go. Runs beside Phase 4.

| Step | What | Owner |
|---|---|---|
| 5.1 | Every screen: main menu, civ select, match setup, in-match menu, results, settings, credits and licences. The 24 piece icons, 4 emblems and the fonts | Dev, Contractor |
| 5.2 | The tutorial: grabbing, moving, clip modes | Dev |
| 5.3 | Comfort and accessibility: seated and standing, left-handed, reach and height, text size, highlights that don't rely on colour alone, volume controls | Dev |
| 5.4 | Build the endgame sequences designed in step 1.8 | Dev, Contractor |
| 5.5 | Passthrough mode: the board on the player's own table | Dev |
| 5.6 | Save and resume a game; rematch; a record of finished games | Dev |
| 5.7 | Audio: the final mix, neutral UI sounds, haptics, and the rest of the music (17 cues, about 25 minutes in all) | Contractor, Dev |
| 5.8 | Release plumbing: signed builds from CI to a Meta release channel, version numbers, crash reporting, a privacy policy | Dev, Owner |
| 5.9 | All text ready for translation; the launch languages chosen | Dev, Owner |

**Exit gate**

- [ ] Alpha: every feature is in, and a player gets from the menu to a result and back without developer tools

### Phase 6: Beta

**Needs:** Phases 4 and 5.

| Step | What | Owner |
|---|---|---|
| 6.1 | Performance in the worst cases: 32 pieces, the heaviest clip and both engine processes; the 30-minute level-7 game; heat, battery, memory, load time and download size | Dev, Owner |
| 6.2 | A QA pass against Meta's VRCs on both headsets | Contractor |
| 6.3 | A closed beta on a Meta release channel. Collect the feedback and fix what it finds | Owner, Dev |
| 6.4 | Polish: transitions, loading, lighting, sound | Dev, Contractor |
| 6.5 | The final legal pass: licences, in-app credits from [Game/CREDITS.md](../Game/CREDITS.md), the Stockfish source offer ([§10](engine/stockfish-integration.md#10-licensing-gplv3)), the privacy policy, the age rating | Owner |

**Exit gate**

- [ ] Release candidate: the VRCs pass, every bar in [§1](#1-quality-bars) holds on both headsets, there are no known crash bugs, and the beta feedback is dealt with

### Phase 7: Launch

**Needs:** Phase 6.

| Step | What | Owner |
|---|---|---|
| 7.1 | Logo, icon, cover art, screenshots and trailer, to the sizes in the [world picks §8](asset-picks/world/README.md#8-store-art) | Contractor, Owner |
| 7.2 | The store page, the price and the submission for Meta's review | Owner |
| 7.3 | The launch plan: a press kit, and chess and VR communities and creators | Owner |
| 7.4 | Launch support: a feedback channel and a first patch planned for the opening week | Owner, Dev |

**Exit gate**

- [ ] ChessVR is live on the Meta Horizon Store

### Phase 8: After launch

- Patches, driven by reviews and crash reports.
- Online play. The world picks list its items as tier 3: avatars, lobby and invites, voice.
- More civs, one kit at a time, reusing art within a region as the [clip framework §5](piece-clips/README.md#5-asset-structure-build-kits-not-336-clips) describes.

## 6. Budget lines

Only two lines have figures today. Both come from the asset research and are already public in the [piece picks](asset-picks/pieces/README.md#6-cost-of-the-top-picks) and [world picks](asset-picks/world/README.md#9-cost). The asset-fit review will change the first.

| Line | Status | Figure |
|---|---|---|
| Store assets: pieces and world | Known; to be revised in step 2.6 | About ₹92,366 (pieces ₹74,935, world ₹17,431) |
| Music: 17 cues, about 25 minutes | Estimate | $10,175–15,450, before players' fees |
| Art director | Quote needed (step 2.1) | |
| Character art: Britons polish | Quote needed (step 2.8) | |
| Character art: commissioned characters and costumes | Quote needed; the pilot in step 3.7 prices the rest | |
| Animation: 72 clips and 24 defeat beats | Quote needed | |
| Surroundings for 4 civs | Quote needed | |
| VFX | Quote needed | |
| Sound design and recording | Quote needed | |
| Logo, emblems and store art | Quote needed | |
| History and cultural reviewers | Quote needed | |
| QA | Quote needed | |
| Legal advice | Quote needed (step 0.11) | |
| Hardware: Quest 3 and Quest 3S | Price at purchase | |
| Accounts and licences: Unity, Meta developer, GitHub | Check the current terms | |

Quotes, contracts and the full budget are kept outside this repo.

## 7. Risks

| Risk | How it is handled |
|---|---|
| The quality goal is larger than a solo-plus-contractor budget | Narrow scope, and two go/no-go gates (the ends of Phases 2 and 3) before the large spending |
| Art from many sources doesn't look like one game | The art bible comes first. Nothing is bought or commissioned before it, and the art director signs off every asset |
| The Quest can't hold the frame rate with 32 characters and two engine processes | The proxy scene in step 2.3 measures this before any art is made |
| A 5-second clip on every move tires players | Tested in greybox in step 1.10, before the 72 clips are paid for |
| Legal questions arrive late: the GPL set-up, the Age of Empires–derived material, the name | The review is booked in step 0.11 |
| Commissioned characters are late, costly or off-style; 7 pieces depend on them | One pilot character (step 3.7) is delivered before the production go/no-go, and the Aztec brief goes out first in Phase 4 |
| The civs are shown inaccurately or disrespectfully | A history and cultural review of each kit before its final art (steps 2.7 and 4.2) |
| Multi-body pieces don't fit the square or the triangle budget | Scale rules in the art bible (step 2.2), tested in the proxy scene |
| One person does all the Unity and headset work, on a Mac without Quest Link | CI builds from step 1.9, and the faster test loop in step 0.9 |
| Licensed art can't be shared with CI or contractors from a public repo | The storage decision in step 0.10, before production art exists |

## 8. Keeping this plan current

- **At each gate:** tick the items, add the date, and record the go or no-go and any change of scope in [§3](#3-decisions).
- **After Phase 2:** add the dates for Phases 3 to 7.
- **After Phase 3:** update the forecast from the slice's real cost and time.
- **Day to day:** track each step as a GitHub issue, grouped under one milestone per phase. This doc holds the plan, and the issues hold the progress.
- A change to the goal, the v1 scope or the devices is a new decision in §3. It isn't a silent edit to a phase.
