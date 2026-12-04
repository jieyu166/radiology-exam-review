#!/usr/bin/env python3
"""Unit tests for scripts/remap_merged_question_ids_d1.py (pure logic only; never calls wrangler)."""
import datetime as dt
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import remap_merged_question_ids_d1 as m  # noqa: E402


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


# build_aliases: chains flatten, self references drop
alias = m.build_aliases({'2018-084': ['2018-425', '2018-084'], '2018-425': ['2019-146'], '2019-005': ['2019-388']})
check(alias == {'2018-425': '2018-084', '2019-146': '2018-084', '2019-388': '2019-005'}, f'build_aliases: {alias}')

# read_vault_aliases reads repeatedAs from frontmatter
with tempfile.TemporaryDirectory() as tmp:
    q = Path(tmp) / 'questions' / '2019'
    q.mkdir(parents=True)
    (q / '2019-005.md').write_text('---\nid: 2019-005\nrepeatedAs:\n  - 2019-388\n---\nstem\n', encoding='utf-8')
    (q / '2019-006.md').write_text('---\nid: 2019-006\n---\nstem\n', encoding='utf-8')
    check(m.read_vault_aliases(Path(tmp)) == {'2019-388': '2019-005'}, 'read_vault_aliases')

# SQL quoting
check(m.sql_str("a'b") == "'a''b'", 'sql_str escapes quotes')

# bookmarks collision: newer wins; tie prefers kept id
rows = [
    {'user_id': 1, 'question_id': '2019-388', 'updated_at': 200},
    {'user_id': 1, 'question_id': '2019-005', 'updated_at': 100},
    {'user_id': 2, 'question_id': '2019-388', 'updated_at': 50},
    {'user_id': 2, 'question_id': '2019-005', 'updated_at': 50},
    {'user_id': 3, 'question_id': '2019-388', 'updated_at': 10},
    {'user_id': 4, 'question_id': '2019-005', 'updated_at': 10},
]
stmts, moved, dropped = m.resolve_pk_rows('bookmarks', rows, alias)
check("DELETE FROM bookmarks WHERE user_id = 1 AND question_id = '2019-005';" in stmts, 'user 1: older kept row deleted')
check("UPDATE bookmarks SET question_id = '2019-005' WHERE user_id = 1 AND question_id = '2019-388';" in stmts, 'user 1: newer old row moved')
check("DELETE FROM bookmarks WHERE user_id = 2 AND question_id = '2019-388';" in stmts, 'user 2: tie keeps kept-id row')
check("UPDATE bookmarks SET question_id = '2019-005' WHERE user_id = 3 AND question_id = '2019-388';" in stmts, 'user 3: lone old row moved')
check(not any('user_id = 4' in s for s in stmts), 'user 4: untouched (only kept id)')
check((moved, dropped) == (2, 2), f'counts {(moved, dropped)}')

# exam_results remap: wrong ids deduped, hash keys moved
sql = m.remap_exam({'id': 7, 'wrong_ids': json.dumps(['2019-388', '2019-005', '2017-001']), 'source_sha256_by_question': json.dumps({'2019-388': 'x'})}, alias)
check(sql == """UPDATE exam_results SET wrong_ids = '["2019-005","2017-001"]', source_sha256_by_question = '{"2019-005":"x"}' WHERE id = 7;""", sql)
check(m.remap_exam({'id': 8, 'wrong_ids': '["2017-001"]', 'source_sha256_by_question': '{}'}, alias) is None, 'unchanged exam → None')

# plan: only emits statements for tables that need them; idempotent when nothing is left
stmts, summary = m.plan(alias, {'attempts': 1, 'review_logs': 0, 'reports': 0}, [], [], [])
check(len(stmts) == 1 and stmts[0].startswith('UPDATE attempts SET question_id = CASE question_id ') and "WHEN '2019-388' THEN '2019-005'" in stmts[0], 'plan attempts')
check(summary['statements'] == 1 and summary['aliases'] == 3, f'summary {summary}')
stmts, summary = m.plan(alias, {'attempts': 0, 'review_logs': 0, 'reports': 0}, [], [], [])
check(stmts == [] and summary['statements'] == 0, 'nothing to do → no SQL')

# backup guard
with tempfile.TemporaryDirectory() as tmp:
    today = dt.date(2026, 12, 4)
    check(not m.has_backup_today(Path(tmp), 'rex-progress', today), 'no backup yet')
    (Path(tmp) / 'rex-progress-20261203-235959.sql').write_text('x')
    check(not m.has_backup_today(Path(tmp), 'rex-progress', today), 'yesterday does not count')
    (Path(tmp) / 'rex-progress-20261204-095531.sql').write_text('x')
    check(m.has_backup_today(Path(tmp), 'rex-progress', today), 'today backup found')

print('remap merged question ids tests passed')
