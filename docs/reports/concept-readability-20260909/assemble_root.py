from pathlib import Path
import hashlib,json,re,sys
base=Path(__file__).resolve().parent
root=base.parents[2]
for ident in sys.argv[1:]:
    original=(base/'originals'/f'{ident}.md').read_text(encoding='utf-8-sig')
    source=root/'vault/concepts'/f'{ident}.md'
    sha=hashlib.sha256(source.read_bytes()).hexdigest()
    snapshot=next(x for x in json.loads((base/'inventory.json').read_text(encoding='utf-8')) if x['id']==ident)
    assert sha==snapshot['sha256']
    body=(base/'bodies'/f'{ident}.md').read_text(encoding='utf-8')
    image=re.search(r'^> \[!info\] Summary 圖.*?(?=\n\n)',original,re.M|re.S)
    refs=re.search(r'^### 參考來源[^\n]*\n(.*?)(?=\n## 題目|\n> \[!question\]|\n## 考題)',original,re.M|re.S)
    qstart=min(x for x in (original.find('## 題目'),original.find('> [!question]'),original.find('## 考題')) if x>=0)
    questions=original[qstart:]
    if refs and refs[0] in questions:
        questions=questions.replace(refs[0],'',1)
    text=f'---\nsource_concept: {ident}\nsource_sha256: {sha}\npublish: false\nreview_status: needs-physician-review\n---\n\n'
    text+=f'原筆記：[[concepts/{ident}]]\n\n> [!warning] 教學式改寫草稿・待醫師覆核\n> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。\n\n'
    if image:text+=image[0]+'\n\n'
    text+=body+'\n\n### 原筆記參考來源（原樣保留）\n\n'+refs[1]+'\n\n'+questions
    dest=root/'vault/concept-rewrites'/f'{ident}.md'
    assert not dest.exists()
    dest.write_text(text,encoding='utf-8')
    print(ident)
