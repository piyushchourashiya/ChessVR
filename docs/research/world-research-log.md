# World & game assets research log (27 Nov 2026)

## Shared: XR / SDKs
- Meta XR Interaction SDK (v209, Nov 9 2026): needs Unity 6000.0.66f2+ (project is 6000.0.23f1). Essentials has a Unity XR path (XR Hands + OpenXR) with reduced features. https://developers.meta.com/horizon/documentation/unity/unity-isdk-getting-started-unityxr/
- XRI 3 + XR Hands: works with Unity OpenXR 1.11+ (project has 1.13.0); Hands Interaction Demo sample; HandVisualizer has a Quest-specific mesh in newer XR Hands. https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-hands-interaction-demo.html
  -> PICK hands/grab: XRI 3 + XR Hands (free, Unity). Alt: Meta ISDK (needs editor upgrade).
- Meta XR Audio SDK: free; HRTF + 1st-order ambisonics (AmbiX) + room acoustics; v85 (Feb 2026) is FINAL, feature freeze. https://developers.meta.com/horizon/documentation/unity/meta-xr-audio-sdk-unity/
- Steam Audio: Apache-2.0 open source (core + plugins since 4.5.2); HRTF, ambisonics, Android ARM64 supported. https://valvesoftware.github.io/steam-audio
  -> compare; Steam Audio is maintained & open; Meta's is frozen.
- Meta Haptics SDK for Unity: Asset Store https://assetstore.unity.com/packages/tools/integration/meta-xr-haptics-sdk-272446 ; open-source core https://github.com/facebook/meta-haptics-sdk ; Haptics Studio macOS + Windows; 34 premade clips. OpenXR compatibility NOT stated -> check repo README.
- Meta Horizon OS UI Set v1.0 (Feb 2025): ships in ISDK Essentials (needs ISDK -> Unity 6000.0.66f2+); licence not stated on page; Figma file https://www.figma.com/community/file/1509641173090552632/meta-horizon-os-ui-set -> use as sizing reference, not the pick.
- Passthrough/table: Unity OpenXR: Meta planes; AR Foundation classification Table -> TABLE; needs Space Setup. https://docs.unity3d.com/Packages/com.unity.xr.meta-openxr@2.4/manual/features/planes.html

## Store art (Meta asset guidelines, updated 2026-05-11) https://developers.meta.com/horizon/resources/asset-guidelines/
- Hero 3000x900 (10:3); Cover Landscape 2560x1440; Cover Square 1440x1440; Cover Portrait 1008x1440; Mini Landscape 1080x360; Logo transparent (optional) up to 9000x1440 32-bit; Icon 512x512 squared corners solid; Spatialized icon 180x180 (transparent fg + bg); 5 screenshots 2560x1440 gameplay POV, no text; Trailer MP4/H.264/AAC 1080p-2K, 30 s - 2 min; Trailer cover 2560x1440; optional 360 preview (cubestrip 12288x2048 or equirect 7680x3840, <=2.3 MB).
- Rules: exact title in safe area; no taglines/badges/pricing; PSD templates https://metaque.st/storetemplates

## Fonts
- Texturina (OFL-1.1, textura-style blackletter) -> Britons display. https://fontsource.org/fonts/texturina/about ; alt Pirata One (OFL).
- Noto Sans Mongolian (OFL, v3.001, vert + rlig features) https://github.com/notofonts/mongolian/releases ; TMP has no complex shaping / vertical layout -> ship Mongolian-script titles as pre-rendered art.
- Yuji Syuku (OFL, Kinuta Font Factory, calligraphy of Yuji Kataoka) -> Japanese display. https://fontsource.org/fonts/yuji-syuku/about
- Aztecs: no alphabetic script pre-contact -> use the UI font + original codex-style ornament (no pseudo-"Aztec" fonts).

## Haptics
- Meta Haptics SDK for Unity v209 (Nov 9 2026): needs Unity OpenXR Plugin WITH Meta XR Feature Group (Meta Core SDK) or Oculus XR plugin. https://developers.meta.com/horizon/documentation/unity/unity-haptics-sdk-get-started/
  -> start with XRI HapticImpulsePlayer (OpenXR standard), Meta SDK = richer option.

## Board sounds
- Ultimate Chess SFX (A Sound Effect, $36): setup/play/flip; foley suite. https://asoundeffect.com/sound-library/Ultimate-Chess-Sfx
- Wooden Chess Sounds (Unity): https://assetstore.unity.com/packages/audio/sound-fx/foley/wooden-chess-sounds-133432

