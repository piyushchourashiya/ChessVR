using System.Collections.Generic;
using ChessVR.Clips;
using UnityEngine;

namespace ChessVR.Greybox
{
    /// <summary>
    /// Greybox effects built from small primitives instead of particle systems, so they need no materials or
    /// textures and can be destroyed instantly on an interrupt. All of them stay low over the board (README §6).
    /// </summary>
    public sealed class GreyboxVfx : IClipVfx
    {
        public GameObject Spawn(VfxStep step, Vector3 position, IReadOnlyList<Vector3> lane, Vector3 up, Transform container)
        {
            var go = new GameObject("FX " + step.effect);
            go.transform.SetParent(container, false);
            go.transform.position = position;
            switch (step.effect)
            {
                case VfxType.FeatherBurst: go.AddComponent<FeatherBurstFx>().Init(step); break;
                case VfxType.MosaicRing: go.AddComponent<MosaicRingFx>().Init(step); break;
                case VfxType.DustPuff: go.AddComponent<DustPuffFx>().Init(step); break;
                case VfxType.WaterLane: go.AddComponent<WaterLaneFx>().Init(step, lane); break;
            }
            return go;
        }
    }

    internal abstract class FxBase : MonoBehaviour
    {
        protected float lifetime = 1f;
        float age;

        protected abstract void Tick(float ageSeconds, float dt);

        void Update()
        {
            float dt = Time.deltaTime;
            age += dt;
            Tick(age, dt);
            if (age >= lifetime) Destroy(gameObject);
        }

        protected Transform Bit(string name, Vector3 localPosition, Vector3 scale, Color color, Vector3 euler = default) =>
            Prim.Make(PrimitiveType.Cube, name, transform, localPosition, scale, color, euler, shadows: false).transform;

        protected static float Range(System.Random rng, float min, float max) => min + (float)rng.NextDouble() * (max - min);
    }

    /// <summary>A handful of feathers that drift up, tumble and shrink away. Starts about 6–9 cm above the anchor.</summary>
    internal sealed class FeatherBurstFx : FxBase
    {
        static readonly Vector3 FeatherScale = new Vector3(0.004f, 0.0008f, 0.012f);
        Transform[] bits;
        Vector3[] velocity;
        Vector3[] spin;

        public void Init(VfxStep step)
        {
            lifetime = 1.4f;
            int n = Mathf.Clamp(step.count, 1, 40);
            bits = new Transform[n];
            velocity = new Vector3[n];
            spin = new Vector3[n];
            var rng = new System.Random(n * 7919 + Mathf.RoundToInt(transform.position.x * 1000f));
            for (int i = 0; i < n; i++)
            {
                Color c = i % 5 == 4 ? step.colorC : (i % 2 == 0 ? step.colorA : step.colorB);
                var p = new Vector3(Range(rng, -0.015f, 0.015f), 0.06f + Range(rng, 0f, 0.03f), Range(rng, -0.015f, 0.015f));
                bits[i] = Bit("Feather", p, FeatherScale, c, new Vector3(Range(rng, 0f, 360f), Range(rng, 0f, 360f), Range(rng, 0f, 360f)));
                float angle = Range(rng, 0f, Mathf.PI * 2f);
                float speed = Range(rng, 0.03f, 0.08f);
                velocity[i] = new Vector3(Mathf.Cos(angle) * speed, Range(rng, 0.04f, 0.08f), Mathf.Sin(angle) * speed);
                spin[i] = new Vector3(Range(rng, -270f, 270f), Range(rng, -270f, 270f), Range(rng, -270f, 270f));
            }
        }

        protected override void Tick(float a, float dt)
        {
            float fade = 1f - Ease.Smooth((a - (lifetime - 0.4f)) / 0.4f);
            for (int i = 0; i < bits.Length; i++)
            {
                velocity[i] += Vector3.down * (0.06f * dt);
                velocity[i] *= 1f - 0.8f * dt;
                bits[i].localPosition += velocity[i] * dt;
                bits[i].localRotation *= Quaternion.Euler(spin[i] * dt);
                bits[i].localScale = FeatherScale * Mathf.Max(0.001f, fade);
            }
        }
    }

    /// <summary>16 turquoise mosaic tiles round the square that flash in a sweep and shrink away.</summary>
    internal sealed class MosaicRingFx : FxBase
    {
        static readonly Vector3 TileScale = new Vector3(0.012f, 0.003f, 0.012f);
        const int Tiles = 16;
        const float Radius = 0.046f;
        Transform[] tiles;
        float sweep;

