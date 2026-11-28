using ChessVR.Clips;
using UnityEngine;

namespace ChessVR.Greybox
{
    /// <summary>
    /// The three Aztec King clips from docs/piece-clips/pilot/aztecs.md (`aztecs.king`), as data.
    /// The editor menu saves them as assets; tests and the bench can also build them in memory.
    /// Times are seconds from the start of each step's beat. Full: wind-up 1 s, travel 3 s, settle 1 s.
    /// Quick: travel 1 s, settle 0.5 s (no wind-up).
    /// </summary>
    public static class AztecKingRecords
    {
        public const string MoveId = "aztecs.king.move";
        public const string CaptureId = "aztecs.king.capture";
        public const string SpecialId = "aztecs.king.special";

        public static ClipRecord[] CreateAll() => new[] { CreateMove(), CreateCapture(), CreateSpecial() };

        /// <summary>Conch blast, cloak lifts, a stately walk with shell rattles, the diadem glints, three drum beats.</summary>
        public static ClipRecord CreateMove()
        {
            ClipRecord r = New(MoveId, ClipVariant.Move);
            r.mover = KingMotion(stepLength: 0.016f);

            r.fullSteps.Add(Sfx(Beat.Windup, 0f, "conch", 0.9f, duration: 1f));
            r.fullSteps.Add(Pose(Beat.Windup, 0.05f, 1.6f, "Cloak", new Vector3(25f, 0f, 0f), ease: 0.4f));
            r.fullSteps.Add(Fx(Beat.Windup, 0.15f, 1.2f, VfxType.FeatherBurst, VfxAnchor.MoverCurrent, 10));
            r.fullSteps.Add(Sfx(Beat.Windup, 0.15f, "rustle", 0.5f, duration: 0.45f));
            r.fullSteps.Add(Sway(Beat.Travel, 0f, 3f, "Cloak", new Vector3(6f, 0f, 0f), cycles: 3f, ease: 0.4f));
            r.fullSteps.Add(Footsteps(Beat.Travel, 0f, 3.2f, "rattle", 0.6f));
            r.fullSteps.Add(Glow(Beat.Settle, 0f, 0.9f, "Diadem", DiademGlow));
            r.fullSteps.Add(Fx(Beat.Settle, 0f, 0.6f, VfxType.MosaicRing, VfxAnchor.MoverTo));
            r.fullSteps.Add(Sfx(Beat.Settle, 0f, "drum_hi"));
            r.fullSteps.Add(Sfx(Beat.Settle, 0.25f, "drum_lo"));
            r.fullSteps.Add(Sfx(Beat.Settle, 0.5f, "drum_hi"));

            r.quickSteps.Add(Footsteps(Beat.Travel, 0f, 1f, "rattle", 0.5f));
            r.quickSteps.Add(Glow(Beat.Settle, 0f, 0.45f, "Diadem", DiademGlow));
            r.quickSteps.Add(Fx(Beat.Settle, 0f, 0.45f, VfxType.MosaicRing, VfxAnchor.MoverTo));
            r.quickSteps.Add(Sfx(Beat.Settle, 0f, "drum_hi"));
            return r;
        }

        /// <summary>
        /// The ruler points his staff and advances to stand beside the piece. In the settle it kneels as a captive
        /// and fades (0–0.6 s), then he takes the square (0.6–1.0 s).
        /// </summary>
        public static ClipRecord CreateCapture()
        {
            ClipRecord r = New(CaptureId, ClipVariant.Capture);
            r.mover = KingMotion(stepLength: 0.016f);
            r.victimDefeatBeat = true;
            r.victimDefeatDuration = 0.6f;
            // Stop with the two bases just apart: 2 × base radius + 0.8 cm.
            r.stopShortDistance = AztecPieces.BaseRadius * 2f + 0.008f;
            r.stopShortFinishStart = 0.6f;
            r.stopShortFinishDuration = 0.4f;

            r.fullSteps.Add(Sfx(Beat.Windup, 0f, "conch", 0.9f, duration: 1f));
            r.fullSteps.Add(Pose(Beat.Windup, 0.1f, 4.4f, "Staff", new Vector3(60f, 0f, 0f), ease: 0.45f, faceMove: true));
            r.fullSteps.Add(Sfx(Beat.Windup, 0.1f, "rustle", 0.5f, duration: 0.45f));
            r.fullSteps.Add(Sway(Beat.Travel, 0f, 3f, "Cloak", new Vector3(5f, 0f, 0f), cycles: 1.5f, ease: 0.5f));
            r.fullSteps.Add(Footsteps(Beat.Travel, 0f, 3.2f, "rattle", 0.6f));
            r.fullSteps.Add(Fx(Beat.Settle, 0f, 0.5f, VfxType.DustPuff, VfxAnchor.MoverTo, 8));
            r.fullSteps.Add(Footsteps(Beat.Settle, 0.5f, 0.5f, "rattle", 0.6f));
            r.fullSteps.Add(Fx(Beat.Settle, 0.55f, 0.45f, VfxType.MosaicRing, VfxAnchor.MoverTo));
            r.fullSteps.Add(Sfx(Beat.Settle, 0.6f, "drum_lo"));

            r.quickSteps.Add(Pose(Beat.Travel, 0f, 1.4f, "Staff", new Vector3(60f, 0f, 0f), ease: 0.2f, faceMove: true));
            r.quickSteps.Add(Footsteps(Beat.Travel, 0f, 1f, "rattle", 0.5f));
            r.quickSteps.Add(Fx(Beat.Settle, 0.3f, 0.2f, VfxType.MosaicRing, VfxAnchor.MoverTo));
            r.quickSteps.Add(Sfx(Beat.Settle, 0.3f, "drum_lo", duration: 0.2f));
            return r;
        }

