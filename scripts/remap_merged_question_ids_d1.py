#!/usr/bin/env python3
"""把 D1（rex-progress）裡「已合併重複題」的舊題號轉成保留題號。

題卡 frontmatter 的 ``repeatedAs`` 記錄被併入的舊題號；本腳本由此建立「舊題號 → 保留題號」對照，
查出遠端 D1 受影響的列，產生 SQL 後（加 --apply 時）以 ``wrangler d1 execute --remote --file`` 執行。

- attempts / fsrs_review_logs / reports(kind='question')：直接改題號。
- bookmarks / fsrs_cards（主鍵 user_id+question_id）：同一使用者新舊題號並存時，updated_at 較新者勝
  （同時間以保留題號那筆為準），其餘刪除。
- exam_results：wrong_ids 與 source_sha256_by_question 的題號一併換掉。

前端（js/data-loader.js 的題號別名）會在讀取進度時自動換算，本腳本只是讓伺服器資料也乾淨；
可重複執行（冪等），沒有需要改的列時不寫入任何東西。只印統計數字，不印任何使用者資料。

Usage:
    python scripts/remap_merged_question_ids_d1.py            # 試跑：查詢並印統計、寫出 tmp/d1-remap.sql
    python scripts/remap_merged_question_ids_d1.py --apply    # 先確認今天已有備份（scripts/backup_d1.py），再寫入

Exit codes: 0 成功、1 wrangler 失敗、2 沒有今天的備份或對照表有問題。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from vault_site.compiler import parse_frontmatter  # noqa: E402  (只用標準函式庫，CI 沒有 PyYAML)
WORKER_DIR = REPO_ROOT / "worker"
DEFAULT_DATABASE = "rex-progress"
NPX = "npx.cmd" if sys.platform == "win32" else "npx"


# ── 純邏輯（可單元測試） ──────────────────────────────────────────────

def build_aliases(cards: dict[str, list[str]]) -> dict[str, str]:
    """``{保留題號: [repeatedAs…]}`` → 攤平後的 ``{舊題號: 最終保留題號}``；舊題號同時是保留題號時拋錯。"""
    alias: dict[str, str] = {}
    for keep, olds in cards.items():
        for old in olds or []:
            old = str(old)
            if old and old != keep:
                alias[old] = keep
    for old in list(alias):
        seen = {old}
        while alias[old] in alias and alias[old] not in seen:
            seen.add(alias[old])
            alias[old] = alias[alias[old]]
        if alias[old] == old:
            del alias[old]
    return alias


def read_vault_aliases(vault: Path) -> dict[str, str]:
    cards: dict[str, list[str]] = {}
    for path in sorted((vault / "questions").rglob("*.md")):
        fm, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        rep = fm.get("repeatedAs") or []
        if rep:
            cards[path.stem] = [str(v) for v in (rep if isinstance(rep, list) else [rep])]
    return build_aliases(cards)


def sql_str(value) -> str:
    return "'" + str(value).replace("'", "''") + "'"


def sql_in(ids) -> str:
    return "(" + ",".join(sql_str(i) for i in ids) + ")"


def case_expr(column: str, alias: dict[str, str]) -> str:
    whens = " ".join(f"WHEN {sql_str(o)} THEN {sql_str(n)}" for o, n in sorted(alias.items()))
    return f"CASE {column} {whens} END"


def resolve_pk_rows(table: str, rows: list[dict], alias: dict[str, str]) -> tuple[list[str], int, int]:
    """bookmarks / fsrs_cards：每個（使用者, 保留題號）只留 updated_at 最新一筆，回傳 (SQL, 搬移數, 刪除數)。"""
    groups: dict[tuple[int, str], list[dict]] = {}
    for row in rows:
        groups.setdefault((int(row["user_id"]), alias.get(row["question_id"], row["question_id"])), []).append(row)
    stmts, moved, dropped = [], 0, 0
    for (uid, keep), items in sorted(groups.items()):
        if not any(r["question_id"] in alias for r in items):
            continue
        winner = max(items, key=lambda r: (r["updated_at"] or 0, r["question_id"] == keep))
        for r in items:
            if r is not winner:
                stmts.append(f"DELETE FROM {table} WHERE user_id = {uid} AND question_id = {sql_str(r['question_id'])};")
                dropped += 1
        if winner["question_id"] != keep:
            stmts.append(f"UPDATE {table} SET question_id = {sql_str(keep)} WHERE user_id = {uid} AND question_id = {sql_str(winner['question_id'])};")
            moved += 1
    return stmts, moved, dropped


def remap_exam(row: dict, alias: dict[str, str]) -> str | None:
    """exam_results 一列 → UPDATE 語句；不需要改時回傳 None。"""
    wrong = json.loads(row.get("wrong_ids") or "[]")
    sha = json.loads(row.get("source_sha256_by_question") or "{}")
    new_wrong = list(dict.fromkeys(alias.get(str(i), str(i)) for i in wrong)) if isinstance(wrong, list) else wrong
    new_sha = sha
    if isinstance(sha, dict):
        new_sha = {}
        for key, value in sha.items():
            k = alias.get(key, key)
            new_sha[k] = new_sha.get(k) or value
    if new_wrong == wrong and new_sha == sha:
        return None
    dump = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    return (f"UPDATE exam_results SET wrong_ids = {sql_str(dump(new_wrong))}, "
            f"source_sha256_by_question = {sql_str(dump(new_sha))} WHERE id = {int(row['id'])};")


def plan(alias: dict[str, str], counts: dict, bookmarks: list[dict], cards: list[dict], exams: list[dict]) -> tuple[list[str], dict]:
    olds = sql_in(sorted(alias))
    stmts: list[str] = []
    if counts.get("attempts"):
        stmts.append(f"UPDATE attempts SET question_id = {case_expr('question_id', alias)} WHERE question_id IN {olds};")
    if counts.get("review_logs"):
        stmts.append(f"UPDATE fsrs_review_logs SET question_id = {case_expr('question_id', alias)} WHERE question_id IN {olds};")
    if counts.get("reports"):
        stmts.append(f"UPDATE reports SET target_id = {case_expr('target_id', alias)} WHERE kind = 'question' AND target_id IN {olds};")
    bm_sql, bm_moved, bm_dropped = resolve_pk_rows("bookmarks", bookmarks, alias)
    cd_sql, cd_moved, cd_dropped = resolve_pk_rows("fsrs_cards", cards, alias)
    stmts += bm_sql + cd_sql
    exam_sql = [s for s in (remap_exam(e, alias) for e in exams) if s]
    stmts += exam_sql
    summary = dict(aliases=len(alias), attempts=counts.get("attempts", 0), review_logs=counts.get("review_logs", 0),
                   reports=counts.get("reports", 0), bookmarks_moved=bm_moved, bookmarks_dropped=bm_dropped,
                   cards_moved=cd_moved, cards_dropped=cd_dropped, exams=len(exam_sql), statements=len(stmts))
    return stmts, summary


def has_backup_today(backup_dir: Path, database: str, today: dt.date) -> bool:
    return any(backup_dir.glob(f"{database}-{today.strftime('%Y%m%d')}-*.sql"))


# ── wrangler I/O ─────────────────────────────────────────────────────

def d1_query(database: str, sql: str) -> list[dict]:
    out = subprocess.run([NPX, "wrangler", "d1", "execute", database, "--remote", "--json", "--command", sql],
                         cwd=WORKER_DIR, capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        raise RuntimeError(out.stderr[-800:])
    return json.loads(out.stdout[out.stdout.index("["):])[0]["results"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--apply", action="store_true", help="執行 SQL（預設只試跑）")
    parser.add_argument("--database", default=DEFAULT_DATABASE)
    parser.add_argument("--vault", type=Path, default=REPO_ROOT / "vault")
    parser.add_argument("--backup-dir", type=Path, default=Path.home() / "rex-backups")
    parser.add_argument("--sql-out", type=Path, default=REPO_ROOT / "tmp" / "d1-remap.sql")
    args = parser.parse_args(argv)

    print("[1/4] 讀取題卡 repeatedAs …", flush=True)
    try:
        alias = read_vault_aliases(args.vault)
    except Exception as exc:  # noqa: BLE001 - report and stop
        print(f"      對照表錯誤：{exc}", file=sys.stderr)
        return 2
    if not alias:
        print("      沒有任何 repeatedAs，無事可做")
        return 0
    if set(alias) & set(alias.values()):
        print("      對照表錯誤：有舊題號同時是保留題號", file=sys.stderr)
        return 2
    print(f"      舊題號 {len(alias)} 個 → 保留題號 {len(set(alias.values()))} 個")

    print("[2/4] 查詢遠端 D1 受影響的列 …", flush=True)
    every, olds = sql_in(sorted(set(alias) | set(alias.values()))), sql_in(sorted(alias))
    try:
        counts = d1_query(args.database,
                          f"SELECT (SELECT COUNT(*) FROM attempts WHERE question_id IN {olds}) AS attempts, "
                          f"(SELECT COUNT(*) FROM fsrs_review_logs WHERE question_id IN {olds}) AS review_logs, "
                          f"(SELECT COUNT(*) FROM reports WHERE kind='question' AND target_id IN {olds}) AS reports")[0]
        bookmarks = d1_query(args.database, f"SELECT user_id, question_id, updated_at FROM bookmarks WHERE question_id IN {every}")
        cards = d1_query(args.database, f"SELECT user_id, question_id, updated_at FROM fsrs_cards WHERE question_id IN {every}")
        exams = d1_query(args.database, "SELECT id, wrong_ids, source_sha256_by_question FROM exam_results")
    except RuntimeError as exc:
        print(f"      wrangler 失敗：{exc}", file=sys.stderr)
        return 1

    print("[3/4] 產生 SQL …", flush=True)
    stmts, summary = plan(alias, counts, bookmarks, cards, exams)
    args.sql_out.parent.mkdir(parents=True, exist_ok=True)
    args.sql_out.write_text("\n".join(stmts) + ("\n" if stmts else ""), encoding="utf-8", newline="\n")
    print("      " + json.dumps(summary, ensure_ascii=False))
    print(f"      SQL：{args.sql_out}")

    if not args.apply:
        print("[4/4] 試跑結束（加 --apply 才會寫入）")
        return 0
    if not stmts:
        print("[4/4] 沒有需要轉換的列，未寫入")
        return 0
    if not has_backup_today(args.backup_dir, args.database, dt.date.today()):
        print(f"[4/4] 找不到今天的備份（{args.backup_dir}），請先跑 python scripts/backup_d1.py", file=sys.stderr)
        return 2
    print("[4/4] 寫入遠端 D1 …", flush=True)
    out = subprocess.run([NPX, "wrangler", "d1", "execute", args.database, "--remote", "--yes", "--file", str(args.sql_out)],
                         cwd=WORKER_DIR, capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        print(f"      wrangler 失敗：{(out.stdout + out.stderr)[-800:]}", file=sys.stderr)
        return 1
    print("      完成；可再跑一次試跑確認殘留為 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
