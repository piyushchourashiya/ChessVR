using System;
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using Object = UnityEngine.Object;

namespace ChessVR.Clips
{
    /// <summary>
    /// Plays piece clips (docs/piece-clips/README.md §1–3).
    /// - The game has already committed the move; the clip only shows it.
    /// - Never blocking: a new clip makes any running clip snap to its final pose within
    ///   <see cref="ClipTiming.InterruptMax"/>, and the new clip starts at once.
    /// </summary>
    public sealed class ClipPlayer : MonoBehaviour
    {
        /// <summary>Makes the visual effects. Set at runtime (the greybox uses GreyboxVfx). Null = no effects.</summary>
        [NonSerialized] public IClipVfx vfx;

        public event Action<ClipReport> ClipFinished;

        public ClipReport LastReport { get; private set; }
        public bool HasReport { get; private set; }
        public bool IsPlaying => active.Count > 0;

        readonly List<ActiveClip> active = new List<ActiveClip>();
        Transform container;

        internal Transform Container
        {
            get
            {
                if (container == null)
                {
                    container = new GameObject("Clip FX").transform;
                    container.SetParent(transform, false);
                }
                return container;
            }
        }

        public void Play(ClipRequest request)
        {
            if (request == null || request.mover == null)
                throw new ArgumentException("A clip request needs a mover.", nameof(request));

            for (int i = active.Count - 1; i >= 0; i--)
            {
                ActiveClip running = active[i];
                // The same piece can't be in two clips at once, so that clip ends now. Anything else snaps to its end.
                if (running.SharesPieceWith(request)) running.FinishNow(interrupted: true, cancelled: false);
                else running.BeginInterrupt();
            }
            active.RemoveAll(a => a.Done);
            active.Add(new ActiveClip(this, request));
        }

        /// <summary>Ends every clip at once, at its final pose. Used for resets; reported as cancelled.</summary>
        public void CancelAll()
        {
            foreach (ActiveClip clip in active.ToArray()) clip.FinishNow(interrupted: true, cancelled: true);
            active.Clear();
        }

        void Update()
        {
            float dt = Time.deltaTime;
            int count = active.Count; // A report handler may start a new clip; it waits for the next frame.
            for (int i = 0; i < count; i++) active[i].Tick(dt);
            active.RemoveAll(a => a.Done);
        }

        void OnDisable() => CancelAll();

        internal void Report(ClipReport report)
        {
            LastReport = report;
            HasReport = true;
            ClipFinished?.Invoke(report);
        }

        internal void FadeOut(AudioSource source)
        {
            if (source == null) return;
            if (isActiveAndEnabled) StartCoroutine(FadeRoutine(source));
            else Destroy(source.gameObject);
        }

        IEnumerator FadeRoutine(AudioSource source)
        {
            float startVolume = source.volume;
            float t = 0f;
            while (source != null && t < ClipTiming.AudioFade)
            {
                t += Time.deltaTime;
                source.volume = Mathf.Lerp(startVolume, 0f, t / ClipTiming.AudioFade);
                yield return null;
            }
            if (source != null) Destroy(source.gameObject);
        }
    }

    /// <summary>One clip while it plays.</summary>
    internal sealed class ActiveClip : IClipContext
    {
        sealed class StepState
        {
            public BeatStep step;
            public float absStart;
            public bool begun;
            public bool ended;
        }

        readonly ClipPlayer owner;
        readonly ClipRequest req;
        readonly ClipRecord rec;
        readonly EffectiveMode mode;
        readonly BeatTimes times;

        readonly List<StepState> states = new List<StepState>();
        readonly List<GameObject> effects = new List<GameObject>();
        readonly List<AudioSource> sounds = new List<AudioSource>();

        readonly ClipPiece moverPiece;
        readonly ClipPiece partnerPiece;

