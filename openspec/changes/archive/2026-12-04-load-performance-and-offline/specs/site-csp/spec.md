## ADDED Requirements

### Requirement: Content-Security-Policy limits connections to known origins

The `index.html` Content-Security-Policy meta SHALL set `connect-src 'self' https://rex-api.jieyu166.workers.dev http://127.0.0.1:8787 http://localhost:8787` and SHALL NOT contain a wildcard host such as `https://*.workers.dev`. It SHALL set `worker-src 'self'` so the root service worker can register, and SHALL keep `script-src 'self' https://cdn.jsdelivr.net` so the SRI-pinned ts-fsrs bundle still loads.

#### Scenario: Unknown worker host is blocked

- **WHEN** page script calls `fetch('https://evil.workers.dev/x')`
- **THEN** the browser blocks the request with a CSP `connect-src` violation

#### Scenario: Scheduler bundle and service worker still load

- **WHEN** the site loads in a browser that enforces the CSP
- **THEN** `window.FSRS` is defined from the jsDelivr bundle and `navigator.serviceWorker.register('sw.js')` succeeds
