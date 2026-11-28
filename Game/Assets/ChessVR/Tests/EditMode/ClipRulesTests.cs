using ChessVR.Clips;
using NUnit.Framework;
using UnityEngine;

namespace ChessVR.Tests
{
    /// <summary>The settings and timing rules from docs/piece-clips/README.md §1–2.</summary>
    public class ClipRulesTests
    {
        [TestCase(true, ClipMode.Full, EffectiveMode.Full)]
        [TestCase(true, ClipMode.Quick, EffectiveMode.Quick)]
        [TestCase(true, ClipMode.Off, EffectiveMode.Neutral)]
        [TestCase(false, ClipMode.Full, EffectiveMode.Neutral)]
        [TestCase(false, ClipMode.Quick, EffectiveMode.Neutral)]
        [TestCase(false, ClipMode.Off, EffectiveMode.Neutral)]
        public void GameFlagWinsOverPlayerSetting(bool clipsEnabled, ClipMode playerMode, EffectiveMode expected)
        {
            Assert.AreEqual(expected, ClipModeResolver.Resolve(clipsEnabled, playerMode));
        }

        [Test]
        public void FullIsOneThreeOne()
        {
            Assert.AreEqual(1f, ClipTiming.Full.Windup, 1e-6f);
            Assert.AreEqual(3f, ClipTiming.Full.Travel, 1e-6f);
            Assert.AreEqual(1f, ClipTiming.Full.Settle, 1e-6f);
            Assert.AreEqual(5f, ClipTiming.Full.Total, 1e-6f);
            Assert.AreEqual(4f, ClipTiming.Full.Start(Beat.Settle), 1e-6f);
        }

        [Test]
        public void QuickSkipsTheWindupAndTakesOneAndAHalfSeconds()
        {
            Assert.AreEqual(0f, ClipTiming.Quick.Windup, 1e-6f);
            Assert.AreEqual(1.5f, ClipTiming.Quick.Total, 1e-6f);
        }

        [Test]
        public void NeutralTakesPointFourSeconds()
        {
            Assert.AreEqual(0.4f, ClipTiming.Neutral.Total, 1e-6f);
        }

        [Test]
        public void InterruptSnapIsWithinTheLimit()
        {
            Assert.LessOrEqual(ClipTiming.InterruptDuration, ClipTiming.InterruptMax);
        }

        [Test]
        public void PulseRisesHoldsAndReturnsToZero()
        {
            Assert.AreEqual(0f, Envelopes.Pulse(0f, 1f, 0.2f), 1e-5f);
            Assert.AreEqual(1f, Envelopes.Pulse(0.5f, 1f, 0.2f), 1e-5f);
            Assert.AreEqual(0f, Envelopes.Pulse(1f, 1f, 0.2f), 1e-5f);
        }
    }

    public class BaseBehaviourTests
    {
        static PathContext Path(Vector3 from, Vector3 to, MotionSettings settings) => new PathContext
        {
            from = from, to = to, up = Vector3.up, forward = Vector3.forward, right = Vector3.right,
            squareSize = 0.08f, settings = settings,
        };

        [Test]
        public void KingStrideStartsAndEndsOnTheSquares()
        {
            var p = Path(Vector3.zero, new Vector3(0.08f, 0f, 0f), new MotionSettings { stepLength = 0.016f, bobHeight = 0.006f });
            var stride = new KingStride();
            Assert.AreEqual(5, stride.StepCount(p));
            Assert.That(Vector3.Distance(stride.Evaluate(p, 0f), p.from), Is.LessThan(1e-5f));
            Assert.That(Vector3.Distance(stride.Evaluate(p, 1f), p.to), Is.LessThan(1e-5f));
            Assert.That(stride.Evaluate(p, 0.1f).y, Is.GreaterThan(0f), "rises between footfalls");
        }

        [Test]
        public void RookSlideLaneGoesOutAlongAndBackIn()
        {
            var settings = new MotionSettings
            {
                behaviour = BaseBehaviourType.RookSlide,
                laneOffsetSquares = new Vector2(0f, -0.875f),
                laneSegments = new Vector3(0.27f, 0.46f, 0.27f),
            };
            var p = Path(new Vector3(0.24f, 0f, 0f), new Vector3(0.08f, 0f, 0f), settings);
            var slide = new RookSlide();
            Assert.That(Vector3.Distance(slide.Evaluate(p, 0f), p.from), Is.LessThan(1e-5f));
            Assert.That(Vector3.Distance(slide.Evaluate(p, 1f), p.to), Is.LessThan(1e-5f));
            Vector3 middle = slide.Evaluate(p, 0.5f);
            Assert.AreEqual(-0.07f, middle.z, 1e-4f, "7 cm out towards its own edge");
            Assert.AreEqual(0.16f, middle.x, 1e-4f, "halfway along");
        }
    }
}
