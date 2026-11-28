using UnityEngine;

namespace ChessVR.Clips
{
    /// <summary>Everything a base behaviour needs to work out a piece's path.</summary>
    public struct PathContext
    {
        public Vector3 from;
        public Vector3 to;
        public Vector3 up;
        /// <summary>The piece's facing at the start of the clip, flattened onto the board.</summary>
        public Vector3 forward;
        public Vector3 right;
        public float squareSize;
        public MotionSettings settings;

        public float Distance => Vector3.Distance(from, to);
    }

    /// <summary>The shared motion grammar for one piece type (docs/piece-clips/README.md §5, layer 1).</summary>
    public interface IBaseBehaviour
    {
        /// <summary>Position along the travel beat. <paramref name="u"/> goes from 0 to 1.</summary>
        Vector3 Evaluate(in PathContext path, float u);

        /// <summary>Footsteps over the whole path. Footfall k happens at u = k / count. 0 = no footsteps.</summary>
        int StepCount(in PathContext path);
    }

    public static class BaseBehaviours
    {
        static readonly KingStride King = new KingStride();
        static readonly RookSlide Rook = new RookSlide();
        static readonly Glide DefaultGlide = new Glide(0.01f);
        static readonly Glide NeutralLift = new Glide(0.015f);

        public static IBaseBehaviour Get(BaseBehaviourType type) => type switch
        {
            BaseBehaviourType.KingStride => King,
            BaseBehaviourType.RookSlide => Rook,
            _ => DefaultGlide,
        };

        /// <summary>
        /// Neutral mode: a plain lift-slide-drop (README §2). A piece that needs a lane to get round another piece,
        /// like the castling rook, still takes its lane.
        /// </summary>
        public static IBaseBehaviour Neutral(MotionSettings settings) =>
            settings != null && settings.laneOffsetSquares.sqrMagnitude > 1e-6f ? Rook : (IBaseBehaviour)NeutralLift;
    }

    /// <summary>king.stride: a measured walk with a small rise on each step.</summary>
    public sealed class KingStride : IBaseBehaviour
    {
        public int StepCount(in PathContext path)
        {
            float stepLength = path.settings != null ? Mathf.Max(0.001f, path.settings.stepLength) : 0.016f;
            return Mathf.Max(1, Mathf.RoundToInt(path.Distance / stepLength));
        }

        public Vector3 Evaluate(in PathContext path, float u)
        {
            u = Mathf.Clamp01(u);
            int steps = StepCount(path);
            float bobHeight = path.settings != null ? path.settings.bobHeight : 0.006f;
            float bob = bobHeight * Mathf.Abs(Mathf.Sin(Mathf.PI * steps * u));
            return Vector3.Lerp(path.from, path.to, u) + path.up * bob;
        }
    }

    /// <summary>
    /// rook.slide: heavy, eased, grounded movement. With a lane offset it goes out to the side, along, and back in,
    /// so it can pass another piece (castling).
    /// </summary>
    public sealed class RookSlide : IBaseBehaviour
    {
        public int StepCount(in PathContext path) => 0;

        public Vector3 Evaluate(in PathContext path, float u)
        {
            u = Mathf.Clamp01(u);
            Vector2 lane = path.settings != null ? path.settings.laneOffsetSquares : Vector2.zero;
            if (lane.sqrMagnitude < 1e-6f) return Vector3.Lerp(path.from, path.to, Ease.Smooth(u));

            Vector3 offset = (path.right * lane.x + path.forward * lane.y) * path.squareSize;
            Vector3 a = path.from;
            Vector3 b = path.from + offset;
            Vector3 c = path.to + offset;
            Vector3 d = path.to;

            Vector3 seg = path.settings.laneSegments;
            float total = seg.x + seg.y + seg.z;
            if (total <= 0f)
            {
                seg = new Vector3(0.27f, 0.46f, 0.27f);
                total = 1f;
            }
            float s1 = Mathf.Max(1e-4f, seg.x / total);
            float s2 = Mathf.Min(1f - 1e-4f, (seg.x + seg.y) / total);

            if (u < s1) return Vector3.Lerp(a, b, Ease.Smooth(u / s1));
            if (u < s2) return Vector3.Lerp(b, c, Ease.Smooth((u - s1) / Mathf.Max(1e-4f, s2 - s1)));
            return Vector3.Lerp(c, d, Ease.Smooth((u - s2) / Mathf.Max(1e-4f, 1f - s2)));
        }
    }

    /// <summary>A smooth glide with a small lift. The fallback, and the Neutral move.</summary>
    public sealed class Glide : IBaseBehaviour
    {
        readonly float lift;

        public Glide(float lift) => this.lift = lift;

        public int StepCount(in PathContext path) => 0;

        public Vector3 Evaluate(in PathContext path, float u)
        {
            u = Mathf.Clamp01(u);
            return Vector3.Lerp(path.from, path.to, Ease.Smooth(u)) + path.up * (lift * Mathf.Sin(Mathf.PI * u));
        }
    }
}
