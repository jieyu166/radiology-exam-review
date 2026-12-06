from pathlib import Path
import re,json,hashlib
from PIL import Image

root=Path(__file__).resolve().parents[3]
report=Path(__file__).parent
inventory=json.loads((report/'inventory.json').read_text(encoding='utf-8'))
assert not inventory['issues']
assert len({e['concept'] for e in inventory['add']})==len(inventory['add'])
queue=root/'vault/醫師覆核-剩餘concept概念圖-2026-09-09.md'
queue_text=queue.read_text(encoding='utf-8')
backups=report/'before';backups.mkdir(exist_ok=True)
changed=[]
image_checks=set()

def attach(path,block,entry):
    raw=path.read_bytes()
    backup=backups/path.name
    # Resume only the exact insertion already backed up by this run.
    text=(backup.read_bytes() if backup.exists() else raw).decode('utf-8-sig')
    match=re.search(r'^# [^\r\n]+\r?\n',text,re.M)
    if not match:
        match=re.match(r'\A---\r?\n.*?\r?\n---\r?\n',text,re.S)
    assert match,path
    insertion='\n'+block+'\n'
    result=text[:match.end()]+insertion+text[match.end():]
    assert result[:match.end()]+result[match.end()+len(insertion):]==text
    if backup.exists():
        assert path.read_text(encoding='utf-8')==result.replace('\r\n','\n'),path
        raw=backup.read_bytes()
    else:
        backup.write_bytes(raw)
        path.write_text(result,encoding='utf-8',newline='')
    readback=path.read_text(encoding='utf-8')
    assert readback.count('[!info] Summary 圖・待醫師覆核')==1
    for target in re.findall(r'\[\[([^\]|]+)',block):
        p=root/'vault'/target
        assert p.is_file() or Path(str(p)+'.md').is_file(),target
    changed.append(dict(**entry,before_sha256=hashlib.sha256(raw).hexdigest(),after_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),body_preserved=True))

for e in inventory['add']:
    cp=root/'vault'/(e['concept']+'.md')
    ip=root/'vault'/e['image']
    if e['image'] not in image_checks:
        with Image.open(ip) as im: im.verify()
        image_checks.add(e['image'])
    note='教學示意，待醫師覆核。'
    # Preserve the existing checklist's stated limits for shared graphics.
    shared=queue_text.split('## 共用圖片建議',1)[1].split('## 全部剩餘文章與判定',1)[0]
    for line in shared.splitlines():
        if '[['+e['concept']+']]' in line and '；' in line:
            note+=' '+line.split('；',1)[1].strip()
    block=f"> [!info] Summary 圖・待醫師覆核\n> ![[{e['image']}]]\n> [[{e['image']}|開啟原尺寸圖片]] · [[{e['brief']}|圖稿與覆核紀錄]]\n> {note}"
    attach(cp,block,e)

# The checklist's two bowel-wall entries share an existing reference image.
bowel=root/'vault/concepts/bowel-wall-layers.md'
bowel_text=bowel.read_text(encoding='utf-8')
m=re.search(r'!\[([^\]]+)\]\((https://img-hosting[^)]+)\)',bowel_text)
assert m
gut=root/'vault/concepts/bowel-wall-us-gut-signature.md'
assert not re.search(r'!\[\[|!\[[^\]]*\]\(',gut.read_text(encoding='utf-8'))
block=f'> [!info] Summary 圖・待醫師覆核\n> ![{m.group(1)}]({m.group(2)})\n> [開啟原尺寸圖片]({m.group(2)}) · [[concepts/bowel-wall-layers|圖片與引用來源]]\n> 共用腸壁五層回音參考圖，待醫師覆核；不取代本篇組織學界面與厚度條件。'
attach(gut,block,dict(concept='concepts/bowel-wall-us-gut-signature',image=m.group(2),brief='concepts/bowel-wall-layers'))

old='所有新圖供本機醫師覆核；原 concept 保持不動。'
new='所有新圖供本機醫師覆核；2026-10-09 已將本清單已生成及可共用的圖片嵌入對應 concept，點開概念即可查看。'
assert old in queue_text
(backups/queue.name).write_bytes(queue.read_bytes())
queue.write_text(queue_text.replace(old,new,1),encoding='utf-8',newline='\n')

abpa=(root/'vault/concepts/allergic-bronchopulmonary-aspergillosis.md').read_text(encoding='utf-8')
assert 'remaining-chcv-allergic-bronchopulmonary-aspergillosis-v2.png' in abpa
summary=dict(changed_concepts=len(changed),unique_local_images_validated=len(image_checks),existing_bowel_image_preserved=True,all_body_preserved=True,local_links='passed',ABPA='v2',status='needs-physician-review',publication='not-uploaded-not-deployed')
(report/'completed.json').write_text(json.dumps(dict(summary=summary,changes=changed),ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False))
