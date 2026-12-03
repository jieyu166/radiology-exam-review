# offline-cache Specification

## Purpose

TBD - created by archiving change 'load-performance-and-offline'. Update Purpose after archive.

## Requirements

### Requirement: Service worker caches the shell and viewed content with stale-while-revalidate

The site SHALL register `sw.js` from the site root so its scope covers the whole site. The service worker SHALL classify each request with a pure strategy function: same-origin GET requests inside the worker scope for the navigation document, `index.html`, and files under `js/` or `css/` are `shell`; same-origin GET requests inside the scope for `manifest.json` or files under `indexes/`, `records/`, `notes/`, or `assets/` (with or without a leading `dist/`) are `content`; everything else is `bypass`. For `shell` and `content` requests the worker SHALL answer from cache when an entry exists and refresh that entry from the network in the background, falling back to the network when no entry exists, and SHALL store only successful same-origin (`basic`, status 200) responses. On install the worker SHALL precache the navigation document and every same-origin `js/` and `css/` URL referenced by `index.html`. After registration the page SHALL ask the worker to cache the publication URLs it already fetched before the worker took control.

#### Scenario: Viewed question opens offline

- **WHEN** a user opens question `2016-001`, the static server is stopped, and the user reloads `#/card?qid=2016-001`
- **THEN** the page renders the question from Cache Storage

#### Scenario: Navigation falls back to the cached document

- **WHEN** the network is unavailable and the browser navigates to the site root with any query string
- **THEN** the worker answers with the cached `index.html`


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

---
### Requirement: Service worker never caches API or credentialed requests

The strategy function SHALL return `bypass` for any request whose method is not GET, whose origin differs from the worker origin (including the rex-api worker, `http://127.0.0.1:8787` and CDN hosts), that carries an `Authorization` header, whose path is outside the worker scope, whose path is `sw.js`, or whose path is `build-report.json`. Bypassed requests SHALL NOT be passed to `respondWith` and SHALL NOT be written to Cache Storage.

#### Scenario: Login request stays out of the cache

- **WHEN** the user logs in and syncs progress against the rex-api worker
- **THEN** no Cache Storage entry has a URL on the rex-api origin

##### Example: request classification

| Method | URL (worker scope `https://h/app/`) | Authorization | Result |
| --- | --- | --- | --- |
| GET | `https://h/app/` (navigate) | no | shell |
| GET | `https://h/app/js/vault-app.js?v=1` | no | shell |
| GET | `https://h/app/indexes/questions.json` | no | content |
| GET | `https://h/app/dist/notes/questions/2016/2016-001.md` | no | content |
| GET | `https://h/app/records/question/2016-001.json` | yes | bypass |
| POST | `https://h/app/indexes/questions.json` | no | bypass |
| GET | `https://rex-api.jieyu166.workers.dev/progress` | no | bypass |
| GET | `https://cdn.jsdelivr.net/npm/ts-fsrs@5.4.2/dist/index.umd.js` | no | bypass |
| GET | `https://h/app/sw.js` | no | bypass |
| GET | `https://h/app/build-report.json` | no | bypass |
| GET | `https://h/other/indexes/questions.json` | no | bypass |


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

---
### Requirement: Old caches are removed when the worker version changes

`scripts/build_static_site.py` SHALL replace the `__REX_BUILD_ID__` token in the copied `sw.js` with a 12-character hash of the copied `index.html`, `css/`, `js/` and `sw.js` sources. The shell cache SHALL be named `rex-shell-<build id>` and the content cache `rex-content-v1`. On activate the worker SHALL delete every cache whose name starts with `rex-` and is not one of those two names, and SHALL claim open clients. The content cache SHALL keep at most 1000 entries other than `manifest.json` and `indexes/` files, deleting the oldest inserted entries first; `manifest.json` and `indexes/` entries SHALL never be trimmed. When the network is unavailable and a `content` request has no cached entry, the worker SHALL answer 503 and the page SHALL show `目前離線，此內容尚未快取`.

#### Scenario: New deployment replaces the shell cache

- **WHEN** a worker with build id `b` activates while caches `rex-shell-a` and `rex-content-v1` exist
- **THEN** `rex-shell-a` is deleted, `rex-content-v1` is kept, and `rex-shell-b` is used for shell requests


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

---
### Requirement: Settings panel clears the offline cache

The settings panel SHALL contain a section titled `關於／快取` with a button `清除離線快取` (`#offline-cache-clear-btn`). Activating it SHALL delete every Cache Storage cache whose name starts with `rex-` and SHALL show a status message with the number of deleted caches; when Cache Storage is unavailable the button SHALL be disabled with an explanatory message.

#### Scenario: User clears the cache

- **WHEN** the user presses `清除離線快取` while `rex-shell-x` and `rex-content-v1` exist
- **THEN** both caches are gone and the status reads `已清除 2 個離線快取`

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