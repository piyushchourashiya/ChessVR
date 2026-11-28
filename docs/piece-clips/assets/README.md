# Asset picks for the pilot civs

The most advanced, historically accurate assets found for every piece of the 4 pilot civs (24 pieces), covering models, animations, sound effects and VFX. Researched 26 Nov 2026.

Everything else the game needs (surroundings, board sets, ambience, music, UI, XR tech and store art) is in [docs/game-assets/](../../game-assets/README.md).

| File | What it is |
|---|---|
| `README.md` (this file) | How picks were judged, the Quest budget, licences, shared picks, cost, gaps, flags, rejects |
| [britons.md](britons.md) | Britons: 6 pieces |
| [mongols.md](mongols.md) | Mongols: 6 pieces |
| [aztecs.md](aztecs.md) | Aztecs: 6 pieces |
| [japanese.md](japanese.md) | Japanese: 6 pieces |

## 1. At a glance

| Civ | King | Queen | Rook | Bishop | Knight | Pawn |
|---|---|---|---|---|---|---|
| [Britons](britons.md) | Ready to buy | Ready to buy | Kitbash | Ready to buy | Ready to buy | Ready to buy |
| [Mongols](mongols.md) | Kitbash | Ready to buy | Kitbash | Gap | Ready to buy | Ready to buy |
| [Aztecs](aztecs.md) | Kitbash | Gap | Kitbash | Ready to buy | Gap | Gap |
| [Japanese](japanese.md) | Ready to buy | Ready to buy | Ready to buy | Kitbash | Ready to buy | Ready to buy |

Models: **14 ready to buy**, **6 kitbash** (bought parts plus small custom pieces), **4 gap** (nothing accurate exists; commission). Every piece has animation, SFX and VFX picks, plus a short list of custom moves and effects.

- **Strongest civ: Britons.** One pack, The Tales Factory's *Medieval Civilians & Soldiers*, covers the King, Queen, Knight's rider and Pawn. It ships Unity-ready with a Humanoid rig and 6 LODs.
- **Weakest civ: Aztecs.** No accurate rigged jaguar or eagle warrior, commoner in cotton armour, or *acalli* exists. Two good buys anchor the rest: CharacterCarl's *Aztec Priest*, and an accurate *Aztec Weapon Pack* with step-fret *chimalli* and *macuahuitl*.

## 2. How picks were judged

Licence is pass/fail. Candidates that passed were ranked on accuracy, then quality, then Quest effort, then price.

