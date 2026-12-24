# ChessVR

Chess in VR for Meta Quest, where each player picks a historical civilisation. Every move plays a short, real-time 3D clip in that civilisation's style, and Stockfish runs on the headset as the AI opponent. The pilot covers 4 civs: Britons, Mongols, Aztecs and Japanese.

**Status:** design docs and asset research are done for the pilot civs, and a Unity greybox runs the Aztec King's three clips with their real timing and interrupt rules. What comes next, phase by phase, is in the [development plan](docs/development-plan.md).

## Repo map

| Path | What it is | Docs |
|---|---|---|
| [Game/](Game/) | The Unity 6 project (OpenXR, Quest). The clip system and the greybox test bench | [Game/README.md](Game/README.md) |
| [docs/](docs/) | Design docs (clip framework, pilot shot sheets, Stockfish integration), the generated asset picks, reference and research notes | [docs/README.md](docs/README.md) |
| [data/](data/) | Structured data, validated by JSON Schema. Today: the asset research | [data/README.md](data/README.md) |
| [tools/asset-research/](tools/asset-research/) | Python tool that validates `data/asset-research` and renders `docs/asset-picks` from it | [tools/asset-research/README.md](tools/asset-research/README.md) |
| [tools/procedural-art/](tools/procedural-art/) | Python scripts that build in-house art (pieces and props) as GLB, with their textures | [tools/procedural-art/README.md](tools/procedural-art/README.md) |
| [.github/](.github/) | CI: asset data checks, docs link check, Unity tests | |

## Quick start

**Unity project:** install Unity 6 LTS (6000.0.x) with Android Build Support, add the `Game/` folder in Unity Hub, then follow [Game/README.md](Game/README.md#first-time-setup).

**Asset data and docs:** with Python 3.12 or later:

```sh
python3 -m venv .venv
.venv/bin/pip install -e "tools/asset-research[dev]"
.venv/bin/python -m asset_research validate   # check the data
.venv/bin/python -m asset_research build      # regenerate docs/asset-picks
```

## Working in this repo

- **Data is the source of truth for asset picks.** Edit `data/asset-research/*.json`, run `build`, and commit the data and the regenerated docs together. Never edit `docs/asset-picks/` by hand. CI fails if it doesn't match the data.
- **Binary assets go through Git LFS.** Run `brew install git-lfs && git lfs install` once, before you commit models, textures or audio. The patterns are in [.gitattributes](.gitattributes).
- **Purchased store packs are never committed.** This repo is public, and store licences forbid redistribution. Put packs in `Game/Assets/ThirdParty/` (ignored by Git) and record each one in [Game/CREDITS.md](Game/CREDITS.md).
- **Unity Smart Merge** handles scenes and prefabs. The one-time setup is in [Game/README.md](Game/README.md#working-with-git).
- **CI** runs only the checks whose paths changed: [asset data](.github/workflows/python.yml), [docs links](.github/workflows/docs-links.yml), [Unity tests](.github/workflows/unity-tests.yml). The Unity job needs the `UNITY_LICENSE`, `UNITY_EMAIL` and `UNITY_PASSWORD` repo secrets, and is skipped until they're added.

## Licences

Third-party assets and components, and their terms, are listed in [Game/CREDITS.md](Game/CREDITS.md). Stockfish is GPLv3; see [docs/engine/stockfish-integration.md §10](docs/engine/stockfish-integration.md#10-licensing-gplv3).
