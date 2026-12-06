#!/usr/bin/env python3
"""Local Markdown image catalogue. Remote operations exclusively use img-hosting CLI."""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
from pathlib import Path
import re
import secrets
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

WORKER = 'https://img-hosting.jieyu166.workers.dev'
BASH = 'C:/Program Files/Git/bin/bash.exe'
CLI_PATH = '/c/Users/jai16/Downloads/img-hosting/img-hosting/bin/img-hosting'
REMOTE = re.compile(re.escape(WORKER) + r'/i/[A-Za-z0-9_-]+\.(?:png|jpe?g|gif|webp)', re.I)
ID = re.compile(r'[A-Za-z0-9_-]{1,100}')
EXT = {'.png', '.jpg', '.jpeg', '.gif', '.webp'}


class Invalid(ValueError):
    pass


class Conflict(Invalid):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def clean_id(value):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise Invalid('資產識別碼不合法。')
    return value


def remote_url(value):
    if not isinstance(value, str) or not REMOTE.fullmatch(value):
        raise Invalid('只接受既有圖床的公開圖片 URL。')
    return value


def public_remote(data):
    # Never propagate arbitrary CLI fields, including title/description/error/deletehash.
    return {'id': clean_id(data.get('id')), 'link': remote_url(data.get('link'))}


def msys(path):
    value = str(path).replace('\\', '/')
    return '/' + value[0].lower() + value[2:] if re.match(r'^[A-Za-z]:/', value) else value


class CLI:
    def call(self, args):
        env = os.environ.copy()
        env['PATH'] = 'C:/Program Files/Git/usr/bin;C:/Program Files/Git/bin;' + env.get('PATH', '')
        # Script is constant; all variable paths/arguments are positional, never shell code.
        command = [BASH, '--noprofile', '--norc', '-c',
                   'export PATH=/usr/bin:/bin:$PATH; exec bash "$@"', '--', CLI_PATH, *args]
        try:
            result = subprocess.run(command, shell=False, capture_output=True, timeout=180,
                                    env=env, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
            if result.returncode:
                raise Invalid('圖床 CLI 失敗；未回傳原始輸出，請檢查本機設定與連線。')
            body = json.loads(result.stdout)
            if not isinstance(body, dict) or body.get('success') is False:
                raise Invalid('圖床 CLI 未回傳成功結果。')
            return body
        except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError):
            raise Invalid('圖床 CLI 無法執行或回應格式錯誤。') from None

    def list_all(self):
        result, seen, pages = [], set(), set()
        for page in range(10000):
            data = self.call(['list', '--page', str(page), '--per-page', '100']).get('data')
            if isinstance(data, dict):
                data = data.get('images')
            if not isinstance(data, list):
                raise Invalid('清單格式不符，未匯入不完整結果。')
            if not data:
                return result
            batch = [public_remote(item) for item in data]
            signature = tuple(item['id'] for item in batch)
            if signature in pages:
                raise Invalid('圖床分頁重複，未匯入不完整結果。')
            pages.add(signature)
            for item in batch:
                if item['id'] not in seen:
                    result.append(item)
                    seen.add(item['id'])
        raise Invalid('清單超出安全頁數，未匯入不完整結果。')

    def upload(self, path):
        return public_remote(self.call(['upload', '--json', msys(path)]).get('data', {}))


def visible_markdown(text):
    """Mask code/comments without changing offsets used to edit original bytes."""
    def blank(value):
        return re.sub(r'[^\r\n]', ' ', value)
    lines=[]; fence=None
    for line in text.splitlines(keepends=True):
        marker=re.match(r'^[ \t>]*(`{3,}|~{3,})(.*)',line)
        if fence:
            lines.append(blank(line))
            if marker and marker[1][0]==fence[0] and len(marker[1])>=fence[1] and not marker[2].strip():
                fence=None
        elif marker:
            fence=(marker[1][0],len(marker[1]));lines.append(blank(line))
        elif re.match(r'^(?: {4}|\t)',line):
            lines.append(blank(line))
        else:
            lines.append(line)
    visible=''.join(lines)
    visible=re.sub(r'<!--[\s\S]*?(?:-->|$)',lambda m:blank(m[0]),visible)
    # A run of N backticks is closed only by the same run length.
    return re.sub(r'(?<!`)(`+)(?!`)([\s\S]*?)(?<!`)\1(?!`)',lambda m:blank(m[0]),visible)


