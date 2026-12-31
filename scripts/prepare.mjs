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
// The old opening lesson teaches a different project. Keep those translations on disk
// for the translator and present one coherent Get Started sequence in the meantime.
const pendingRevision = new Set(['Guide/start.md', 'Scripting.md']);
const englishFallback = f => pendingRevision.has(f) || read(zh+'/'+f).includes('<!-- use-English -->');
// Temporary English pages can link to sections on pages that are already translated.
// Keep deep links in the reader's locale until these placeholders have their own links.
const translatedHeadings = new Map(Object.entries({
  'move-the-camera-independently':'让相机独立运动',
  'read-depth-and-normals-in-a-screen-filter':'在屏幕滤镜中读取深度和法线',
  'see-farther-in-the-viewport':'调整视图可见距离',
  'adjust-a-number':'调整数值',
  'before-sending-a-level':'分享前的检查',
  'playback-and-limits':'播放和限制',
  'record-edits':'录制修改',
  'give-a-mesh-several-materials':'为同一个网格分配多种材质',
  'make-a-burst-of-sparks':'制作火花',
  'tangents-and-undo':'切线与撤销',
  'check-a-crown-rewind':'检查皇冠复活',
  'preview-timing':'预览时间轴',
  'transform-gizmos':'快速定位与编辑',
  'your-first-agent-workflow':'示例',
  'count-successful-turns-across-retries':'统计复活后仍有效的转向'
}));
const files = list('docs');
const ids = new Map(files.map(f=> [f, route(f).replaceAll('/','-')]));
if (new Set(ids.values()).size !== files.length) throw Error('Duplicate page ID');
if (JSON.stringify(list(zh)) !== JSON.stringify(files)) throw Error('Locale page sets differ');

const review = process.argv.includes('--review');
const shots = new Map();
const escape = text => text.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
function prepareShots(markdown, file, lang, fallback) {
  // Keep the author's original bracketed figure notes verbatim in the Markdown.
  // Treat standalone notes like review comments, never like article or search text.
  let n = 0;
  markdown = markdown.replace(/^<!--> [^\n]* <\/!-->$/gm,'')
    .replace(/^\[((?:Screenshot of |Images of |Figure indicating |Toolbar Screenshot |Collection Traker shot)[^\n\]]*)\]$/gm,
      (_,note) => '<!-- Screenshot\nID: '+ids.get(file)+'-figure-'+(++n)+
        '\nSubject: '+path.basename(file,'.md')+'\nShow: '+note+'\n-->');
  const content = markdown.replace(/^<!-- Screenshot\r?\n([\s\S]*?)^-->[ \t]*$/gm, (_, body) => {
    const fields = Object.fromEntries(body.trim().split('\n').map(line => {
      const match = /^(ID|Subject|Show|Annotations): (.+)$/.exec(line.trim());
      if (!match) throw Error('Invalid screenshot note in '+file+': '+line);
      return match.slice(1);
    }));
    const {ID, Subject, Show, Annotations} = fields;
    if(!ID || !/^[a-z0-9-]+$/.test(ID) || !Subject || !Show) throw Error('Incomplete screenshot note in '+file);
    const key = lang+'/'+ID;
    if (!fallback) {
      if (shots.has(key)) throw Error('Duplicate screenshot ID: '+key);
      shots.set(key, {file, lang, ...fields});
    }
    // Only insert a marker after both indexing and Markdown link conversion.
    return review ? '@@shot-'+(fallback?'en':lang)+'/'+ID+'@@' : '';
  });
  if (content.includes('<!-- Screenshot')) throw Error('Unclosed screenshot note in '+file);
  return content;
}
function shotBox(key) {
  const {Subject,Show,Annotations}=shots.get(key);
  return '<aside class="figure-draft"><small>Screenshot pending</small><strong>'+escape(Subject)+
    '</strong><span>'+escape(Show)+'</span>'+(Annotations?'<span>'+escape(Annotations)+'</span>':'')+'</aside>';
}

// Docusaurus reads locale files from the disposable staging tree, including old editions.
const versions=fs.existsSync('versions.json') ? JSON.parse(read('versions.json')) : [];
for(const version of versions) {
  if (!/^\d+\.\d+$/.test(version)) throw Error('Unexpected archive name '+version);
  for (const ext of ['', '.json']) {
    const saved = path.dirname(zh)+'/version-'+version+ext;
    fs.cpSync(saved, stage+'/'+saved, {recursive:true});
  }
}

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
    // Node headings are in the page outline. Only category pages belong in the sidebar.
    write(stage+'/'+sidebarPath, JSON.stringify(sidebarMessages, null, 2)+'\n');
  }
  for (const f of files) {
    const translated = read(dir+'/'+f);
    const fallback = lang !== 'en' && englishFallback(f);
    const page = fallback ? read('docs/'+f).replace(/^(# .+)$/m, '$1\n\n> 本页正在翻译中，暂时显示英文内容。') : translated;
    const raw = prepareShots(page, f, lang, fallback);
    const id = ids.get(f), url = f==='README.md' ? '/' : '/'+route(f)+'/';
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
      if (line.startsWith('@@shot-')) return shotBox(line.slice(7,-2));
      if (line.includes('[link]') || line.includes('](xxx)')) throw Error('Unfinished link in '+f);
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
        : /^(Scripting\/(Commands|Context|Lifecycle|Objects|Helpers)|MCP\/(README|Tools))\.md$/.test(f)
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
      // Let a reader inspect small UI labels at the original resolution, also on touch.
      const image = line.match(/^!\[.*?\]\((\/[^)]+\.(?:png|jpg|svg))\)$/i);
      if (image) line = '[' + line + '](' + image[1] + ')';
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
        const anchor = fallback && hash && !englishFallback(relative)
          ? translatedHeadings.get(hash) ?? hash : hash;
        return '](./'+to+'.md'+(anchor?'#'+anchor:'')+')';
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

const checklist = ['# Screenshot checklist', '', 'Generated by the documentation build. Edit the source comments to update this list.', ''];
for (const {file,lang,ID,Subject,Show,Annotations} of shots.values()) {
  checklist.push('- [ ] '+Subject+' (`'+lang+'/'+ID+'`)', '  - `'+file+'`', '  - '+Show);
  if (Annotations) checklist.push('  - '+Annotations);
}
write('.work/screenshots.md',checklist.join('\n')+'\n');
console.log(shots.size+' screenshot notes. '+(review?'Review placeholders enabled.':'Production text only.'));
