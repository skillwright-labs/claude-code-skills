---
name: roblox-luau-scripting
description: Help creators build Roblox experiences with Luau in Roblox Studio, covering the client-server model (Script vs. LocalScript vs. ModuleScript, where each runs), the explorer hierarchy (Workspace, ReplicatedStorage, ServerScriptService, StarterPlayer, StarterGui), RemoteEvents and RemoteFunctions with server-side validation against exploiters, DataStoreService for saving player data safely (pcall, retries, session locking, UpdateAsync), leaderstats, tools and combat basics, UI with ScreenGui, tweens, physics and collisions, Luau type checking, performance (avoiding per-frame waste, task library instead of wait), monetization (game passes, developer products, ProcessReceipt), and debugging with the Output window. Use when someone is scripting a Roblox game, fixing a Luau error, saving player data, securing remotes, or adding game passes or developer products.
---

# Roblox Luau Scripting

## 1. Context

What they're building (obby, tycoon, simulator, combat, roleplay), where the script lives, whether it's a Script or LocalScript, the exact Output error with line number, and their experience level (many Roblox creators are young: keep explanations friendly and clear, and never ask for personal information or account passwords).

## 2. Client vs. server (the most important concept)

- **Script** (server): runs on Roblox servers; authoritative for game state, data, damage, currency. Put in ServerScriptService.
- **LocalScript** (client): runs on each player's device; input, camera, UI, local effects. Runs in StarterPlayerScripts, StarterCharacterScripts, StarterGui, or a player's Backpack/character.
- A Script with `RunContext` set to Client runs on the client wherever it's placed (e.g. in Workspace or ReplicatedStorage).
- **ModuleScript**: reusable code `require`d by either; put shared modules in ReplicatedStorage, server-only modules in ServerScriptService or ServerStorage.
- Changes made by a LocalScript to the world mostly don't replicate to the server (FilteringEnabled is always on). **Never trust the client.**

## 3. RemoteEvents safely

```lua
-- ReplicatedStorage has a RemoteEvent named "BuyItem"
-- Server (ServerScriptService)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local BuyItem = ReplicatedStorage:WaitForChild("BuyItem")
local PRICES = { Sword = 100, Shield = 75 }

BuyItem.OnServerEvent:Connect(function(player, itemName)
    if typeof(itemName) ~= "string" then return end          -- validate types
    local price = PRICES[itemName]
    if not price then return end                                -- validate values
    local coins = player:FindFirstChild("leaderstats") and player.leaderstats:FindFirstChild("Coins")
    if not coins or coins.Value < price then return end         -- server decides
    coins.Value -= price
    -- give the item from ServerStorage here
end)
```
```lua
-- Client (LocalScript)
game:GetService("ReplicatedStorage"):WaitForChild("BuyItem"):FireServer("Sword")
```
Never send prices, damage amounts or currency changes from the client; add rate limits/cooldowns on the server for spammable remotes.

## 4. Saving data (DataStoreService)

```lua
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local store = DataStoreService:GetDataStore("PlayerData_v1")

local function load(player)
    local ok, data = pcall(function()
        return store:GetAsync("user_" .. player.UserId)
    end)
    if not ok then
        warn("Load failed for", player.UserId, data)
        -- don't overwrite their save later with defaults: mark as not loaded
        return nil
    end
    return data or { Coins = 0 }
end

local function save(player, data, loadedOk)
    if not loadedOk then return end   -- never overwrite a save that failed to load
    local ok, err = pcall(function()
        store:UpdateAsync("user_" .. player.UserId, function(old)
            -- 'old' is the stored value: compare versions or merge here;
            -- return nil to cancel the write
            return data
        end)
    end)
    if not ok then warn("Save failed:", err) end
end

Players.PlayerRemoving:Connect(function(player) --[[ save ]] end)
game:BindToClose(function() --[[ save all players, wait for completion ]] end)
```
Key rules: always `pcall`; key by UserId; never save default data over a save that failed to load; save on leave and in `BindToClose`; periodic autosave; respect request limits; enable Studio API access (Game Settings → Security) to test. For production games, a proven library (e.g. ProfileStore/ProfileService) handles session locking and retries. Data stores don't work in unpublished places.

## 5. Leaderstats

```lua
Players.PlayerAdded:Connect(function(player)
    local leaderstats = Instance.new("Folder")
    leaderstats.Name = "leaderstats"   -- exact name shows on the leaderboard
    leaderstats.Parent = player
    local coins = Instance.new("IntValue")
    coins.Name = "Coins"
    coins.Parent = leaderstats
end)
```

## 6. Common patterns

- Touch parts: `part.Touched:Connect(function(hit) local humanoid = hit.Parent:FindFirstChildOfClass("Humanoid") ... end)` with a debounce table per player.
- Tweens: `TweenService:Create(part, TweenInfo.new(1), {Position = target}):Play()`.
- Waiting: use `task.wait()`, `task.spawn()`, `task.delay()` (not the deprecated `wait`, `spawn`, `delay`).
- Per-frame: `RunService.Heartbeat` (server/client) or `RunService.PreRender` (newer name for RenderStepped) or `BindToRenderStep` (client camera); keep work light.
- UI: ScreenGui in StarterGui, update from LocalScripts; scale with `UDim2` scale values and UIAspectRatioConstraint for different screens.

## 7. Monetization

Game passes (one-time perks: `MarketplaceService:UserOwnsGamePassAsync`), developer products (repeatable purchases: implement `MarketplaceService.ProcessReceipt` on the server, grant the item, persist it, and only return `PurchaseGranted` after it's saved; return `NotProcessedYet` on failure so Roblox retries). ```lua
-- Server: set ProcessReceipt once, in a single Script
local MarketplaceService = game:GetService("MarketplaceService")
local DOUBLE_COINS = 123456789   -- your developer product ID

MarketplaceService.ProcessReceipt = function(receiptInfo)
    local player = Players:GetPlayerByUserId(receiptInfo.PlayerId)
    if not player then
        return Enum.ProductPurchaseDecision.NotProcessedYet   -- retried when they rejoin
    end
    -- look up receiptInfo.PurchaseId in saved data; if already granted, return PurchaseGranted
    if receiptInfo.ProductId == DOUBLE_COINS then
        -- grant the perk, record PurchaseId in the player's data, and save
        local saved = true   -- replace with your save result
        if not saved then return Enum.ProductPurchaseDecision.NotProcessedYet end
    end
    return Enum.ProductPurchaseDecision.PurchaseGranted
end
```
Follow Roblox's community standards and rules for monetization (e.g. paid random items require disclosing odds and have regional restrictions).

## 8. Luau tips

Type annotations with `--!strict` for catching bugs; `local` everywhere; tables for data; `:` for methods; string interpolation with backticks (`` `Coins: {coins}` ``); `table.find`, `table.insert`, `ipairs`/`pairs` (or generalized iteration `for k, v in t do`).

## 9. Debugging

Read the Output window (View → Output): error message, script path and line. Common errors:
- "attempt to index nil with 'X'": the object doesn't exist yet: use `WaitForChild` or check for nil.
- "Infinite yield possible on WaitForChild": wrong name/path or it's created somewhere else (server vs. client).
- LocalScript not running: it's in a place where LocalScripts don't run (e.g. Workspace outside a character).
- DataStore errors in Studio: enable API services or publish the place.
Use breakpoints and `print` debugging; test with multiple players (Test → Clients and Servers).

## Output

Complete, commented Script/LocalScript/ModuleScript code with where to put each, remote validation patterns, safe data saving, UI and gameplay snippets, monetization handlers, and fixes for Output errors.