        readonly IBaseBehaviour moverBehaviour;
        readonly IBaseBehaviour partnerBehaviour;
        PathContext moverPath;
        PathContext partnerPath;
        readonly int moverSteps;
        readonly int partnerSteps;
        int moverStepIndex;
        int partnerStepIndex;

        readonly Quaternion moverRot0;
        readonly Quaternion partnerRot0;
        readonly float moverTurnYaw;

        readonly bool stopShort;
        readonly Vector3 approach;
        bool finishFootfallDone;

        readonly Vector3 victimPos;
        readonly Quaternion victimRot;
        readonly Vector3 victimScale;
        bool victimGone;

        readonly int startFrame;
        readonly double startTime;
        float elapsed;
        bool thunkPlayed;

        bool interrupting;
        float interruptElapsed;
        Vector3 moverInterruptFrom;
        Vector3 partnerInterruptFrom;
        Quaternion moverInterruptRot;

        List<Vector3> lane;

        public bool Done { get; private set; }
        public EffectiveMode Mode => mode;

        public ActiveClip(ClipPlayer owner, ClipRequest req)
        {
            this.owner = owner;
            this.req = req;
            rec = req.record;
            mode = rec == null ? EffectiveMode.Neutral : req.mode;
            times = ClipTiming.For(mode);
            startFrame = Time.frameCount;
            startTime = Time.timeAsDouble;

            req.mover.TryGetComponent(out moverPiece);
            if (req.partner != null) req.partner.TryGetComponent(out partnerPiece);

            moverRot0 = req.mover.rotation;
            partnerRot0 = req.partner != null ? req.partner.rotation : Quaternion.identity;

            MotionSettings moverSettings = rec != null ? rec.mover : new MotionSettings { behaviour = BaseBehaviourType.Glide };
            moverPath = MakePath(moverRot0, req.from, req.to, req.squareSize, moverSettings);
            moverBehaviour = mode == EffectiveMode.Neutral
                ? BaseBehaviours.Neutral(moverSettings)
                : BaseBehaviours.Get(moverSettings.behaviour);

            // Capture: travel stops beside the victim; the last step onto the square happens in the settle.
            stopShort = mode != EffectiveMode.Neutral && rec != null && req.victim != null && rec.stopShortDistance > 0f;
            if (stopShort)
            {
                Vector3 d = req.to - req.from;
                float len = d.magnitude;
                approach = len > 1e-5f ? req.from + d / len * Mathf.Max(0f, len - rec.stopShortDistance) : req.from;
                moverPath.to = approach;
            }
            moverSteps = moverBehaviour.StepCount(moverPath);

            moverTurnYaw = mode != EffectiveMode.Neutral && moverSettings.turnToFace
                ? YawInFrame(moverRot0, moverPath.to - moverPath.from)
                : 0f;

            if (req.partner != null)
            {
                MotionSettings partnerSettings = rec != null && rec.hasPartner
                    ? rec.partner
                    : new MotionSettings { behaviour = BaseBehaviourType.Glide };
                partnerPath = MakePath(partnerRot0, req.partnerFrom, req.partnerTo, req.squareSize, partnerSettings);
                partnerBehaviour = mode == EffectiveMode.Neutral
                    ? BaseBehaviours.Neutral(partnerSettings)
                    : BaseBehaviours.Get(partnerSettings.behaviour);
                partnerSteps = partnerBehaviour.StepCount(partnerPath);
            }

            if (req.victim != null)
            {
                victimPos = req.victim.position;
                victimRot = req.victim.rotation;
                victimScale = req.victim.localScale;
                // Neutral: the captured piece simply disappears (README §2).
                if (mode == EffectiveMode.Neutral || rec == null || !rec.victimDefeatBeat) HideVictim();
            }

            if (rec != null)
            {
                foreach (BeatStep s in rec.StepsFor(mode))
                {
                    if (s == null) continue;
                    states.Add(new StepState { step = s, absStart = times.Start(s.beat) + s.start });
                }
            }

            if (moverPiece != null) moverPiece.ResetToRest();
            if (partnerPiece != null) partnerPiece.ResetToRest();
            req.mover.position = req.from;
            if (req.partner != null) req.partner.position = req.partnerFrom;
        }

