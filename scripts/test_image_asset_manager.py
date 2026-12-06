import json
from pathlib import Path
import tempfile
import unittest
import threading
import http.client
from unittest.mock import patch

import image_asset_manager as m


class AssetManagerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.images = self.root / 'vault/summary-graphics/images'
        self.images.mkdir(parents=True)
        self.img = self.images / 'sample.png'
        self.img.write_bytes(b'\x89PNG\r\n\x1a\nimage')
        briefs = self.root / 'vault/summary-graphics/briefs'
        briefs.mkdir()
        self.note = briefs / 'sample.md'
        self.note.write_text('![[summary-graphics/images/sample.png]]\n', encoding='utf-8')
        self.app = m.Manager(self.root)
        self.app.scan()
        self.asset = self.app.catalog()['assets'][0]

    def tearDown(self):
        self.tmp.cleanup()

    def test_markdown_authority_and_conflict(self):
        saved = self.app.edit(self.asset['id'], self.asset['hash'], '醫師標題', ['NR', '待覆核'])
        self.assertEqual(saved['title'], '醫師標題')
        with self.assertRaises(m.Conflict):
            self.app.edit(self.asset['id'], self.asset['hash'], '舊網頁覆寫', [])
        self.assertEqual(self.app.catalog()['assets'][0]['title'], '醫師標題')

    def test_path_traversal(self):
        for path in ['../secret.png', 'vault/summary-graphics/images/../../../../secret.png', str(self.img.resolve())]:
            with self.assertRaises(m.Invalid):
                self.app.local_image(path)

    def test_preview_apply_and_restore(self):
        url = m.WORKER + '/i/new.png'
        with patch.object(m.CLI, 'upload', return_value={'id': 'new', 'link': url}):
            a = self.app.upload(self.asset['id'], self.asset['hash'], 'vault/summary-graphics/images/sample.png')
        self.assertEqual(len(a['versions']), 2)
        preview = self.app.preview(a['id'], a['versions'][0]['id'], 'new')
        self.assertEqual(len(preview['files']), 1)
        result = self.app.apply(preview['token'], [preview['files'][0]['path']])
        self.assertIn(url, self.note.read_text(encoding='utf-8'))
        self.app.restore(result['transaction'])
        self.assertIn('![[summary-graphics/images/sample.png]]', self.note.read_text(encoding='utf-8'))

    def test_changed_note_does_not_get_overwritten(self):
        with patch.object(m.CLI, 'upload', return_value={'id': 'new', 'link': m.WORKER+'/i/new.png'}):
            a = self.app.upload(self.asset['id'], self.asset['hash'], 'vault/summary-graphics/images/sample.png')
        p = self.app.preview(a['id'], a['versions'][0]['id'], 'new')
        self.note.write_text('醫師剛修改', encoding='utf-8')
        with self.assertRaises(m.Conflict):
            self.app.apply(p['token'], [p['files'][0]['path']])
        self.assertEqual(self.note.read_text(encoding='utf-8'), '醫師剛修改')

    def test_unconfirmed_file_rejected(self):
        with patch.object(m.CLI, 'upload', return_value={'id': 'new', 'link': m.WORKER+'/i/new.png'}):
            a = self.app.upload(self.asset['id'], self.asset['hash'], 'vault/summary-graphics/images/sample.png')
        p = self.app.preview(a['id'], a['versions'][0]['id'], 'new')
        with self.assertRaises(m.Invalid):
            self.app.apply(p['token'], ['vault/unrelated.md'])

    def test_cli_all_pages_and_sensitive_fields_discarded(self):
        pages = [{'success': True, 'data': [{'id':'one','link':m.WORKER+'/i/one.png','deletehash':'SECRET','API_KEY':'TOKEN'}]},
                 {'success': True, 'data': [{'id':'two','link':m.WORKER+'/i/two.jpg'}]},
                 {'success': True, 'data': []}]
        with patch.object(m.CLI, 'call', side_effect=pages):
            result = m.CLI().list_all()
        self.assertEqual(len(result), 2)
        self.assertNotIn('SECRET', json.dumps(result))
        self.assertNotIn('TOKEN', json.dumps(result))

    def test_cli_errors_never_echo_stderr(self):
        from subprocess import CompletedProcess
        with patch.object(m.subprocess, 'run', return_value=CompletedProcess([], 1, 'TOKEN', 'Bearer SECRET')):
            with self.assertRaises(m.Invalid) as caught:
                m.CLI().call(['list'])
        self.assertNotIn('SECRET', str(caught.exception))
        self.assertNotIn('TOKEN', str(caught.exception))

    def test_url_prefix_does_not_replace_different_asset(self):
        old = m.WORKER+'/i/one.png'
        text = f'![a]({old}) ![b]({old}other)'
        self.assertEqual(m.replace_reference(text, {'url':old}, m.WORKER+'/i/two.png').count('/i/one.pngother'), 1)

    def test_scan_ignores_examples_and_plain_links(self):
        fake=m.WORKER+'/i/xxx.png'
        real=m.WORKER+'/i/real.png'
        examples=(f'```markdown\n![example]({fake})\n```\n'
                  f'~~~\n<img src="{fake}">\n~~~\n'
                  f'`![inline]({fake})`\n'
                  f'``![inline with ` tick]({fake})``\n'
                  f'    ![indented]({fake})\n'
                  f'<!-- ![hidden]({fake}) -->\n'
                  f'[ordinary link]({fake})\nBare URL: {fake}\n'
                  f'<img data-src="{fake}">\n'
                  f'\\![escaped]({fake})\n')
        self.note.write_text(examples+f'![actual]({real}?w=800&fit=contain#view)\n',encoding='utf-8')
        result=self.app.scan()
        urls={v['url'] for a in result['assets'] for v in a['versions']}
        self.assertIn(real,urls);self.assertNotIn(fake,urls)
        changed=m.replace_reference(examples,{'url':fake},real)
        self.assertEqual(changed,examples)

    def test_query_and_html_reference_preview_preserve_suffix(self):
        old=m.WORKER+'/i/old.png';new=m.WORKER+'/i/new.png'
        text=(f'![real]({old}?w=800&fit=contain#detail "title")\r\n'
              f'<img alt="test" src="{old}?w=400&amp;fit=contain">\r\n'
              f'`![example]({old}?w=800)`\r\n')
        self.note.write_bytes(text.encode('utf-8'))
        a=self.app.new(url=old,remote_id='old')
        a['versions'].append({'id':'new','url':new,'local':'','sha256':'','created':'today'})
        a=self.app.save(a,a['hash'])
        refs=self.app.references(a['id'])
        self.assertEqual(len(refs['files']),1)
        plan=self.app.preview(a['id'],'old','new')
        self.assertEqual(plan['files'][0]['count'],2)
        result=self.app.apply(plan['token'],[plan['files'][0]['path']])
        updated=self.note.read_bytes().decode('utf-8')
        self.assertIn(new+'?w=800&fit=contain#detail',updated)
        self.assertIn(new+'?w=400&amp;fit=contain',updated)
        self.assertIn(f'`![example]({old}?w=800)`',updated)
        self.app.restore(result['transaction'])
        self.assertEqual(self.note.read_bytes(),text.encode('utf-8'))

    def test_local_code_embeds_are_not_changed(self):
        embed='![[summary-graphics/images/sample.png]]'
        text=f'```\n{embed}\n```\n`{embed}`\n{embed}\n'
        updated=m.replace_reference(text,{'local':'vault/summary-graphics/images/sample.png'},m.WORKER+'/i/new.png')
        self.assertEqual(updated.count(embed),2)
        self.assertEqual(updated.count(m.WORKER+'/i/new.png'),1)

    def test_http_security(self):
        port = 8765
        self.assertTrue(m.allowed_request('127.0.0.1:8765', 'http://127.0.0.1:8765', 'same-origin', port))
        self.assertFalse(m.allowed_request('evil.example:8765', None, None, port))
        self.assertFalse(m.allowed_request('127.0.0.1:8765', 'https://evil.example', None, port))
        self.assertFalse(m.allowed_request('127.0.0.1:8765', None, 'cross-site', port))

    def test_crlf_metadata_preserves_physician_notes(self):
        path=self.app.meta_path(self.asset['id'])
        path.write_bytes(path.read_bytes().replace(b'\n',b'\r\n')+'醫師補充\r\n第二行'.encode())
        a=self.app.read(self.asset['id'])
        updated=self.app.edit(a['id'],a['hash'],'新標題',[])
        self.assertEqual(updated['notes'],'醫師補充\r\n第二行')

    def test_null_hash_cannot_bypass_conflict(self):
        with self.assertRaises(m.Conflict):
            self.app.edit(self.asset['id'],None,'無條件覆蓋',[])

    def test_upload_uses_immutable_hashed_snapshot(self):
        original=self.img.read_bytes()
        def upload(path):
            self.img.write_bytes(b'replaced during upload')
            self.assertEqual(path.read_bytes(),original)
            self.assertNotEqual(path,self.img)
            return {'id':'snapshot','link':m.WORKER+'/i/snapshot.png'}
        with patch.object(m.CLI,'upload',side_effect=upload):
            a=self.app.upload(self.asset['id'],self.asset['hash'],'vault/summary-graphics/images/sample.png')
        self.assertEqual(a['versions'][-1]['sha256'],m.digest(original))
        self.assertEqual(list((self.root/'tmp/image-asset-manager').glob('upload-*')),[])

    def test_upload_conflict_keeps_sha_for_deduplication(self):
        def upload(_):
            path=self.app.meta_path(self.asset['id'])
            path.write_bytes(path.read_bytes()+b'\n')
            return {'id':'saved','link':m.WORKER+'/i/saved.png'}
        with patch.object(m.CLI,'upload',side_effect=upload):
            with self.assertRaises(m.Conflict):
                self.app.upload(self.asset['id'],self.asset['hash'],'vault/summary-graphics/images/sample.png')
        assets=self.app.catalog()['assets']
        recovered=next(a for a in assets if a['id']!=self.asset['id'])
        self.assertEqual(recovered['versions'][0]['sha256'],m.digest(self.img.read_bytes()))
        a=self.app.read(self.asset['id'])
        with patch.object(m.CLI,'upload') as remote:
            with self.assertRaises(m.Invalid):
                self.app.upload(a['id'],a['hash'],'vault/summary-graphics/images/sample.png')
            remote.assert_not_called()

    def test_actual_http_workflow_and_guard(self):
        server=m.make_server(self.app,0)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        origin=f'http://127.0.0.1:{server.server_port}'
        def request(method,path,body=None,headers=None):
            conn=http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=5)
            conn.request(method,path,json.dumps(body) if body is not None else None,headers or {})
            response=conn.getresponse(); raw=response.read(); conn.close()
            return response.status,json.loads(raw),response.getheader('Content-Security-Policy')
        try:
            status,data,csp=request('GET','/api/catalog')
            self.assertEqual(status,200);self.assertIn("frame-ancestors 'none'",csp)
            self.assertEqual(request('POST','/api/scan',{})[0],403)
            headers={'Origin':origin,'X-CSRF-Token':data['csrf'],'Content-Type':'application/json'}
            self.assertEqual(request('GET','/api/catalog',headers={'Host':'evil.example'})[0],403)
            self.assertEqual(request('GET','/api/image?path=../secret.png')[0],400)
            payload={'id':self.asset['id'],'hash':self.asset['hash'],'title':'HTTP 修改','tags':['NR']}
            self.assertEqual(request('POST','/api/edit',payload,headers)[0],200)
            self.assertEqual(request('POST','/api/edit',payload,headers)[0],409)
            self.assertEqual(request('POST','/api/delete',{},headers)[0],404)
            self.assertEqual(request('POST','/api/edit',[],headers)[0],400)
        finally:
            server.shutdown();server.server_close();thread.join()

    def test_upload_recovery_survives_removed_original_image(self):
        original=self.img.read_bytes()
        def upload(snapshot):
            self.assertEqual(snapshot.read_bytes(),original)
            path=self.app.meta_path(self.asset['id'])
            path.write_bytes(path.read_bytes()+b'\nphysician metadata edit\n')
            self.img.unlink()
            return {'id':'recovered','link':m.WORKER+'/i/recovered.png'}
        with patch.object(m.CLI,'upload',side_effect=upload):
            with self.assertRaisesRegex(m.Conflict,'新 URL 已另存'):
                self.app.upload(self.asset['id'],self.asset['hash'],'vault/summary-graphics/images/sample.png')
        recovered=next(a for a in self.app.catalog()['assets'] if a['id']!=self.asset['id'])
        self.assertEqual(recovered['versions'][0]['url'],m.WORKER+'/i/recovered.png')
        self.assertEqual(recovered['versions'][0]['sha256'],m.digest(original))
        self.assertIn(b'physician metadata edit',self.app.meta_path(self.asset['id']).read_bytes())

    def restore_fixture(self):
        other=self.note.with_name('second.md')
        other.write_bytes(self.note.read_bytes())
        with patch.object(m.CLI,'upload',return_value={'id':'new','link':m.WORKER+'/i/new.png'}):
            a=self.app.upload(self.asset['id'],self.asset['hash'],'vault/summary-graphics/images/sample.png')
        plan=self.app.preview(a['id'],a['versions'][0]['id'],'new')
        result=self.app.apply(plan['token'],[f['path'] for f in plan['files']])
        paths=[self.root/f['path'] for f in plan['files']]
        return result['transaction'],paths,[p.read_bytes() for p in paths]

    def test_restore_detects_edit_between_files_and_can_resume(self):
        tid,paths,after=self.restore_fixture()
        atomic=self.app.atomic
        def concurrent_edit(path,data):
            atomic(path,data)
            if path==paths[0]:paths[1].write_bytes(b'new physician edit')
        with patch.object(self.app,'atomic',side_effect=concurrent_edit):
            with self.assertRaisesRegex(m.Conflict,'已回復 1/2'):
                self.app.restore(tid)
        self.assertEqual(paths[1].read_bytes(),b'new physician edit')
        folder=self.app.backups/tid
        self.assertEqual(len(json.loads((folder/'restore-progress.json').read_text())['completed']),1)
        # Simulate physician resolving the conflicting note back to its post-apply bytes.
        paths[1].write_bytes(after[1])
        self.assertEqual(self.app.restore(tid)['restored'],2)
        self.assertEqual(self.app.restore(tid)['restored'],2)
        for p in paths:self.assertIn(b'![[',p.read_bytes())

    def test_restore_io_failure_keeps_progress_and_can_resume(self):
        tid,paths,after=self.restore_fixture()
        atomic=self.app.atomic
        def fail_second(path,data):
            if path==paths[1]:raise OSError('simulated locked note')
            atomic(path,data)
        with patch.object(self.app,'atomic',side_effect=fail_second):
            with self.assertRaisesRegex(m.Conflict,'已回復 1/2'):
                self.app.restore(tid)
        self.assertEqual(paths[1].read_bytes(),after[1])
        self.assertEqual(self.app.restore(tid)['restored'],2)


if __name__ == '__main__':
    unittest.main()
