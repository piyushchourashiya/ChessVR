using System.Collections;
using System.Collections.Generic;
using System.Linq;
using ChessVR.Clips;
using ChessVR.Greybox;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

namespace ChessVR.Tests
{
    /// <summary>
    /// Plays the real clips on the test bench. These run in real time (a Full clip takes 5 s), so the whole
    /// fixture takes about half a minute.
    /// </summary>
    public class AztecKingClipPlayTests
    {
        public enum KingClip { Move, Capture, Castle }

        /// <summary>A clip ends on the first frame at or after its length, so allow up to one slow frame over.</summary>
        const float Tolerance = 0.1f;

        ClipTestBench bench;
        readonly List<ClipReport> reports = new List<ClipReport>();

        [SetUp]
        public void SetUp()
        {
            reports.Clear();
            bench = new GameObject("Bench under test").AddComponent<ClipTestBench>();
            bench.Player.ClipFinished += reports.Add;
        }

        [TearDown]
        public void TearDown()
        {
            if (bench != null) Object.Destroy(bench.gameObject);
        }

        [UnityTest]
        public IEnumerator ClipLengthMatchesTheMode(
            [Values] KingClip clip,
            [Values(ClipMode.Full, ClipMode.Quick, ClipMode.Off)] ClipMode playerMode)
        {
            bench.clipsEnabled = true;
            bench.playerMode = playerMode;
            yield return null;

            Play(clip);
            yield return WaitUntilIdle(8f);

            ClipReport r = LastFinished();
            float expected = ClipTiming.For(ClipModeResolver.Resolve(true, playerMode)).Total;
            Assert.IsFalse(r.interrupted, "should run to its end");
            Assert.AreEqual(expected, r.expected, 1e-4f);
            Assert.That(r.measured, Is.InRange(expected - 0.01f, expected + Tolerance), $"{r.id} took {r.measured:0.000} s");
        }

        [UnityTest]
        public IEnumerator GameFlagOffGivesTheNeutralMoveWhateverThePlayerSetting()
        {
            bench.clipsEnabled = false;
            bench.playerMode = ClipMode.Full;
            yield return null;

            bench.PlayMove();
            yield return WaitUntilIdle(2f);

            ClipReport r = LastFinished();
            Assert.AreEqual(EffectiveMode.Neutral, r.mode);
            Assert.That(r.measured, Is.InRange(ClipTiming.Neutral.Total - 0.01f, ClipTiming.Neutral.Total + Tolerance));
            AssertAt(bench.King, "f1");
        }

        [UnityTest]
        public IEnumerator CaptureEndsWithTheVictimGoneAndTheKingOnItsSquare(
            [Values(ClipMode.Full, ClipMode.Quick, ClipMode.Off)] ClipMode playerMode)
        {
            bench.playerMode = playerMode;
            yield return null;

            bench.PlayCapture();
            yield return WaitUntilIdle(8f);

            Assert.IsFalse(bench.Victim.gameObject.activeSelf, "captured piece should be hidden");
            AssertAt(bench.King, "e2");
        }

        [UnityTest]
        public IEnumerator CastlingEndsWithKingOnG1AndCanoeOnF1()
        {
            bench.playerMode = ClipMode.Full;
            yield return null;

            bench.PlayCastle();
            yield return WaitUntilIdle(8f);

            AssertAt(bench.King, "g1");
            AssertAt(bench.Canoe, "f1");
            Assert.That(Quaternion.Angle(bench.King.rotation, Quaternion.identity), Is.LessThan(0.5f), "king turns back to face the board");
        }

        [UnityTest]
        public IEnumerator AnOpponentMoveSnapsARunningClipToItsEnd()
        {
            bench.playerMode = ClipMode.Full;
            yield return null;

            bench.PlayCastle();
            yield return new WaitForSeconds(2f); // mid-travel

            bench.PlayOpponentMove();
            float waited = 0f;
            while (!reports.Any(r => r.id == AztecKingRecords.SpecialId) && waited < 1f)
            {
                waited += Time.deltaTime;
                yield return null;
            }

            ClipReport castle = reports.Single(r => r.id == AztecKingRecords.SpecialId);
            Assert.IsTrue(castle.interrupted);
            Assert.LessOrEqual(castle.interruptDuration, ClipTiming.InterruptMax);
            AssertAt(bench.King, "g1");
            AssertAt(bench.Canoe, "f1");
        }

        // ---- helpers ----

        void Play(KingClip clip)
        {
            switch (clip)
            {
                case KingClip.Move: bench.PlayMove(); break;
                case KingClip.Capture: bench.PlayCapture(); break;
                default: bench.PlayCastle(); break;
            }
        }

        IEnumerator WaitUntilIdle(float timeout)
        {
            float t = 0f;
            yield return null; // let the clip start
            while (bench.Player.IsPlaying && t < timeout)
            {
                t += Time.deltaTime;
                yield return null;
            }
            Assert.IsFalse(bench.Player.IsPlaying, $"clip still playing after {timeout} s");
        }

        ClipReport LastFinished()
        {
            ClipReport[] finished = reports.Where(r => !r.cancelled).ToArray();
            Assert.IsNotEmpty(finished, "no clip finished");
            return finished[finished.Length - 1];
        }

        void AssertAt(Transform piece, string square)
        {
            float d = Vector3.Distance(piece.position, bench.Board.Square(square));
            Assert.That(d, Is.LessThan(0.001f), $"{piece.name} is {d * 100f:0.0} cm from {square}");
        }
    }
}
