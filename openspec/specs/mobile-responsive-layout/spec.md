# mobile-responsive-layout Specification

## Purpose

TBD - created by archiving change 'mobile-layout-and-navigation'. Update Purpose after archive.

## Requirements

### Requirement: Filter bar collapses into a summary row on narrow screens

When the viewport is narrower than 768 CSS pixels, the filter bar on `#/card`, `#/list` and `#/review` SHALL show only one row containing the current filter summary text and a button labelled 「篩選」; the year select, the subspecialty pills and the three toggles SHALL NOT be visible until the user activates that button. Activating the button SHALL open the filter controls as a bottom sheet over a dimmed backdrop with a 「完成」 button; tapping 「完成」, the backdrop, or pressing Escape SHALL close it. Changing a filter inside the sheet SHALL apply immediately and update the summary text. The filter button SHALL expose `aria-expanded` reflecting the sheet state and SHALL show the number of active filters when at least one filter is active. When the viewport is 768 CSS pixels or wider, the summary row SHALL be hidden and the full filter bar SHALL be shown as before. The summary text SHALL be produced by `FilterSummary.describe` in `js/filter-summary.js`: the year part is 「全部年份」 or 「<year> 年」, the subspecialty part is 「全部次專科」 or the subspecialty key, followed by 「已確認」, 「收藏」 and 「最近答錯」 for each enabled toggle, all joined with 「・」.

#### Scenario: Default summary on a phone

- **WHEN** the user opens `#/card` at 375×812 with no filters
- **THEN** the filter area is one row reading 「全部年份・全部次專科」 with a 「篩選」 button, and no subspecialty pill is visible

#### Scenario: Filter through the bottom sheet

- **WHEN** the user taps 「篩選」, taps the `NR` pill and then 「完成」
- **THEN** the sheet closes, the summary reads 「全部年份・NR」, the button shows 1 active filter, and the card counter reflects only NR questions

##### Example: summary text

| year | sub | checked | starred | wrong | text | active count |
| --- | --- | --- | --- | --- | --- | --- |
| '' | '' | false | false | false | 全部年份・全部次專科 | 0 |
| '2020' | '' | false | false | false | 2020 年・全部次專科 | 1 |
| '' | 'H&N' | true | false | false | 全部年份・H&N・已確認 | 2 |
| '2018' | 'NR' | true | true | true | 2018 年・NR・已確認・收藏・最近答錯 | 5 |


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
### Requirement: Compact header while scrolling on narrow screens

When the viewport is narrower than 768 CSS pixels, the top brand bar SHALL scroll away with the page and only the filter summary row (on routes that show filters) SHALL remain sticky at the top of the viewport. The settings panel SHALL open as a full-width panel that has its own 「關閉」 button and leaves the bottom navigation visible.

#### Scenario: Scroll a long explanation

- **WHEN** the user scrolls down 600px on `#/card` at 375×812
- **THEN** the brand bar is no longer visible and the sticky region at the top is at most 56px tall

#### Scenario: Close settings on a phone

- **WHEN** the user opens the settings panel from the bottom navigation and taps 「關閉」
- **THEN** the panel is hidden and the page content is visible again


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
### Requirement: Main screens fit narrow viewports without horizontal scrolling

At viewport widths of 375 and 414 CSS pixels, the routes `#/card` (question, options, revealed explanation, badges, related concept cards, 「回報錯誤」 button), `#/list`, `#/review` (including the rating bar), `#/exam`, `#/exam/active`, the mock-exam result view, `#/stats`, `#/concepts`, `#/concept/<id>` and the open settings panel SHALL render with `document.documentElement.scrollWidth` not greater than `window.innerWidth`. Wide content inside notes (tables, code blocks, math) SHALL scroll inside its own container instead of widening the page. Buttons, options, pills, toggles, rating buttons and navigation tabs on these screens SHALL have a touch target of at least 44×44 CSS pixels, and body text SHALL be at least 15px.

#### Scenario: Revealed card on a 375px phone

- **WHEN** the user answers a question on `#/card` at 375×812 so that the explanation, related concepts and 「回報錯誤」 button are shown
- **THEN** `document.documentElement.scrollWidth` equals 375 and every option button is at least 44px tall

#### Scenario: Wide note table

- **WHEN** a concept page contains a table wider than the viewport at 414×896
- **THEN** the table scrolls horizontally inside its wrapper and the page itself does not scroll horizontally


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
### Requirement: Bottom navigation respects the safe area

On viewports narrower than 768 CSS pixels the bottom navigation SHALL be shown, SHALL add `env(safe-area-inset-bottom)` to its height as bottom padding, and the page SHALL reserve the same total height below the main content so that the last line of content and any action button are never covered by the bottom navigation. The viewport meta tag SHALL include `viewport-fit=cover`. On viewports 768 CSS pixels or wider the bottom navigation SHALL be hidden and the top navigation tabs shown.

#### Scenario: Last element above the bottom navigation

- **WHEN** the user scrolls to the bottom of `#/exam` at 375×812
- **THEN** the 「開始模擬考」 button's bottom edge is above the bottom navigation's top edge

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