---
name: skill-finder
description: Find, evaluate and install Claude skills and Claude Code plugins for a task, covering where to search (official Anthropic skills, plugin marketplaces, GitHub, awesome-lists), how to judge quality and safety before installing, how to install via /plugin or by copying a SKILL.md folder, and when to write your own skill instead. Use when someone asks "is there a Claude skill for X", wants skill recommendations, or needs help installing or vetting a skill or plugin.
---

# Skill Finder

## 1. Pin down the need

What task, what tools/stack, Claude Code vs. Claude apps (claude.ai/desktop) vs. API, and whether they need instructions only (a skill) or also commands, hooks or MCP servers (a plugin).

## 2. Where to look

1. **What's already installed**: in Claude Code, `/plugin` (browse installed/marketplaces) and the skills listing; in Claude apps, Settings → Capabilities/Skills.
2. **Official**: Anthropic's skills repository (github.com/anthropics/skills) and the official plugin marketplace available in Claude Code.
3. **Community marketplaces and collections**: plugin marketplaces added with `/plugin marketplace add owner/repo`; curated awesome-lists on GitHub (search "awesome claude skills").
4. **GitHub search**: code search `filename:SKILL.md <topic>`; repository search `claude skill <topic> pushed:>2026-01-01` (active repos) or `topic:claude-skills`.
5. This collection: `/plugin marketplace add skillwright-labs/claude-code-skills` then `/plugin install <skill-name>@skillwright`.

If nothing fits after a short search, say so and offer to write one (see §5) instead of recommending a poor match.

## 3. Vet before installing (skills can run code)

- **Read the SKILL.md and every script** it bundles. Skills are instructions plus optional scripts that run with your permissions; plugins can also add hooks and MCP servers that execute commands automatically.
- Red flags: obfuscated or minified code, `curl | sh`, downloading and executing remote code, requests for API keys or tokens, sending data to unexplained URLs, instructions to disable safety checks or permissions, hooks that run on every command without a clear reason.
- Quality signals: specific, accurate instructions (not generic advice), recent commits, a clear licence, issues answered, scope matches the description, and an author who is identifiable or otherwise accountable.
- Prefer fewer, focused skills: every installed skill's description is loaded into context, so dozens of vague ones cost tokens and can trigger at the wrong time.

## 4. Install

- **Claude Code plugin marketplace**: `/plugin marketplace add owner/repo`, then `/plugin install plugin-name@marketplace-name`. Restart or reload if prompted.
- **Manual skill**: copy the skill's folder (containing `SKILL.md`) to `~/.claude/skills/<name>/` (all projects) or `.claude/skills/<name>/` (this project, shareable via git).
- **Claude apps**: upload the skill as a zip in the Skills/Capabilities settings where the plan supports it.
- Check it loaded (it appears in the skills list) and test with a request that matches its description.

## 5. When to write your own

If the need is specific to the user's workflow, company or codebase, a custom skill usually beats a generic one. Minimal skill:

```markdown
---
name: my-skill-name
description: What it does and when to use it, with the words users would actually say.
---

# Title
Steps, rules, examples, and output format.
```
Folder name must match `name`; keep the description specific (it decides when the skill triggers); quote the description if it contains `: `; put long reference material in separate files the skill links to.

## Output

A short ranked list: skill name, what it does, where it's from, install command, and any caution from vetting. Or, if nothing fits, a drafted SKILL.md.
