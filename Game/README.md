# ChessVR: Unity project

The Unity 6 project for ChessVR. So far it contains a **greybox of the Aztec King's three clips** (`aztecs.king.move`, `.capture` and `.special`), built from the [clip framework](../docs/piece-clips/README.md) and the [Aztec shot sheet](../docs/piece-clips/pilot/aztecs.md#aztecsking-king-huey-tlatoani). The pieces are made from primitives and the sounds are generated in code. The timing, settings and interrupt rules are the real ones.

## First-time setup

1. **Install Unity 6 LTS** (6000.0.x) with Unity Hub. Add **Android Build Support** (with OpenJDK and Android SDK & NDK) for Quest builds.
2. In Unity Hub, choose **Add ▸ Add project from disk** and pick this `Game/` folder.
   - If Hub warns about the editor version, open the project with the 6000.0.x version you installed.
   - The first open takes a few minutes while Unity creates `Library/` and the project settings.
   - If Package Manager can't find one of the versions in `Packages/manifest.json`, change it to the version Package Manager offers.
3. When Unity asks to **enable the new Input System backends** and restart, click **Yes**.
4. **Set up OpenXR for Quest:** go to **Edit ▸ Project Settings ▸ XR Plug-in Management**.
   - **Android** tab: tick **OpenXR**, then under OpenXR tick the **Meta Quest Support** feature group and add the **Oculus Touch Controller Profile** interaction profile.
   - **Project Validation**: click **Fix All**. This sets things like ARM64, IL2CPP and the minimum Android version.
   - **Desktop** tab (Windows only, for Quest Link): tick **OpenXR** and add the same interaction profile.
