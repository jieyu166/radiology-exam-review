# site-csp Specification

## Purpose

TBD - created by archiving change 'load-performance-and-offline'. Update Purpose after archive.

## Requirements

### Requirement: Content-Security-Policy limits connections to known origins

The `index.html` Content-Security-Policy meta SHALL set `connect-src 'self' https://rex-api.jieyu166.workers.dev http://127.0.0.1:8787 http://localhost:8787` and SHALL NOT contain a wildcard host such as `https://*.workers.dev`. It SHALL set `worker-src 'self'` so the root service worker can register, and SHALL keep `script-src 'self' https://cdn.jsdelivr.net` so the SRI-pinned ts-fsrs bundle still loads.

#### Scenario: Unknown worker host is blocked

- **WHEN** page script calls `fetch('https://evil.workers.dev/x')`
- **THEN** the browser blocks the request with a CSP `connect-src` violation

#### Scenario: Scheduler bundle and service worker still load

- **WHEN** the site loads in a browser that enforces the CSP
- **THEN** `window.FSRS` is defined from the jsDelivr bundle and `navigator.serviceWorker.register('sw.js')` succeeds

<!-- @trace
source: load-performance-and-offline
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/content-store.js
  - js/note-renderer.js
  - js/offline.js
  - js/sw-strategy.js
  - scripts/build_static_site.py
  - sw.js
tests:
  - scripts/test_content_store.js
  - scripts/test_note_renderer.js
  - scripts/test_publication_path.js
  - scripts/test_static_site_build.py
  - scripts/test_sw_strategy.js
-->