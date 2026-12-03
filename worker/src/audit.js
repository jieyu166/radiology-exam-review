// Administrator audit log (change: account-admin-tools) and the optional {note} body shared by admin actions.
// Audit rows are written only after an action changed a row; notes are administrator free text, never passwords.

import { HttpError } from './http.js';

export const AUDIT_ACTIONS = ['approve', 'reject', 'unreject', 'delete_registration', 'disable', 'enable', 'reset_password', 'resolve_report', 'dismiss_report'];
export const NOTE_MAX = 500;
export const AUDIT_LIST_MAX = 100;

/** Trimmed note or null; throws 400 invalid_note for non-strings or more than NOTE_MAX code points. */
export function normalizeNote(raw) {
  if (raw == null || raw === '') return null;
  if (typeof raw !== 'string') throw new HttpError(400, 'invalid_note', `note must be a string of at most ${NOTE_MAX} characters`);
  const note = raw.trim();
  if (!note) return null;
  if ([...note].length > NOTE_MAX) throw new HttpError(400, 'invalid_note', `note must be a string of at most ${NOTE_MAX} characters`);
  return note;
}

/** Optional JSON body for admin actions: an empty body is {}; anything else must be a JSON object. */
export async function readOptionalBody(request) {
  const text = await request.text();
  if (!text || !text.trim()) return {};
  const type = request.headers.get('Content-Type') || '';
  if (!type.includes('application/json')) throw new HttpError(415, 'unsupported_media_type', 'expected application/json');
  let body;
  try { body = JSON.parse(text); } catch (e) { body = null; }
  if (!body || typeof body !== 'object' || Array.isArray(body)) throw new HttpError(400, 'invalid_json', 'request body must be a JSON object');
  return body;
}

/** Prepared INSERT for one audit row (use directly, or inside DB.batch with the action it records). */
export function auditStatement(db, { admin, action, targetType, targetId, targetLabel, note, now }) {
  if (!AUDIT_ACTIONS.includes(action)) throw new Error(`unknown audit action ${action}`);
  return db.prepare('INSERT INTO admin_audit (actor_id, actor_username, action, target_type, target_id, target_label, note, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(admin.user.id, admin.user.username, action, targetType, targetId == null ? null : Number(targetId), String(targetLabel || ''), note == null ? null : note, now);
}

export async function writeAudit(db, entry) {
  await auditStatement(db, entry).run();
}

/** limit query parameter: integer 1..AUDIT_LIST_MAX, default AUDIT_LIST_MAX. */
export function auditLimit(raw) {
  if (raw == null || raw === '') return AUDIT_LIST_MAX;
  const n = Number(raw);
  if (!Number.isInteger(n) || n < 1 || n > AUDIT_LIST_MAX) throw new HttpError(400, 'invalid_limit', `limit must be an integer between 1 and ${AUDIT_LIST_MAX}`);
  return n;
}

export async function listAudit(db, limit) {
  const { results } = await db.prepare('SELECT id, actor_id, actor_username, action, target_type, target_id, target_label, note, created_at FROM admin_audit ORDER BY created_at DESC, id DESC LIMIT ?')
    .bind(limit).all();
  return results.map(row => ({
    id: row.id,
    actor: { id: row.actor_id, username: row.actor_username },
    action: row.action,
    targetType: row.target_type,
    targetId: row.target_id,
    targetLabel: row.target_label,
    note: row.note,
    createdAt: row.created_at,
  }));
}
