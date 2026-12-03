# vault-native-publication Specification

## Purpose

TBD - created by archiving change 'vault-native-review-site'. Update Purpose after archive.

## Requirements

### Requirement: Publish every eligible vault note as raw Markdown

The publication compiler SHALL discover every Markdown file under `vault/questions/` and `vault/concepts/` whose basename does not start with `_` and whose frontmatter does not set `publish: false`. For every eligible source, the compiler SHALL emit one raw Markdown asset below `dist/notes/` at the same vault-relative path, one manifest entry, and one typed record. The raw asset SHALL contain the publication-filtered source text defined by the requirement "Exclude unreviewed summary graphics and HTML comments from published notes". When the filter removes nothing, the raw asset bytes SHALL equal the source bytes. The manifest entry and record SHALL carry `sourceSha256` (SHA-256 of the vault source bytes) and `publishedSha256` (SHA-256 of the emitted raw asset bytes).

#### Scenario: Publish an eligible concept note

- **WHEN** `vault/concepts/brain-abscess.md` has no `publish: false` frontmatter and contains no HTML comment or pending summary callout
- **THEN** the package contains `notes/concepts/brain-abscess.md` byte-identical to the source, one `concept` record, and one manifest entry whose `sourceSha256` and `publishedSha256` both equal the source SHA-256

#### Scenario: Publish a filtered question note

- **WHEN** `vault/questions/2016/2016-001.md` contains the line `<!--SR:!2026-07-21,20,250-->`
- **THEN** the package raw note keeps the same line count with that line emptied, the manifest `sourceSha256` equals the vault source SHA-256, and `publishedSha256` equals the SHA-256 of the emitted raw note

#### Scenario: Exclude an explicit draft

- **WHEN** `vault/concepts/draft-topic.md` has frontmatter `publish: false`
- **THEN** no raw asset, record, manifest entry, search entry, or relation entry is emitted for that note


<!-- @trace
source: content-review-signals
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_publication_filter.py
  - scripts/test_question_review_badge.js
-->

---
### Requirement: Emit lossless publication records and indexes

The compiler SHALL emit one schema-versioned record per eligible note and schema-versioned manifest, concept index, question index, relation index, search index, and build report. Every record SHALL contain `id`, `kind`, `sourcePath`, `sourceSha256`, `rawPath`, `frontmatter`, `outline`, `links`, `embeds`, and `diagnostics`. Records SHALL NOT define medical-content fields such as `definition`, `imagingFindings`, `keyPoints`, or `management`.

#### Scenario: Preserve an unknown concept section

- **WHEN** an eligible concept contains a level-two heading named `Teaching Pearls` that has no website-specific mapping
- **THEN** the raw Markdown contains that heading and body unchanged, the record outline lists the heading, and no semantic content field is created for it

##### Example: generic outline entry

- **GIVEN** source line 21 is `## Teaching Pearls`
- **WHEN** the compiler emits the concept record
- **THEN** the outline contains an entry with `level` equal to 2, `heading` equal to `Teaching Pearls`, and `startLine` equal to 21


<!-- @trace
source: vault-native-review-site
updated: 2026-10-10
code:
  - scripts/vault_site/compiler.py
  - scripts/build_static_site.py
  - start-image-manager.cmd
  - js/content-store.js
  - scripts/image_asset_manager.js
  - scripts/rewrite_phase2b_summary.py
  - scripts/audit_vault_native_cutover.py
  - docs/image-asset-manager.md
  - js/vault-app.js
  - js/exam-mode.js
  - scripts/build_phase2b_evidence.py
  - scripts/start_image_asset_manager.ps1
  - scripts/nr_summary_audit.py
  - js/data-loader.js
  - .github/workflows/deploy-pages.yml
  - scripts/validate_vault_site.py
  - index.html
  - scripts/vault_site/__init__.py
  - README.md
  - scripts/image_asset_manager.html
  - css/main.css
  - scripts/build_vault_site.py
  - docs/concept-summary-review-publication.md
  - js/vault-question-view.js
  - scripts/accept_vault_native_migration.py
  - scripts/image_asset_manager.py
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - js/note-renderer.js
  - scripts/build_concepts.py
tests:
  - scripts/test_build_concepts.py
  - scripts/test_image_asset_manager.js
  - scripts/test_study_progress.js
  - scripts/test_deploy_workflow.py
  - scripts/test_vault_question_view.js
  - scripts/test_image_asset_manager.py
  - scripts/test_legacy_isolation.py
  - scripts/test_vault_site.py
  - scripts/test_content_store.js
  - scripts/test_nr_summary_audit.py
  - scripts/test_note_renderer.js
-->

---
### Requirement: Emit minimal question interaction projections