def image_references(text):
    """Supported actual images: inline Markdown, quoted HTML img src, wiki embed."""
    visible=visible_markdown(text)
    found=[]
    for match in re.finditer(r'(?<!\\)!\[(?:\\.|[^\]\\])*\]\(\s*(?:<([^<>\r\n]+)>|([^\s)]+))(?:\s+["\'][^\r\n]*?["\'])?\s*\)',visible):
        group=1 if match[1] is not None else 2
        found.append({'start':match.start(group),'end':match.end(group),'url':text[match.start(group):match.end(group)],'kind':'remote'})
    for tag in re.finditer(r'<img\b[^>]*>',visible,re.I):
        source=re.search(r'\ssrc\s*=\s*(["\'])(.*?)\1',tag[0],re.I|re.S)
        if source:
            start=tag.start()+source.start(2);end=tag.start()+source.end(2)
            found.append({'start':start,'end':end,'url':text[start:end],'kind':'remote'})
    for match in re.finditer(r'(?<!\\)!\[\[(summary-graphics/images/[^\]|]+)(?:\|([^\]]*))?\]\]',visible):
        found.append({'start':match.start(),'end':match.end(),'url':match[1],'alias':match[2],'kind':'local'})
    return sorted(found,key=lambda item:item['start'])


def hosted_base(url):
    match=REMOTE.match(url)
    if match and (match.end()==len(url) or url[match.end()] in '?#'):
        return match[0],url[match.end():]
    return '', ''


def replace_reference(text, version, new_url):
    edits=[]
    for ref in image_references(text):
        if version.get('url') and ref['kind']=='remote':
            base,suffix=hosted_base(ref['url'])
            if base==version['url']:
                edits.append((ref['start'],ref['end'],new_url+suffix))
        elif not version.get('url') and ref['kind']=='local' and ref['url']==version.get('local','').removeprefix('vault/'):
            edits.append((ref['start'],ref['end'],'!['+(ref['alias'] or 'Summary 圖')+']('+new_url+')'))
    for start,end,value in reversed(edits):
        text=text[:start]+value+text[end:]
    return text


