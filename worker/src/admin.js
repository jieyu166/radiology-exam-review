// /admin/* routes: registration review, user management, audit log and error-report triage (role=admin only).
// Every state-changing action writes an admin_audit row, but only after it actually changed a row.

import { json, HttpError } from './http.js';
import { requireAdmin } from './session.js';
import { routeAdminReports } from './reports.js';
import { hashPassword } from './password.js';
import { iterationsFor } from './auth.js';
import { randomTemporaryPassword } from './util.js';
import { auditStatement, writeAudit, normalizeNote, readOptionalBody, auditLimit, listAudit } from './audit.js';

function changed(result) {
  return !!(result && result.meta && result.meta.changes);
}

// Tables whose rows mean "this account has study data"; a registration with any of them is never deleted.
const USER_DATA_TABLES = ['attempts', 'bookmarks', 'exam_results', 'fsrs_cards', 'fsrs_review_logs', 'user_settings', 'reports'];

async function findUser(db, id) {
  return db.prepare('SELECT id, username, status, disabled_at FROM users WHERE id = ?').bind(id).first();
}

async function requireTarget(db, id) {
  const user = await findUser(db, id);
  if (!user) throw new HttpError(404, 'user_not_found', 'user not found');
  return user;
}

function publicUserRow(row) {
  return {
    id: row.id,
    username: row.username,
    displayName: row.display_name,
    role: row.role,
    status: row.status,
    createdAt: row.created_at,
    disabledAt: row.disabled_at,
    reviewedAt: row.reviewed_at,
    lastLoginAt: row.last_login_at == null ? null : row.last_login_at,
    mustChangePassword: !!row.must_change_password,
  };
}

async function reviewRegistration(env, admin, id, action, note, now) {
  const target = await findUser(env.DB, id);
  const statement = action === 'approve'
    ? env.DB.prepare("UPDATE users SET status = 'active', reviewed_at = ?, reviewed_by = ? WHERE id = ? AND status = 'pending'").bind(now, admin.user.id, id)
    : env.DB.prepare("UPDATE users SET status = 'rejected', disabled_at = ?, reviewed_at = ?, reviewed_by = ? WHERE id = ? AND status = 'pending'").bind(now, now, admin.user.id, id);
  if (!changed(await statement.run())) throw new HttpError(404, 'registration_not_found', 'no pending registration with that id');
  await writeAudit(env.DB, { admin, action, targetType: 'user', targetId: id, targetLabel: target && target.username, note, now });
}

async function unreject(env, admin, id, note, now) {
  const target = await requireTarget(env.DB, id);
  const result = await env.DB.prepare("UPDATE users SET status = 'pending', disabled_at = NULL, reviewed_at = NULL, reviewed_by = NULL WHERE id = ? AND status = 'rejected'").bind(id).run();
  if (!changed(result)) throw new HttpError(409, 'invalid_state', 'only a rejected account can be reopened');
  await writeAudit(env.DB, { admin, action: 'unreject', targetType: 'user', targetId: id, targetLabel: target.username, note, now });
}

async function disable(env, admin, id, note, now) {
  if (id === admin.user.id) throw new HttpError(400, 'cannot_disable_self', 'an admin cannot disable their own account');
  const target = await findUser(env.DB, id);
  const result = await env.DB.prepare('UPDATE users SET disabled_at = ? WHERE id = ? AND disabled_at IS NULL').bind(now, id).run();
  if (!changed(result)) throw new HttpError(404, 'user_not_found', 'user not found or already disabled');
  await env.DB.batch([
    env.DB.prepare('DELETE FROM sessions WHERE user_id = ?').bind(id),
    auditStatement(env.DB, { admin, action: 'disable', targetType: 'user', targetId: id, targetLabel: target && target.username, note, now }),
  ]);
}

async function enable(env, admin, id, note, now) {
  const target = await requireTarget(env.DB, id);
  const result = await env.DB.prepare("UPDATE users SET disabled_at = NULL WHERE id = ? AND status = 'active' AND disabled_at IS NOT NULL").bind(id).run();
  if (!changed(result)) throw new HttpError(409, 'invalid_state', 'only a disabled active account can be enabled');
  await writeAudit(env.DB, { admin, action: 'enable', targetType: 'user', targetId: id, targetLabel: target.username, note, now });
}

