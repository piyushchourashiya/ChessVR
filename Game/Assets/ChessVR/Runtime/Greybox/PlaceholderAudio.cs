using System;
using System.Collections.Generic;
using UnityEngine;

namespace ChessVR.Greybox
{
    /// <summary>
    /// Placeholder sounds generated in code, so the greybox needs no audio files. To use a real (or CC0) sound,
    /// put it at Assets/ChessVR/Resources/ChessVR/Sounds/&lt;key&gt; and ClipSounds will pick it up instead.
    /// Keys: conch, conch_full, drum_hi, drum_lo, rattle, rustle, thunk, splash.
    /// </summary>
    public static class PlaceholderAudio
    {
        const int Rate = 44100;
        const double TwoPi = Math.PI * 2.0;

        public static readonly string[] Keys = { "conch", "conch_full", "drum_hi", "drum_lo", "rattle", "rustle", "thunk", "splash" };

        static readonly Dictionary<string, AudioClip> cache = new Dictionary<string, AudioClip>();

        public static AudioClip Get(string key)
        {
            if (string.IsNullOrEmpty(key)) return null;
            if (cache.TryGetValue(key, out AudioClip clip) && clip != null) return clip;

            float[] data = key switch
            {
                "conch" => Conch(0.95f, false),
                "conch_full" => Conch(1.0f, true),
                "drum_hi" => Drum(430f),
                "drum_lo" => Drum(310f),
                "rattle" => Rattle(),
                "rustle" => Rustle(),
                "thunk" => Thunk(),
                "splash" => Splash(),
                _ => null,
            };
            if (data == null)
            {
                Debug.LogWarning($"PlaceholderAudio: no sound called '{key}'.");
                return null;
            }

            clip = AudioClip.Create("placeholder_" + key, data.Length, 1, Rate, false);
            clip.SetData(data, 0);
            cache[key] = clip;
            return clip;
        }

        /// <summary>Conch-shell trumpet: a breathy horn tone that swells and glides up slightly.</summary>
        static float[] Conch(float seconds, bool full)
        {
            int n = (int)(seconds * Rate);
            var d = new float[n];
            var rng = new System.Random(11);
            double phase = 0;
            float noiseLp = 0f;
            const float f0 = 233.08f; // B♭3
            for (int i = 0; i < n; i++)
            {
                float t = i / (float)Rate;
                float attack = Mathf.Clamp01(t / 0.12f);
                float release = Mathf.Clamp01((seconds - t) / 0.3f);
                float env = attack * attack * (3f - 2f * attack) * release;
                float swell = full ? 0.75f + 0.25f * Mathf.Clamp01(t / 0.6f) : 1f;
                float f = f0 * (0.97f + 0.03f * Mathf.Clamp01(t / 0.15f)) * (1f + 0.004f * Mathf.Sin(2f * Mathf.PI * 5f * t));
                phase += TwoPi * f / Rate;
                if (phase > 2 * TwoPi) phase -= 2 * TwoPi; // keeps 1.5× harmonics continuous too
                float p = (float)phase;
                float s = Mathf.Sin(p) + 0.45f * Mathf.Sin(2f * p) + 0.2f * Mathf.Sin(3f * p) + 0.08f * Mathf.Sin(4f * p);
                if (full) s += 0.3f * Mathf.Sin(1.5f * p);
                float noise = (float)(rng.NextDouble() * 2.0 - 1.0);
                noiseLp += 0.08f * (noise - noiseLp);
                d[i] = (s * swell + noiseLp * 0.6f) * env;
            }
            return Normalise(d, 0.8f);
        }

