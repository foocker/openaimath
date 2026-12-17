import assert from 'node:assert/strict';
import { existsSync, readdirSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { homedir } from 'node:os';
import { chromium } from 'playwright';
import { preview } from 'astro';

const projectId='real-quadratic-class-number-one';
const projectDirectory=join('projects',projectId);
const project=JSON.parse(readFileSync(join(projectDirectory,'project.json'),'utf8'));
const progressCount=readdirSync(join(projectDirectory,'progress')).filter(file=>file.endsWith('.md')).length;
const countRuns=(predicate)=>project.experiments.filter(predicate).length;
const paperCount=readdirSync('my_paper',{withFileTypes:true})
  .filter(entry=>entry.isDirectory()&&!entry.name.startsWith('_'))
  .flatMap(entry=>readdirSync(join('my_paper',entry.name),{withFileTypes:true})
    .filter(paper=>paper.isDirectory()&&!paper.name.startsWith('_')&&existsSync(join('my_paper',entry.name,paper.name,'paper.json'))))
  .length;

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
  const page=await browser.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce'});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  const go=async(path='')=>{await page.goto(base+path);await page.evaluate(()=>document.fonts.ready)};
  const fit=async()=>{
    const overflow=await page.evaluate(()=>({
      width:document.documentElement.scrollWidth,
      elements:[...document.querySelectorAll('body *')].filter(el=>el.getBoundingClientRect().right>innerWidth+1).slice(0,4).map(el=>({tag:el.tagName,cls:el.className,id:el.id,right:Math.round(el.getBoundingClientRect().right),text:el.textContent?.trim().slice(0,70),parents:(()=>{const a=[];for(let n=el;n&&a.length<6;n=n.parentElement){const r=n.getBoundingClientRect(),s=getComputedStyle(n);a.push({tag:n.tagName,cls:n.className,width:Math.round(r.width),right:Math.round(r.right),overflowX:s.overflowX})}return a})()}))
    }));
    assert(overflow.width<=await page.evaluate(()=>innerWidth+1),`Page overflow ${JSON.stringify(overflow)}`);
  };
  const projectPath = new URL('projects/'+projectId+'/',base).pathname;
  const projectLink = page.locator('a[href="'+projectPath+'"]');
  const projectRows = page.locator('.run-table tbody').filter({has:projectLink});
  const run = id => projectRows.locator('[data-run="'+id+'"]');
  const codex = run('2026-12-12-codex');
  const smallIdeals = run('2026-12-15-two-prime');
  const firstPharos = run('2026-12-04-initial');
  const resume = run('2026-12-12-resume');
  const topic = projectRows.locator('.run-topic');
  const visibleRows = projectRows.locator('[data-run]:visible');
  await go();assert.equal(await page.locator('h1').innerText(),'研究进展');await fit();
  assert.equal(await topic.count(),1);
  assert.equal(await topic.getAttribute('rowspan'),String(project.experiments.length));
  assert.equal(await visibleRows.count(),project.experiments.length);
  assert.equal(await firstPharos.locator('.run-result').innerText(),'5 份原稿并入 3 篇独立论文');
  assert.equal(await firstPharos.locator('.run-cost').innerText(),'¥1,200');
  assert.equal(await resume.locator('.run-check').innerText(),'内部验证');
  assert.equal(await resume.locator('.run-cost').innerText(),'¥30');
  assert.equal(await run('2026-12-12-monomial-norm-equation').count(),0);
  assert.equal(await codex.locator('.run-framework').innerText(),'Codex');
  assert.equal(await codex.locator('.run-model').innerText(),'gpt-6.3-astra');
  assert.equal(await codex.locator('.run-result').innerText(),'单项式范数方程草稿');
  assert.equal(await codex.locator('.run-check').innerText(),'内部验证');
  assert.equal(await smallIdeals.locator('.run-model').innerText(),'gpt-6.3-astra');
  assert.equal(await run('2026-12-16-principal-prime-distribution').locator('.run-model').innerText(),'gpt-6.3-astra');
  assert.equal(await run('2026-12-16-near-square-regulators').locator('.run-result').innerText(),'三份关联研究稿');
  assert.equal(await run('2026-12-16-unweighted-variance').locator('.run-result').innerText(),'小理想与方差研究稿');
  assert.equal(await smallIdeals.locator('.run-check').innerText(),'内部验证');
  assert.equal(await smallIdeals.locator('.run-cost').innerText(),'¥15');
  assert(!(await page.locator('#model-filter option').allTextContents()).includes('GPT-6'));
  assert.equal((await codex.locator('.run-materials').innerText()).trim(),'2 条进展');
  await page.locator('#framework-filter').selectOption('Pharos');
  assert.equal(await visibleRows.count(),countRuns(entry=>entry.framework==='Pharos'));
  await page.locator('#model-filter').selectOption('gpt-6.3-astra');
  const selectedPharos=countRuns(entry=>entry.framework==='Pharos'&&entry.model.split(/[、, ]+/).includes('gpt-6.3-astra'));
  assert.equal(await visibleRows.count(),selectedPharos);
  assert(await resume.isVisible());
  assert(await visibleRows.first().locator('.run-topic').isVisible());
  assert.equal(await topic.getAttribute('rowspan'),String(selectedPharos));
  await page.locator('#run-search').fill('不存在的实验');assert(await page.locator('#run-empty').isVisible());
  assert(!(await page.locator('.run-table').isVisible()));
  await page.locator('#run-search').fill('显式误差');await page.locator('#framework-filter').selectOption('');
  assert(await codex.isVisible());
  assert(await visibleRows.first().locator('.run-topic').isVisible());
  await page.locator('#run-search').fill('');await page.locator('#model-filter').selectOption('');
  assert.equal(await firstPharos.locator('.run-topic').getAttribute('rowspan'),String(project.experiments.length));
  await page.screenshot({path:'artifacts/research-home-desktop.png',fullPage:true});
  await page.locator('#theme-toggle').click();assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
  await page.reload();assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
  await page.locator('#theme-toggle').click();
  await go('projects/');await page.locator('#project-search').fill('absent-project');assert(await page.locator('#empty-search').isVisible());
  await page.locator('#project-search').fill('GPT-6.3');
  assert(await page.locator('[data-project][href="'+projectPath+'"]').isVisible());
  await go();
  await codex.locator('.run-materials a').click();
  const codexArchive = page.locator('#run-2026-12-12-codex');
  const codexNotes = codexArchive.locator('.progress-list a');
  assert.deepEqual(await codexNotes.allTextContents(),['用基本单位和短特征和检测类数一','类数判别的显式误差与复核']);
  assert.equal(await codexArchive.locator('.result-list li').count(),1);
  assert.match(await codexArchive.locator('.result-list li a').first().getAttribute('href'),/\/papers\/monomial-norm-equation\/$/);
  await page.waitForFunction(() => {
    const top = document.querySelector('#run-2026-12-12-codex').getBoundingClientRect().top;
    return location.hash === '#run-2026-12-12-codex' && top >= 76 && top < innerHeight;
  });
  for (const note of await codexNotes.all()) {
    await note.click();
    assert(await page.locator('.prose').isVisible());
    assert(await page.locator('main > a').first().getAttribute('href').then(href => href.endsWith('#run-2026-12-12-codex')));
    await page.goBack();
  }
  await go('projects/real-quadratic-class-number-one/');
  assert(await page.locator('.katex').count()>0);assert.match(await page.locator('#usage').innerText(),/¥30/);
  assert.equal(await page.locator('.progress-list li').count(),progressCount);await fit();
  const supportingNotes=page.locator('.run-archive').filter({has:page.getByRole('heading',{name:'其他进展',exact:true})});
  const supportingTitles=await supportingNotes.locator('.progress-list a').allTextContents();
  for(const title of ['单项式范数方程的除子计算','小分裂素数与单项式范数的文献核查']) assert(supportingTitles.includes(title));
  const usage=JSON.parse(readFileSync(join(projectDirectory,'usage.json'),'utf8'));
  assert((await page.locator('#usage').innerText()).includes(new Intl.NumberFormat('zh-CN').format(usage.tokens.total.total_tokens)));
  for(const link of await page.locator('.artifact a[download]').evaluateAll(els=>els.map(a=>a.href))) {
    const response=await page.request.get(link);assert.equal(response.status(),200);const body=await response.body();assert(body.length>100);
    if(link.endsWith('.pdf'))assert.equal(body.subarray(0,5).toString(),'%PDF-');
  }
  await page.screenshot({path:'artifacts/research-project-desktop.png',fullPage:true});
  assert.equal(await page.locator('#run-2026-12-04-initial .result-list li').count(),3);
  assert.equal(await page.locator('#run-2026-12-12-resume .result-list li').count(),0);
  assert.match(await page.locator('#cost-records').innerText(),/1,200/);
  assert.match(await page.locator('#cost-records').innerText(),/280/);
  assert.equal(await page.locator('#cost-records summary').filter({hasText:/¥15$/}).count(),1);
  const roundCost=page.locator('#cost-records details').filter({has:page.locator('summary').filter({hasText:'本轮研究与网页归档'})});
  assert.equal(await roundCost.count(),1);await roundCost.locator('summary').click();
  assert.match(await roundCost.innerText(),/gpt-6\.3-astra/);
  await go('projects/real-quadratic-class-number-one/notes/2026-12-16-principal-prime-distribution/');
  assert(await page.locator('.prose .katex-display').count()>0);
  assert(await page.locator('.prose .katex').count()>1);
  const renderedMath=await page.locator('.prose').innerHTML();
  assert(!renderedMath.includes('\\(')&&!renderedMath.includes('\\['));
  for(const link of await page.locator('.prose a').evaluateAll(els=>els.map(a=>a.href).filter(href=>href.startsWith(location.origin+'/openaimath/'))))
    assert.equal((await page.request.get(link)).status(),200,`Broken project note link ${link}`);
  await go('projects/real-quadratic-class-number-one/');
  const paperLinks=await page.locator('.result-list a').evaluateAll(els=>els.map(a=>a.href));
  for(const link of paperLinks){const response=await page.request.get(link);assert.equal(response.status(),200);}
  for(const [oldId,newId] of Object.entries(project.paperAliases)) {
    const response=await page.request.get(new URL(projectPath+'papers/'+oldId+'/',base).href);
    assert.equal(response.status(),200);
    assert((await response.text()).includes('/papers/'+newId+'/'),`Broken legacy paper route ${oldId}`);
  }
  await go('papers/');assert.equal(await page.locator('.paper-card').count(),9);
  assert.equal(paperCount,9);
  const latestCard = page.locator('.paper-card').filter({has:page.locator('a[href="'+projectPath+'papers/small-principal-ideals/"]')});
  assert.match(await latestCard.innerText(),/gpt-6\.3-astra/);
  assert.match(await latestCard.innerText(),/论文草稿 · 内部验证/);
  await page.locator('.paper-card h3 a[href="'+projectPath+'papers/monomial-norm-equation/"]').click();
  assert(await page.locator('.paper-preview').count());
  assert.match(await page.locator('.prose').innerText(),/Qian Feng/);
  assert.match(await page.locator('header .eyebrow').textContent(),/gpt-6\.3-astra/);
  assert.match(await page.locator('main > a').first().getAttribute('href'),/#run-2026-12-12-codex$/);
  for(const link of await page.locator('.paper-downloads a').evaluateAll(els=>els.map(a=>a.href))){const response=await page.request.get(link);assert.equal(response.status(),200);}
  await go('library/?subject=number-theory');await page.locator('.family').first().waitFor();assert.equal(await page.locator('.family').count(),JSON.parse(readFileSync('public/data/catalog.json','utf8')).subjects.find(s=>s.id==='number-theory').families);
  await page.screenshot({path:'artifacts/library-desktop.png'});
  await go('?paper=invalid-id');await page.waitForURL(/library\/\?paper=/);await page.locator('.empty-state').waitFor();
  await page.setViewportSize({width:390,height:844});await go();await fit();
  assert(await firstPharos.locator('.run-result').isVisible());
  await page.screenshot({path:'artifacts/research-home-mobile.png',fullPage:true});
  for (const width of [320, 720, 1021]) {
    await page.setViewportSize({width,height:844});await fit();
  }
  await page.setViewportSize({width:390,height:844});
  await go('projects/real-quadratic-class-number-one/');await fit();await page.screenshot({path:'artifacts/research-project-mobile.png',fullPage:true});
  assert.deepEqual(errors,[]);console.log('PASS research routes, math, theme, search, artifacts, usage, old links, library, desktop/mobile layout');
}finally{await browser?.close();await server.stop();}
