# Assets beyond the pieces: world, audio, UI and store

Everything else the 4 pilot civs need to become a playable, shippable Quest game, beyond the 24 pieces in [piece-clips/assets](../piece-clips/assets/README.md). Researched 27 Nov 2026.

| File | What it is |
|---|---|
| `README.md` (this file) | The list, tiers, budget, licences, shared picks, music, store art, cost, gaps, flags, rejects |
| [britons.md](britons.md) | Britons: surroundings, board set, ambience, emblem, civ-select card, music |
| [mongols.md](mongols.md) | Mongols: the same 8 items |
| [aztecs.md](aztecs.md) | Aztecs: the same 8 items |
| [japanese.md](japanese.md) | Japanese: the same 8 items |

**Tiers.** 1 = needed for a first playable build (a full AI game with any of the 4 civs). 2 = needed to ship on the Meta Horizon Store. 3 = later (online play).
**Status.** Ready = buy or download. Kitbash = bought or free parts plus small custom work. Make in-house = built from free inputs. Gap = commission, or design first.
**Scope.** AI opponent now; online play is listed but not sourced. A full environment per civ plus a passthrough mode. Each player sees their own civ's surroundings and board, so a mixed match needs no neutral world.

## 1. At a glance

| Civ | Near field (table, seat, ground) | Mid field, 3–30 m | Far backdrop and sky | Board set | Ambient bed | Emblem artwork | Civ-select card | Music |
|---|---|---|---|---|---|---|---|---|
| [Britons](britons.md) | Kitbash | Kitbash | Kitbash | Make in-house | Kitbash | Make in-house | Make in-house | Gap |
| [Mongols](mongols.md) | Kitbash | Kitbash | Kitbash | Make in-house | Kitbash | Make in-house | Make in-house | Gap |
| [Aztecs](aztecs.md) | Kitbash | Kitbash | Ready | Make in-house | Kitbash | Make in-house | Make in-house | Gap |
| [Japanese](japanese.md) | Ready | Kitbash | Kitbash | Make in-house | Kitbash | Make in-house | Make in-house | Gap |

32 civ items and 22 shared items: **8 ready**, **18 kitbash**, **23 make in-house**, **5 gap** (44 tier 1, 10 tier 2).

- **Biggest cost: music.** No library is both period-accurate and original, so the plan is a commission: about $10,175–15,450 for 25 minutes.
- **Best find: the Aztec backdrop.** Thomas Kole's *A Portrait of Tenochtitlan*, built with Aztec specialists, is a free CC BY 4.0 Blender file.
- **Weakest area: ambience.** No library covers any civ cleanly. Each bed is assembled from free beds, reused SFX and a few recordings.
- **Free tech** covers hands, haptics, spatial audio and passthrough.
- **Everything bought costs about ₹17,431** on top of the piece picks (₹74,935), so about **₹92,366** for both, before commissions.

## 2. What else the game needs

### For each civ (8 × 4 = 32)

