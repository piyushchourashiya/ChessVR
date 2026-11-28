using System.Collections.Generic;
using UnityEngine;
using UnityEngine.XR;

namespace ChessVR.Greybox
{
    /// <summary>
    /// A seated viewpoint at White's side of the board.
    /// - With a headset running (OpenXR), the child camera follows the head pose. Tracking is relative to where the
    ///   head starts, so the rig's position is the seated head position.
    /// - Without one (e.g. the Editor on macOS), the camera looks down at the board from the same place.
    /// </summary>
    public sealed class SeatedCameraRig : MonoBehaviour
    {
        public Vector3 seatedHeadPosition = new Vector3(0f, 1.15f, -0.55f);
        public Vector3 desktopLookAt = new Vector3(0f, 0.75f, 0.04f);

        Camera cam;
        bool xrActive;

        void Awake()
        {
            cam = GetComponentInChildren<Camera>();
            transform.SetPositionAndRotation(seatedHeadPosition, Quaternion.identity);
        }

        void Start()
        {
            xrActive = XRSettings.isDeviceActive;
            if (cam == null) return;

            if (xrActive)
            {
                var subsystems = new List<XRInputSubsystem>();
                SubsystemManager.GetSubsystems(subsystems);
                foreach (XRInputSubsystem s in subsystems)
                {
                    s.TrySetTrackingOriginMode(TrackingOriginModeFlags.Device);
                    s.TryRecenter();
                }
                Application.onBeforeRender += TrackHead;
            }
            else
            {
                cam.transform.localPosition = Vector3.zero;
                cam.transform.LookAt(desktopLookAt);
            }
        }

        void OnDestroy() => Application.onBeforeRender -= TrackHead;

        void Update()
        {
            if (xrActive) TrackHead();
        }

        void TrackHead()
        {
            if (cam == null) return;
            InputDevice hmd = InputDevices.GetDeviceAtXRNode(XRNode.CenterEye);
            if (!hmd.isValid) hmd = InputDevices.GetDeviceAtXRNode(XRNode.Head);
            if (!hmd.isValid) return;
            if (hmd.TryGetFeatureValue(CommonUsages.centerEyePosition, out Vector3 p)) cam.transform.localPosition = p;
            if (hmd.TryGetFeatureValue(CommonUsages.centerEyeRotation, out Quaternion r)) cam.transform.localRotation = r;
        }
    }
}
