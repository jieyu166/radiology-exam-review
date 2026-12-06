"""Persist authored, source-read-back briefs/prompts; never changes original concepts."""
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[3]
REPORT=ROOT/'docs/reports/nr-summary-graphics'
items=[]
for source in sorted(REPORT.glob('finish24-*ready.json')):
    items.extend(json.loads(source.read_text(encoding='utf-8')))
for item in items:
    path=ROOT/'vault/summary-graphics/briefs'/f"{item['slug']}.md"
    text=path.read_text(encoding='utf-8')
    title=re.search(r'^# (.+)$',text,re.M)[1]
    text=text.replace('status: candidate-needs-source-readback','status: source-readback-ready-for-imagegen')
    text=re.sub(r'> \[!warning\] 候選文案，尚未生成\n> [^\n]+', '> [!warning] 圖稿文案已讀回，仍待醫師覆核\n> 本輪只核實下列圖中文字；原筆記的研究／人工項狀態不變。存取層級詳見新增引用。',text)
    refs=''.join(f'[^readback{i+1}]' for i in range(len(item['sources'])))
    facts='\n'.join('- '+fact+refs for fact in item['facts'])
    text=re.sub(r'(?<=## 圖中文字\n).*?(?=\n## )','\n'+facts+'\n',text,count=1,flags=re.S)
    if '## 本輪來源讀回' not in text:
        text+='\n## 本輪來源讀回（2026-09-06）\n\n'+ '\n\n'.join(f'[^readback{i+1}]: '+source for i,source in enumerate(item['sources']))+'\n'
    path.write_text(text,encoding='utf-8')
    prompt='Use case: scientific-educational\nAsset type: NR concept Summary infographic, landscape 16:9.\n風格：繁體中文醫師教學圖，白底、深藍標題、青綠重點、清楚圓角卡片，字大可讀，留白。需要具體示意，不只是全頁文字。所有解剖以簡化醫學示意呈現，不能假裝真實病人MRI。\n圖面：'+item['layout']+'\n文字逐字使用，不新增其他醫學主張：\n標題：'+title+'\n'+'\n'.join(item['facts'])+'\n頁腳：示意圖｜內容待醫師覆核\n禁止：簡體字、額外診斷閾值/比例/治療、錯誤標線、任意新病灶、把所有型態說成必要條件。不要把引用網址或腳註印入圖片。'
    (REPORT/f"{item['slug']}-imagegen-prompt.txt").write_text(prompt,encoding='utf-8')
print(f'Prepared {len(items)} source-read-back briefs and prompts.')