1. **Accurate.** Fits the civ kit's period and the piece's concept, and avoids everything on the kit's "things to avoid" list. ✓ means the listing was read and its preview image checked by eye. ◐ means only the listing was read. ○ means the store blocks automated reading, so the facts come from search results.
2. **Advanced.** PBR textures, clean topology, a humanoid rig that Unity's Humanoid or Mixamo can retarget, and LODs where offered. A dense source is fine when its detail can be baked into normal maps.
3. **Quest fit.** See §3.
4. **Licence and IP.** The licence must allow a commercial Quest game built in Unity. Excluded: CC-BY-NC, editorial, personal-use-only and UE-Only licences, game rips, fan art of other IP, and AI-generated marketplace models (quality and provenance). The [IP rules](../README.md#7-ip-and-history-rules) also apply: no real clan *mon*, no Rising Sun flag, no Tudor roses.

## 3. Quest budget

Meta's Quest 3 guidance is about 1.5M triangles and 200 draw calls per frame ([Meta: Unity performance](https://developers.meta.com/horizon/documentation/unity/unity-perf/)). The pieces should use well under a third of that:

| Piece | Triangles (after reduction) | Copies per board | Subtotal |
|---|---|---|---|
| Pawn | ≤ 8k | 16 | 128k |
| King, Queen, Bishop | ≤ 15k | 8 | 120k |
| Knight (rider + horse), Rook | ≤ 25k | 8 | 200k |
| **All 32 pieces** | | | **≈ 450k** |

- Use one 2K PBR texture set per piece type, shared by every copy, and instance the copies.
- Most picks are denser than this. Each piece's "Before use" list says how much reduction it needs.
- Effects follow the [VR rules](../README.md#6-vr-rules): at most 2 particle systems and 1 dynamic light per clip.
- Use the built-in Particle System, not VFX Graph, which has limited mobile support.

## 4. Licences and formats

- **Fab Standard licence** (Personal and Professional tiers have the same rights). Fab's summary says you may "use the assets with any compatible tools (usage is not limited to Unreal Engine)" and ship them inside your game, but not resell them on their own ([fab.com/cla](https://www.fab.com/cla)).
- **Legacy "UE Marketplace License"** (moved from the old Unreal Marketplace). It can be used in other engines unless the listing is marked **UE-Only**. Check each listing before buying.
- **Unreal-only formats.** Many Fab picks ship only as Unreal projects. Export them once through the free Unreal Editor (FBX for meshes and clips), then import into Unity.
- **Fab prices** are what Fab showed for this account on 26 Nov 2026, in ₹ including 18% GST, often at sale prices. Other stores are in US$.
- **Unity Asset Store:** standard EULA. **Superhive:** royalty-free, no resale of parts. **Mixamo:** free for commercial games. **MoCap Online:** royalty-free commercial.
- **Instrument sample libraries** are licensed mainly for music. Before using single hits as game sounds, confirm the EULA allows it.

## 5. Shared picks across civs

| Need | Pick | Covers |
|---|---|---|
| Small horse (pony build) | [The Viking Horse: Icelandic Horse with Rider Animations](https://www.fab.com/listings/65a2e113-9f11-4c89-bdca-088b78c9176d) (Fab · ₹5,334 (sale −30%)): Icelandic build with 49 rider clips | Mongol King, Queen, Knight, Pawn's pony; Japanese Knight |
| Warhorse | [Knight Horse](https://www.fab.com/listings/26b59d43-f287-47cd-af0d-61f31f4bb3e9) (Fab · ₹4,953 (sale −29%)): use the cloth caparison, not the plate barding | Britons Knight |
| Mounted archery | [Adam Horseman Archer](https://assetstore.unity.com/packages/3d/characters/humanoids/humans/adam-horseman-archer-64015) (Unity Asset Store · $60): retarget its rider clips | Mongol Queen, Japanese Knight |
| Optional riding framework | [Horse AnimSet Pro (Riding System)](https://assetstore.unity.com/packages/3d/characters/animals/horse-animset-pro-riding-system-79902) (Unity Asset Store · $37.49 (sale, list $74.99)): 132 rider clips, mounted bow and melee | Not needed for scripted clips |
| Base motion | [Basic Motions](https://assetstore.unity.com/packages/3d/animations/basic-motions-157744), [Mixamo](https://www.mixamo.com) (free) | Walks, marches, kneels, bows |
| Weapons | [Human Archer Animations](https://assetstore.unity.com/packages/3d/animations/human-archer-animations-182939), [Spear MocapAnimPack](https://assetstore.unity.com/packages/3d/animations/spear-mocapanimpack-234022), [302 Feudal: Katana](https://forums.unrealengine.com/t/rapa-motion-302-feudal-katana-95-mocap-animations/2851470) | Bows, polearms (bill, yari, naginata), katana |
| Leaps | [Parkour / free-running animation pack](https://assetstore.unity.com/packages/slug/168090) | Aztec eagle and jaguar warriors |
| Custom moves | [Move One (single-iPhone mocap)](https://docs.move.ai/knowledge/move-one-pricing) | Moves no library has (fan, censer, lasso, drum, tug, *iai* draw) |
| Base SFX | [GDC 2026 Game Audio Bundle](https://sonniss.com/gameaudiogdc) (free), [Medieval Weapons (Designed / Construction Kit)](https://sound-ideas.com/Product/180/Medieval-Weapons-Sound-Effects-Library-Bundle), [HORSES](https://www.boomlibrary.com) | Foley, weapons, armour, hooves |
| Defeat fades | [Unity 6: URP Dissolve Shader Package](https://dirtycookstudio.itch.io/unity-dissolve-shader) | Fade into feathers, ink, smoke or gold dust (all civs) |
| Smoke, dust, fire | [Free Stylized Smoke Effects Pack](https://assetstore.unity.com/packages/vfx/particles/fire-explosions/free-stylized-smoke-effects-pack-226406), [Particle Pack](https://assetstore.unity.com/packages/p/particle-pack-127325), [Free Fire VFX (URP)](https://vefects.itch.io/free-fire-vfx-unity-urp) | All civs |

## 6. Cost of the top picks

Top picks only (runner-ups excluded), each item counted once:

- **Fab subtotal: ₹42,368** (incl. GST, sale prices)
- **Other stores: $342.81**
- **Combined: about ₹74,935** at ₹95/US$ (approximate; check the rate when buying)
- **Not included:** prices still to confirm for [Basic Motions](https://assetstore.unity.com/packages/3d/animations/basic-motions-157744), [ERA II Medieval Legends](https://www.bestservice.com), [Medieval Weapons (Designed / Construction Kit)](https://sound-ideas.com/Product/180/Medieval-Weapons-Sound-Effects-Library-Bundle), [HORSES](https://www.boomlibrary.com), [Nagual](https://www.soundonsound.com/reviews/mntra-nagual), [Japanese Taiko Percussion](https://ableton.com/en/packs/japanese-taiko-percussion), [302 Feudal: Katana](https://forums.unrealengine.com/t/rapa-motion-302-feudal-katana-95-mocap-animations/2851470), and the commissions in §7.

| Item | Where | Price | Used by |
|---|---|---|---|
| [Medieval Civilians & Soldiers](https://www.fab.com/listings/3fb90c8c-5383-476a-8a7c-fddd2b3f7ed0) | Fab | ₹5,879 (sale −70%) | britons.king, britons.queen, britons.knight, britons.pawn |
| [Basic Motions](https://assetstore.unity.com/packages/3d/animations/basic-motions-157744) | Unity Asset Store | Price: check listing | britons.king, britons.pawn, mongols.pawn, aztecs.king, aztecs.pawn, japanese.king, japanese.queen, japanese.pawn |
| [Mixamo](https://www.mixamo.com) | mixamo.com | Free | britons.king, britons.bishop, britons.pawn, mongols.bishop, aztecs.king, aztecs.queen, aztecs.bishop, aztecs.pawn, japanese.bishop, japanese.pawn |
| [ERA II Medieval Legends](https://www.bestservice.com) | Best Service | Price: check listing | britons.king |
| [Medieval Weapons (Designed / Construction Kit)](https://sound-ideas.com/Product/180/Medieval-Weapons-Sound-Effects-Library-Bundle) | BOOM Library | Price: check listing | britons.king, britons.queen, britons.rook, britons.knight, britons.pawn, mongols.queen, japanese.queen, japanese.knight |
| [GDC 2026 Game Audio Bundle](https://sonniss.com/gameaudiogdc) | sonniss.com | Free | britons.king, britons.rook, britons.bishop, britons.pawn, mongols.rook, mongols.pawn, aztecs.queen, aztecs.rook, aztecs.knight, aztecs.pawn, japanese.king, japanese.queen, japanese.rook, japanese.bishop, japanese.pawn |
| [Particle Pack](https://assetstore.unity.com/packages/p/particle-pack-127325) | Unity | Free | britons.king, britons.rook, britons.knight, britons.pawn, mongols.queen, mongols.rook, mongols.knight, mongols.pawn, aztecs.pawn, japanese.rook, japanese.pawn |
| [Human Archer Animations](https://assetstore.unity.com/packages/3d/animations/human-archer-animations-182939) | Unity Asset Store | $24 | britons.queen |
| [Crusader Castle](https://www.fab.com/listings/88630a68-8409-4c36-a0af-28defc0c5866) | Fab | ₹1,470 (sale −70%) | britons.rook |
| [Free Fire VFX (URP)](https://vefects.itch.io/free-fire-vfx-unity-urp) | itch.io | Name your price | britons.rook |
| [Free Stylized Smoke Effects Pack](https://assetstore.unity.com/packages/vfx/particles/fire-explosions/free-stylized-smoke-effects-pack-226406) | Unity Asset Store | Free | britons.rook, mongols.rook, mongols.bishop, aztecs.bishop, japanese.rook, japanese.bishop |
| [Medieval Monk](https://www.fab.com/listings/423b2771-8c18-4134-b4b8-c9206f30e0ad) | Fab | ₹1,143 (sale −70%) | britons.bishop |
| [Knight Horse](https://www.fab.com/listings/26b59d43-f287-47cd-af0d-61f31f4bb3e9) | Fab | ₹4,953 (sale −29%) | britons.knight |
| [HORSES](https://www.boomlibrary.com) | BOOM Library | Price: check listing | britons.knight, mongols.king, mongols.queen, mongols.knight, mongols.pawn, japanese.knight |
| [Spear MocapAnimPack](https://assetstore.unity.com/packages/3d/animations/spear-mocapanimpack-234022) | Unity Asset Store | $49.99 | britons.pawn, japanese.bishop, japanese.pawn |
| [Mongol (set)](https://www.fab.com/listings/f76c0a48-a882-4f47-b201-80660fbbc79a) | Fab | ₹5,987 (from) | mongols.king, mongols.bishop, mongols.knight |
| [The Viking Horse: Icelandic Horse with Rider Animations](https://www.fab.com/listings/65a2e113-9f11-4c89-bdca-088b78c9176d) | Fab | ₹5,334 (sale −30%) | mongols.king, mongols.queen, mongols.knight, mongols.pawn, japanese.knight |
| [Medieval Turco Mongol Yurt Pack](https://www.fab.com/listings/b643139b-e89e-4ddf-8470-2486cc353843) | Fab | ₹3,810 (sale −50%) | mongols.king, mongols.rook |
| [Mongolian Voices – Ancient Phrases](https://www.pluginboutique.com/products/11050-Mongolian-Voices-Ancient-Phrases) | Plugin Boutique | $99.99 | mongols.king, mongols.bishop |
| [Mongol Warrior](https://www.fab.com/listings/4581f55b-3fb6-4ec9-a296-a5a8f32e7504) | Fab | ₹3,265 | mongols.queen |
| [Adam Horseman Archer](https://assetstore.unity.com/packages/3d/characters/humanoids/humans/adam-horseman-archer-64015) | Unity Asset Store | $60 | mongols.queen, japanese.knight |
| [Bullock Ox Cattle](https://www.fab.com/listings/cd6c1177-c473-47a0-80d6-f46a9793e89a) | Fab | ₹1,959 (sale −50%) | mongols.rook |
| [Mongol](https://assetstore.unity.com/packages/3d/characters/mongol-151005) | Unity Asset Store | $9.99 | mongols.pawn |
| [Aztec Priest](https://www.fab.com/listings/501675c6-ba96-4887-bac7-d41f96069375) | Fab | ₹2,721 (sale −50%) | aztecs.king, aztecs.bishop |
| [Nagual](https://www.soundonsound.com/reviews/mntra-nagual) | MNTRA | Price: check listing | aztecs.king, aztecs.rook, aztecs.bishop |
| [Teponaztli](https://www.loopmasters.com/genres/146-South-American/products/20823-Teponaztli) | Loopmasters | $19.95 | aztecs.king, aztecs.bishop |
| [Aztec Weapon Pack](https://www.fab.com/listings/6462fa8a-50c6-4e6f-a48a-602822f7d5d0) | Fab | ₹294 (sale −70%) | aztecs.queen, aztecs.rook, aztecs.knight, aztecs.pawn |
| [Parkour / free-running animation pack](https://assetstore.unity.com/packages/slug/168090) | Unity Asset Store | $14.99 | aztecs.queen, aztecs.knight |
| [Medieval Japanese Samurai Rigged](https://superhivemarket.com/products/medieval-japanese-samurai-rigged) | Superhive | $60 | japanese.king |
| [Japanese Taiko Percussion](https://ableton.com/en/packs/japanese-taiko-percussion) | Ableton Packs | Price: check listing | japanese.king, japanese.rook |
| [Unity Game VFX – Ink Sword Slash (URP)](https://wangray0110.itch.io/unity-game-vfx-ink-sword-slashurp) | itch.io | $3.90 (pay $3.90 or more) | japanese.king, japanese.queen |
| [Samurai Warriors](https://www.fab.com/listings/8fda17b7-cdbb-4bb0-adc4-0731061a099b) | Fab | ₹2,613 (sale −70%) | japanese.queen, japanese.bishop, japanese.knight, japanese.pawn |
| [302 Feudal: Katana](https://forums.unrealengine.com/t/rapa-motion-302-feudal-katana-95-mocap-animations/2851470) | Fab | Price: see Fab (linked from thread) | japanese.queen |
| [Feudal Japanese Castle Environment](https://www.fab.com/listings/041f2237-8123-4643-8c02-c5a6f3159da7) | Fab | ₹2,939 (sale −70%) | japanese.rook |
| [Yari Ashigaru (Japanese Spear Foot Soldiers) Set](https://www.fab.com/listings/17418fd3-a792-4030-9a97-c8847178a560) | Fab | Free | japanese.pawn |

## 7. Gaps and how to fill them

| Gap | Route |
|---|---|
| Aztec jaguar warrior, eagle warrior and commoner in *ichcahuipilli* | One commission: a single Mexica body and rig with three costumes (jaguar suit, eagle suit with *cuauhtli* helmet, quilted cotton armour). References: Codex Mendoza, Florentine Codex. Props from the Aztec Weapon Pack. |
| Aztec *acalli* war canoe | Model a flat-bottomed dugout in-house (~2k tris). Shields from the Weapon Pack; reuse the Pawn as paddlers. |
| Aztec tlatoani regalia | Custom pointed turquoise diadem, feathered cloak and staff on the Aztec Priest base. |
| Mongol shaman | Commission a plain, dignified costume (deel, felt cap, frame drum) on the Mongol base. |
| Japanese *sōhei* | Commission robes and the *kesa-zukin* cowl on the samurai base; add *naginata* and *geta*. |
| Small custom props | Crown, banner staff, illuminated book, bill, lance, *tug* finial, hooked lance, *urga*, *tlemaitl* censer, *gunbai*, *yumi*, *kura* saddle and *abumi* stirrups, Mongol saddle, frame drum. Each is a quick model. |
| Original art | Three-lions heraldry, invented *mon*, codex-style glyphs, Lombardic letters. Original designs per the IP rules. |
| Custom moves | Banner plant, sword dub, fan snap, censer swing, frame drum, *urga* lasso, *tug* raise, *iai* draw-cut, wing sweep. Capture with Move One, or a mocap session. |
| Recordings | *Horagai* conch (no library found), frame drum, war cries. Record or license with performer credit. |
| AI image-to-3D (optional) | Rodin, Tripo and Meshy lead the 2026 comparisons for blocking out gap pieces from period references. Treat output as a draft: retopologise, rig and check accuracy. Confirm each tool's commercial terms. |

## 8. Accuracy flags for the shot sheets

Flagged only; the pilot shot sheets are unchanged.

- **`japanese.knight`**: Sengoku mounted samurai mostly switched from the bow to the yari from about the 1530s (Takeda). Keep the archer as 'the older tradition', or change the concept to a mounted spearman.
- **`japanese.king`**: The best daimyo model's crescent maedate is closely tied to Date Masamune. Replace it with an original crest, as the kit avoids real clan identifiers.
- **`britons (all)`**: 1270–1420 spans the great helm (Edward I) and the bascinet (Agincourt). Pick one look for the whole set. 1340–1415 suits the longbow and the Tales Factory pack.
- **`britons.knight`**: Full plate barding (as in the Knight Horse pack) is 15th-century. Use the cloth caparison only.
- **`mongols.bishop`**: Most surviving shaman costumes are 19th–20th-century Buryat/Darkhad. Keep the 13th-century piece simple and dignified.

## 9. Rejected candidates

| Candidate | Why |
|---|---|
| [Medieval King – Game Ready (Adam Richard, Fab)](https://www.fab.com/listings/06289579-2b61-420f-adfd-0de865649a96) | Etched 16th-century full plate; off-period |
| [Knight Errant (Shao-Khan, Fab)](https://www.fab.com/listings/bc58dd1a-5635-4a83-9a6e-04c3e956c1f0) | Close helmet and etched plate; 16th-century |
| [Medieval Crusader Knight (Extract, Fab)](https://www.fab.com/listings/57b66a13-3465-457b-b258-20ff8c49e971) | Great helm is right but etched pauldrons are 16th-century; 124k tris |
| [Castle Forge (Hivemind, Fab)](https://www.fab.com/listings/8b55ff8e-9d1c-43d8-9078-6aa03a4ffcd7) | Conical-roofed château towers; Nanite meshes, too heavy for Quest |
| [dForce Aztec Eagle Warrior Outfit (Daz)](https://www.daz3d.com/dforce-aztec-eagle-warrior-outfit-for-genesis-8-males) | Plains-style feather bonnet and modern tunic; the stereotype the kit forbids |
| [Aztec warrior (Dero3D, Fab)](https://www.fab.com/listings/6838cb6b-97ed-4017-ab31-1397ad13feec) | Fantasy styling; Inca/Maya tags |
| [Aztec Eagle Knight (Pigcraft, Sketchfab)](https://sketchfab.com/3d-models/7c09cd90834d4f7c95568a18d76c05a9) | Unrigged ~1M-face fantasy sculpt with a spiked club; likely AI-made |
| [Aztec Warrior (WOLF, Sketchfab)](https://sketchfab.com/3d-models/eab12d85a1824ae6acd8f5dfa647b063) | Generated with Meshy AI |
| [Aztec Warrior (metingulgez, Sketchfab)](https://sketchfab.com/3d-models/9604642924664d57a97cefa68e54c2f2) | Fan art of a comic character (IP) |
| [Mongol Warrior (RenderHub)](https://www.renderhub.com/7718726/mongol-warrior) | Personal-use-only licence; the same model is $9.99 on Unity with a commercial licence |
| [Mongol parametric Warrior (Polyphoria) and MONGOL NOMAD A–E (DarkMattersForge)](https://www.fab.com/listings/ab2dcff0-6c0b-4b95-b6ad-326a596835fa) | MetaHuman clothing only; not practical in Unity on Quest |
| [Warrior Monk (Valeria Miller, Fab)](https://www.fab.com/listings/b8b1b0b0-2145-4d14-834e-770d1eeb0d27) | Fantasy Shaolin styling (glowing eyes, tattoos); not a sōhei |
| [Samurai War Fan (YVOVY, Fab)](https://www.fab.com/listings/0db6926d-9993-4724-9047-98bced983dd5) | AI-generated European folding fan, not a gunbai |
| [Ancient Canoes Pack (ChuckCG, Fab)](https://www.fab.com/listings/118b127d-4e60-4309-9660-8227e15a8659) | Polynesian outrigger canoes; wrong culture |
| [Japanese Warrior Man (IdaFaber, Fab)](https://www.fab.com/listings/b114f0de-4dbd-4367-83a4-01035ec84f47) | Good quality, but an Edo ronin look (kasa, scarf) |
| [Stylized Warriors (Selkie, Fab)](https://www.fab.com/listings/dcaaeae7-639a-4b94-bf75-17bac9ae2acf) | Chibi/stylized look |
| [Low Poly Samurai Complete Pack (tt-3D, Fab)](https://www.fab.com/listings/3bb4ea45-8719-48c2-bbd3-42c543b04cf4) | ~600 tris per character; listing flags AI generation |
| [Samurai Light Ashigaru Cavalry Women Package (Gllow3D, Fab)](https://www.fab.com/listings/8afb7db2-1c44-42b4-804a-1e84fddf2b39) | Hero image is a marketing poster that doesn't show the shipped models, so accuracy can't be checked |

## 10. Next steps

1. Decide the flags in §8, especially the Britons look (1270s great helm vs 1340–1415 bascinet) and the Japanese Knight's weapon.
2. Buy the top picks while the Fab sales last. Check every ○ item's screenshots first.
3. Export the Unreal-only picks to FBX, import them into Unity and retarget them to Humanoid.
4. Reduce each piece to the §3 budget and bake normal maps.
5. Add a row to [Game/CREDITS.md](../../../Game/CREDITS.md) for every imported asset: name, path, source URL, author, licence.
6. Fix the wording of [README §7](../README.md#7-ip-and-history-rules). It says all models are "original"; with bought assets it should say "original or licensed".
7. Brief the commissions in §7 with the civ kits and these docs.
