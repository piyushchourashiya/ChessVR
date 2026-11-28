using System;
using System.Collections.Generic;
using UnityEngine;

namespace ChessVR.Clips
{
    /// <summary>
    /// Finds the AudioClip for a sound key, in this order:
    /// 1. a clip registered in code with <see cref="Register"/>;
    /// 2. a file at <c>Resources/ChessVR/Sounds/&lt;key&gt;</c>, so a real or CC0 sound can be dropped in with no code change;
    /// 3. <see cref="Fallback"/>, which the greybox points at its generated placeholder sounds.
    /// </summary>
    public static class ClipSounds
    {
        public const string ResourcesFolder = "ChessVR/Sounds/";

        static readonly Dictionary<string, AudioClip> registered = new Dictionary<string, AudioClip>();
        static readonly HashSet<string> notInResources = new HashSet<string>();

        public static Func<string, AudioClip> Fallback;

        public static void Register(string key, AudioClip clip)
        {
            if (string.IsNullOrEmpty(key)) return;
            registered[key] = clip;
        }

        public static AudioClip Get(string key)
        {
            if (string.IsNullOrEmpty(key)) return null;
            if (registered.TryGetValue(key, out AudioClip clip) && clip != null) return clip;

            if (!notInResources.Contains(key))
            {
                clip = Resources.Load<AudioClip>(ResourcesFolder + key);
                if (clip != null)
                {
                    registered[key] = clip;
                    return clip;
                }
                notInResources.Add(key);
            }

            return Fallback?.Invoke(key);
        }
    }
}