class Manager:
    def __init__(self, root, cli=None):
        self.root = Path(root).resolve()
        self.vault = self.root / 'vault'
        self.assets = self.vault / 'summary-graphics/assets'
        self.backups = self.root / 'tmp/image-asset-manager/backups'
        self.cli = cli or CLI()
        self.lock = threading.RLock()
        self.previews = {}

    def safe(self, relative, base, suffix=None):
        if not isinstance(relative, str) or '\\' in relative or ':' in relative:
            raise Invalid('只接受專案內的相對路徑。')
        p = Path(relative)
        if p.is_absolute() or '..' in p.parts:
            raise Invalid('不允許跳出指定資料夾。')
        resolved = (self.root / p).resolve()
        if not resolved.is_relative_to(self.root) or not resolved.is_relative_to(base.resolve()) or (suffix and resolved.suffix not in suffix):
            raise Invalid('路徑不在允許範圍。')
        return resolved

    def local_image(self, relative):
        p = self.safe(relative, self.vault/'summary-graphics/images', EXT)
        if not p.is_file() or p.stat().st_size > 30 * 1024 * 1024:
            raise Invalid('圖片不存在或超過 30 MB。')
        return p

    def meta_path(self, aid):
        return self.safe('vault/summary-graphics/assets/' + clean_id(aid) + '.md', self.assets, {'.md'})

    def notes(self):
        for path in self.vault.rglob('*.md'):
            rel = path.relative_to(self.vault)
            if any(part.startswith('.') for part in rel.parts) or rel.parts[0] == 'references':
                continue
            if path.resolve().is_relative_to(self.assets.resolve()):
                continue
            if path.resolve().is_relative_to(self.vault.resolve()) and path.stat().st_size < 8*1024*1024:
                yield path

    def read(self, aid):
        path = self.meta_path(aid)
        raw = path.read_bytes()
        text = raw.decode('utf-8-sig')
        title = re.search(r'^# ([^\r\n]+)\r?$', text, re.M)
        fields = dict(re.findall(r'^- ([^:\r\n]+): ([^\r\n]*)\r?$', text, re.M))
        versions = []
        for line in text.splitlines():
            if line.startswith('| ') and not line.startswith('| 版本'):
                cells = [x.strip() for x in line.strip('|').split('|')]
                if len(cells) == 5 and ID.fullmatch(cells[0]):
                    vid, url, local, sha, created = cells
                    if url != '—':
                        remote_url(url)
                    if local != '—':
                        self.safe(local, self.vault/'summary-graphics/images', EXT)
                    versions.append({'id':vid, 'url':'' if url=='—' else url,
                                     'local':'' if local=='—' else local,
                                     'sha256':'' if sha=='—' else sha, 'created':created})
        current = fields.get('目前版本', '')
        if not title or not versions or current not in [v['id'] for v in versions]:
            raise Invalid('資產 Markdown 格式不完整，請檢查標題、版本表與目前版本。')
        return {'id':aid, 'title':title.group(1), 'tags':[t.strip() for t in fields.get('標籤','').split(',') if t.strip()],
                'current':current, 'versions':versions, 'hash':digest(raw),
                'notes':re.split(r'^## 醫師備註\r?\n',text,maxsplit=1,flags=re.M)[-1] if re.search(r'^## 醫師備註\r?\n',text,re.M) else '', 'metadata':path.relative_to(self.root).as_posix()}

    def save(self, asset, expected=None):
        path = self.meta_path(asset['id'])
        if expected is not None and (not path.exists() or digest(path.read_bytes()) != expected):
            raise Conflict('Markdown 已被修改，請重新載入再操作。')
        text = '---\npublish: false\n---\n\n# '+asset['title']+'\n\n- 資產識別碼: '+asset['id']+'\n- 標籤: '+', '.join(asset['tags'])+'\n- 目前版本: '+asset['current']+'\n\n標題、標籤與版本以本 Markdown 為權威；Cloudflare 僅儲存圖片。舊版本保留，不提供刪除。\n\n## 版本\n\n| 版本 | 公開 URL | 本機檔案 | SHA256 | 建立時間 |\n|---|---|---|---|---|\n'
        for v in asset['versions']:
            text += '| '+' | '.join(v.get(k) or '—' for k in ['id','url','local','sha256','created'])+' |\n'
        text += '\n## 醫師備註\n'+asset.get('notes','')
        path.parent.mkdir(parents=True, exist_ok=True)
        self.atomic(path, text.encode('utf-8'))
        return self.read(asset['id'])

    @staticmethod
    def atomic(path, data):
        temp = path.with_name(path.name+'.'+secrets.token_hex(6)+'.tmp')
        try:
            with temp.open('xb') as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(temp, path)
        finally:
            if temp.exists():
                temp.unlink()

    def catalog(self):
        assets = [self.read(p.stem) for p in sorted(self.assets.glob('*.md'))]
        images = []
        directory = self.vault/'summary-graphics/images'
        for p in sorted(directory.glob('*')):
            if p.suffix.lower() in EXT and p.is_file():
                relative = p.relative_to(self.root).as_posix()
                self.local_image(relative)
                images.append(relative)
        return {'assets':assets, 'images':images}

    def scan(self):
        with self.lock:
            known = self.catalog()['assets']
            urls = {v['url'] for a in known for v in a['versions'] if v['url']}
            locals_ = {v['local'] for a in known for v in a['versions'] if v['local']}
            found_urls, found_local = set(), set()
            for p in self.notes():
                text = p.read_text(encoding='utf-8-sig')
                for ref in image_references(text):
                    if ref['kind']=='remote':
                        base,_=hosted_base(ref['url'])
                        if base: found_urls.add(base)
                    elif p.parent == self.vault/'summary-graphics/briefs':
                        self.local_image('vault/'+ref['url'])
                        found_local.add('vault/'+ref['url'])
            for url in sorted(found_urls - urls):
                self.new(url=url)
            for local in sorted(found_local - locals_):
                self.new(local=local)
            return self.catalog()

    def new(self, url='', local='', remote_id=''):
        aid = 'asset-'+digest((url or local).encode())[:16]
        if self.meta_path(aid).exists():
            return self.read(aid)
        vid = remote_id or ('local-'+digest(self.local_image(local).read_bytes())[:12] if local else Path(url).stem)
        version = {'id':clean_id(vid), 'url':url, 'local':local,
                   'sha256':digest(self.local_image(local).read_bytes()) if local else '',
                   'created':time.strftime('%Y-%m-%dT%H:%M:%S')}
        return self.save({'id':aid, 'title':Path(local or url).stem, 'tags':[], 'current':vid, 'versions':[version]})

    def edit(self, aid, expected, title, tags):
        if not isinstance(title,str) or not title.strip() or len(title)>200 or any(c in title for c in '\r\n|'):
            raise Invalid('標題需為 1–200 字的單行文字。')
        if not isinstance(tags,list) or len(tags)>20 or any(not isinstance(t,str) or len(t)>50 or any(c in t for c in '\r\n,|') for t in tags):
            raise Invalid('標籤格式不符。')
        with self.lock:
            asset=self.read(aid)
            if asset['hash'] != expected:
                raise Conflict('Markdown 已被修改，請重新載入再操作。')
            asset.update(title=title.strip(), tags=[t.strip() for t in tags if t.strip()])
            return self.save(asset, expected)

    def import_history(self):
        all_images = self.cli.list_all()  # Finish all pages before making any local changes.
        with self.lock:
            known={v['url'] for a in self.catalog()['assets'] for v in a['versions']}
            for item in all_images:
                if item['link'] not in known:
                    self.new(url=item['link'],remote_id=item['id'])
            return {'imported_total':len(all_images), **self.catalog()}

    def upload(self, aid, expected, relative):
        with self.lock:
            asset=self.read(aid)
            if asset['hash'] != expected:
                raise Conflict('Markdown 已修改，請重新載入。')
            path=self.local_image(relative)
            image_bytes=path.read_bytes()
            sha=digest(image_bytes)
            for a in self.catalog()['assets']:
                if any(v['sha256']==sha and v['url'] for v in a['versions']):
                    raise Invalid('相同圖片已有公開版本，請直接使用既有 URL，避免重複上傳。')
            # Upload precisely the bytes hashed above, even if the physician replaces
            # the source file while the network call is in progress.
            snapshot=self.safe('tmp/image-asset-manager/upload-'+secrets.token_hex(12)+path.suffix,self.root/'tmp/image-asset-manager',EXT)
            snapshot.parent.mkdir(parents=True,exist_ok=True)
            self.atomic(snapshot,image_bytes)
            try:
                result=public_remote(self.cli.upload(snapshot))
            finally:
                snapshot.unlink(missing_ok=True)
            version={'id':result['id'],'url':result['link'],'local':relative,'sha256':sha,'created':time.strftime('%Y-%m-%dT%H:%M:%S')}
            asset['versions'].append(version)
            asset['current']=version['id']
            try:
                return self.save(asset,expected)
            except (Conflict, OSError):
                # Upload already succeeded. Preserve its public URL in an independent local record.
                recovered=self.new(url=result['link'], remote_id=result['id'])
                recovered['versions'][0]['sha256']=sha
                # The original file may have been removed/replaced during upload.
                # Keep its path only as an optional reference, never re-read its bytes.
                try:
                    self.safe(relative,self.vault/'summary-graphics/images',EXT)
                    recovered['versions'][0]['local']=relative
                except Invalid:
                    pass
                self.save(recovered,recovered['hash'])
                raise Conflict('上傳成功但原 Markdown 已修改；新 URL 已另存資產，請重新載入，不要重傳。') from None

    def preview(self, aid, old_id, new_id):
        with self.lock:
            a=self.read(aid)
            versions={v['id']:v for v in a['versions']}
            if old_id not in versions or new_id not in versions or old_id==new_id or not versions[new_id]['url']:
                raise Invalid('請選擇不同的來源版本與公開目的版本。')
            files=[]
            for p in self.notes():
                raw=p.read_bytes(); text=raw.decode('utf-8-sig')
                changed=replace_reference(text,versions[old_id],versions[new_id]['url'])
                if changed!=text:
                    # Preserve BOM/newlines by replacement directly in decoded UTF-8, not universal-newline IO.
                    original=raw.decode('utf-8')
                    after=replace_reference(original,versions[old_id],versions[new_id]['url']).encode('utf-8')
                    files.append({'path':p.relative_to(self.root).as_posix(),'hash':digest(raw),
                                  'before':raw,'after':after,'count':sum(x!=y for x,y in zip(text.splitlines(),changed.splitlines()))})
            token=secrets.token_urlsafe(24)
            self.previews={k:v for k,v in self.previews.items() if time.time()-v['time']<=1800}
            self.previews[token]={'time':time.time(),'asset':aid,'meta_hash':a['hash'],'files':files}
            public_files=[]
            for f in files:
                entry={k:v for k,v in f.items() if k not in ['before','after']}
                entry['changes']=[{'line':i,'before':before,'after':after}
                    for i,(before,after) in enumerate(zip(f['before'].decode('utf-8-sig').splitlines(),f['after'].decode('utf-8-sig').splitlines()),1)
                    if before!=after]
                public_files.append(entry)
            return {'token':token,'files':public_files,
                    'old':versions[old_id],'new':versions[new_id]}

    def references(self, aid):
        a=self.read(aid)
        result=[]
        for p in self.notes():
            text=p.read_text(encoding='utf-8-sig')
            found=[v['id'] for v in a['versions'] if replace_reference(text,v,WORKER+'/i/reference-probe.png')!=text]
            if found:
                result.append({'path':p.relative_to(self.root).as_posix(),'versions':found})
        return {'files':result}

    def apply(self, token, confirmed):
        with self.lock:
            plan=self.previews.get(token)
            if not plan or time.time()-plan['time']>1800:
                raise Conflict('預覽已失效，請重新預覽。')
            if not isinstance(confirmed,list) or not confirmed or len(confirmed)!=len(set(confirmed)):
                raise Invalid('請明確勾選要修改的檔案。')
            permitted={f['path']:f for f in plan['files']}
            if any(p not in permitted for p in confirmed):
                raise Invalid('確認清單包含未預覽檔案。')
            if self.read(plan['asset'])['hash']!=plan['meta_hash']:
                raise Conflict('資產 Markdown 已變動，請重新預覽。')
            files=[permitted[p] for p in confirmed]
            for f in files:
                p=self.safe(f['path'],self.vault,{'.md'})
                if digest(p.read_bytes())!=f['hash']:
                    raise Conflict('筆記已變動，沒有套用；請重新預覽。')
            tid=time.strftime('%Y%m%d-%H%M%S')+'-'+secrets.token_hex(6)
            folder=self.safe('tmp/image-asset-manager/backups/'+tid,self.backups)
            folder.mkdir(parents=True)
            manifest=[]
            for i,f in enumerate(files):
                (folder/f'{i}.bak').write_bytes(f['before'])
                manifest.append({'path':f['path'],'backup':f'{i}.bak','before_hash':f['hash'],'after_hash':digest(f['after'])})
            (folder/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False),encoding='utf-8')
            written=[]
            try:
                for f in files:
                    p=self.safe(f['path'],self.vault,{'.md'})
                    if digest(p.read_bytes())!=f['hash']:
                        raise Conflict('寫入前偵測到筆記變動，已停止並保留備份。')
                    self.atomic(p,f['after']); written.append(f)
            except Exception:
                for f in reversed(written):
                    p=self.safe(f['path'],self.vault,{'.md'})
                    if digest(p.read_bytes())==digest(f['after']):
                        self.atomic(p,f['before'])
                raise
            del self.previews[token]
            return {'transaction':tid,'changed':confirmed}

    def restore(self, tid):
        clean_id(tid)
        with self.lock:
            folder=self.safe('tmp/image-asset-manager/backups/'+tid,self.backups)
            manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
            backups={}
            completed=[]
            for f in manifest:
                if not re.fullmatch(r'\d+\.bak',f['backup']):
                    raise Invalid('備份清單格式不符。')
                p=self.safe(f['path'],self.vault,{'.md'})
                current=digest(p.read_bytes())
                if current not in (f['after_hash'],f['before_hash']):
                    raise Conflict('套用後筆記又被修改，無法自動回復，請人工比較備份。')
                if current==f['before_hash']:
                    completed.append(f['path'])
            for f in manifest:
                data=(folder/f['backup']).read_bytes()
                if digest(data)!=f['before_hash']:
                    raise Conflict('備份內容不符，停止回復。')
                backups[f['path']]=data
            def progress():
                self.atomic(folder/'restore-progress.json',json.dumps(
                    {'completed':completed,'total':len(manifest)},ensure_ascii=False).encode('utf-8'))
            try:
                for f in manifest:
                    p=self.safe(f['path'],self.vault,{'.md'})
                    current=digest(p.read_bytes())
                    if current==f['before_hash']:
                        continue  # Previously restored files make retries idempotent.
                    if current!=f['after_hash']:
                        raise Conflict('回復寫入前偵測到筆記變動。')
                    self.atomic(p,backups[f['path']])
                    if f['path'] not in completed:
                        completed.append(f['path'])
                    progress()
            except (Invalid,OSError):
                try:
                    progress()
                except OSError:
                    pass  # Manifest hashes still identify completed files after an I/O failure.
                raise Conflict(f'回復未完成：已回復 {len(completed)}/{len(manifest)} 份；已停止並保留備份與進度。請先處理變動或寫入問題，再用同一紀錄 ID 重試。') from None
            return {'restored':len(manifest)}


