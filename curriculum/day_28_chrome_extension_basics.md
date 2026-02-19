# Day 28 – Chrome Extension Basics

## 1. Topic Overview

A Chrome extension is a small web app: manifest.json describes the extension and its scripts (background, content scripts, popup). Background scripts run in a persistent or event-driven context; content scripts run in the context of matching pages and can read and modify the DOM. TypeScript compiles to JavaScript that the extension loads. This day covers the minimal manifest, a content script that runs on a pattern, and typing the Chrome extension API.

## 2. Concepts to Learn

- **Manifest**: manifest.json with manifest_version (3), name, version, and permissions. content_scripts (matches, js) inject scripts into pages; background.service_worker for MV3 background.
- **Content scripts**: Run in the page context but with an isolated world (separate JS from the page). Can access DOM; use messaging to talk to background or popup.
- **Background (service worker)**: Runs when needed; no DOM. Use chrome.storage, chrome.tabs, chrome.runtime; send/receive messages from content or popup.
- **Popup**: HTML page opened when the user clicks the icon; same as a small web page (script, DOM). Communicate with background via chrome.runtime.sendMessage.
- **Types**: @types/chrome for Chrome API types. Use them so chrome.storage and message APIs are typed.

## 3. Why This Topic Matters

Extensions are a concrete target for "real-world project": they use the same stack (HTML, CSS, TypeScript) and add the Chrome API. Understanding manifest, content vs background, and messaging is enough to build a simple extension and see how TypeScript fits in.

## 4. TypeScript Code Examples

```json
// manifest.json (MV3)
{
  "manifest_version": 3,
  "name": "My Extension",
  "version": "1.0",
  "permissions": ["activeTab"],
  "content_scripts": [{
    "matches": ["https://*.example.com/*"],
    "js": ["content.js"]
  }]
}
```

```ts
// content.ts – runs on matching pages
document.body.style.border = "3px solid blue";
chrome.runtime.sendMessage({ type: "pageLoaded" });
```

```ts
// background.ts (service worker)
chrome.runtime.onMessage.addListener(
  (msg: { type: string }, _sender, sendResponse) => {
    if (msg.type === "pageLoaded") {
      console.log("Content script ran");
    }
    sendResponse({ ok: true });
    return true;
  }
);
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | Chrome extension (TS) |
|--------|--------|------------------------|
| "App" boundary | Process, server | Manifest; content vs background vs popup |
| Messaging | Queue, HTTP, IPC | chrome.runtime.sendMessage, ports |
| Storage | DB, files, Redis | chrome.storage (sync/local) |
| DOM | N/A | Content script sees page DOM; popup has its own |

Mental model shift: The extension has several contexts (background, content script, popup). They do not share variables; they communicate via the Chrome API. TypeScript types that API with @types/chrome so you get autocomplete and errors.

## 6. Common Mistakes for Python Developers

- **Assuming shared memory.** Content script and background do not share globals; use messaging or chrome.storage to pass data.
- **Using DOM in background.** Service workers have no document/window; only content scripts and popup pages have DOM.
- **Wrong manifest version.** MV3 uses service_worker for background; MV2 used persistent background pages. Use MV3 and the corresponding permissions and APIs.
- **Not typing Chrome API.** Install @types/chrome so chrome.* calls are typed and you catch wrong arguments or missing permissions.

## 7. Mini Exercises / Challenges

1. Create a minimal extension: manifest.json with content_scripts that match "<all_urls>" or a specific site, and one JS file that logs "Content script loaded" and sets document.body.style.background to a color. Load unpacked in chrome://extensions and open a matching page.
2. Add a background service worker that listens for a message from the content script and logs it. Send a message from the content script when it runs.
3. Add a popup (popup.html + popup.js). In the popup, send a message to the background and display the response in the popup DOM. Type message payloads with an interface.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Minimal content script**

manifest.json: content_scripts with matches (e.g. ["https://example.com/*"]) and js ["content.js"]. content.ts: console.log("Content script loaded"); document.body.style.background = "#f0f0f0"; Build content.ts to content.js; load extension; open example.com.

**Exercise 2 – Message to background**

Content: chrome.runtime.sendMessage({ type: "loaded", url: location.href }); Background: chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => { console.log(msg); sendResponse({ ok: true }); return true; });

**Exercise 3 – Popup and typed message**

Popup HTML: button "Ping", div #out. Popup TS: document.querySelector("button")?.addEventListener("click", async () => { const res = await chrome.runtime.sendMessage({ type: "ping" }); (document.getElementById("out")!).textContent = JSON.stringify(res); }); Background: in onMessage, if msg.type === "ping" sendResponse({ pong: true }). Define interface MessagePayload { type: string } and use it for msg.

## 9. Blog-Ready Explanation

Chrome extensions are built from a manifest and scripts: content scripts run in pages, background runs as a service worker, popup is a small page. They do not share memory; they use chrome.runtime.sendMessage and chrome.storage. TypeScript compiles to the JS the manifest references; @types/chrome types the API. This is a practical way to apply the curriculum in a real project that runs inside the browser.
