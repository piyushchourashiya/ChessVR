using UnityEngine;

namespace ChessVR.Greybox
{
    /// <summary>
    /// An 8×8 board with 8 cm squares on a seated-height table, built from primitives.
    /// White (the Aztec player) sits on the −Z side; files run along +X, ranks along +Z.
    /// The transform sits at the top of the board's base slab.
    /// </summary>
    public sealed class GreyboxBoard : MonoBehaviour
    {
        public const float SquareSize = 0.08f;
        const float SquareThickness = 0.006f;
        const float SlabHalfSize = 0.35f;
        const float SlabThickness = 0.03f;

        static readonly Color LightSquare = Prim.Hex("#D9CFB8"); // limestone
        static readonly Color DarkSquare = Prim.Hex("#4A4540");  // basalt
        static readonly Color Slab = Prim.Hex("#2B2622");
        static readonly Color Table = Prim.Hex("#6B4A2B");
        static readonly Color Lake = Prim.Hex("#1E3A40");
        static readonly Color LabelColor = Prim.Hex("#CFC6B0");

        public static GreyboxBoard Build(Transform parent, Vector3 localPosition)
        {
            var go = new GameObject("Greybox Board");
            go.transform.SetParent(parent, false);
            go.transform.localPosition = localPosition;
            var board = go.AddComponent<GreyboxBoard>();
            board.Create();
            return board;
        }

        void Create()
        {
            Transform t = transform;
            float boardHeight = t.position.y;

            // Floor ("lake") and table, both resting on world y = 0.
            Prim.Make(PrimitiveType.Cube, "Lake Floor", t, new Vector3(0f, -boardHeight - 0.01f, 0f), new Vector3(10f, 0.02f, 10f), Lake);
            float tableHeight = boardHeight - SlabThickness;
            Prim.Make(PrimitiveType.Cube, "Table", t, new Vector3(0f, -SlabThickness - tableHeight * 0.5f, 0f), new Vector3(1.1f, tableHeight, 0.9f), Table);
            Prim.Make(PrimitiveType.Cube, "Board Slab", t, new Vector3(0f, -SlabThickness * 0.5f, 0f), new Vector3(SlabHalfSize * 2f, SlabThickness, SlabHalfSize * 2f), Slab);

            var squares = new GameObject("Squares").transform;
            squares.SetParent(t, false);
            for (int file = 0; file < 8; file++)
            {
                for (int rank = 0; rank < 8; rank++)
                {
                    bool dark = (file + rank) % 2 == 0; // a1 is dark
                    Prim.Make(PrimitiveType.Cube, SquareName(file, rank), squares,
                        new Vector3((file - 3.5f) * SquareSize, SquareThickness * 0.5f, (rank - 3.5f) * SquareSize),
                        new Vector3(SquareSize, SquareThickness, SquareSize),
                        dark ? DarkSquare : LightSquare);
                }
            }

            // Labels lie flat in the slab's margin, readable from White's side.
            float margin = SquareSize * 4f + (SlabHalfSize - SquareSize * 4f) * 0.5f;
            for (int i = 0; i < 8; i++)
            {
                Text3D.Make("File " + (char)('a' + i), t, new Vector3((i - 3.5f) * SquareSize, 0.001f, -margin), new Vector3(90f, 0f, 0f),
                    ((char)('a' + i)).ToString(), 0.0025f, LabelColor);
                Text3D.Make("Rank " + (i + 1), t, new Vector3(-margin, 0.001f, (i - 3.5f) * SquareSize), new Vector3(90f, 0f, 0f),
                    (i + 1).ToString(), 0.0025f, LabelColor);
            }
        }

        /// <summary>World position of a square's centre, on top of the square.</summary>
        public Vector3 Square(int file, int rank) =>
            transform.TransformPoint(new Vector3((file - 3.5f) * SquareSize, SquareThickness, (rank - 3.5f) * SquareSize));

        /// <summary>World position of a square in algebraic notation, e.g. "e1".</summary>
        public Vector3 Square(string algebraic)
        {
            if (string.IsNullOrEmpty(algebraic) || algebraic.Length != 2)
                throw new System.ArgumentException($"Not a square: '{algebraic}'");
            int file = char.ToLowerInvariant(algebraic[0]) - 'a';
            int rank = algebraic[1] - '1';
            if (file < 0 || file > 7 || rank < 0 || rank > 7)
                throw new System.ArgumentException($"Not a square: '{algebraic}'");
            return Square(file, rank);
        }

        static string SquareName(int file, int rank) => $"{(char)('a' + file)}{rank + 1}";
    }
}
