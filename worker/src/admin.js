// /admin/* routes: registration review, user management and error-report triage (role=admin only).

import { json, HttpError } from './http.js';
import { requireAdmin } from './session.js';
import { routeAdminReports } from './reports.js';

function changed(result) {
  return !!(result && result.meta && result.meta.changes);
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
  const review = /^\/admin\/users\/(\d+)\/(approve|reject)$/.exec(path);
  if (review && request.method === 'POST') {
    const id = Number(review[1]);
    const statement = review[2] === 'approve'
      ? env.DB.prepare("UPDATE users SET status = 'active', reviewed_at = ?, reviewed_by = ? WHERE id = ? AND status = 'pending'").bind(now, admin.user.id, id)
      : env.DB.prepare("UPDATE users SET status = 'rejected', disabled_at = ?, reviewed_at = ?, reviewed_by = ? WHERE id = ? AND status = 'pending'").bind(now, now, admin.user.id, id);
    if (!changed(await statement.run())) throw new HttpError(404, 'registration_not_found', 'no pending registration with that id');
    return json(200, { ok: true }, cors);
  }
  if (path === '/admin/users' && request.method === 'GET') {
    const { results } = await env.DB.prepare('SELECT id, username, display_name, role, status, created_at, disabled_at, reviewed_at FROM users ORDER BY id').all();
    return json(200, {
      users: results.map(row => ({
        id: row.id,
        username: row.username,
        displayName: row.display_name,
        role: row.role,
        status: row.status,
        createdAt: row.created_at,
        disabledAt: row.disabled_at,
        reviewedAt: row.reviewed_at,
      })),
    }, cors);
  }
  const disable = /^\/admin\/users\/(\d+)\/disable$/.exec(path);
  if (disable && request.method === 'POST') {
    const id = Number(disable[1]);
    if (id === admin.user.id) throw new HttpError(400, 'cannot_disable_self', 'an admin cannot disable their own account');
    const result = await env.DB.prepare('UPDATE users SET disabled_at = ? WHERE id = ? AND disabled_at IS NULL').bind(now, id).run();
    if (!changed(result)) throw new HttpError(404, 'user_not_found', 'user not found or already disabled');
    await env.DB.prepare('DELETE FROM sessions WHERE user_id = ?').bind(id).run();
    return json(200, { ok: true }, cors);
  }
  throw new HttpError(404, 'not_found', `no route for ${request.method} ${path}`);
}
