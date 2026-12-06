from pathlib import Path
import sys,re,json,hashlib
root=Path.cwd();rp=root/"docs/reports/abd-summary-graphics"
s=sys.argv[1];v=sys.argv[2];p=root/"vault/summary-graphics/briefs"/("abd-"+s+".md");t=p.read_text(encoding="utf-8")
t=re.sub(r"status: [^\n]+","status: image-generated-needs-physician-review",t)
t=re.sub(r"\n## Summary 圖\n[\s\S]*$","",t)
image="vault/summary-graphics/images/abd-"+s+"-v"+v+".png"
t+="\n## Summary 圖\n\n![["+image[6:]+"]]\n"
p.write_text(t,encoding="utf-8")
ledger=rp/"batch-2-completed.json"; rows=json.loads(ledger.read_text(encoding="utf-8")) if ledger.exists() else {}
rows[s]={"slug":s,"status":"generated","reason":"已逐點讀回來源與圖面；醫師待覆核","brief":p.relative_to(root).as_posix(),"image":image,"image_sha256":hashlib.sha256((root/image).read_bytes()).hexdigest(),"qa":sys.argv[3]}
ledger.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(s,"saved")
