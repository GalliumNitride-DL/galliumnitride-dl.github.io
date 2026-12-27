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
fs.mkdirSync('.work/shots', {recursive:true});
const errors = [];
try {
  const page = await browser.newPage({baseURL:root, viewport:{width:1440,height:940}});
  page.setDefaultTimeout(7000);
  page.on('pageerror', e=>errors.push(e.message));
  page.on('response', r=>{ if(r.status()>=400) errors.push(r.status()+' '+r.url()); });
  async function visit(url,name,width=1440,height=940) {
    await page.setViewportSize({width,height});
    await page.goto(url,{waitUntil:'networkidle'});
    await page.waitForSelector('html[data-has-hydrated="true"]');
    assert.equal(await page.locator('main h1').count(),1,url);
    await page.screenshot({path:'.work/shots/'+name+'.png'});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= window.innerWidth),url+' overflows');
  }
  await visit('/','home');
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
  await visit('/guide/start/','guide');
  await page.keyboard.press('Control+k');
  await input.fill('OnRespawn');
  await page.locator('.query-results a').first().waitFor();
  await input.press('Enter');
  await page.waitForURL('**/scripting/lifecycle/#ref-OnRespawn');
  await page.locator('#ref-OnRespawn').waitFor({state:'attached'});
  await page.keyboard.press('Control+k');
  await input.fill('transform.localPosition');
  await page.locator('.query-results a').first().waitFor();
  await input.press('Enter');
  await page.waitForURL('**/guide/properties/#ref-transform.localPosition');
  await page.locator('.navbar__items--right .dropdown').first().hover();
  await page.locator('.navbar__items--right a[lang="zh-Hans"]').click();
  assert.ok(page.url().includes('/zh-Hans/guide/properties/'));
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
  await visit('/zh-Hans/guide/start/','zh-mobile',390,844);
  await visit('/scripting/lifecycle/','lua-mobile',390,844);
  await visit('/shader-graph/nodes/range/#remap','remap',1366,800);
  assert.deepEqual(errors,[]);
  console.log('Navigation, local search, compiler listings, sample downloads and narrow layouts passed.');
} finally {await browser.close()}
