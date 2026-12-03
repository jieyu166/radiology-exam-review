## MODIFIED Requirements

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

## ADDED Requirements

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