For an eligible question note, the compiler SHALL emit an `sr` projection containing front and back source line ranges, option line ranges, the parsed correct answer, linked concept ids, and the frontmatter `reference` string (empty string when absent). The projection SHALL reference the raw Markdown and SHALL NOT become an editable content source. The `reference` value SHALL also appear on the matching entry of `indexes/questions.json` and SHALL NOT be indexed in `indexes/search.json`.

#### Scenario: Build a question projection

- **WHEN** an eligible question contains one SR front/back boundary, options A through E, `Ans: B`, `[[brain-abscess]]`, and frontmatter `reference: Radiology Review Manual P.466`
- **THEN** its question record contains the front and back line ranges, five option ranges, correct answer `B`, concept id `brain-abscess`, and `reference` equal to `Radiology Review Manual P.466`

#### Scenario: Build a projection without reference

- **WHEN** an eligible question has no `reference` frontmatter key
- **THEN** `sr.reference` is the empty string and the build emits no warning for that field


<!-- @trace
source: remove-legacy-data-json
updated: 2026-10-10
code:
  - scripts/image_asset_manager.js
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - scripts/image_asset_manager.py
  - scripts/start_image_asset_manager.ps1
  - start-image-manager.cmd
  - docs/image-asset-manager.md
  - scripts/image_asset_manager.html
  - docs/concept-summary-review-publication.md
tests:
  - scripts/test_image_asset_manager.py
  - scripts/test_image_asset_manager.js
-->

---
### Requirement: Publish resolved static assets

The compiler SHALL resolve every supported published Markdown embed to one content-addressed asset path below `dist/assets/` and record the resolved path in the owning record. A supported required embed that is missing or has more than one valid source candidate SHALL be reported as a hard validation error.

#### Scenario: Publish an image embed

- **WHEN** an eligible note embeds `![[brain-abscess.png]]` and exactly one supported source asset resolves
- **THEN** the package contains one content-addressed asset and the note record maps the embed to that asset path


<!-- @trace
source: vault-native-review-site
updated: 2026-10-10
code:
  - scripts/vault_site/compiler.py
  - scripts/build_static_site.py
  - start-image-manager.cmd
  - js/content-store.js
  - scripts/image_asset_manager.js
  - scripts/rewrite_phase2b_summary.py
  - scripts/audit_vault_native_cutover.py
  - docs/image-asset-manager.md
  - js/vault-app.js
  - js/exam-mode.js
  - scripts/build_phase2b_evidence.py
  - scripts/start_image_asset_manager.ps1
  - scripts/nr_summary_audit.py
  - js/data-loader.js
  - .github/workflows/deploy-pages.yml
  - scripts/validate_vault_site.py
  - index.html
  - scripts/vault_site/__init__.py
  - README.md
  - scripts/image_asset_manager.html
  - css/main.css
  - scripts/build_vault_site.py
  - docs/concept-summary-review-publication.md
  - js/vault-question-view.js
  - scripts/accept_vault_native_migration.py
  - scripts/image_asset_manager.py
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - js/note-renderer.js
  - scripts/build_concepts.py
tests:
  - scripts/test_build_concepts.py
  - scripts/test_image_asset_manager.js
  - scripts/test_study_progress.js
  - scripts/test_deploy_workflow.py
  - scripts/test_vault_question_view.js
  - scripts/test_image_asset_manager.py
  - scripts/test_legacy_isolation.py
  - scripts/test_vault_site.py
  - scripts/test_content_store.js
  - scripts/test_nr_summary_audit.py
  - scripts/test_note_renderer.js
-->

---
### Requirement: Emit explicit answer-state projections

For every eligible question, the `sr` projection SHALL contain `answerStatus`, `answerMode`, `acceptedAnswers`, `scorable` and `officialAnswer`. `acceptedAnswers` SHALL contain normalized option letters only. A `confirmed` or `corrected` question SHALL have a non-empty accepted set and a scoring mode other than `none`; an `unresolved` or `no_valid_answer` question SHALL have an empty accepted set and `scorable: false`. `officialAnswer` SHALL be the declared letter for `corrected` questions and the empty string otherwise.

#### Scenario: Publish a question where either of two answers is acceptable

- **WHEN** a question declares `answerStatus: confirmed`, `answerMode: any`, and `acceptedAnswers: [B, D]`
- **THEN** its projection preserves both letters, renders single-choice interaction, and scores either `B` or `D` as correct

#### Scenario: Publish an unresolved question without a scored answer

- **WHEN** a question declares `answerStatus: unresolved`, `answerMode: none`, and `acceptedAnswers: []`
- **THEN** its raw note and record are published with `scorable: false`, and the projection does not invent a correct answer

#### Scenario: Publish a corrected question

- **WHEN** a question declares `answerStatus: corrected`, `officialAnswer: B`, `correctAnswer: D`
- **THEN** its projection has `acceptedAnswers: ["D"]`, `officialAnswer: "B"`, `answerMode: "single"`, `scorable: true`

