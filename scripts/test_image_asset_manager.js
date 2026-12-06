'use strict';
const fs=require('fs'), vm=require('vm'), assert=require('assert/strict');
class Element {
  constructor(tag='div'){this.tagName=tag;this.children=[];this.value='';this.textContent='';this.disabled=false;this.classes=new Set();this.classList={add:c=>this.classes.add(c),remove:c=>this.classes.delete(c),toggle:(c,on)=>on?this.classes.add(c):this.classes.delete(c)};}
  append(...children){this.children.push(...children);}
  replaceChildren(...children){this.children=children;}
  querySelectorAll(){return [];}
}
const elements=new Map(), all=[];
const document={getElementById(id){if(!elements.has(id)){const e=new Element();elements.set(id,e);all.push(e);}return elements.get(id);},createElement(tag){const e=new Element(tag);all.push(e);return e;},createTextNode:text=>({textContent:text}),querySelectorAll:()=>all};
const asset={id:'asset-1',title:'<img src=x onerror=alert(1)>',tags:['NR'],current:'local-1',metadata:'vault/summary-graphics/assets/asset-1.md',hash:'abc',versions:[{id:'local-1',local:'vault/summary-graphics/images/a.png',url:'',created:'today'}]};
let remoteAssets=[asset], release;
const calls=[];
const context={document,console,confirm:()=>true,fetch:async(path,options)=>{calls.push({path,options});return {ok:true,json:async()=>({csrf:'local-csrf',assets:remoteAssets,images:[asset.versions[0].local]})};}};
vm.createContext(context);
vm.runInContext(fs.readFileSync('scripts/image_asset_manager.js','utf8')+'\nglobalThis.testAPI={run,show,reload,state:()=>({busy,selected,pending})};',context);
(async()=>{
  await new Promise(resolve=>setImmediate(resolve));
  context.testAPI.show(asset);
  assert.equal(elements.get('heading').textContent,asset.title,'untrusted metadata stays text');
  assert.match(elements.get('image').src,/^\/api\/image\?path=/);
  const work=context.testAPI.run('wait',()=>new Promise(resolve=>release=resolve));
  let duplicate=false;
  await context.testAPI.run('duplicate',()=>{duplicate=true;});
  assert.equal(duplicate,false,'busy operation cannot be submitted twice');
  await context.testAPI.reload();
  assert.equal(elements.get('cards').children[0].disabled,true,'newly rendered cards also remain disabled');
  release();await work;
  assert.equal(elements.get('cards').children[0].disabled,false);
  elements.get('old').onchange();
  assert.equal(context.testAPI.state().pending,null);
  assert.ok(elements.get('apply').classes.has('hidden'));
  remoteAssets=[];await context.testAPI.reload();
  assert.equal(context.testAPI.state().selected,null,'removed asset does not retain stale editing target');
  assert.ok(elements.get('detail').classes.has('hidden'));
  assert.ok(calls.every(c=>!c.path.includes('upload')),'tests make no upload requests');
  context.fetch=async()=>{throw new TypeError('Failed to fetch');};
  await context.testAPI.run('reload',()=>context.testAPI.reload());
  assert.match(elements.get('status').textContent,/start-image-manager.cmd/,'offline error includes the launcher');
  assert.equal(context.testAPI.state().busy,false,'offline failure allows retry');
  console.log('image_asset_manager frontend: 12 assertions passed');
})().catch(error=>{console.error(error);process.exitCode=1;});
