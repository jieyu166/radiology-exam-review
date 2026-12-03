#!/usr/bin/env python3
"""Tests for scripts/backup_d1.py (change: account-admin-tools). Never runs wrangler: the export is faked."""
from __future__ import annotations

import contextlib
import datetime as dt
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backup_d1  # noqa: E402

NOW = dt.datetime(2026, 12, 4, 3, 0, 0)


def quiet(fn, *args, **kwargs):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = fn(*args, **kwargs)
    return code, out.getvalue(), err.getvalue()


class PureFunctions(unittest.TestCase):
    def test_filename_has_local_timestamp(self):
        self.assertEqual(backup_d1.backup_filename(NOW), "rex-progress-20261204-030000.sql")

    def test_default_output_dir_is_outside_repo(self):
        self.assertEqual(backup_d1.default_output_dir(), Path.home() / "rex-backups")
        self.assertFalse(backup_d1.is_inside(backup_d1.default_output_dir(), backup_d1.REPO_ROOT))

    def test_is_inside(self):
        root = backup_d1.REPO_ROOT
        self.assertTrue(backup_d1.is_inside(root / "tmp", root))
        self.assertTrue(backup_d1.is_inside(root, root))
        self.assertTrue(backup_d1.is_inside(root / "worker" / ".." / "tmp", root))
        self.assertFalse(backup_d1.is_inside(root.parent / "elsewhere", root))

    def test_select_prunable_keeps_newest_and_ignores_other_files(self):
        names = [f"rex-progress-2026120{d}-030000.sql" for d in range(1, 10)] + ["notes.txt", "rex-progress-latest.sql", "other-20261201-030000.sql"]
        pruned = backup_d1.select_prunable(names, 8)
        self.assertEqual(pruned, ["rex-progress-20261201-030000.sql"])
        self.assertEqual(backup_d1.select_prunable(names, 7), ["rex-progress-20261201-030000.sql", "rex-progress-20261202-030000.sql"])
        self.assertEqual(backup_d1.select_prunable(names[:3], 8), [])

    def test_command(self):
        cmd = backup_d1.build_command(Path("C:/b/x.sql"), npx="npx")
        self.assertEqual(cmd, ["npx", "wrangler", "d1", "export", "rex-progress", "--remote", "--output", str(Path("C:/b/x.sql"))])


class MainFlow(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / "rex-backups"
        self.calls = []

    def tearDown(self):
        self.tmp.cleanup()

    def fake_runner(self, content="-- dump\nCREATE TABLE users(id INTEGER);\n", code=0):
        def runner(command, cwd):
            self.calls.append((command, cwd))
            Path(command[command.index("--output") + 1]).write_text(content, encoding="utf-8")
            return code
        return runner

    def test_success_keeps_eight_and_leaves_unrelated_files(self):
        self.dir.mkdir(parents=True)
        for day in range(1, 10):
            (self.dir / f"rex-progress-202611{day:02d}-030000.sql").write_text("old", encoding="utf-8")
        (self.dir / "notes.txt").write_text("keep me", encoding="utf-8")
        code, out, _ = quiet(backup_d1.main, ["--output-dir", str(self.dir)], runner=self.fake_runner(), clock=lambda: NOW)
        self.assertEqual(code, 0)
        self.assertEqual(len(self.calls), 1)
        command, cwd = self.calls[0]
        self.assertEqual(command[1:6], ["wrangler", "d1", "export", "rex-progress", "--remote"])
        self.assertEqual(cwd, backup_d1.WORKER_DIR)
        backups = sorted(p.name for p in self.dir.glob("rex-progress-*.sql"))
        self.assertEqual(len(backups), 8)
        self.assertIn("rex-progress-20261204-030000.sql", backups)
        self.assertNotIn("rex-progress-20261101-030000.sql", backups)
        self.assertNotIn("rex-progress-20261102-030000.sql", backups)
        self.assertTrue((self.dir / "notes.txt").exists())
        for marker in ("[1/4]", "[2/4]", "[3/4]", "[4/4]", "已刪除 rex-progress-20261101-030000.sql", "完成"):
            self.assertIn(marker, out)

    def test_failed_export_removes_partial_file_and_prunes_nothing(self):
        self.dir.mkdir(parents=True)
        for day in range(1, 10):
            (self.dir / f"rex-progress-202611{day:02d}-030000.sql").write_text("old", encoding="utf-8")
        code, _, err = quiet(backup_d1.main, ["--output-dir", str(self.dir)], runner=self.fake_runner(code=1), clock=lambda: NOW)
        self.assertEqual(code, 1)
        self.assertFalse((self.dir / "rex-progress-20261204-030000.sql").exists())
        self.assertEqual(len(list(self.dir.glob("rex-progress-*.sql"))), 9, "old backups untouched on failure")
        self.assertIn("失敗", err)

    def test_empty_export_is_a_failure(self):
        code, _, _ = quiet(backup_d1.main, ["--output-dir", str(self.dir)], runner=self.fake_runner(content=""), clock=lambda: NOW)
        self.assertEqual(code, 1)
        self.assertFalse((self.dir / "rex-progress-20261204-030000.sql").exists())

    def test_output_inside_repo_is_refused(self):
        code, _, err = quiet(backup_d1.main, ["--output-dir", str(backup_d1.REPO_ROOT / "tmp")], runner=self.fake_runner(), clock=lambda: NOW)
        self.assertEqual(code, 2)
        self.assertEqual(self.calls, [], "wrangler not run")
        self.assertIn("repo 之外", err)

    def test_dry_run_changes_nothing(self):
        self.dir.mkdir(parents=True)
        for day in range(1, 10):
            (self.dir / f"rex-progress-202611{day:02d}-030000.sql").write_text("old", encoding="utf-8")
        code, out, _ = quiet(backup_d1.main, ["--output-dir", str(self.dir), "--dry-run"], runner=self.fake_runner(), clock=lambda: NOW)
        self.assertEqual(code, 0)
        self.assertEqual(self.calls, [])
        self.assertEqual(len(list(self.dir.glob("*.sql"))), 9)
        self.assertIn("rex-progress-20261101-030000.sql", out)
        self.assertIn("wrangler d1 export rex-progress --remote --output", out)

    def test_invalid_arguments(self):
        self.assertEqual(quiet(backup_d1.main, ["--output-dir", str(self.dir), "--keep", "0"], runner=self.fake_runner())[0], 2)
        self.assertEqual(quiet(backup_d1.main, ["--output-dir", str(self.dir), "--database", "x; rm"], runner=self.fake_runner())[0], 2)
        self.assertEqual(self.calls, [])


class GitIgnore(unittest.TestCase):
    def check_ignore(self, rel):
        return subprocess.run(["git", "check-ignore", "-q", "--no-index", rel], cwd=backup_d1.REPO_ROOT).returncode == 0

    def test_backups_are_ignored_but_migrations_are_not(self):
        self.assertTrue(self.check_ignore("rex-progress-20261204-030000.sql"))
        self.assertTrue(self.check_ignore("rex-backups/rex-progress-20261204-030000.sql"))
        self.assertFalse(self.check_ignore("worker/migrations/0007_account_admin_tools.sql"))


if __name__ == "__main__":
    unittest.main()