        public void Init(VfxStep step)
        {
            lifetime = Mathf.Max(0.2f, step.duration);
            sweep = Mathf.Min(0.25f, lifetime * 0.4f);
            tiles = new Transform[Tiles];
            for (int i = 0; i < Tiles; i++)
            {
                float angle = i * Mathf.PI * 2f / Tiles;
                var p = new Vector3(Mathf.Cos(angle) * Radius, 0.0025f, Mathf.Sin(angle) * Radius);
                Color c = i % 4 == 3 ? step.colorC : (i % 2 == 0 ? step.colorA : step.colorB);
                tiles[i] = Bit("Tile", p, Vector3.zero, c, new Vector3(0f, -angle * Mathf.Rad2Deg, 0f));
            }
        }

        protected override void Tick(float a, float dt)
        {
            float span = Mathf.Max(0.05f, lifetime - sweep);
            for (int i = 0; i < tiles.Length; i++)
            {
                float local = a - sweep * i / tiles.Length;
                float k = local <= 0f ? 0f : Mathf.Sin(Mathf.PI * Mathf.Clamp01(local / span));
                tiles[i].localScale = TileScale * k;
            }
        }
    }

    /// <summary>A small ring of dust that spreads along the board and shrinks.</summary>
    internal sealed class DustPuffFx : FxBase
    {
        const float Size = 0.006f;
        Transform[] bits;
        Vector3[] velocity;

        public void Init(VfxStep step)
        {
            lifetime = 0.6f;
            int n = Mathf.Clamp(step.count, 4, 24);
            bits = new Transform[n];
            velocity = new Vector3[n];
            for (int i = 0; i < n; i++)
            {
                float angle = i * Mathf.PI * 2f / n;
                var dir = new Vector3(Mathf.Cos(angle), 0f, Mathf.Sin(angle));
                bits[i] = Bit("Dust", dir * 0.02f + Vector3.up * 0.004f, Vector3.one * Size, i % 2 == 0 ? step.colorA : step.colorB);
                velocity[i] = dir * 0.07f + Vector3.up * 0.03f;
            }
        }

        protected override void Tick(float a, float dt)
        {
            float k = 1f - Ease.Smooth(a / lifetime);
            for (int i = 0; i < bits.Length; i++)
            {
                bits[i].localPosition += velocity[i] * dt;
                velocity[i] *= 1f - 3f * dt;
                bits[i].localScale = Vector3.one * (Size * Mathf.Max(0.001f, k));
            }
        }
    }

    /// <summary>A shimmering strip of water tiles along the castling canoe's lane. Fades in, ripples, fades out.</summary>
    internal sealed class WaterLaneFx : FxBase
    {
        static readonly Vector3 TileScale = new Vector3(0.016f, 0.0015f, 0.03f);
        const float Spacing = 0.014f;
        readonly List<Transform> tiles = new List<Transform>();
        readonly List<float> baseY = new List<float>();

        public void Init(VfxStep step, IReadOnlyList<Vector3> lane)
        {
            lifetime = Mathf.Max(0.3f, step.duration);
            if (lane == null || lane.Count < 2) return;

            // Place tiles at even spacing along the lane (the lane's samples are bunched where it eases).
            float next = 0f;
            float travelled = 0f;
            for (int i = 1; i < lane.Count; i++)
            {
                Vector3 a = lane[i - 1];
                Vector3 b = lane[i];
                float segment = Vector3.Distance(a, b);
                if (segment < 1e-6f) continue;
                while (next <= travelled + segment)
                {
                    float k = (next - travelled) / segment;
                    Place(Vector3.Lerp(a, b, k), b - a, step, tiles.Count);
                    next += Spacing;
                }
                travelled += segment;
            }
        }

        void Place(Vector3 worldPos, Vector3 direction, VfxStep step, int index)
        {
            Vector3 local = transform.InverseTransformPoint(worldPos) + Vector3.up * 0.001f;
            float yaw = Mathf.Atan2(-direction.z, direction.x) * Mathf.Rad2Deg; // aligns the tile's X with the lane
            tiles.Add(Bit("Water", local, Vector3.zero, index % 2 == 0 ? step.colorA : step.colorB, new Vector3(0f, yaw, 0f)));
            baseY.Add(local.y);
        }

        protected override void Tick(float a, float dt)
        {
            float fadeOut = 1f - Ease.Smooth((a - (lifetime - 0.4f)) / 0.4f);
            for (int i = 0; i < tiles.Count; i++)
            {
                float fadeIn = Ease.Smooth((a - i * 0.01f) / 0.3f);
                Vector3 p = tiles[i].localPosition;
                p.y = baseY[i] + 0.001f * Mathf.Sin(a * 8f - i * 0.6f);
                tiles[i].localPosition = p;
                tiles[i].localScale = TileScale * Mathf.Max(0f, fadeIn * fadeOut);
            }
        }
    }
}