        public bool SharesPieceWith(ClipRequest other)
        {
            Transform[] mine = { req.mover, req.partner, req.victim };
            Transform[] theirs = { other.mover, other.partner, other.victim };
            foreach (Transform a in mine)
            {
                if (a == null) continue;
                foreach (Transform b in theirs)
                    if (b != null && a == b) return true;
            }
            return false;
        }

        public void Tick(float dt)
        {
            if (Done) return;

            if (interrupting)
            {
                interruptElapsed += dt;
                float k = Ease.Smooth(interruptElapsed / ClipTiming.InterruptDuration);
                req.mover.position = Vector3.Lerp(moverInterruptFrom, req.to, k);
                req.mover.rotation = Quaternion.Slerp(moverInterruptRot, moverRot0, k);
                if (req.partner != null) req.partner.position = Vector3.Lerp(partnerInterruptFrom, req.partnerTo, k);
                if (k >= 1f) Finish(interrupted: true, cancelled: false);
                return;
            }

            // Time before Play() was called doesn't count towards the clip.
            if (Time.frameCount == startFrame) return;

            elapsed += dt;
            Evaluate(Mathf.Min(elapsed, times.Total));
            if (elapsed >= times.Total) Finish(interrupted: false, cancelled: false);
        }

        void Evaluate(float t)
        {
            if (moverPiece != null) moverPiece.BeginFrame();
            if (partnerPiece != null) partnerPiece.BeginFrame();

            float travelStart = times.Windup;
            float travelEnd = times.Windup + times.Travel;
            float u = times.Travel > 0f ? Mathf.Clamp01((t - travelStart) / times.Travel) : 1f;

            // Mover
            Vector3 pos = moverBehaviour.Evaluate(moverPath, u);
            if (moverSteps > 0)
            {
                int k = Mathf.Min(moverSteps, Mathf.FloorToInt(u * moverSteps + 1e-4f));
                while (moverStepIndex < k)
                {
                    moverStepIndex++;
                    Footfall(PieceRole.Mover, t);
                }
            }
            if (stopShort && t >= travelEnd)
            {
                float scale = ClipTiming.SettleScale(mode);
                float finishStart = rec.stopShortFinishStart * scale;
                float finishDuration = Mathf.Max(1e-4f, rec.stopShortFinishDuration * scale);
                float f = Mathf.Clamp01((t - travelEnd - finishStart) / finishDuration);
                pos = Vector3.Lerp(approach, req.to, Ease.Smooth(f)) + Vector3.up * (rec.mover.bobHeight * Mathf.Sin(Mathf.PI * f));
                if (f >= 1f && !finishFootfallDone)
                {
                    finishFootfallDone = true;
                    Footfall(PieceRole.Mover, t);
                }
            }
            req.mover.position = pos;

            if (Mathf.Abs(moverTurnYaw) > 0.01f && times.Travel > 0f)
            {
                float turnEase = Mathf.Min(0.35f, times.Travel * 0.25f);
                float w = Envelopes.Pulse(t - travelStart, times.Travel, turnEase);
                req.mover.rotation = moverRot0 * Quaternion.Euler(0f, moverTurnYaw * w, 0f);
            }

            // Castling partner
            if (req.partner != null && partnerBehaviour != null)
            {
                req.partner.position = partnerBehaviour.Evaluate(partnerPath, u);
                if (partnerSteps > 0)
                {
                    int k = Mathf.Min(partnerSteps, Mathf.FloorToInt(u * partnerSteps + 1e-4f));
                    while (partnerStepIndex < k)
                    {
                        partnerStepIndex++;
                        Footfall(PieceRole.Partner, t);
                    }
                }
            }

            // Captured piece: kneels, then shrinks away (README §6: no gore)
            if (req.victim != null && !victimGone) UpdateVictim(t, travelEnd);

            // Beat steps
            for (int i = 0; i < states.Count; i++)
            {
                StepState s = states[i];
                float local = t - s.absStart;
                if (local < 0f) continue;
                if (!s.begun)
                {
                    s.begun = true;
                    s.step.OnBegin(this);
                }
                if (s.ended) continue;
                if (local <= s.step.duration) s.step.OnUpdate(this, local);
                else s.ended = true;
            }

            // Neutral: a generic board sound as the piece lands
            if (mode == EffectiveMode.Neutral && !thunkPlayed && t >= times.Total * 0.9f)
            {
                thunkPlayed = true;
                AudioClip thunk = ClipSounds.Get("thunk");
                if (thunk != null) PlaySound(thunk, PieceRole.Mover, 0.8f, 1f);
            }

            if (moverPiece != null) moverPiece.Apply();
            if (partnerPiece != null) partnerPiece.Apply();
        }

