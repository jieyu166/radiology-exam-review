#!/usr/bin/env bash
# End-to-end smoke test against a running `wrangler dev` (local D1).
# Usage: BASE=http://127.0.0.1:8787 BOOT=<BOOTSTRAP_INVITE_CODE from .dev.vars> bash test/smoke.sh
# Flow: pending self-registration (201, login 403) -> bootstrap register -> login -> upload 3 attempts -> resend (ignored=3) -> snapshot -> error report (401/201/400, admin list+resolve)
#       -> my reports / audit -> (admin) approve applicant, reset password, forced change, logout-all, reject/unreject/delete -> logout -> 401
set -u
BASE="${BASE:-http://127.0.0.1:8787}"
BOOT="${BOOT:-$(grep '^BOOTSTRAP_INVITE_CODE' "$(dirname "$0")/../.dev.vars" 2>/dev/null | cut -d= -f2 | tr -d '" ')}"
ORIGIN="${ORIGIN:-http://localhost:8777}"
USER_NAME="${SMOKE_USER:-smoke.$(date +%s)}"
PASS="smoke-password-123"
fail=0
BODY="$(printf '%s' "${TEMP:-/tmp}" | sed 's#\\#/#g')/rex-smoke-body.json"

check() { # label expected actual
  if [ "$2" = "$3" ]; then echo "PASS $1 ($3)"; else echo "FAIL $1 expected=$2 actual=$3"; fail=1; fi
}
req() { # method path [token] [body]
  local method="$1" path="$2" token="${3:-}" body="${4:-}"
  local args=(-s -o "$BODY" -w '%{http_code}' -X "$method" -H "Origin: $ORIGIN")
  [ -n "$token" ] && args+=(-H "Authorization: Bearer $token")
  [ -n "$body" ] && args+=(-H 'Content-Type: application/json' --data "$body")
  curl "${args[@]}" "$BASE$path"
}
jsonval() { python -c "import json,sys;d=json.load(open(sys.argv[2],encoding='utf-8'));print(eval('d'+sys.argv[1]))" "$1" "$BODY" 2>/dev/null; }
jsonexpr() { python -c "import json,sys;d=json.load(open(sys.argv[2],encoding='utf-8'));print(eval(sys.argv[1]))" "$1" "$BODY" 2>/dev/null; }

code=$(req GET /health); check "health" 200 "$code"
code=$(curl -s -o /dev/null -w '%{http_code}' -X OPTIONS -H "Origin: $ORIGIN" -H 'Access-Control-Request-Method: POST' "$BASE/auth/login"); check "preflight" 204 "$code"

PENDING_USER="pending.$(date +%s)"
code=$(req POST /auth/register "" "{\"username\":\"$PENDING_USER\",\"password\":\"$PASS\"}"); check "self-register pending" 201 "$code"; check "pending status" pending "$(jsonval "['status']")"
code=$(req POST /auth/login "" "{\"username\":\"$PENDING_USER\",\"password\":\"$PASS\"}"); check "pending login refused" 403 "$code"; check "pending error code" pending_approval "$(jsonval "['error']")"

if [ -z "$BOOT" ]; then echo "SKIP bootstrap: no BOOT code (set BOOT=... or .dev.vars)"; exit 1; fi
code=$(req POST /auth/register "" "{\"username\":\"$USER_NAME\",\"password\":\"$PASS\",\"bootstrapCode\":\"$BOOT\"}")
if [ "$code" = "201" ] && [ "$(jsonval "['status']")" = "active" ]; then echo "PASS bootstrap register (201 active)"; TOKEN=$(jsonval "['token']");
else
  echo "INFO an active account already exists (register=$code, now pending); logging in with SMOKE_USER/SMOKE_PASS instead"
  USER_NAME="${SMOKE_USER:-$USER_NAME}"; PASS="${SMOKE_PASS:-$PASS}"
  code=$(req POST /auth/login "" "{\"username\":\"$USER_NAME\",\"password\":\"$PASS\"}"); check "login" 200 "$code"; TOKEN=$(jsonval "['token']")
fi
code=$(req POST /auth/login "" "{\"username\":\"$USER_NAME\",\"password\":\"$PASS\"}"); check "login" 200 "$code"
TOKEN=$(jsonval "['token']")
code=$(req POST /auth/login "" "{\"username\":\"$USER_NAME\",\"password\":\"wrong-password\"}"); check "wrong password" 401 "$code"
code=$(req GET /auth/me "$TOKEN"); check "me" 200 "$code"

