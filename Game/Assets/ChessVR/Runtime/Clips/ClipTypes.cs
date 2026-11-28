namespace ChessVR.Clips
{
    public enum PieceType { Pawn, Knight, Bishop, Rook, Queen, King }

    /// <summary>Which of a piece's three clips plays (docs/piece-clips/README.md §3).</summary>
    public enum ClipVariant { Move, Capture, Special }

    /// <summary>The player's own setting (README §2).</summary>
    public enum ClipMode { Full, Quick, Off }

    /// <summary>What actually plays once the game-level flag and the player's setting are combined.</summary>
    public enum EffectiveMode { Full, Quick, Neutral }

    public enum Beat { Windup, Travel, Settle }

    /// <summary>The pieces a clip can animate: the moving piece, the castling partner, and a captured piece.</summary>
    public enum PieceRole { Mover, Partner, Victim }

    /// <summary>
    /// Shared motion grammar per piece type (README §5). Only the behaviours the Aztec King greybox needs are
    /// implemented so far; Glide is the fallback. pawn.step, knight.leap, bishop.glide and queen.surge come later.
    /// </summary>
    public enum BaseBehaviourType { KingStride, RookSlide, Glide }

    public enum PoseShape { Pulse, Sway }

    public enum SfxTrigger { AtStart, Footfall }

    public enum VfxType { FeatherBurst, MosaicRing, DustPuff, WaterLane }

    public enum VfxAnchor { MoverCurrent, MoverFrom, MoverTo, PartnerCurrent, PartnerTo, PartnerLane }

    /// <summary>Sent by <see cref="ClipPlayer"/> when a clip ends.</summary>
    public struct ClipReport
    {
        public string id;
        public EffectiveMode mode;
        /// <summary>Clip length for this mode, in seconds.</summary>
        public float expected;
        /// <summary>Game time from Play() to the end of the clip.</summary>
        public float measured;
        /// <summary>True if a newer move cut this clip short (README §1, "Never blocking").</summary>
        public bool interrupted;
        /// <summary>True if the clip was stopped with CancelAll (e.g. a bench reset). Not an interrupt.</summary>
        public bool cancelled;
        /// <summary>How long the snap to the final pose took, for interrupted clips.</summary>
        public float interruptDuration;
    }
}
