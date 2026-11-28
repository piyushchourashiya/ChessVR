using UnityEngine.InputSystem;
using XRCommonUsages = UnityEngine.XR.CommonUsages;
using XRInputDevice = UnityEngine.XR.InputDevice;
using XRInputDevices = UnityEngine.XR.InputDevices;
using XRNode = UnityEngine.XR.XRNode;
using XRBoolUsage = UnityEngine.XR.InputFeatureUsage<bool>;

namespace ChessVR.Greybox
{
    /// <summary>
    /// The bench's controls. The keyboard goes through the Input System; Quest controllers are read through
    /// Unity's XR input API, which works with OpenXR and needs no extra packages or bindings.
    /// Call <see cref="Poll"/> once per frame, then read the flags.
    /// </summary>
    internal sealed class InputBindings
    {
        public bool Move, Capture, Castle, Opponent, CycleMode, ToggleFlag, Reset;

        bool prevA, prevB, prevX, prevY, prevLeftGrip, prevRightGrip, prevRightStick;

        public void Poll()
        {
            // Read every controller button each frame so the "was it down last frame" state stays right.
            XRInputDevice right = XRInputDevices.GetDeviceAtXRNode(XRNode.RightHand);
            XRInputDevice left = XRInputDevices.GetDeviceAtXRNode(XRNode.LeftHand);
            bool a = Edge(Button(right, XRCommonUsages.primaryButton), ref prevA);
            bool b = Edge(Button(right, XRCommonUsages.secondaryButton), ref prevB);
            bool x = Edge(Button(left, XRCommonUsages.primaryButton), ref prevX);
            bool y = Edge(Button(left, XRCommonUsages.secondaryButton), ref prevY);
            bool leftGrip = Edge(Button(left, XRCommonUsages.gripButton), ref prevLeftGrip);
            bool rightGrip = Edge(Button(right, XRCommonUsages.gripButton), ref prevRightGrip);
            bool rightStick = Edge(Button(right, XRCommonUsages.primary2DAxisClick), ref prevRightStick);

            Keyboard kb = Keyboard.current;
            Move = Pressed(kb, Key.Digit1) || Pressed(kb, Key.Numpad1) || a;
            Capture = Pressed(kb, Key.Digit2) || Pressed(kb, Key.Numpad2) || b;
            Castle = Pressed(kb, Key.Digit3) || Pressed(kb, Key.Numpad3) || x;
            Opponent = Pressed(kb, Key.Digit4) || Pressed(kb, Key.Numpad4) || y;
            CycleMode = Pressed(kb, Key.Q) || leftGrip;
            ToggleFlag = Pressed(kb, Key.F) || rightGrip;
            Reset = Pressed(kb, Key.R) || rightStick;
        }

        static bool Pressed(Keyboard kb, Key key) => kb != null && kb[key].wasPressedThisFrame;

        static bool Button(XRInputDevice device, XRBoolUsage usage) =>
            device.isValid && device.TryGetFeatureValue(usage, out bool pressed) && pressed;

        static bool Edge(bool now, ref bool previous)
        {
            bool pressed = now && !previous;
            previous = now;
            return pressed;
        }
    }
}
