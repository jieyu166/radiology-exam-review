// /auth/* routes: self-service registration (pending admin approval), login with throttling + lockout, logout, me.

import { json, readJson, HttpError, bearerToken } from './http.js';
import { hashPassword, verifyPassword, isValidPassword, PBKDF2_ITERATIONS, PASSWORD_MIN, PASSWORD_MAX } from './password.js';
import { createSession, lookupSession, deleteSessionByToken, deleteUserSessions, requireUser } from './session.js';
import { normalizeUsername, isValidUsername, parseList } from './util.js';

export const MAX_FAILURES = 5;
export const LOCK_MS = 15 * 60 * 1000;
export const DEFAULT_MAX_PENDING = 50;
const AUTH_FAILED = 'account or password incorrect';

export function roleFor(username, env) {
  return parseList(env.ADMIN_USERNAMES).includes(username) ? 'admin' : 'member';
}

/** Iteration count: env PBKDF2_ITERATIONS (tuned per plan CPU budget) or the code default; never above the workerd cap. */
export function iterationsFor(env) {
  const raw = Number(env && env.PBKDF2_ITERATIONS);
  return Number.isFinite(raw) && raw >= 1000 ? Math.trunc(raw) : PBKDF2_ITERATIONS;
}

/** Pending-queue cap: env MAX_PENDING_ACCOUNTS (>= 0) or the default 50. */
export function maxPendingFor(env) {
  const raw = Number(env && env.MAX_PENDING_ACCOUNTS);
  return env && env.MAX_PENDING_ACCOUNTS != null && env.MAX_PENDING_ACCOUNTS !== '' && Number.isFinite(raw) && raw >= 0 ? Math.trunc(raw) : DEFAULT_MAX_PENDING;
}

function publicUser(row) {
  return { id: row.id, username: row.username, displayName: row.display_name, role: row.role, mustChangePassword: !!row.must_change_password };
}

async function activeUserCount(db) {
  const row = await db.prepare("SELECT COUNT(*) AS n FROM users WHERE status = 'active'").first();
  return row ? Number(row.n) : 0;
}

function normalizeCode(raw) {
  return String(raw == null ? '' : raw).trim().toUpperCase().replace(/[^A-Z2-7]/g, '');
}

function isUniqueViolation(error) {
  return /UNIQUE constraint failed/i.test(String(error && error.message || error));
}

/**
 * Registration: anyone may apply; the account starts status='pending' and gets no session until an admin approves it.
 * Exception: while no active account exists, bootstrapCode === BOOTSTRAP_INVITE_CODE creates an active account (first admin).
 */
export async function register(env, body, meta) {
  const now = meta.now;
  if (env.REGISTER_LIMITER && typeof env.REGISTER_LIMITER.limit === 'function') {
    const { success } = await env.REGISTER_LIMITER.limit({ key: `register:${meta.clientIp || 'unknown'}` });
    if (!success) throw new HttpError(429, 'rate_limited', 'too many registration attempts, slow down');
  }
  const username = normalizeUsername(body.username);
  if (!isValidUsername(username)) throw new HttpError(400, 'invalid_username', 'username must match ^[a-z0-9][a-z0-9_.-]{2,31}$');
  if (!isValidPassword(body.password)) throw new HttpError(400, 'invalid_password', `password must be ${PASSWORD_MIN}-${PASSWORD_MAX} characters`);
  const displayName = String(body.displayName || '').trim().slice(0, 64) || username;

  const bootstrapSecret = normalizeCode(env.BOOTSTRAP_INVITE_CODE);
  const suppliedCode = normalizeCode(body.bootstrapCode);
  const bootstrap = !!bootstrapSecret && suppliedCode === bootstrapSecret && (await activeUserCount(env.DB)) === 0;

  const existing = await env.DB.prepare('SELECT id FROM users WHERE username = ?').bind(username).first();
  if (existing) throw new HttpError(409, 'username_taken', 'username already exists');

  const passwordHash = await hashPassword(body.password, iterationsFor(env));
  const role = roleFor(username, env);
  let result;
  try {
    if (bootstrap) {
      result = await env.DB.prepare("INSERT INTO users (username, display_name, password_hash, role, created_at, status) VALUES (?, ?, ?, ?, ?, 'active')")
        .bind(username, displayName, passwordHash, role, now).run();
    } else {
      // Single conditional statement: the pending cap cannot be exceeded by concurrent requests.
      result = await env.DB.prepare("INSERT INTO users (username, display_name, password_hash, role, created_at, status) "
        + "SELECT ?, ?, ?, ?, ?, 'pending' WHERE (SELECT COUNT(*) FROM users WHERE status = 'pending') < ?")
        .bind(username, displayName, passwordHash, role, now, maxPendingFor(env)).run();
    }
  } catch (error) {
    if (isUniqueViolation(error)) throw new HttpError(409, 'username_taken', 'username already exists');
    throw error;
  }
  if (!(result && result.meta && result.meta.changes)) {
    throw new HttpError(503, 'registration_queue_full', 'too many pending registrations, try again later');
  }
  const created = await env.DB.prepare('SELECT id, username, display_name, role FROM users WHERE username = ?').bind(username).first();
  if (!bootstrap) {
    return { status: 201, body: { status: 'pending', user: { username: created.username, displayName: created.display_name } } };
  }
  const session = await createSession(env.DB, created.id, meta.userAgent, now);
  return { status: 201, body: { status: 'active', token: session.token, expiresAt: session.expiresAt, user: publicUser(created), bootstrap: true } };
}

