## MODIFIED Requirements

### Requirement: Preserve unknown source content explicitly

Validation SHALL compare every published raw asset hash to the `publishedSha256` produced by recompiling the current source with the publication filter, SHALL confirm that the manifest `sourceSha256` and `publishedSha256` match the recompiled values, and SHALL confirm that every heading of the filtered source appears in the emitted outline. Unsupported safe Markdown constructs SHALL produce warnings with source path and line number. The renderer contract fixture suite SHALL include every syntax class observed by the syntax inventory.

#### Scenario: Report an unknown safe construct

- **WHEN** a published note contains a syntax inventory entry that is not in the renderer support list and is not required for question interaction
- **THEN** validation records a warning with source path and line number while retaining the raw source asset

#### Scenario: Detect a tampered filtered raw note

- **WHEN** a package raw note for a source containing an HTML comment is replaced with the unfiltered source bytes
- **THEN** validation fails with `raw_source_hash_mismatch` for that source path

#### Scenario: Accept a filtered raw note

- **WHEN** a package is built from a vault whose notes contain SR comments and pending summary callouts and is validated against the same vault
- **THEN** validation reports no `raw_source_hash_mismatch` and no `manifest_mismatch`
