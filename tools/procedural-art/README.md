# procedural-art

Scripts that build ChessVR's in-house art from code: pieces and props that no store sells, or that the store picks get wrong (see [docs/research/asset-fit-review.md](../../docs/research/asset-fit-review.md)). Each script is the source of its asset, so the asset can be rebuilt, reviewed in a diff and changed by editing numbers.

Standard-library Python 3.12+ only. Nothing to install.

| Script | Builds | Status |
|---|---|---|
| [acalli.py](acalli.py) | `aztecs.rook.acalli`: the Aztec Rook, a dugout war canoe with a shield wall, crew, paddles and a banner. One GLB per side | Sample, awaiting review |
| [procart.py](procart.py) | Shared library: meshes (lathe, tube, loft, auto-smooth normals, tangents), texture atlases (noise, PNG), GLB writing and reading | |

## Build

```sh
python3 tools/procedural-art/acalli.py            # about 15 s; writes tools/procedural-art/out/
python3 tools/procedural-art/acalli.py --size 512 # smaller atlas, for a quick look
```

`out/` is ignored by Git: rebuild it from the script. Each build writes:

- `aztecs.rook.acalli.white.glb` and `.black.glb`: the model, with one material and a 1024 px atlas (base colour, roughness/metal, normal).
- `aztecs.rook.acalli.atlas.white.png`: the colour atlas, for a quick look.
- `aztecs.rook.acalli.report.json`: triangles per part and the bounds.

Every build checks itself and exits with an error if a check fails: the part names and pivots, the 8 cm square, the board plane, and the Rook's 25k-triangle budget. For a full format check, drop a GLB onto the [Khronos glTF Validator](https://github.khronos.org/glTF-Validator/) page. The acalli passes it with no errors or warnings (checked 4 Dec 2026).

## Conventions

These match the Unity greybox ([AztecPieces.cs](../../Game/Assets/ChessVR/Runtime/Greybox/AztecPieces.cs)), so a built piece can replace a greybox one:

- Units are metres and +Y is up. A piece faces +Z (towards the opponent when playing White). Its pivot is the centre of its base, on the square's top.
- The parts that clips animate are child nodes, named and pivoted as in the greybox (`Hull`, `Crew`, `Shields`, `Paddles`…). `ClipPiece` finds them by name.
- One material and one atlas per piece, so a piece is a few draw calls and every copy on the board shares it.
- Colours come from the civ kit (`data/asset-research/civs.json`). White and Black differ as the kit says.

## Adding an asset

1. Copy the shape of `acalli.py`: a spec block (pivots, budget), geometry builders, atlas painters, `build()` and `check()`.
2. Reuse `procart` for geometry and textures. Add to it only what a second asset will also need.
3. Draw only original designs. Follow the civ kit's "things to avoid" list and the [IP rules](../../docs/piece-clips/README.md#7-ip-and-history-rules).

## Into Unity

Unity needs the [glTFast](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@latest) package to import GLB. That step waits until the sample is approved. Then: add the package, copy the GLB to `Game/Assets/ChessVR/Art/Aztecs/`, and point the greybox's canoe at it.
