# Research log (26 Nov 2026)

## Platform / budget
- Meta: Quest 3 target <200 draw calls, <1.5M tris/frame (search summary citing device comparison page; fetched page dated 2026-10-23 did NOT show these numbers -> verify on unity-perf page). 72 Hz min, 90 recommended.
- Tooling limits: curl to store APIs denied by permission classifier. Use WebSearch + web-fetch agent. Unity Asset Store pages are JS-rendered: description/specs don't come through in fetch.

## Shared: horse / riding
- Malbers "Horse AnimSet Pro (Riding System)" — assetstore 79902. v4.5.3c, 9 Nov 2026. $37.49 (sale, from $74.99). Unity 6000.0.79, Built-in/URP/HDRP. Standard Unity EULA (Extension Asset). 397.9 MB. 328 reviews. Search snippet: 80+ horse clips, 132 rider clips, bow combat system (verify).
- MotionCapify "Horse Anim Set" — assetstore 308646. v2.0, 15 Feb 2026, $9.99. Built-in/URP/HDRP.
- CGTrader "Adam Knight Horseman" — low-poly animated mounted knight, riding walk/trot/gallop, Unity + UE files, $60 on Unity Asset Store (verify).

## Britons candidates
- King: Fab "Medieval King" (realistic? 4K PBR, ~25k verts, Blender rig) 06289579-2b61-420f-adfd-0de865649a96 (verify). UE Marketplace "European Knight 02" — 14th c. European knight, customisable (verify Fab licence).
- Queen (longbowman): no period-specific rigged game asset. Fab "Realistic Archer Character with Bow – Rigged" 753d5acc-... (generic). CGTrader "Realistic medieval ranged weapons" (includes English longbow, rigged).
- Rook: TurboSquid "Medieval Towers Pack - 5 Low Poly Game Ready Towers with LODs" 2636565 (round tower + gate tower with portcullis; 13,441 tris total LOD0).
- Bishop: CGTrader "Medieval Monk" ($30 rigged low-poly, Unity); CRAZYYZEDEX monks on Fab (brown robe -> Franciscan look; Benedictine needs black).
- Knight: "Adam Knight Horseman"; CGTrader "Knight Armored Horse Rig".
- Pawn: no rigged billman. CRAZYYZEDEX "Medieval Infantry Soldier Guard" (kettle hat, quilted gambeson, leather cuirass) + bill from CGTrader free "Medieval polearms part 1 - Billhook bardiche and halberd".

## Access notes
- Readable by web-fetch: Fab listings (server-rendered, media.fab.com images), Superhive, Daz3D, RenderHub, Sketchfab API JSON. Preview images can be fetched (harness saves) and viewed with Read.
- Blocked: CGTrader (HTTP 202 empty), TurboSquid (403), ArtStation (403), Unity Asset Store (JS; partial only).

## Visual checks done
- RenderHub "Mongol Warrior" (creation 3d models): looks good — Mongol hairstyle, lamellar, spiked helmet w/ aventail, wicker shield, sabre (wavy blade = fantasy). Lion-face chest discs = Yuan/Ming flavour. 12.7k tris char + parts, 4K PBR, rigged, FBX/Unity/UE. RenderHub licence = PERSONAL USE ONLY -> FAIL there. Same model on Unity Asset Store "Mongol" 151005 and CGTrader "mongol" and Fab "Mongol (set)" (UE4 skeleton) -> buy where commercial licence. Possibly AI-made images flag on RenderHub page (unconfirmed).
- Fab "Medieval King - Game Ready" (Adam Richard, free, 43k tris, 4K PBR, Blender rig): black/gold ornate full plate, 16th c. look -> FAIL accuracy for Britons. Licence field empty.
- Superhive "Medieval Japanese Samurai Rigged" (Albin BKB, $60, Royalty Free, 4K PBR UDIM, Blender 3.1, rigged, no anims; listing says "edo period"): laced do-maru, kabuto with crescent maedate, sleeveless jinbaori with quatrefoil pattern. Good daimyo base (has jinbaori). Very heavy (CGTrader twin says ~4M polys) -> retopo/bake.
- Daz "dForce Aztec Eagle Warrior Outfit for G8M" (Meshitup, $25.95 + Interactive License $50): Plains-style feather bonnet over eagle helmet + modern tunic/trousers -> FAIL (kit: no generic Native American headdress). Shield (crescent motifs, feather fringe) + macuahuitl OK as props.
- Sketchfab API works. aztec warrior search: Pigcraft "Aztec Eagle Knight" CC-BY 997k faces (sculpt); metingulgez "Aztec Warrior" CC-BY 925k; WOLF "Aztec Warrior" CC-BY 1.04M; Pwny Boy "Macuahuitl" CC-BY 2.3k faces; KAHS World "Macahuitl" 12k. klrxyz items = AI caption titles -> exclude. Game rips present with CC-BY labels (e.g. Indiana Jones) -> provenance check needed.

