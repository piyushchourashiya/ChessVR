using ChessVR.Clips;
using UnityEngine;

namespace ChessVR.Greybox
{
    /// <summary>
    /// Greybox Aztec pieces made from primitives, in the civ kit's palette (docs/piece-clips/pilot/aztecs.md).
    /// Each piece's pivot is the centre of its base. It faces +Z (towards the opponent when playing White).
    /// The named empty transforms (Cloak, Staff, Diadem, Paddles, Shields…) are the parts that clip steps animate.
    /// </summary>
    public static class AztecPieces
    {
        public static readonly Color Turquoise = Prim.Hex("#1A9E8F");
        public static readonly Color BrightTurquoise = Prim.Hex("#2EC4B6");
        public static readonly Color Quetzal = Prim.Hex("#2E7D32");
        public static readonly Color Cochineal = Prim.Hex("#B0182F");
        public static readonly Color Gold = Prim.Hex("#C9A227");
        static readonly Color Cotton = Prim.Hex("#E8DFC8");
        static readonly Color Skin = Prim.Hex("#8D5A3B");
        static readonly Color Wood = Prim.Hex("#6B4A2B");
        static readonly Color DarkWood = Prim.Hex("#4A3220");
        static readonly Color PaddleWood = Prim.Hex("#8B6A45");
        static readonly Color OpponentBase = Prim.Hex("#2E2E2E");
        static readonly Color OpponentBody = Prim.Hex("#555B66");
        static readonly Color OpponentHead = Prim.Hex("#6E7480");

        /// <summary>The base disc's radius. Keep pieces at least two radii apart when they pass each other.</summary>
        public const float BaseRadius = 0.026f;

        /// <summary>Huey Tlatoani: cotton robe, turquoise cloak, turquoise diadem, feathered staff. About 12 cm tall.</summary>
        public static Transform BuildKing(Transform parent)
        {
            Transform root = Root("Aztec King (Huey Tlatoani)", parent);
            Base(root, Cochineal);

            Prim.Make(PrimitiveType.Capsule, "Body", root, new Vector3(0f, 0.044f, 0f), new Vector3(0.032f, 0.038f, 0.032f), Cotton);
            Prim.Make(PrimitiveType.Cylinder, "Sash", root, new Vector3(0f, 0.045f, 0f), new Vector3(0.034f, 0.004f, 0.034f), Cochineal);

            Transform head = Prim.Part("Head", root, new Vector3(0f, 0.094f, 0f));
            Prim.Make(PrimitiveType.Sphere, "Head Mesh", head, Vector3.zero, Vector3.one * 0.022f, Skin);

            // The xiuhhuitzolli: a turquoise band with a pointed front.
            Transform diadem = Prim.Part("Diadem", root, new Vector3(0f, 0.101f, 0f));
            Prim.Make(PrimitiveType.Cylinder, "Diadem Band", diadem, Vector3.zero, new Vector3(0.024f, 0.004f, 0.024f), Turquoise);
            Prim.Make(PrimitiveType.Cube, "Diadem Peak", diadem, new Vector3(0f, 0.008f, 0.011f), new Vector3(0.008f, 0.014f, 0.003f), Turquoise);

            // Cloak pivots at the shoulders and hangs behind. Rotating +X lifts it out behind the king.
            Transform cloak = Prim.Part("Cloak", root, new Vector3(0f, 0.082f, -0.011f));
            Prim.Make(PrimitiveType.Cube, "Cloak Mesh", cloak, new Vector3(0f, -0.034f, -0.004f), new Vector3(0.044f, 0.068f, 0.005f), Turquoise);
            Prim.Make(PrimitiveType.Cube, "Cloak Border", cloak, new Vector3(0f, -0.066f, -0.004f), new Vector3(0.044f, 0.006f, 0.0055f), Quetzal);

            // Staff pivots at the right hand. Rotating +X tips the top forward (towards the target).
            Transform staff = Prim.Part("Staff", root, new Vector3(0.024f, 0.05f, 0.006f));
            Prim.Make(PrimitiveType.Cylinder, "Staff Pole", staff, new Vector3(0f, 0.012f, 0f), new Vector3(0.004f, 0.045f, 0.004f), Gold);
            Prim.Make(PrimitiveType.Sphere, "Staff Feathers", staff, new Vector3(0f, 0.062f, 0f), new Vector3(0.012f, 0.016f, 0.006f), Quetzal);
            Prim.Make(PrimitiveType.Sphere, "Staff Jewel", staff, new Vector3(0f, 0.054f, 0.002f), Vector3.one * 0.006f, Cochineal);

            return Finish(root);
        }

