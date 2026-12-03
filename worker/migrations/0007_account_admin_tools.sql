-- Account administration tools (change: account-admin-tools).
-- Additive only (ALTER TABLE ... ADD COLUMN / CREATE TABLE); no existing row is rewritten or deleted.
-- Effect on existing data:
--   users.must_change_password -> 0 for every existing account (nobody is forced to change password).
--   users.last_login_at        -> NULL for every existing account until its next successful login.
--   reports.admin_note         -> NULL for every existing report.
--   admin_audit                -> new empty table; actions taken before this migration are not back-filled.
-- Deploy order: apply this migration BEFORE deploying the worker code that reads these columns
-- (the new session lookup selects users.must_change_password and would fail on an unmigrated database).

ALTER TABLE users ADD COLUMN must_change_password INTEGER NOT NULL DEFAULT 0 CHECK (must_change_password IN (0, 1));
ALTER TABLE users ADD COLUMN last_login_at INTEGER;

ALTER TABLE reports ADD COLUMN admin_note TEXT;   -- optional administrator note written on resolve / dismiss (<= 500 chars)

CREATE TABLE admin_audit (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  actor_id       INTEGER REFERENCES users(id) ON DELETE SET NULL,
  actor_username TEXT    NOT NULL,                  -- snapshot: survives a later account deletion
  action         TEXT    NOT NULL CHECK (action IN ('approve', 'reject', 'unreject', 'delete_registration', 'disable', 'enable', 'reset_password', 'resolve_report', 'dismiss_report')),
  target_type    TEXT    NOT NULL CHECK (target_type IN ('user', 'report')),
  target_id      INTEGER,                           -- users.id or reports.id; intentionally not a foreign key (deleted registrations keep their audit rows)
  target_label   TEXT    NOT NULL DEFAULT '',       -- username, or "<kind>:<targetId>" for reports
  note           TEXT,                              -- optional administrator note (never a password)
  created_at     INTEGER NOT NULL
);
CREATE INDEX idx_admin_audit_created ON admin_audit (created_at);
