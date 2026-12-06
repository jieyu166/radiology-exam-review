from pathlib import Path
import json,re,hashlib
root=Path.cwd(); report=root/"docs/reports/abd-summary-graphics"
cfg=json.loads((report/"batch-2-config.json").read_text(encoding="utf-8"))
for c in cfg:
 existing=root/"vault/summary-graphics/briefs"/("abd-"+c["slug"]+".md")
 if existing.exists() and 'status: pending\n' not in existing.read_text(encoding='utf-8'): continue
 s=c["slug"]; src=root/"vault/concepts"/(s+".md")
 qs=[]
 for q in (root/"vault/questions").rglob("*.md"):
  t=q.read_text(encoding="utf-8")
  fm=t.split("---",2)[1] if t.startswith("---") else ""
  if re.search(r"(?<![a-z0-9-])"+re.escape(s)+r"(?![a-z0-9-])",fm):
   qs.append("[["+q.relative_to(root/"vault").with_suffix("").as_posix()+"]]")
 refs="".join("[^s"+str(i+1)+"]" for i in range(len(c["sources"])))
 facts="\n".join("- "+f+refs for f in c["facts"])
 foot="\n".join(f"[^s{i+1}]: {a}. [{a}]({u})。存取：{level}；2026-09-07。" for i,(a,u,level) in enumerate(c["sources"]))
 t=f'---\nsource_concept: "{s}"\nsource_sha256: "{hashlib.sha256(src.read_bytes()).hexdigest()}"\nsubspecialty: [ABD]\npublish: false\nstatus: source-checked-for-imagegen\n---\n\n# {c["title"]}\n\n來源：[[concepts/{s}]]\n\n> [!warning] 醫師覆核前草稿\n> 已讀取原概念與以下可存取期刊來源；未重新讀取原筆記全部訂閱資料庫。尚須醫師逐點覆核。\n\n## 圖中文字\n\n{facts}\n\n## 來源與存取層級\n\n{foot}\n\n## 相關考題\n\n'+("\n".join("- "+q for q in qs) or "目前未找到 frontmatter 直接標記本概念的題目。")+"\n"
 (root/"vault/summary-graphics/briefs"/("abd-"+s+".md")).write_text(t,encoding="utf-8")
 prompt='Use case: scientific-educational. Create ONE finished 16:9 landscape Traditional Chinese radiology infographic, clean white background, large navy title, teal panels, clear labeled ORIGINAL conceptual educational illustrations, NO real or imitation CT/MRI/US. Title: '+c["title"]+'\nPrint EXACTLY these facts, preserve qualifiers:\n'+"\n".join(c["facts"])+'\nComposition: '+c["composition"]+'\nFooter: 示意圖・教學摘要・醫師覆核前草稿\nNo extra diagnoses, facts, treatments, thresholds, percentages, logos or source text. Clear Traditional Chinese typography. 4–6 fact cards, ample space, illustrations anatomically correct or explicitly conceptual.'
 (report/("abd-"+s+"-prompt.txt")).write_text(prompt,encoding="utf-8")
print("prepared",len(cfg))
