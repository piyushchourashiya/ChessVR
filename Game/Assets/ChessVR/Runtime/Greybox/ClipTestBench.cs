using System.Collections.Generic;
using System.Text;
using ChessVR.Clips;
using UnityEngine;

namespace ChessVR.Greybox
{
    /// <summary>
    /// Test bench for the three Aztec King clips. It builds the board and pieces, then plays a clip when a key or
    /// controller button is pressed. Every clip starts from the same position:
    /// King e1, war-canoe Rook h1, an opponent piece on e2 (to capture), and an opponent pawn on d7.
    /// </summary>
    [RequireComponent(typeof(ClipPlayer))]
    public sealed class ClipTestBench : MonoBehaviour
    {
        [Header("Clip records (made by ChessVR ▸ Build Aztec King Greybox; built in memory if empty)")]
        public ClipRecord moveRecord;
        public ClipRecord captureRecord;
        public ClipRecord specialRecord;

        [Header("Settings")]
        [Tooltip("Game-level flag, chosen at match setup. Applies to both players and always wins.")]
        public bool clipsEnabled = true;
        [Tooltip("This player's own setting. Only applies when clipsEnabled is on.")]
        public ClipMode playerMode = ClipMode.Full;

        [Tooltip("Text size of the info panel. Change it if the panel is too big or too small.")]
        public float panelCharacterSize = 0.0035f;

        public ClipPlayer Player { get; private set; }
        public GreyboxBoard Board { get; private set; }
        public Transform King { get; private set; }
        public Transform Canoe { get; private set; }
        public Transform Victim { get; private set; }
        public Transform Opponent { get; private set; }

        public EffectiveMode CurrentMode => ClipModeResolver.Resolve(clipsEnabled, playerMode);

        /// <summary>The bench's tiny board state. Moves are committed here *before* their clip plays.</summary>
        readonly Dictionary<string, Transform> occupancy = new Dictionary<string, Transform>();

        InputBindings input;
        TextMesh panel;
        string panelText = "";
        string lastClip = "–";
        string lastInterrupt = "–";
        bool opponentAdvanced;

        void Awake()
        {
            if (ClipSounds.Fallback == null) ClipSounds.Fallback = PlaceholderAudio.Get;

            if (moveRecord == null) moveRecord = AztecKingRecords.CreateMove();
            if (captureRecord == null) captureRecord = AztecKingRecords.CreateCapture();
            if (specialRecord == null) specialRecord = AztecKingRecords.CreateSpecial();

            Player = GetComponent<ClipPlayer>();
            if (Player.vfx == null) Player.vfx = new GreyboxVfx();
            Player.ClipFinished += OnClipFinished;

            if (FindAnyObjectByType<AudioListener>() == null) gameObject.AddComponent<AudioListener>();

            Board = GreyboxBoard.Build(transform, new Vector3(0f, 0.75f, 0f));
            King = AztecPieces.BuildKing(transform);
            Canoe = AztecPieces.BuildCanoe(transform);
            Victim = AztecPieces.BuildOpponentPiece(transform, "Opponent piece (capture victim)");
            Opponent = AztecPieces.BuildOpponentPiece(transform, "Opponent pawn");

            panel = Text3D.Make("Info Panel", transform, new Vector3(-0.34f, 1.2f, 0.42f), Vector3.zero, "",
                panelCharacterSize, new Color(0.92f, 0.90f, 0.85f), TextAnchor.UpperLeft);

            input = new InputBindings();
            ResetPosition();
        }

        void OnDestroy()
        {
            if (Player != null) Player.ClipFinished -= OnClipFinished;
        }

        void Update()
        {
            input.Poll();
            if (input.Move) PlayMove();
            if (input.Capture) PlayCapture();
            if (input.Castle) PlayCastle();
            if (input.Opponent) PlayOpponentMove();
            if (input.CycleMode) CycleMode();
            if (input.ToggleFlag) clipsEnabled = !clipsEnabled;
            if (input.Reset)
            {
                Player.CancelAll();
                ResetPosition();
            }
            UpdatePanel();
        }

        // ---- the three Aztec King clips ----

        public void PlayMove()
        {
            Restart();
            Commit("e1", "f1");
            Player.Play(new ClipRequest
            {
                record = moveRecord, mode = CurrentMode, squareSize = GreyboxBoard.SquareSize,
                mover = King, from = Board.Square("e1"), to = Board.Square("f1"),
            });
        }

