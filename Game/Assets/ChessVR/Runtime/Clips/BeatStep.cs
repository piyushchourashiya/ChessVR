using System;
using System.Collections.Generic;
using UnityEngine;

namespace ChessVR.Clips
{
    /// <summary>What a running clip offers to its steps.</summary>
    public interface IClipContext
    {
        EffectiveMode Mode { get; }
        /// <summary>The animatable parts of a piece, or null if that role has no piece in this clip.</summary>
        ClipPiece Piece(PieceRole role);
        /// <summary>The move direction as a yaw (degrees) in the piece's own frame at the start of the clip.</summary>
        float MoveYawDegrees(PieceRole role);
        void PlaySound(AudioClip clip, PieceRole role, float volume, float pitch);
        void SpawnVfx(VfxStep step);
    }

    /// <summary>
    /// One action on a beat, e.g. "lift the cloak" or "play the conch". <see cref="start"/> is in seconds from the
    /// start of <see cref="beat"/>. A step may run past the end of its beat, but not past the end of the clip.
    /// </summary>
    [Serializable]
    public abstract class BeatStep
    {
        public Beat beat;
        [Min(0f)] public float start;
        [Min(0f)] public float duration = 0.5f;
        public PieceRole target = PieceRole.Mover;

        public virtual bool ListensForFootfalls => false;
        public virtual void OnBegin(IClipContext ctx) { }
        /// <summary>Called every frame while the step is running, with the time since the step started.</summary>
        public virtual void OnUpdate(IClipContext ctx, float localTime) { }
        public virtual void OnFootfall(IClipContext ctx) { }
        public virtual void Validate(string label, int index, List<string> errors) { }
        public virtual string Describe() => GetType().Name;
    }

    /// <summary>Moves, rotates or scales a named part of the piece (e.g. "Cloak", "Staff") and then returns it to rest.</summary>
    [Serializable]
    public sealed class PoseStep : BeatStep
    {
        public string part;
        public PoseShape shape = PoseShape.Pulse;
        [Tooltip("Euler offset in degrees, applied in the part's own frame.")] public Vector3 rotation;
        [Tooltip("Position offset in metres, in the piece's frame.")] public Vector3 position;
        [Tooltip("Scale offset: 0.2 means 20% bigger.")] public Vector3 scale;
        [Tooltip("Seconds to rise and to fall (Pulse), or to fade the sway in and out (Sway).")] public float ease = 0.25f;
        [Tooltip("Sway only: full back-and-forth cycles over the step.")] public float cycles = 1f;
        [Tooltip("Turn the rotation towards the move direction, e.g. to point a staff at the target square.")] public bool faceMoveDirection;

        public override void OnUpdate(IClipContext ctx, float localTime)
        {
            ClipPiece piece = ctx.Piece(target);
            if (piece == null) return;
            float w = shape == PoseShape.Pulse
                ? Envelopes.Pulse(localTime, duration, ease)
                : Envelopes.Sway(localTime, duration, ease, cycles);
            float yaw = faceMoveDirection ? ctx.MoveYawDegrees(target) : 0f;
            piece.AddPose(part, rotation * w, position * w, scale * w, yaw);
        }

        public override void Validate(string label, int index, List<string> errors)
        {
            if (string.IsNullOrWhiteSpace(part)) errors.Add($"{label} step {index} (Pose) has no part name");
        }

        public override string Describe() => $"Pose {part}";
    }

    /// <summary>Tints a part towards a colour and back (e.g. the diadem catching the light).</summary>
    [Serializable]
    public sealed class GlowStep : BeatStep
    {
        public string part;
        public Color color = Color.white;
        public float ease = 0.2f;

        public override void OnUpdate(IClipContext ctx, float localTime)
        {
            ClipPiece piece = ctx.Piece(target);
            if (piece == null) return;
            piece.AddGlow(part, color, Envelopes.Pulse(localTime, duration, ease));
        }

        public override void Validate(string label, int index, List<string> errors)
        {
            if (string.IsNullOrWhiteSpace(part)) errors.Add($"{label} step {index} (Glow) has no part name");
        }

        public override string Describe() => $"Glow {part}";
    }

    /// <summary>
    /// Plays a sound at the piece. With <see cref="SfxTrigger.Footfall"/> it plays on every footstep the base
    /// behaviour makes while the step is running.
    /// </summary>
    [Serializable]
    public sealed class SfxStep : BeatStep
    {
        [Tooltip("Sound key, looked up through ClipSounds (e.g. \"conch\").")] public string sound;
        [Tooltip("Optional: use this clip instead of the key.")] public AudioClip clipOverride;
        [Range(0f, 1f)] public float volume = 1f;
        public float pitch = 1f;
        public SfxTrigger trigger = SfxTrigger.AtStart;

        [NonSerialized] int footfalls;

        public override bool ListensForFootfalls => trigger == SfxTrigger.Footfall;

        public AudioClip Resolve() => clipOverride != null ? clipOverride : ClipSounds.Get(sound);

        public override void OnBegin(IClipContext ctx)
        {
            footfalls = 0;
            if (trigger == SfxTrigger.AtStart) Play(ctx, pitch);
        }

        public override void OnFootfall(IClipContext ctx)
        {
            if (trigger != SfxTrigger.Footfall) return;
            // Alternate the pitch a little so repeated steps don't sound mechanical.
            float p = pitch * (footfalls++ % 2 == 0 ? 1f : 1.06f);
            Play(ctx, p);
        }

        void Play(IClipContext ctx, float p)
        {
            AudioClip clip = Resolve();
            if (clip != null) ctx.PlaySound(clip, target, volume, p);
        }

        public override void Validate(string label, int index, List<string> errors)
        {
            if (string.IsNullOrWhiteSpace(sound) && clipOverride == null)
                errors.Add($"{label} step {index} (Sfx) has no sound key or clip");
        }

        public override string Describe() => $"Sfx {sound}";
    }

    /// <summary>Starts a visual effect. How it looks is up to the <see cref="IClipVfx"/> on the player.</summary>
    [Serializable]
    public sealed class VfxStep : BeatStep
    {
        public VfxType effect;
        public VfxAnchor anchor = VfxAnchor.MoverCurrent;
        public int count = 10;
        public Color colorA = new Color(0.10f, 0.62f, 0.56f);
        public Color colorB = new Color(0.18f, 0.49f, 0.20f);
        public Color colorC = new Color(0.69f, 0.09f, 0.18f);

        public override void OnBegin(IClipContext ctx) => ctx.SpawnVfx(this);

        public override string Describe() => $"Vfx {effect}";
    }
}
