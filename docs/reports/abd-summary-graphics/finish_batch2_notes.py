from pathlib import Path
import json
r=Path('docs/reports/abd-summary-graphics');b=Path('vault/summary-graphics/briefs')
cfg=json.loads((r/'batch-2-config.json').read_text(encoding='utf-8'))
for c in cfg:
 p=b/f'abd-{c["slug"]}.md';t=p.read_text(encoding='utf-8')
 if '## 完整製圖提示詞' not in t:
  t+='\n## 完整製圖提示詞\n\n初次生成：`docs/reports/abd-summary-graphics/abd-'+c['slug']+'-prompt.txt`。\n'
  for ep in sorted(r.glob('abd-'+c['slug']+'-edit*-prompt.txt')):t+='\n針對性修圖：`'+ep.as_posix()+'`。\n'
  t+='\n視覺 QA 與選用版本見 `docs/reports/abd-summary-graphics/batch-2-qa.md`。\n'
 p.write_text(t,encoding='utf-8')
notes={
'fournier-gangrene':'原概念若寫 CT 無法顯示感染來源，需覆核；本次可讀影像回顧支持 CT 可協助辨識來源及侵犯範圍，圖稿採此有限敘述。',
'gastrocolic-fistula':'原概念由舊年代小型病例系列推至當代 NSAID 最常見，分母與時代需重查；圖稿僅並列病因，不採 NSAID 首位排名。',
'gastric-target-lesions':'原文將 GIST 歸為良性需覆核，圖稿未沿用此分類；bull’s-eye 為非特異形態。',
'gi-villous-lesions':'影像無法可靠排除病灶內異型增生或癌，原文若將形態當作確診需覆核。',
'fitz-hugh-curtis-syndrome':'肝包膜強化為辨識線索；原文無肝實質變化的絕對說法未採用，來源系列可有實質灌流變化。',
'giant-gastric-folds':'已讀回 Chen et al. AJR 2010（PMID 20966317）摘要：64 例回溯系列。其準確度不直接外推所有病人，本圖不引用 100% 數值，且僅比較三項核心 DDx，未取代完整清單。',
'extratesticular-scrotal-mass-ddx':'spermatic cord lipoma 可被用作腹膜前脂肪延伸的誤稱；單以動態是否移動二分疝氣與脂肪瘤可能過度簡化。圖稿區分 true lipoma，保留术語陷阱。',
'gastric-adenocarcinoma':'來源胃惡性腫瘤占比有差異，本圖僅保留最常見，不合併成無出處的精確百分比。'}
for s,n in notes.items():
 p=b/f'abd-{s}.md';t=p.read_text(encoding='utf-8')
 if '## 原文優先覆核事項' not in t:t+='\n## 原文優先覆核事項\n\n'+n.replace('术','術')+'\n'
 p.write_text(t,encoding='utf-8')
print('prompt links',len(cfg),'review notes',len(notes))