/** Issue a one-time temporary password: new hash + must_change_password, all sessions revoked, lockout cleared. */
async function resetPassword(env, admin, id, now) {
  if (id === admin.user.id) throw new HttpError(400, 'cannot_reset_self', 'use change-password for your own account');
  const target = await requireTarget(env.DB, id);
  if (target.status !== 'active') throw new HttpError(409, 'invalid_state', 'only an active account can have its password reset');
  const temporaryPassword = randomTemporaryPassword();
  const passwordHash = await hashPassword(temporaryPassword, iterationsFor(env));
  const update = await env.DB.prepare("UPDATE users SET password_hash = ?, must_change_password = 1 WHERE id = ? AND status = 'active'").bind(passwordHash, id).run();
  if (!changed(update)) throw new HttpError(409, 'invalid_state', 'only an active account can have its password reset');
  await env.DB.batch([
    env.DB.prepare('DELETE FROM sessions WHERE user_id = ?').bind(id),
    env.DB.prepare('DELETE FROM login_attempts WHERE username = ?').bind(target.username),
    // The note is always NULL: the temporary password must never reach the audit log.
    auditStatement(env.DB, { admin, action: 'reset_password', targetType: 'user', targetId: id, targetLabel: target.username, note: null, now }),
  ]);
  return { username: target.username, temporaryPassword };
}

/** Delete a never-activated registration (pending/rejected, no study data) and free its username. */
async function deleteRegistration(env, admin, id, note, now) {
  const target = await requireTarget(env.DB, id);
  if (id === admin.user.id) throw new HttpError(409, 'user_not_deletable', 'cannot delete your own account');
  const guards = USER_DATA_TABLES.map(table => `NOT EXISTS (SELECT 1 FROM ${table} WHERE user_id = ?)`).join(' AND ');
  const result = await env.DB.prepare(`DELETE FROM users WHERE id = ? AND status IN ('pending', 'rejected') AND ${guards}`)
    .bind(id, ...USER_DATA_TABLES.map(() => id)).run();
  if (!changed(result)) throw new HttpError(409, 'user_not_deletable', 'only a pending or rejected account without study data can be deleted');
  await env.DB.batch([
    env.DB.prepare('DELETE FROM login_attempts WHERE username = ?').bind(target.username),
    auditStatement(env.DB, { admin, action: 'delete_registration', targetType: 'user', targetId: id, targetLabel: target.username, note, now }),
  ]);
}

export async function routeAdmin(request, env, ctx, { path, url, cors }) {
  const now = Date.now();
  const admin = await requireAdmin(request, env, now);

  if (path.startsWith('/admin/reports')) {
    const handled = await routeAdminReports(request, env, { path, url, cors, admin, now });
    if (handled) return handled;
  }
  if (path === '/admin/registrations' && request.method === 'GET') {
    const { results } = await env.DB.prepare("SELECT id, username, display_name, created_at FROM users WHERE status = 'pending' ORDER BY created_at, id").all();
    return json(200, { registrations: results.map(row => ({ id: row.id, username: row.username, displayName: row.display_name, createdAt: row.created_at })) }, cors);
  }
  if (path === '/admin/users' && request.method === 'GET') {
    const { results } = await env.DB.prepare('SELECT id, username, display_name, role, status, created_at, disabled_at, reviewed_at, last_login_at, must_change_password FROM users ORDER BY id').all();
    return json(200, { users: results.map(publicUserRow) }, cors);
  }
  if (path === '/admin/audit' && request.method === 'GET') {
    const limit = auditLimit(url && url.searchParams.get('limit'));
    return json(200, { entries: await listAudit(env.DB, limit) }, cors);
  }
  const userDelete = /^\/admin\/users\/(\d+)$/.exec(path);
  if (userDelete && request.method === 'DELETE') {
    const note = normalizeNote((await readOptionalBody(request)).note);
    await deleteRegistration(env, admin, Number(userDelete[1]), note, now);
    return json(200, { ok: true }, cors);
  }
  const action = /^\/admin\/users\/(\d+)\/(approve|reject|unreject|disable|enable|reset-password)$/.exec(path);
  if (action && request.method === 'POST') {
    const id = Number(action[1]);
    const body = await readOptionalBody(request);
    if (action[2] === 'reset-password') {
      const issued = await resetPassword(env, admin, id, now);
      return json(200, { ok: true, username: issued.username, temporaryPassword: issued.temporaryPassword }, cors);
    }
    const note = normalizeNote(body.note);
    if (action[2] === 'approve' || action[2] === 'reject') await reviewRegistration(env, admin, id, action[2], note, now);
    else if (action[2] === 'unreject') await unreject(env, admin, id, note, now);
    else if (action[2] === 'disable') await disable(env, admin, id, note, now);
    else await enable(env, admin, id, note, now);
    return json(200, { ok: true }, cors);
  }
  throw new HttpError(404, 'not_found', `no route for ${request.method} ${path}`);
}