        void Footfall(PieceRole role, float t)
        {
            foreach (StepState s in states)
            {
                if (!s.step.ListensForFootfalls || s.step.target != role) continue;
                float local = t - s.absStart;
                if (local >= -1e-4f && local <= s.step.duration + ClipTiming.FootfallTolerance) s.step.OnFootfall(this);
            }
        }

        void UpdateVictim(float t, float settleStart)
        {
            float duration = Mathf.Max(1e-4f, rec.victimDefeatDuration * ClipTiming.SettleScale(mode));
            float v = (t - settleStart) / duration;
            if (v < 0f) return;
            float kneel = Ease.Smooth(v / 0.6f);
            float shrink = Ease.Smooth((v - 0.6f) / 0.4f);
            req.victim.position = victimPos + Vector3.down * (0.025f * kneel);
            // Tilts towards its own front, i.e. a bow towards the piece taking it.
            req.victim.rotation = victimRot * Quaternion.Euler(20f * kneel, 0f, 0f);
            req.victim.localScale = victimScale * Mathf.Max(0.001f, 1f - shrink);
            if (v >= 1f) HideVictim();
        }

        void HideVictim()
        {
            victimGone = true;
            if (req.victim != null) req.victim.gameObject.SetActive(false);
        }

        public void BeginInterrupt()
        {
            if (Done || interrupting) return;
            interrupting = true;
            interruptElapsed = 0f;
            moverInterruptFrom = req.mover.position;
            moverInterruptRot = req.mover.rotation;
            if (req.partner != null) partnerInterruptFrom = req.partner.position;
            if (moverPiece != null) moverPiece.ResetToRest();
            if (partnerPiece != null) partnerPiece.ResetToRest();
            if (req.victim != null && !victimGone) HideVictim();
            KillEffects();
            FadeSounds();
        }

        public void FinishNow(bool interrupted, bool cancelled)
        {
            KillEffects();
            FadeSounds();
            Finish(interrupted, cancelled);
        }

        void Finish(bool interrupted, bool cancelled)
        {
            if (Done) return;
            Done = true;

            req.mover.position = req.to;
            req.mover.rotation = moverRot0;
            if (req.partner != null)
            {
                req.partner.position = req.partnerTo;
                req.partner.rotation = partnerRot0;
            }
            if (moverPiece != null) moverPiece.ResetToRest();
            if (partnerPiece != null) partnerPiece.ResetToRest();
            if (req.victim != null && !victimGone) HideVictim();
            if (interrupted)
            {
                KillEffects();
                FadeSounds();
            }

            owner.Report(new ClipReport
            {
                id = req.Id,
                mode = mode,
                expected = times.Total,
                measured = (float)(Time.timeAsDouble - startTime),
                interrupted = interrupted,
                cancelled = cancelled,
                interruptDuration = interrupting ? interruptElapsed : 0f,
            });
        }

