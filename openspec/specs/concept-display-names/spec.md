# concept-display-names Specification

## Purpose

TBD - created by archiving change 'error-reports-and-concept-names'. Update Purpose after archive.

## Requirements

### Requirement: Concept index publishes display name and summary

Every entry of `indexes/concepts.json` SHALL carry a string `name` and a string `summary`. `name` SHALL be the trimmed frontmatter `name` when it is non-empty and differs from the concept id; otherwise it SHALL be the first non-empty frontmatter alias; otherwise the frontmatter `name` or, when that is empty, the id. `summary` SHALL be plain text taken from the first bold span (`**…**`) that opens the first body paragraph (headings, blank lines, callouts and embeds skipped); when that span does not end with sentence punctuation (。！？.!?) it is only the subject and the first sentence of the whole paragraph SHALL be used instead; the result SHALL be used when it has at least 12 characters; otherwise from the first two bullets under the `## Summary` heading joined with 「；」; otherwise the empty string. Plain-text conversion SHALL drop footnote references, Markdown emphasis, inline code marks, highlight marks and HTML tags, SHALL replace `[[target|label]]` with `label`, `[[target]]` with `target` and `[text](url)` with `text`, and SHALL collapse whitespace. A summary longer than 160 characters SHALL be cut to 159 characters followed by 「…」. Repeated builds SHALL produce identical bytes.

#### Scenario: Card whose name equals its slug

- **WHEN** `concepts/upj-obstruction.md` has `name: upj-obstruction` and aliases `[Ureteropelvic junction obstruction, UPJO]`
- **THEN** its index entry has `name: "Ureteropelvic junction obstruction"`

#### Scenario: Summary from the bold lead sentence

- **WHEN** a concept body starts with `# brain-abscess` followed by `**Ring-enhancing lesion with restricted diffusion[^1] is the key sign.** More text.`
- **THEN** the entry has `summary: "Ring-enhancing lesion with restricted diffusion is the key sign."`

##### Example: summary sources

| Body | summary |
| --- | --- |
| lead `**Short.**`, `## Summary` bullets `- **定義**:A[^1]` and `- B` and `- C` | `定義:A；B` |
| no bold lead, no `## Summary` | empty string |
| bold lead of 200 characters | first 159 characters + `…` |
| lead `**See [[lam\|LAM]] and [[plch]] details now.**` | `See LAM and plch details now.` |
| lead `**急性間質性肺炎（AIP）**為快速進展的間質性肺炎，CT 分三期。其他。` | `急性間質性肺炎（AIP）為快速進展的間質性肺炎，CT 分三期。` |


<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Question cards show related concepts by name with a summary

After the answer is revealed, the question card SHALL show one 「相關概念」 block listing each concept of `sr.conceptIds` once (deduplicated case-insensitively) as a link to `#/concept/<id>` that opens in a new tab (`target="_blank"`, `rel="noopener"`), showing the index `name` and, when non-empty, the index `summary` on the line below. A concept id absent from the index SHALL be shown by its id without a summary. Before the answer is revealed the block SHALL NOT be shown. When rendering the explanation, the card SHALL omit lines that consist only of a 「概念：」 label followed by wikilinks, and SHALL omit a `概念` or `相關概念` heading whose section contains only non-image note embeds; the raw note and other explanation lines SHALL be rendered unchanged.

#### Scenario: Revealed card with duplicated concept references

- **WHEN** question 2016-001 has `conceptIds: ["upj-obstruction"]`, its explanation ends with `概念：[[upj-obstruction]]` and `## 概念` + `![[upj-obstruction]]`, and the user answers it
- **THEN** the card shows exactly one link to `#/concept/upj-obstruction` labeled 「Ureteropelvic junction obstruction」 with its summary, and the text `upj-obstruction` does not appear as visible link or embed text in the explanation

#### Scenario: Unanswered card

- **WHEN** the card is rendered with `revealed: false`
- **THEN** no 「相關概念」 block is rendered


<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Concept pages and lists show the display name

The concept page SHALL render the display name as its `h1` with the concept id as a small subtitle, and SHALL NOT render a leading level-1 heading of the note body whose text equals the id or the display name (case-insensitive). The concept list SHALL label each concept with its display name, and the question list SHALL show concept display names instead of ids while search still matches ids.

#### Scenario: Concept page title

- **WHEN** the user opens `#/concept/upj-obstruction`
- **THEN** the page `h1` reads 「Ureteropelvic junction obstruction」, a subtitle reads `upj-obstruction`, and the rendered note body contains no `h1` reading `upj-obstruction`

#### Scenario: Question list concept column

- **WHEN** the question list shows 2016-001
- **THEN** its concept column reads 「Ureteropelvic junction obstruction」 and typing `upj-obstruction` in the search box still finds it

<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->