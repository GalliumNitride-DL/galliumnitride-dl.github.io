// Present the verified Markdown as Docusaurus documents without modifying author files.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import Slugger from 'github-slugger';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
process.chdir(root);
const zh = 'i18n/zh-Hans/docusaurus-plugin-content-docs/current';
const stage = '.generated';
if (fs.existsSync(stage) && fs.lstatSync(stage).isSymbolicLink()) throw Error('Unexpected staging link');
fs.rmSync(stage, {recursive:true, force:true});
function write(file, content) {
  fs.mkdirSync(path.dirname(file), {recursive:true});
  fs.writeFileSync(file, content);
}
const read = p => fs.readFileSync(p,'utf8').replace(/^\ufeff/, '').replace(/\r\n/g,'\n');
const list = (dir) => fs.readdirSync(dir, {recursive:true}).map(f => f.replaceAll('\\','/')).filter(f => f.endsWith('.md')).sort();
function route(file) {
  if (file === 'README.md') return 'guide';
  if (file === 'Scripting.md') return 'scripting/first-script';
  if (file === 'MCP/README.md') return 'automation';
  return file.replace(/\/README\.md$|\.md$/,'').replace(/([a-z])([A-Z])/g,'$1-$2').toLowerCase();
}
const files = list('docs');
const ids = new Map(files.map(f=> [f, route(f).replaceAll('/','-')]));
if (new Set(ids.values()).size !== files.length) throw Error('Duplicate page ID');
if (JSON.stringify(list(zh)) !== JSON.stringify(files)) throw Error('Locale page sets differ');

write(stage+'/static/data/graph-examples.json', read('data/graph-examples.json'));
function plain(s) {
  return s.replace(/!?\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/<[^>\n]+>/g,'')
    .replace(/[`*|]/g,' ').replace(/\s+/g,' ').trim();
}
for (const [lang, dir] of [['en', 'docs'], ['zh-Hans',zh]]) {
  const records = [];
  if (lang !== 'en') {
    for (const file of ['docusaurus-theme-classic/navbar.json', 'docusaurus-plugin-content-docs/current.json']) {
      const src = 'i18n/'+lang+'/'+file;
      write(stage+'/'+src, read(src));
    }
    const sidebarPath = 'i18n/'+lang+'/docusaurus-plugin-content-docs/current.json';
    const sidebarMessages = JSON.parse(read(sidebarPath));
    const nodeNames = JSON.parse(read('data/locales/'+lang+'.json'));
    const catalog = JSON.parse(read('data/graph-catalog.json'));
    for (const node of catalog.nodes) if (nodeNames['graph.node.'+node.kind]) sidebarMessages['sidebar.shaderGraph.link.'+node.name] = {message:nodeNames['graph.node.'+node.kind]};
    write(stage+'/'+sidebarPath, JSON.stringify(sidebarMessages, null, 2)+'\n');
  }
  for (const f of files) {
    const raw = read(dir+'/'+f);
    const id = ids.get(f), url = '/'+route(f)+'/';
    const title = plain(raw.match(/^# (.+)$/m)?.[1] ?? '');
    if (!title) throw Error('Missing title in '+f);
    const slugger = new Slugger();
    const source = raw.replace(/^<a id="([^"]+)"><\/a>\n+## (.+)$/gm,'## $2 {#$1}');
    let fence = false, current;
    function start(heading, hash) {
      current = {page:title, title:heading, url:url+(hash ? '#' + hash : ''), terms:''};
      records.push(current);
    }
    start(title,'');
    const body = source.split('\n').map(line=>{
      if (/^```/.test(line)) fence = !fence;
      if (fence || /^```/.test(line)) return line;
      const h = line.match(/^(#{2,6}) (.+?)(?: \{#([^}]+)\})?$/);
      if (h) {
        const label = plain(h[2]);
        const key = h[3] ?? slugger.slug(label);
        start(label,key);
        if (h[3]) current.terms += key+' ';
        return h[1]+' '+h[2]+' {#'+key+'}';
      }
      if (!line.startsWith('# ') && !/^\|[-: |]+\|$/.test(line)) {
        current.terms += plain(line)+' ';
      }
      // Index named rows separately so a lookup lands on the declaration, even in a long table.
      const row = f==='Guide/properties.md'
        ? line.match(/^\| [^|]+ \| `([^`]+)` \|/)
        : /^(Scripting\/(Commands|Context|Lifecycle|Objects|Helpers)|MCP\/README)\.md$/.test(f)
          ? line.match(/^\| `([^`]+)` \|/) : null;
      if(row) {
        const symbol=row[1].split('(')[0].trim();
        const key=symbol.replace(/[^a-zA-Z0-9_.:-]/g,'');
        const anchor='ref-'+key;
        if(key && !records.some(r=>r.url===url+'#'+anchor)) {
          records.push({page:title,title:symbol,url:url+'#'+anchor,terms:plain(line)});
          line=line.replace(/^\| /,'| <a id="'+anchor+'"></a>');
        }
      }
      return line.replace(/\]\(([^)\n]+)\)/g,(match, link)=>{
        if (/^(?:#|[a-z]+:)/i.test(link)) return match;
        const [file, hash] = link.split('#');
        if (file.startsWith('/')) {
          if (!['static',stage+'/static'].some(d=>fs.existsSync(d+decodeURIComponent(file))))
            throw Error('Missing public asset '+file+' in '+f);
          return '](pathname://'+link+')';
        }
        const relative = path.posix.normalize(path.posix.join(path.posix.dirname(f),decodeURIComponent(file)));
        const to = ids.get(relative);
        if (!to) throw Error('Unknown relative target '+link+' in '+f);
        return '](./'+to+'.md'+(hash?'#'+hash:'')+')';
      });
    }).join('\n');
    const summary = raw.split(/\n\n+/).map(s=>s.trim()).find(s=>s.length>45 && /^[\p{L}]/u.test(s) && !s.includes('\n'));
    const front = ['---', 'slug: '+url, 'title: '+JSON.stringify(title),
      'description: '+JSON.stringify(plain(summary || title).slice(0,180)), '---', ''].join('\n');
    write(stage+'/'+dir+'/'+id+'.md',front+body);
  }
  write(stage+'/static/search/'+lang+'.json',JSON.stringify(records));
  console.log(lang,files.length+' guides, '+records.length+' searchable sections');
}