        void KillEffects()
        {
            foreach (GameObject fx in effects)
                if (fx != null) Object.Destroy(fx);
            effects.Clear();
        }

        void FadeSounds()
        {
            foreach (AudioSource source in sounds)
                if (source != null) owner.FadeOut(source);
            sounds.Clear();
        }

        // ---- IClipContext ----

        public ClipPiece Piece(PieceRole role) => role switch
        {
            PieceRole.Mover => moverPiece,
            PieceRole.Partner => partnerPiece,
            _ => null,
        };

        public float MoveYawDegrees(PieceRole role)
        {
            if (role == PieceRole.Partner && req.partner != null)
                return YawInFrame(partnerRot0, req.partnerTo - req.partnerFrom);
            return YawInFrame(moverRot0, req.to - req.from);
        }

        public void PlaySound(AudioClip clip, PieceRole role, float volume, float pitch)
        {
            if (clip == null) return;
            Transform follow = role switch
            {
                PieceRole.Partner => req.partner,
                PieceRole.Victim => req.victim,
                _ => req.mover,
            };
            if (follow == null) follow = req.mover;

            var go = new GameObject("Sfx " + clip.name);
            go.transform.SetParent(follow, false);
            var source = go.AddComponent<AudioSource>();
            source.playOnAwake = false;
            source.clip = clip;
            source.volume = volume;
            source.pitch = pitch;
            source.spatialBlend = 1f;
            source.rolloffMode = AudioRolloffMode.Linear;
            source.minDistance = 0.4f;
            source.maxDistance = 6f;
            source.dopplerLevel = 0f;
            source.Play();
            Object.Destroy(go, clip.length / Mathf.Max(0.05f, pitch) + 0.1f);
            sounds.Add(source);
        }

        public void SpawnVfx(VfxStep step)
        {
            if (owner.vfx == null) return;
            Vector3 position = step.anchor switch
            {
                VfxAnchor.MoverFrom => req.from,
                VfxAnchor.MoverTo => req.to,
                VfxAnchor.PartnerCurrent => req.partner != null ? req.partner.position : req.to,
                VfxAnchor.PartnerTo => req.partner != null ? req.partnerTo : req.to,
                VfxAnchor.PartnerLane => req.partner != null ? req.partnerFrom : req.from,
                _ => req.mover.position,
            };
            IReadOnlyList<Vector3> lanePoints = step.anchor == VfxAnchor.PartnerLane ? PartnerLane() : null;
            GameObject fx = owner.vfx.Spawn(step, position, lanePoints, Vector3.up, owner.Container);
            if (fx != null) effects.Add(fx);
        }

        List<Vector3> PartnerLane()
        {
            if (lane != null) return lane;
            lane = new List<Vector3>();
            if (req.partner == null || partnerBehaviour == null) return lane;
            const int samples = 96;
            for (int i = 0; i <= samples; i++) lane.Add(partnerBehaviour.Evaluate(partnerPath, i / (float)samples));
            return lane;
        }

        // ---- helpers ----

        static PathContext MakePath(Quaternion facing, Vector3 from, Vector3 to, float squareSize, MotionSettings settings)
        {
            return new PathContext
            {
                from = from,
                to = to,
                up = Vector3.up,
                forward = Flat(facing * Vector3.forward),
                right = Flat(facing * Vector3.right),
                squareSize = squareSize,
                settings = settings,
            };
        }

        static Vector3 Flat(Vector3 v)
        {
            v.y = 0f;
            return v.sqrMagnitude > 1e-6f ? v.normalized : Vector3.forward;
        }

        static float YawInFrame(Quaternion frame, Vector3 worldDirection)
        {
            Vector3 local = Quaternion.Inverse(frame) * worldDirection;
            local.y = 0f;
            if (local.sqrMagnitude < 1e-8f) return 0f;
            return Mathf.Atan2(local.x, local.z) * Mathf.Rad2Deg;
        }
    }
}
