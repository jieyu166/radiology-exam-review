-- Self-registration with administrator approval (change: self-registration-approval).
-- Additive only: existing rows become status='active'; disabled accounts keep disabled_at and stay unable to log in.
-- The invites table is intentionally left untouched (retained as history; no route reads or writes it any more).

ALTER TABLE users ADD COLUMN status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('pending', 'active', 'rejected'));
ALTER TABLE users ADD COLUMN reviewed_at INTEGER;
ALTER TABLE users ADD COLUMN reviewed_by INTEGER REFERENCES users(id);

CREATE INDEX idx_users_status ON users (status, created_at);
