// Error reports: POST /reports (logged-in users) and /admin/reports* (admins, dispatched from admin.js).

import { json, readJson, HttpError } from './http.js';
import { requireUser } from './session.js';
import { auditStatement, normalizeNote, readOptionalBody } from './audit.js';

export const REPORT_KINDS = ['question', 'concept'];
export const REPORT_CATEGORIES = ['answer', 'explanation', 'image', 'layout', 'other'];
export const REPORT_STATUSES = ['open', 'resolved', 'dismissed'];
export const MESSAGE_MAX = 1000;
export const TARGET_MAX = 128;
export const PAGE_URL_MAX = 500;
export const DEFAULT_MAX_OPEN_REPORTS = 100;
export const LIST_LIMIT = 500;
export const MINE_LIMIT = 200;

const TARGET_RE = /^[A-Za-z0-9_][A-Za-z0-9_.-]*$/;
const SHA256_RE = /^[0-9a-f]{64}$/;

/** Open-report cap per user: env MAX_OPEN_REPORTS_PER_USER (>= 0) or the default 100. */
export function maxOpenReportsFor(env) {
  const raw = env && env.MAX_OPEN_REPORTS_PER_USER;
  const n = Number(raw);
  return raw != null && raw !== '' && Number.isFinite(n) && n >= 0 ? Math.trunc(n) : DEFAULT_MAX_OPEN_REPORTS;
}

function codePointLength(text) {
  return [...text].length;
}

/** Validate a report body; returns the normalized fields or throws HttpError(400, invalid_<field>). */
export function validateReport(body) {
  const kind = typeof body.kind === 'string' ? body.kind : '';
  if (!REPORT_KINDS.includes(kind)) throw new HttpError(400, 'invalid_kind', `kind must be one of ${REPORT_KINDS.join(', ')}`);
  const targetId = typeof body.targetId === 'string' ? body.targetId.trim() : '';
  if (!targetId || targetId.length > TARGET_MAX || !TARGET_RE.test(targetId)) throw new HttpError(400, 'invalid_target', 'targetId must be a question or concept id');
  const category = typeof body.category === 'string' ? body.category : '';
  if (!REPORT_CATEGORIES.includes(category)) throw new HttpError(400, 'invalid_category', `category must be one of ${REPORT_CATEGORIES.join(', ')}`);
  const message = typeof body.message === 'string' ? body.message.trim() : '';
  if (!message || codePointLength(message) > MESSAGE_MAX) throw new HttpError(400, 'invalid_message', `message must be 1-${MESSAGE_MAX} characters`);
  let pageUrl = null;
  if (body.pageUrl != null && body.pageUrl !== '') {
    if (typeof body.pageUrl !== 'string' || body.pageUrl.length > PAGE_URL_MAX) throw new HttpError(400, 'invalid_page_url', `pageUrl must be an http(s) URL of at most ${PAGE_URL_MAX} characters`);
    let parsed;
    try { parsed = new URL(body.pageUrl); } catch (e) { parsed = null; }
    if (!parsed || (parsed.protocol !== 'http:' && parsed.protocol !== 'https:')) throw new HttpError(400, 'invalid_page_url', 'pageUrl must be an http(s) URL');
    pageUrl = body.pageUrl;
  }
  let sourceSha256 = null;
  if (body.sourceSha256 != null && body.sourceSha256 !== '') {
    if (typeof body.sourceSha256 !== 'string' || !SHA256_RE.test(body.sourceSha256)) throw new HttpError(400, 'invalid_source_sha256', 'sourceSha256 must be 64 lowercase hex characters');
    sourceSha256 = body.sourceSha256;
  }
  return { kind, targetId, category, message, pageUrl, sourceSha256 };
}

async function createReport(request, env, now) {
  const { user } = await requireUser(request, env, now);
  if (env.REPORT_LIMITER && typeof env.REPORT_LIMITER.limit === 'function') {
    const { success } = await env.REPORT_LIMITER.limit({ key: `report:${user.id}` });
    if (!success) throw new HttpError(429, 'rate_limited', 'too many reports, slow down');
  }
  const report = validateReport(await readJson(request));
  // Single conditional statement: concurrent requests cannot push a user past the open-report cap.
  const result = await env.DB.prepare(
    'INSERT INTO reports (user_id, kind, target_id, category, message, page_url, source_sha256, status, created_at) '
    + "SELECT ?, ?, ?, ?, ?, ?, ?, 'open', ? WHERE (SELECT COUNT(*) FROM reports WHERE user_id = ? AND status = 'open') < ?",
  ).bind(user.id, report.kind, report.targetId, report.category, report.message, report.pageUrl, report.sourceSha256, now, user.id, maxOpenReportsFor(env)).run();
  if (!(result && result.meta && result.meta.changes)) {
    throw new HttpError(429, 'too_many_open_reports', 'too many open reports; wait until an administrator handles them');
  }
  return { id: result.meta.last_row_id };
}

