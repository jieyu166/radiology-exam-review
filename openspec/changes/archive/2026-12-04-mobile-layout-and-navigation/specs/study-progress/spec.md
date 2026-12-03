## MODIFIED Requirements

### Requirement: Study progress does not override published content

The system SHALL use `rex_progress` only for study state. The system SHALL not use `rex_edits_*` to override titles, question text, options, answers, explanations, concept fields, or any published raw Markdown. The system SHALL NOT read, export, modify or delete `rex_edits_*` entries; `DataLoader` SHALL NOT expose `exportAllEdits` or `exportLegacyEdits`.

#### Scenario: Legacy patches are ignored and left untouched

- **WHEN** browser storage contains one or more `rex_edits_*` entries
- **THEN** the displayed published content remains unchanged by those entries, the entries stay in storage unchanged, and `DataLoader.exportAllEdits` and `DataLoader.exportLegacyEdits` are undefined
