## ADDED Requirements

### Requirement: Concept filter autocomplete

The exam setup form SHALL replace the free-text concept id field with an autocomplete input backed by the concepts index. Typing at least one character SHALL list up to 8 suggestions whose id, name or aliases contain the typed text case-insensitively, ranked with prefix matches (id or name starting with the text) before other matches, then by display name. Each suggestion SHALL display the concept name (falling back to id) and the id. Selecting a suggestion (click, or Enter on the highlighted item, with ArrowUp/ArrowDown to move the highlight) SHALL add the concept id as a removable chip and clear the text; already selected concepts SHALL NOT be suggested again. Backspace in an empty input SHALL remove the last chip. The selected chip ids SHALL be the `concepts` filter used for the pool size and for the exam.

#### Scenario: Search by name fragment

- **WHEN** the user types `absc` and the concepts index contains `brain-abscess` named `Brain abscess`
- **THEN** the suggestion list shows `Brain abscess` with id `brain-abscess`, and choosing it adds a chip and updates the pool size

#### Scenario: Multiple selection

- **WHEN** the user selects `brain-abscess` and then `abpa`
- **THEN** both chips are shown, the filter `concepts` is `["brain-abscess", "abpa"]`, and neither is suggested again

##### Example: ranking

- **GIVEN** concepts `abpa` (name `ABPA`), `brain-abscess` (name `Brain abscess`), `lung-abscess` (name `Lung abscess`, alias `pulmonary abscess`)
- **WHEN** the user types `ab`
- **THEN** suggestions are ordered `ABPA`, `Brain abscess`, `Lung abscess` (prefix match on `ABPA` first, then the substring matches by name)