| Asset | Tier | Britons | Mongols | Aztecs | Japanese |
|---|---|---|---|---|---|
| **Near field (table, seat, ground)** | 1 | [Trestle table and bench (Karokami) on turf](britons.md) (Kitbash) | [Raised dais, low table, rugs from the yurt pack](mongols.md) (Kitbash) | [Custom platform, reed mat and icpalli seat](aztecs.md) (Kitbash) | [Japanese War Camp: curtains, stools, table](japanese.md) (Ready) |
| **Mid field, 3–30 m** | 1 | [Hedgerow cards and English oaks](britons.md) (Kitbash) | [Steppe grass (FreshCan), ger camp, herd impostors](mongols.md) (Kitbash) | [Cattails, maize, ahuejote willows (adapted)](aztecs.md) (Kitbash) | [Black pines (cards), castle walls reused](japanese.md) (Kitbash) |
| **Far backdrop and sky** | 1 | [Rendered vista: real terrain, Edwardian-style castle, sky](britons.md) (Kitbash) | [Rendered vista: Orkhon-valley terrain, big sky](mongols.md) (Kitbash) | [Thomas Kole's Tenochtitlan, rendered (CC BY)](aztecs.md) (Ready) | [Leartes castle rendered, misty sky](japanese.md) (Kitbash) |
| **Board set** | 1 | [In-house: oak and limestone, round-tower frame](britons.md) (Make in-house) | [In-house: birch, felt and leather, lattice frame](mongols.md) (Make in-house) | [In-house: basalt and stucco, causeway frame](aztecs.md) (Make in-house) | [In-house: hinoki and lacquer, ishigaki frame](japanese.md) (Make in-house) |
| **Ambient bed** | 1 | [Free wind beds, rooks, one tolled bell](britons.md) (Kitbash) | [Wind beds, herd sounds (BOOM, reused)](mongols.md) (Kitbash) | [Water and reed beds, paddles, valley birds](aztecs.md) (Kitbash) | [Wind in pines, one temple-bell strike](japanese.md) (Kitbash) |
| **Emblem artwork** | 1 | [In-house: three gold lions on red](britons.md) (Make in-house) | [In-house tug emblem; 3D standards reused](mongols.md) (Make in-house) | [In-house chimalli designs from codex models](aztecs.md) (Make in-house) | [In-house invented mon](japanese.md) (Make in-house) |
| **Civ-select card** | 1 | [In-house; Texturina display font](britons.md) (Make in-house) | [In-house; title in traditional Mongolian script](mongols.md) (Make in-house) | [In-house; codex-style frame, UI font](aztecs.md) (Make in-house) | [In-house; Yuji Syuku display font](japanese.md) (Make in-house) |
| **Music** | 2 | [Commission; ERA II samples as input](britons.md) (Gap) | [Commission; Mongolian voice samples as input](mongols.md) (Gap) | [Commission; teponaztli and huehuetl loops as input](aztecs.md) (Gap) | [Commission; taiko samples as input](japanese.md) (Gap) |

### Shared across civs (22)

| Group | Asset | Tier | Status | Pick | Why |
|---|---|---|---|---|---|
| Board and play | White/Black piece bases | 1 | Make in-house | [Poly Haven textures](https://polyhaven.com/textures) | Both sides of a civ share its palette, so a piece's side has to read at 2 m. |
|  | Move feedback: hover outline, legal-move dots, capture rings, last-move and check highlights | 1 | Make in-house | Inverted-hull outline shader and decal rings | Core chess readability. |
|  | Neutral board sounds: lift, slide, place, capture, check, illegal move | 1 | Kitbash | [Wooden Chess Sounds](https://assetstore.unity.com/packages/audio/sound-fx/foley/wooden-chess-sounds-133432) | Neutral mode's 'generic board sound'. Replaces the placeholder thunk. |
|  | Clock readout on the board frame, with press, low-time and flag sounds | 1 | Make in-house | Readout built into each board frame; Foley for press, low-time and flag | Timed games. |
|  | Eval bar on one board edge | 1 | Make in-house | Bar model and material | Stockfish doc §8. |
|  | Captured-piece rows and promotion picker | 1 | Make in-house | Reuse the piece models at small scale | Captures, and pawns promoting to civ models. |
|  | Classic chess set (optional) | 2 | Ready | [Chess Set](https://polyhaven.com/a/chess_set) | Tutorial, or players who want plain pieces. |
| Player | Hands, controllers, grab poses | 1 | Ready | [XR Interaction Toolkit 3 + XR Hands](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-hands-interaction-demo.html) | Picking up pieces. |
|  | Haptic clips: grab, place, capture, check, UI tick | 1 | Ready | [XR Interaction Toolkit 3 + XR Hands](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-hands-interaction-demo.html) | Feedback. |
|  | AI opponent marker: its civ banner and level | 1 | Make in-house | Banner from the emblem art, plus a level badge | AI games. |
| UI | Screens: main menu, civ select, match setup, in-match menu, results | 1 | Make in-house | Match setup: AI level 1–7, time control, clip and eval-bar flags; In-match: resign, draw, settings (clipMode, evalBar, comfort, seat height) | Playing a match from start to finish. |
|  | UI kit: panels, buttons, toggles, sliders | 1 | Make in-house | [Meta Horizon OS UI Set (Figma)](https://developers.meta.com/horizon/documentation/unity/unity-isdk-uiset) | A consistent world-space UI. |
|  | Fonts: UI font plus 4 civ display fonts | 1 | Ready | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans), [Texturina](https://fonts.google.com/specimen/Texturina), [Noto Sans Mongolian](https://fonts.google.com/noto/specimen/Noto+Sans+Mongolian), [Yuji Syuku](https://fonts.google.com/specimen/Yuji+Syuku) | Readable UI and civ identity. |
|  | Icons and UI sounds (hover, click, confirm, back, error) | 1 | Ready | [Phosphor Icons](https://phosphoricons.com), [User Interface SFX Vol. 1 – Medieval RPG GUI Sounds](https://assetstore.unity.com/packages/audio/sound-fx/user-interface-sfx-vol-1-medieval-rpg-gui-sounds-258163) | Menus and settings. |
|  | 24 piece icons | 1 | Make in-house | Render from the piece models | Captured rows, promotion picker, tutorial. |
|  | Credits and licences screen | 2 | Make in-house | Generated from Game/CREDITS.md | Stockfish GPLv3 notice, CC BY credits (Tenochtitlan), asset credits. |
| Audio tech | Spatialiser and outdoor reverb | 1 | Ready | [Meta XR Audio SDK (v85)](https://developers.meta.com/horizon/documentation/unity/meta-xr-audio-sdk-unity/) | VR rule: audio is spatialised at the piece. |
| Rendering | URP shaders for Quest: water, foliage wind, terrain blend | 1 | Kitbash | [Stylized Water 3](https://assetstore.unity.com/packages/vfx/shaders/stylized-water-3-287769) | The environments. URP arrives with the final art. |
| Passthrough | Table detection, board on a stand, shadow catcher, quieter mix | 2 | Kitbash | [Unity OpenXR: Meta (AR Foundation)](https://docs.unity3d.com/Packages/com.unity.xr.meta-openxr@2.4/manual/features/planes.html) | The passthrough mode you asked for. |
| Endgame | Checkmate, stalemate, draw and resign sequences | 2 | Gap | Design first, then source: the king's final defeat, a victory flourish, results stingers | Clip README §3 leaves these to be planned separately. |
| Onboarding | Tutorial: grabbing, moving, clip modes | 2 | Make in-house | Built from the feedback and UI assets | First run. |
| Ship | Logo, icon, store art, screenshots, trailer | 2 | Kitbash | Commission the logo; Render cover art and screenshots in-engine; Capture the trailer on device | Meta Horizon Store submission. |

### Listed, not sourced (tier 3, online)

Opponent avatar, name plates, lobby and invites, voice-chat indicators, rich-presence images, reactions.

### Not recommended

- **Spoken lines in period languages**: Not in the design, and a high accuracy risk.

## 3. How picks were judged

The same gates as the [piece pass](../piece-clips/assets/README.md#2-how-picks-were-judged). Licence is pass/fail; candidates that pass are ranked on accuracy, then quality, then Quest effort, then price.

1. **Accurate.** Fits the kit's period and avoids its "things to avoid" list. Nothing modern: no roads, pylons or contrails in photos and skies; no traffic, planes or out-of-period bells in recordings; no instruments from the wrong period or region in music.
2. **Advanced.** Photoreal PBR with clean LODs. Audio at 24-bit/48 kHz or better with seamless loops; ambisonic beds are a plus. Music played on real period instruments.
3. **Quest fit.** Within the world budget in §4.
4. **Licence.** Allows a commercial Quest game built in Unity. Music must also cover the trailer. Fonts must allow embedding. CC BY assets need a credit; CC BY-NC, editorial and research-only licences are out.

## 4. World budget on Quest 3

The frame is about 1.5M triangles and 200 draw calls ([piece pass §3](../piece-clips/assets/README.md#3-quest-budget)); the pieces use about 450k triangles. These are targets to confirm by profiling.

| Layer | Triangles | Draw calls | Notes |
|---|---|---|---|
| Board set + bases | ≤ 30k | ≤ 10 | One 2K set per civ |
| Near field (≤ 3 m) | ≤ 150k | ≤ 25 | Baked lightmaps |
| Mid field (3–30 m) | ≤ 200k | ≤ 35 | LODs, card foliage, impostors for herds |
| Far field (> 30 m) | ~0 | 1 | Pre-rendered 360° cubemap |
| Hands + UI | ≤ 50k | ≤ 20 | |

Lighting is baked only, so the clip's one dynamic light ([VR rules](../piece-clips/README.md#6-vr-rules)) stays free.

## 5. How to build the surroundings

- **Near field (≤ 3 m):** real geometry (table, seat, ground), cut down to budget, with baked light.
- **Mid field (3–30 m):** low-poly models with LODs, foliage as alpha cards with a wind shader, distant animals as flipbook impostors.
- **Far field (> 30 m):** build each vista at full quality offline (Blender, or Unreal where the licence allows), render a 360° cubemap at seated eye height, and ship it as the skybox. Parallax barely shows beyond about 30 m, so the far view can be top quality for the cost of one texture, and it works from both seats.
- **Real horizons:** the free [Copernicus DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) gives real terrain, for example the Welsh Marches for the Britons and the Orkhon valley for the Mongols.
- **Reuse** from the piece picks: the Leartes castle (Japanese keep and walls), the OCTAGON yurt pack (ger camp, rugs, chests), Crusader Castle (the Britons' distant castle) and the 3D Bear horses (the Mongol herd).
- **Passthrough mode** needs only the board set, bases, a shadow catcher and a quieter mix.

## 6. Shared picks

| Need | Pick | Where · price | Notes |
|---|---|---|---|
| White/Black piece bases | [Poly Haven textures](https://polyhaven.com/textures) | Poly Haven · Free (CC0) | marble_01 (white) and dark_wood (black). CC0. Scanned PBR materials; ids named per use. ◐ listing read |
| Move feedback: hover outline, legal-move dots, capture rings, last-move and check highlights | Make in-house: Inverted-hull outline shader and decal rings | — | |
| ↳ runner-up | [Linework: Outlines and Edge Detection](https://assetstore.unity.com/packages/vfx/shaders/linework-294140) | Unity Asset Store · $22.50 (sale −50%) | Mesh outlines for URP; VR support not stated, so test on Quest. ◐ listing read |
| Neutral board sounds: lift, slide, place, capture, check, illegal move | [Wooden Chess Sounds](https://assetstore.unity.com/packages/audio/sound-fx/foley/wooden-chess-sounds-133432) | Unity Asset Store · $7 | Wood board. Unity Asset Store EULA. Chessmen placing, sliding, scattering, rolling; box and board. ◐ listing read |
| ↳ runner-up | [Ultimate Chess SFX](https://asoundeffect.com/sound-library/Ultimate-Chess-Sfx) | A Sound Effect · $36 | Fuller chess foley (contents unverified). ○ not verified |
| Classic chess set (optional) | [Chess Set](https://polyhaven.com/a/chess_set) | Poly Haven · Free (CC0) | Marble set; reduce from 76.9k tris. CC0. Marble pieces and glossy board; 76,920 tris; 8K textures. ◐ listing read |
| Hands, controllers, grab poses | [XR Interaction Toolkit 3 + XR Hands](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-hands-interaction-demo.html) | Unity packages · Free | Works with the project's OpenXR setup. Unity package licence. Grab interactables, hand visualiser, world-space UI input, haptic impulses; needs OpenXR 1.11+ (the project has 1.13). ◐ listing read |
| ↳ runner-up | [Meta XR Interaction SDK (v209)](https://developers.meta.com/horizon/documentation/unity/unity-isdk-getting-started-unityxr/) | Meta developers · Free | Needs Unity 6000.0.66f2+; the project is on 6000.0.23f1. ◐ listing read |
| Haptic clips: grab, place, capture, check, UI tick | [XR Interaction Toolkit 3 + XR Hands](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-hands-interaction-demo.html) | Unity packages · Free | Haptic impulses through OpenXR. Unity package licence. Grab interactables, hand visualiser, world-space UI input, haptic impulses; needs OpenXR 1.11+ (the project has 1.13). ◐ listing read |
| ↳ runner-up | [Meta Haptics SDK + Haptics Studio](https://developers.meta.com/horizon/documentation/unity/unity-haptics-sdk-get-started/) | Meta developers · Free | Richer clips; needs the Meta XR feature group. ◐ listing read |
| UI kit: panels, buttons, toggles, sliders | [Meta Horizon OS UI Set (Figma)](https://developers.meta.com/horizon/documentation/unity/unity-isdk-uiset) | Meta developers · Free download | Reference for VR sizing and states. Licence not stated on the page. VR buttons, sliders, toggles, dropdowns, dialogs and theming. ◐ listing read |
| Fonts: UI font plus 4 civ display fonts | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) | Google Fonts · Free (OFL) | UI and Aztec text. SIL OFL 1.1. UI text; wide script coverage. ○ not verified |
| ↳ | [Texturina](https://fonts.google.com/specimen/Texturina) | Google Fonts · Free (OFL) | Britons. SIL OFL 1.1. Textura-style blackletter, many weights. ◐ listing read |
| ↳ | [Noto Sans Mongolian](https://fonts.google.com/noto/specimen/Noto+Sans+Mongolian) | Google Fonts · Free (OFL) | Mongols (pre-rendered titles). SIL OFL 1.1. Traditional Mongolian script with vertical forms (v3.001). ◐ listing read |
| ↳ | [Yuji Syuku](https://fonts.google.com/specimen/Yuji+Syuku) | Google Fonts · Free (OFL) | Japanese. SIL OFL 1.1. Brush-style Japanese display face. ◐ listing read |
| Icons and UI sounds (hover, click, confirm, back, error) | [Phosphor Icons](https://phosphoricons.com) | phosphoricons.com · Free (MIT) | Icon set. MIT. Flag, handshake, clock, gear, arrows, crown. ○ not verified |
| ↳ | [User Interface SFX Vol. 1 – Medieval RPG GUI Sounds](https://assetstore.unity.com/packages/audio/sound-fx/user-interface-sfx-vol-1-medieval-rpg-gui-sounds-258163) | Unity Asset Store · $25 | Wood and stone clicks. Unity Asset Store EULA. Wood and stone button clicks, menu transitions. ◐ listing read |
| Spatialiser and outdoor reverb | [Meta XR Audio SDK (v85)](https://developers.meta.com/horizon/documentation/unity/meta-xr-audio-sdk-unity/) | Meta developers · Free | Quest-native; ambisonic beds. Meta SDK licence. HRTF spatialiser, first-order ambisonics (AmbiX), room acoustics; final version, feature-frozen since Feb 2026. ◐ listing read |
| ↳ runner-up | [Steam Audio](https://valvesoftware.github.io/steam-audio) | GitHub · Free (Apache-2.0) | If the frozen Meta SDK becomes a problem. ◐ listing read |
| URP shaders for Quest: water, foliage wind, terrain blend | [Stylized Water 3](https://assetstore.unity.com/packages/vfx/shaders/stylized-water-3-287769) | Unity Asset Store · $25 (sale; was $50) | Aztec lake and canals; test on Quest early. Unity Asset Store EULA. Art-directable URP water; needs Render Graph; VR/Quest support not confirmed. ○ not verified |
| Table detection, board on a stand, shadow catcher, quieter mix | [Unity OpenXR: Meta (AR Foundation)](https://docs.unity3d.com/Packages/com.unity.xr.meta-openxr@2.4/manual/features/planes.html) | Unity packages · Free | Finds the player's real table. Unity package licence. Passthrough and plane detection with a Table label; the player must have run Space Setup. ◐ listing read |

## 7. Music

- **Plan:** one composer, with period-instrument session players per civ. 17 cues: a main-menu theme plus a civ theme, match bed, win cue and loss cue for each civ, about 25 minutes in all.
- **Estimate:** the [2025 GameSoundCon survey](https://www.gamesoundcon.com/post/gamesoundcon-game-audio-industry-survey-2025) puts indie rates at $407 (median) to $618 (average) per finished minute, so **$10,175–15,450** (about ₹9.7–14.7 lakh) before players' fees.
- **Inputs already picked** for the stingers can feed the composer: ERA II Medieval Legends, Sonuscore Mongolian Voices, the Splice throat-singing pack, Loopmasters Teponaztli, Voices of the Aztecs, Sonica Taiko; plus the new Huehuetl loops.
- **Libraries were rejected.** The ones found are generic "medieval" or "Japanese" mood music on later or modern instruments (lute dances from the 16th century, shamisen-led tracks, electronica). Each civ's file lists the instruments that fit its period.
- **Rights:** the contract should cover the game, the trailer and store videos, with no Content ID claims on them.

## 8. Store art

Meta's [store asset guidelines](https://developers.meta.com/horizon/resources/asset-guidelines/) (updated May 2026). Templates: [metaque.st/storetemplates](https://metaque.st/storetemplates).

| Asset | Size | Rules |
|---|---|---|
| Hero cover | 3000 × 900 (10:3) | 24-bit PNG; same design as the covers |
| Cover, landscape | 2560 × 1440 | 24-bit PNG; exact title in the safe area |
| Cover, square | 1440 × 1440 | 24-bit PNG |
| Cover, portrait | 1008 × 1440 | 24-bit PNG |
| Mini landscape | 1080 × 360 | 24-bit PNG |
| Logo (optional) | up to 9000 × 1440 | 32-bit PNG, transparent |
| Icon | 512 × 512 | Square corners, solid fill |
| Spatialized icon | 180 × 180 | Transparent foreground plus a background layer |
| Screenshots | 5 × 2560 × 1440 | Gameplay from the player's view; no text |
| Trailer | 1080p–2K, 30 s – 2 min | MP4, H.264/AAC; in-game footage only |
| Trailer cover | 2560 × 1440 | 24-bit PNG |
| 360 preview (optional) | cubestrip 12288 × 2048 | ≤ 2.3 MB |

Branded art carries the exact app title in the safe area, with no taglines, badges or prices. Render covers and screenshots in-engine; commission the logo.

## 9. Cost

Top picks only, each counted once; items reused from the piece picks aren't counted again.

- **Fab subtotal: ₹10,217** (incl. GST, often sale prices)
- **Other stores: $75.94**
- **World & game total: about ₹17,431** at ₹95/US$
- **With the piece picks: about ₹92,366**
- **Not included:** the music commission (§7), the logo, emblem artwork if commissioned, and session fees.

| Item | Where | Price | Used by |
|---|---|---|---|
| [Medieval Table and Bench](https://www.fab.com/listings/0c7ab790-48de-4799-9ebd-f0dfa61ece1d) | Fab | ₹1,635 | britons.near |
| [UK Hedgerow 3D Collection](https://www.fab.com/listings/ce117f9e-da4d-4172-ae34-750fca2f564b) | Fab | ₹2,181 (from) | britons.mid |
| [Steppe Environment 4x4km Landscape](https://www.fab.com/listings/9cdecdcd-0304-4f49-a3f8-4039aa3b8580) | Fab | ₹3,818 (sale −50%) | mongols.mid |
| [Cattails set mid poly game ready](https://www.fab.com/listings/8d022d02-bfb1-47dd-aff1-aa85fd987338) | Fab | ₹1,090 | aztecs.near, aztecs.mid |
| [Maize – Zea mays](https://www.fab.com/listings/10bb95d6-63a7-42e7-a8ed-c40014b3bd16) | Fab | ₹839 (sale −30%) | aztecs.mid |
| [Huehuetl – Mexican Percussion Loops](https://www.loopcloud.com/genres/146-South-American/products/20722-Huehuetl) | Loopmasters | $10.95 (sale; was $22.22) | aztecs.music |
| [Japanese War Camp](https://www.fab.com/listings/f391463e-f569-4d09-93cc-6ee6d18d16e8) | Fab | ₹654 | japanese.near |
| [Japanese Black Pine Tree Pack](https://superhivemarket.com/products/japanese-black-pine-tree-pack) | Superhive | $7.99 | japanese.mid |
| [Wooden Chess Sounds](https://assetstore.unity.com/packages/audio/sound-fx/foley/wooden-chess-sounds-133432) | Unity Asset Store | $7 | shared.board-sfx |
| [User Interface SFX Vol. 1 – Medieval RPG GUI Sounds](https://assetstore.unity.com/packages/audio/sound-fx/user-interface-sfx-vol-1-medieval-rpg-gui-sounds-258163) | Unity Asset Store | $25 | shared.icons-sfx |
| [Stylized Water 3](https://assetstore.unity.com/packages/vfx/shaders/stylized-water-3-287769) | Unity Asset Store | $25 (sale; was $50) | shared.shaders |

**Free picks:** [Poly Haven textures](https://polyhaven.com/textures), [3 English Oak](https://www.fab.com/listings/8a517c31-6e78-4a42-b84d-3dc65026660f), [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), [Kloofendal 48d Partly Cloudy (Pure Sky)](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky), [Rook-colony recordings (Seaford; Nunney Castle)](https://freesound.org/s/18795/), [Texturina](https://fonts.google.com/specimen/Texturina), [ambientCG materials](https://ambientcg.com), [Rocky Steppe (surface)](https://www.fab.com/listings/8fedab16-e572-4dd7-8e54-df447a50fc1c), [Qwantani Noon (Pure Sky)](https://polyhaven.com/a/qwantani_noon_puresky), [Wind in bush and grass on an Anatolian plain](https://freesound.org/people/felix.blume/sounds/215414/), [Noto Sans Mongolian](https://fonts.google.com/noto/specimen/Noto+Sans+Mongolian), [A Portrait of Tenochtitlan (Blender file)](https://retratodetenochtitlan.mx/files/tenochtitlan_blender.html), [Pizzo Pernice (Pure Sky)](https://polyhaven.com/a/pizzo_pernice_puresky), [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans), [Kloofendal Misty Morning (Pure Sky)](https://polyhaven.com/a/kloofendal_misty_morning_puresky), [Yuji Syuku](https://fonts.google.com/specimen/Yuji+Syuku), [Chess Set](https://polyhaven.com/a/chess_set), [XR Interaction Toolkit 3 + XR Hands](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-hands-interaction-demo.html), [Meta Horizon OS UI Set (Figma)](https://developers.meta.com/horizon/documentation/unity/unity-isdk-uiset), [Phosphor Icons](https://phosphoricons.com), [Meta XR Audio SDK (v85)](https://developers.meta.com/horizon/documentation/unity/meta-xr-audio-sdk-unity/), [Unity OpenXR: Meta (AR Foundation)](https://docs.unity3d.com/Packages/com.unity.xr.meta-openxr@2.4/manual/features/planes.html).

## 10. Gaps and how to fill them

| Gap | Route |
|---|---|
| Music: 17 cues, about 25 minutes | Commission one composer with period-instrument session players per civ; the estimate is in §7. |
| Emblem artwork (4 civs) | Draw in-house, or commission an illustrator, from the kit descriptions and sources. |
| Aztec near field: platform, petate, icpalli | Simple custom models from codex drawings. |
| Ahuejote willows | Adapt a columnar willow or poplar model. |
| Temple-bell and church-bell recordings | Record with permission, or license clean single strikes. |
| Stone, lacquer and felt board foley | Record on the real materials. |
| Endgame sequences | Design first (clip README §3), then source. |
| Game logo | Commission; get quotes. |

## 11. Accuracy flags

Flagged only; the civ kits are unchanged.

- **all civs**: Seated VR needs the board at chair height, but Mongol, Aztec and Japanese people mostly sat low or on the floor. The near-field picks give each civ a raised setting: a dais, a platform with an icpalli, camp stools.
- **britons**: The far-off church bell should be a single tolled bell. Change ringing began in the late 16th or early 17th century.
- **britons**: Leave the hedgerow pack's cotoneaster out; it's a 19th-century garden introduction.
- **britons**: The kit's plain three lions simplify the royal arms, which Edward III quartered with France from 1340.
- **mongols**: The yurt pack's Turkish coffee set and balbal statues don't belong in a 13th-century Mongol camp.
- **mongols**: Titles in traditional Mongolian script only; Cyrillic came in the 1940s.
- **aztecs**: Ahuejote willows edge the chinampas; maize should look like varied landraces, not a modern field.
- **aztecs**: No skull 'death whistle' in the music, and no tropical lowland birds in the ambience.
- **japanese**: The war-camp pack's crest is a chrysanthemum, which the kit bans. Replace it with the invented mon.
- **japanese**: The kit's raked gravel belongs to temple and residence gardens; a castle courtyard may want plain gravel. Check the dates of stone lanterns too.
- **store art**: No Age of Empires names, fonts or look (clip README §7).

## 12. Rejected candidates

| Candidate | Why |
|---|---|
| [Steppe Nomad Camp (TOPRAKLIK, Fab)](https://www.fab.com/listings/625d0854-7929-434a-84ed-9e6dfdee4ce5) | Flagged 'Generated with AI' on Fab; Turkic styling (kilim, turned-leg table, balbal) |
| [Japanese-Style Music Collection (Unity)](https://assetstore.unity.com/packages/audio/music/world/japanese-style-music-collection-155603) | Electronica and piano; not period |
| [Modular Japanese Village – Edo style (Nimikko, Fab)](https://www.fab.com/listings/a3985312-9235-4c59-aa70-6a2b8f29ea09) | Edo period by design |
| [Feudal Japanese Village Environment (Leartes, Fab)](https://www.fab.com/listings/64e34d42-ef01-4a3c-a20c-4892cf3fafd1) | Shrine and cherry-blossom village with Edo tags |
| [Samurai Town Asset Pack (LowPolyBoy, Fab)](https://www.fab.com/listings/605f35be-32a9-4fb3-9166-138fd03e6d78) | Low-poly gradient style; doesn't match the photoreal pieces |
| [Templo Mayor LiDAR scan (CyArk, Open Heritage 3D)](https://openheritage3d.org/project/w47s-yq72) | CC BY-NC-SA: non-commercial only |
| [Stipa gigantea feather grass (3DGardenPlants, Fab)](https://www.fab.com/listings/7ac36515-15a9-42cd-a1ab-56fd13ebc1f0) | A 2 m Iberian ornamental; wrong species and scale for Mongolia |
| [Xeno-canto and Macaulay Library bird recordings](https://xeno-canto.org/71012) | Mostly non-commercial or research licences |

## 13. Next steps

1. Decide the seat-height proposals (§11) and fold them into the civ kits.
2. Download the free picks and buy the paid ones while the Fab sales last.
3. Email Thomas Kole to confirm game use of the Tenochtitlan file, and add its CC BY credit.
4. Build one civ's surroundings end to end (Aztecs or Japanese have the strongest inputs), render its cubemap, and profile on a Quest 3 against §4.
5. Brief the music commission with the civ kits and the instrument lists in each civ file.
6. Add a row to [Game/CREDITS.md](../../Game/CREDITS.md) for every imported asset, including the CC BY and Copernicus notices.
7. Design the endgame sequences (clip README §3), then source them.
