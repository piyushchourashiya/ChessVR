using System.Collections.Generic;
using UnityEngine;

namespace ChessVR.Clips
{
    /// <summary>
    /// One move to show. The game commits the move to its board state *before* asking for the clip; the clip is
    /// only presentation (docs/piece-clips/README.md §1).
    /// </summary>
    public sealed class ClipRequest
    {
        /// <summary>Null means there's no civ clip for this move, so it always plays Neutral.</summary>
        public ClipRecord record;
        public EffectiveMode mode = EffectiveMode.Full;

        public Transform mover;
        public Vector3 from;
        public Vector3 to;

        /// <summary>Castling: the rook.</summary>
        public Transform partner;
        public Vector3 partnerFrom;
        public Vector3 partnerTo;

        /// <summary>The captured piece, if any. It's hidden when the clip ends.</summary>
        public Transform victim;

        public float squareSize = 0.08f;

        /// <summary>Shown in reports when there's no record, e.g. "opponent.pawn.move".</summary>
        public string label;

        public string Id => record != null ? record.id : (string.IsNullOrEmpty(label) ? "neutral" : label);
    }

    /// <summary>Makes the visual effects for <see cref="VfxStep"/>s. The greybox implements it with primitives.</summary>
    public interface IClipVfx
    {
        /// <param name="lane">For <see cref="VfxAnchor.PartnerLane"/>: points along the partner's path. Otherwise null.</param>
        /// <param name="container">Parent for the effect, so it's cleaned up with the player.</param>
        GameObject Spawn(VfxStep step, Vector3 position, IReadOnlyList<Vector3> lane, Vector3 up, Transform container);
    }
}
