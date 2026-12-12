---
name: discord-bot-development
description: Build and host Discord bots with discord.js or discord.py, covering creating the application and bot in the Developer Portal, OAuth2 invite scopes and permissions, gateway intents (including privileged intents), slash commands and their registration, buttons, select menus and modals, embeds, event handling, rate limits, sharding basics, storing data, hosting, and keeping the token safe. Use when someone wants to make a Discord bot, add slash commands, or fix a bot that doesn't respond.
---

# Discord Bot Development

## 1. Setup

1. Developer Portal → New Application → **Bot** → Reset Token: copy the token, which is shown once. Store it in an environment variable or `.env`, never in code or git, and reset it immediately if leaked.
2. Enable **privileged intents** only if needed (Message Content, Server Members, Presence); unverified bots are capped at 100 servers; growing past that needs verification, and each privileged intent needs separate approval.
3. Invite URL: OAuth2 → URL Generator with scopes `bot` and `applications.commands`, and only the permissions the bot needs (avoid Administrator).

## 2. Slash commands (preferred over message prefixes)

discord.js (v14), as an ES module (`"type": "module"` in package.json or a `.mjs` file); load the token with `node --env-file=.env index.js` (Node 20.6+) or `import 'dotenv/config'`. In real projects, put command registration in a separate deploy script instead of running it on every start:
```javascript
import { Client, GatewayIntentBits, SlashCommandBuilder, REST, Routes, MessageFlags } from 'discord.js';
const ping = new SlashCommandBuilder().setName('ping').setDescription('Replies with Pong');

// Register (run once or on deploy). Guild commands update instantly; global ones can take time.
const rest = new REST().setToken(process.env.DISCORD_TOKEN);
await rest.put(Routes.applicationGuildCommands(process.env.CLIENT_ID, process.env.GUILD_ID), { body: [ping.toJSON()] });

const client = new Client({ intents: [GatewayIntentBits.Guilds] });
client.on('interactionCreate', async interaction => {
  if (!interaction.isChatInputCommand()) return;
  if (interaction.commandName === 'ping') {
    await interaction.reply({ content: 'Pong!', flags: MessageFlags.Ephemeral });
  }
});
client.login(process.env.DISCORD_TOKEN);
```
discord.py (2.x): `app_commands` with a `CommandTree`. Commands defined with `@tree.command()` are global; during development, in `setup_hook` call `tree.copy_global_to(guild=GUILD)` then `await tree.sync(guild=GUILD)` for instant updates (global sync alone can take time).

Rules: respond to an interaction within **3 seconds**, or `deferReply()` and follow up later (interaction tokens stay valid for 15 minutes). Use options with types and choices instead of parsing text. Set default member permissions on admin commands.

## 3. Components and embeds

Buttons, select menus and modals via action rows; handle them in the interaction handler by `customId` (encode IDs, not secrets). Embeds for rich messages (title, description, fields, colour, footer). Respect message and embed length limits.

## 4. Events and intents

Only subscribe to intents you need: `Guilds` for slash commands; `GuildMessages` + `MessageContent` (privileged) only if reading normal message text; `GuildMembers` (privileged) for member join events. Missing intents are the top reason a bot "sees nothing".

## 5. Data and reliability

SQLite/Postgres or a hosted DB for persistent data (not in-memory). Handle errors in every handler so one failure doesn't crash the bot; log errors. Libraries handle rate limits; avoid spamming API calls in loops. Sharding is required from 2,500 servers (libraries provide a ShardingManager / AutoShardedClient).

## 6. Hosting

A small VPS, a container platform or a home server with a process manager (pm2, systemd, Docker restart policies). Free tiers that sleep idle apps will disconnect a gateway bot; check the provider's terms. Keep dependencies updated; Discord API changes are announced in the developer changelog.

## 7. Rules and safety

Follow Discord's Developer Terms and Policy: no self-bots (automating user accounts), no scraping or storing message content beyond what the feature needs, a privacy policy if you store user data, respect server moderation. Don't build tools for spam, raids or mass DMs.

## Output

Project structure, the bot code for the requested features, command registration script, `.env` example, intents and permissions needed, and run/host instructions.
