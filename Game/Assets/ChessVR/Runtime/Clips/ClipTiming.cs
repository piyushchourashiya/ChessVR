using UnityEngine;

namespace ChessVR.Clips
{
    /// <summary>Beat lengths for one mode, in seconds.</summary>
    public readonly struct BeatTimes
    {
        public readonly float Windup;
        public readonly float Travel;
        public readonly float Settle;

        public BeatTimes(float windup, float travel, float settle)
        {
            Windup = windup;
            Travel = travel;
            Settle = settle;
        }

        public float Total => Windup + Travel + Settle;

        public float Length(Beat beat) => beat switch
        {
            Beat.Windup => Windup,
            Beat.Travel => Travel,
            _ => Settle,
        };

        public float Start(Beat beat) => beat switch
        {
            Beat.Windup => 0f,
            Beat.Travel => Windup,
            _ => Windup + Travel,
        };
    }

    /// <summary>Fixed timing from docs/piece-clips/README.md §1–2.</summary>
    public static class ClipTiming
    {
        public static readonly BeatTimes Full = new BeatTimes(1f, 3f, 1f);
        public static readonly BeatTimes Quick = new BeatTimes(0f, 1f, 0.5f);
        public static readonly BeatTimes Neutral = new BeatTimes(0f, 0.4f, 0f);

        /// <summary>How long an interrupted clip takes to snap to its final pose.</summary>
        public const float InterruptDuration = 0.15f;
        /// <summary>The README's limit for the snap.</summary>
        public const float InterruptMax = 0.2f;
        public const float AudioFade = 0.1f;
        /// <summary>A footstep that lands just after a footfall sound's window still counts (frame timing).</summary>
        public const float FootfallTolerance = 0.1f;

        public static BeatTimes For(EffectiveMode mode) => mode switch
        {
            EffectiveMode.Full => Full,
            EffectiveMode.Quick => Quick,
            _ => Neutral,
        };

        /// <summary>Settle length in this mode relative to Full. Used to scale timings that are authored for Full.</summary>
        public static float SettleScale(EffectiveMode mode) => Full.Settle > 0f ? For(mode).Settle / Full.Settle : 0f;
    }

    public static class Ease
    {
        public static float Smooth(float x)
        {
            x = Mathf.Clamp01(x);
            return x * x * (3f - 2f * x);
        }
    }

    public static class Envelopes
    {
        /// <summary>Rises over <paramref name="ease"/> seconds, holds, and falls back to 0 by the end.</summary>
        public static float Pulse(float t, float duration, float ease)
        {
            if (duration <= 0f) return 0f;
            ease = Mathf.Clamp(ease, 0.0001f, duration * 0.5f);
            float rise = Ease.Smooth(t / ease);
            float fall = Ease.Smooth((duration - t) / ease);
            return Mathf.Min(rise, fall);
        }

        /// <summary>A sine sway that fades in and out with a pulse envelope.</summary>
        public static float Sway(float t, float duration, float ease, float cycles)
        {
            if (duration <= 0f) return 0f;
            return Pulse(t, duration, ease) * Mathf.Sin(2f * Mathf.PI * cycles * t / duration);
        }
    }
}