        /// <summary>
        /// Castling, e1→g1 with the war canoe h1→f1. The canoe raises its paddles and glides round the king on a lane of
        /// shimmering water at the board's edge. Then staff and shields lift together, with a five-beat drum flourish.
        /// </summary>
        public static ClipRecord CreateSpecial()
        {
            ClipRecord r = New(SpecialId, ClipVariant.Special);
            r.mover = KingMotion(stepLength: 0.027f); // longer, slower steps over the 2-square walk
            r.hasPartner = true;
            r.partner = new MotionSettings
            {
                behaviour = BaseBehaviourType.RookSlide,
                // 0.875 squares (7 cm) towards its own edge, so it clears the king (bases need 5.2 cm).
                laneOffsetSquares = new Vector2(0f, -0.875f),
                laneSegments = new Vector3(0.27f, 0.46f, 0.27f),
            };

            r.fullSteps.Add(Sfx(Beat.Windup, 0f, "conch_full", 1f, duration: 1f));
            r.fullSteps.Add(Pose(Beat.Windup, 0f, 3.6f, "Paddles", new Vector3(40f, 0f, 0f), ease: 0.4f, target: PieceRole.Partner));
            r.fullSteps.Add(Fx(Beat.Windup, 0.1f, 3.9f, VfxType.WaterLane, VfxAnchor.PartnerLane));
            r.fullSteps.Add(Sfx(Beat.Windup, 0.3f, "splash", 0.6f, PieceRole.Partner, 0.4f));
            r.fullSteps.Add(Sway(Beat.Travel, 0f, 3f, "Cloak", new Vector3(6f, 0f, 0f), cycles: 3f, ease: 0.4f));
            r.fullSteps.Add(Footsteps(Beat.Travel, 0f, 3.2f, "rattle", 0.6f));
            r.fullSteps.Add(Sfx(Beat.Travel, 0.4f, "splash", 0.45f, PieceRole.Partner, 0.4f));
            r.fullSteps.Add(Sfx(Beat.Travel, 1.4f, "splash", 0.45f, PieceRole.Partner, 0.4f));
            r.fullSteps.Add(Sfx(Beat.Travel, 2.4f, "splash", 0.45f, PieceRole.Partner, 0.4f));
            r.fullSteps.Add(Pose(Beat.Settle, 0f, 1f, "Staff", new Vector3(-20f, 0f, 0f), ease: 0.25f, position: new Vector3(0f, 0.02f, 0f)));
            r.fullSteps.Add(Pose(Beat.Settle, 0f, 1f, "Shields", new Vector3(-15f, 0f, 0f), ease: 0.25f, position: new Vector3(0f, 0.012f, 0f), target: PieceRole.Partner));
            r.fullSteps.Add(Fx(Beat.Settle, 0f, 0.6f, VfxType.MosaicRing, VfxAnchor.MoverTo));
            r.fullSteps.Add(Fx(Beat.Settle, 0.05f, 0.9f, VfxType.FeatherBurst, VfxAnchor.MoverTo, 8));
            r.fullSteps.Add(Fx(Beat.Settle, 0.05f, 0.9f, VfxType.FeatherBurst, VfxAnchor.PartnerTo, 8));
            r.fullSteps.Add(Sfx(Beat.Settle, 0f, "drum_hi"));
            r.fullSteps.Add(Sfx(Beat.Settle, 0.15f, "drum_lo"));
            r.fullSteps.Add(Sfx(Beat.Settle, 0.3f, "drum_hi"));
            r.fullSteps.Add(Sfx(Beat.Settle, 0.45f, "drum_lo"));
            r.fullSteps.Add(Sfx(Beat.Settle, 0.6f, "drum_hi"));

            r.quickSteps.Add(Pose(Beat.Travel, 0f, 1f, "Paddles", new Vector3(40f, 0f, 0f), ease: 0.2f, target: PieceRole.Partner));
            r.quickSteps.Add(Fx(Beat.Travel, 0f, 1f, VfxType.WaterLane, VfxAnchor.PartnerLane));
            r.quickSteps.Add(Footsteps(Beat.Travel, 0f, 1f, "rattle", 0.5f));
            r.quickSteps.Add(Pose(Beat.Settle, 0f, 0.5f, "Staff", new Vector3(-20f, 0f, 0f), ease: 0.15f, position: new Vector3(0f, 0.02f, 0f)));
            r.quickSteps.Add(Pose(Beat.Settle, 0f, 0.5f, "Shields", new Vector3(-15f, 0f, 0f), ease: 0.15f, position: new Vector3(0f, 0.012f, 0f), target: PieceRole.Partner));
            r.quickSteps.Add(Fx(Beat.Settle, 0f, 0.45f, VfxType.MosaicRing, VfxAnchor.MoverTo));
            r.quickSteps.Add(Sfx(Beat.Settle, 0f, "drum_hi"));
            return r;
        }

