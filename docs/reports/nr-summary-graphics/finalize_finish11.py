from pathlib import Path
import re,json,hashlib
root=Path.cwd(); reports=root/"docs/reports/nr-summary-graphics"
selected={s:1 for s in "intraventricular-tumors perimesencephalic-sah rhombencephalosynapsis spinal-avm sturge-weber-syndrome subacute-combined-degeneration superficial-siderosis temporal-bone-inflammatory tuberous-sclerosis takayasu-arteritis vertebrobasilar-dolichoectasia".split()}
selected.update({"spinal-avm":2,"temporal-bone-inflammatory":2,"tuberous-sclerosis":3})
prior=[r for n in ["front-half-image-manifest.json","finish3-manifest.json"] for r in json.loads((reports/n).read_text(encoding="utf-8"))["images"]]
allslugs=[r["slug"] for r in prior]+list(selected)
for s in allslugs:
 p=root/"vault/summary-graphics/briefs"/(s+".md"); t=p.read_text(encoding="utf-8")
 if not re.search(r"^publish:",t,re.M): t=t.replace("---\n","---\npublish: false\n",1)
 else: t=re.sub(r"^publish:.*","publish: false",t,flags=re.M)
 if s in selected:
  t=re.sub(r"^status:.*","status: image-generated-needs-physician-review",t,flags=re.M)
  t=re.sub(r"> \[!warning\] 候選文案，尚未生成\n> [^\n]+","> [!warning] 醫師覆核前草稿\n> 本輪已核對圖中文字出處並完成 AI 圖面讀回；仍須醫師覆核，原筆記研究／人工項狀態不變。",t)
  t=re.sub(r"\n## Summary 圖\n[\s\S]*$","",t)
  t+=f"\n## Summary 圖\n\n![[summary-graphics/images/{s}-v{selected[s]}.png]]\n"
 p.write_text(t,encoding="utf-8")
print("Updated",len(allslugs),"briefs; original concepts untouched")