## Environments
### Japanese (all Fab, JSON-LD INR ex-GST; x1.18 for displayed)
- Japanese War Camp (Edo Factory) INR 554.41 ex: jinmaku w/ cloth physics, nobori, tate shields, yari/yumi/naginata, kagaribi braziers, yoroi bitsu, table, stool, stands. UE only. 5.0 (1). https://www.fab.com/listings/f391463e-f569-4d09-93cc-6ee6d18d16e8  PREVIEW SEEN: red maku + nobori w/ CHRYSANTHEMUM-like mon -> must retexture w/ invented mon (kit avoids imperial chrysanthemum).
- Feudal Japanese Castle Environment (Leartes) INR 2495.84 ex (already Rook pick): 197 meshes; UE only. PREVIEW SEEN: tiered keep, ishigaki, tiled roofs, pines, misty mountains, stone path w/ lanterns -> good far/mid backdrop.
- Feudal Japanese Village Env (Leartes) INR 4159.92: 409 meshes; Edo tags, cherry -> less fit.
- Feudal Japan Megapack (Meshingun) INR 9244.43; UE+Unity; 400+ assets; 4.6 (33); temples, torii, cherry -> runner-up for Unity-native.
- Samurai Town (LowPolyBoy) INR 5546: low-poly, FBX -> style mismatch.
- Modular Japanese Village - Edo style (Nimikko) -> Edo, reject.
- Feudal Japan Warroom (Leartes) INR 2218: Edo tags; interior.
- Dojo Interior (Woppy) 42 props, 418k tris scene; FBX; Sengoku/early Edo; interior.
### Britons
- UK Hedgerow 3D Collection (HKhalife) JSON-LD INR 1848.05 (card "from 2,180.69"): beech hedge, cotoneaster(!), ivy; 5k-130k tris/bush; FBX/glTF. https://www.fab.com/listings/ce117f9e-da4d-4172-ae34-750fca2f564b
- 3 English Oak (Yagiz) FREE https://www.fab.com/listings/8a517c31-6e78-4a42-b84d-3dc65026660f
- Modular Medieval Worlds (FreshCan) INR 3697.49 ex: 16 km2 rolling hills, fields, river, monastery/castles; UE 5.3+ only; Central European. https://www.fab.com/listings/497c793c-7262-4a8a-9bb5-78a423217982
- Lowpoly Environment Nature (Polytope) INR 2773: oaks etc; stylized.
- Low Poly Medieval Locations (Yury Vladyka) INR 1848: Unity; stylized.
- PolyGo Medieval Village INR 3235: Unity; buildings.
### Aztecs
- Thomas Kole "A Portrait of Tenochtitlan" adapted .blend: free, CC BY 4.0 (credit Thomas Kole), lightweight version; no AI training use. https://tenochtitlan.thomaskole.nl/ ; https://www.blendernation.com/2025/11/11/free-download-a-portrait-of-tenochtitlan/  -> verify on site.
- Mayan-Aztec Model Collection (Superhive) reconstructed Templo Mayor, royalty-free. https://superhivemarket.com/products/mayan-aztec-model-collection
- CyArk Templo Mayor LiDAR: CC BY-NC-SA -> reject (NC).
### Mongols
- FreshCan Steppe Environment (UE; Anatolian steppe plants, lake, reeds, poplars) https://forums.unrealengine.com/t/2451302
- Tenochtitlan .blend CONFIRMED (download page https://retratodetenochtitlan.mx/files/tenochtitlan_blender.html): "All files included (the models, the textures, and their composition) are released under Creative Commons - Attribution - 4.0." + "may not be used as input for Artificial Intelligence." Contains the viewer's 3D tiles, meshes, textures, landscape, lighting; Blender 4.3+; "limited fidelity, not meant to be viewed up-close" -> ideal for far cubemap render. Download behind an anti-scrape puzzle (user downloads). Advisors incl. Michael E. Smith, Barbara E. Mundy, Ian Mursell (Mexicolore), Gerardo Gutierrez, Jose Luis de Rojas. Contact tenochtitlan@thomaskole.nl to confirm game use.
- Wetland plants on Fab: Common reeds (Phragmites) mid-poly set; Cattails set (8, mid poly, UE auto LODs); Reeds shrubs low poly (9, wind); Wetland & River Props (19, FBX). IDs: b069fc45..., d9740d4e..., 8d022d02..., 5bdadaa3..., e0ed5a33... (map titles later)

## Batch 3 (27 Nov) — Fab JSON-LD prices are ex-GST; displayed = x1.18
- Medieval Table and Bench (Karokami) 1385.81 ex -> 1635.26: trestle table, bench, stool; FBX/OBJ/Blender; 2K/4K PBR; "15th-century" carpentry. https://www.fab.com/listings/0c7ab790-48de-4799-9ebd-f0dfa61ece1d
- Trestle table (Francesco Milanese) 461.32 -> 544.36: 17,712 tris; FBX/OBJ/GLB; 2K PBR. https://www.fab.com/listings/96a71dfc-a032-4c8f-816f-2b4d3b15dc0b
- Cattails set mid poly (oleksiy_foliage) 923.56 -> 1089.80: 8 cattails; FBX; 2K; UE auto LODs. https://www.fab.com/listings/8d022d02-bfb1-47dd-aff1-aa85fd987338
- Common reeds Phragmites set (oleksiy_foliage) same price. https://www.fab.com/listings/5bdadaa3-bd04-4fce-af2a-ee5aeb9b60bb
- Modular Wetland Plants Set 01 (Romain Albenque) 831.11 -> 980.71: 3,485 polys total, 3-4 LODs in FBX; rating 1.0 (1). https://www.fab.com/listings/e0ed5a33-d787-47a0-99ec-9f0462436e4b
- Maize - Zea mays (3DTree) 711.2 -> 839.22 (-30%): fbx/gltf; counts n/a. https://www.fab.com/listings/10bb95d6-63a7-42e7-a8ed-c40014b3bd16
- FreshCan Steppe Environment 4x4km 3235.25 -> 3817.60 (-50%): UE only; Anatolian steppe plant atlases (photometric stereo); lake, swamp, reeds, poplars, willows, hills, background mountains; "Allows AI usage: No". https://www.fab.com/listings/9cdecdcd-0304-4f49-a3f8-4039aa3b8580
- Rocky Steppe (Megascans) FREE surface scan 1x1 m, 8K/m. https://www.fab.com/listings/8fedab16-e572-4dd7-8e54-df447a50fc1c
- OCTAGON yurt pack contents: 4 yurts, lamps, 4 ground rugs, 3 wall rugs, 4 ceiling rugs, seats, chests, cupboards, counters, Lele cart, 4 balbal statues, Turkish coffee cups/pot (anachronistic -> omit). No low table, no standards named.
- REJECT Steppe Nomad Camp (TOPRAKLIK) 276.42: "Generated with AI: Yes"; kilim, turned-leg sofra, balbal = Turkic/Anatolian. https://www.fab.com/listings/625d0854-7929-434a-84ed-9e6dfdee4ce5
- 3 English Oak (Yagiz) FREE: ~8-10k tris per tree; OBJ/glTF/GLB/USDZ; DDS textures; licence not shown. https://www.fab.com/listings/8a517c31-6e78-4a42-b84d-3dc65026660f
- Japanese Black Pine Tree Pack (HKhalife) Superhive $7.99 Royalty Free; 82,181 polys; niwaki silhouettes; RenderHub $9 copy has "Image Made Using AI" badge on preview. https://superhivemarket.com/products/japanese-black-pine-tree-pack
- Wooden Chess Sounds (no9 Game Sounds) $7, Unity EULA, 2022: placing, sliding, scattering, rolling, box. https://assetstore.unity.com/packages/audio/sound-fx/foley/wooden-chess-sounds-133432
- UI SFX Vol 1 Medieval RPG GUI (Cyberwave Orchestra) $25, 2023. https://assetstore.unity.com/packages/audio/sound-fx/user-interface-sfx-vol-1-medieval-rpg-gui-sounds-258163
- REJECT Japanese-Style Music Collection (SOUND AIRYLUVS) $49.99: electronica/piano keywords. https://assetstore.unity.com/packages/audio/music/world/japanese-style-music-collection-155603
- Linework (Alexander Ameye) $22.50 (-50%), URP only, v2.0.0 Nov 3 2026; VR not stated. https://assetstore.unity.com/packages/vfx/shaders/linework-294140
- Stylized Water 3 (Staggart) $25 (was $50); needs Render Graph; VR/Quest not confirmed. https://assetstore.unity.com/packages/vfx/shaders/stylized-water-3-287769
- Huehuetl loops (Image Sounds) $10.95 sale (was $22.22), 744 loops 24/44.1, royalty-free. https://www.loopcloud.com/genres/146-South-American/products/20722-Huehuetl
- GameSoundCon 2025 survey (May 1-Jun 15 2025; post Aug 25 2025): indie per-minute avg $618, median $407, most common $400. https://www.gamesoundcon.com/post/gamesoundcon-game-audio-industry-survey-2025
- Change ringing: late 16th / early 17th c. (CCCBR) https://cccbr.org.uk/the-history-of-ringing/
- Ahuejote at chinampa edges/corners: https://en.wikipedia.org/wiki/Chinampa ; https://www.worldhistory.org/Chinampas/
- Copernicus DEM GLO-30: free licence incl. commercial; must include source notice + disclaimer when distributing. https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- Poly Haven: all CC0 https://polyhaven.com/license ; chess_set (Riley Queen) 76,920 tris, 8K. Skies chosen: kloofendal_48d_partly_cloudy_puresky (Britons), qwantani_noon_puresky (Mongols), pizzo_pernice_puresky (Aztecs), kloofendal_misty_morning_puresky (Japanese).
- ambientCG birch: Wood090A/B, Wood091A/B; felt: Fabric034; marble: Marble012...
- Freesound + A Sound Effect: blocked/JS for fetcher -> mark candidates unverified.
