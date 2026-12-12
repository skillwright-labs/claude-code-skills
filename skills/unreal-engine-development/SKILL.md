---
name: unreal-engine-development
description: Help build games and interactive projects in Unreal Engine 5 with Blueprints and C++, covering project setup and templates, the gameplay framework (Actors, Pawns, Characters, Controllers, GameMode, GameState, PlayerState), Blueprint best practices, C++ classes with UPROPERTY/UFUNCTION, Enhanced Input, collision and tracing, UI with UMG, animation Blueprints, Nanite and Lumen considerations, the Gameplay Ability System overview, replication basics for multiplayer, performance profiling, and packaging. Use when someone is working in Unreal Engine, writing Blueprints or Unreal C++, or debugging gameplay, input, collision, replication or packaging issues.
---

# Unreal Engine Development

## 1. Context

Engine version (UE 5.x; APIs and defaults shift between minor versions), Blueprint-only or C++ project, template used, target platforms, single-player or multiplayer, and the exact error from the Output Log, Message Log or compiler. Respect licensing: Unreal's EULA royalty terms and Fab asset licences (the Unreal Marketplace closed in 2024) (check current terms).

## 2. Gameplay framework

- **GameMode** (server-only rules), **GameState** (replicated match state), **PlayerController** (input and player intent, persists across pawn possession), **PlayerState** (replicated per-player data), **Pawn/Character** (the controllable body; Character adds CharacterMovementComponent), **HUD/UMG widgets** for UI.
- Put logic where it belongs: input in the controller or pawn, rules in GameMode, shared state in GameState/PlayerState, reusable behaviour in **Actor Components**.

## 3. Blueprints vs. C++

Blueprints for iteration, designers and content logic; C++ for core systems, performance-critical code and anything complex to maintain in graphs. A common pattern: C++ base classes exposing properties and functions, Blueprint subclasses for tuning and visuals.

```cpp
// HealthComponent.h
#pragma once
#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "HealthComponent.generated.h"

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnHealthChanged, float, NewHealth);

UCLASS(ClassGroup=(Custom), meta=(BlueprintSpawnableComponent))
class MYGAME_API UHealthComponent : public UActorComponent
{
    GENERATED_BODY()
public:
    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Health")
    float MaxHealth = 100.f;

    UPROPERTY(BlueprintAssignable, Category="Health")
    FOnHealthChanged OnHealthChanged;

    UFUNCTION(BlueprintCallable, Category="Health")
    void ApplyDamage(float Amount);

protected:
    virtual void BeginPlay() override;

private:
    UPROPERTY(VisibleInstanceOnly, Category="Health")
    float Health = 0.f;
};
```
```cpp
// HealthComponent.cpp
#include "HealthComponent.h"

void UHealthComponent::BeginPlay()
{
    Super::BeginPlay();
    Health = MaxHealth;
}

void UHealthComponent::ApplyDamage(float Amount)
{
    if (Amount <= 0.f || Health <= 0.f) return;
    Health = FMath::Clamp(Health - Amount, 0.f, MaxHealth);
    OnHealthChanged.Broadcast(Health);
}
```
Replace `MYGAME_API` with your module's API macro. For multiplayer, replicate health: `SetIsReplicatedByDefault(true)` in the constructor, `UPROPERTY(ReplicatedUsing=OnRep_Health)`, register it in `GetLifetimeReplicatedProps` with `DOREPLIFETIME` (`#include "Net/UnrealNetwork.h"`), and broadcast the delegate from `OnRep_Health` too. `UPROPERTY` on UObject pointers so the garbage collector tracks them (`TObjectPtr<>` for member pointers in UE5); Live Coding for small changes, full rebuild (close the editor) after header/reflection changes; regenerate project files if the IDE loses track.

## 4. Blueprint hygiene

Functions and macros instead of spaghetti, comments and reroute nodes, avoid heavy work on Event Tick (use timers, events, or tick intervals), use interfaces or event dispatchers instead of casting everywhere, cache references, validate with `IsValid` before use, and use Data Assets/Data Tables for tunable data.

## 5. Input, collision, UI

**Enhanced Input**: Input Actions + Input Mapping Contexts added to the local player subsystem (the default in UE5 templates). Collision: object channels/presets, "Block" vs. "Overlap" (an overlap fires when neither side Ignores the other and at least one responds Overlap; both components need "Generate Overlap Events" on), line/sphere traces on trace channels for hits and interaction. UMG widgets created by the controller/HUD, bound via events rather than per-frame bindings.

## 6. Rendering and performance

Nanite for high-poly static meshes (and, in newer versions, more mesh types), Lumen for dynamic GI/reflections (costly on low-end hardware: provide scalability settings), World Partition for large worlds. Profile before optimizing: `stat unit`, `stat gpu`, Unreal Insights, GPU Visualizer; common wins are reducing draw calls, LODs/HLODs, culling, texture sizes, and tick usage.

## 7. Multiplayer basics

Server-authoritative: the server owns gameplay state; replicate properties (`UPROPERTY(Replicated)` / `ReplicatedUsing=OnRep_...` with `GetLifetimeReplicatedProps`), RPCs (`Server` reliable only for important events, validate input; `Client`; `NetMulticast` for cosmetic events), test with multiple PIE clients and simulated latency. The Gameplay Ability System suits ability-heavy games but has a learning curve.

## 8. Packaging

Set the default maps, cook content for the platform, fix warnings in the Message Log, use Development vs. Shipping configurations appropriately, include required prerequisites, and test the packaged build (not just PIE).

## Output

Blueprint steps (node by node) or C++ code with headers and source, where each piece belongs in the gameplay framework, editor settings to change, and debugging steps using engine tools, noting the engine version assumed.
