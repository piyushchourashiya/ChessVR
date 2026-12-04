# Third-party packs (not committed)

Import purchased or downloaded store packs (Fab, Unity Asset Store, Superhive, TurboSquid and so on) into this folder, one subfolder per pack:

```
Assets/ThirdParty/<Store>-<PackName>/
```

Git ignores everything in this folder except this README. The ChessVR repo is public, and most store licences (Fab Standard, the Unity Asset Store EULA) forbid redistributing the files, so the packs must stay out of Git.

For each pack you import:

1. Add a row to [CREDITS.md](../../CREDITS.md): name, path, source URL, author, licence.
2. Keep your own backup of the downloaded pack, or note where to download it again. A fresh clone won't have it.
3. Don't reference these files from assets that *are* committed until the team has a private place to share them, such as a private Git LFS repo, a Unity Asset Manager project or a shared drive. Otherwise a fresh clone opens with missing references.

Assets that ChessVR made itself, and free assets whose licence allows redistribution (for example CC0 or CC BY with attribution in CREDITS.md), go under `Assets/ChessVR/` instead, and are committed through Git LFS.