def allowed_request(host, origin, fetch_site, port):
    expected=f'127.0.0.1:{port}'
    return host==expected and origin in (None,'http://'+expected) and fetch_site not in ('cross-site','same-site')


def make_server(manager, port=8765):
    csrf=secrets.token_urlsafe(32)
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass  # No request bodies, CLI stderr or secrets in logs.

        def output(self, value, status=200, mime='application/json; charset=utf-8'):
            data=json.dumps(value,ensure_ascii=False).encode('utf-8') if mime.startswith('application/json') else value
            self.send_response(status)
            self.send_header('Content-Type',mime)
            self.send_header('Content-Length',str(len(data)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Referrer-Policy','no-referrer')
            self.send_header('Content-Security-Policy',"default-src 'self'; img-src 'self' "+WORKER+"; style-src 'self' 'unsafe-inline'; script-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
            self.end_headers(); self.wfile.write(data)

        def guard(self, mutation=False):
            if not allowed_request(self.headers.get('Host'),self.headers.get('Origin'),self.headers.get('Sec-Fetch-Site'),self.server.server_port):
                self.output({'error':'只允許本機同來源操作。'},403); return False
            if mutation and (self.headers.get('Origin')!=f'http://127.0.0.1:{self.server.server_port}' or not secrets.compare_digest(self.headers.get('X-CSRF-Token',''),csrf)):
                self.output({'error':'操作驗證失敗，請重新載入頁面。'},403); return False
            return True

        def do_GET(self):
            if not self.guard(): return
            try:
                route=urlsplit(self.path)
                if route.path=='/':
                    return self.output((Path(__file__).with_name('image_asset_manager.html')).read_bytes(),mime='text/html; charset=utf-8')
                if route.path=='/app.js':
                    return self.output((Path(__file__).with_name('image_asset_manager.js')).read_bytes(),mime='text/javascript; charset=utf-8')
                if route.path=='/api/catalog':
                    return self.output({'csrf':csrf,**manager.catalog()})
                if route.path=='/api/image':
                    p=manager.local_image(parse_qs(route.query).get('path',[''])[0])
                    return self.output(p.read_bytes(),mime=mimetypes.guess_type(p.name)[0] or 'application/octet-stream')
                self.output({'error':'找不到此頁面。'},404)
            except Invalid as e: self.output({'error':str(e)},400)
            except Exception: self.output({'error':'讀取失敗，請檢查本機資產 Markdown 格式。'},500)

        def do_POST(self):
            # Consume bounded bodies before a rejection: closing a Windows socket
            # with unread request bytes can reset it before the client sees 403.
            raw=b''
            try:
                size=int(self.headers.get('Content-Length','0'))
                if 0<size<=100000:
                    self.connection.settimeout(5)
                    raw=self.rfile.read(size)
            except (ValueError,OSError):
                size=0
            if not self.guard(True): return
            try:
                if self.headers.get('Content-Type')!='application/json': raise Invalid('請使用 JSON 請求。')
                if size<1 or size>100000: raise Invalid('請求大小不符。')
                b=json.loads(raw)
                if not isinstance(b,dict): raise Invalid('請求格式不符。')
                route=urlsplit(self.path).path
                actions={
                    '/api/scan':lambda:manager.scan(),
                    '/api/import':lambda:manager.import_history(),
                    '/api/edit':lambda:manager.edit(b['id'],b['hash'],b['title'],b['tags']),
                    '/api/upload':lambda:manager.upload(b['id'],b['hash'],b['local']),
                    '/api/preview':lambda:manager.preview(b['id'],b['old'],b['new']),
                    '/api/references':lambda:manager.references(b['id']),
                    '/api/apply':lambda:manager.apply(b['token'],b['confirmed']),
                    '/api/restore':lambda:manager.restore(b['transaction'])}
                if route not in actions: return self.output({'error':'不支援此操作。'},404)
                self.output(actions[route]())
            except Conflict as e: self.output({'error':str(e)},409)
            except Invalid as e: self.output({'error':str(e)},400)
            except Exception: self.output({'error':'操作未完成，請重新載入並檢查本機資料。'},400)
    return ThreadingHTTPServer(('127.0.0.1',port),Handler)


def main():
    parser=argparse.ArgumentParser(description='本機 Markdown 圖片資產管理')
    parser.add_argument('--port',type=int,default=8765)
    args=parser.parse_args()
    app=Manager(Path(__file__).resolve().parents[1])
    server=make_server(app,args.port)
    print(f'圖片管理：http://127.0.0.1:{server.server_port} （Ctrl+C 停止）',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()


if __name__=='__main__':
    main()
