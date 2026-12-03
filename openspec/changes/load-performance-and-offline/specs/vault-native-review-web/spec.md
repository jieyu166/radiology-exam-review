## MODIFIED Requirements

### Requirement: Load vault-native publication data lazily

The review website SHALL load the lightweight `questions`, `concepts` and `relations` indexes before loading an individual record or raw Markdown note, and SHALL resolve each entry's `recordPath` and `rawPath` from those index entries. The manifest SHALL be loaded only when an indexed entry lacks `recordPath` or `rawPath`; an id missing from both indexes SHALL resolve to no note without loading the manifest, and the `search` index SHALL be loaded only when `ContentStore.loadSearchIndex()` or `ContentStore.search()` is called. Publication JSON requests SHALL use `cache: 'no-cache'` so unchanged files revalidate with a conditional request instead of re-downloading. A concept route and question route SHALL lazy-load only the selected record and raw note. The website SHALL not require legacy concept detail JSON or legacy year JSON to render a vault-native route.

#### Scenario: Open a concept route

- **WHEN** a user navigates to the published concept `brain-abscess`
- **THEN** the website loads its index metadata and the selected concept record/raw note without loading every concept raw note

#### Scenario: First load skips manifest and search index

- **WHEN** the card route loads for the first time
- **THEN** the browser requests `indexes/questions.json`, `indexes/concepts.json` and `indexes/relations.json` and does not request `manifest.json` or `indexes/search.json`
