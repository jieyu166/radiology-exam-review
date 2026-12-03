## REMOVED Requirements

### Requirement: Question-edit export stays separate

**Reason**: The legacy question editor was retired by the vault-native cutover; the remaining 「匯出舊版內容 patch」 button only exported stale `rex_edits_*` data and confused users, so the button and `DataLoader.exportAllEdits` are removed.

**Migration**: Content corrections are made in the vault (Obsidian) or reported through the 「回報錯誤」 flow. Users who still need old `rex_edits_*` data can read it from the browser's localStorage developer tools; the site leaves those entries untouched. The study-progress export (`rex-progress-*.json`) is unchanged.
