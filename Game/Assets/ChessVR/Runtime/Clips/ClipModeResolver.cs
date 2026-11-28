namespace ChessVR.Clips
{
    /// <summary>
    /// Combines the game-level <c>clipsEnabled</c> flag with the player's <see cref="ClipMode"/>
    /// (docs/piece-clips/README.md §2). The game flag always wins.
    /// </summary>
    public static class ClipModeResolver
    {
        public static EffectiveMode Resolve(bool clipsEnabled, ClipMode playerMode)
        {
            if (!clipsEnabled) return EffectiveMode.Neutral;
            switch (playerMode)
            {
                case ClipMode.Off: return EffectiveMode.Neutral;
                case ClipMode.Quick: return EffectiveMode.Quick;
                default: return EffectiveMode.Full;
            }
        }
    }
}
