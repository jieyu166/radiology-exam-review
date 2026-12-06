"""Build the physician gallery from selected brief embeds, never arbitrary PNGs."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[3]
VAULT = ROOT / 'vault'
BRIEFS = VAULT / 'summary-graphics' / 'briefs'
OUT = VAULT / 'summary-graphics' / 'NR Summary 圖庫.md'


def main():
    selected = {}
    missing = []
    for brief in sorted(BRIEFS.glob('*.md')):
        text = brief.read_text(encoding='utf-8-sig')
        title = re.search(r'^# (.+)$', text, re.M)
        for target in re.findall(r'!\[\[(summary-graphics/images/[^\]|]+)(?:\|[^\]]*)?\]\]', text):
            path = VAULT / target
            if not path.is_file():
                missing.append(f'{brief.name}: {target}')
                continue
            item = selected.setdefault(target, {'image': target, 'briefs': [], 'title': title.group(1) if title else brief.stem})
            item['briefs'].append(brief.relative_to(VAULT).with_suffix('').as_posix())
            item['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
            if brief.stem == 'capillary-telangiectasia-vs-ccm':
                item['title'] = title.group(1)
    lines = ['---', 'title: NR Summary 圖庫', 'publish: false', 'status: physician-review-pending', 'date: 2026-09-06', '---', '', '# NR Summary 圖庫', '',
             '> [!important] 醫師覆核前草稿', '> 每張圖的文案、逐項來源及原 concept 連結都在「圖稿」中。圖面為 AI 示意圖，需核對文字、解剖位置與限制語；勾選不會自動發布或更動原筆記。', '',
             f'目前收錄 **{len(selected)} 張已選定圖像**。此數量不等於全 NR 已完成；未生圖及暫緩項目見 [[summary-graphics/NR文案索引]]。', '',
             '題目及既有 NR 事實覆核：[[醫師覆核總表-2026-09-05]]。', '原始圖稿可直接在 Obsidian 編輯；圖片文字修改後需重新生成並覆核。', '本目錄不在目前 compiler 的 questions／concepts 來源掃描範圍；尚未整合到正式網站。', '', '## 覆核索引', '']
    for item in selected.values():
        links = '、'.join(f'[[{b}|圖稿]]' for b in item['briefs'])
        lines.append(f'- [ ] {item["title"]} — {links}')
    lines.extend(['', '## 圖像', ''])
    for item in selected.values():
        lines += [f'### {item["title"]}', '', ' · '.join(f'[[{b}|文案與來源]]' for b in item['briefs']), '', f'![[{item["image"]}]]', '']
    OUT.write_text('\n'.join(lines), encoding='utf-8')
    report = {'date': '2026-09-06', 'selected_image_count': len(selected), 'selected': list(selected.values()), 'missing_images': missing, 'physician_review_complete': False}
    (Path(__file__).parent / 'gallery-verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'selected_images': len(selected), 'missing_images': missing}, ensure_ascii=False))
    if missing:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
