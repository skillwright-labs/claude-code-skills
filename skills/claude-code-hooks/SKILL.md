---
name: claude-code-hooks
description: Write, configure and debug Claude Code hooks, the shell commands that run automatically at points in Claude Code's lifecycle, covering hook events (PreToolUse, PostToolUse, UserPromptSubmit, Notification, Stop, SubagentStop, PreCompact, SessionStart, SessionEnd), settings file locations and precedence, matchers for tool names, the JSON input on stdin, exit codes (0, 2 to block with feedback) and JSON output (permission decisions, additional context), common recipes (block dangerous Bash commands, protect files, format or lint after edits, run tests before stopping, desktop notifications, inject git context at session start), security considerations, performance, and debugging (claude --debug, /hooks). Use when someone wants to automate something in Claude Code, enforce a rule Claude keeps forgetting, block risky commands, or fix a hook that isn't firing.
---

# Claude Code Hooks

## 1. Context

What they want to happen and when (before a tool runs, after an edit, when Claude stops, at session start), OS and shell (Windows hooks run differently from macOS/Linux: check quoting and interpreter paths), whether the hook is personal or for the whole team, and any existing settings and error output.

Hooks are for **deterministic** rules ("always run the formatter after edits", "never run `rm -rf /`"). Instructions in CLAUDE.md are suggestions the model usually follows; hooks are enforced by the harness.

## 2. Where hooks live

- `~/.claude/settings.json`: user-wide.
- `.claude/settings.json`: project, checked in, shared with the team.
- `.claude/settings.local.json`: project, personal, not committed.
- Enterprise managed policy settings can also define hooks.
Use `/hooks` in Claude Code to view and edit them. Changes made by editing files directly may need review via `/hooks` or a restart before they take effect (a safety measure against hooks being changed mid-session).

## 3. Structure

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/guard_bash.py", "timeout": 10 }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [ { "type": "command", "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/format.sh" } ]
      }
    ]
  }
}
```
`matcher` applies to tool events and is a tool name or regex (`Edit|Write`, `Bash`, `mcp__github__.*`); omit it or use `*` to match all. `$CLAUDE_PROJECT_DIR` points at the project root.

## 4. Events

- **PreToolUse**: before a tool runs; can block or allow it.
- **PostToolUse**: after a tool succeeds; can give Claude feedback (e.g. lint errors).
- **UserPromptSubmit**: when the user submits a prompt; can add context or block.
- **Notification**: when Claude Code sends a notification (e.g. needs permission, idle).
- **Stop** / **SubagentStop**: when Claude (or a subagent) finishes responding; can tell it to keep going.
- **PreCompact**: before context compaction.
- **SessionStart** / **SessionEnd**: at session start (stdout can be added as context) and end.
Check the current hooks reference for newer events and fields.

## 5. Input and output

The hook receives JSON on stdin, e.g. for PreToolUse:
```json
{"session_id": "...", "cwd": "...", "hook_event_name": "PreToolUse",
 "tool_name": "Bash", "tool_input": {"command": "rm -rf build"}}
```
Exit codes:
- **0**: success. For most events stdout is shown only in verbose/transcript mode; for UserPromptSubmit and SessionStart, stdout is added as context for Claude.
- **2**: blocking error. stderr is fed back to Claude (PreToolUse: the tool call is blocked and Claude sees why; Stop: Claude continues working with the reason).
- Other codes: non-blocking error shown to the user.

For finer control, print JSON to stdout with exit 0, e.g. for PreToolUse:
```json
{"hookSpecificOutput": {"hookEventName": "PreToolUse",
  "permissionDecision": "deny",
  "permissionDecisionReason": "Force-pushing to main is blocked. Push a branch instead."}}
```
(`allow` skips the permission prompt; `ask` asks the user.) Stop hooks can return `{"decision": "block", "reason": "Tests are failing; fix them before finishing."}`; guard against infinite loops by checking the `stop_hook_active` input field.

## 6. Recipes

**Block dangerous commands** (Python, PreToolUse on Bash):
```python
#!/usr/bin/env python3
import json, re, sys
data = json.load(sys.stdin)
cmd = data.get("tool_input", {}).get("command", "")
rules = [
    (r"\brm\s+-[a-z]*r[a-z]*f?\s+(/|~|\$HOME)(\s|$)", "Refusing to delete a root or home directory."),
    (r"\bgit\s+push\b.*(--force|-f)\b.*\b(main|master)\b", "No force-push to main/master."),
    (r"\b(curl|wget)\b[^|]*\|\s*(sh|bash)\b", "Don't pipe downloads into a shell; download and inspect first."),
]
for pattern, reason in rules:
    if re.search(pattern, cmd):
        print(reason, file=sys.stderr)
        sys.exit(2)
sys.exit(0)
```
It's a seatbelt, not a sandbox: regexes can be bypassed, so combine with permissions settings (deny rules) and sandboxing for real isolation.

**Protect files** (PreToolUse on Edit|Write): read `tool_input.file_path`, exit 2 for `.env`, lockfiles, `migrations/` already applied, etc.

**Format after edits** (PostToolUse on Edit|Write): run the formatter on `tool_input.file_path` only (e.g. `prettier --write`, `ruff format`, `gofmt -w`); exit 0 quietly; exit 2 with linter errors to make Claude fix them.

**Tests before stopping** (Stop): run a fast test command; if it fails and `stop_hook_active` is false, print the failure summary to stderr and exit 2.

**Notifications** (Notification): call `notify-send` (Linux), `osascript -e 'display notification ...'` (macOS) or a PowerShell toast (Windows).

**Session context** (SessionStart): print `git status --short` and the current branch so Claude starts with context.

## 7. Security and performance

Hooks run with your user's permissions and execute automatically: review any hook before adding it (especially from shared repos), quote variables, use absolute paths via `$CLAUDE_PROJECT_DIR`, never `eval` tool input, and treat file paths from input as untrusted (normalize them). Keep hooks fast (they run on every matching call; default timeouts apply) and make them fail-safe in the intended direction (a guard that crashes should block risky calls; a formatter that crashes shouldn't block work).

## 8. Debugging

- `claude --debug` shows hook execution, matched hooks, exit codes and output.
- Test the script by piping sample JSON: `echo '{"tool_name":"Bash","tool_input":{"command":"git push -f origin main"}}' | python3 .claude/hooks/guard_bash.py; echo $?`
- Not firing: wrong matcher (case-sensitive tool names), JSON syntax errors in settings, wrong settings file, hook not yet approved after editing, script not executable (`chmod +x`) or wrong interpreter path (Windows: call `python` explicitly).
- Firing but no effect: exiting 1 instead of 2, printing the reason to stdout instead of stderr, JSON output malformed.

## Output

The right event and matcher for their goal, complete settings JSON, a tested hook script with sample inputs, expected behavior for each exit path, security notes, and debugging steps.
