using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;

namespace ChessVR.Greybox
{
    /// <summary>Builds greybox shapes from Unity's primitives. Nothing is imported.</summary>
    internal static class Prim
    {
        static Material baseMaterial;
        static readonly Dictionary<Color, Material> cache = new Dictionary<Color, Material>();

        /// <summary>
        /// A shared material per colour. It copies the primitives' own default material, which every build includes,
        /// so it works on Quest without any shader set-up.
        /// </summary>
        public static Material Mat(Color color)
        {
            if (cache.TryGetValue(color, out Material m) && m != null) return m;
            if (baseMaterial == null)
            {
                GameObject probe = GameObject.CreatePrimitive(PrimitiveType.Cube);
                baseMaterial = probe.GetComponent<Renderer>().sharedMaterial;
                DestroySafe(probe);
            }
            m = new Material(baseMaterial) { name = "Greybox #" + ColorUtility.ToHtmlStringRGB(color), color = color };
            if (m.HasProperty("_Glossiness")) m.SetFloat("_Glossiness", 0.2f);
            cache[color] = m;
            return m;
        }

        public static GameObject Make(PrimitiveType type, string name, Transform parent, Vector3 localPosition,
            Vector3 localScale, Color color, Vector3 localEuler = default, bool shadows = true)
        {
            GameObject go = GameObject.CreatePrimitive(type);
            go.name = name;
            go.transform.SetParent(parent, false);
            go.transform.localPosition = localPosition;
            go.transform.localRotation = Quaternion.Euler(localEuler);
            go.transform.localScale = localScale;
            if (go.TryGetComponent(out Collider collider)) DestroySafe(collider);
            var r = go.GetComponent<Renderer>();
            r.sharedMaterial = Mat(color);
            r.shadowCastingMode = shadows ? ShadowCastingMode.On : ShadowCastingMode.Off;
            r.receiveShadows = shadows;
            return go;
        }

        /// <summary>An empty transform used as a named, animatable part (its pivot is where it rotates).</summary>
        public static Transform Part(string name, Transform parent, Vector3 localPosition)
        {
            var t = new GameObject(name).transform;
            t.SetParent(parent, false);
            t.localPosition = localPosition;
            return t;
        }

        public static void DestroySafe(Object o)
        {
            if (o == null) return;
            if (Application.isPlaying) Object.Destroy(o);
            else Object.DestroyImmediate(o);
        }

        public static Color Hex(string hex) => ColorUtility.TryParseHtmlString(hex, out Color c) ? c : Color.magenta;
    }

    internal static class Text3D
    {
        static Font font;

        /// <summary>
        /// A world-space TextMesh. Line height is roughly characterSize × fontSize / 10 metres; tune characterSize
        /// if it comes out too big or small.
        /// </summary>
        public static TextMesh Make(string name, Transform parent, Vector3 localPosition, Vector3 localEuler,
            string text, float characterSize, Color color, TextAnchor anchor = TextAnchor.MiddleCenter)
        {
            if (font == null) font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");

            var go = new GameObject(name);
            go.transform.SetParent(parent, false);
            go.transform.localPosition = localPosition;
            go.transform.localRotation = Quaternion.Euler(localEuler);

            if (!go.TryGetComponent(out MeshRenderer mr)) mr = go.AddComponent<MeshRenderer>();
            var tm = go.AddComponent<TextMesh>();
            tm.font = font;
            tm.fontSize = 40;
            tm.characterSize = characterSize;
            tm.anchor = anchor;
            tm.alignment = anchor is TextAnchor.UpperLeft or TextAnchor.MiddleLeft or TextAnchor.LowerLeft
                ? TextAlignment.Left
                : TextAlignment.Center;
            tm.color = color;
            tm.text = text;
            if (font != null) mr.sharedMaterial = font.material;
            mr.shadowCastingMode = ShadowCastingMode.Off;
            mr.receiveShadows = false;
            return tm;
        }
    }
}
