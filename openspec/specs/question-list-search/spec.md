# question-list-search Specification

## Purpose

TBD - created by archiving change 'mobile-layout-and-navigation'. Update Purpose after archive.

## Requirements

### Requirement: Compiler publishes a question text index

The vault-native compiler SHALL write `indexes/question-text.json` with `schemaVersion` and `entries`, one entry per published question that has an SR projection, sorted by id. Each entry SHALL contain `id`, `stem` and `options`. `stem` SHALL be the plain text of the question lines before the first option (Obsidian tags such as `#交換` and `#2020交換` at the start of a line removed, then the same plain-text conversion used for concept summaries applied: footnote references, embeds, emphasis, highlight and code marks and HTML tags dropped, wikilinks replaced by their label or target, whitespace collapsed). `options` SHALL be a list of `{letter, text}` in source order where `text` is the plain text of the option lines without the `(A)` / `A.` marker. The index SHALL NOT contain the explanation after the `??` boundary nor the `reference` field. Repeated builds SHALL produce identical bytes.

#### Scenario: Question with tags and options

- **WHEN** `questions/2020/2020-010.md` has the stem line `#交換 #2020交換 #Breast 下列 Digital Breast Tomosynthesis 何者為**錯**?` followed by options `(A) Most DBT units …` through `(D) …`
- **THEN** its entry has `stem: "下列 Digital Breast Tomosynthesis 何者為錯?"` and four options with letters `A`–`D` whose texts start without the letter marker


<!-- @trace
source: mobile-layout-and-navigation
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/data-loader.js
  - js/filter-summary.js
  - js/list-search.js
  - js/vault-app.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_filter_summary.js
  - scripts/test_list_search.js
  - scripts/test_study_progress.js
  - scripts/test_vault_site.py
-->

---
### Requirement: Question list loads in pages and shows the stem first line

The `#/list` route SHALL render at most 50 question items initially and SHALL append the next 50 items when a sentinel at the end of the list scrolls into view or when the user activates the 「載入更多」 button, until all matching items are shown. Changing the filters or the search query SHALL reset the list to the first 50 items. Each item SHALL show the question id, its subspecialties, years, concept display names and, once `indexes/question-text.json` has loaded, the first 80 characters of the plain-text stem (with 「…」 when truncated). The header SHALL show the total number of matching questions.

#### Scenario: Initial render of 3009 questions

- **WHEN** the user opens `#/list` with no filters
- **THEN** the header reads 「共 3009 題」, exactly 50 items are in the DOM, and a 「載入更多」 control is present

#### Scenario: Load more

- **WHEN** the user scrolls to the end of the first 50 items
- **THEN** 100 items are in the DOM

##### Example: page boundaries

| total | shown | next shown |
| --- | --- | --- |
| 3009 | 0 | 50 |
| 3009 | 3000 | 3009 |
| 30 | 0 | 30 |
| 0 | 0 | 0 |


<!-- @trace
source: mobile-layout-and-navigation
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/data-loader.js
  - js/filter-summary.js
  - js/list-search.js
  - js/vault-app.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_filter_summary.js
  - scripts/test_list_search.js
  - scripts/test_study_progress.js
  - scripts/test_vault_site.py
-->

---
### Requirement: Question list full-text search

The list search box SHALL match each question against a lower-cased text made of its id, years, subspecialties, concept ids, concept display names, plain-text stem and option texts. The query SHALL be split on whitespace (including the full-width space) into terms; a question SHALL match only when every term occurs in that text, compared case-insensitively, so Chinese and English terms both work. While `indexes/question-text.json` is still loading the search SHALL match only the index fields and the page SHALL show 「全文索引載入中」. For each matching question whose stem or options contain a term, the item SHALL show a snippet of at most about 100 characters around the first hit, prefixed or suffixed with 「…」 when cut, with every occurrence of every term inside the snippet wrapped in `<mark>`; text SHALL be HTML-escaped. When the hit is only in an option the snippet SHALL start with the option letter in the form `(B) `. When no stem or option text contains a term, the item SHALL show the stem first line without marks.

#### Scenario: Search the stem in English, any case

- **WHEN** the user types `tomosynthesis GLANDULAR` in the list search
- **THEN** question 2020-010 is listed and its snippet marks `Tomosynthesis` or `glandular` with `<mark>`

#### Scenario: Chinese term

- **WHEN** the user types `何者為錯`
- **THEN** every listed question contains that text in its stem or options and the snippet marks it

##### Example: matching rules

| query | haystack contains | matches |
| --- | --- | --- |
| upj obstruction | ureteropelvic junction (upj) obstruction | yes |
| upj kidney | upj but not kidney | no |
| empty string | anything | yes |
| two spaces, dbt, full-width space, 錯 | dbt and 錯 | yes |

<!-- @trace
source: mobile-layout-and-navigation
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/data-loader.js
  - js/filter-summary.js
  - js/list-search.js
  - js/vault-app.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_filter_summary.js
  - scripts/test_list_search.js
  - scripts/test_study_progress.js
  - scripts/test_vault_site.py
-->