## Licence findings
- fab.com/cla summary: Standard License (Personal & Professional same scope) — "Use the assets with any compatible tools (usage is not limited to Unreal Engine)"; may commercially distribute Projects with assets incorporated; may not resell/redistribute standalone. Summary non-binding; full EULA governs.
- Legacy "UE Marketplace License" items (Epic Content License Agreement): usable in other engines unless designated "UE-Only Content" (Epic staff forum answers; official page 403). Many such items ship as UE projects only -> export FBX from Unreal Editor first.
- Fab prices displayed in INR to fetcher (JSON-LD currency INR). Need USD conversion with stated rate.

## Visual checks batch 2 (Fab)
- ALPER ISLER "Mongol Warrior" (UE Marketplace License; UE only; Unreal skeleton; customizable armour; bow animated, bowcase, quiver, saber, shield, spear) — lamellar w/ gold trim, trident-finial helmets, mirror discs. Good. INR 2767.
- A.S. 3Dmodels "Mongol (set)" (INR 5074; UE4 skeleton; 42k facets full / 20-25k assembled; 5 build options; 20 facial blendshapes; 1+7 demo anims; "based on historical costumes, not strictly historical") — very grounded: lamellar, aventail helmet w/ plume, fur collar, deel. BEST Mongol warrior base.
- Epaneshnikov Pavel "Mongol" (INR 2306; UE) = same model as RenderHub "creation 3d models" (12.7k tris). Commercial on Fab.
- Polyphoria "Mongol parametric Warrior" (INR 6920) & DarkMattersForge "MONGOL NOMAD A-E" (INR ~6000 each): MetaHuman clothing only, no body -> not Quest/Unity practical. NOMAD A = blue deel + Mongol hat (accurate civilian look).
- mr.Necturus "Adam Horseman Archer" (UE Marketplace License; char rig 72 bones, horse rig 41 bones; 3ds Max source; horse w/ mask, bridle, saddle, stirrups, skirt): European blond archers in mail+lamellar, recurve bow. Value = mounted archery animation set (~145-147 clips per CGTrader/Unity listing).
- CharacterCarl "Aztec Priest" (Carl-Christian Gehl; UE Marketplace License; INR 2306; Maya rig, Epic skeleton + extra joints; 2K textures; UE only): turquoise-mosaic headdress, blue feathers, nose/lip ornaments, beaded collar. High quality. -> Aztec KING base (tlatoani) and/or BISHOP base. CGTrader "Aztec Priest - Game Ready Model" $54.99 likely same artist.
- Dero3D "Aztec warrior" (INR 1199; low-poly; tags Inca/Mayan): bare torso, beaked mask, fantasy arm fins -> FAIL accuracy.
- rowanhopkins98 "Aztec Weapon Pack" (INR 249; PBR 1-4K; 11 melee + bow + atlatl + 2 shields + darts; bow 5 anims): chimalli with xicalcoliuhqui step-fret + feather fringe, macuahuitl with obsidian, tepoztopilli, atlatl -> ACCURATE props. PICK for Aztec weapons.
- MAZ-010 "Yari Ashigaru Set" (free; FBX/GLB/USDZ; low-poly; spears, jingasa, flags; Sengoku): props only.
- ggggahong "Samurai Bundle" (INR 11533; UE; MetaHuman/Mannequin compatible; modular): 3 high-end armours (red w/ menpo, black oni, green scale). Advanced; UE-only format.
- TalkingDrums "Samurai Warriors" (INR 2214; UE mannequin; customisable body+armour; NvCloth; 2 weapons; rating 4.0/9): 6 variants incl. simple helmets/okegawa-do (ashigaru-capable) and kuwagata/menpo samurai. Good accuracy. -> Japanese QUEEN + PAWN base.
- IdaFaber "Japanese Warrior Man" (INR 1661; 71.7k tris LOD0; 4K; Epic skel + ARKit): ronin in haori + kasa + scarf -> Edo/pop look; runner-up only.
