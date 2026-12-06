"""Read-back audit of batch 1 deliverables, no source concept edits."""
from pathlib import Path
import json, re, hashlib, collections
from PIL import Image
import batch1_tools as b

data=b.records()
for d in data.values():
    for key in ('qa','reason','qualifier','hold'):
        if key in d:
            for old,new in [('單独','單獨'),('診断','診斷'),('缩','縮'),('旋转','旋轉')]:
                d[key]=d[key].replace(old,new)
b.DATA.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
b.build()
assign=json.loads((b.OUT/'assignment-1.json').read_text(encoding='utf-8-sig'))
manifest=json.loads((b.OUT/'batch-1-manifest.json').read_text(encoding='utf-8'))
assert len(manifest)==len(assign)==63
assert {r['slug'] for r in manifest}=={r['slug'] for r in assign}
counts=collections.Counter(r['status'] for r in manifest)
assert counts=={'generated':35,'shared':1,'hold':27},counts
questions=0; links=0; images=set(); prompts=0
for row in manifest:
    slug=row['slug']; d=data[slug]
    p=b.ROOT/row['brief']; text=p.read_text(encoding='utf-8')
    expected=next(r['sha256'] for r in assign if r['slug']==slug)
    assert hashlib.sha256((b.ROOT/'vault/concepts'/f'{slug}.md').read_bytes()).hexdigest()==expected
    for token in ['publish: false','subspecialty: [ABD]',f'source_concept: "{slug}"',f'source_sha256: "{expected}"']:
        assert token in text,(slug,token)
    if row['status']=='hold':
        assert row['image'] is None and d['hold']
    else:
        assert 'status: image-generated-needs-physician-review' in text
        assert row['image'] and '![[summary-graphics/images/' in text
        images.add(row['image'])
        if row['status']=='generated':
            assert d.get('qa') and d.get('source') and d.get('generated_source')
            assert (b.OUT/f'abd-{slug}-imagegen-prompt.txt').is_file()
            assert hashlib.sha256((b.ROOT/row['image']).read_bytes()).hexdigest()==hashlib.sha256(Path(d['generated_source']).read_bytes()).hexdigest()
            prompts+=1
    for target in re.findall(r'!?\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',text):
        target=target.split('#')[0]
        if not target: continue
        q=b.ROOT/'vault'/target
        if not q.suffix: q=q.with_suffix('.md')
        assert q.is_file(),(slug,target)
        links+=1
        questions+=target.startswith('questions/')
for p in images:
    with Image.open(b.ROOT/p) as img:
        assert img.format=='PNG' and img.width>=1000 and img.height>=500,(p,img.size)
        img.verify()
result={'assigned':len(assign),'status_counts':dict(counts),'selected_images':len(images),'exact_initial_prompts':prompts,'resolved_wikilinks':links,'question_links':questions,'original_sha256_unchanged':63,'errors':0}
(b.OUT/'batch-1-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
report=['# ABD Batch 1：圖稿與覆核 QA','',
        '本批 63 篇全部完成判定：35 張独立圖、1 篇共用圖（acalculous-cholecystitis 與 acute-cholecystitis），27 篇暫緩。共覆蓋 36 篇概念。'.replace('独','獨'),'',
        '所有圖稿為 AI 生成的教學示意，已逐張讀回文字、訊號方向及可辨識的解剖關係；仍需醫師覆核，全部 publish: false。原概念只讀，未發布或上傳。','',
        '## 來源存取與範圍','',
        '逐篇文案均記錄 article/chapter 級來源、存取層級及限定。多數為公開搜尋索引擷取的文章摘要／段落，部分官方公開 HTML；未宣稱五平台全文均已閱讀。遇 PMC 驗證頁後以公開索引或出版者頁的可讀內容核對，未將無法讀取的內容當成全文讀取。', '',
        '暫緩項目逐篇理由在 manifest 與 brief：多器官解剖、技術、分期、管理流程、廣泛病灶譜，或原稿有重要絕對化敘述需先由醫師釐清。圖稿只覆蓋其明示範圍，不取代完整原筆記。','',
        '## 靜態驗證','',
        '```json',json.dumps(result,ensure_ascii=False,indent=2),'```','',
        '已驗證 PNG 可讀、選定版與 imagegen 原始檔 SHA-256 一致、63 篇原概念雜湊未變、frontmatter、圖片嵌入與所有 wikilink 目標存在。這是檔案與連結查核，未宣稱 Obsidian GUI 逐篇操作測試。','',
        '## 每張讀回與修正','']
for row in manifest:
    if row['status']=='generated':
        slug=row['slug']; report += [f'- **{slug}**：{data[slug]["qa"]}']
report += ['','## 暫緩清單','']
for row in manifest:
    if row['status']=='hold': report += [f'- **{row["slug"]}**：{row["reason"]}']
report += ['','## 重製','',
           '每張初始 prompt：`abd-<slug>-imagegen-prompt.txt`；需要修圖者另存 `abd-<slug>-imagegen-edit1.txt`。選定原始 imagegen 路徑及 QA 記錄在 `batch-1-content.json`。只將已接受版本放入 manifest.image；拒收初版未嵌入圖庫。','']
(b.OUT/'batch-1-qa.md').write_text('\n'.join(report),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
