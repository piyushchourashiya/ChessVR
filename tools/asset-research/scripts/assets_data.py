# Single source of truth for the ChessVR pilot asset picks (researched 26 Nov 2026).
# check: "seen" = listing read AND preview image viewed; "listing" = listing read only;
#        "unverified" = store blocks automated reading, facts from search snippets only.
# Fab prices are what Fab showed for this account's region (INR, incl. 18% GST, sale prices).

AS_OF = "26 Nov 2026"

def inr(v, label=None):
    return {"amount": v, "currency": "INR", "label": label}

def usd(v, label=None):
    return {"amount": v, "currency": "USD", "label": label}

def free(label="Free"):
    return {"amount": 0.0, "currency": None, "label": label}

def unknown(label="Price: check listing"):
    return {"amount": None, "currency": None, "label": label}

ASSETS = {
    # ---------------- Models: Britons ----------------
    "tales-medieval": dict(
        kind="model", name="Medieval Civilians & Soldiers", seller="The Tales Factory", store="Fab",
        url="https://www.fab.com/listings/3fb90c8c-5383-476a-8a7c-fddd2b3f7ed0",
        price=inr(5879.13, "sale −70%"),
        alt=[dict(store="Unity Asset Store", url="https://assetstore.unity.com/packages/3d/characters/humanoids/fantasy/medieval-civilians-soldiers-244651", price=usd(179.99, "list price; same title, confirm publisher"))],
        licence="Fab Standard", formats="Unity + Unreal",
        specs="LOD0 7.8k–29.8k polys per character, 5 extra LODs; 4K/2K/1K textures; Humanoid rig; 52 ARKit face shapes; tabards, 10 helmets, 10 hats, longbow, crossbow, plate parts",
        check="seen"),
    "bms-medieval": dict(
        kind="model", name="Medieval – Characters", seller="BigMediumSmall", store="Fab",
        url="https://www.fab.com/listings/a7537685-1502-4c43-b294-92ff3cdb632f",
        price=inr(5443.40, "sale −50%"), licence="Fab (check listing)", formats="Unreal 5.5+, FBX",
        specs="3 modular knights (Control Rig), mounted riders and flag bearers as static meshes, 28 peasants; seller says not optimised for games",
        check="seen"),
    "aed-archer": dict(
        kind="model", name="Medieval Archer", seller="AEDanimation", store="Fab",
        url="https://www.fab.com/listings/77dde505-9425-45fc-915e-25af322d764d",
        price=inr(7076.04), licence="UE Marketplace (legacy)", formats="Unreal only",
        specs="Modular archer, livery jupons, kettle hats, longbows; rating 3.5 (2 reviews)", check="seen"),
    "vrimen-soldier": dict(
        kind="model", name="Medieval Soldier", seller="VRIMEN", store="Fab",
        url="https://www.fab.com/listings/6bee09c4-2e47-43ad-a014-1ea5851c3e9b",
        price=inr(1959.49, "sale −70%"), licence="Fab (check listing)", formats="Unreal only",
        specs="113.5k tris; 4K/2K PBR; Epic skeleton; kettle hat, quilted gambeson, kite shield, mace", check="seen"),
    "palasky-monk": dict(
        kind="model", name="Medieval Monk", seller="Dary Palasky", store="Fab",
        url="https://www.fab.com/listings/423b2771-8c18-4134-b4b8-c9206f30e0ad",
        price=inr(1142.89, "sale −70%"), licence="Fab (check listing)", formats="Unreal only",
        specs="~38–42k tris; Epic skeleton; 50 face shapes; grey, black and brown habits", check="seen"),
    "aspect-monks": dict(
        kind="model", name="Old Monks – Game Ready", seller="AspectStudios", store="Fab",
        url="https://www.fab.com/listings/45905534-39d4-4f5f-a044-b407facc2282",
        price=inr(652.17, "from"), licence="Fab (check listing)", formats="FBX, glTF/GLB, USDZ",
        specs="Rigged; hooded and tonsured variants; older, simpler texturing", check="seen"),
    "equilibrium-castle": dict(
        kind="model", name="Crusader Castle", seller="ART EQUILIBRIUM", store="Fab",
        url="https://www.fab.com/listings/88630a68-8409-4c36-a0af-28defc0c5866",
        price=inr(1469.53, "sale −70%"), licence="Fab (check listing)", formats="Unreal only",
        specs="Modular castle: round crenellated drum towers, walls, citadel, props", check="seen"),
    "ts-towers": dict(
        kind="model", name="Medieval Towers Pack – 5 Low Poly Game Ready Towers with LODs", seller="TurboSquid seller", store="TurboSquid",
        url="https://www.turbosquid.com/3d-models/medieval-towers-pack-5-low-poly-game-ready-towers-with-lods-2636565",
        price=unknown(), licence="TurboSquid Standard (check)", formats="check listing",
        specs="Round tower and gate tower with portcullis; 13,441 tris for all 5 at LOD0; LOD1 and collision", check="unverified"),
    "bear-knight-horse": dict(
        kind="model", name="Knight Horse", seller="3D Bear", store="Fab",
        url="https://www.fab.com/listings/26b59d43-f287-47cd-af0d-61f31f4bb3e9",
        price=inr(4953.23, "sale −29%"), licence="Fab (check listing)", formats="Unreal, Blender, FBX",
        specs="35 locomotion + 9 static + 7 additive + 44 rider clips; cloth caparison; separate plate barding; 7 coats", check="seen"),
    "bear-viking-horse": dict(
        kind="model", name="The Viking Horse: Icelandic Horse with Rider Animations", seller="3D Bear", store="Fab",
        url="https://www.fab.com/listings/65a2e113-9f11-4c89-bdca-088b78c9176d",
        price=inr(5334.30, "sale −30%"), licence="Fab (check listing)", formats="Unreal, Unity, Blender",
        specs="34 locomotion + 15 static + 5 additive + 49 rider clips (mount, dismount, rear, jumps); 10 coats; early-medieval tack", check="seen"),
    # ---------------- Models: Japanese ----------------
    "albin-samurai": dict(
        kind="model", name="Medieval Japanese Samurai Rigged", seller="Albin BKB", store="Superhive",
        url="https://superhivemarket.com/products/medieval-japanese-samurai-rigged",
        price=usd(60.0), licence="Royalty Free (no resale of parts)", formats="Blender 3.1 (FBX/OBJ on other stores)",
        specs="4K PBR, UDIM; rigged, no animations; very dense mesh (CGTrader copy lists ~4M polys)", check="seen"),
    "talkingdrums-samurai": dict(
        kind="model", name="Samurai Warriors", seller="TalkingDrums", store="Fab",
        url="https://www.fab.com/listings/8fda17b7-cdbb-4bb0-adc4-0731061a099b",
        price=inr(2612.76, "sale −70%"), licence="Fab (check listing)", formats="Unreal only",
        specs="Customisable body and armour parts; UE mannequin rig; NvCloth; katana and wakizashi; rating 4.0 (9)", check="seen"),
    "gggg-samurai": dict(
        kind="model", name="Samurai Bundle", seller="ggggahong", store="Fab",
        url="https://www.fab.com/listings/345e754f-4a07-434a-991a-151a6260c0e5",
        price=inr(13609.32, "sale −50%"), licence="Fab (check listing)", formats="Unreal only",
        specs="Modular high-end samurai armours; MetaHuman / Mannequin compatible (check whether a MetaHuman body is needed)", check="seen"),
    "unity-modular-samurai": dict(
        kind="model", name="Modular Samurai: Japanese Warriors & Citizens", seller="(publisher not shown)", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/characters/humanoids/humans/modular-samurai-japanese-warriors-citizens-273864",
        price=usd(150.0), licence="Unity Asset Store EULA", formats="Unity",
        specs="Listing claims many photoscanned, historically accurate parts; samurai, ronin, farmers, monks, merchants, lords", check="unverified"),
    "leartes-castle": dict(
        kind="model", name="Feudal Japanese Castle Environment", seller="Leartes Studios", store="Fab",
        url="https://www.fab.com/listings/041f2237-8123-4643-8c02-c5a6f3159da7",
        price=inr(2939.40, "sale −70%"), licence="Fab (check listing)", formats="Unreal only",
        specs="197 meshes incl. a multi-tier keep on a stone base; detailed tiles and plaster", check="seen"),
    "hokugo-castle": dict(
        kind="model", name="Low Poly Japanese Castle Modular Pack", seller="hokugo-wd", store="Fab",
        url="https://www.fab.com/listings/686d5155-38e8-4c45-9444-c037cfdbdc4d",
        price=inr(304.09), licence="Fab (check listing)", formats="Unity, FBX, GLB",
        specs="33 models: keep on ishigaki, corner tower, gates, walls, moats; 1 m grid; simple textures", check="seen"),
    "maz-ashigaru": dict(
        kind="model", name="Yari Ashigaru (Japanese Spear Foot Soldiers) Set", seller="MAZ-010", store="Fab",
        url="https://www.fab.com/listings/17418fd3-a792-4030-9a97-c8847178a560",
        price=free(), licence="Fab (check listing)", formats="FBX, GLB/glTF, USDZ",
        specs="Low-poly yari, jingasa hats and flags (props only, no bodies)", check="listing"),
    # ---------------- Models: Aztecs ----------------
    "carl-priest": dict(
        kind="model", name="Aztec Priest", seller="CharacterCarl (Carl-Christian Gehl)", store="Fab",
        url="https://www.fab.com/listings/501675c6-ba96-4887-bac7-d41f96069375",
        price=inr(2721.42, "sale −50%"),
        alt=[dict(store="CGTrader", url="https://cgtrader.com/3d-models/character/man/aztec-priest-game-ready-model", price=usd(54.99, "FBX + Maya + UE; royalty-free, no-AI licence"))],
        licence="UE Marketplace (legacy)", formats="Unreal only on Fab; FBX on CGTrader",
        specs="Maya rig on Epic skeleton + extra joints; 2K textures; turquoise-mosaic headdress, ear spools, beaded collar", check="seen"),
    "rowan-weapons": dict(
        kind="model", name="Aztec Weapon Pack", seller="rowanhopkins98", store="Fab",
        url="https://www.fab.com/listings/6462fa8a-50c6-4e6f-a48a-602822f7d5d0",
        price=inr(293.64, "sale −70%"), licence="Fab (check listing)", formats="Unreal (+ .blend source)",
        specs="11 melee weapons incl. macuahuitl and tepoztopilli, atlatl, bow (5 clips), 2 chimalli with step-fret designs and feather fringe; PBR 1–4K", check="seen"),
    # ---------------- Models: Mongols ----------------
    "as-mongol": dict(
        kind="model", name="Mongol (set)", seller="A.S. 3Dmodels", store="Fab",
        url="https://www.fab.com/listings/f76c0a48-a882-4f47-b201-80660fbbc79a",
        price=inr(5987.24, "from"), licence="Fab (check listing)", formats="Unreal only",
        specs="UE4 skeleton; ~42k faces complete, 20–25k as assembled; 5 builds; 20 face shapes; 1 + 7 demo clips; seller: based on historical costume", check="seen"),
    "isler-mongol": dict(
        kind="model", name="Mongol Warrior", seller="ALPER ISLER", store="Fab",
        url="https://www.fab.com/listings/4581f55b-3fb6-4ec9-a296-a5a8f32e7504",
        price=inr(3265.27), licence="UE Marketplace (legacy)", formats="Unreal only",
        specs="Unreal skeleton; customisable armour; animated bow, bowcase, quiver, sabre, shield, spear", check="seen"),
    "unity-mongol": dict(
        kind="model", name="Mongol", seller="Epaneshnikov Pavel (creation 3d models)", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/characters/mongol-151005",
        price=usd(9.99), licence="Unity Asset Store EULA", formats="Unity, FBX",
        specs="~12.7k tris body + helmet, shield, sword, spear; 4K/2K PBR; rigged; v1.0 (2019)", check="seen"),
    "octagon-yurt": dict(
        kind="model", name="Medieval Turco Mongol Yurt Pack", seller="OCTAGON GAME ASSETS", store="Fab",
        url="https://www.fab.com/listings/b643139b-e89e-4ddf-8470-2486cc353843",
        price=inr(3810.22, "sale −50%"), licence="Fab (check listing)", formats="Unreal only",
        specs="4 felt yurts, wheeled cart, trident-topped standards, chests, rugs", check="seen"),
    "mmprops-yurt": dict(
        kind="model", name="Seven types of yurt (Ger) props", seller="MM Props", store="Fab",
        url="https://www.fab.com/listings/d9049499-1563-4b26-ad18-dc8fe9f67a08",
        price=inr(7076.04, "from"), licence="Fab (check listing)", formats="Unreal only",
        specs="7 gers with interiors; no cart", check="seen"),
    "nyi-ox": dict(
        kind="model", name="Bullock Ox Cattle", seller="Nyi Nyi Tun", store="Fab",
        url="https://www.fab.com/listings/cd6c1177-c473-47a0-80d6-f46a9793e89a",
        price=inr(1959.27, "sale −50%"), licence="Fab (check listing)", formats="FBX, GLB/glTF, Blend, Unreal",
        specs="Bos taurus (no hump); 10.7k tris; 4K PBR; rigged; 14 clips incl. walk, run, idle, eat", check="seen"),
    # ---------------- Animations and riding ----------------
    "necturus-horse-archer": dict(
        kind="animation", name="Adam Horseman Archer", seller="mr.Necturus", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/characters/humanoids/humans/adam-horseman-archer-64015",
        price=usd(60.0),
        alt=[dict(store="Fab", url="https://www.fab.com/listings/d26bb70e-a979-48d6-b276-0ed64ce36d73", price=inr(3265.82, "sale −50%, Unreal format"))],
        licence="Unity Asset Store EULA", formats="Unity (Mecanim), 3ds Max source",
        specs="Horse + archer rider with mounted-archery clips (take bow out, aim forward/back/left/right, fire loops, put bow back — clip names from the sister Eva listing; confirm)", check="seen"),
    "necturus-knight-horseman": dict(
        kind="animation", name="Adam Knight Horseman", seller="mr.Necturus", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/characters/humanoids/humans/adam-knight-horseman-84712",
        price=usd(60.0), licence="Unity Asset Store EULA", formats="Unity",
        specs="Mounted knight with 40 in-place horseman clips (walk, trot, gallop, jump onto horse); lance clips not confirmed", check="unverified"),
    "malbers-hap": dict(
        kind="animation", name="Horse AnimSet Pro (Riding System)", seller="MalberS Animations", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/characters/animals/horse-animset-pro-riding-system-79902",
        price=usd(37.49, "sale, list $74.99"), licence="Unity Asset Store EULA", formats="Unity 6 (Built-in/URP/HDRP)",
        specs="v4.5.3c (9 Nov 2026); 80+ horse clips, 132 rider clips; realistic horse; mounted bow/pistol/melee, no spear yet", check="listing"),
    "kev-archer": dict(
        kind="animation", name="Human Archer Animations", seller="Kevin Iglesias", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/animations/human-archer-animations-182939",
        price=usd(24.0), licence="Unity Asset Store EULA", formats="Unity Humanoid",
        specs="Draw, aim, loose, run-and-shoot; free sample version available", check="listing"),
    "kev-basic": dict(
        kind="animation", name="Basic Motions", seller="Kevin Iglesias", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/animations/basic-motions-157744",
        price=unknown(), licence="Unity Asset Store EULA", formats="Unity Humanoid",
        specs="Walks, runs, crouch idles, jumps, forward roll (root motion and in place)", check="unverified"),
    "mocap-spear": dict(
        kind="animation", name="Spear MocapAnimPack", seller="MoCap Online", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/3d/animations/spear-mocapanimpack-234022",
        price=usd(49.99), licence="Unity EULA; MoCap Online royalty-free commercial", formats="Unity Humanoid FBX",
        specs="170 motion-captured spear clips + 32 aim offsets (thrusts, sweeps, guards)", check="unverified"),
    "rapa-katana": dict(
        kind="animation", name="302 Feudal: Katana", seller="Rapa Motion", store="Fab",
        url="https://forums.unrealengine.com/t/rapa-motion-302-feudal-katana-95-mocap-animations/2851470",
        price=unknown("Price: see Fab (linked from thread)"), licence="Fab (check listing)", formats="FBX for Mixamo / UE5 Manny skeletons",
        specs="95 human-mocap clips: 21 attacks, 20 blocks/parries, 16 dodges, 11 equip/unequip (draw/sheathe); no AI used; no named iai quick-draw", check="listing"),
    "parkour-pack": dict(
        kind="animation", name="Parkour / free-running animation pack", seller="(see listing)", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/slug/168090",
        price=usd(14.99), licence="Unity Asset Store EULA", formats="Unity Humanoid",
        specs="Jump launch, mid-air, landing, landing into roll", check="unverified"),
    "mixamo": dict(
        kind="animation", name="Mixamo", seller="Adobe", store="mixamo.com",
        url="https://www.mixamo.com", price=free(), licence="Free incl. commercial games", formats="FBX (Unity Humanoid)",
        specs="Kneel, bow, sit, march, idle and other basics", check="listing"),
    "move-one": dict(
        kind="animation", name="Move One (single-iPhone mocap)", seller="Move AI", store="move.ai",
        url="https://docs.move.ai/knowledge/move-one-pricing", price=usd(96.0, "est. 2 months of Standard at $48/month"),
        licence="Check Move AI terms for shipped games", formats="FBX",
        specs="Markerless capture for moves no library has; Gen 1 uses 6 credits/s; Standard = 180 credits/month (~30 s)", check="listing"),
    # ---------------- SFX ----------------
    "sonniss-2026": dict(
        kind="sfx", name="GDC 2026 Game Audio Bundle", seller="Sonniss", store="sonniss.com",
        url="https://sonniss.com/gameaudiogdc", price=free(),
        licence="Royalty-free (read the bundle licence)", formats="WAV",
        specs="347+ files, 7.47 GB from 17 vendors: foley, impacts, water, fire, wind, animals", check="listing"),
    "boom-medieval": dict(
        kind="sfx", name="Medieval Weapons (Designed / Construction Kit)", seller="BOOM Library", store="BOOM Library",
        url="https://sound-ideas.com/Product/180/Medieval-Weapons-Sound-Effects-Library-Bundle", price=unknown(),
        licence="BOOM perpetual royalty-free", formats="WAV 24/96",
        specs="Arrows, crossbows, swords, shields, armour; Construction Kit 760 files", check="listing"),
    "boom-horses": dict(
        kind="sfx", name="HORSES", seller="BOOM Library", store="BOOM Library",
        url="https://www.boomlibrary.com", price=unknown(), licence="BOOM perpetual royalty-free", formats="WAV",
        specs="Hooves, whinnies, snorts (confirm contents on the store)", check="unverified"),
    "era-medieval": dict(
        kind="sfx", name="ERA II Medieval Legends", seller="Best Service", store="Best Service",
        url="https://www.bestservice.com", price=unknown(), licence="Instrument EULA — confirm standalone SFX use", formats="Sample library",
        specs="War horns, brass (herald-style trumpets), reeds, drums for the herald call and tabor", check="unverified"),
    "nagual": dict(
        kind="sfx", name="Nagual", seller="MNTRA", store="MNTRA",
        url="https://www.soundonsound.com/reviews/mntra-nagual", price=unknown(),
        licence="Instrument EULA — confirm standalone SFX use", formats="Sample library",
        specs="Recorded historic Mesoamerican instruments: conch trumpets, huehuetl, teponaztli, clay water flutes, ocarinas", check="listing"),
    "voices-aztecs": dict(
        kind="sfx", name="Voices of the Aztecs", seller="Q-Up Arts", store="KVR",
        url="https://kvraudio.com/product/voices-of-the-aztecs-by-q-up-arts", price=unknown(),
        licence="Instrument EULA — confirm standalone SFX use", formats="Sample library",
        specs="Recorded in Mexico from archaeological instruments: water drums, wooden percussion, clay flutes, shell horn", check="listing"),
    "loop-teponaztli": dict(
        kind="sfx", name="Teponaztli", seller="Loopmasters", store="Loopmasters",
        url="https://www.loopmasters.com/genres/146-South-American/products/20823-Teponaztli", price=usd(19.95),
        licence="100% royalty-free", formats="WAV", specs="630 teponaztli loops and hits", check="listing"),
    "sonuscore-mongol": dict(
        kind="sfx", name="Mongolian Voices – Ancient Phrases", seller="Sonuscore", store="Plugin Boutique",
        url="https://www.pluginboutique.com/products/11050-Mongolian-Voices-Ancient-Phrases", price=usd(99.99),
        licence="Royalty-free (confirm standalone SFX use)", formats="Sample library",
        specs="Male, female and throat-singing phrases recorded with Mongolian singers", check="listing"),
    "splice-mongol": dict(
        kind="sfx", name="Mongolian Strings and Throat Singing w/ Alexander Arkhincheev", seller="Sonic Collective", store="Splice",
        url="https://www.splice.com/sounds/packs/sonic-collective/mongolian-strings-and-throat-singing-w-alexander-arkhincheev/overview",
        price=unknown("Splice subscription"), licence="Splice licence (confirm game SFX use)", formats="WAV one-shots",
        specs="Morin khuur and throat-singing one-shots", check="listing"),
    "sonica-taiko": dict(
        kind="sfx", name="Japanese Taiko Percussion", seller="Sonica Instruments", store="Ableton Packs",
        url="https://ableton.com/en/packs/japanese-taiko-percussion", price=unknown(),
        licence="Pack licence — confirm game SFX use", formats="Ableton pack / WAV",
        specs="Multi-sampled taiko", check="listing"),
    # ---------------- VFX ----------------
    "ink-slash": dict(
        kind="vfx", name="Unity Game VFX – Ink Sword Slash (URP)", seller="Eric Wang", store="itch.io",
        url="https://wangray0110.itch.io/unity-game-vfx-ink-sword-slashurp", price=usd(3.90, "pay $3.90 or more"),
        licence="Commercial use allowed", formats="Unity URP Particle System",
        specs="Ink-brush slash with 4 variants; rotate and scale freely", check="listing"),
    "urp-dissolve": dict(
        kind="vfx", name="Unity 6: URP Dissolve Shader Package", seller="dirtycookstudio", store="itch.io",
        url="https://dirtycookstudio.itch.io/unity-dissolve-shader", price=usd(12.0, "$12 or more"),
        licence="See itch page", formats="Unity 6 URP Shader Graph",
        specs="Object dissolve for the defeat-beat fades (feathers, ink, smoke, gold dust)", check="listing"),
    "vefects-fire": dict(
        kind="vfx", name="Free Fire VFX (URP)", seller="Vefects", store="itch.io",
        url="https://vefects.itch.io/free-fire-vfx-unity-urp", price=free("Name your price"),
        licence="See itch page", formats="Unity URP", specs="Fire, fire-with-smoke and simple fire variants (beacon)", check="listing"),
    "stylized-smoke": dict(
        kind="vfx", name="Free Stylized Smoke Effects Pack", seller="(see listing)", store="Unity Asset Store",
        url="https://assetstore.unity.com/packages/vfx/particles/fire-explosions/free-stylized-smoke-effects-pack-226406", price=free(),
        licence="Unity Asset Store EULA", formats="Unity (legacy shader, any pipeline)",
        specs="4 smoke prefabs for copal, juniper, incense and matchlock puffs", check="listing"),
    "unity-particle-pack": dict(
        kind="vfx", name="Particle Pack", seller="Unity Technologies", store="Unity",
        url="https://assetstore.unity.com/packages/p/particle-pack-127325", price=free(), licence="Unity Companion Licence", formats="Unity (check URP support)",
        specs="Official fire, smoke, dust and dissolve samples (v3.1)", check="listing"),
}

