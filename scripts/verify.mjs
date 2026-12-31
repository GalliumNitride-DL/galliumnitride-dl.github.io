// Check the final rendered site including translated links, assets and search results.
import fs from 'node:fs';
import {posix as path} from 'node:path';
import {load} from 'cheerio';
import assert from 'node:assert/strict';

const all = new Set(fs.readdirSync('build',{recursive:true}).map(p=>p.replaceAll('\\','/')));
const read = name => fs.readFileSync('build/'+name, 'utf8');
const pages = new Map(), refs = [], issues = [];
const review=process.argv.includes('--review');
const versions=fs.existsSync('versions.json') ? JSON.parse(fs.readFileSync('versions.json','utf8')) : [];
const base = 'https://galliumnitride-dl.github.io';
function element(name) {return (!name || name.endsWith('/'))?name+'index.html':name;}
for(const file of all){
  if(!file.endsWith('index.html')) continue;
  const address = '/' + file.slice(0,-10);
  const $=load(read(file));
  if(file==='guide/index.html' || file==='zh-Hans/guide/index.html'){
    assert.equal($('link[rel="canonical"]').attr('href'),address.slice(0,-6));
    assert.equal($('meta[http-equiv="refresh"]').attr('content'),'0; url='+address.slice(0,-6));
    continue;
  }
  if(!review && $('.figure-draft').length) issues.push('Review note leaked into '+address);
  const ids=new Set($('[id]').map((_,e)=>$(e).attr('id')).get());
  pages.set(file, ids);
  if($('main h1').length!==1) issues.push('Expected one title in '+address);
  if(!$('.search-launch').length) issues.push('Missing search in '+address);
  if($('article').length && $('article').text().includes('{#')) issues.push('Unparsed heading in '+address);
  for(const el of $('a[href],img[src],script[src],source[src],link[rel="stylesheet"]')){
    const href=$(el).attr('href') ?? $(el).attr('src');
    if(!href || /^(data:|mailto:|javascript:|tel:)/.test(href)) continue;
    refs.push([address,href]);
  }
}
for(const lang of ['en','zh-Hans']){
  const locale=lang==='en'?'':'zh-Hans/';
  for(const page of ['index.html','guide/index.html']) assert(all.has(locale+page),locale+page);
  const files=[...pages.keys()].filter(f=>f.startsWith('zh-Hans/')===(lang==='zh-Hans'));
  for (const version of ['',...versions]) {
    const root=locale+(version?version+'/':'');
    const prefix='/'+root;
    const html=files.filter(f=>version?f.startsWith(root):!versions.some(v=>f.startsWith(locale+v+'/')));
    const docs=version?'versioned_docs/version-'+version:'docs';
    const expected=fs.readdirSync(docs,{recursive:true}).filter(f=>f.endsWith('.md')).length;
    assert.equal(html.length,expected+(version?0:1),prefix+' page count');
    assert(pages.has(root+'index.html'),prefix+' Manual');
    const nodePages=html.filter(f=>f.includes('shader-graph/nodes/')&&!f.endsWith('nodes/index.html'));
    const count=nodePages.reduce((n,p)=>n+load(read(p))('article details').length,0);
    const assets=version?'editions/'+version+'/':'';
    const catalog=version?'static/'+assets+'data/graph-catalog.json':'data/graph-catalog.json';
    assert.equal(count,JSON.parse(fs.readFileSync(catalog,'utf8')).nodes.length);
    const records=JSON.parse(read(assets+'search/'+lang+'.json'));
    for(const row of records) {
      const url=prefix+row.url.slice(1);
      if (!pages.has(element(url.slice(1).split('#')[0]))) issues.push('Search result outside docs '+url);
      refs.push([prefix,url]);
    }
    for(const file of html) {
      const other=lang==='en'?'zh-Hans/'+file:file.slice(8);
      if(!pages.has(other)) issues.push('Missing other locale for '+file);
      if(read(file).includes('class="archive-notice"')!==!!version) issues.push('Wrong version notice in '+file);
    }
    console.log(prefix,html.length+' pages, '+count+' listings, '+records.length+' search targets');
  }
}
for(const [url,link] of refs) {
  const dest=new URL(link,base+url);
  if(dest.origin!==base)continue;
  const file=element(decodeURIComponent(dest.pathname.slice(1)));
  const hash=decodeURIComponent(dest.hash.slice(1));
  if(!all.has(file))issues.push(url+' missing file '+link);
  else if(hash && !['__docusaurus_skipToContent_fallback','!'].includes(hash) &&
            pages.has(file) && !pages.get(file).has(hash))issues.push(url+' missing fragment '+link);
}
for(const edition of ['',...versions]) for(const folder of ['downloads','samples']){
  const dir=edition?'editions/'+edition+'/'+folder:folder;
  for(const rel of fs.readdirSync('static/'+dir,{recursive:true})){
    const file=path.join(dir,rel.replaceAll('\\','/'));
    if(fs.statSync('static/'+file).isFile())
      assert(fs.readFileSync('build/'+file).equals(fs.readFileSync('static/'+file)),file);
  }
}
if(issues.length)throw Error(issues.length+' failed checks\n'+[...new Set(issues)].slice(0,30).join('\n'));
console.log(refs.length+' rendered links and assets checked. Download contents verified.');
