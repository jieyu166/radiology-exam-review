"""Batch 1 Markdown/source records only; image creation uses builtin imagegen."""
from pathlib import Path
import json, hashlib, re, shutil, sys
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
DATA=OUT/'batch-1-content.json'
def records(): return json.loads(DATA.read_text(encoding='utf-8'))
def build():
    questions={}
    for p in (ROOT/'vault/questions').rglob('*.md'):
        t=p.read_text(encoding='utf-8-sig')
        if not t.startswith('---'): continue
        fm=t.split('---',2)[1]
        inline=re.search(r'^concepts:\s*\[([^\r\n]*)\]',fm,re.M)
        block=re.search(r'^concepts:[ \t]*\r?\n((?:[ \t]+-[^\r\n]*\r?\n)*)',fm,re.M)
        slugs=inline.group(1).split(',') if inline else re.findall(r'^\s*-\s*(.*?)\s*$',block.group(1),re.M) if block else []
        for slug in slugs:
            slug=slug.strip().strip('\"\'')
            if slug: questions.setdefault(slug,[]).append(p.relative_to(ROOT/'vault').with_suffix('').as_posix())
    assignments=json.loads((OUT/'assignment-1.json').read_text(encoding='utf-8-sig'))
    content=records(); manifest=[]
    for row in assignments:
        slug=row['slug']; d=content.get(slug)
        if not d: continue
        actual=hashlib.sha256((ROOT/'vault/concepts'/f'{slug}.md').read_bytes()).hexdigest()
        assert actual==row['sha256'],slug
        brief=f'vault/summary-graphics/briefs/abd-{slug}.md'
        image=f'vault/summary-graphics/images/abd-{d.get("shared",slug)}-v1.png' if d.get('points') or d.get('shared') else None
        exists=image and (ROOT/image).is_file()
        status='shared' if d.get('shared') and exists else 'generated' if exists else 'hold' if d.get('hold') else 'sourcechecked-ready'
        fmstatus='image-generated-needs-physician-review' if exists else 'hold-needs-physician-review' if d.get('hold') else 'sourcechecked-ready'
        lines=['---','publish: false','subspecialty: [ABD]',f'source_concept: "{slug}"',f'source_sha256: "{actual}"',f'status: {fmstatus}','---','',f'# {d["title"]}','']
        if exists: lines += [f'![[{image.removeprefix("vault/")}]]','','> [!warning] 醫師覆核前不可發布','> AI 生成示意圖；非真實病例影像。','']
        lines += [f'來源概念：[[concepts/{slug}]]','', '## 範圍與判定','',d.get('hold') or d.get('reason','單一疾病影像重點，適合精簡示意。'),'']
        if d.get('shared'): lines += [f'共用稿：[[summary-graphics/briefs/abd-{d["shared"]}]]','']
        if d.get('points'):
            lines += ['## 圖中文字','']+[f'- {x}[^1]' for x in d['points']]+['','## 來源查核','',f'[^1]: {d["source"]}；本輪存取：{d.get("access","公開索引擷取之文章段落，非全文逐頁讀取")}（2026-09-07）。','',d.get('qualifier','保留影像徵象的非專一性；未新增處置建議。'),'','本輪未宣稱 STATdx、Radiopaedia、ClinicalKey、RadioGraphics、AJR 五來源全文皆已閱讀。','']
            prompt='Create one landscape 16:9 radiology teaching summary infographic. White background, navy title, teal accents, spacious clean flat vector medical schematic illustrations, large legible Traditional Chinese with English medical terms. No photorealistic CT/MRI/US, no fake scans, no extra diagnoses, percentages, measurements, management recommendations or invented text. Show exactly 4–6 concise information cards as provided, with conceptual illustrations. Title: '+d['title']+'. Exact card text: '+ ' | '.join(d['points'])+'. Layout instructions: '+d.get('layout','Use simple conceptual organ icons, no precision anatomical arrows or quantitative scales.')+'. Footer exact: 示意圖・待醫師覆核. Do not print citations or source names. Render all provided text correctly and once only.'
            (OUT/f'abd-{slug}-imagegen-prompt.txt').write_text(prompt,encoding='utf-8')
        lines += ['## 醫師覆核題目','']+([f'- [[{q}]]' for q in sorted(questions.get(slug,[]))] or ['目前 questions frontmatter 未找到直接引用此 slug 的題目。'])+['']
        if d.get('qa'): lines += ['## 圖像讀回 QA','',d['qa'],'']
        (ROOT/brief).write_text('\n'.join(lines),encoding='utf-8')
        manifest.append(dict(slug=slug,status=status,reason=d.get('hold') or d.get('reason','單一疾病；來源核對後生成，待醫師覆核'),brief=brief,image=image if exists else None))
    (OUT/'batch-1-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':
    if len(sys.argv)>2:
        slug,path=sys.argv[1:3]; d=records(); shutil.copyfile(path,ROOT/'vault/summary-graphics/images'/f'abd-{slug}-v1.png'); d[slug]['generated_source']=path
        if len(sys.argv)>3: d[slug]['qa']=sys.argv[3]
        DATA.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    build()
