from pathlib import Path
import json
base = Path(__file__).resolve().parent
mapping = str.maketrans(dict(zip('头没绝这项绕开两称与写约讯对仅题内并须来带双见随当应边检软触异来凭侧条现义为较过个声', '頭沒絕這項繞開兩稱與寫約訊對僅題內並須來帶雙見隨當應邊檢軟觸異來憑側條現義為較過個聲')))
for label in ('seventh','eighth','ninth','tenth','eleventh','twelfth',*[f'batch{i}' for i in range(13,33)]):
    for p in (base/f'nma-{label}12-bodies').glob('*'):
        if p.suffix in ('.md','.json'):
            s=p.read_text(encoding='utf-8'); p.write_text(s.translate(mapping),encoding='utf-8')
p=base/'nma-sixth12-bodies/chemical-shift-artifact.json'
j=json.loads(p.read_text(encoding='utf-8'))
j['coverage_notes'][-1]='題尾已重寫之臨床段移除重複；原問題、參考定義與Dataview逐字保留'
p.write_text(json.dumps(j,ensure_ascii=False),encoding='utf-8')
ids=json.loads((base/'assignments.json').read_text(encoding='utf-8-sig'))['nma']
for i,s in enumerate(ids[96:144],97): print(i,s)
