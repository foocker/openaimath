import assert from 'node:assert/strict';
import { existsSync, readdirSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { homedir } from 'node:os';
import { chromium } from 'playwright';
import { preview } from 'astro';

mkdirSync('artifacts',{recursive:true});
let executablePath=process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE;
if(!executablePath && !existsSync(chromium.executablePath())) {
  const cache=join(homedir(),'AppData/Local/ms-playwright');
  for(const dir of readdirSync(cache).filter(d=>/^chromium-\d+$/.test(d)).sort().reverse()) {
    const file=['chrome-win64/chrome.exe','chrome-win/chrome.exe'].map(p=>join(cache,dir,p)).find(existsSync);
    if(file){executablePath=file;break;}
  }
}
const server=await preview({root:process.cwd(),server:{host:'127.0.0.1',port:4182}});
const base='http://127.0.0.1:4182/openaimath/';
let browser;
try {
  browser=await chromium.launch({headless:true,...(executablePath?{executablePath}:{})});
  const page=await browser.newPage({viewport:{width:1440,height:1000}});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  const go=async(path='')=>{await page.goto(base+path);await page.evaluate(()=>document.fonts.ready)};
  const fit=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Page overflow');
  await go();assert.match(await page.locator('h1').innerText(),/多种跑测方式/);await fit();
  assert.equal(await page.locator('[data-run]').count(),2);
  await page.locator('#framework-filter').selectOption({label:'Pharos · WSL'});assert.equal(await page.locator('[data-run]:visible').count(),2);
  await page.locator('#model-filter').selectOption({label:'gpt-6.3-astra'});assert.equal(await page.locator('[data-run]:visible').count(),1);
  await page.locator('#run-search').fill('不存在的实验');assert(await page.locator('#run-empty').isVisible());
  await page.locator('#run-search').fill('');await page.locator('#framework-filter').selectOption('');await page.locator('#model-filter').selectOption('');
  await page.screenshot({path:'artifacts/research-home-desktop.png',fullPage:true});
  await page.locator('#theme-toggle').click();assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
  await page.reload();assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
  await page.locator('#theme-toggle').click();
  await go('projects/');await page.locator('#project-search').fill('absent-project');assert(await page.locator('#empty-search').isVisible());
  await page.locator('#project-search').fill('GPT-6.3');assert.equal(await page.locator('[data-project]:visible').count(),1);
  await go('projects/real-quadratic-class-number-one/');
  assert(await page.locator('.katex').count()>0);assert.match(await page.locator('#usage').innerText(),/¥30/);assert(await page.locator('.research-path li').count()>=4);await fit();
  const usage=JSON.parse(readFileSync('projects/real-quadratic-class-number-one/usage.json','utf8'));
  assert((await page.locator('#usage').innerText()).includes(new Intl.NumberFormat('zh-CN').format(usage.tokens.total.total_tokens)));
  for(const link of await page.locator('.artifact a[download]').evaluateAll(els=>els.map(a=>a.href))) {
    const response=await page.request.get(link);assert.equal(response.status(),200);const body=await response.body();assert(body.length>100);
    if(link.endsWith('.pdf'))assert.equal(body.subarray(0,5).toString(),'%PDF-');
  }
  await page.screenshot({path:'artifacts/research-project-desktop.png',fullPage:true});
  assert.equal(await page.locator('.paper-card').count(),6);
  assert.match(await page.locator('#cost-records').innerText(),/1,200/);
  const paperLinks=await page.locator('.paper-card h3 a').evaluateAll(els=>els.map(a=>a.href));
  for(const link of paperLinks){const response=await page.request.get(link);assert.equal(response.status(),200);}
  await go('papers/');assert.equal(await page.locator('.paper-card').count(),6);
  await page.locator('.paper-card h3 a').first().click();assert(await page.locator('.paper-preview').count());
  for(const link of await page.locator('.paper-downloads a').evaluateAll(els=>els.map(a=>a.href))){const response=await page.request.get(link);assert.equal(response.status(),200);}
  await go('projects/real-quadratic-class-number-one/');
  await page.locator('.timeline-entry h3 a').first().click();assert(await page.locator('.prose').isVisible());
  await go('library/?subject=number-theory');await page.locator('.family').first().waitFor();assert.equal(await page.locator('.family').count(),JSON.parse(readFileSync('public/data/catalog.json','utf8')).subjects.find(s=>s.id==='number-theory').families);
  await page.screenshot({path:'artifacts/library-desktop.png'});
  await go('?paper=invalid-id');await page.waitForURL(/library\/\?paper=/);await page.locator('.empty-state').waitFor();
  await page.setViewportSize({width:390,height:844});await go();await fit();await page.screenshot({path:'artifacts/research-home-mobile.png',fullPage:true});
  await go('projects/real-quadratic-class-number-one/');await fit();await page.screenshot({path:'artifacts/research-project-mobile.png',fullPage:true});
  assert.deepEqual(errors,[]);console.log('PASS research routes, math, theme, search, artifacts, usage, old links, library, desktop/mobile layout');
}finally{await browser?.close();await server.stop();}
