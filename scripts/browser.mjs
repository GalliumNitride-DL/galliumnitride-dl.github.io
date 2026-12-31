// Run against the local production preview. Browser binaries are never downloaded by this test.
import {chromium} from 'playwright-core';
import fs from 'node:fs';
import assert from 'node:assert/strict';

const root = process.env.DOCS_PREVIEW || 'http://127.0.0.1:4173';
if(!['127.0.0.1','localhost'].includes(new URL(root).hostname)) throw Error('Use a local preview');
const browser = await chromium.launch({
  ...(process.env.DOCS_BROWSER ? {executablePath:process.env.DOCS_BROWSER} : {channel:'msedge'}),
  headless:true,
});
const capture = process.env.DOCS_CAPTURE==='1';
if(capture) fs.mkdirSync('.work/shots', {recursive:true});
const archives = fs.existsSync('versions.json')? JSON.parse(fs.readFileSync('versions.json','utf8')) : [];
const current = JSON.parse(fs.readFileSync('package.json','utf8')).version.split('.').slice(0,2).join('.');
const errors = [];
try {
  const page = await browser.newPage({baseURL:root, viewport:{width:1440,height:940}});
  page.setDefaultTimeout(15000);
  page.on('pageerror', e=>errors.push(e.message));
  page.on('response', r=>{ if(r.status()>=400) errors.push(r.status()+' '+r.url()); });
  async function visit(url,name,width=1440,height=940) {
    await page.setViewportSize({width,height});
    await page.goto(url,{waitUntil:'networkidle'});
    await page.waitForSelector('html[data-has-hydrated="true"]');
    assert.equal(await page.locator('main h1').count(),1,url);
    if(capture) await page.screenshot({path:'.work/shots/'+name+'.png'});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= window.innerWidth),url+' overflows');
  }
  await visit('/guide/?from=test#manual','alias');
  assert.equal(page.url(),root+'/?from=test#manual');
  await visit('/zh-Hans/guide/','alias-zh');
  assert.equal(page.url(),root+'/zh-Hans/');
  assert.equal(await page.locator('main h1').textContent(),'使用手册');
  await visit('/','manual');
  assert.equal(await page.locator('main h1').textContent(),'Manual');
  assert((await page.locator('.navbar__items--right .edition-switch').first().innerText()).includes(current));
  const sidebar = page.locator('.theme-doc-sidebar-menu');
  async function checkTree(menu) {
    const rows = await menu.locator('a[aria-current="page"]').first().evaluate(item=>{
      const positions = [];
      for(let level=item.closest('li');level;level=level.parentElement.closest('li')){
        const label=level.querySelector('a');
        const text=document.createRange();
        text.selectNodeContents(label);
        const caret=level.querySelector('button.menu__caret');
        positions.unshift([text.getBoundingClientRect().x,caret?.getBoundingClientRect().right]);
      }
      return positions;
    });
    assert.equal(rows.length,3,JSON.stringify(rows));
    for(let i=1;i<rows.length;i++){
      assert.ok(Math.abs(rows[i][0]-rows[i-1][0]-16)<1,JSON.stringify(rows));
      assert.ok(rows[i-1][1]<=rows[i-1][0]+1,JSON.stringify(rows));
    }
  }
  await visit('/guide/interface/','tree',1280,800);
  await checkTree(sidebar);
  const editor=sidebar.locator('a[href="/guide/controls/"]').first();
  const caret=editor.locator('..').locator('button.menu__caret');
  await caret.click();
  await sidebar.locator('a[href="/guide/interface/"]').first().waitFor({state:'hidden'});
  assert.equal(page.url(),root+'/guide/interface/');
  await caret.click();
  await editor.click();
  await page.waitForURL('**/guide/controls/');
  await visit('/','manual-return');
  await page.keyboard.press('Control+k');
  const input=page.getByRole('combobox');
  await input.fill('Remap');
  await page.locator('.query-results a').first().waitFor();
  await input.press('Enter');
  await page.waitForURL('**/shader-graph/nodes/range/#remap');
  const listing = page.locator('#remap ~ details').first();
  await listing.locator('summary').click();
  await listing.getByText(/MAD_RII/).first().waitFor();
  await visit('/zh-Hans/','chinese',1280,840);
  await page.locator('.search-launch').first().click();
  await input.fill('场景深度');
  await page.locator('.query-results a').first().waitFor();
  await input.press('Enter');
  await page.waitForURL('**/zh-Hans/shader-graph/nodes/texture/#sceneDepth');
  await visit('/guide/beginner/','lessons');
  const nav = page.locator('.navbar__items--left a.navbar__link, .navbar__items:not(.navbar__items--right) > a.navbar__link');
  assert.deepEqual(await nav.allTextContents(),['Manual','Shader Reference','Scripting Reference','MCP']);
  await page.locator('article a[href$="/guide/start/"]').first().click();
  await page.waitForURL('**/guide/start/');
  await visit('/guide/start/','guide');
  await visit('/guide/beginner/animation/','wall');
  await page.locator('article a[href$="/guide/animation/#special-nodes"]').click();
  await page.waitForURL('**/guide/animation/#special-nodes');
  await page.locator('article h2#special-nodes').waitFor();
  await visit('/guide/beginner/pyramid/','pyramid');
  await page.locator('article a[href$="/guide/triggers/#trace-a-broadcast"]').click();
  await page.waitForURL('**/guide/triggers/#trace-a-broadcast');
  await visit('/guide/line/','line');
  await page.locator('article img[src$="road.png"]').first().waitFor({state:'attached'});
  await page.keyboard.press('Control+k');
  await input.fill('OnRespawn');
  await page.locator('.query-results a').first().waitFor();
  await input.press('Enter');
  await page.waitForURL('**/scripting/callbacks/on-respawn/');
  await page.getByRole('heading',{name:'OnRespawn',exact:true,level:1}).waitFor();
  await page.keyboard.press('Control+k');
  await input.fill('transform.localPosition');
  await page.locator('.query-results a').first().waitFor();
  await input.press('Enter');
  await page.waitForURL('**/guide/properties/#ref-transform.localPosition');
  await page.locator('.navbar__items--right .dropdown:has(a[lang="zh-Hans"])').first().hover();
  await page.locator('.navbar__items--right a[lang="zh-Hans"]').click();
  await page.waitForURL('**/zh-Hans/guide/properties/**');
  await visit('/automation/','automation',1280,780);
  const dl = page.waitForEvent('download');
  await page.locator('article a[href$="dlfc-level.zip"]').first().click();
  assert.equal((await dl).suggestedFilename(),'dlfc-level.zip');
  await visit('/samples/','samples');
  assert.equal(await page.locator('a[download]').count(),4);
  const bundle=page.waitForEvent('download');
  await page.locator('a[download]').first().click();
  assert.equal((await bundle).suggestedFilename(),'Shader Lab.dlfclevel');
  await page.locator('button[class*="toggleButton"]').first().click();
  await visit('/','light',1280,840);
  assert.equal(await page.locator('html').getAttribute('data-theme'),'light');
  await page.locator('button[class*="toggleButton"]').first().click();
  await visit('/','phone',390,844);
  await page.locator('.navbar__toggle').first().click();
  await page.locator('.navbar-sidebar .menu__link').first().waitFor();
  await visit('/guide/interface/','mobile-tree',390,844);
  await page.locator('.navbar__toggle').first().click();
  const drawer = page.locator('.navbar-sidebar .theme-doc-sidebar-menu');
  await drawer.locator('a[aria-current="page"]').first().waitFor({state:'visible'});
  await checkTree(drawer);
  await visit('/zh-Hans/guide/start/','zh-mobile',390,844);
  await visit('/scripting/lifecycle/','lua-mobile',390,844);
  await visit('/guide/beginner/','manual-mobile',390,844);
  await visit('/guide/beginner/pyramid/','gate-mobile',390,844);
  await visit('/scripting/callbacks/on-respawn/','callback');
  await visit('/guide/samples/','labs');
  await visit('/mcp/workflow/','workflow');
  await visit('/shader-graph/nodes/','library');
  await visit('/shader-graph/nodes/range/#remap','remap',1366,800);
  await page.locator('.theme-doc-sidebar-menu').getByText('Node Library',{exact:true}).waitFor();
  assert.equal(await page.locator('.theme-doc-sidebar-menu a[href*="#remap"]').count(),0);
  await page.locator('.table-of-contents a[href="#remap"]').first().waitFor();
  for(const version of archives) {
    await visit('/guide/line/','switch');
    await page.locator('.navbar__items--right .edition-switch').first().hover();
    await page.locator('.navbar__items--right a[href="/'+version+'/guide/line/"]').first().click();
    await page.waitForURL('**/'+version+'/guide/line/');
    await page.locator('.archive-notice').waitFor();
    await page.keyboard.press('Control+k');
    await input.fill('Remap');
    await page.locator('.query-results a').first().waitFor();
    await input.press('Enter');
    await page.waitForURL('**/'+version+'/shader-graph/nodes/range/#remap');
    await visit('/'+version+'/guide/samples/','archive-samples');
    assert.equal(await page.locator('article a[href^="/editions/'+version+'/samples/"][href$=".dlfclevel"]').count(),4);
    await visit('/zh-Hans/'+version+'/','archive-zh');
    await page.keyboard.press('Control+k');
    await input.fill('场景深度');
    await page.locator('.query-results a').first().waitFor();
    await input.press('Enter');
    await page.waitForURL('**/zh-Hans/'+version+'/shader-graph/nodes/texture/#sceneDepth');
    await page.locator('.archive-notice a').click();
    await page.waitForURL(root+'/zh-Hans/shader-graph/nodes/texture/');
    console.log('Checked edition',version,'in both languages');
  }
  assert.deepEqual(errors,[]);
  console.log('Navigation, local search, compiler listings, sample downloads and narrow layouts passed.');
} finally {await browser.close()}
