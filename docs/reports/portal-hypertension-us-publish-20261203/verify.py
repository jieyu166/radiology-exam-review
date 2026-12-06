from pathlib import Path
import subprocess, sys, tarfile, json, shutil
root=Path.cwd()
report=root/'docs/reports/portal-hypertension-us-publish-20261203'
stage=root/'tmp/portal-hypertension-us-publish-20261203'
assert not stage.exists(), 'Use a fresh isolation folder'
stage.mkdir(parents=True)
archive=stage/'tracked.tar'
with archive.open('wb') as f:
    subprocess.run(['git','archive','HEAD'],stdout=f,check=True)
with tarfile.open(archive) as t: t.extractall(stage,filter='data')
rel='vault/concepts/portal-hypertension-us.md'
shutil.copy2(root/rel,stage/rel)
commands=[
 [sys.executable,'-B','scripts/audit_vault_native_cutover.py','--vault','vault','--report','tmp/cutover-audit.json'],
 [sys.executable,'-B','scripts/build_vault_site.py','--vault','vault','--output','dist','--report','dist/build-report.json'],
 [sys.executable,'-B','scripts/validate_vault_site.py','--vault','vault','--output','dist','--report','tmp/validate.json'],
 [sys.executable,'-B','scripts/build_static_site.py','--output','dist'],
 [sys.executable,'-B','scripts/test_vault_site.py']]
commands += [['node','scripts/'+name] for name in ['test_content_store.js','test_note_renderer.js','test_vault_question_view.js','test_study_progress.js','test_question_timer.js','test_attempt_outbox.js','test_sync_client.js','test_scheduler.js','test_review_view.js','test_exam_builder.js','test_concept_filter.js']]
results=[]
for i,cmd in enumerate(commands):
    r=subprocess.run(cmd,cwd=stage,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (report/f'check-{i:02d}.log').write_bytes(r.stdout)
    results.append({'command':cmd[2:] if cmd[0]==sys.executable else cmd,'exit_code':r.returncode})
    print(json.dumps(results[-1]),flush=True)
    if r.returncode:
        print(r.stdout.decode('utf-8',errors='replace')[-3000:])
        break
(report/'validation.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
sys.exit(0 if len(results)==len(commands) and all(x['exit_code']==0 for x in results) else 1)
