using System;
using System.Collections.Generic;
using UnityEngine;

namespace ChessVR.Clips
{
    [Serializable]
    public class MotionSettings
    {
        public BaseBehaviourType behaviour = BaseBehaviourType.KingStride;

        [Tooltip("KingStride: metres per footstep. Step count = distance / stepLength (at least 1).")]
        public float stepLength = 0.016f;

        [Tooltip("KingStride: how far the piece rises on each step, in metres.")]
        public float bobHeight = 0.006f;

        [Tooltip("Turn to face the direction of travel, then turn back during the settle.")]
        public bool turnToFace;

        [Tooltip("RookSlide: lane offset in squares, in the piece's own frame (x = right, y = forward). Used to go round other pieces, e.g. when castling.")]
        public Vector2 laneOffsetSquares;

        [Tooltip("RookSlide: relative lengths of the out / along / back-in parts of the lane.")]
        public Vector3 laneSegments = new Vector3(0.27f, 0.46f, 0.27f);
    }

    /// <summary>
    /// One civ × piece × variant clip (docs/piece-clips/README.md §5, layer 3). It points at a base behaviour and
    /// lists the beat steps for Full and Quick modes. Neutral mode never uses the steps.
    /// </summary>
    [CreateAssetMenu(menuName = "ChessVR/Clip Record", fileName = "ClipRecord")]
    public sealed class ClipRecord : ScriptableObject
    {
        const float Eps = 0.0005f;

        [Tooltip("civ.piece.variant, e.g. aztecs.king.move")] public string id;
        public string civ;
        public PieceType piece;
        public ClipVariant variant;

        public MotionSettings mover = new MotionSettings();

        [Tooltip("Castling: the rook moves too.")] public bool hasPartner;
        public MotionSettings partner = new MotionSettings { behaviour = BaseBehaviourType.RookSlide };

        [Header("Capture")]
        public bool victimDefeatBeat = true;
        [Tooltip("Seconds (Full mode) the captured piece takes to kneel and fade, from the start of the settle.")]
        public float victimDefeatDuration = 0.6f;
        [Tooltip("Metres short of the target where travel stops, so the attacker waits beside the victim. 0 = travel all the way.")]
        public float stopShortDistance;
        [Tooltip("Seconds into the settle (Full mode) when the attacker takes the last step onto the square.")]
        public float stopShortFinishStart = 0.6f;
        public float stopShortFinishDuration = 0.4f;

        [Header("Steps (start times are seconds from the start of each step's beat)")]
        [SerializeReference] public List<BeatStep> fullSteps = new List<BeatStep>();
        [SerializeReference] public List<BeatStep> quickSteps = new List<BeatStep>();

        static readonly List<BeatStep> NoSteps = new List<BeatStep>();

        public IReadOnlyList<BeatStep> StepsFor(EffectiveMode mode) => mode switch
        {
            EffectiveMode.Full => fullSteps,
            EffectiveMode.Quick => quickSteps,
            _ => NoSteps,
        };

        /// <summary>Checks the record against the timing rules. Adds a message for each problem.</summary>
        public bool Validate(List<string> errors)
        {
            int before = errors.Count;
            if (string.IsNullOrWhiteSpace(id)) errors.Add("id is empty");

            ValidateSteps(fullSteps, ClipTiming.Full, "Full", errors);
            ValidateSteps(quickSteps, ClipTiming.Quick, "Quick", errors);

            if (victimDefeatDuration < 0f || victimDefeatDuration > ClipTiming.Full.Settle + Eps)
                errors.Add($"victimDefeatDuration {victimDefeatDuration}s must fit in the settle beat ({ClipTiming.Full.Settle}s)");
            if (stopShortDistance < 0f) errors.Add("stopShortDistance is negative");
            if (stopShortDistance > 0f)
            {
                if (stopShortFinishStart + stopShortFinishDuration > ClipTiming.Full.Settle + Eps)
                    errors.Add("the attacker's last step ends after the settle beat");
                if (victimDefeatBeat && stopShortFinishStart + Eps < victimDefeatDuration)
                    errors.Add("the attacker steps onto the square before the captured piece has gone");
            }

            foreach (var list in new[] { fullSteps, quickSteps })
            {
                if (list == null) continue;
                foreach (var s in list)
                {
                    if (s != null && s.target == PieceRole.Partner && !hasPartner)
                        errors.Add($"{s.Describe()} targets the partner, but the record has no partner");
                }
            }

            return errors.Count == before;
        }

        static void ValidateSteps(List<BeatStep> steps, BeatTimes times, string label, List<string> errors)
        {
            if (steps == null) return;
            for (int i = 0; i < steps.Count; i++)
            {
                BeatStep s = steps[i];
                if (s == null)
                {
                    errors.Add($"{label} step {i} is empty");
                    continue;
                }

                float len = times.Length(s.beat);
                float beatStart = times.Start(s.beat);
                if (len <= 0f)
                    errors.Add($"{label} step {i} ({s.Describe()}) is on the {s.beat} beat, which has no time in {label} mode");
                else if (s.start < 0f || s.start >= len)
                    errors.Add($"{label} step {i} ({s.Describe()}) starts at {s.start:0.00}s, outside its {s.beat} beat (0–{len:0.00}s)");

                float end = beatStart + s.start + s.duration;
                if (end > times.Total + Eps)
                    errors.Add($"{label} step {i} ({s.Describe()}) ends at {end:0.00}s, after the clip ends ({times.Total:0.00}s)");

                s.Validate(label, i, errors);
            }
        }

#if UNITY_EDITOR
        void OnValidate()
        {
            var errors = new List<string>();
            if (!Validate(errors))
                foreach (string e in errors) Debug.LogWarning($"[{name}] {e}", this);
        }
#endif
    }
}