<!-- @trace
source: account-progress-sync
updated: 2026-10-10
code:
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - scripts/start_image_asset_manager.ps1
  - start-image-manager.cmd
  - scripts/image_asset_manager.js
  - scripts/image_asset_manager.py
  - scripts/image_asset_manager.html
  - docs/concept-summary-review-publication.md
  - docs/image-asset-manager.md
tests:
  - scripts/test_image_asset_manager.js
  - scripts/test_image_asset_manager.py
-->

---
### Requirement: Question index entries publish subspecialty as a list

The compiler SHALL publish `subspecialty` on every `indexes/questions.json` entry as a de-duplicated list of strings: a frontmatter string becomes a one-item list, a frontmatter list is kept in order, and a missing value becomes an empty list. The question record SHALL keep the frontmatter value unchanged.

#### Scenario: Single string frontmatter

- **WHEN** a question card declares `subspecialty: NR`
- **THEN** its index entry has `subspecialty: ["NR"]`

#### Scenario: Multi-subspecialty frontmatter

- **WHEN** a question card declares `subspecialty: [GI, ABD]`
- **THEN** its index entry has `subspecialty: ["GI", "ABD"]` and the question appears under both the GI and ABD filters

##### Example: Normalization

| frontmatter | index entry |
| --- | --- |
| `subspecialty: NR` | `["NR"]` |
| `subspecialty: [GI, ABD]` | `["GI", "ABD"]` |
| (missing) | `[]` |

<!-- @trace
source: question-subspecialty-list
updated: 2026-10-11
code:
  - scripts/image_asset_manager.py
  - scripts/start_image_asset_manager.ps1
  - scripts/image_asset_manager.html
  - scripts/image_asset_manager.js
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - docs/image-asset-manager.md
  - docs/concept-summary-review-publication.md
  - start-image-manager.cmd
tests:
  - scripts/test_image_asset_manager.py
  - scripts/test_image_asset_manager.js
-->

---
### Requirement: Exclude unreviewed summary graphics and HTML comments from published notes

Before emitting a raw note, the compiler SHALL apply a line-preserving publication filter to the note body (lines after the frontmatter block); frontmatter lines SHALL NOT be changed. The filter SHALL ignore lines inside fenced code blocks. The filter SHALL (1) replace with empty lines every line of a pending summary callout, defined as a callout header line `> [!<type>]<fold> <title>` whose title starts with `Summary 圖・待醫師覆核` together with every directly following line that starts with `>`; and (2) remove every HTML comment from `<!--` through the next `-->`, including comments spanning several lines, emptying any line that becomes whitespace-only. An unterminated `<!--` SHALL be removed through the end of the body and SHALL produce an `unterminated_html_comment` warning. Callouts whose title starts with `Summary 圖・醫師已覆核` SHALL be published unchanged. The filter SHALL NOT change the total number of lines, so every published line keeps its source line number. Outline, links, embeds, syntax inventory, and question projections SHALL be computed from the filtered text, so an embed that only appears inside a removed block SHALL NOT be resolved, copied to `assets/`, or reported as `missing_required_asset`. The build report SHALL contain `excludedPendingSummaryImages` (a list of `{sourcePath, startLine, endLine, embeds}` entries) and the counts `excludedPendingSummaryImages` and `strippedHtmlComments`.

#### Scenario: Remove an SR scheduling comment

- **WHEN** a question back section ends with the line `<!--SR:!2026-07-21,20,250-->`
- **THEN** the published raw note contains no `<!--` text, the back line range is unchanged, and `strippedHtmlComments` counts the comment

#### Scenario: Exclude a pending summary callout with a missing local image

- **WHEN** a concept note contains `> [!info] Summary 圖・待醫師覆核` followed by `> ![[summary-graphics/x.png]]` and that image is absent from the vault
- **THEN** the build succeeds without `missing_required_asset`, the published raw note has empty lines in place of both callout lines, and `excludedPendingSummaryImages` lists the note with embed `summary-graphics/x.png`

#### Scenario: Keep a reviewed summary callout

- **WHEN** a concept note contains `> [!info] Summary 圖・醫師已覆核` followed by an image line
- **THEN** both lines appear unchanged in the published raw note and the callout is not counted as excluded

##### Example: filter outcomes

| Body lines | Published lines | Notes |
| ---------- | --------------- | ----- |
| `text <!-- note --> more` | `text  more` | inline comment removed |
| `<!--` / `hidden` / `-->` | `` / `` / `` | multi-line comment emptied |
| `> [!info] Summary 圖・待醫師覆核` / `> ![img](https://x/y.png)` / `` / `after` | `` / `` / `` / `after` | callout block emptied, following paragraph kept |
| fenced block containing `<!-- x -->` | unchanged | fenced code is not filtered |

<!-- @trace
source: content-review-signals
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_publication_filter.py
  - scripts/test_question_review_badge.js
-->