# A model block: status = pick | kitbash | gap
PIECES = [
  # =========================== BRITONS ===========================
  dict(civ="britons", piece="king", role="Plantagenet king",
    model=dict(status="pick",
      top=[("tales-medieval", "Noble build: heraldic surcoat over mail, plate limbs, cloak")],
      runner=[("bms-medieval", "Great-helm knights in surcoats, the Edward I look (heavier, not game-optimised)")],
      accuracy="Surcoat over mail with plate limbs matches 1340–1415. The pack also has a great-helm knight for an earlier Edwardian look.",
      fixes=["Replace the fleur-de-lis with original three gold lions on red (#A3262A, #C9A227)",
             "Add a crown and a royal banner staff (custom props)",
             "Use the pack's LOD1–2 (about 4–15k polys) for Quest"]),
    animation=dict(items=[("kev-basic", "stately stride"), ("mixamo", "kneel for the defeat beat")],
      custom=["Banner plant and sword dub (capture with Move One)", "Castling walk with the rook"]),
    sfx=dict(items=[("era-medieval", "rising 3-note herald trumpet over tabor"), ("boom-medieval", "mail jingle, sword ring"), ("sonniss-2026", "boots on turf, cloth snap")], custom=[]),
    vfx=dict(items=[("unity-particle-pack", "turf dust")], custom=["Banner flutter (vertex-shader cloth)", "Gold heraldic glint (sprite)"])),

  dict(civ="britons", piece="queen", role="Longbow company",
    model=dict(status="pick",
      top=[("tales-medieval", "Archer in a dagged hood with a longbow")],
      runner=[("aed-archer", "Kettle-hat archers in livery jupons (Unreal only)")],
      accuracy="A dagged hood, padded tunic and a self longbow fit the 14th-century English archer.",
      fixes=["Recolour to the Britons palette", "Check the bow reads about 6 ft (yew); add an arrow bag"]),
    animation=dict(items=[("kev-archer", "draw to the ear, loose, run")], custom=["Run beneath its own arrow arc (blend in code)"]),
    sfx=dict(items=[("boom-medieval", "bow creak, arrow whoosh, shield thuds")], custom=[]),
    vfx=dict(items=[], custom=["Arrow arc with a trail renderer", "Fletching motes (particles)", "Arrow-ring decal"])),

  dict(civ="britons", piece="rook", role="Edwardian castle tower",
    model=dict(status="kitbash",
      top=[("equilibrium-castle", "Round crenellated drum tower + gate section")],
      runner=[("ts-towers", "Low-poly round tower and portcullis gate tower with LODs (not seen)")],
      accuracy="Round drum towers with battlements match Caernarfon/Harlech-era work. Drop the hoarding and desert props.",
      fixes=["Assemble one tower with arrow slits", "Add portcullis, drawbridge and beacon brazier (simple custom parts)", "Limestone tint; reduce to ≤25k tris"]),
    animation=dict(items=[], custom=["Portcullis, drawbridge and pennant moves as PoseSteps (no clips needed)", "Archers at the slits reuse the Queen model"]),
    sfx=dict(items=[("sonniss-2026", "grinding stone, chain rattle, thud, fire crackle"), ("boom-medieval", "iron clank")], custom=["Horn call"]),
    vfx=dict(items=[("unity-particle-pack", "stone dust"), ("vefects-fire", "beacon fire, scaled down"), ("stylized-smoke", "smoke leaning to the king")], custom=[])),

  dict(civ="britons", piece="bishop", role="Benedictine monk",
    model=dict(status="pick",
      top=[("palasky-monk", "Black-habit variant (Benedictine 'black monks')")],
      runner=[("aspect-monks", "Includes a tonsured head; FBX/GLB ready")],
      accuracy="A black habit and hood fit a Benedictine. Check for a tonsured head among the skins.",
      fixes=["Add an illuminated manuscript prop (custom, original lettering)", "Reduce to ~15k tris and bake"]),
    animation=dict(items=[("mixamo", "bow, kneel in prayer")], custom=["Open and close the book"]),
    sfx=dict(items=[("sonniss-2026", "page rustle, single bell tone, book thump")], custom=["Soft plainchant hum (licensed or recorded, kept subtle)"]),
    vfx=dict(items=[], custom=["Gold glyph trail (particles with original Lombardic letter sprites)", "Low gold beam no brighter than the scene"])),

  dict(civ="britons", piece="knight", role="Mounted knight",
    model=dict(status="pick",
      top=[("tales-medieval", "Rider: great-helm knight with surcoat and heater shield"), ("bear-knight-horse", "Horse: use the cloth caparison only")],
      runner=[("necturus-knight-horseman", "Complete Unity horse + rider with horseman clips")],
      accuracy="Caparison over the horse fits 1270–1420. The plate barding in the same pack is 15th-century, so leave it off.",
      fixes=["Replace the crusader cross with original heraldry", "Add a lance (custom)", "Bake the caparison cloth for Quest", "Rider + horse ≤25k tris"]),
    animation=dict(items=[("bear-knight-horse", "rear, gallop, jump, land, idle and 44 rider clips")], custom=["Couched-lance strike"]),
    sfx=dict(items=[("boom-horses", "hoofbeats, whinny, snort"), ("boom-medieval", "lance impact")], custom=["Horn blast"]),
    vfx=dict(items=[("unity-particle-pack", "dust ring")], custom=["Pennant trail", "Banner flash"])),

  dict(civ="britons", piece="pawn", role="Levy billman",
    model=dict(status="pick",
      top=[("tales-medieval", "Padded-jack and kettle-hat builds")],
      runner=[("vrimen-soldier", "Kettle hat + quilted gambeson (113k tris; drop the kite shield)")],
      accuracy="Padded jack and kettle hat fit a shire levy. Add the bill, the defining weapon.",
      fixes=["Add a bill polearm (custom, or a polearm kit)", "Target ≤8k tris (16 pawns on the board)"]),
    animation=dict(items=[("kev-basic", "march"), ("mocap-spear", "polearm lunge and hook"), ("mixamo", "sit down heavily")], custom=[]),
    sfx=dict(items=[("sonniss-2026", "footsteps on turf, cloth"), ("boom-medieval", "shaft clack")], custom=[]),
    vfx=dict(items=[("unity-particle-pack", "dust puff")], custom=["Shared gold promotion burst"])),

  # =========================== MONGOLS ===========================
  dict(civ="mongols", piece="king", role="The Khan on a steppe pony",
    model=dict(status="kitbash",
      top=[("as-mongol", "Rider: robe/deel build with fur collar"), ("bear-viking-horse", "Pony: Icelandic build matches the stocky Mongol horse"), ("octagon-yurt", "Trident-topped standards → tug")],
      runner=[("isler-mongol", "Alternative rider with gold-trimmed lamellar")],
      accuracy="A deel with fur trim, a steppe pony and a horsetail tug on a trident finial fit 1206–1260.",
      fixes=["Swap the Celtic bridle and saddle for Mongol tack (high wooden saddle arches)", "Dun or bay coat", "Rider + pony ≤25k tris"]),
    animation=dict(items=[("bear-viking-horse", "walk, mount, dismount")], custom=["Raise and plant the tug"]),
    sfx=dict(items=[("sonuscore-mongol", "throat-sung drone"), ("boom-horses", "slow hoofbeats")], custom=["Frame-drum strikes", "Wind gusts"]),
    vfx=dict(items=[], custom=["Horsehair streamers (cloth cards)", "Grass-ripple ring (board shader)"])),

  dict(civ="mongols", piece="queen", role="Guard horse archer",
    model=dict(status="pick",
      top=[("isler-mongol", "Rider: animated bow, bowcase, quiver, gold-trimmed lamellar"), ("bear-viking-horse", "Pony")],
      runner=[("necturus-horse-archer", "Complete rider + horse with mounted-archery clips (European look, retexture)")],
      accuracy="Lamellar, bowcase and quiver on a pony fit the keshig guard.",
      fixes=["Retarget the mounted-archery clips to this rider", "Rider + pony ≤25k tris"]),
    animation=dict(items=[("necturus-horse-archer", "aim back = feigned-retreat shot, fire loops"), ("bear-viking-horse", "gallop, spin, rein in")], custom=[]),
    sfx=dict(items=[("boom-horses", "hoofbeats, whinny"), ("boom-medieval", "bow snap")], custom=["Whistling signal arrow"]),
    vfx=dict(items=[("unity-particle-pack", "dust trail")], custom=["Arrow streak (trail)", "Whistle trail"])),

  dict(civ="mongols", piece="rook", role="Ger cart",
    model=dict(status="kitbash",
      top=[("octagon-yurt", "Felt ger + wheeled cart"), ("nyi-ox", "Two oxen (rigged, walk cycle)")],
      runner=[("mmprops-yurt", "Seven ger types for the felt tent")],
      accuracy="Rubruck saw gers carried whole on wide ox carts. Two oxen are a stylisation of his long teams.",
      fixes=["Mount a ger on a widened cart deck", "Recolour the oxen brown/black", "Drop the coffee set and Balbal statues", "Whole piece ≤25k tris"]),
    animation=dict(items=[("nyi-ox", "walk cycle, time-warped to the slide")], custom=["Door-flap swing", "Wheel spin in code"]),
    sfx=dict(items=[("sonniss-2026", "wheel creak, plodding, felt flap")], custom=["Ox lowing", "Roof signal drum"]),
    vfx=dict(items=[("stylized-smoke", "roof-crown smoke wisp"), ("unity-particle-pack", "dust trail")], custom=[])),

  dict(civ="mongols", piece="bishop", role="Shaman (böö)",
    model=dict(status="gap",
      top=[("as-mongol", "Base body in deel")],
      runner=[("unity-mongol", "Cheaper base")],
      accuracy="No respectful, accurate Mongol shaman asset exists; the market's shamans are fantasy. Evidence for 13th-century costume is thin, so keep it plain: deel, felt cap, frame drum.",
      fixes=["Commission the shaman costume and a frame drum on the shared base", "Show with dignity, nothing exotic"]),
    animation=dict(items=[("mixamo", "bow")], custom=["Frame-drum beats"]),
    sfx=dict(items=[("sonuscore-mongol", "soft drone")], custom=["Frame drum (record or license)"]),
    vfx=dict(items=[("stylized-smoke", "juniper smoke")], custom=["Slow spiral emitter"])),

  dict(civ="mongols", piece="knight", role="Steppe lancer",
    model=dict(status="pick",
      top=[("as-mongol", "Rider: heavy lamellar with aventail helmet"), ("bear-viking-horse", "Pony")],
      runner=[("unity-mongol", "Unity-ready rider, cheaper")],
      accuracy="Lamellar and an aventail fit Mongol heavy cavalry, who used hooked lances to unseat riders.",
      fixes=["Add a hooked lance (custom)", "Rider + pony ≤25k tris"]),
    animation=dict(items=[("bear-viking-horse", "paw ground, one bound, landing")], custom=["Lance hook", "Stand in the stirrups and blow the horn"]),
    sfx=dict(items=[("boom-horses", "hoofbeats, whinny")], custom=["Horn", "Clatter"]),
    vfx=dict(items=[("unity-particle-pack", "dust ring")], custom=["Horsehair streamers"])),

  dict(civ="mongols", piece="pawn", role="Arban warrior with spare pony",
    model=dict(status="pick",
      top=[("unity-mongol", "Warrior: Mongol hairstyle, lamellar, wicker shield"), ("bear-viking-horse", "Spare pony on the reins")],
      runner=[("as-mongol", "Light build")],
      accuracy="Hairstyle, lamellar and a wicker shield read as Mongol. The wavy sabre and lion-face discs are Yuan/fantasy touches.",
      fixes=["Replace the wavy sabre with a period sabre", "Repaint the lion-face discs as plain mirror plates", "Add an urga lasso pole (custom)", "Warrior ≤8k tris"]),
    animation=dict(items=[("kev-basic", "walk leading the pony"), ("bear-viking-horse", "mount for promotion")], custom=["Pat the pony", "Urga lasso throw"]),
    sfx=dict(items=[("boom-horses", "snort, hooves"), ("sonniss-2026", "footsteps, rope snap, whoosh")], custom=[]),
    vfx=dict(items=[("unity-particle-pack", "dust puff")], custom=["Grass ring for promotion"])),

  # =========================== AZTECS ===========================
  dict(civ="aztecs", piece="king", role="Huey tlatoani",
    model=dict(status="kitbash",
      top=[("carl-priest", "Base: turquoise-mosaic regalia, ear spools, nose ornament")],
      runner=[],
      accuracy="Turquoise mosaic and ear spools are right for high Mexica rank, but the xiuhhuitzolli is a pointed turquoise diadem.",
      fixes=["Swap the headdress for a pointed turquoise diadem (custom)", "Add a feathered cloak (tilmatli) and a feathered staff (custom)", "No large penacho (kit rule)", "Buy the CGTrader FBX copy or export from Unreal"]),
    animation=dict(items=[("kev-basic", "stately walk"), ("mixamo", "sit for the defeat beat")], custom=["Raise the staff"]),
    sfx=dict(items=[("nagual", "conch trumpet"), ("loop-teponaztli", "slit drum ×3")], custom=["Shell rattles (ayoyotl)"]),
    vfx=dict(items=[], custom=["Feather drift (feather sprites)", "Turquoise mosaic ring (tile decal)"])),

  dict(civ="aztecs", piece="queen", role="Jaguar warrior",
    model=dict(status="gap",
      top=[("rowan-weapons", "Macuahuitl and chimalli props")],
      runner=[],
      accuracy="No accurate rigged jaguar-warrior asset exists. Candidates are 3D-print sculpts, NC-licensed, AI-made or fantasy.",
      fixes=["Commission one Mexica body with jaguar and eagle tlahuiztli suits on one rig", "References: Codex Mendoza, Florentine Codex"]),
    animation=dict(items=[("parkour-pack", "crouch, pounce, land"), ("mixamo", "kneel")], custom=["War cry", "Pin the captive"]),
    sfx=dict(items=[("sonniss-2026", "padded landings")], custom=["War cry (voice actor)"]),
    vfx=dict(items=[], custom=["Spot-pattern trail and ripple (shader)"])),

  dict(civ="aztecs", piece="rook", role="War canoe (acalli)",
    model=dict(status="kitbash",
      top=[("rowan-weapons", "Chimalli for the shield wall")],
      runner=[],
      accuracy="No acalli asset exists. A flat-bottomed dugout is simple to build. Reuse the Pawn as paddlers.",
      fixes=["Model a flat-bottomed dugout hull (custom, about 2k tris)", "Shield wall from the Weapon Pack", "Two or three paddlers reuse the Pawn"]),
    animation=dict(items=[], custom=["Paddle strokes (procedural or captured)"]),
    sfx=dict(items=[("sonniss-2026", "paddle strokes, splash, drip"), ("nagual", "conch on the bow")], custom=["Shout"]),
    vfx=dict(items=[], custom=["Water-shimmer strip (shader)", "Wake trail", "Ripples"])),

  dict(civ="aztecs", piece="bishop", role="Priest with copal censer",
    model=dict(status="pick",
      top=[("carl-priest", "Same base as the King, as a priest (simpler headdress, dark cloak)")],
      runner=[],
      accuracy="A Mexica priest model. Keep it scholarly; no blood or sacrifice imagery (kit rule).",
      fixes=["Add a long-handled tlemaitl censer (custom)", "Swap headdress and cloak so it reads apart from the King"]),
    animation=dict(items=[("mixamo", "bow")], custom=["Censer swing"]),
    sfx=dict(items=[("nagual", "conch"), ("loop-teponaztli", "teponaztli beat")], custom=["Ember hiss", "Soft chant (licensed vocal)"]),
    vfx=dict(items=[("stylized-smoke", "copal smoke")], custom=["Codex-style glyph outline (original art)"])),

  dict(civ="aztecs", piece="knight", role="Eagle warrior (no horse)",
    model=dict(status="gap",
      top=[("rowan-weapons", "Macuahuitl and chimalli props")],
      runner=[],
      accuracy="No accurate rigged eagle warrior exists. The Daz outfit uses a Plains-style bonnet (forbidden by the kit) and the Sketchfab sculpt is a fantasy, likely AI-made mesh.",
      fixes=["Eagle tlahuiztli suit with cuauhtli helmet in the same commission as the Queen"]),
    animation=dict(items=[("parkour-pack", "crouch-jump take-off, landing roll")], custom=["Wing sweep"]),
    sfx=dict(items=[("sonniss-2026", "wind rush, feather rustle")], custom=["Eagle cry"]),
    vfx=dict(items=[], custom=["Feather trail"])),

  dict(civ="aztecs", piece="pawn", role="Commoner warrior",
    model=dict(status="gap",
      top=[("rowan-weapons", "Macuahuitl and chimalli")],
      runner=[],
      accuracy="The defining piece is the quilted cotton ichcahuipilli; no accurate rigged asset found.",
      fixes=["Commission an ichcahuipilli variant of the shared body", "Unverified buys to check first: CGTrader 'Aztec warrior' ($20) and TurboSquid 'Aztec Warriors' ($58)", "≤8k tris"]),
    animation=dict(items=[("kev-basic", "march"), ("mixamo", "kneel")], custom=["Shield bash"]),
    sfx=dict(items=[("sonniss-2026", "bare feet on stone, thump")], custom=["Shell rattle", "Shout"]),
    vfx=dict(items=[("unity-particle-pack", "dust")], custom=["Feather swirl for promotion"])),

  # =========================== JAPANESE ===========================
  dict(civ="japanese", piece="king", role="Daimyo",
    model=dict(status="pick",
      top=[("albin-samurai", "Laced dō-maru with a sleeveless jinbaori surcoat")],
      runner=[("talkingdrums-samurai", "High-rank armour + custom jinbaori")],
      accuracy="A jinbaori over laced armour fits a Sengoku commander. The crescent crest is closely tied to Date Masamune.",
      fixes=["Swap the crescent maedate and quatrefoil pattern for an original invented mon (kit rule)", "Add a gunbai war fan (custom; rigid, not folding)", "Full retopo to ~15k tris and bake (heavy source)"]),
    animation=dict(items=[("kev-basic", "measured stride")], custom=["Fan snap open and point", "Seiza kneel"]),
    sfx=dict(items=[("sonica-taiko", "taiko"), ("sonniss-2026", "sandals on gravel, fan snap")], custom=["Horagai conch (record; no library found)"]),
    vfx=dict(items=[("ink-slash", "ink stroke")], custom=["Ink-wash fade (dissolve)"])),

  dict(civ="japanese", piece="queen", role="Samurai",
    model=dict(status="pick",
      top=[("talkingdrums-samurai", "Armoured samurai with menpō; katana included")],
      runner=[("gggg-samurai", "Most detailed armour (check body requirement)"), ("unity-modular-samurai", "Unity-native modular pack (not seen)")],
      accuracy="Lacquered dō, sode and kabuto fit the Sengoku.",
      fixes=["Pick an armour without a real clan crest", "≤15k tris"]),
    animation=dict(items=[("rapa-katana", "draw and sheathe (equip/unequip), cuts"), ("kev-basic", "fast low dash")], custom=["Iai draw-cut"]),
    sfx=dict(items=[("boom-medieval", "blade ring"), ("sonniss-2026", "armour rattle, scabbard click")], custom=[]),
    vfx=dict(items=[("ink-slash", "ink-brush trail and split stroke")], custom=[])),

  dict(civ="japanese", piece="rook", role="Castle keep (tenshu)",
    model=dict(status="pick",
      top=[("leartes-castle", "Detailed multi-tier keep on a stone base")],
      runner=[("hokugo-castle", "Low-poly keep on ishigaki, Unity-ready")],
      accuracy="A plastered, tiled keep on ishigaki fits the 1570s onward.",
      fixes=["Extract the keep from the scene; reduce to ≤25k tris", "Add loophole shutters, matchlock barrels and a nobori with an original mon (custom)"]),
    animation=dict(items=[], custom=["Shutters and banner as PoseSteps"]),
    sfx=dict(items=[("sonniss-2026", "wood clack, grinding stone, tile settle"), ("sonica-taiko", "taiko ×3")], custom=["Matchlock crackle"]),
    vfx=dict(items=[("stylized-smoke", "matchlock smoke puffs"), ("unity-particle-pack", "gravel dust")], custom=["Gold glint"])),

  dict(civ="japanese", piece="bishop", role="Warrior monk (sōhei)",
    model=dict(status="kitbash",
      top=[("talkingdrums-samurai", "Base body")],
      runner=[("unity-modular-samurai", "Listing includes monks (not seen)")],
      accuracy="No accurate sōhei asset found; the market's warrior monks are fantasy Shaolin types. A sōhei needs the kesa-zukin cowl, robes over armour, naginata and geta.",
      fixes=["Commission robes, kesa-zukin cowl and prayer beads", "Add a naginata and geta"]),
    animation=dict(items=[("mocap-spear", "naginata sweep"), ("mixamo", "bow")], custom=["Bead click", "Palms together"]),
    sfx=dict(items=[("sonniss-2026", "temple bell, bead click")], custom=["Soft sutra hum (licensed, respectful)"]),
    vfx=dict(items=[("stylized-smoke", "incense")], custom=["Sound ripple along the diagonal (shader)"])),

  dict(civ="japanese", piece="knight", role="Mounted archer",
    model=dict(status="pick",
      top=[("talkingdrums-samurai", "Rider"), ("bear-viking-horse", "Small native-type horse (~130 cm)")],
      runner=[("necturus-horse-archer", "Complete rider + horse with mounted-archery clips")],
      accuracy="Japanese horses of the period were small, which matches this build. Sengoku cavalry mostly moved to the spear from the 1530s (see flags).",
      fixes=["Swap to a kura saddle and abumi stirrups (custom)", "Add an asymmetric yumi and a sashimono with an original mon", "Rider + horse ≤25k tris"]),
    animation=dict(items=[("necturus-horse-archer", "loose at the peak"), ("bear-viking-horse", "leap, land, wheel")], custom=[]),
    sfx=dict(items=[("boom-horses", "hoofbeats"), ("boom-medieval", "bow snap")], custom=["Kabura-ya whistle"]),
    vfx=dict(items=[], custom=["Banner trail", "Arrow streak", "Whistle trail"])),

  dict(civ="japanese", piece="pawn", role="Ashigaru",
    model=dict(status="pick",
      top=[("talkingdrums-samurai", "Simple helmet + okegawa-dō builds"), ("maz-ashigaru", "Jingasa, yari, flags")],
      runner=[("unity-modular-samurai", "Unity-native (not seen)")],
      accuracy="Jingasa, simple dō and a long yari fit Sengoku foot soldiers.",
      fixes=["Swap the helmet for a jingasa", "Sashimono with an original mon", "≤8k tris"]),
    animation=dict(items=[("kev-basic", "march"), ("mocap-spear", "yari sweep"), ("mixamo", "kneel")], custom=[]),
    sfx=dict(items=[("sonniss-2026", "steps on gravel, armour rattle, clack")], custom=["Shout"]),
    vfx=dict(items=[("unity-particle-pack", "gravel dust")], custom=["Ink swirl for promotion"])),
]

