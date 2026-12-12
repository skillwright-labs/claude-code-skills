---
name: chrome-extension-development
description: Build, debug and publish Chrome (and Chromium/Edge) extensions with Manifest V3, covering manifest.json, service workers, content scripts, popups and side panels, messaging, storage, permissions and host permissions, declarativeNetRequest, the Chrome Web Store review and privacy requirements, and porting to Firefox. Use when someone wants to make a browser extension, fix an extension that isn't working, migrate from Manifest V2, or publish to the Chrome Web Store.
---

# Chrome Extension Development (Manifest V3)

## 1. Architecture in one picture

- **Service worker** (`background.service_worker`): event-driven background logic; it is **terminated when idle**, so don't keep state in global variables. Persist in `chrome.storage` and register listeners at the top level synchronously.
- **Content scripts**: run in web pages (isolated world: they share the DOM but not the page's JavaScript variables).
- **Extension pages**: popup (`action.default_popup`), options page, side panel (`chrome.sidePanel`: add `"sidePanel"` to permissions, `"side_panel": {"default_path": "panel.html"}` to the manifest, and call `chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true })` to open it from the toolbar icon).
- They communicate with `chrome.runtime.sendMessage` / `chrome.tabs.sendMessage` and `onMessage` listeners. To respond asynchronously, return `true` from the listener and call `sendResponse` later; returning a Promise works in Firefox but only in very recent Chrome versions, so don't make the listener itself an `async` function.

## 2. Minimal manifest

```json
{
  "manifest_version": 3,
  "name": "Word Counter",
  "version": "1.0.0",
  "description": "Counts words on the current page.",
  "action": { "default_popup": "popup.html" },
  "background": { "service_worker": "background.js", "type": "module" },
  "permissions": ["activeTab", "scripting", "storage"],
  "icons": { "16": "icons/16.png", "48": "icons/48.png", "128": "icons/128.png" }
}
```
Inject on demand with `activeTab` + `chrome.scripting.executeScript({ target: { tabId }, func })` instead of broad `host_permissions` like `<all_urls>`, which trigger stronger warnings and slower review. Declare static content scripts with `content_scripts.matches` only when the extension must run automatically on specific sites.

## 3. MV3 rules that trip people up

- No remotely hosted code: all JavaScript must ship in the package (no `eval`, no loading scripts from a CDN). Fetching data (JSON) is fine.
- `webRequestBlocking` is replaced by **declarativeNetRequest** rules for blocking/modifying requests (except for policy-installed enterprise extensions).
- Timers in the service worker don't survive termination; use `chrome.alarms` for periodic work.
- No DOM in the service worker; use an **offscreen document** (`chrome.offscreen`) for DOM-dependent tasks like audio playback or clipboard parsing.
- Popup code runs only while the popup is open.
- Use `chrome.storage.local`/`sync`/`session` (not `localStorage` in the service worker).

## 4. Develop and debug

Load at `chrome://extensions` → Developer mode → Load unpacked. Reload the extension after manifest/service-worker changes (and refresh the page for content scripts). Debug: "Inspect views: service worker" for background logs, right-click popup → Inspect, the page's DevTools for content scripts (choose the extension's context in the console dropdown). Check `chrome://extensions` errors. TypeScript + a bundler (Vite with an extension plugin, or WXT/Plasmo frameworks) helps for larger projects.

## 5. Security and privacy

Request the minimum permissions; use optional permissions (`chrome.permissions.request`) for features not everyone needs. Treat page content and messages as untrusted: never inject unsanitized HTML (`textContent`, not `innerHTML`), validate message senders, keep secrets out of the extension (users can read the package). Send data only where the feature requires and disclose it.

## 6. Publish

Chrome Web Store developer account (one-time registration fee), zip the extension folder, listing (description, screenshots 1280×800 or 640×400, icon 128×128, category), **privacy practices tab** (single purpose description, justification for each permission, data usage disclosures, privacy policy URL if handling user data). Review time varies; broad host permissions and remote code are common rejection causes. Edge Add-ons accepts the same package; Firefox supports MV3 with some differences: `browser.*` namespace with promises, it uses `background.scripts` (it ignores `background.service_worker`, so ship both keys), and `browser_specific_settings.gecko.id` plus, for new add-ons, `gecko.data_collection_permissions` (`{"required": ["none"]}` if nothing is collected).

## Output

The file tree, manifest and code files, load-unpacked test steps, and a permissions justification list ready for the store listing.
