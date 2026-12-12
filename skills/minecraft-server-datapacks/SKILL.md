---
name: minecraft-server-datapacks
description: Help players and admins run Minecraft Java Edition servers and write commands and datapacks, covering server choices (vanilla, Paper, Fabric, Forge/NeoForge, Bedrock Dedicated Server, Geyser for crossplay), setup and memory flags, server.properties, whitelist and operators, backups, plugins vs. mods, performance (view distance, simulation distance, pre-generation, profiling with spark), security (online mode, whitelisting, keeping software updated), commands (execute, selectors and arguments, scoreboards, NBT/data components, tellraw JSON text), function files and tags, datapack structure and pack format versions, command blocks, and troubleshooting crashes and lag. Use when someone is setting up a Minecraft server, choosing between plugins and mods, writing commands or a datapack, or fixing server lag or crashes.
---

# Minecraft Servers and Datapacks

## 1. Context

Edition (Java or Bedrock) and exact game version (e.g. 1.21.x; commands and datapack formats change between versions), number of players, hosting (home PC, VPS, managed host), whether friends are on Bedrock (consoles/phones), what they want (vanilla survival, plugins, modpack), and the exact error or log lines.

## 2. Server software

- **Vanilla**: official server jar; datapacks only.
- **Paper** (or forks like Purpur): high-performance vanilla-compatible server with Bukkit/Spigot/Paper plugins; most popular for multiplayer survival and minigames.
- **Fabric** / **Forge** / **NeoForge**: mod loaders; mods require clients to install matching mods (except server-side-only mods).
- **Bedrock Dedicated Server**: official Bedrock server (add-ons/behavior packs).
- **Geyser** (+ Floodgate): lets Bedrock players join a Java server.
- Proxies (Velocity) for linking multiple servers.

## 3. Setup basics

Install the Java version the game version requires (1.20.5–1.21.x need Java 21; newer year-numbered releases such as 26.1 need a newer Java, so check the release notes). Start script example:
```bash
java -Xms4G -Xmx4G -jar paper.jar --nogui
```
Give enough RAM but not all of the machine's memory (small survival servers often run well with 4–8 GB); Paper's docs recommend Aikar's JVM flags. Accept the EULA (`eula.txt`), configure `server.properties` (motd, max-players, difficulty, view-distance, simulation-distance, white-list, online-mode). Port forward TCP 25565 only if hosting at home and you understand the risk; consider a tunnel service or a host instead.

## 4. Security and admin

- Keep `online-mode=true` (authenticates accounts) unless behind a properly configured proxy.
- Use the whitelist for private servers (`/whitelist on`, `/whitelist add Name`); op only trusted people (`/op`), and use permission plugins (LuckPerms) instead of op for staff on Paper.
- Keep server software and plugins updated; download plugins only from trusted sources (official sites, Modrinth, Hangar, SpigotMC, CurseForge) because malicious plugins/mods exist.
- **Backups**: automate world backups (stop or `save-off`/`save-all` during copy), keep copies off the machine, and test restores.

## 5. Performance

Lower `simulation-distance` (e.g. 6–8) and `view-distance` (e.g. 8–10); pre-generate the world (Chunky plugin/mod) so exploration doesn't create lag; limit entity farms and redstone clocks; profile with **spark** (`/spark profiler`) to find laggy plugins, entities or chunks; check TPS/MSPT (20 TPS, under 50 ms per tick is healthy); use SSD storage.

## 6. Commands

- **Selectors**: `@p` nearest, `@a` all players, `@r` random, `@e` entities, `@s` self, `@n` nearest entity (1.21+); arguments like `@e[type=zombie,distance=..10,limit=1,sort=nearest]`, `@a[tag=red,scores={kills=5..}]`.
- **execute**: `execute as @a at @s if block ~ ~-1 ~ minecraft:gold_block run effect give @s minecraft:speed 1 1 true`.
- **Scoreboards**: `scoreboard objectives add kills playerKillCount`, `scoreboard players add @s points 1`, display with `scoreboard objectives setdisplay sidebar kills`.
- **Text**: `tellraw @a {"text":"Round starts!","color":"gold","bold":true}` (since 1.21.5, text components use SNBT and `clickEvent`/`hoverEvent` became `click_event`/`hover_event` with new fields; check your version).
- **Items**: since 1.20.5, item NBT was replaced by **data components**: `give @p minecraft:diamond_sword[minecraft:enchantments={"minecraft:sharpness":5}]` on 1.21.5+ (1.20.5–1.21.4 used `enchantments={levels:{...}}`); syntax keeps changing, so check the wiki for your version.

## 7. Datapacks

Structure:
```
mypack/
  pack.mcmeta
  data/
    mypack/
      function/
        load.mcfunction
        tick.mcfunction
    minecraft/
      tags/
        function/
          load.json
          tick.json
```
`pack.mcmeta`:
```json
{ "pack": { "pack_format": 48, "description": "My pack" } }
```
The `pack_format` number must match the game version (e.g. 48 was 1.21–1.21.1; check the wiki table for your version; 1.21.9+ uses `min_format`/`max_format` in pack.mcmeta instead). In 1.21+, folder names are singular (`function`, not `functions`). `load.json`: `{"values": ["mypack:load"]}`; `tick.json` runs every tick: keep tick functions light (use scheduled functions or score timers). Put the pack in `world/datapacks/`, then `/reload` and check `/datapack list`.

Example `load.mcfunction`:
```
scoreboard objectives add timer dummy
tellraw @a {"text":"My pack loaded","color":"green"}
```

## 8. Troubleshooting

- "Unsupported class file major version": wrong Java version.
- Server crashes on start after adding mods: mismatched loader/game versions or missing dependencies: read the crash report in `crash-reports/` and `logs/latest.log`.
- Players can't connect: firewall/port forwarding, wrong IP, online-mode/Geyser settings, version mismatch.
- Datapack not loading: wrong `pack_format`, plural folder names in 1.21+, JSON errors (validate), or functions failing to parse (check the log after `/reload`).
- Lag: spark profile, entity counts (`/kill` carefully with specific selectors only), pre-generate.

## Output

Server software recommendation, setup scripts and `server.properties` settings, security and backup checklist, performance tuning, working commands for their version, complete datapack file trees and contents, and log-based troubleshooting steps.