5. Run **ChessVR ▸ Build Aztec King Greybox** from the menu bar. This creates:
   - `Assets/ChessVR/Scenes/AztecKingGreybox.unity` (it's also added to the build settings)
   - `Assets/ChessVR/Clips/Aztecs/aztecs.king.{move,capture,special}.asset`
6. After the first open, **commit the generated `.meta` files and `ProjectSettings/`**. Unity needs the `.meta` files to keep references between assets.

## Trying the clips

Open the scene and press **Play**. The view is from White's seat. Use these controls:

| Key | Quest controller | Does |
|---|---|---|
| `1` | A | `aztecs.king.move`: King e1 → f1 |
| `2` | B | `aztecs.king.capture`: King e1 × e2 |
| `3` | X | `aztecs.king.special`: castling. King e1 → g1, war canoe h1 → f1 |
| `4` | Y | Opponent pawn move. Press it **during** a King clip to test the interrupt rule |
| `Q` | Left grip | Cycle the player setting: Full → Quick → Off |
| `F` | Right grip | Toggle the game-level flag `clipsEnabled` |
| `R` | Right stick click | Reset the position |

The panel behind the board shows the game flag, the player setting, the effective mode, and the **measured length** of the last clip. It should read 5.00 s for Full, 1.50 s for Quick and 0.40 s for Neutral. When you press `4` during a clip, it also shows how long the snap to the final pose took (the limit is 0.2 s).

### On the headset

- **macOS:** Quest Link isn't available on macOS, so in the Editor you see the board in the Game view only. To try it in the headset, connect the Quest by USB with developer mode on, choose **File ▸ Build Profiles ▸ Android ▸ Switch Platform**, then **Build And Run**.
- **Windows:** you can also press Play with Quest Link connected.

Once XR is running, the camera follows your head from the seated position. To recentre, hold the Meta button.

## Tests

Use **Window ▸ General ▸ Test Runner**:

- **EditMode:** the settings rules (game flag vs player setting), beat timings, the base behaviours' paths, and the three records. This includes a check that every animated part exists on the pieces.
- **PlayMode:** plays the real clips. Each clip in each mode must last its expected length, captures and castling must end with the pieces on the right squares, and an opponent move must snap a running clip to its end within 0.2 s. These take about 30 s, because the clips run in real time.

From the command line (adjust the Unity path to your install):

```sh
/Applications/Unity/Hub/Editor/6000.0.*/Unity.app/Contents/MacOS/Unity \
  -batchmode -projectPath Game -runTests -testPlatform EditMode -testResults editmode.xml
/Applications/Unity/Hub/Editor/6000.0.*/Unity.app/Contents/MacOS/Unity \
  -batchmode -projectPath Game -runTests -testPlatform PlayMode -testResults playmode.xml
```

CI runs both suites on every pull request that touches `Game/` (see [.github/workflows/unity-tests.yml](../.github/workflows/unity-tests.yml)). It needs Unity licence secrets in the GitHub repo. Until they are added, the job is skipped with a notice.

## Working with Git

- **Git LFS:** models, textures, audio, video and fonts are stored with Git LFS (see [.gitattributes](../.gitattributes)). Run `brew install git-lfs && git lfs install` once, before you commit your first binary asset.
- **Purchased packs** go in `Assets/ThirdParty/`, which Git ignores. See [Assets/ThirdParty/README.md](Assets/ThirdParty/README.md).
- **Merging scenes and prefabs:** `.gitattributes` sends Unity YAML files to Unity's Smart Merge. Register it once in your global Git config (adjust the editor version):

  ```sh
  git config --global merge.unityyamlmerge.name "Unity SmartMerge"
  git config --global merge.unityyamlmerge.driver \
    "'/Applications/Unity/Hub/Editor/6000.0.23f1/Unity.app/Contents/Tools/UnityYAMLMerge' merge -p %O %B %A %A"
  git config --global merge.unityyamlmerge.recursive binary
  ```

## How the code is laid out

Each folder is its own assembly (`.asmdef`), so the dependencies only point one way:

```
ChessVR.Clips      (Runtime/Clips)    no references: the reusable clip system
ChessVR.Greybox    (Runtime/Greybox)  → Clips, Unity.InputSystem: the test bench
ChessVR.Editor     (Editor)           → Clips, Greybox
ChessVR.Tests.*    (Tests/…)          → Clips, Greybox, test runner
```

The clip system can't reach the greybox. When the real game code arrives (board, chess rules, engine), give it its own assembly that references `ChessVR.Clips` and not `ChessVR.Greybox`, so the test bench never ends up in the shipped game.

```
Assets/ChessVR/
  Runtime/Clips/      The clip system. Nothing in it is civ-specific.
    ClipModeResolver    game flag + player setting → Full / Quick / Neutral
    ClipTiming          beat lengths (1/3/1, Quick 0/1/0.5, Neutral 0.4), interrupt limit
    ClipRecord          one civ × piece × variant (ScriptableObject): base behaviour + beat steps
    BeatStep            PoseStep, GlowStep, SfxStep, VfxStep
    BaseBehaviours/     KingStride, RookSlide, Glide (the Neutral move)
    ClipPlayer          plays requests, handles interrupts, reports measured lengths
    ClipPiece           animates a piece's named parts (Cloak, Staff, Paddles…)
    ClipSounds          sound key → AudioClip (registered → Resources → fallback)
  Runtime/Greybox/    The test bench: board, Aztec pieces, effects, placeholder audio, camera rig, input
    AztecKingRecords    the three clips as data, from the shot sheet
  Editor/             ChessVR ▸ Build Aztec King Greybox, ChessVR ▸ Validate Clip Records
  Tests/              EditMode and PlayMode tests
```

- **Adding a clip:** write its record (like `AztecKingRecords`), and add any new part names to the piece. Only add a base behaviour if the piece type doesn't have one yet.
- **Replacing a placeholder sound:** put the file at `Assets/ChessVR/Resources/ChessVR/Sounds/<key>` (e.g. `conch.wav`) and record its licence in [CREDITS.md](CREDITS.md). No code changes are needed.

## Known limits of the greybox

- The pieces are primitives. The effects are small cubes, not particles or shaders.
- It uses the built-in render pipeline. URP comes with the final art.
- There are no chess rules here. The bench plays fixed test moves (the opponent pawn just shuffles d7 ↔ d6).
- The clip-record inspector shows the steps, but adding new steps there needs a custom editor. For now, records are written in code.
