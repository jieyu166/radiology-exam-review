from pathlib import Path
import hashlib, json, re, sys

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
def main():
    inputs=[OUT/sys.argv[1]] if len(sys.argv)>1 else sorted(OUT.glob('batch4-content*.json'))
    records=[r for p in inputs for r in json.loads(p.read_text(encoding='utf-8'))]
    questions={}
    for p in (ROOT/'vault/questions').rglob('*.md'):
        text=p.read_text(encoding='utf-8-sig')
        match=re.search(r'^concepts:[ \t]*\[([^\]]*)\]',text,re.M)
        block=re.search(r'^concepts:[ \t]*\r?\n((?:[ \t]+-[^\n]*\n)+)',text,re.M)
        values=match[1].split(',') if match else re.findall(r'^\s+-\s*(.+)',block[1],re.M) if block else []
        if values:
            for slug in values:
                questions.setdefault(slug.strip().strip('\"\''),[]).append(p.relative_to(ROOT/'vault').with_suffix('').as_posix())
    for r in records:
        prompt=("Create a polished landscape 16:9 radiology teaching infographic, white background, navy title, teal rounded section headers, sparse muted accent colors, professional clear Traditional Chinese with English medical terms. This is an educational SCHEMATIC, not a real CT/MRI or patient image. No fabricated scan screenshots, no grayscale scan textures. Crisp vector-like medical diagram with generous whitespace and large legible text.\n"
                +"Title (verbatim): "+r['title']+"\nLayout: "+r['layout']+"\nInclude EXACTLY these short fact captions, retaining every qualifier such as 常、可; no extra clinical facts, no added percentages, numerical thresholds or treatment advice:\n"
                +'\n'.join(f'{i+1}. {s}' for i,s in enumerate(r['points']))
                +"\nFooter verbatim: 示意圖｜內容待醫師覆核\nNo watermark, logo, fake source citation, new labels not essential to these captions. Keep all text inside cards without clipping. Put diagnostic uncertainty/cautions clearly at bottom. Anatomy must match the explicitly specified directions and relationships.")
        (OUT/f"msk-{r['slug']}-prompt.txt").write_text(prompt,encoding='utf-8')
        for slug in [r['slug']]+r.get('shared',[]):
            src=ROOT/f'vault/concepts/{slug}.md'
            path=ROOT/f'vault/summary-graphics/briefs/msk-{slug}.md'
            if path.exists() and 'status: pending\n' not in path.read_text(encoding='utf-8'):
                previous=path.read_text(encoding='utf-8')
                qlinks='\n'.join('- [['+q+']]' for q in questions.get(slug,[])) or '本次未找到 concepts 欄位直接連結的題目；請從來源 concept 檢視原有考題。'
                previous=re.sub(r'(## 關聯題目\n\n).*?(\n\n## 圖面)',lambda m:m[1]+qlinks+m[2],previous,flags=re.S)
                path.write_text(previous,encoding='utf-8')
                continue
            sha=hashlib.sha256(src.read_bytes()).hexdigest()
            content=f'---\nsource_concept: "{slug}"\nsubspecialty: [MSK]\nstatus: text-ready-needs-image\ngraphic_type: "{r["type"]}"\npublish: false\nsource_sha256: "{sha}"\n---\n\n# {r["title"]}\n\n來源：[[concepts/{slug}]]\n\n> [!warning] 待醫師覆核\n> 圖稿僅涵蓋下列重點；原 concept 保留，研究及考題的原始疑義不會因產圖而解除。\n\n## 圖中文字\n\n'
            content+='\n'.join('- '+s+''.join(f'[^{n}]' for n in refs) for s,refs in zip(r['points'],r['cites']))
            content+='\n\n## 範圍與醫師核對\n\n'+r['scope']+'\n\n## 來源讀回（2026-09-08）\n\n'
            content+='\n\n'.join(f'[^{i+1}]: {s}' for i,s in enumerate(r['refs']))
            content+='\n\n僅宣稱上列存取層級；未宣稱 STATdx／ClinicalKey 或其他五平台全文皆已核實。\n\n## 關聯題目\n\n'
            links=questions.get(slug,[])
            content+='\n'.join('- [['+q+']]' for q in links) if links else '本次未找到 concepts 欄位直接連結的題目；請從來源 concept 檢視原有考題。'
            content+='\n\n## 圖面構圖與重製\n\n'+r['layout']+'\n\n確切 imagegen prompt（內建工具）：`docs/reports/msk-summary-graphics/msk-'+r['slug']+'-prompt.txt`。\n'
            path.write_text(content,encoding='utf-8')
    print(f'Prepared {len(records)} figure specifications')
if __name__=='__main__': main()