FLAGS = [
  ("japanese.knight", "Sengoku mounted samurai mostly switched from the bow to the yari from about the 1530s (Takeda). Keep the archer as 'the older tradition', or change the concept to a mounted spearman."),
  ("japanese.king", "The best daimyo model's crescent maedate is closely tied to Date Masamune. Replace it with an original crest, as the kit avoids real clan identifiers."),
  ("britons (all)", "1270–1420 spans the great helm (Edward I) and the bascinet (Agincourt). Pick one look for the whole set. 1340–1415 suits the longbow and the Tales Factory pack."),
  ("britons.knight", "Full plate barding (as in the Knight Horse pack) is 15th-century. Use the cloth caparison only."),
  ("mongols.bishop", "Most surviving shaman costumes are 19th–20th-century Buryat/Darkhad. Keep the 13th-century piece simple and dignified."),
]

REJECTED = [
  ("Medieval King – Game Ready (Adam Richard, Fab)", "https://www.fab.com/listings/06289579-2b61-420f-adfd-0de865649a96", "Etched 16th-century full plate; off-period"),
  ("Knight Errant (Shao-Khan, Fab)", "https://www.fab.com/listings/bc58dd1a-5635-4a83-9a6e-04c3e956c1f0", "Close helmet and etched plate; 16th-century"),
  ("Medieval Crusader Knight (Extract, Fab)", "https://www.fab.com/listings/57b66a13-3465-457b-b258-20ff8c49e971", "Great helm is right but etched pauldrons are 16th-century; 124k tris"),
  ("Castle Forge (Hivemind, Fab)", "https://www.fab.com/listings/8b55ff8e-9d1c-43d8-9078-6aa03a4ffcd7", "Conical-roofed château towers; Nanite meshes, too heavy for Quest"),
  ("dForce Aztec Eagle Warrior Outfit (Daz)", "https://www.daz3d.com/dforce-aztec-eagle-warrior-outfit-for-genesis-8-males", "Plains-style feather bonnet and modern tunic; the stereotype the kit forbids"),
  ("Aztec warrior (Dero3D, Fab)", "https://www.fab.com/listings/6838cb6b-97ed-4017-ab31-1397ad13feec", "Fantasy styling; Inca/Maya tags"),
  ("Aztec Eagle Knight (Pigcraft, Sketchfab)", "https://sketchfab.com/3d-models/7c09cd90834d4f7c95568a18d76c05a9", "Unrigged ~1M-face fantasy sculpt with a spiked club; likely AI-made"),
  ("Aztec Warrior (WOLF, Sketchfab)", "https://sketchfab.com/3d-models/eab12d85a1824ae6acd8f5dfa647b063", "Generated with Meshy AI"),
  ("Aztec Warrior (metingulgez, Sketchfab)", "https://sketchfab.com/3d-models/9604642924664d57a97cefa68e54c2f2", "Fan art of a comic character (IP)"),
  ("Mongol Warrior (RenderHub)", "https://www.renderhub.com/7718726/mongol-warrior", "Personal-use-only licence; the same model is $9.99 on Unity with a commercial licence"),
  ("Mongol parametric Warrior (Polyphoria) and MONGOL NOMAD A–E (DarkMattersForge)", "https://www.fab.com/listings/ab2dcff0-6c0b-4b95-b6ad-326a596835fa", "MetaHuman clothing only; not practical in Unity on Quest"),
  ("Warrior Monk (Valeria Miller, Fab)", "https://www.fab.com/listings/b8b1b0b0-2145-4d14-834e-770d1eeb0d27", "Fantasy Shaolin styling (glowing eyes, tattoos); not a sōhei"),
  ("Samurai War Fan (YVOVY, Fab)", "https://www.fab.com/listings/0db6926d-9993-4724-9047-98bced983dd5", "AI-generated European folding fan, not a gunbai"),
  ("Ancient Canoes Pack (ChuckCG, Fab)", "https://www.fab.com/listings/118b127d-4e60-4309-9660-8227e15a8659", "Polynesian outrigger canoes; wrong culture"),
  ("Japanese Warrior Man (IdaFaber, Fab)", "https://www.fab.com/listings/b114f0de-4dbd-4367-83a4-01035ec84f47", "Good quality, but an Edo ronin look (kasa, scarf)"),
  ("Stylized Warriors (Selkie, Fab)", "https://www.fab.com/listings/dcaaeae7-639a-4b94-bf75-17bac9ae2acf", "Chibi/stylized look"),
  ("Low Poly Samurai Complete Pack (tt-3D, Fab)", "https://www.fab.com/listings/3bb4ea45-8719-48c2-bbd3-42c543b04cf4", "~600 tris per character; listing flags AI generation"),
  ("Samurai Light Ashigaru Cavalry Women Package (Gllow3D, Fab)", "https://www.fab.com/listings/8afb7db2-1c44-42b4-804a-1e84fddf2b39", "Hero image is a marketing poster that doesn't show the shipped models, so accuracy can't be checked"),
]

