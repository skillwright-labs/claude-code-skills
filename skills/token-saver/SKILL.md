---
name: token-saver
description: Cut Claude Code token usage and stretch usage limits without losing quality. Audits what fills the context (CLAUDE.md, MCP servers, big files, long sessions), then applies fixes such as compacting, subagents, targeted reads, smaller tool output and model choice. Use when the user says they hit usage limits too fast, sessions get slow or forgetful, costs are high, or asks how to use fewer tokens.
---

# Token Saver

Goal: the same work for fewer tokens. Every message re-sends the whole conversation, so **what sits in context is paid for again on every turn**. Shrinking standing context beats shaving single replies.

## 1. Measure before changing anything

- Run `/context` to see what fills the window: system prompt, tools/MCP, memory files (CLAUDE.md), messages.
- Run `/cost` (API users) or `/usage` (Pro/Max plan limits) to get a baseline.
- Ask the user which pain they have: hitting limits, slow responses, Claude forgetting earlier instructions, or a bill. The fixes differ.

## 2. Biggest wins, in order

**a. Trim always-loaded context**
- CLAUDE.md is loaded on every message. Keep it under ~200 lines: commands, conventions Claude gets wrong, and pointers to docs (not the docs themselves). Move rarely needed detail into separate files and point to them as plain paths in CLAUDE.md (e.g. "API conventions: see docs/api.md") so Claude reads them only when needed. `@path` imports inside CLAUDE.md load at startup and save nothing. Or move the detail into skills, which load only when relevant.
- Disconnect MCP servers not needed for this project (`/mcp`). Unused servers can still add tool definitions to context (or load them on demand when tool search is active); check `/context` and disable what this project doesn't need.

**b. Reset instead of dragging history along**
- Use `/clear` between unrelated tasks. A new task rarely needs the old conversation.
- Use `/compact` (optionally with focus instructions, e.g. `/compact keep the API design decisions`) when a long task must continue.
- Before clearing, have Claude write the key state to a short file (plan, decisions, next steps) and start the next session from it.

**c. Read less**
- Ask for targeted reads: a function, a line range, or a `grep` for the symbol, not whole files.
- Never paste huge logs. Paste the error plus ~20 lines around it, or pipe through `tail -50` / `grep -n ERROR`.
- Add generated files, lockfiles, build output and data dumps to `.gitignore`, or block reads of them with `permissions.deny` Read rules in `.claude/settings.json`, so searches don't pull them in.

**d. Push bulky exploration into subagents**
- "Use a subagent to find where X is handled and report back the file paths and a 5-line summary." The subagent's file reads stay in *its* context; only the summary comes back.

**e. Make tool output small**
- Prefer commands with quiet flags: `npm test -- --silent`, `pytest -q`, `git log --oneline -20`, `git diff --stat` before a full diff.
- Ask for the failing tests only, not the full test output.

**f. Pick the right model and effort**
- Use a smaller/faster model for mechanical work (renames, formatting, simple scripts) and the strongest model for design and hard debugging. Switch with `/model`.
- Ask for brief answers when that's all you need: "just the diff", "answer in 3 bullets".

## 3. Habits that prevent waste

- Give the full requirement up front (files, constraints, done-criteria). Three rounds of correction cost more than one clear prompt.
- Ask Claude to plan first on big tasks, so it doesn't explore blindly.
- Batch related small requests into one message.
- Don't ask Claude to re-read files it just edited.

## 4. Deliverable

Give the user:
1. What is using their context now (from `/context`), with the top 3 offenders.
2. A prioritized change list with expected impact (high / medium / low).
3. Any edits you made (e.g. a trimmed CLAUDE.md), shown as a diff they approve.

Don't promise specific percentage savings; say what you measured before and suggest they compare after a few sessions.
