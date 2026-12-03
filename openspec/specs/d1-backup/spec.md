# d1-backup Specification

## Purpose

TBD - created by archiving change 'account-admin-tools'. Update Purpose after archive.

## Requirements

### Requirement: Local D1 backup script

`scripts/backup_d1.py` SHALL export the remote D1 database by running `npx wrangler d1 export rex-progress --remote --output <file>` from the `worker/` directory, writing to a backup directory that defaults to `%USERPROFILE%\rex-backups` (the user's home directory joined with `rex-backups`) and can be changed with `--output-dir`. The file name SHALL be `rex-progress-YYYYMMDD-HHMMSS.sql` in local time. The script SHALL refuse (exit code 2, nothing exported) an output directory that lies inside the repository, SHALL print a numbered progress message for each step (check, export with elapsed seconds, verify, prune) instead of running silently, SHALL treat a missing or empty output file or a non-zero wrangler exit code as failure (exit code 1, the partial file removed), and SHALL keep only the newest `--keep` backups (default 8) by deleting older files that match the backup file-name pattern and no other file. `--dry-run` SHALL print the command and the files it would prune without running wrangler or deleting anything. The script SHALL NOT read or print any secret.

#### Scenario: Weekly run keeps eight backups

- **WHEN** the backup directory already holds nine files named `rex-progress-<date>-<time>.sql` plus an unrelated `notes.txt`, and the script runs with defaults and wrangler succeeds
- **THEN** a new non-empty backup file exists, the directory holds the eight newest backup files, the oldest two backups are deleted, and `notes.txt` is untouched

#### Scenario: Output inside the repository is refused

- **WHEN** the script runs with `--output-dir` pointing at the repository's `tmp/` folder
- **THEN** it exits with code 2 and prints that backups must live outside the repository, and wrangler is not run


<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Backup files never enter git

The repository `.gitignore` SHALL ignore `rex-backups/` and files matching `rex-progress-*.sql`, so that a backup accidentally written inside the working tree is not committed, without ignoring `worker/migrations/*.sql`.

#### Scenario: Stray backup is ignored

- **WHEN** a file `rex-progress-20261204-030000.sql` is created in the repository root
- **THEN** `git check-ignore` reports it as ignored, and `git check-ignore worker/migrations/0007_account_admin_tools.sql` reports nothing


<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Scheduling and CI deployment documentation

`docs/account-sync.md` SHALL explain how to run the backup weekly with Windows Task Scheduler, including a `schtasks /Create` example command, without the change creating any scheduled task; SHALL describe, as text only, how a GitHub Actions scheduled workflow could upload the export as an artifact once Cloudflare secrets are configured; and SHALL state, together with `README.md`, that production deployment currently runs from the maintainer's machine with wrangler while CI only runs tests, listing the GitHub secrets (`CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`) and the optional variable `REX_API_BASE` needed to enable CI deployment, without creating or requesting any token.

#### Scenario: Maintainer reads the backup section

- **WHEN** the maintainer opens the backup section of `docs/account-sync.md`
- **THEN** it shows the manual command, a `schtasks /Create /SC WEEKLY` example, how to restore with `wrangler d1 execute --file`, and a note that no CI backup workflow exists yet

<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->