async function lockState(db, username, now) {
  const row = await db.prepare('SELECT failed_count, locked_until FROM login_attempts WHERE username = ?').bind(username).first();
  if (!row) return { failedCount: 0, lockedUntil: null, locked: false };
  const locked = !!row.locked_until && row.locked_until > now;
  return { failedCount: row.failed_count, lockedUntil: row.locked_until, locked };
}

async function recordFailure(db, username, now) {
  const state = await lockState(db, username, now);
  const failedCount = (state.lockedUntil && state.lockedUntil <= now ? 0 : state.failedCount) + 1;
  const lockedUntil = failedCount >= MAX_FAILURES ? now + LOCK_MS : null;
  await db.prepare('INSERT INTO login_attempts (username, failed_count, locked_until, updated_at) VALUES (?, ?, ?, ?) '
    + 'ON CONFLICT(username) DO UPDATE SET failed_count = excluded.failed_count, locked_until = excluded.locked_until, updated_at = excluded.updated_at')
    .bind(username, failedCount, lockedUntil, now).run();
}

async function clearFailures(db, username, now) {
  await db.prepare('INSERT INTO login_attempts (username, failed_count, locked_until, updated_at) VALUES (?, 0, NULL, ?) '
    + 'ON CONFLICT(username) DO UPDATE SET failed_count = 0, locked_until = NULL, updated_at = excluded.updated_at').bind(username, now).run();
}

export async function login(env, body, meta) {
  const now = meta.now;
  const username = normalizeUsername(body.username);
  const password = typeof body.password === 'string' ? body.password : '';
  if (!username) throw new HttpError(401, 'auth_failed', AUTH_FAILED);

  if (env.LOGIN_LIMITER && typeof env.LOGIN_LIMITER.limit === 'function') {
    const { success } = await env.LOGIN_LIMITER.limit({ key: username });
    if (!success) throw new HttpError(429, 'rate_limited', 'too many login attempts, slow down');
  }
  const state = await lockState(env.DB, username, now);
  if (state.locked) throw new HttpError(423, 'locked', 'account temporarily locked', { retryAfterSeconds: Math.ceil((state.lockedUntil - now) / 1000) });

  const user = await env.DB.prepare('SELECT id, username, display_name, password_hash, role, disabled_at, status, must_change_password FROM users WHERE username = ?').bind(username).first();
  const iterations = iterationsFor(env);
  const verified = user ? await verifyPassword(password, user.password_hash, iterations) : { ok: false, needsRehash: false };
  if (!user || !verified.ok) {
    await recordFailure(env.DB, username, now);
    throw new HttpError(401, 'auth_failed', AUTH_FAILED);
  }
  // Status is revealed only to someone who knows the password; neither case counts as a failed attempt.
  if (user.status === 'pending') {
    await clearFailures(env.DB, username, now);
    throw new HttpError(403, 'pending_approval', 'account is awaiting administrator approval');
  }
  if (user.status === 'rejected') {
    await clearFailures(env.DB, username, now);
    throw new HttpError(403, 'rejected', 'account application was not approved');
  }
  if (user.disabled_at || user.status !== 'active') {
    await recordFailure(env.DB, username, now);
    throw new HttpError(401, 'auth_failed', AUTH_FAILED);
  }
  await clearFailures(env.DB, username, now);
  const role = roleFor(username, env);
  const updates = [env.DB.prepare('UPDATE users SET last_login_at = ? WHERE id = ?').bind(now, user.id)];
  if (verified.needsRehash) updates.push(env.DB.prepare('UPDATE users SET password_hash = ? WHERE id = ?').bind(await hashPassword(password, iterations), user.id));
  if (role !== user.role) updates.push(env.DB.prepare('UPDATE users SET role = ? WHERE id = ?').bind(role, user.id));
  await env.DB.batch(updates);
  const session = await createSession(env.DB, user.id, meta.userAgent, now);
  return { status: 200, body: { token: session.token, expiresAt: session.expiresAt, user: publicUser(Object.assign({}, user, { role })) } };
}

