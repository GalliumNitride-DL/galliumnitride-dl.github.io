import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createRequire} from 'node:module';

const cli = createRequire(import.meta.url).resolve('@docusaurus/core/bin/docusaurus.mjs');
const run = (...args) => execFileSync(process.execPath, args, {stdio:'inherit'});
run('scripts/prepare.mjs', ...process.argv.slice(2));
// Bound peak memory use when building all editions locally.
process.env.TERSER_PARALLEL ??= 'false';
process.env.DOCUSAURUS_SSR_CONCURRENCY ??= '4';
run(cli, 'build');

// Keep old bookmarks working on static hosts, including their query and fragment.
for (const base of ['/', '/zh-Hans/']) {
  const directory = 'build'+base+'guide';
  const page = directory+'/index.html';
  if (fs.existsSync(page)) throw Error('Manual alias conflicts with an existing route: '+page);
  fs.mkdirSync(directory, {recursive:true});
  fs.writeFileSync(page, `<!doctype html><html lang="${base==='/'?'en':'zh-Hans'}"><meta charset="utf-8">
<title>DLFC Manual</title><link rel="canonical" href="${base}"><meta name="robots" content="noindex">
<script>location.replace("${base}"+location.search+location.hash)</script>
<meta http-equiv="refresh" content="0; url=${base}"><a href="${base}">DLFC Manual</a></html>\n`);
}
