---
name: desktop-apps-electron-tauri
description: Build cross-platform desktop apps with Electron or Tauri, covering choosing between them, project setup, the main/renderer (Electron) and Rust core/webview (Tauri) architecture, secure IPC with contextBridge or Tauri commands and capabilities, file system and native dialogs, menus and tray, auto-updates, code signing and notarization on macOS and Windows, packaging installers, performance and bundle size, and security hardening. Use when someone is building a desktop app with web technologies, has an IPC or packaging problem, or needs to sign and ship their app.
---

# Desktop Apps with Electron or Tauri

## 1. Choosing

| | Electron | Tauri (v2) |
|---|---|---|
| Runtime | Bundles Chromium + Node.js | Uses the OS webview (WebView2, WKWebView, WebKitGTK) + Rust core |
| Bundle size / memory | Larger (often 80+ MB installers) | Much smaller |
| Rendering consistency | Same Chromium everywhere | Varies by OS webview |
| Backend language | JavaScript/TypeScript (Node) | Rust (plus JS plugins), sidecars for other binaries |
| Mobile | No | iOS/Android support in v2 |
| Maturity/ecosystem | Very mature (VS Code, Slack) | Growing quickly |
Choose Electron for maximum consistency and Node ecosystem reuse; Tauri for small, efficient apps and teams comfortable with Rust.

## 2. Electron architecture and secure IPC

Main process (Node, windows, native APIs) and renderer processes (web pages). Secure defaults: `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`, and expose a minimal API through a preload script:

```javascript
// preload.js
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('api', {
  openFile: () => ipcRenderer.invoke('dialog:openFile'),
});

// main.js
const { app, BrowserWindow, ipcMain, dialog } = require('electron');
const path = require('node:path');
const fs = require('node:fs/promises');

ipcMain.handle('dialog:openFile', async () => {
  const { canceled, filePaths } = await dialog.showOpenDialog({ properties: ['openFile'] });
  if (canceled) return null;
  return fs.readFile(filePaths[0], 'utf8');
});

app.whenReady().then(() => {
  const win = new BrowserWindow({
    width: 1000, height: 700,
    webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, nodeIntegration: false, sandbox: true },
  });
  win.loadFile('index.html');
});
```
Never expose raw `ipcRenderer` or generic "run any command" channels; validate arguments in the main process; set a Content Security Policy; don't load remote content with privileges; open external links in the system browser (`shell.openExternal` only for validated https URLs); keep Electron updated (Chromium security fixes).

## 3. Tauri architecture and commands

Rust core with commands invoked from the frontend:

```rust
#[tauri::command]
fn greet(name: &str) -> String {
    format!("Hello, {name}!")
}

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![greet])
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}
```
```javascript
import { invoke } from '@tauri-apps/api/core';
const message = await invoke('greet', { name: 'Ada' });
```
Tauri v2 uses **capabilities and permissions** (JSON/TOML files) to allow specific plugin APIs per window; grant only what's needed (e.g. file system scoped to app data directories). Official plugins cover fs, dialog, shell, updater, notifications, store and more. Example: `npm run tauri add dialog`, then `src-tauri/capabilities/default.json` with `{"identifier": "default", "windows": ["main"], "permissions": ["core:default", "dialog:default"]}`.

## 4. Native features

Menus (application and context), system tray, notifications, global shortcuts, deep links/custom protocols, file associations, and storing app data in the OS-appropriate directory (`app.getPath('userData')` in Electron; app data paths in Tauri) rather than next to the executable.

## 5. Packaging, signing, updates

- Electron: Electron Forge or electron-builder to create installers (DMG/pkg, NSIS/MSI/MSIX, AppImage/deb/rpm). Tauri: `tauri build` produces platform bundles.
- **Code signing**: macOS requires a Developer ID certificate, hardened runtime and **notarization** for apps distributed outside the App Store (`xcrun notarytool submit … --wait` then `xcrun stapler staple`; Forge and electron-builder do this via `@electron/notarize`); Windows needs a code signing certificate (cloud signing services or Azure Trusted Signing, recently rebranded Artifact Signing, are options) to avoid SmartScreen warnings. Keep signing keys in CI secrets.
- **Auto-updates**: Electron's `autoUpdater` with update servers or electron-updater with GitHub releases; Tauri's updater plugin with signed update artifacts (keep the private update key safe; losing it breaks updates).
- Build each platform on its own OS (or CI runners per OS) for reliable signing.

## 6. Performance

Lazy-load heavy modules, avoid blocking the main process (use worker threads/utility processes in Electron, async commands in Tauri), keep renderer bundles lean, and profile memory with DevTools.

## Output

Project structure, IPC/command code with security settings, capability/permission configuration (Tauri) or webPreferences (Electron), packaging configuration, signing and notarization steps per OS, and an update strategy.
