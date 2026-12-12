---
name: unity-game-development
description: Build games in Unity with C#, covering project structure, MonoBehaviour lifecycle, input (Input System), physics and character controllers, ScriptableObjects for data, prefabs and scenes, UI, animation, audio, saving, performance profiling, mobile and WebGL builds, and debugging common errors. Use when someone is making a Unity game, writing Unity C# scripts, or fixing Unity bugs and performance problems.
---

# Unity Game Development

## 1. Context first

Unity version (e.g. Unity 6 / 2022 LTS), render pipeline (URP, HDRP, Built-in), 2D or 3D, target platforms, input system (new Input System package vs. legacy `Input`), and any frameworks already used. Match existing conventions and folder structure.

## 2. Script basics

```csharp
using UnityEngine;

[RequireComponent(typeof(Rigidbody))]
public class PlayerMover : MonoBehaviour
{
    [SerializeField] float speed = 5f;
    Rigidbody rb;
    Vector2 moveInput;

    void Awake() => rb = GetComponent<Rigidbody>();

    // Called by PlayerInput set to Send/Broadcast Messages. For "Invoke Unity Events" use:
    // public void OnMove(InputAction.CallbackContext ctx) => moveInput = ctx.ReadValue<Vector2>();
    public void OnMove(UnityEngine.InputSystem.InputValue value) => moveInput = value.Get<Vector2>();

    void FixedUpdate()
    {
        Vector3 move = new Vector3(moveInput.x, 0f, moveInput.y) * speed;
        rb.linearVelocity = new Vector3(move.x, rb.linearVelocity.y, move.z); // Unity 6; use rb.velocity in older versions
    }
}
```
Lifecycle: `Awake` (own references) → `OnEnable` → `Start` (references to others) → `Update` (input, non-physics per frame) / `FixedUpdate` (physics) / `LateUpdate` (camera follow). Multiply movement by `Time.deltaTime` in `Update`; not in `FixedUpdate` when setting velocity. Use `[SerializeField] private` fields instead of public fields for Inspector values.

## 3. Architecture that scales

- **Prefabs** for reusable objects; prefab variants for variations.
- **ScriptableObjects** for data (weapon stats, enemy configs, item databases) and for decoupled events.
- Small components with single responsibilities; avoid one giant `GameManager`. Communicate via events (C# events/UnityEvents) rather than searching every frame (`FindObjectOfType` is obsolete in Unity 6; use `FindFirstObjectByType`/`FindAnyObjectByType` sparingly, e.g. once in `Awake`).
- Cache `GetComponent` results; never call `Find*` in `Update`.
- Scenes for levels/menus; additive loading for shared systems; `DontDestroyOnLoad` sparingly.

## 4. Physics and movement

Rigidbody for physics-driven objects (move in `FixedUpdate`), CharacterController for kinematic characters, colliders on the right layers with a collision matrix, triggers (`OnTriggerEnter`) need a Rigidbody on at least one object. Use interpolation on the player's Rigidbody for smooth camera follow. Raycasts with layer masks for ground checks and shooting.

## 5. Common errors

- **NullReferenceException**: unassigned Inspector field, destroyed object, or wrong execution order. Check the line in the stack trace, add `[RequireComponent]`, validate in `Awake`.
- **MissingReferenceException**: accessing a destroyed object (check `if (obj)` / unsubscribe events in `OnDisable`/`OnDestroy`).
- Script not running: component disabled, GameObject inactive, class name ≠ file name, compile errors elsewhere in the Console.
- Physics jitter: moving a Rigidbody's transform directly, or camera updating in `Update` while the body moves in `FixedUpdate`.

## 6. Saving

`JsonUtility`/Newtonsoft JSON to `Application.persistentDataPath`, versioned save data, write to a temp file then replace to avoid corruption; PlayerPrefs only for small settings.

## 7. Performance

Profile first (Window → Analysis → Profiler, on the target device). Usual wins: reduce per-frame allocations (no LINQ/string concatenation in `Update`), object pooling (`UnityEngine.Pool.ObjectPool<T>`), fewer draw calls (static batching, GPU instancing, SRP Batcher in URP, texture atlases), LODs and occlusion culling, compressed textures sized for the platform, and baked lighting on mobile. Check the Frame Debugger for draw calls.

## 8. Builds

Build Profiles/Build Settings: add scenes, platform switch, player settings (company/product name, icons, bundle ID). Mobile: Android SDK/JDK via Unity Hub modules, IL2CPP + ARM64 for Google Play (which also requires a current target API level and 16 KB page-size support, so use a recent Unity 6 or 2022.3 patch); iOS builds produce an Xcode project (Mac required). Web (called WebGL before Unity 6): compression settings must match the web server's headers; test memory limits.

## Output

C# scripts with comments on where to attach them, Inspector setup steps, scene/prefab structure, and how to test in Play mode.