/**
 * Self-service password change. Allowed while must_change_password is set (that is how a temporary password is replaced).
 * A wrong current password is 400 (not 401) so the client keeps its session; other sessions are revoked on success.
 */
export async function changePassword(env, resolved, body, now) {
  const userId = resolved.user.id;
  if (env.PASSWORD_LIMITER && typeof env.PASSWORD_LIMITER.limit === 'function') {
    const { success } = await env.PASSWORD_LIMITER.limit({ key: `password:${userId}` });
    if (!success) throw new HttpError(429, 'rate_limited', 'too many password change attempts, slow down');
  }
  const currentPassword = typeof body.currentPassword === 'string' ? body.currentPassword : '';
  const newPassword = body.newPassword;
  if (!isValidPassword(newPassword)) throw new HttpError(400, 'invalid_password', `password must be ${PASSWORD_MIN}-${PASSWORD_MAX} characters`);
  const row = await env.DB.prepare('SELECT password_hash FROM users WHERE id = ?').bind(userId).first();
  const iterations = iterationsFor(env);
  const verified = row ? await verifyPassword(currentPassword, row.password_hash, iterations) : { ok: false };
  if (!verified.ok) throw new HttpError(400, 'current_password_incorrect', 'current password is incorrect');
  if (newPassword === currentPassword) throw new HttpError(400, 'password_unchanged', 'new password must differ from the current one');
  const passwordHash = await hashPassword(newPassword, iterations);
  await env.DB.batch([
    env.DB.prepare('UPDATE users SET password_hash = ?, must_change_password = 0 WHERE id = ?').bind(passwordHash, userId),
    env.DB.prepare('DELETE FROM sessions WHERE user_id = ? AND id <> ?').bind(userId, resolved.session.id),
  ]);
  return Object.assign({}, resolved.user, { mustChangePassword: false });
}

export async function routeAuth(request, env, ctx, { path, cors }) {
  const now = Date.now();
  const meta = { now, userAgent: request.headers.get('User-Agent') || '', clientIp: request.headers.get('CF-Connecting-IP') || '' };
  if (path === '/auth/register' && request.method === 'POST') {
    const result = await register(env, await readJson(request), meta);
    return json(result.status, result.body, cors);
  }
  if (path === '/auth/login' && request.method === 'POST') {
    const result = await login(env, await readJson(request), meta);
    return json(result.status, result.body, cors);
  }
  if (path === '/auth/logout' && request.method === 'POST') {
    const token = bearerToken(request);
    if (token) await deleteSessionByToken(env.DB, token);
    return json(200, { ok: true }, cors);
  }
  if (path === '/auth/me' && request.method === 'GET') {
    const resolved = await requireUser(request, env, now, { allowPasswordChange: true });
    return json(200, { user: resolved.user, session: resolved.session }, cors);
  }
  if (path === '/auth/logout-all' && request.method === 'POST') {
    const resolved = await requireUser(request, env, now, { allowPasswordChange: true });
    const revoked = await deleteUserSessions(env.DB, resolved.user.id);
    return json(200, { ok: true, revoked }, cors);
  }
  if (path === '/auth/change-password' && request.method === 'POST') {
    const resolved = await requireUser(request, env, now, { allowPasswordChange: true });
    const user = await changePassword(env, resolved, await readJson(request), now);
    return json(200, { ok: true, user }, cors);
  }
  throw new HttpError(404, 'not_found', `no route for ${request.method} ${path}`);
}

export { lookupSession };
