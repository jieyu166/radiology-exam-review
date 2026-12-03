# publication-path-resolution Specification

## Purpose

TBD - created by archiving change 'load-performance-and-offline'. Update Purpose after archive.

## Requirements

### Requirement: Publication base is resolved from the deployment shape without probing

The review website SHALL determine the publication base path before its first publication request, using this precedence: a non-blank string `window.REX_PUBLICATION_BASE`; otherwise the `content` attribute of `<meta name="rex-publication-base">` (an empty value meaning the site root); otherwise `dist/`. The source `index.html` SHALL declare `content="dist/"` and `scripts/build_static_site.py` SHALL rewrite that attribute to `content=""` in the copied `index.html` of the output directory. When the base came from the meta tag or the explicit window setting, the content loader SHALL NOT retry a 404 under another base; the legacy retry from `dist/` to the root SHALL apply only when neither source exists.

#### Scenario: GitHub Pages deployment makes no 404 requests

- **WHEN** the built `dist/index.html` is served at the Pages site root and the card route loads
- **THEN** every index request goes to `indexes/<name>.json` under the site root and the browser records zero 404 responses

#### Scenario: Local server started at the repository root

- **WHEN** a static server serves the repository root and the source `index.html` is opened
- **THEN** the loader requests `dist/indexes/questions.json` first and succeeds without a root-level request

##### Example: base resolution

| window.REX_PUBLICATION_BASE | meta content | Resolved base | 404 retry allowed |
| --- | --- | --- | --- |
| `"cdn/"` | `""` | `cdn/` | no |
| unset | `""` | empty (site root) | no |
| unset | `"dist/"` | `dist/` | no |
| unset | meta absent | `dist/` | yes |
| `"  "` | `"dist"` | `dist/` | no |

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