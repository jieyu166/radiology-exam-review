"""Regenerate a review index from current briefs, without altering their content."""
from pathlib import Path
from collections import Counter
import re
import json

root = Path(__file__).resolve().parents[3]
vault = root / 'vault'
rows = []
for path in sorted((vault / 'summary-graphics/briefs').glob('*.md')):
    text = path.read_text(encoding='utf-8-sig')
    title = re.search(r'^# (.+)$', text, re.M)
    status = re.search(r'^status:\s*(.+)$', text, re.M)
    images = re.findall(r'!\[\[(summary-graphics/images/[^\]|]+)', text)
    state = status.group(1).strip() if status else 'unspecified'
    label = '已有選定圖・待醫師覆核' if images else ('暫緩' if 'hold' in state or 'defer' in state else '尚未生圖')
    rows.append({'slug':path.stem, 'title':title.group(1) if title else path.stem,
                 'status':state, 'label':label, 'images':images})
counts = Counter(r['label'] for r in rows)
lines = ['---', 'tags: [NR, summary-graphics]', 'publish: false',
         'status: physician-review-pending', '---', '', '# NR Summary 圖文案索引', '',
         '圖像入口：[[summary-graphics/NR Summary 圖庫]]。題目覆核：[[醫師覆核總表-2026-09-05]]。', '',
         f'目前共有 {len(rows)} 份可編輯圖稿；多篇可共用同一張 DDx 圖，圖稿份數不等於圖片張數。', '',
         '、'.join(f'{k}：{v} 份' for k,v in counts.items())+'。', '',
         '未另行生圖的概念與逐篇理由：[[summary-graphics/NR暫緩與覆蓋清單]]。',
         '醫學內容、解剖示意與來源限制仍需醫師覆核；這份清單不會自動發布或修改原概念筆記。', '']
for row in rows:
    lines.append(f'- [[summary-graphics/briefs/{row["slug"]}|{row["title"].replace("|", "／")}]] — {row["label"]}')
(vault / 'summary-graphics/NR文案索引.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
(Path(__file__).parent / 'review-index-status.json').write_text(json.dumps({'counts':dict(counts),'briefs':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
eligibility = json.loads((Path(__file__).parent / 'eligibility.json').read_text(encoding='utf-8'))
triage = json.loads((Path(__file__).parent / 'remaining84-triage.json').read_text(encoding='utf-8'))
deferred = [r for r in eligibility['notes'] if r['decision'] == '本輪暫緩']
deferred += [r for r in triage['notes'] if r['decision'] != '新增候選文案']
detail = ['---', 'publish: false', 'status: physician-review-pending', '---', '', '# NR 暫緩與覆蓋清單', '',
          '本頁保留適合性盤點的理由，供醫師調整範圍。這些理由不是新的醫學結論；原概念筆記未因此變更。候選圖稿的即時狀態見 [[summary-graphics/NR文案索引]]。', '']
for row in sorted(deferred, key=lambda r:r['slug']):
    detail += [f'## [[concepts/{row["slug"]}]]', '', f'{row["decision"]}：{row["reason"]}', '']
(vault / 'summary-graphics/NR暫緩與覆蓋清單.md').write_text('\n'.join(detail), encoding='utf-8')
print(json.dumps({'briefs':len(rows),'with_images':sum(bool(r['images']) for r in rows)}))
