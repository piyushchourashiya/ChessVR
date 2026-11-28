using System.Collections.Generic;
using System.IO;
using System.Linq;
using ChessVR.Clips;
using ChessVR.Greybox;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;

namespace ChessVR.EditorTools
{
    /// <summary>
    /// ChessVR ▸ Build Aztec King Greybox: saves the three Aztec King clip records as assets and builds the test
    /// scene. Safe to run again: it updates the existing records in place (keeping their asset IDs) and rebuilds
    /// the scene.
    /// </summary>
    public static class BuildAztecKingGreybox
    {
        const string Root = "Assets/ChessVR";
        const string SceneDir = Root + "/Scenes";
        const string ClipDir = Root + "/Clips/Aztecs";
        public const string ScenePath = SceneDir + "/AztecKingGreybox.unity";

        [MenuItem("ChessVR/Build Aztec King Greybox")]
        public static void Build()
        {
            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;

            EnsureFolder(SceneDir);
            EnsureFolder(Root + "/Clips");
            EnsureFolder(ClipDir);

            ClipRecord move = SaveRecord(AztecKingRecords.CreateMove());
            ClipRecord capture = SaveRecord(AztecKingRecords.CreateCapture());
            ClipRecord special = SaveRecord(AztecKingRecords.CreateSpecial());
            AssetDatabase.SaveAssets();

            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

            var light = new GameObject("Directional Light").AddComponent<Light>();
            light.type = LightType.Directional;
            light.intensity = 1.1f;
            light.shadows = LightShadows.Hard; // cheaper on Quest
            light.transform.rotation = Quaternion.Euler(55f, -35f, 0f);

            RenderSettings.ambientMode = AmbientMode.Trilight;
            RenderSettings.ambientSkyColor = new Color(0.55f, 0.62f, 0.70f);
            RenderSettings.ambientEquatorColor = new Color(0.42f, 0.42f, 0.40f);
            RenderSettings.ambientGroundColor = new Color(0.20f, 0.20f, 0.20f);

            var rigGo = new GameObject("Camera Rig");
            var rig = rigGo.AddComponent<SeatedCameraRig>();
            rigGo.transform.position = rig.seatedHeadPosition;
            var camGo = new GameObject("Main Camera") { tag = "MainCamera" };
            camGo.transform.SetParent(rigGo.transform, false);
            var cam = camGo.AddComponent<Camera>();
            cam.nearClipPlane = 0.02f;
            cam.fieldOfView = 60f;
            camGo.AddComponent<AudioListener>();
            camGo.transform.LookAt(rig.desktopLookAt);

            var benchGo = new GameObject("Clip Test Bench");
            benchGo.AddComponent<ClipPlayer>();
            var bench = benchGo.AddComponent<ClipTestBench>();
            bench.moveRecord = move;
            bench.captureRecord = capture;
            bench.specialRecord = special;

            EditorSceneManager.SaveScene(scene, ScenePath);
            AddToBuildSettings(ScenePath);

            Selection.activeGameObject = benchGo;
            Debug.Log($"ChessVR: built {ScenePath} and 3 clip records in {ClipDir}. Press Play, then 1 / 2 / 3 (see the panel for all controls).");
        }

        [MenuItem("ChessVR/Validate Clip Records")]
        public static void ValidateAll()
        {
            string[] guids = AssetDatabase.FindAssets("t:" + nameof(ClipRecord));
            int problems = 0;
            foreach (string guid in guids)
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                var record = AssetDatabase.LoadAssetAtPath<ClipRecord>(path);
                if (record == null) continue;
                var errors = new List<string>();
                if (record.Validate(errors)) continue;
                problems += errors.Count;
                foreach (string e in errors) Debug.LogWarning($"{path}: {e}", record);
            }
            Debug.Log(problems == 0
                ? $"ChessVR: {guids.Length} clip record(s) checked, no problems."
                : $"ChessVR: {guids.Length} clip record(s) checked, {problems} problem(s). See the warnings above.");
        }

        static ClipRecord SaveRecord(ClipRecord fresh)
        {
            string path = $"{ClipDir}/{fresh.id}.asset";
            var existing = AssetDatabase.LoadAssetAtPath<ClipRecord>(path);
            if (existing == null)
            {
                AssetDatabase.CreateAsset(fresh, path);
                return fresh;
            }
            EditorUtility.CopySerialized(fresh, existing);
            existing.name = Path.GetFileNameWithoutExtension(path);
            Object.DestroyImmediate(fresh);
            EditorUtility.SetDirty(existing);
            return existing;
        }

        static void EnsureFolder(string path)
        {
            if (AssetDatabase.IsValidFolder(path)) return;
            string parent = Path.GetDirectoryName(path)?.Replace('\\', '/');
            if (!string.IsNullOrEmpty(parent)) EnsureFolder(parent);
            AssetDatabase.CreateFolder(parent, Path.GetFileName(path));
        }

        static void AddToBuildSettings(string path)
        {
            List<EditorBuildSettingsScene> scenes = EditorBuildSettings.scenes.ToList();
            if (scenes.Any(s => s.path == path)) return;
            scenes.Insert(0, new EditorBuildSettingsScene(path, true));
            EditorBuildSettings.scenes = scenes.ToArray();
        }
    }
}
