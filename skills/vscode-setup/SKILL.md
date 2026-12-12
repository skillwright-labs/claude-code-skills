---
name: vscode-setup
description: Set up, customize and troubleshoot Visual Studio Code, covering settings (user vs. workspace, settings.json), essential keyboard shortcuts and multi-cursor editing, the command palette, extensions per language (and avoiding extension bloat or malicious extensions), formatters and linters (format on save, default formatter conflicts), debugging with launch.json, tasks.json, integrated terminal and profiles, Git integration, Remote Development (SSH, Dev Containers, WSL), profiles for different workflows, settings sync, workspace trust, performance problems (extension bisect, large files, file watchers), and VS Code forks. Use when someone is configuring VS Code, wants it faster or cleaner, needs debugging or remote setups to work, or is fighting formatter or extension conflicts.
---

# VS Code Setup

## 1. Context

OS, VS Code version (or a fork like Cursor, Windsurf or VSCodium: most advice applies, but extension marketplaces differ), languages and frameworks, whether settings sync is on, the goal (speed, cleaner setup, debugging, remote work), and for problems: the exact error, Output panel channel logs, and whether it happens with extensions disabled.

## 2. Settings that matter

User settings (all projects) vs. workspace settings (`.vscode/settings.json`, commit for team consistency). Open JSON via "Preferences: Open User Settings (JSON)".
```jsonc
{
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": { "source.fixAll": "explicit", "source.organizeImports": "explicit" },
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "[python]": { "editor.defaultFormatter": "charliermarsh.ruff" },
  "files.autoSave": "onFocusChange",
  "files.trimTrailingWhitespace": true,
  "editor.minimap.enabled": false,
  "editor.stickyScroll.enabled": true,
  "editor.bracketPairColorization.enabled": true,
  "explorer.confirmDragAndDrop": false,
  "files.exclude": { "**/node_modules": true, "**/__pycache__": true },
  "search.exclude": { "**/dist": true }
}
```
Install the extension behind each formatter you name (e.g. Ruff for `charliermarsh.ruff`); for Python-only lint fixes, `"source.fixAll.ruff": "explicit"` inside the `[python]` block. Per-language settings in `"[language]"` blocks resolve formatter conflicts ("There are multiple formatters…" prompt: set `editor.defaultFormatter`).

## 3. Shortcuts worth learning (Windows/Linux; Mac uses Cmd)

Command palette `Ctrl+Shift+P`, quick open `Ctrl+P` (type `@` for symbols, `:` for line, `>` for commands), multi-cursor `Alt+Click` and `Ctrl+D` (next match), `Ctrl+Shift+L` (all matches), move line `Alt+Up/Down`, copy line `Shift+Alt+Up/Down`, go to definition `F12`, peek `Alt+F12`, rename symbol `F2`, toggle terminal ``Ctrl+` ``, sidebar `Ctrl+B`, search across files `Ctrl+Shift+F`, zen mode `Ctrl+K Z`. Keyboard shortcuts editor `Ctrl+K Ctrl+S` to change any.

## 4. Extensions

Install only what you use; prefer verified publishers and widely used extensions; malicious extensions have appeared in marketplaces, so check publisher, install counts, repository and permissions before installing unknown ones. Recommend workspace extensions in `.vscode/extensions.json`. Language basics: Python (Python + Pylance + Ruff), JS/TS (ESLint, Prettier), Go, Rust (rust-analyzer), C/C++ or clangd, Java (Extension Pack for Java), plus GitLens or built-in Git, Error Lens, EditorConfig, and Docker. Use **profiles** to keep different extension sets (e.g. Python data work vs. web dev) separate.

## 5. Debugging

Run and Debug view; create `.vscode/launch.json`:
```jsonc
{
  "version": "0.2.0",
  "configurations": [
    { "name": "Python: current file", "type": "debugpy", "request": "launch", "program": "${file}", "console": "integratedTerminal", "justMyCode": true },
    { "name": "Node: app", "type": "node", "request": "launch", "program": "${workspaceFolder}/src/index.js", "envFile": "${workspaceFolder}/.env" }
  ]
}
```
Breakpoints, conditional breakpoints and logpoints (right-click the gutter), watch expressions, call stack, debug console. `tasks.json` for build steps (`preLaunchTask`).

## 6. Remote development

Remote - SSH (code on a server, extensions run remotely), Dev Containers (reproducible environments from `devcontainer.json`), WSL on Windows (keep files in the Linux filesystem for performance), GitHub Codespaces. Extensions are installed per remote host.

## 7. Terminal and Git

Terminal profiles (PowerShell, Git Bash, WSL, zsh) and default profile setting; shell integration (command navigation, exit-status decorations); Source Control view for staging hunks, commit, diff, merge editor for conflicts; timeline view for file history.

## 8. Performance and troubleshooting

- Slow or high CPU: "Developer: Show Running Extensions", "Help: Start Extension Bisect" to find the culprit, exclude big folders from file watcher (`files.watcherExclude`) and search, disable unneeded extensions per workspace.
- Something broken: test with `code --disable-extensions`, check the Output panel (choose the extension/language server channel), "Developer: Reload Window", "Developer: Toggle Developer Tools" for errors.
- Language server issues: select the right interpreter/SDK (e.g. "Python: Select Interpreter"), restart the language server command.
- Workspace Trust: restricted mode disables tasks/debugging/some extensions in untrusted folders; trust only code you trust.
- Settings not applying: check precedence (workspace overrides user; language-specific overrides general) and the settings editor's "Modified elsewhere" indicator.

## 9. Sync and sharing

Settings Sync (sign in with GitHub/Microsoft) for settings, keybindings, extensions, snippets and profiles; export profiles to share with a team; commit `.vscode/settings.json`, `extensions.json`, `launch.json` for shared project setup (no secrets).

## Output

A settings.json tailored to their stack, extension recommendations with reasons, launch.json/tasks.json configurations, remote setup steps, shortcut cheat sheet, and step-by-step troubleshooting with the commands to run.