GAPS = [
  ("Aztec jaguar warrior, eagle warrior and commoner in *ichcahuipilli*", "One commission: a single Mexica body and rig with three costumes (jaguar suit, eagle suit with *cuauhtli* helmet, quilted cotton armour). References: Codex Mendoza, Florentine Codex. Props from the Aztec Weapon Pack."),
  ("Aztec *acalli* war canoe", "Model a flat-bottomed dugout in-house (~2k tris). Shields from the Weapon Pack; reuse the Pawn as paddlers."),
  ("Aztec tlatoani regalia", "Custom pointed turquoise diadem, feathered cloak and staff on the Aztec Priest base."),
  ("Mongol shaman", "Commission a plain, dignified costume (deel, felt cap, frame drum) on the Mongol base."),
  ("Japanese *sōhei*", "Commission robes and the *kesa-zukin* cowl on the samurai base; add *naginata* and *geta*."),
  ("Small custom props", "Crown, banner staff, illuminated book, bill, lance, *tug* finial, hooked lance, *urga*, *tlemaitl* censer, *gunbai*, *yumi*, *kura* saddle and *abumi* stirrups, Mongol saddle, frame drum. Each is a quick model."),
  ("Original art", "Three-lions heraldry, invented *mon*, codex-style glyphs, Lombardic letters. Original designs per the IP rules."),
  ("Custom moves", "Banner plant, sword dub, fan snap, censer swing, frame drum, *urga* lasso, *tug* raise, *iai* draw-cut, wing sweep. Capture with Move One, or a mocap session."),
  ("Recordings", "*Horagai* conch (no library found), frame drum, war cries. Record or license with performer credit."),
  ("AI image-to-3D (optional)", "Rodin, Tripo and Meshy lead the 2026 comparisons for blocking out gap pieces from period references. Treat output as a draft: retopologise, rig and check accuracy. Confirm each tool's commercial terms."),
]
