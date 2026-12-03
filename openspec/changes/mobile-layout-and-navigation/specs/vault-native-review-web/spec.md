## MODIFIED Requirements

### Requirement: Preserve existing study progress without content overrides

The website SHALL continue to use `rex_progress` for seen, starred, answers, and exam history. The website SHALL not read, merge, write, or display `rex_edits_*` as published question or concept content. The website SHALL NOT offer any control that exports, applies or discards `rex_edits_*` data, and the settings panel SHALL NOT show the legacy 「編輯模式」, 「匯出舊版內容 patch」 or 「放棄所有編輯」 controls.

#### Scenario: Ignore a legacy content patch

- **WHEN** browser storage contains `rex_edits_concepts` with a replacement title for `brain-abscess`
- **THEN** the concept route displays the title from the published vault-native record and raw note, the legacy patch is not merged, and the stored entry is left untouched

#### Scenario: Settings panel without legacy editor controls

- **WHEN** the user opens the settings panel
- **THEN** no element with id `edit-mode-toggle`, `pending-badge`, `export-btn` or `discard-btn` exists in the document

### Requirement: Navigation exposes review and statistics routes

The top navigation and the bottom navigation SHALL include `今日複習` (`#/review`) and `概念` (`#/concepts`); the bottom navigation SHALL also include `設定`, which toggles the settings panel and reflects its state in `aria-expanded`; the settings panel and the `#/review` page SHALL each link to `#/stats` with the label 「統計與弱點」; the mock-exam setup route SHALL present the exam builder filters instead of a bare question count; concept pages SHALL offer `練這個概念的題（跨年交錯）`. Existing routes `#/card`, `#/list`, `#/exam`, `#/concepts`, `#/concept/<id>` SHALL keep their behaviour. Activating any navigation tab SHALL close an open settings panel.

#### Scenario: Reach the review route

- **WHEN** the user taps `今日複習` in the bottom navigation on a phone
- **THEN** the hash becomes `#/review` and the review queue renders

#### Scenario: Reach the concept list from the bottom navigation

- **WHEN** the user taps `概念` in the bottom navigation on a phone
- **THEN** the hash becomes `#/concepts`, the concept list renders and the `概念` tab is marked active

#### Scenario: Open settings from the bottom navigation

- **WHEN** the user taps `設定` in the bottom navigation while the settings panel is hidden
- **THEN** the settings panel becomes visible and the tab has `aria-expanded="true"`

#### Scenario: Statistics from the review page

- **WHEN** the user taps 「統計與弱點」 on `#/review`
- **THEN** the hash becomes `#/stats` and the statistics view renders

#### Scenario: Concept drill entry

- **WHEN** the user opens a concept with 7 related questions across three years and taps the drill entry
- **THEN** card mode starts with an interleaved queue drawn from those 7 questions
