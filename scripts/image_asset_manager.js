'use strict';
const $ = id => document.getElementById(id);
let catalog = {assets:[],images:[]}, selected = null, csrf = '', pending = null, busy = false;
function status(text,error=false){$('status').textContent=text;$('status').classList.toggle('error',error);}
async function api(path,body){
  const options=body===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify(body)};
  let response;
  try{response=await fetch(path,options);}catch(error){
    throw Error('無法連線至本機圖片管理服務。請執行專案根目錄的 start-image-manager.cmd，再重新整理頁面。若剛才正在上傳或換圖，請先確認版本／筆記結果，避免重複操作。');
  }
  const data=await response.json();
  if(!response.ok)throw Error(data.error||'操作失敗');
  return data;
}
async function run(label,action){
  if(busy)return;
  busy=true;document.querySelectorAll('button,input,select').forEach(b=>b.disabled=true);status(label);
  try{await action();}catch(e){status(e.message,true);}finally{busy=false;document.querySelectorAll('button,input,select').forEach(b=>b.disabled=false);}
}
function node(tag,text){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;return n;}
function imageURL(v){return v.url||'/api/image?path='+encodeURIComponent(v.local);}
async function reload(){const data=await api('/api/catalog');csrf=data.csrf;catalog=data;if(selected){const a=catalog.assets.find(a=>a.id===selected.id);if(a)show(a);else{selected=null;pending=null;$('detail').classList.add('hidden');$('empty').classList.remove('hidden');}}renderList();}
function renderList(){
  const q=$('search').value.toLowerCase(), values=catalog.assets.filter(a=>[a.title,a.id,...a.tags,...a.versions.map(v=>v.id)].join(' ').toLowerCase().includes(q));
  $('count').textContent=`${values.length} / ${catalog.assets.length} 筆資產`;$('cards').replaceChildren();
  for(const a of values){const b=node('button',a.title);b.disabled=busy;b.className='asset'+(selected?.id===a.id?' active':'');b.append(node('small',a.tags.join(' · ')||'尚無標籤'),node('small',a.id));b.onclick=()=>{if(!busy)show(a);};$('cards').append(b);}
}
function option(select,value,label){const opt=node('option',label);opt.value=value;select.append(opt);}
function show(a){
  selected=a;pending=null;$('empty').classList.add('hidden');$('detail').classList.remove('hidden');
  $('heading').textContent=a.title;$('metadata').textContent=a.metadata;$('title').value=a.title;$('tags').value=a.tags.join(', ');
  $('image').src=imageURL(a.versions.find(v=>v.id===a.current));$('image').alt=a.title+'，目前版本';
  $('references').replaceChildren();$('changes').replaceChildren();$('apply').classList.add('hidden');
  for(const id of ['versions','old','new','local'])$(id).replaceChildren();
  for(const v of a.versions){
    const row=node('p',`${v.id}${v.id===a.current?'（目前）':''} · ${v.created} `);
    if(v.url){const link=node('a','開啟公開圖片');link.href=v.url;link.target='_blank';link.rel='noopener noreferrer';row.append(link);}
    else row.append(node('span','本機圖稿'));
    $('versions').append(row);option($('old'),v.id,v.id);if(v.url)option($('new'),v.id,v.id);
  }
  if(a.versions.find(v=>v.id===a.current)?.url)$('new').value=a.current;
  for(const p of catalog.images)option($('local'),p,p.split('/').at(-1));
  const current=a.versions.find(v=>v.id===a.current);if(current.local)$('local').value=current.local;
  renderList();
}
$('search').oninput=renderList;
for(const id of ['old','new'])$(id).onchange=()=>{pending=null;$('changes').replaceChildren();$('apply').classList.add('hidden');};
$('reload').onclick=()=>run('重新讀取 Markdown…',async()=>{await reload();status('已重新載入。');});
$('scan').onclick=()=>run('掃描筆記與圖稿，建立缺少的本機資產紀錄…',async()=>{await api('/api/scan',{});await reload();status('掃描完成；沒有上傳或刪除圖片。');});
$('history').onclick=()=>run('正在透過 CLI 讀取全部歷史分頁，請稍候…',async()=>{const r=await api('/api/import',{});await reload();status(`已讀取 ${r.imported_total} 張歷史圖片；既有本機標題與標籤保留。`);});
$('save').onclick=()=>run('儲存 Markdown…',async()=>{await api('/api/edit',{id:selected.id,hash:selected.hash,title:$('title').value,tags:$('tags').value.split(/[,，]/).map(t=>t.trim()).filter(Boolean)});await reload();status('標題與標籤已寫回本機 Markdown。');});
$('refs').onclick=()=>run('反查各版本引用…',async()=>{const r=await api('/api/references',{id:selected.id});$('references').replaceChildren(node('h3',`引用筆記：${r.files.length} 份`));for(const f of r.files)$('references').append(node('p',f.path+' · '+f.versions.join(', ')));status('引用查詢完成，未修改筆記。');});
$('upload').onclick=()=>{
  if(!$('local').value)return status('沒有可選的本機圖稿。',true);
  if(!confirm('確定將選定圖稿上傳至圖床，並保留為新版本？\n舊 URL 保留；筆記尚不會換圖。'))return;
  run('正在呼叫 CLI 上傳；請勿重複操作…',async()=>{await api('/api/upload',{id:selected.id,hash:selected.hash,local:$('local').value});await reload();status('新版本已儲存，舊 URL 保留。請在下方預覽筆記換圖。');});
};
$('preview').onclick=()=>run('比對精確引用與檔案 hash…',async()=>{
  pending=await api('/api/preview',{id:selected.id,old:$('old').value,new:$('new').value});
  $('changes').replaceChildren(node('h3',`${pending.files.length} 份筆記含來源圖片`));
  const pair=node('div');pair.className='twocol';for(const v of [pending.old,pending.new]){const box=node('div');box.append(node('p',v.id));const img=node('img');img.className='preview-image';img.src=imageURL(v);img.alt=v.id;box.append(img);pair.append(box);}$('changes').append(pair);
  for(const f of pending.files){const label=node('label'), checkbox=node('input');checkbox.type='checkbox';checkbox.value=f.path;checkbox.checked=true;label.append(checkbox,document.createTextNode(' '+f.path+`（${f.count} 行）`),node('small',' · SHA256 '+f.hash.slice(0,12)));$('changes').append(label);const diff=node('details');diff.append(node('summary','查看 Markdown 差異'));for(const c of f.changes||[])diff.append(node('pre',`第 ${c.line} 行\n− ${c.before}\n+ ${c.after}`));$('changes').append(diff);}
  $('apply').classList.toggle('hidden',!pending.files.length);status('預覽完成。請確認來源、目的圖片與勾選檔案；尚未修改筆記。');
});
$('apply').onclick=()=>run('檢查檔案是否變動並建立備份…',async()=>{const confirmed=[...$('changes').querySelectorAll('input:checked')].map(n=>n.value);const r=await api('/api/apply',{token:pending.token,confirmed});$('transaction').value=r.transaction;await reload();status(`已更新 ${r.changed.length} 份筆記。回復紀錄：${r.transaction}\n原始內容保存在 tmp/image-asset-manager/backups/。`);});
$('restore').onclick=()=>{if(!confirm('確定回復這筆換圖？筆記若已再次修改，將停止回復。'))return;run('檢查回復條件…',async()=>{const r=await api('/api/restore',{transaction:$('transaction').value});await reload();status(`已回復 ${r.restored} 份筆記。`);});};
run('載入本機資產 Markdown…',async()=>{await reload();status('已載入。第一次使用請先掃描本機筆記；歷史清單可按需匯入。');});
