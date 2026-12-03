#!/usr/bin/env python3
"""Back up the remote D1 database (rex-progress) to a local folder outside the repository.

Runs ``npx wrangler d1 export rex-progress --remote --output <file>`` from ``worker/`` and keeps the newest
N backups. Uses the wrangler login already present on this machine; never reads or prints secrets.

Usage:
    python scripts/backup_d1.py                         # -> %USERPROFILE%\\rex-backups\\rex-progress-YYYYMMDD-HHMMSS.sql
    python scripts/backup_d1.py --output-dir D:\\backups --keep 12
    python scripts/backup_d1.py --dry-run               # print the command and what would be pruned

Exit codes: 0 success, 1 export failed, 2 invalid arguments (e.g. output directory inside the repository).
(change: account-admin-tools)
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
WORKER_DIR = REPO_ROOT / "worker"
DEFAULT_DATABASE = "rex-progress"
DEFAULT_KEEP = 8
HEARTBEAT_SECONDS = 5
TOTAL_STEPS = 4


def default_output_dir() -> Path:
    """%USERPROFILE%\\rex-backups on Windows, ~/rex-backups elsewhere."""
    return Path.home() / "rex-backups"


def backup_pattern(database: str) -> re.Pattern[str]:
    return re.compile(rf"^{re.escape(database)}-\d{{8}}-\d{{6}}\.sql$")


def backup_filename(now: dt.datetime, database: str = DEFAULT_DATABASE) -> str:
    return f"{database}-{now.strftime('%Y%m%d-%H%M%S')}.sql"


def is_inside(path: Path, root: Path) -> bool:
    """True when ``path`` is ``root`` or lies below it (after resolving symlinks / relative parts)."""
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def select_prunable(names: list[str], keep: int, database: str = DEFAULT_DATABASE) -> list[str]:
    """Backup file names to delete so that only the newest ``keep`` remain; unrelated names are never returned.

    The timestamp in the name sorts lexicographically, so the newest files are the largest names.
    """
    pattern = backup_pattern(database)
    backups = sorted((name for name in names if pattern.match(name)), reverse=True)
    return sorted(backups[max(keep, 0):])


def npx_executable() -> str:
    return shutil.which("npx") or shutil.which("npx.cmd") or "npx"


def build_command(output_file: Path, database: str = DEFAULT_DATABASE, npx: str | None = None) -> list[str]:
    return [npx or npx_executable(), "wrangler", "d1", "export", database, "--remote", "--output", str(output_file)]


def step(index: int, text: str) -> None:
    print(f"[{index}/{TOTAL_STEPS}] {text}", flush=True)


def run_export(command: list[str], cwd: Path) -> int:
    """Run wrangler, echoing its output and printing elapsed seconds every few seconds so it never runs silently."""
    started = time.monotonic()
    process = subprocess.Popen(command, cwd=str(cwd), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               text=True, encoding="utf-8", errors="replace")
    done = threading.Event()

    def heartbeat() -> None:
        while not done.wait(HEARTBEAT_SECONDS):
            print(f"      … 匯出中，已經過 {int(time.monotonic() - started)} 秒", flush=True)

    ticker = threading.Thread(target=heartbeat, daemon=True)
    ticker.start()
    try:
        assert process.stdout is not None
        for line in process.stdout:
            line = line.rstrip()
            if line:
                print(f"      wrangler | {line}", flush=True)
        return process.wait()
    finally:
        done.set()
        ticker.join(timeout=1)
        print(f"      匯出程序結束（{time.monotonic() - started:.1f} 秒）", flush=True)


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Back up the remote D1 database to a local folder outside the repository.")
    parser.add_argument("--output-dir", type=Path, default=None, help="backup folder (default: %%USERPROFILE%%\\rex-backups)")
    parser.add_argument("--keep", type=int, default=DEFAULT_KEEP, help=f"number of newest backups to keep (default {DEFAULT_KEEP})")
    parser.add_argument("--database", default=DEFAULT_DATABASE, help=f"D1 database name (default {DEFAULT_DATABASE})")
    parser.add_argument("--dry-run", action="store_true", help="print the command and the files that would be pruned, change nothing")
    return parser.parse_args(argv)


def use_utf8_when_redirected() -> None:
    """Scheduled runs redirect output to a log file; write UTF-8 there instead of the ANSI code page."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure") and not stream.isatty():
            stream.reconfigure(encoding="utf-8", errors="replace")


def main(argv: list[str] | None = None, runner=run_export, clock=dt.datetime.now) -> int:
    use_utf8_when_redirected()
    args = parse_args(argv)
    output_dir: Path = (args.output_dir or default_output_dir()).expanduser()
    if args.keep < 1:
        print("錯誤：--keep 至少為 1", file=sys.stderr)
        return 2
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", args.database):
        print("錯誤：--database 名稱格式不正確", file=sys.stderr)
        return 2

    step(1, f"檢查備份資料夾：{output_dir}")
    if is_inside(output_dir, REPO_ROOT):
        print("錯誤：備份必須放在 repo 之外（備份含所有帳號的密碼雜湊與作答紀錄，絕不可進 git）。", file=sys.stderr)
        return 2
    target = output_dir / backup_filename(clock(), args.database)
    command = build_command(target, args.database)
    existing = sorted(p.name for p in output_dir.glob("*.sql")) if output_dir.is_dir() else []
    if args.dry_run:
        print(f"      指令：{' '.join(command)}（工作目錄 {WORKER_DIR}）")
        would_prune = select_prunable(existing + [target.name], args.keep, args.database)
        print(f"      dry-run：不執行 wrangler；保留 {args.keep} 份時會刪除 {len(would_prune)} 個舊備份" + (f"：{', '.join(would_prune)}" if would_prune else ""))
        return 0
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"      現有備份 {len([n for n in existing if backup_pattern(args.database).match(n)])} 份")

    step(2, f"匯出遠端 D1 {args.database} → {target.name}（需要本機已 wrangler login）")
    try:
        code = runner(command, WORKER_DIR)
    except FileNotFoundError:
        print("錯誤：找不到 npx，請先安裝 Node.js 並在 worker/ 執行 npm install。", file=sys.stderr)
        code = 127
    step(3, "驗證備份檔")
    size = target.stat().st_size if target.exists() else 0
    if code != 0 or size == 0:
        if target.exists():
            target.unlink()
        print(f"失敗：wrangler 結束碼 {code}，備份檔大小 {size} bytes；已移除不完整的檔案，未清理舊備份。", file=sys.stderr)
        return 1
    print(f"      OK：{target}（{size / 1024:.1f} KiB）")

    step(4, f"清理舊備份（保留最新 {args.keep} 份）")
    names = sorted(p.name for p in output_dir.iterdir() if p.is_file())
    pruned = select_prunable(names, args.keep, args.database)
    for name in pruned:
        (output_dir / name).unlink()
        print(f"      已刪除 {name}")
    if not pruned:
        print("      無需清理")
    print(f"完成：{target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