        /// <summary>Two-tone slit drum (teponaztli): a short wooden knock with a quick pitch drop.</summary>
        static float[] Drum(float f0)
        {
            const float seconds = 0.3f;
            int n = (int)(seconds * Rate);
            var d = new float[n];
            var rng = new System.Random((int)f0);
            double phase = 0, phase2 = 0;
            for (int i = 0; i < n; i++)
            {
                float t = i / (float)Rate;
                float f = f0 * (1f + 0.08f * Mathf.Exp(-t / 0.02f));
                phase += TwoPi * f / Rate;
                phase2 += TwoPi * f * 2.71 / Rate;
                if (phase > TwoPi) phase -= TwoPi;
                if (phase2 > TwoPi) phase2 -= TwoPi;
                float body = Mathf.Sin((float)phase) * Mathf.Exp(-t / 0.07f);
                float knock = 0.35f * Mathf.Sin((float)phase2) * Mathf.Exp(-t / 0.018f);
                float click = (float)(rng.NextDouble() * 2.0 - 1.0) * 0.5f * Mathf.Exp(-t / 0.003f);
                d[i] = body + knock + click;
            }
            return Normalise(d, 0.8f);
        }

        /// <summary>Shell rattles worn at the ankles: a cluster of tiny bright clicks.</summary>
        static float[] Rattle()
        {
            const float seconds = 0.2f;
            int n = (int)(seconds * Rate);
            var d = new float[n];
            var rng = new System.Random(5);
            int clickLength = (int)(0.012f * Rate);
            for (int c = 0; c < 7; c++)
            {
                int start = (int)((float)rng.NextDouble() * 0.13f * Rate);
                for (int j = 0; j < clickLength && start + j < n; j++)
                {
                    float t = j / (float)Rate;
                    d[start + j] += (float)(rng.NextDouble() * 2.0 - 1.0) * Mathf.Exp(-t / 0.0035f);
                }
            }
            float prev = 0f;
            for (int i = 0; i < n; i++) // differentiate = brighter, like shell on shell
            {
                float x = d[i];
                d[i] = x - prev;
                prev = x;
            }
            return Normalise(d, 0.5f);
        }

        /// <summary>Soft feather/cloth rustle.</summary>
        static float[] Rustle()
        {
            const float seconds = 0.45f;
            int n = (int)(seconds * Rate);
            var d = new float[n];
            var rng = new System.Random(3);
            float lp = 0f;
            for (int i = 0; i < n; i++)
            {
                float t = i / (float)Rate;
                float noise = (float)(rng.NextDouble() * 2.0 - 1.0);
                lp += 0.12f * (noise - lp);
                float env = Mathf.Sin(Mathf.PI * t / seconds);
                d[i] = lp * env * env;
            }
            return Normalise(d, 0.35f);
        }

        /// <summary>The neutral move's generic sound: a piece set down on the board.</summary>
        static float[] Thunk()
        {
            const float seconds = 0.16f;
            int n = (int)(seconds * Rate);
            var d = new float[n];
            var rng = new System.Random(7);
            double phase = 0;
            for (int i = 0; i < n; i++)
            {
                float t = i / (float)Rate;
                float f = 150f - 40f * (t / seconds);
                phase += TwoPi * f / Rate;
                if (phase > TwoPi) phase -= TwoPi;
                float body = Mathf.Sin((float)phase) * Mathf.Exp(-t / 0.035f);
                float click = (float)(rng.NextDouble() * 2.0 - 1.0) * 0.4f * Mathf.Exp(-t / 0.002f);
                d[i] = body + click;
            }
            return Normalise(d, 0.7f);
        }

        /// <summary>A paddle stroke in water.</summary>
        static float[] Splash()
        {
            const float seconds = 0.4f;
            int n = (int)(seconds * Rate);
            var d = new float[n];
            var rng = new System.Random(9);
            float lp = 0f;
            for (int i = 0; i < n; i++)
            {
                float t = i / (float)Rate;
                float noise = (float)(rng.NextDouble() * 2.0 - 1.0);
                lp += 0.3f * (noise - lp);
                float env = (1f - Mathf.Exp(-t / 0.01f)) * Mathf.Exp(-t / 0.12f);
                d[i] = lp * env;
            }
            return Normalise(d, 0.5f);
        }

        static float[] Normalise(float[] d, float peak)
        {
            float max = 0f;
            foreach (float x in d) max = Mathf.Max(max, Mathf.Abs(x));
            if (max < 1e-6f) return d;
            float k = peak / max;
            for (int i = 0; i < d.Length; i++) d[i] *= k;
            return d;
        }
    }
}
