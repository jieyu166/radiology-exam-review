"""Finalize this agent's 13 graphics; never edit source concepts."""
import hashlib,json,re
from pathlib import Path
root=Path(__file__).resolve().parents[3]
out=root/'docs/reports/nr-summary-graphics'
correction=str.maketrans({'读':'讀','简':'簡','与':'與','离':'離','双':'雙','蓝':'藍','黄':'黃'})
items=[]
for name in ('finish24-ready.json','finish24-more-ready.json'):
    p=out/name
    p.write_text(p.read_text(encoding='utf-8').translate(correction),encoding='utf-8')
    items.extend(json.loads(p.read_text(encoding='utf-8')))
manifest_path=out/'finish24-manifest.json'
manifest_path.write_text(manifest_path.read_text(encoding='utf-8').translate(correction),encoding='utf-8')
manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
assert len(items)==len(manifest)==13
assert len({x['slug'] for x in items})==13
selected={x['slug']:x for x in manifest}
lines=['# 新增 NR 13 篇：圖中文字來源讀回與圖稿 QA','','日期：2026-09-06。使用內建 imagegen，13 張選用圖，0 篇 hold。所有內容仍待醫師覆核，publish: false。','','本輪只查核圖上的四至五個辨識重點，不代表原概念整篇或五個平台均完成研究。多數 PMC 頁面直接開啟有 CAPTCHA；以下明記「索引全文／圖說」者，依本輪搜尋工具實際傳回的出版者文章文字讀回，並未宣稱已打開全文。GeneReviews 與 germinoma 的 Frontiers 頁面可直接讀取。沒有下載 PDF、登入或修改原 concept。','','每張初始 prompt 存在本目錄的 `<slug>-imagegen-prompt.txt`；局部修正與選版理由另見 [[finish24-edit-log]]。','']
checks=[]
for item in items:
    slug=item['slug']; entry=selected[slug]
    brief=root/'vault/summary-graphics/briefs'/f'{slug}.md'
    prompt=out/f'{slug}-imagegen-prompt.txt'
    for path in (brief,prompt):
        path.write_text(path.read_text(encoding='utf-8').translate(correction),encoding='utf-8')
    text=brief.read_text(encoding='utf-8')
    image=root/entry['image']
    assert hashlib.sha256(image.read_bytes()).hexdigest()==entry['sha256'],slug
    source=root/'vault/concepts'/f'{slug}.md'
    expected=re.search(r'^source_sha256: "([a-f0-9]+)"',text,re.M).group(1)
    assert hashlib.sha256(source.read_bytes()).hexdigest()==expected,slug
    assert '![[%s]]'%entry['image'].removeprefix('vault/') in text,slug
    assert 'status: image-generated-needs-physician-review' in text,slug
    assert 'publish: false' in text,slug
    refs=set(re.findall(r'\[\^(readback\d+)\]',text))
    assert all(f'[^{r}]:' in text for r in refs),slug
    checks.append({'slug':slug,'selected_image_hash':True,'source_concept_hash_unchanged':True,'embed_and_review_status':True,'readback_references':len(refs)})
    lines.extend([f'## {slug}', '',f'覆核稿：[[summary-graphics/briefs/{slug}]]', '',f"選用：`{entry['image']}`",'',entry['qa'],'','### 圖中文字',''])
    lines.extend('- '+fact for fact in item['facts'])
    lines.extend(['','### 本輪讀回來源',''])
    lines.extend('- '+source for source in item['sources'])
    lines.append('')
(out/'finish24-source-check.md').write_text('\n'.join(lines),encoding='utf-8')
result={'selected_count':13,'hold_count':0,'checks':checks,'physician_review':'pending','cloud_upload':'not performed by this agent'}
(out/'finish24-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: 13 selected images, 13 unchanged source hashes, 13 embeds, readback references and pending physician status')