        /// <summary>War canoe (acalli) Rook: hull along the rank, crew, a wall of feathered shields, two paddles.</summary>
        public static Transform BuildCanoe(Transform parent)
        {
            Transform root = Root("Aztec Rook (War Canoe)", parent);
            Base(root, Cochineal);

            Transform hull = Prim.Part("Hull", root, new Vector3(0f, 0.014f, 0f));
            // A capsule laid along X: 6 cm long, 1.6 cm high, 2.8 cm wide.
            Prim.Make(PrimitiveType.Capsule, "Hull Mesh", hull, Vector3.zero, new Vector3(0.016f, 0.03f, 0.028f), Wood, new Vector3(0f, 0f, 90f));
            Prim.Make(PrimitiveType.Cube, "Hull Inside", hull, new Vector3(0f, 0.007f, 0f), new Vector3(0.048f, 0.002f, 0.018f), DarkWood);

            Transform crew = Prim.Part("Crew", root, new Vector3(0f, 0.022f, 0f));
            Prim.Make(PrimitiveType.Capsule, "Crew Body", crew, new Vector3(0f, 0.016f, 0f), new Vector3(0.012f, 0.016f, 0.012f), Cotton);
            Prim.Make(PrimitiveType.Sphere, "Crew Head", crew, new Vector3(0f, 0.036f, 0f), Vector3.one * 0.011f, Skin);
            Prim.Make(PrimitiveType.Cylinder, "Crew Headband", crew, new Vector3(0f, 0.039f, 0f), new Vector3(0.0115f, 0.0015f, 0.0115f), Cochineal);

            // Shields stand along the front gunwale, facing the opponent.
            Transform shields = Prim.Part("Shields", root, new Vector3(0f, 0.024f, 0.012f));
            Color[] shieldColours = { Cochineal, Turquoise, Quetzal };
            for (int i = 0; i < 3; i++)
            {
                Prim.Make(PrimitiveType.Cylinder, "Shield " + (i + 1), shields, new Vector3((i - 1) * 0.018f, 0.004f, 0f),
                    new Vector3(0.014f, 0.0015f, 0.014f), shieldColours[i], new Vector3(90f, 0f, 0f));
            }

            // Paddles hang from the rear gunwale. Rotating +X lifts the blades up and out behind.
            Transform paddles = Prim.Part("Paddles", root, new Vector3(0f, 0.024f, -0.012f));
            for (int i = 0; i < 2; i++)
            {
                Prim.Make(PrimitiveType.Cube, "Paddle " + (i + 1), paddles, new Vector3(i == 0 ? -0.016f : 0.016f, -0.01f, -0.003f),
                    new Vector3(0.003f, 0.03f, 0.007f), PaddleWood);
            }

            return Finish(root);
        }

        /// <summary>A plain grey piece for the other side: the capture victim and the opponent pawn.</summary>
        public static Transform BuildOpponentPiece(Transform parent, string name)
        {
            Transform root = Root(name, parent);
            Base(root, OpponentBase);
            Prim.Make(PrimitiveType.Cylinder, "Body", root, new Vector3(0f, 0.03f, 0f), new Vector3(0.03f, 0.024f, 0.03f), OpponentBody);
            Prim.Make(PrimitiveType.Sphere, "Head", root, new Vector3(0f, 0.064f, 0f), Vector3.one * 0.024f, OpponentHead);
            return Finish(root);
        }

        static Transform Root(string name, Transform parent)
        {
            var root = new GameObject(name).transform;
            root.SetParent(parent, false);
            return root;
        }

        static void Base(Transform root, Color trim)
        {
            Prim.Make(PrimitiveType.Cylinder, "Base", root, new Vector3(0f, 0.003f, 0f),
                new Vector3(BaseRadius * 2f, 0.003f, BaseRadius * 2f), trim);
        }

        static Transform Finish(Transform root)
        {
            root.gameObject.AddComponent<ClipPiece>();
            return root;
        }
    }
}
