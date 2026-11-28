using System.Collections.Generic;
using UnityEngine;

namespace ChessVR.Clips
{
    /// <summary>
    /// Lets clip steps animate a piece's named child parts (e.g. "Cloak", "Staff"). Every frame the running steps
    /// add their offsets, then <see cref="Apply"/> sets each part to its rest pose plus the offsets. Overlapping
    /// steps on the same part therefore combine instead of fighting.
    /// </summary>
    [DisallowMultipleComponent]
    public sealed class ClipPiece : MonoBehaviour
    {
        sealed class Part
        {
            public Transform t;
            public Vector3 restPos;
            public Quaternion restRot;
            public Vector3 restScale;
            public Renderer[] renderers;
            public Color[] baseColors;
            public Vector3 posAcc;
            public Quaternion rotAcc = Quaternion.identity;
            public Vector3 scaleAcc;
            public float glow;
            public Color glowColor;
        }

        readonly Dictionary<string, Part> parts = new Dictionary<string, Part>();
        readonly List<Part> animated = new List<Part>();
        bool initialised;

        /// <summary>Records the rest pose of every child. Call it while the piece is at rest (it runs on first use).</summary>
        void Init()
        {
            if (initialised) return;
            initialised = true;
            foreach (Transform t in GetComponentsInChildren<Transform>(true))
            {
                if (t == transform || parts.ContainsKey(t.name)) continue;
                parts[t.name] = new Part
                {
                    t = t,
                    restPos = t.localPosition,
                    restRot = t.localRotation,
                    restScale = t.localScale,
                };
            }
        }

        public bool HasPart(string partName)
        {
            Init();
            return !string.IsNullOrEmpty(partName) && parts.ContainsKey(partName);
        }

        Part Get(string partName)
        {
            Init();
            if (string.IsNullOrEmpty(partName) || !parts.TryGetValue(partName, out Part p)) return null;
            if (!animated.Contains(p)) animated.Add(p);
            return p;
        }

        public void BeginFrame()
        {
            foreach (Part p in animated)
            {
                p.posAcc = Vector3.zero;
                p.rotAcc = Quaternion.identity;
                p.scaleAcc = Vector3.zero;
                p.glow = 0f;
            }
        }

        /// <param name="yawDegrees">If not 0, the rotation is turned by this yaw first (e.g. to point at the target).</param>
        public void AddPose(string partName, Vector3 euler, Vector3 position, Vector3 scale, float yawDegrees)
        {
            Part p = Get(partName);
            if (p == null) return;
            Quaternion q = Quaternion.Euler(euler);
            if (Mathf.Abs(yawDegrees) > 0.01f)
            {
                Quaternion yaw = Quaternion.Euler(0f, yawDegrees, 0f);
                q = yaw * q * Quaternion.Inverse(yaw);
            }
            p.rotAcc *= q;
            p.posAcc += position;
            p.scaleAcc += scale;
        }

        public void AddGlow(string partName, Color color, float weight)
        {
            Part p = Get(partName);
            if (p == null) return;
            EnsureRenderers(p);
            if (weight > p.glow)
            {
                p.glow = weight;
                p.glowColor = color;
            }
        }

        public void Apply()
        {
            foreach (Part p in animated)
            {
                if (p.t == null) continue;
                p.t.localPosition = p.restPos + p.posAcc;
                p.t.localRotation = p.restRot * p.rotAcc;
                p.t.localScale = Vector3.Scale(p.restScale, Vector3.one + p.scaleAcc);
                if (p.renderers == null) continue;
                for (int i = 0; i < p.renderers.Length; i++)
                {
                    if (p.renderers[i] != null)
                        p.renderers[i].material.color = Color.Lerp(p.baseColors[i], p.glowColor, p.glow);
                }
            }
        }

        public void ResetToRest()
        {
            BeginFrame();
            Apply();
        }

        static void EnsureRenderers(Part p)
        {
            if (p.renderers != null) return;
            p.renderers = p.t.GetComponentsInChildren<Renderer>(true);
            p.baseColors = new Color[p.renderers.Length];
            for (int i = 0; i < p.renderers.Length; i++) p.baseColors[i] = p.renderers[i].material.color;
        }
    }
}