ITEMS='{"items":[{"clientId":"smoke-1","questionId":"2020-100","chosen":"A","isCorrect":false,"source":"card","elapsedMs":2500,"confidence":3,"sourceSha256":"sha","clientTs":1700000000001},{"clientId":"smoke-2","questionId":"2019-521","chosen":"B","isCorrect":true,"source":"card","elapsedMs":9000,"confidence":null,"sourceSha256":"sha","clientTs":1700000000002},{"clientId":"smoke-3","questionId":"2021-334","chosen":"D","isCorrect":true,"source":"exam","elapsedMs":null,"confidence":null,"sourceSha256":null,"clientTs":1700000000003}]}'
code=$(req POST /sync/attempts "$TOKEN" "$ITEMS"); check "upload attempts" 200 "$code"; check "accepted" 3 "$(jsonval "['accepted']")"
code=$(req POST /sync/attempts "$TOKEN" "$ITEMS"); check "resend attempts" 200 "$code"; check "ignored" 3 "$(jsonval "['ignored']")"
code=$(req POST /sync/attempts "$TOKEN" '{"items":[{"clientId":"bad","questionId":"x","chosen":"F","isCorrect":false,"source":"card","clientTs":1}]}'); check "invalid item" 400 "$code"
code=$(req POST /sync/bookmarks "$TOKEN" '{"items":[{"questionId":"2020-100","starred":true,"updatedAt":1700000000005}]}'); check "bookmark" 200 "$code"
code=$(req GET "/sync/snapshot" "$TOKEN"); check "snapshot" 200 "$code"; check "snapshot attempts" 3 "$(jsonval "['attempts'].__len__()")"

# Error reports: anonymous 401, member/admin 201, invalid category 400; admin can list + resolve, member gets 403.
REPORT='{"kind":"question","targetId":"2020-100","category":"explanation","message":"smoke report","pageUrl":"http://localhost:8777/#/card?qid=2020-100"}'
code=$(req POST /reports "" "$REPORT"); check "report anonymous" 401 "$code"
code=$(req POST /reports "$TOKEN" "$REPORT"); check "report create" 201 "$code"; REPORT_ID=$(jsonval "['id']")
code=$(req POST /reports "$TOKEN" '{"kind":"question","targetId":"2020-100","category":"typo","message":"x"}'); check "report invalid category" 400 "$code"
req GET /auth/me "$TOKEN" >/dev/null; ROLE=$(jsonval "['user']['role']")
if [ "$ROLE" = "admin" ]; then
  code=$(req GET "/admin/reports?status=open" "$TOKEN"); check "admin list reports" 200 "$code"
  code=$(req POST "/admin/reports/$REPORT_ID/resolve" "$TOKEN" '{"note":"smoke note"}'); check "admin resolve report" 200 "$code"
  code=$(req POST "/admin/reports/$REPORT_ID/resolve" "$TOKEN" '{}'); check "admin resolve twice" 404 "$code"
else
  code=$(req GET /admin/reports "$TOKEN"); check "member list reports" 403 "$code"
fi

