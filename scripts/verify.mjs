// Check the final rendered site including translated links, assets and search results.
import fs from 'node:fs';
import {posix as path} from 'node:path';
import {load} from 'cheerio';
import assert from 'node:assert/strict';

const all = new Set(fs.readdirSync('build',{recursive:true}).map(p=>p.replaceAll('\\','/')));
const read = name => fs.readFileSync('build/'+name, 'utf8');
const pages = new Map(), refs = [], issues = [];
const base = 'https://galliumnitride-dl.github.io';
function element(name) {return (!name || name.endsWith('/'))?name+'index.html':name;}
for(const file of all){
  if(!file.endsWith('index.html')) continue;
  const address = '/' + file.slice(0,-10);
  const $=load(read(file));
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
  const prefix=lang==='en'?'/':'/zh-Hans/';
  const html=[...pages.keys()].filter(f=>f.startsWith('zh-Hans/')===(lang==='zh-Hans'));
  const expected=fs.readdirSync('docs',{recursive:true}).filter(f=>f.endsWith('.md')).length+2;
  assert.equal(html.length,expected,lang+' page count');
  const nodePages=html.filter(f=>f.includes('shader-graph/nodes/')&&!f.endsWith('nodes/index.html'));
  const count=nodePages.reduce((n,p)=>n+load(read(p))('article details').length,0);
  assert.equal(count,JSON.parse(fs.readFileSync('data/graph-catalog.json','utf8')).nodes.length);
  const records=JSON.parse(read('search/'+lang+'.json'));
  for(const row of records) refs.push([prefix, prefix+row.url.slice(1)]);
  for(const path of html) {
    const other=lang==='en'?'zh-Hans/'+path:path.slice(8);
    if(!pages.has(other)) issues.push('Missing other locale for '+path);
  }
  console.log(lang,html.length+' pages, '+count+' listings, '+records.length+' search targets');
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
for(const dir of ['downloads','samples','tutorial']){
  for(const rel of fs.readdirSync('static/'+dir,{recursive:true})){
    const file=path.join(dir,rel.replaceAll('\\','/'));
    if(fs.statSync('static/'+file).isFile())
      assert(fs.readFileSync('build/'+file).equals(fs.readFileSync('static/'+file)),file);
  }
}
if(issues.length)throw Error(issues.length+' failed checks\n'+[...new Set(issues)].slice(0,30).join('\n'));
console.log(refs.length+' rendered links and assets checked. Download contents verified.');
