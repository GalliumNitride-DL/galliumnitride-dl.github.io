// Run once when the current Manual is ready to archive, before revising the next release.
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createRequire} from 'node:module';

const version = process.argv[2];
const current = JSON.parse(fs.readFileSync('package.json','utf8')).version.split('.').slice(0,2).join('.');
if (!version || !/^\d+\.\d+$/.test(version) || version!==current || process.argv.length!==3)
  throw Error('Expected npm run docs:snapshot -- '+current);
const docs = 'versioned_docs/version-'+version;
const locale = 'i18n/zh-Hans/docusaurus-plugin-content-docs/version-'+version;
const assets = 'static/editions/'+version;
const versions = fs.existsSync('versions.json')?JSON.parse(fs.readFileSync('versions.json','utf8')):[];
if(versions.includes(version) || [docs,locale,locale+'.json',assets,
  'versioned_sidebars/version-'+version+'-sidebars.json'].some(f=>fs.existsSync(f)))
  throw Error('An archive already exists for '+version);

const run = (...args) => execFileSync(process.execPath,args,{stdio:'inherit'});
// Recreate production input even when the last preview showed review placeholders.
run('scripts/prepare.mjs');
const cli = createRequire(import.meta.url).resolve('@docusaurus/core/bin/docusaurus.mjs');
run(cli,'docs:version',version);

// Preserve the generated locale, including English fallback pages, outside the disposable stage.
for(const suffix of ['', '.json'])
  fs.cpSync('.generated/'+locale+suffix,locale+suffix,{recursive:true});
for(const dir of [docs,locale]) {
  for(const name of fs.readdirSync(dir).filter(f=>f.endsWith('.md'))) {
    const file=dir+'/'+name;
    const body=fs.readFileSync(file,'utf8');
    fs.writeFileSync(file,body.replaceAll('](pathname:///','](pathname:///editions/'+version+'/'));
  }
}
for (const dir of ['media','samples','downloads'])
  fs.cpSync('static/'+dir,assets+'/'+dir,{recursive:true});
for (const dir of ['data','search'])
  fs.cpSync('.generated/static/'+dir,assets+'/'+dir,{recursive:true});
fs.copyFileSync('data/graph-catalog.json',assets+'/data/graph-catalog.json');
console.log('Archived '+version+'. Update the current release number and run npm run check before publishing.');