        public void PlayCapture()
        {
            Restart();
            Commit("e1", "e2");
            Player.Play(new ClipRequest
            {
                record = captureRecord, mode = CurrentMode, squareSize = GreyboxBoard.SquareSize,
                mover = King, from = Board.Square("e1"), to = Board.Square("e2"),
                victim = Victim,
            });
        }

        public void PlayCastle()
        {
            Restart();
            Commit("e1", "g1");
            Commit("h1", "f1");
            Player.Play(new ClipRequest
            {
                record = specialRecord, mode = CurrentMode, squareSize = GreyboxBoard.SquareSize,
                mover = King, from = Board.Square("e1"), to = Board.Square("g1"),
                partner = Canoe, partnerFrom = Board.Square("h1"), partnerTo = Board.Square("f1"),
            });
        }

        /// <summary>
        /// A move by the other side, made while a King clip may still be playing. The opponent has no civ clip here,
        /// so it always plays Neutral. Its job is to test the interrupt rule. (It shuffles d7↔d6; legality doesn't matter.)
        /// </summary>
        public void PlayOpponentMove()
        {
            string from = opponentAdvanced ? "d6" : "d7";
            string to = opponentAdvanced ? "d7" : "d6";
            opponentAdvanced = !opponentAdvanced;
            Commit(from, to);
            Player.Play(new ClipRequest
            {
                record = null, mode = EffectiveMode.Neutral, squareSize = GreyboxBoard.SquareSize, label = "opponent.pawn.move",
                mover = Opponent, from = Board.Square(from), to = Board.Square(to),
            });
        }

        public void ResetPosition()
        {
            occupancy.Clear();
            Place(King, "e1", opponentSide: false);
            Place(Canoe, "h1", opponentSide: false);
            Place(Victim, "e2", opponentSide: true);
            Place(Opponent, "d7", opponentSide: true);
            opponentAdvanced = false;
        }

        // ---- helpers ----

        void Restart()
        {
            Player.CancelAll();
            ResetPosition();
        }

        void Place(Transform piece, string square, bool opponentSide)
        {
            piece.gameObject.SetActive(true);
            piece.SetPositionAndRotation(Board.Square(square), Quaternion.Euler(0f, opponentSide ? 180f : 0f, 0f));
            piece.localScale = Vector3.one;
            occupancy[square] = piece;
        }

        /// <summary>The move is committed on input (README §1): board state first, then the clip.</summary>
        void Commit(string from, string to)
        {
            if (!occupancy.TryGetValue(from, out Transform piece)) return;
            occupancy.Remove(from);
            occupancy[to] = piece; // a capture simply replaces the piece on the target square
        }

        void CycleMode()
        {
            playerMode = playerMode switch
            {
                ClipMode.Full => ClipMode.Quick,
                ClipMode.Quick => ClipMode.Off,
                _ => ClipMode.Full,
            };
        }

        void OnClipFinished(ClipReport r)
        {
            if (r.cancelled) return;
            if (r.interrupted)
                lastInterrupt = $"{r.id} snapped to its end in {r.interruptDuration:0.00} s (limit {ClipTiming.InterruptMax:0.0} s)";
            else
                lastClip = $"{r.id}  {r.mode}  {r.measured:0.00} s (expected {r.expected:0.00} s)";
        }

        void UpdatePanel()
        {
            if (panel == null) return;
            var sb = new StringBuilder();
            sb.AppendLine("AZTEC KING  ·  clip greybox");
            sb.AppendLine($"Game flag clipsEnabled:  {(clipsEnabled ? "ON" : "OFF")}    [F]");
            sb.AppendLine($"Player clip mode:  {playerMode}    [Q]");
            sb.AppendLine($"Effective mode:  {CurrentMode}");
            sb.AppendLine($"Last clip:  {lastClip}");
            sb.AppendLine($"Last interrupt:  {lastInterrupt}");
            sb.AppendLine();
            sb.AppendLine("[1] move e1-f1    [2] capture e1xe2    [3] castle e1-g1");
            sb.AppendLine("[4] opponent move (interrupts)    [R] reset");
            sb.Append("Quest:  A move · B capture · X castle · Y opponent · L-grip mode · R-grip flag · R-stick reset");
            string text = sb.ToString();
            if (text == panelText) return;
            panelText = text;
            panel.text = text;
        }
    }
}
