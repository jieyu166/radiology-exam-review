from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[3]
slug = sys.argv[1]
if not re.fullmatch('[a-z0-9-]+', slug):
    raise SystemExit('invalid slug')
brief = root / 'vault/summary-graphics/briefs' / (slug + '.md')
text = brief.read_text(encoding='utf-8-sig')
title = re.search(r'^# (.+)$', text, re.M).group(1)
body = text.split('## 圖中文字', 1)[1].split('\n## ', 1)[0].strip()
body = re.sub(r'\[\^[^\]]+\]', '', body)
body = '\n'.join(line for line in body.splitlines() if line.startswith('- '))
prompt = f'''Use case: scientific-educational. Create ONE high resolution landscape 16:9 radiology summary infographic. White background, navy headline, teal accents, thin coral/gold/blue borders, readable large Traditional Chinese and English medical terms. ORIGINAL simplified teaching illustrations, not fake patient MRI or ornate anatomy. Prioritize exact medical relationships and legible 4-5 cards. Avoid extra anatomical leader lines, labels or measurements not supplied. Simple schematic local tissue detail is preferable to unsupported detailed brain anatomy. Do not imply a single image diagnoses the condition.
Title EXACT: {title}
Exact medical text (remove Markdown bullet syntax only):
{body}
For a DDx comparison: use comparable side-by-side schematic columns highlighting the explicitly supplied discriminators. Never add missing facts to fill cells. For a single disease: one meaningful focal schematic and the supplied facts. Show every qualifier, no additional percentages, ages, treatment, staging or labels. Distinguish signal schematics from physical tissue appearance. No empty placeholder cards, no duplicated paragraphs, no crowded text.
Footer EXACT: 示意圖・教學摘要・醫師覆核前草稿
Small footer: 來源與逐項引用見同名 Markdown 圖稿
'''
(Path(__file__).parent / (slug + '-imagegen-prompt.txt')).write_text(prompt, encoding='utf-8')
print(slug + ': prompt saved')
