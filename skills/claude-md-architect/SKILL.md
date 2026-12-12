---
name: claude-md-architect
description: Write, audit, or rewrite a CLAUDE.md (project memory file) so Claude Code actually follows it. Use when the user asks to create a CLAUDE.md, improve or review an existing one, says Claude keeps ignoring their instructions, wants project rules or conventions set up for Claude Code, or asks how to structure CLAUDE.md, AGENTS.md, or memory files.
---

# CLAUDE.md Architect

A CLAUDE.md is loaded into every session, so every line costs context and every vague line gets ignored. Your goal: the **shortest file that changes Claude's behavior in the ways this project needs**, grounded in what's actually in the repo.

## Mode A: Create a new CLAUDE.md

### 1. Investigate before writing (don't ask what you can look up)

Read, in this order, stopping when you have enough:
- `README*`, `CONTRIBUTING*`, existing `CLAUDE.md`/`AGENTS.md`/`.cursorrules`/`.github/copilot-instructions.md`
- Package/build manifests: `package.json` (scripts!), `pyproject.toml`, `Cargo.toml`, `go.mod`, `Makefile`, `justfile`, `Taskfile.yml`
- CI config (`.github/workflows/*`): it shows the real lint/test/build commands
- Lint/format config (`.eslintrc*`, `ruff.toml`, `.prettierrc`, `rustfmt.toml`)
- The top-level directory layout and 2–3 representative source files

### 2. Ask only about things the repo can't tell you

At most 3 questions, e.g.: "Anything Claude keeps doing that annoys you?", "Any directories or files it must never touch?", "Should it commit, or leave that to you?"

### 3. Write it with this skeleton (delete sections that don't apply)

```markdown
# <Project name>

<One or two sentences: what this is and who uses it.>

## Commands
- Install: `...`
- Dev server: `...`
- Test (all): `...`   ·   Test (one file): `...`
- Lint / format / typecheck: `...`

## Architecture
- `src/api/`: ...   (only the non-obvious parts; 3–8 bullets)

## Conventions
- <Rules a newcomer would get wrong, each concrete and checkable>

## Workflow
- Before saying a task is done: run <typecheck/tests> and fix failures.
- <Branch/commit/PR rules if any>

## Don't
- <Hard prohibitions, each with a one-line reason>
```

### 4. Rules for every line

- **Concrete beats aspirational.** "Use `zod` schemas in `src/schemas/` for all request validation" beats "validate inputs properly".
- **Commands must be copy-pasteable** and verified against the manifest/CI. Run them if you can.
- **Explain the why for prohibitions.** "Never edit `generated/`. It's overwritten by `npm run codegen`." Reasons make the rule stick and generalize.
- **No generic advice** Claude already follows ("write clean code", "add comments", "be careful"). Delete it.
- **Already have an AGENTS.md?** Import it with a line `@AGENTS.md` in CLAUDE.md instead of copying its content, so the two never drift apart.
- **No duplicated docs.** Link to `docs/architecture.md` instead of pasting it. Long, situational guidance belongs in a skill or a nested `CLAUDE.md` in the relevant subdirectory, which loads only when Claude works there.
- **Target length:** under ~150 lines for most repos. If longer, move topic-specific sections into nested files or skills.
- **Emphasis is a budget.** Use "IMPORTANT"/"NEVER" for at most 2–3 rules that truly matter; if everything is shouted, nothing is.

## Mode B: Audit an existing CLAUDE.md

Read the file and the repo, then report findings in this table, worst first:

| # | Line/section | Problem | Fix |
|---|---|---|---|

Check for:
1. **Wrong or stale commands** (verify against `package.json`/CI; run them if possible).
2. **Contradictions** between lines, or with linter/CI config.
3. **Vague rules** that can't be checked ("keep it simple").
4. **Generic filler** Claude does anyway. Recommend deletion.
5. **Missing essentials:** test command, typecheck command, the one directory everyone breaks.
6. **Bloat:** sections that belong in docs, a skill, or a nested CLAUDE.md.
7. **Over-emphasis:** too many ALL-CAPS rules.
8. **Rules that fight the harness**, e.g. asking for behavior that needs a hook (automatic actions "every time X happens" should be a hook in settings.json, not a sentence).

Then offer the rewritten file. Show a short diff summary (what was removed, what was added, net line count).

## Mode C: "Claude keeps ignoring rule X"

Diagnose before rewriting:
- Is the rule buried in a long file? Move it up into a short "Workflow" or "Don't" section.
- Is it vague? Make it concrete and checkable.
- Does it conflict with another instruction (in this file, a nested file, or user-level `~/.claude/CLAUDE.md`)? Resolve it.
- Does it need to be **enforced**, not requested? Recommend a hook (e.g. a PreToolUse hook that blocks edits to `generated/`, or a Stop hook that runs the typecheck).
- Is it situational? A skill with a precise description triggers more reliably than a line in CLAUDE.md.

## Output

- Write the file to the path the user wants (default: repo root `CLAUDE.md`). If one exists, show the proposed changes before overwriting.
- End with 1–3 suggestions for what should be a hook or a skill instead of a CLAUDE.md line, if any.
