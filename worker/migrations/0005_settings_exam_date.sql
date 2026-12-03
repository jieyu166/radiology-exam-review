-- Exam-date pacing settings (change: exam-insights-and-pacing).
-- Additive only: existing rows get exam_date '' (unset) and auto_new_per_day 0 (off).
-- Deploy order: apply this migration (npm run migrate:remote) BEFORE deploying the worker code that writes these columns.

ALTER TABLE user_settings ADD COLUMN exam_date TEXT NOT NULL DEFAULT '';
ALTER TABLE user_settings ADD COLUMN auto_new_per_day INTEGER NOT NULL DEFAULT 0;
