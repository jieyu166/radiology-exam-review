-- Error reports from logged-in users on questions / concepts (change: error-reports-and-concept-names).
-- Additive only. user_id is nullable (ON DELETE SET NULL) so reports survive a future account deletion.
-- category / status are stored as English codes; the front end maps them to Traditional Chinese labels.

CREATE TABLE reports (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id       INTEGER REFERENCES users(id) ON DELETE SET NULL,
  kind          TEXT    NOT NULL CHECK (kind IN ('question', 'concept')),
  target_id     TEXT    NOT NULL,                   -- question id (e.g. 2016-001) or concept id (slug)
  category      TEXT    NOT NULL CHECK (category IN ('answer', 'explanation', 'image', 'layout', 'other')),
  message       TEXT    NOT NULL,                   -- trimmed, 1-1000 characters
  page_url      TEXT,                               -- http(s) URL the report was sent from, <= 500 chars
  source_sha256 TEXT,                               -- record sourceSha256 at report time (64 hex) or NULL
  status        TEXT    NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'resolved', 'dismissed')),
  created_at    INTEGER NOT NULL,
  resolved_at   INTEGER,
  resolved_by   INTEGER REFERENCES users(id)
);
CREATE INDEX idx_reports_status ON reports (status, created_at);
CREATE INDEX idx_reports_user_status ON reports (user_id, status);
