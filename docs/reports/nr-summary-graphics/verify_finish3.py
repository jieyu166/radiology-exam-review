from pathlib import Path
import re,json,hashlib
root=Path.cwd()
slugs=["cholesterol-granuloma-petrous-apex","hemichorea-hemiballism","subdural-empyema"]
rows=[];errors=[]
for s in slugs:
 p=root/"vault/summary-graphics/briefs"/(s+".md"); t=p.read_text(encoding="utf-8")
 t=t.replace("status: candidate-needs-source-readback","status: image-generated-needs-physician-review")
 t=t.replace("> [!warning] 候選文案，尚未生成\n> 本稿逐篇讀取現有 Summary 與註腳後濃縮，並非本輪已重新核實全部原文。生成前須對圖中文字逐條讀回出處；仍須醫師覆核，原筆記研究／人工項狀態不變。","> [!warning] 醫師覆核前草稿\n> 本輪已核對圖中文字出處並完成 AI 圖面讀回；仍須醫師覆核，原筆記研究／人工項狀態不變。")
 v=2 if s=="hemichorea-hemiballism" else 1
 t+=f"\n## Summary 圖\n\n![[summary-graphics/images/{s}-v{v}.png]]\n"
 p.write_text(t,encoding="utf-8")
 for link in re.findall(r"\[\[([^\]]+)\]\]",t):
  q=root/"vault"/link.split("|")[0].split("#")[0]
  if not(q.is_file() or q.with_suffix(".md").is_file()): errors.append(str(q))
 src=root/"vault/concepts"/(s+".md")
 expected=re.search(r'source_sha256: "([^"]+)"',t).group(1)
 if hashlib.sha256(src.read_bytes()).hexdigest()!=expected: errors.append(s+" source hash changed")
 img=root/f"vault/summary-graphics/images/{s}-v{v}.png"
 rows.append({"slug":s,"selected_image":str(img.relative_to(root)).replace("\\","/"),"sha256":hashlib.sha256(img.read_bytes()).hexdigest(),"qa":"AI source and visual readback completed; physician pending"})
data={"count":3,"errors":errors,"images":rows,"rejected_images":["vault/summary-graphics/images/hemichorea-hemiballism-v1.png"]}
(root/"docs/reports/nr-summary-graphics/finish3-manifest.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"count":3,"errors":errors}))
