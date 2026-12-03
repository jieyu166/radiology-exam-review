# summary-figure-disclosure Specification

## Purpose

TBD - created by archiving change 'load-performance-and-offline'. Update Purpose after archive.

## Requirements

### Requirement: Reviewed summary figures are labelled as AI illustrations

When NoteRenderer renders a callout whose type is `info` and whose title contains both `Summary 圖` and `醫師已覆核`, every image inside that callout (Markdown image or resolved `![[embed]]`) SHALL be wrapped in a `span.note-ai-figure` followed by `small.note-ai-caption` with the exact text `AI 示意圖，非真實影像`. Images outside such callouts SHALL render unchanged. The label SHALL be added at render time so the published raw note and its `publishedSha256` stay identical to the publication-filtered source.

#### Scenario: Concept card summary image

- **WHEN** a concept note contains `> [!info] Summary 圖・醫師已覆核（v2）` followed by `> ![Summary 圖](https://img-hosting.jieyu166.workers.dev/i/f0uggmc.png)`
- **THEN** the rendered HTML shows the image with the caption `AI 示意圖，非真實影像` directly below it

#### Scenario: Ordinary image is unchanged

- **WHEN** a note contains an image outside any Summary callout, or inside `> [!info] 參考圖`
- **THEN** the rendered HTML contains no `note-ai-caption`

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