/** The caller's own reports, newest first (never other users' reports or the resolving admin). */
async function listMine(request, env, now) {
  const { user } = await requireUser(request, env, now);
  const { results } = await env.DB.prepare(
    'SELECT id, kind, target_id, category, message, status, admin_note, created_at, resolved_at FROM reports WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT ?',
  ).bind(user.id, MINE_LIMIT).all();
  return results.map(row => ({
    id: row.id,
    kind: row.kind,
    targetId: row.target_id,
    category: row.category,
    message: row.message,
    status: row.status,
    adminNote: row.admin_note == null ? null : row.admin_note,
    createdAt: row.created_at,
    resolvedAt: row.resolved_at,
  }));
}

export async function routeReports(request, env, ctx, { path, cors }) {
  const now = Date.now();
  if (path === '/reports' && request.method === 'POST') {
    const created = await createReport(request, env, now);
    return json(201, { ok: true, id: created.id }, cors);
  }
  if (path === '/reports/mine' && request.method === 'GET') {
    return json(200, { reports: await listMine(request, env, now) }, cors);
  }
  throw new HttpError(404, 'not_found', `no route for ${request.method} ${path}`);
}

function publicReport(row) {
  return {
    id: row.id,
    kind: row.kind,
    targetId: row.target_id,
    category: row.category,
    message: row.message,
    pageUrl: row.page_url,
    sourceSha256: row.source_sha256,
    status: row.status,
    createdAt: row.created_at,
    resolvedAt: row.resolved_at,
    resolvedBy: row.resolved_by,
    adminNote: row.admin_note == null ? null : row.admin_note,
    reporter: row.user_id == null ? null : { id: row.user_id, username: row.username, displayName: row.display_name },
  };
}

/** Admin report routes; the caller has already passed requireAdmin. Returns null when the path is not a report route. */
export async function routeAdminReports(request, env, { path, url, cors, admin, now }) {
  if (path === '/admin/reports' && request.method === 'GET') {
    const status = (url && url.searchParams.get('status')) || 'open';
    if (status !== 'all' && !REPORT_STATUSES.includes(status)) throw new HttpError(400, 'invalid_status', 'status must be open, resolved, dismissed or all');
    const select = 'SELECT r.id, r.user_id, r.kind, r.target_id, r.category, r.message, r.page_url, r.source_sha256, r.status, r.created_at, r.resolved_at, r.resolved_by, r.admin_note, '
      + 'u.username, u.display_name FROM reports r LEFT JOIN users u ON u.id = r.user_id';
    const statement = status === 'all'
      ? env.DB.prepare(`${select} ORDER BY r.created_at DESC, r.id DESC LIMIT ?`).bind(LIST_LIMIT)
      : env.DB.prepare(`${select} WHERE r.status = ? ORDER BY r.created_at DESC, r.id DESC LIMIT ?`).bind(status, LIST_LIMIT);
    const { results } = await statement.all();
    return json(200, { reports: results.map(publicReport) }, cors);
  }
  const triage = /^\/admin\/reports\/(\d+)\/(resolve|dismiss)$/.exec(path);
  if (triage && request.method === 'POST') {
    const id = Number(triage[1]);
    const status = triage[2] === 'resolve' ? 'resolved' : 'dismissed';
    const note = normalizeNote((await readOptionalBody(request)).note);
    const target = await env.DB.prepare('SELECT kind, target_id FROM reports WHERE id = ?').bind(id).first();
    const result = await env.DB.prepare("UPDATE reports SET status = ?, resolved_at = ?, resolved_by = ?, admin_note = ? WHERE id = ? AND status = 'open'")
      .bind(status, now, admin.user.id, note, id).run();
    if (!(result && result.meta && result.meta.changes)) throw new HttpError(404, 'report_not_found', 'no open report with that id');
    await auditStatement(env.DB, {
      admin, action: triage[2] === 'resolve' ? 'resolve_report' : 'dismiss_report', targetType: 'report', targetId: id,
      targetLabel: target ? `${target.kind}:${target.target_id}` : '', note, now,
    }).run();
    return json(200, { ok: true }, cors);
  }
  return null;
}