        // ---- builders ----

        static readonly Color DiademGlow = Prim.Hex("#8FFFF0");
        static readonly Color WaterA = Prim.Hex("#6FD3E0");
        static readonly Color WaterB = Prim.Hex("#3FB6C9");
        static readonly Color DustA = Prim.Hex("#B9A88C");
        static readonly Color DustB = Prim.Hex("#8C7B62");

        static ClipRecord New(string id, ClipVariant variant)
        {
            var r = ScriptableObject.CreateInstance<ClipRecord>();
            r.name = id;
            r.id = id;
            r.civ = "aztecs";
            r.piece = PieceType.King;
            r.variant = variant;
            return r;
        }

        static MotionSettings KingMotion(float stepLength) => new MotionSettings
        {
            behaviour = BaseBehaviourType.KingStride,
            stepLength = stepLength,
            bobHeight = 0.006f,
            turnToFace = true,
        };

        static SfxStep Sfx(Beat beat, float start, string sound, float volume = 1f, PieceRole target = PieceRole.Mover, float duration = 0.3f) =>
            new SfxStep { beat = beat, start = start, duration = duration, sound = sound, volume = volume, target = target };

        static SfxStep Footsteps(Beat beat, float start, float duration, string sound, float volume) =>
            new SfxStep { beat = beat, start = start, duration = duration, sound = sound, volume = volume, trigger = SfxTrigger.Footfall };

        static PoseStep Pose(Beat beat, float start, float duration, string part, Vector3 rotation, float ease = 0.25f,
            Vector3 position = default, PieceRole target = PieceRole.Mover, bool faceMove = false) =>
            new PoseStep
            {
                beat = beat, start = start, duration = duration, part = part, rotation = rotation, position = position,
                ease = ease, target = target, faceMoveDirection = faceMove, shape = PoseShape.Pulse,
            };

        static PoseStep Sway(Beat beat, float start, float duration, string part, Vector3 rotation, float cycles, float ease) =>
            new PoseStep
            {
                beat = beat, start = start, duration = duration, part = part, rotation = rotation,
                cycles = cycles, ease = ease, shape = PoseShape.Sway,
            };

        static GlowStep Glow(Beat beat, float start, float duration, string part, Color color) =>
            new GlowStep { beat = beat, start = start, duration = duration, part = part, color = color, ease = 0.25f };

        static VfxStep Fx(Beat beat, float start, float duration, VfxType type, VfxAnchor anchor, int count = 10)
        {
            var s = new VfxStep { beat = beat, start = start, duration = duration, effect = type, anchor = anchor, count = count };
            switch (type)
            {
                case VfxType.FeatherBurst:
                    s.colorA = AztecPieces.Quetzal; s.colorB = AztecPieces.Turquoise; s.colorC = AztecPieces.Cochineal;
                    break;
                case VfxType.MosaicRing:
                    s.colorA = AztecPieces.Turquoise; s.colorB = AztecPieces.BrightTurquoise; s.colorC = AztecPieces.Gold;
                    break;
                case VfxType.WaterLane:
                    s.colorA = WaterA; s.colorB = WaterB; s.colorC = WaterA;
                    break;
                case VfxType.DustPuff:
                    s.colorA = DustA; s.colorB = DustB; s.colorC = DustA;
                    break;
            }
            return s;
        }
    }
}
