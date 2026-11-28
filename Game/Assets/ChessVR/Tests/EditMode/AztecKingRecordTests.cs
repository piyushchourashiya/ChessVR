using System.Collections.Generic;
using System.Linq;
using ChessVR.Clips;
using ChessVR.Greybox;
using NUnit.Framework;
using UnityEngine;

namespace ChessVR.Tests
{
    /// <summary>The three Aztec King records follow the clip rules and only animate parts that exist.</summary>
    public class AztecKingRecordTests
    {
        ClipRecord[] records;
        readonly List<Object> toDestroy = new List<Object>();

        [SetUp]
        public void SetUp() => records = AztecKingRecords.CreateAll();

        [TearDown]
        public void TearDown()
        {
            foreach (ClipRecord r in records) Object.DestroyImmediate(r);
            foreach (Object o in toDestroy) if (o != null) Object.DestroyImmediate(o);
            toDestroy.Clear();
        }

        [Test]
        public void ThereIsOneRecordPerVariant()
        {
            CollectionAssert.AreEquivalent(
                new[] { "aztecs.king.move", "aztecs.king.capture", "aztecs.king.special" },
                records.Select(r => r.id));
            CollectionAssert.AreEquivalent(
                new[] { ClipVariant.Move, ClipVariant.Capture, ClipVariant.Special },
                records.Select(r => r.variant));
            Assert.That(records.All(r => r.civ == "aztecs" && r.piece == PieceType.King));
        }

        [Test]
        public void EveryRecordPassesValidation()
        {
            foreach (ClipRecord r in records)
            {
                var errors = new List<string>();
                Assert.IsTrue(r.Validate(errors), $"{r.id}:\n" + string.Join("\n", errors));
            }
        }

        [Test]
        public void EveryRecordHasFullAndQuickSteps()
        {
            foreach (ClipRecord r in records)
            {
                Assert.IsNotEmpty(r.fullSteps, r.id);
                Assert.IsNotEmpty(r.quickSteps, r.id);
                Assert.IsEmpty(r.StepsFor(EffectiveMode.Neutral), r.id);
            }
        }

        [Test]
        public void CaptureWaitsBesideTheVictimUntilItHasGone()
        {
            ClipRecord capture = records.Single(r => r.variant == ClipVariant.Capture);
            Assert.IsTrue(capture.victimDefeatBeat);
            Assert.Greater(capture.stopShortDistance, AztecPieces.BaseRadius * 2f, "bases must not overlap while waiting");
            Assert.GreaterOrEqual(capture.stopShortFinishStart, capture.victimDefeatDuration);
        }

        [Test]
        public void CastlingCanoeTakesALaneWideEnoughToPassTheKing()
        {
            ClipRecord special = records.Single(r => r.variant == ClipVariant.Special);
            Assert.IsTrue(special.hasPartner);
            Assert.AreEqual(BaseBehaviourType.RookSlide, special.partner.behaviour);
            float laneMetres = Mathf.Abs(special.partner.laneOffsetSquares.y) * 0.08f;
            Assert.Greater(laneMetres, AztecPieces.BaseRadius * 2f);
        }

        [Test]
        public void PosesAndGlowsOnlyUsePartsThePiecesHave()
        {
            var holder = new GameObject("Test pieces");
            toDestroy.Add(holder);
            ClipPiece king = AztecPieces.BuildKing(holder.transform).GetComponent<ClipPiece>();
            ClipPiece canoe = AztecPieces.BuildCanoe(holder.transform).GetComponent<ClipPiece>();

            foreach (ClipRecord r in records)
            {
                foreach (BeatStep step in r.fullSteps.Concat(r.quickSteps))
                {
                    string part = step is PoseStep pose ? pose.part : step is GlowStep glow ? glow.part : null;
                    if (part == null) continue;
                    ClipPiece piece = step.target == PieceRole.Partner ? canoe : king;
                    Assert.IsTrue(piece.HasPart(part), $"{r.id}: {step.Describe()} targets a part the {step.target} doesn't have");
                }
            }
        }
    }
}
