---
name: godot-game-development
description: Make games with the Godot Engine 4 and GDScript, covering project structure with scenes and nodes, GDScript syntax and static typing, signals, input actions, 2D and 3D movement with CharacterBody2D/3D, physics layers and collisions, animation (AnimationPlayer, AnimatedSprite2D, tweens), UI with Control nodes and themes, autoload singletons, resources for data, saving and loading, audio, export to desktop, web and mobile, performance, and C# notes. Use when someone is building a game in Godot, learning GDScript, or fixing movement, collision, signal or export problems.
---

# Godot Game Development

## 1. Context

Godot version (4.x syntax differs a lot from 3.x: `CharacterBody2D` replaced `KinematicBody2D`, `velocity` is a property, `@export`/`@onready` annotations), GDScript or C# (.NET build), 2D or 3D, target platforms, and the exact error from the Output/Debugger panel.

## 2. Scenes and nodes

Everything is a tree of nodes; scenes are reusable node trees (player, enemy, bullet, level, UI). Compose small scenes and instance them; one script per node with a single responsibility. Communicate "down" by calling child methods and "up" by emitting signals; use groups (`add_to_group("enemies")`, `get_tree().get_nodes_in_group(...)`) for broadcast. Autoloads (singletons) for global game state, audio and scene switching, kept small.

## 3. Movement (2D platformer example)

```gdscript
extends CharacterBody2D

@export var speed: float = 220.0
@export var jump_velocity: float = -420.0
var gravity: float = ProjectSettings.get_setting("physics/2d/default_gravity")  # 4.3+ templates use get_gravity()

@onready var sprite: AnimatedSprite2D = $AnimatedSprite2D

func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y += gravity * delta
	if Input.is_action_just_pressed("jump") and is_on_floor():
		velocity.y = jump_velocity
	var direction := Input.get_axis("move_left", "move_right")
	velocity.x = direction * speed if direction != 0.0 else move_toward(velocity.x, 0.0, speed)
	move_and_slide()
	if direction != 0.0:
		sprite.flip_h = direction < 0.0
	sprite.play("run" if direction != 0.0 and is_on_floor() else ("jump" if not is_on_floor() else "idle"))
```
Define input actions (`move_left`, `move_right`, `jump`) in Project Settings → Input Map. Movement and physics in `_physics_process` (fixed timestep); visuals and non-physics logic in `_process`. Use static types (`: float`, `:=`) for clarity and performance.

## 4. Collisions and physics

Collision **layers** (what I am) and **masks** (what I detect) set per body/area; name layers in Project Settings. `Area2D/3D` with `body_entered` signals for pickups, hurtboxes and triggers; `RigidBody` for physics-driven objects; `RayCast2D/3D` for line-of-sight and ground checks. Common bug: mask/layer mismatch or a missing `CollisionShape`.

## 5. Signals

```gdscript
signal health_changed(new_value: int)
var health: int = 100

func take_damage(amount: int) -> void:
	health = maxi(health - amount, 0)
	health_changed.emit(health)
```
Connect in the editor or in code (`player.health_changed.connect(hud.update_health)`). Prefer signals over polling and over deep `get_node("../../..")` paths.

## 6. Animation, UI, audio

AnimationPlayer for keyframed properties (and calling methods), AnimatedSprite2D for frame animation, `create_tween()` for quick procedural motion; Control nodes with containers (VBox/HBox/Grid/Margin) and anchors for responsive UI, a Theme resource for consistent styling; `AudioStreamPlayer` with buses (Master/Music/SFX) for volume settings.

## 7. Data, saving and scenes

Custom `Resource` classes (`class_name ItemData extends Resource` with `@export` fields) for items/enemies/levels editable in the inspector. Save games with `FileAccess` + JSON or `ResourceSaver`/`ConfigFile` to `user://` (avoid loading untrusted `Resource` files from players, which can execute code). Scene changes with `get_tree().change_scene_to_file()` or a loading scene using `ResourceLoader.load_threaded_request` for large levels.

## 8. Performance and export

Profile with the built-in profiler and monitors; object pooling for many bullets, `VisibleOnScreenNotifier2D/3D` to pause off-screen work, avoid per-frame `get_node` lookups (cache with `@onready`), use TileMapLayer for tile levels (4.3+; TileMap is deprecated). Export: install export templates matching the editor version, configure presets (Windows, macOS with signing/notarization, Linux, Web (Thread Support off, the default since 4.3, avoids needing COOP/COEP headers; C# projects can't export to Web in Godot 4), Android with SDK and keystore, iOS via Xcode on a Mac).

## Output

Scene tree layouts, typed GDScript (or C#) scripts with comments, input map and collision layer settings, signal wiring, and step-by-step editor instructions where needed, for the stated Godot version.