# account-admin-tools: my reports, audit, reset password -> forced change, unreject/delete, logout-all.
code=$(req GET /reports/mine); check "my reports anonymous" 401 "$code"
code=$(req GET /reports/mine "$TOKEN"); check "my reports" 200 "$code"; check "my reports has the report" True "$(jsonexpr "any(r['id'] == $REPORT_ID for r in d['reports'])")"
if [ "$ROLE" = "admin" ]; then
  code=$(req GET "/reports/mine" "$TOKEN"); check "reporter sees admin note" "smoke note" "$(jsonexpr "[r['adminNote'] for r in d['reports'] if r['id'] == $REPORT_ID][0]")"; check "resolved report visible to reporter" resolved "$(jsonexpr "[r['status'] for r in d['reports'] if r['id'] == $REPORT_ID][0]")"
  code=$(req GET /admin/audit "$TOKEN"); check "admin audit" 200 "$code"; check "audit has resolve_report" True "$(jsonexpr "any(e['action'] == 'resolve_report' for e in d['entries'])")"
  # Approve the pending applicant from the start of this script, reset its password and walk the forced-change flow.
  req GET /admin/registrations "$TOKEN" >/dev/null; PENDING_ID=$(jsonexpr "[r['id'] for r in d['registrations'] if r['username'] == '$PENDING_USER'][0]")
  code=$(req POST "/admin/users/$PENDING_ID/approve" "$TOKEN" '{}'); check "approve applicant" 200 "$code"
  code=$(req POST /auth/login "" "{\"username\":\"$PENDING_USER\",\"password\":\"$PASS\"}"); check "applicant login" 200 "$code"; APPLICANT_TOKEN=$(jsonval "['token']")
  code=$(req POST "/admin/users/$PENDING_ID/reset-password" "$TOKEN" '{}'); check "reset password" 200 "$code"; TEMP_PASS=$(jsonval "['temporaryPassword']")
  check "temporary password format" True "$(jsonexpr "__import__('re').fullmatch(r'[A-HJ-NP-Z2-9]{4}(-[A-HJ-NP-Z2-9]{4}){3}', d['temporaryPassword']) is not None")"
  code=$(req GET /auth/me "$APPLICANT_TOKEN"); check "old session revoked by reset" 401 "$code"
  code=$(req POST /auth/login "" "{\"username\":\"$PENDING_USER\",\"password\":\"$PASS\"}"); check "old password refused" 401 "$code"
  code=$(req POST /auth/login "" "{\"username\":\"$PENDING_USER\",\"password\":\"$TEMP_PASS\"}"); check "temporary password login" 200 "$code"; check "mustChangePassword" True "$(jsonval "['user']['mustChangePassword']")"
  APPLICANT_TOKEN=$(jsonval "['token']")
  code=$(req GET /sync/snapshot "$APPLICANT_TOKEN"); check "snapshot blocked until change" 403 "$code"; check "blocked code" password_change_required "$(jsonval "['error']")"
  code=$(req POST /auth/change-password "$APPLICANT_TOKEN" "{\"currentPassword\":\"wrong-password\",\"newPassword\":\"$PASS-2\"}"); check "change with wrong current" 400 "$code"
  code=$(req POST /auth/change-password "$APPLICANT_TOKEN" "{\"currentPassword\":\"$TEMP_PASS\",\"newPassword\":\"$PASS-2\"}"); check "change password" 200 "$code"
  code=$(req GET /sync/snapshot "$APPLICANT_TOKEN"); check "snapshot after change" 200 "$code"
  code=$(req POST /auth/logout-all "$APPLICANT_TOKEN" '{}'); check "logout-all" 200 "$code"; check "revoked" 1 "$(jsonval "['revoked']")"
  code=$(req GET /auth/me "$APPLICANT_TOKEN"); check "after logout-all" 401 "$code"
  code=$(req POST "/admin/users/$PENDING_ID/disable" "$TOKEN" '{"note":"smoke cleanup"}'); check "disable applicant" 200 "$code"
  # Reject -> unreject -> delete -> the username can be registered again -> delete again.
  DEL_USER="del.$(date +%s)"
  req POST /auth/register "" "{\"username\":\"$DEL_USER\",\"password\":\"$PASS\"}" >/dev/null
  req GET /admin/registrations "$TOKEN" >/dev/null; DEL_ID=$(jsonexpr "[r['id'] for r in d['registrations'] if r['username'] == '$DEL_USER'][0]")
  code=$(req POST "/admin/users/$DEL_ID/reject" "$TOKEN" '{}'); check "reject" 200 "$code"
  code=$(req POST "/admin/users/$DEL_ID/unreject" "$TOKEN" '{}'); check "unreject" 200 "$code"
  code=$(req DELETE "/admin/users/$DEL_ID" "$TOKEN"); check "delete registration" 200 "$code"
  code=$(req POST /auth/register "" "{\"username\":\"$DEL_USER\",\"password\":\"$PASS\"}")
  if [ "$code" = "429" ]; then echo "INFO REGISTER_LIMITER (3 per 60 s per IP) reached; waiting 61 s"; sleep 61; code=$(req POST /auth/register "" "{\"username\":\"$DEL_USER\",\"password\":\"$PASS\"}"); fi
  check "username freed" 201 "$code"
  req GET /admin/registrations "$TOKEN" >/dev/null; DEL_ID=$(jsonexpr "[r['id'] for r in d['registrations'] if r['username'] == '$DEL_USER'][0]")
  code=$(req DELETE "/admin/users/$DEL_ID" "$TOKEN"); check "delete re-registration" 200 "$code"
  code=$(req DELETE "/admin/users/$PENDING_ID" "$TOKEN"); check "active account not deletable" 409 "$code"
else
  code=$(req GET /admin/audit "$TOKEN"); check "member audit" 403 "$code"
fi

code=$(req POST /auth/logout "$TOKEN"); check "logout" 200 "$code"
code=$(req GET /auth/me "$TOKEN"); check "after logout" 401 "$code"
code=$(req GET /sync/snapshot "$TOKEN"); check "snapshot after logout" 401 "$code"

if [ "$fail" = "0" ]; then echo "SMOKE PASS"; else echo "SMOKE FAIL"; exit 1; fi
